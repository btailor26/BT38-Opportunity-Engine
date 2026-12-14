import importlib.util
import unittest
from collections import Counter
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "research/content_intelligence/generate_searches.py"
spec = importlib.util.spec_from_file_location("bt38_content_searches", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class SearchLibraryTest(unittest.TestCase):
    def test_original_corpus_and_batches(self):
        rows = module.build()
        self.assertEqual(len(rows), 100000)
        self.assertEqual(len(set(r[5] for r in rows)), 100000)
        self.assertEqual(len(Counter((r[1], r[2]) for r in rows)), 1000)
        self.assertEqual(set(Counter((r[1], r[2]) for r in rows).values()), {100})
        self.assertEqual(len(set(r[3] for r in rows)), 6)
        self.assertEqual(len(set(r[4] for r in rows)), 20)
