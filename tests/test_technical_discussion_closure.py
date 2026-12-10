"""Static regression guards for technical discussion maturity and phase boundaries."""
from __future__ import annotations

import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "plugins/development"
DISCUSSION = DEV / "skills/technical-design"
SPEC = DEV / "skills/technical-design"
ROUTES = ROOT / "plugins/ai-workflow/skills/skill-system-design/references/semantic-routing-regression.csv"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TechnicalDiscussionClosureTests(unittest.TestCase):
    def test_design_resolves_only_material_decisions(self):
        s=read(DISCUSSION/"SKILL.md")
        for marker in ("实际差异","自行决定普通技术细节","实质未决选择才需要用户决定","最小真实闭环","不要求独立 Spec"):
            self.assertIn(marker,s)

    def test_decisions_preserve_evidence_and_authorization(self):
        s=read(DISCUSSION/"references/design-and-decisions.md")
        for marker in ("用户已确认决定","待验证假设","未决选择","稳定 D/T/Q 编号","替代、依赖、依据","继续同一记录"):
            self.assertIn(marker,s)

    def test_design_preserves_real_contract_checks_without_stage_gate(self):
        s=read(DISCUSSION/"references/design-and-decisions.md")
        for marker in ("数据 owner","并发/事务/幂等/失败恢复","消费者","安全边界","新证据推翻设计时先修正设计"):
            self.assertIn(marker,s)
        self.assertIn("验证未运行不自动阻塞明确的设计",s)

    def test_material_ambiguity_blocks_only_affected_work(self):
        s=read(DEV/"shared/references/engineering-principles.md")
        self.assertIn("实质未决取舍",s)
        self.assertIn("征求决定，仅暂停相关部分",s)
        self.assertIn("自主解决",s)

    def test_semantic_cases_cover_technical_maturity_and_neighbors(self):
        with ROUTES.open(encoding="utf-8", newline="") as fp:
            rows = list(csv.DictReader(fp))
        cases = {r["id"]: r for r in rows if r["id"].startswith("TSC")}
        self.assertEqual(len(cases), 18)
        self.assertEqual(len(rows), len({r["id"] for r in rows}))
        self.assertTrue({"positive", "negative", "gate", "multi-turn", "adversarial", "conflict"}
                        .issubset({r["bucket"] for r in cases.values()}))
        self.assertIn("明确实质未决事项", cases["TSC003"]["expected"])
        self.assertIn("实质未决", cases["TSC004"]["expected"])
        self.assertIn("validation_pending", cases["TSC006"]["expected"])
        self.assertIn("合同实质缺口只阻塞相关任务", cases["TSC012"]["expected"])
        self.assertIn("不强制建讨论", cases["TSC016"]["expected"])


if __name__ == "__main__":
    unittest.main()
