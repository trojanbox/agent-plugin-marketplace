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
        self.assertIn("计划阶段的内部实现细化", policy)
        self.assertIn("不改变已冻结合同", policy)
        self.assertIn("DECISION_REQUIRED", policy)
        self.assertIn("内部实现细化", skill)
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
                       "完整 Issue URL", "已核实测试命令",
                       "临时工作草稿", "不可执行", "只更新受影响",
                       "非权威", "禁止派工"):
            self.assertIn(marker, execution)

    def test_task_split_before_authoring_and_real_commands(self):
        construction = read(PLAN / "references/plan-construction.md")
        task = read(PLAN / "references/task-contract.md")
        self.assertIn("详细 Task 正文前", construction)
        self.assertIn("Split Exception", construction)
        for marker in ("拟新增", "路径占用", "现有测试入口", "局部 MySQL"):
            self.assertIn(marker, task)

    def test_review_and_publication_are_separate(self):
        delivery = read(PLAN / "references/delivery-and-audit.md")
        for marker in ("先自检", "真实完整产出", "定向复审",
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
