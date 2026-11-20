"""Bounded BM25 retrieval with optional embedding reranking and trusted evidence boosts."""
from __future__ import annotations
import hashlib
import json
import math
import re
from collections import Counter
from typing import Any, Protocol

_TOKEN = re.compile(r"[^\W_]+", re.UNICODE)

def tokenize(text: str) -> list[str]:
    return [x.lower() for x in _TOKEN.findall(text or "") if len(x) > 1]

def bm25_rank(query: str, documents: list[str], k1: float = 1.5, b: float = 0.75) -> list[tuple[int, float]]:
    """Return (original_index, score), highest first; no lexical match means zero score."""
    q = list(dict.fromkeys(tokenize(query)))
    tokenized = [tokenize(d) for d in documents]
    if not q or not tokenized:
        return []
    lengths = [len(d) for d in tokenized]
    avg_len = sum(lengths) / max(1, len(lengths))
    frequencies = [Counter(d) for d in tokenized]
    df = Counter(token for doc in tokenized for token in set(doc))
    scores = []
    for i, tf in enumerate(frequencies):
        score = 0.0
        for term in q:
            freq = tf.get(term, 0)
            if not freq: continue
            idf = math.log(1 + (len(documents) - df[term] + 0.5) / (df[term] + 0.5))
            denom = freq + k1 * (1 - b + b * lengths[i] / max(1.0, avg_len))
            score += idf * freq * (k1 + 1) / denom
        if score > 0:
            scores.append((i, score))
    return sorted(scores, key=lambda x: (-x[1], x[0]))

class Embedder(Protocol):
    async def embed(self, text: str) -> list[float]: ...

class OpenAIEmbeddingReranker:
    """Optional embedding client with a bounded content-hash cache."""
    def __init__(self, client: Any, model: str = "text-embedding-3-small", cache_size: int = 512):
        self.client, self.model, self.cache_size = client, model, cache_size
        self._cache: dict[str, list[float]] = {}
        self._order: list[str] = []

    async def embed(self, text: str) -> list[float]:
        key = hashlib.sha256((self.model + "\0" + text).encode("utf-8")).hexdigest()
        if key in self._cache:
            return self._cache[key]
        response = await self.client.embeddings.create(model=self.model, input=text)
        vector = list(response.data[0].embedding)
        self._cache[key] = vector
        self._order.append(key)
        while len(self._order) > self.cache_size:
            old = self._order.pop(0)
            self._cache.pop(old, None)
        return vector

def _cosine(a: list[float], b: list[float]) -> float:
    if not a or len(a) != len(b): return 0.0
    dot = sum(x*y for x,y in zip(a,b))
    na, nb = math.sqrt(sum(x*x for x in a)), math.sqrt(sum(y*y for y in b))
    return dot / (na*nb) if na and nb else 0.0

def _verified_adjustment(item: dict[str, Any], evidence: dict[str, dict[str, Any]] | None,
                         identity: str) -> tuple[float, dict[str, Any] | None]:
    record = (evidence or {}).get(identity)
    if not isinstance(record, dict) or record.get("verified") is not True or not str(record.get("source", "")).strip():
        return 0.0, None
    positive = ("quality", "reliability", "compatibility")
    negative = ("cost", "complexity")
    adjustment = 0.0
    applied = {}
    for key in positive + negative:
        value = record.get(key)
        if isinstance(value, (int, float)) and 0 <= value <= 1:
            adjustment += (0.04 if key in positive else -0.04) * float(value)
            applied[key] = value
    return adjustment, {"source": record["source"], "signals": applied}

class CapabilityRetriever:
    def __init__(self, embedder: Embedder | None = None, skill_limit: int = 8,
                 tool_limit: int = 12, schema_limit_bytes: int = 24000,
                 evidence: dict[str, dict[str, Any]] | None = None):
        self.embedder = embedder
        self.skill_limit, self.tool_limit = skill_limit, tool_limit
        self.schema_limit_bytes = schema_limit_bytes
        self.evidence = evidence or {}

    async def _rank(self, query: str, items: list[dict[str, Any]], docs: list[str],
                    identity_key: str, limit: int) -> tuple[list[dict[str, Any]], dict[str, Any]]:
        lexical = bm25_rank(query, docs)
        if not lexical:
            return [], {"method": "bm25", "candidate_count": 0, "embedding_fallback": False}
        pool = lexical[:max(limit * 3, limit)]
        semantic: dict[int, float] = {}
        fallback = False
        if self.embedder is not None:
            try:
                qv = await self.embedder.embed(query)
                for index, _ in pool:
                    semantic[index] = _cosine(qv, await self.embedder.embed(docs[index]))
            except Exception:
                fallback = True
                semantic = {}
        max_lex = max((score for _, score in pool), default=1.0) or 1.0
        ranked = []
        for index, raw_score in pool:
            lexical_score = raw_score / max_lex
            semantic_score = semantic.get(index)
            relevance = (0.5 * lexical_score + 0.5 * max(0.0, semantic_score)) if semantic_score is not None else lexical_score
            identity = str(items[index].get(identity_key, ""))
            adjustment, evidence_used = _verified_adjustment(items[index], self.evidence, identity)
            item = dict(items[index])
            item["_retrieval"] = {"lexical_score": round(lexical_score, 5),
                "semantic_score": round(semantic_score, 5) if semantic_score is not None else None,
                "verified_evidence_adjustment": round(adjustment, 5),
                "ranking_evidence": evidence_used}
            ranked.append((relevance + adjustment, item))
        ranked.sort(key=lambda x: (-x[0], str(x[1].get(identity_key, ""))))
        return [item for _, item in ranked[:limit]], {
            "method": "bm25+embeddings" if semantic else "bm25",
            "candidate_count": len(ranked), "embedding_fallback": fallback}

    async def retrieve_skills(self, query: str, skills: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
        docs = [f"{s.get('name','')} {s.get('description','')} {s.get('path','')} {s.get('module_type','')}"
                for s in skills]
        return await self._rank(query, skills, docs, "path", self.skill_limit)

    async def retrieve_tools(self, query: str, tools: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
        eligible, docs = [], []
        for tool in tools:
            if not tool.get("available", True) or not tool.get("connected", True) or not tool.get("authorized", True):
                continue
            schema = tool.get("inputSchema") or tool.get("input_schema") or {}
            rendered = json.dumps(schema, ensure_ascii=False, default=str)
            if len(rendered.encode("utf-8")) > self.schema_limit_bytes:
                continue
            capabilities = " ".join(x.get("capability", "") for x in tool.get("inferred_capabilities", []))
            capabilities += " " + " ".join(str(x) for x in tool.get("capabilities", []))
            eligible.append(tool)
            docs.append(f"{tool.get('name','')} {tool.get('description','')} {capabilities} {rendered}")
        return await self._rank(query, eligible, docs, "name", self.tool_limit)
