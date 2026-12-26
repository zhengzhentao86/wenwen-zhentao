import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/wenwen-zhentao"
sys.path.insert(0, str(SKILL / "scripts"))
from search import colloquial_phrases, search


def read_eval(name):
    return json.loads((ROOT / "evals" / name).read_text(encoding="utf-8"))


def retrieval_cases():
    suite = read_eval("retrieval-060.json")
    yield from suite["cases"]
    for row in read_eval("questions.json")["cases"]:
        if row["kind"] == "knowledge":
            yield row
    expected = suite["expected_for_expansion_and_completion"]
    for filename in ("knowledge-expansion-prompts.json", "knowledge-completion-prompts.json"):
        for row in read_eval(filename):
            if row["id"] in expected:
                yield dict(row, expected_card_ids=expected[row["id"]])


class SearchTests(unittest.TestCase):
    def test_retrieval_with_original_questions(self):
        cases = list(retrieval_cases())
        self.assertEqual(107, len(cases))
        for case in cases:
            with self.subTest(case=case["id"]):
                results = search(case["prompt"], SKILL)
                ids = [item["id"] for item in results]
                self.assertTrue(set(ids) & set(case["expected_card_ids"]), ids)
                if case.get("group") in {"相似题", "课程词"}:
                    self.assertIn(ids[0], case["expected_card_ids"])

    def test_phrase_table_and_offline_links_agree(self):
        phrases = colloquial_phrases(SKILL)
        self.assertIn("点小黄车", phrases["WWZT-505"])
        for ident in phrases:
            self.assertTrue((SKILL / "knowledge" / (ident + ".md")).is_file(), ident)

    def test_body_only_term_returns_original_summary(self):
        result, = search("去伴奏", SKILL, limit=1)
        self.assertEqual("WWZT-704", result["id"])
        self.assertNotIn("去伴奏", result["summary"])

    def test_empty_query(self):
        self.assertEqual([], search("？！！", SKILL))
