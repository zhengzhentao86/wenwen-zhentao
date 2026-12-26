import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/wenwen-zhentao"
sys.path.insert(0, str(SKILL / "scripts"))
from search import conditional_cases


class JudgmentTests(unittest.TestCase):
    def test_spoken_questions_find_the_right_scenario(self):
        cases = [
            ("两个剪辑手里的活都满了，做 AI 视频该再招人吗？", "case-002.md"),
            ("有条一分半的剧情参考，老板想批量仿拍，怎么判断值不值得？", "case-028.md"),
            ("新人一接手就做不出来，老师傅又说全凭感觉，咋把这个教给他？", "condition-098.md"),
        ]
        for question, name in cases:
            with self.subTest(question=question):
                hits = conditional_cases(question, SKILL)
                self.assertTrue(hits)
                self.assertEqual(hits[0]["path"], "references/judgments/" + name)
                self.assertTrue((SKILL / hits[0]["path"]).is_file())

    def test_unrelated_onboarding_question(self):
        self.assertEqual(conditional_cases("新人入职，公司发的表格要填哪几列？", SKILL), [])
