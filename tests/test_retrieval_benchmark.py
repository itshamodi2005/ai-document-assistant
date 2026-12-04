import unittest
from assistant import Index, chunk_pages
from retrieval_benchmark import run

class BenchmarkTests(unittest.TestCase):
    def test_stopwords_and_typo(self):
        index=Index(chunk_pages(["password reset requires identity verification","travel expenses need receipts"],"demo"))
        self.assertEqual(index.search("what is the"),[])
        self.assertEqual(index.search("passwrd reset")[0][0].page,1)
        self.assertEqual(index.search("xyzzy"),[])
    def test_benchmark_output(self):
        results=run()
        for result in results.values():
            self.assertEqual(result["answerable_questions"],16)
            self.assertEqual(result["unsupported_questions"],3)
            self.assertTrue(0<=result["mrr_at_3"]<=1)
