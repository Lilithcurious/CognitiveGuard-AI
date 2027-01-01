import unittest, copy, json
from pathlib import Path
from engine import run
DEMO=json.loads((Path(__file__).resolve().parents[1]/'example.json').read_text(encoding='utf-8'))
class EngineTest(unittest.TestCase):
    def test_priority(self): self.assertEqual(run(DEMO)["review_queue"],["Q2","Q3","Q4"])
    def test_accuracy(self): self.assertEqual(run(DEMO)["topics"][1]["accuracy"],0.5)
    def test_normalization(self):
        d=copy.deepcopy(DEMO); d["attempts"][0]["answer"]=" INNER   JOIN! "; self.assertTrue(run(d)["attempts"][0]["correct"])
    def test_confidence(self):
        d=copy.deepcopy(DEMO); d["attempts"][0]["confidence"]=2
        with self.assertRaises(ValueError): run(d)
    def test_empty(self): self.assertIsNone(run({"attempts":[]})["brier_score"])
