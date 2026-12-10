"""Explicit authorization is required to freeze conclusions after discussions."""
from __future__ import annotations

import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "plugins" / "development"
WRITING = ROOT / "plugins" / "writing"
ROUTES = ROOT / "plugins/ai-workflow/skills/skill-system-design/references/semantic-routing-regression.csv"


def read(p):
    return p.read_text(encoding="utf-8")


class ConclusionAuthorizationGateTests(unittest.TestCase):
    def test_development_formal_conclusion_requires_authorization(self):
        design=read(DEV/"skills/technical-design/SKILL.md")
        reference=read(DEV/"skills/technical-design/references/design-and-decisions.md")
        self.assertIn("仅问能否收口",design)
        self.assertIn("不自动生成正式结论或创建 Issue",design)
        self.assertIn("正式结论仅在明确授权后生成",design)
        self.assertIn("不创建未经授权的正式结论",reference)
        self.assertIn("不要求独立 Spec",design)

    def test_creative_discussion_is_also_non_automatic(self):
        discussion = read(WRITING / "skills/fiction-discussion/SKILL.md")
        decision = read(WRITING / "skills/fiction-discussion/references/decision-loop.md")
        conclusion = read(WRITING / "skills/fiction-conclusion/SKILL.md")
        self.assertIn("先问用户是否创建【创作·结论】", discussion)
        self.assertIn("能收口吗", discussion)
        self.assertIn("不是用户已授权创建【创作·结论】", decision)
        self.assertIn("用户授权 Gate", conclusion)
        self.assertIn("用户只是询问“能否收口”", conclusion)

    def test_positive_negative_and_prior_authorization_examples(self):
        with ROUTES.open(encoding="utf-8", newline="") as fp:
            rows = list(csv.DictReader(fp))
        cases = {row["id"]: row for row in rows if row["id"].startswith("CAG")}
        self.assertEqual(len(cases), 14)
        self.assertEqual(len(rows), len({row["id"] for row in rows}))
        self.assertTrue({"positive", "negative", "gate", "multi-turn", "adversarial"}
                        .issubset({row["bucket"] for row in cases.values()}))
        self.assertIn("只评估", cases["CAG001"]["expected"])
        self.assertIn("不能自动创建", cases["CAG002"]["expected"])
        self.assertIn("明确创建授权", cases["CAG005"]["expected"])
        self.assertIn("明确预授权", cases["CAG007"]["expected"])
        self.assertIn("writing/fiction-discussion", cases["CAG011"]["expected"])
        self.assertIn("writing/fiction-conclusion", cases["CAG012"]["expected"])


if __name__ == "__main__":
    unittest.main()
