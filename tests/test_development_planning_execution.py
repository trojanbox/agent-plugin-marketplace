"""Static guards for planning ownership, incremental drafting and delivery."""
from pathlib import Path
import csv
import unittest

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "plugins/development"
PLAN = DEV / "skills/github-development-plan-generator"
POLICY = DEV / "shared/github-core/references/collaboration-policy.md"
EVAL = ROOT / "plugins/ai-workflow/skills/skill-system-design/references/semantic-routing-regression.csv"


def read(path):
    return path.read_text(encoding="utf-8")


class DevelopmentPlanningExecutionTest(unittest.TestCase):
    def test_internal_design_does_not_reopen_frozen_spec(self):
        policy = read(POLICY)
        skill = read(PLAN / "SKILL.md")
        self.assertIn("规划与实施的职责边界", policy)
        self.assertIn("不改变已冻结合同", policy)
        self.assertIn("DECISION_REQUIRED", policy)
        self.assertIn("最低充分", skill)
        self.assertIn("Spec Gate", skill)

    def test_execution_reference_and_terminal_conditions(self):
        skill = read(PLAN / "SKILL.md")
        self.assertIn("references/planning-execution.md", skill)
        execution = read(PLAN / "references/planning-execution.md")
        for marker in ("可自主解决", "不能结束", "DECISION_REQUIRED",
                       "宿主", "继续无依赖", "写后核验"):
            self.assertIn(marker, execution)

    def test_delegation_and_versioned_draft(self):
        execution = read(PLAN / "references/planning-execution.md")
        for marker in ("信息调查", "计划编写", "独立审查", "主代理",
                       "完整 Issue URL", "已有测试入口",
                       "临时工作草稿", "不可执行", "只更新受影响",
                       "非权威", "禁止派工"):
            self.assertIn(marker, execution)

    def test_minimum_sufficient_plan_and_downstream_verification(self):
        skill = read(PLAN / "SKILL.md")
        construction = read(PLAN / "references/plan-construction.md")
        task = read(PLAN / "references/task-contract.md")
        template = read(DEV / "shared/github-core/references/plan-authoring.md")
        self.assertIn("完整功能单元", construction)
        self.assertIn("不设文件数、LOC", construction)
        self.assertIn("不执行构建、测试、依赖安装或技术实验", skill)
        self.assertIn("具体实现与验证由实施代理负责", skill)
        self.assertIn("引用有效开发结论", task)
        self.assertIn("真实命令由实施代理核实", task)
        self.assertIn("不逐 Task 独立审查", task)
        self.assertNotIn("300 LOC", construction)
        self.assertNotIn("Expected Diff Shape", template)

    def test_batch_review_preserves_tdd_and_delivery(self):
        delivery = read(PLAN / "references/delivery-and-audit.md")
        task = read(PLAN / "references/task-contract.md")
        self.assertIn("默认一轮完整计划审查", delivery)
        self.assertIn("普通实现细节不阻塞", delivery)
        self.assertIn("按功能批次独立代码审查", delivery)
        self.assertIn("每个 Task 的 TDD 与本地提交", task)
        self.assertIn("全部批次已审查", delivery)

    def test_review_and_publication_are_separate(self):
        delivery = read(PLAN / "references/delivery-and-audit.md")
        for marker in ("先自检", "完整计划", "定向复审",
                       "DRAFT", "READY", "写后核验", "禁止派工"):
            self.assertIn(marker, delivery)

    def test_semantic_cases_cover_ownership_and_resume(self):
        with EVAL.open(encoding="utf-8", newline="") as fp:
            cases = [r for r in csv.DictReader(fp) if r["id"].startswith("DPE")]
        self.assertGreaterEqual(len(cases), 8)
        self.assertEqual(len(cases), len({r["id"] for r in cases}))
        self.assertTrue({"positive", "negative", "gate", "multi-turn"}
                        <= {r["bucket"] for r in cases})


if __name__ == "__main__":
    unittest.main()
