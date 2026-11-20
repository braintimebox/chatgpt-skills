"""Discover folder Skills and flat repository Markdown Skills/Profiles."""
from __future__ import annotations
from dataclasses import asdict, dataclass
from pathlib import Path
import hashlib, re
from typing import Iterable

FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.S)
FIELD = re.compile(r"^(name|description|license|compatibility|type|status|id|activation_policy):\s*(.*?)\s*$", re.M)

@dataclass(frozen=True)
class SkillRecord:
    name: str
    path: str
    description: str
    description_source: str
    content_sha256: str
    status: str = "active"
    module_type: str = "skill"
    activation_policy: str = "automatic"
    def public_metadata(self) -> dict: return asdict(self)

def _scalar(value: str) -> str:
    value = value.strip()
    return value[1:-1] if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'" else value

def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER.match(text)
    return ({k: _scalar(v) for k, v in FIELD.findall(match.group(1))}, text[match.end():]) if match else ({}, text)

def infer_description(name: str, body: str) -> str:
    heading = re.search(r"^#\s+(.+)$", body, re.M)
    paragraphs = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body)
                  if p.strip() and not p.lstrip().startswith(("#", "-", "*", "|"))]
    subject = heading.group(1).strip() if heading else name.replace("-", " ").title()
    detail = next((p for p in paragraphs if len(p) > 25), "")
    return (f"{subject}. {detail}" if detail else subject)[:1024]

def discover_skills(roots: Iterable[Path]) -> list[SkillRecord]:
    records, seen = [], set()
    for root in roots:
        if not root.exists(): continue
        candidates = list(root.rglob("SKILL.md")) + list(root.rglob("*_SKILL_*.md")) + list(root.rglob("*_PROFILE_*.md"))
        for file in sorted(candidates):
            resolved = file.resolve()
            if resolved in seen or not resolved.is_file(): continue
            seen.add(resolved)
            raw = file.read_bytes()
            meta, body = parse_frontmatter(raw.decode("utf-8"))
            name = meta.get("name") or file.stem.replace("_", " ").title()
            description = meta.get("description") or infer_description(name, body)
            policy = meta.get("activation_policy", "automatic").strip().lower()
            if policy not in {"automatic", "explicit_only"}: policy = "invalid"
            module_type = meta.get("type", "profile" if "_PROFILE_" in file.name else "skill")
            records.append(SkillRecord(name, str(file), description,
                "frontmatter" if meta.get("description") else "auto-inferred",
                hashlib.sha256(raw).hexdigest(), meta.get("status", "active"), module_type, policy))
    return records

class SkillCatalog:
    """Process-local cache; refresh/invalidate after repository sync or change events."""
    def __init__(self, roots: Iterable[Path]):
        self.roots = tuple(Path(p) for p in roots); self._records = None; self.generation = 0
    def refresh(self):
        self._records = tuple(discover_skills(self.roots)); self.generation += 1; return self._records
    def invalidate(self): self._records = None
    def get(self): return self._records if self._records is not None else self.refresh()
