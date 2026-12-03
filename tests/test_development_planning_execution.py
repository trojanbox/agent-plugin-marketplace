"""Static regression of the small-model plan contract and lightweight execution."""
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
    def test_small_model_contract_is_restored(self):
        skill = read(PLAN / "SKILL.md")
        construction = read(PLAN / "references/plan-construction.md")
        task = read(PLAN / "references/task-contract.md")
        for marker in ("small-model-strict", "300 LOC", "16K tokens", "Split Exception"):
            self.assertIn(marker, construction)
        for marker in ("Read Before Edit", "Entry Preconditions", "Write Set",
                       "Expected Diff Shape", "Expected old failure",
                       "Behavior Cases", "### Git Commit"):
            self.assertIn(marker, task)
        self.assertIn("自包含派工评论", skill)

    def test_planner_owns_authoring_and_delegates_only_facts(self):
        skill = read(PLAN / "SKILL.md")
        self.assertIn("自行编写", skill)
        self.assertIn("仅按需委派轻量事实调查", skill)
        self.assertIn("不委派计划编写", skill)
        self.assertNotIn("references/planning-execution.md", skill)
        self.assertFalse((PLAN / "references/planning-execution.md").exists())

    def test_direct_and_plan_execution_are_separate(self):
        policy = read(POLICY)
        self.assertIn("不改变已冻结合同", policy)
        self.assertIn("DECISION_REQUIRED", policy)
        self.assertIn("不强制先建计划", policy)
        self.assertIn("Executor", policy)
        self.assertIn("small-model-strict", policy)

    def test_executor_does_not_code_or_review(self):
        delivery = read(PLAN / "references/delivery-and-audit.md")
        for marker in ("Executor", "Exec-developer", "DAG ready task",
                       "不编写代码", "不审查代码", "不重复运行",
                       "全部 Task", "人工审查"):
            self.assertIn(marker, delivery)
        self.assertNotIn("实施完成后安排独立 Review", delivery)
        self.assertNotIn("按功能批次独立代码审查", delivery)
        self.assertNotIn("全部批次已审查", delivery)

    def test_plan_publication_is_not_execution_authorization(self):
        delivery = read(PLAN / "references/delivery-and-audit.md")
        for marker in ("先自检", "DRAFT", "READY", "写后核验", "禁止派工",
                       "不构成开发授权"):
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
