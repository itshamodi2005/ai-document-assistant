import unittest
from assistant import Index, chunk_pages, answer_local

class RetrievalTests(unittest.TestCase):
    def test_page_references(self):
        chunks = chunk_pages(["one two three four five", "invoice payment"], "test", 3, 1)
        self.assertEqual(chunks[-1].page, 2)
        self.assertEqual(chunks[-1].source, "test")

    def test_retrieval(self):
        index = Index(chunk_pages(["annual leave vacation days", "invoice payment billing"], "test"))
        self.assertEqual(index.search("annual leave")[0][0].page, 1)
        self.assertEqual(index.search("xyzzy"), [])
        self.assertEqual(index.search(""), [])

    def test_no_evidence(self):
        self.assertEqual(answer_local("question", []), "No relevant evidence found.")

    def test_empty_document(self):
        with self.assertRaises(ValueError):
            Index([])

if __name__ == "__main__":
    unittest.main()
