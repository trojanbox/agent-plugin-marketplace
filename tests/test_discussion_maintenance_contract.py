"""Regression guards for maintaining a living discussion Issue.

These tests check the written contract, not an LLM's compliance with it.
Multi-turn behavior is assessed separately in semantic routing cases.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "plugins"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class DiscussionMaintenanceTests(unittest.TestCase):
    def test_issue_manager_owns_living_body_and_history(self):
        s = read("github/skills/github-issue-manager/SKILL.md")
        for marker in (
            "## 正式讨论的持续维护",
            "每轮开始前",
            "正文及全部评论",
            "当前有效、完整、自包含",
            "同一轮内更新正文",
            "禁止仅追加",
            "已被替代",
            "保留历史原文",
            "即使旧决定原先只存在正文中",
            "无实质变化",
            "写入失败",
            "不自动创建结论",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, s)

    def test_formal_discussion_consumers_load_manager_on_continuation(self):
        for path in (
            "development/skills/technical-design/SKILL.md",
            "product/skills/product-design/SKILL.md",
            "reasoning/skills/structured-debate/SKILL.md",
            "writing/skills/fiction-discussion/SKILL.md",
        ):
            with self.subTest(path=path):
                s = read(path)
                self.assertIn("github/github-issue-manager", s)
                self.assertIn("续接已获授权", s)
                self.assertIn("正式讨论的持续维护", s)

    def test_specialized_history_does_not_override_living_body(self):
        product = read("product/shared/references/product-decision-ledger.md")
        self.assertIn("正文反映当前有效内容", product)
        self.assertIn("正式讨论的持续维护", product)
        debate = read("reasoning/skills/structured-debate/references/claim-ledger.md")
        self.assertIn("Original Claim", debate)
        self.assertIn("当前账本", debate)
        self.assertIn("正式讨论的持续维护", debate)
        self.assertNotIn("最终正文可增加", debate)


if __name__ == "__main__":
    unittest.main()
