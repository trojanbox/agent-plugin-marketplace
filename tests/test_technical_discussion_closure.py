"""Static regression guards for technical discussion maturity and phase boundaries."""
from __future__ import annotations

import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "plugins/development"
DISCUSSION = DEV / "skills/github-discussion-facilitator"
SPEC = DEV / "skills/github-spec"
ROUTES = ROOT / "plugins/ai-workflow/skills/skill-system-design/references/semantic-routing-regression.csv"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TechnicalDiscussionClosureTests(unittest.TestCase):
    def test_design_is_owned_by_discussion(self):
        skill = read(DISCUSSION / "SKILL.md")
        policy = read(DEV / "shared/github-core/references/collaboration-policy.md")
        design = read(DISCUSSION / "references/technical-solution.md")
        for marker in ("技术设计与收敛责任", "无用户待决项时继续自主设计",
                       "references/technical-solution.md", "双重收口与授权 Gate"):
            self.assertIn(marker, skill)
        for marker in ("technical_decision", "事实调查", "DECISION_REQUIRED",
                       "高传播本身不构成提问理由", "不得引入新需求"):
            self.assertIn(marker, policy)
        for marker in ("请求/响应与错误结构", "锁顺序", "部分成功",
                       "结果不确定", "默认分支", "消费者", "独立技术闭环审查"):
            self.assertIn(marker, design)

    def test_technical_decisions_are_persisted_and_inherited(self):
        issue = read(DISCUSSION / "references/issue-recording.md")
        evidence = read(DISCUSSION / "references/evidence-and-decision-model.md")
        integrity = read(SPEC / "references/source-and-integrity.md")
        self.assertIn("自主技术设计记录", issue)
        self.assertIn("technical_decision", issue)
        self.assertIn("T-xxx 不增加用户待答计数", issue)
        self.assertIn("技术方案就绪：yes / no", issue)
        self.assertIn("D-xxx / T-xxx", evidence)
        self.assertIn("T-001 | 自主技术合同", integrity)
        self.assertIn("把自主技术决定冒充用户确认", integrity)

    def test_dual_gate_and_validation_boundary(self):
        closure = read(DISCUSSION / "references/closure-and-spec-gate.md")
        design = read(DISCUSSION / "references/technical-solution.md")
        spec = read(SPEC / "SKILL.md")
        self.assertIn("用户决策就绪", closure)
        self.assertIn("技术方案就绪", closure)
        self.assertIn("两者均满足才允许进入 ready_for_spec", closure)
        self.assertIn("预授权创建结论均不能替代技术收口", closure)
        self.assertIn("不能把问题本身当“同意创建”", closure)
        self.assertIn("gap / blocked / validation_pending / not_applicable", design)
        self.assertIn("若事实不明会导致方案不可选，则属于 blocked", design)
        self.assertIn("创建授权不豁免技术方案就绪检查", spec)
        self.assertIn("重大技术设计缺口返回 github-discussion-facilitator", spec)
        self.assertIn("不强制补建讨论", spec)

    def test_downstream_cannot_bypass_maturity(self):
        for name in ("github-development-plan-generator", "github-business-test-plan-generator",
                     "github-technical-test-plan-generator"):
            source = read(DEV / f"skills/{name}/SKILL.md")
            self.assertIn("双重收口", source)
            self.assertIn("阻塞技术", source)
        shared = read(DEV / "shared/testing-core/test-plan-quality-contract.md")
        self.assertIn("双重收口通过才进入", shared)
        self.assertIn("存在阻塞技术缺口时不能使用该覆盖", shared)

    def test_semantic_cases_cover_technical_maturity_and_neighbors(self):
        with ROUTES.open(encoding="utf-8", newline="") as fp:
            rows = list(csv.DictReader(fp))
        cases = {r["id"]: r for r in rows if r["id"].startswith("TSC")}
        self.assertEqual(len(cases), 18)
        self.assertEqual(len(rows), len({r["id"] for r in rows}))
        self.assertTrue({"positive", "negative", "gate", "multi-turn", "adversarial", "conflict"}
                        .issubset({r["bucket"] for r in cases.values()}))
        self.assertIn("不进入 ready_for_spec", cases["TSC003"]["expected"])
        self.assertIn("DECISION_REQUIRED", cases["TSC004"]["expected"])
        self.assertIn("validation_pending", cases["TSC006"]["expected"])
        self.assertIn("技术缺口阻塞", cases["TSC012"]["expected"])
        self.assertIn("不强制建讨论", cases["TSC016"]["expected"])


if __name__ == "__main__":
    unittest.main()
