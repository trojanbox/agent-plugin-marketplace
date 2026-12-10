"""Static regression of the small-model plan contract and lightweight execution."""
from pathlib import Path
import csv
import unittest

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "plugins/development"
PLAN = DEV / "skills/implementation-plan"
POLICY = DEV / "shared/references/engineering-principles.md"
EVAL = ROOT / "plugins/ai-workflow/skills/skill-system-design/references/semantic-routing-regression.csv"


def read(path):
    return path.read_text(encoding="utf-8")


class DevelopmentPlanningExecutionTest(unittest.TestCase):
    def test_small_model_contract_remains_opt_in_and_self_contained(self):
        skill=read(PLAN/"SKILL.md")
        task=read(PLAN/"references/small-model-dispatch.md")
        self.assertIn("明确要求低成本模型",skill)
        for marker in ("Read Before Edit","Write Set","DAG","TDD Red → Green → Refactor → Regression","真实验证命令","停止条件","Git 提交","自包含"):
            self.assertIn(marker,task)

    def test_planner_preserves_contract_and_real_dependencies(self):
        task=read(PLAN/"references/small-model-dispatch.md")
        self.assertIn("跨 Task 合同由 Planner 先确定",task)
        self.assertIn("按需委派轻量事实调查",task)
        self.assertIn("DAG 只表达真实依赖",task)
        self.assertIn("共享文件",task)
        self.assertIn("串行",task)

    def test_direct_execution_does_not_require_a_plan(self):
        policy=read(POLICY)
        impl=read(DEV/"skills/implementation/SKILL.md")
        self.assertIn("不要求先创建独立规格、计划或 Issue",policy)
        self.assertIn("复杂度只决定",impl)
        self.assertIn("普通细节自主处理",impl)

    def test_explicit_dispatch_mode_preserves_lightweight_executor(self):
        task=read(PLAN/"references/small-model-dispatch.md")
        self.assertIn("Executor 仅在明确需要派工时",task)
        self.assertIn("开发者负责实现、测试和独立 Git commit",task)
        self.assertIn("主代理不默认写代码或重复 Review",task)
        self.assertIn("局部阻塞继续无依赖任务",task)

    def test_plan_publication_is_not_execution_authorization(self):
        task=read(PLAN/"references/small-model-dispatch.md")
        self.assertIn("未写完标草稿",task)
        self.assertIn("回读确认完整",task)
        self.assertIn("已发布计划不等于获得执行授权",task)

    def test_semantic_cases_cover_ownership_and_resume(self):
        with EVAL.open(encoding="utf-8", newline="") as fp:
            cases = [r for r in csv.DictReader(fp) if r["id"].startswith("DPE")]
        self.assertGreaterEqual(len(cases), 8)
        self.assertEqual(len(cases), len({r["id"] for r in cases}))
        self.assertTrue({"positive", "negative", "gate", "multi-turn"}
                        <= {r["bucket"] for r in cases})


if __name__ == "__main__":
    unittest.main()
