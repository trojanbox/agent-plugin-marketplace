"""开发计划 TDD 边界及独立开发结论的静态合同回归。"""
from __future__ import annotations

import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "plugins/development"
PLAN = DEV / "skills/implementation-plan"
SPEC = DEV / "skills/technical-design"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class DevelopmentDeliveryBoundariesTest(unittest.TestCase):
    def test_plan_supports_scoped_code_and_real_business_verification(self) -> None:
        skill=read(PLAN/"SKILL.md")
        self.assertIn("代码 TDD 与真实业务验证可以在同一交付计划中",skill)
        self.assertIn("用户明确只要代码 TDD 时保持该范围",skill)
        self.assertIn("不执行代码或测试",skill)

    def test_small_model_tasks_preserve_requested_acceptance(self) -> None:
        s=read(PLAN/"references/small-model-dispatch.md")
        self.assertIn("TDD Red → Green → Refactor → Regression",s)
        self.assertIn("如果用户只授权代码任务，不加入真实环境验收",s)
        self.assertIn("若目标要求真实业务结果",s)
        self.assertIn("保留完成义务",s)

    def test_coding_goal_requires_real_closure_when_applicable(self) -> None:
        s=read(ROOT/"plugins/ai-workflow/skills/agent-prompt-design/SKILL.md")
        self.assertIn("真实业务闭环",s)
        self.assertIn("不把所有接线和边缘异常变成首个正常闭环的前置条件",s)

    def test_formal_design_is_self_contained_and_grounded(self) -> None:
        spec=read(SPEC/"references/design-and-decisions.md")
        self.assertIn("自包含背景",spec)
        self.assertIn("已确认方案、关键合同、示例、验收与尚待验证项",spec)
        self.assertIn("不能冒充定案",spec)

    def test_design_can_mark_unverified_facts_without_false_completion(self) -> None:
        spec=read(SPEC/"references/design-and-decisions.md")
        self.assertIn("验证未运行不自动阻塞明确的设计",spec)
        self.assertIn("不创建未经授权的正式结论",spec)

    def test_dev_metadata_prioritizes_capabilities(self) -> None:
        data=json.loads(read(DEV/"plugin.json"))
        self.assertEqual(data["version"],"3.0.0")
        self.assertIn("直接开发与重构",data["description"])
        self.assertIn("真实验证",data["description"])
        self.assertIn("不强制阶段文档或按复杂度限制开发",data["description"])

    def test_semantic_regression_examples_are_present(self) -> None:
        path = (ROOT / "plugins/ai-workflow/skills/skill-system-design"
                / "references/semantic-routing-regression.csv")
        with path.open(encoding="utf-8", newline="") as f:
            rows = {x["id"]: x for x in csv.DictReader(f)}
        expected = {
            "SKD001": "development/technical-design",
            "SKD005": "development/implementation-plan",
            "SKD011": "development/technical-design",
            "SKD014": "development/verification",
        }
        for case, target in expected.items():
            self.assertIn(case, rows)
            self.assertIn(target, rows[case]["expected"])


if __name__ == "__main__":
    unittest.main()
