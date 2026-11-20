import unittest
from runtime.retrieval import CapabilityRetriever, bm25_rank

class FakeEmbedder:
    async def embed(self, text):
        if "mail" in text.lower(): return [1.0, 0.0]
        return [0.0, 1.0]

class BrokenEmbedder:
    async def embed(self, text): raise RuntimeError("embedding unavailable")

class RetrievalTests(unittest.IsolatedAsyncioTestCase):
    async def test_unicode_tokenizer_supports_polish_and_russian(self):
        ranked=bm25_rank("wyszukaj narzędzie",["wyszukaj narzędzie do pracy","prepare a meal"])
        self.assertEqual(ranked[0][0],0)
        ranked=bm25_rank("прочитай документ",["прочитай документ и извлеки данные","приготовь обед"])
        self.assertEqual(ranked[0][0],0)

    async def test_bm25_prefers_relevant_document(self):
        ranked=bm25_rank("search web pages",["browser search web pages","create spreadsheet rows"])
        self.assertEqual(ranked[0][0],0)

    async def test_tool_retrieval_filters_unavailable_and_bounds_candidates(self):
        tools=[
            {"name":"mail.search","description":"Search email inbox","inputSchema":{"type":"object"}},
            {"name":"web.search","description":"Search web pages","inputSchema":{"type":"object"}},
            {"name":"offline","description":"Search web pages","connected":False,"inputSchema":{"type":"object"}},
        ]
        retriever=CapabilityRetriever(tool_limit=1)
        selected,report=await retriever.retrieve_tools("search web pages",tools)
        self.assertEqual(len(selected),1)
        self.assertNotEqual(selected[0]["name"],"offline")
        self.assertEqual(report["method"],"bm25")

    async def test_optional_embedding_reranks_lexical_candidates(self):
        tools=[
            {"name":"mail.search","description":"Search email inbox","inputSchema":{"type":"object"}},
            {"name":"web.search","description":"Search web pages","inputSchema":{"type":"object"}},
        ]
        retriever=CapabilityRetriever(embedder=FakeEmbedder())
        selected,report=await retriever.retrieve_tools("mail search",tools)
        self.assertEqual(selected[0]["name"],"mail.search")
        self.assertEqual(report["method"],"bm25+embeddings")

    async def test_embedding_failure_falls_back_to_bm25(self):
        skills=[{"name":"Code Audit","path":"a","description":"Debug code errors"},
                {"name":"Cooking","path":"b","description":"Prepare meals"}]
        selected,report=await CapabilityRetriever(embedder=BrokenEmbedder()).retrieve_skills("debug code",skills)
        self.assertEqual(selected[0]["path"],"a")
        self.assertTrue(report["embedding_fallback"])
        self.assertEqual(report["method"],"bm25")

    async def test_only_verified_external_evidence_changes_quality_ranking(self):
        items=[{"name":"first","description":"search web","inputSchema":{"type":"object"}},
               {"name":"second","description":"search web","inputSchema":{"type":"object"}}]
        evidence={"second":{"verified":True,"source":"operator evaluation #9","quality":1.0,"reliability":1.0}}
        selected,_=await CapabilityRetriever(evidence=evidence).retrieve_tools("search web",items)
        self.assertEqual(selected[0]["name"],"second")
        self.assertIsNotNone(selected[0]["_retrieval"]["ranking_evidence"])
        untrusted,_=await CapabilityRetriever().retrieve_tools("search web",items)
        self.assertIsNone(untrusted[0]["_retrieval"]["ranking_evidence"])

if __name__=="__main__": unittest.main()
