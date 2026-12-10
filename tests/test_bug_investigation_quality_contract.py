"""Contract regression for code-investigation root-cause quality gates.

These tests verify the published Skill instructions and routes; they cannot
prove that an external agent will behave correctly during a live investigation.
"""
from __future__ import annotations

import csv
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUG = ROOT / "plugins/development/skills/code-investigation"
CORE = BUG / "SKILL.md"
QUALITY = BUG / "references/root-cause-quality-gates.md"
REPORT = BUG / "references/markdown-investigation-report.md"
PLUGIN = ROOT / "plugins/development/plugin.json"
BASELINE = (
    ROOT / "plugins/ai-workflow/skills/skill-system-design/"
    "references/semantic-routing-regression.csv"
)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class RootCauseQualityGateContractTest(unittest.TestCase):
    def test_core_is_bounded_and_reference_is_lazy(self) -> None:
        core,quality = read(CORE),read(QUALITY)
        self.assertLessEqual(len(core),5000)
        self.assertLessEqual(len(quality),6000)
        self.assertIn("竞争根因",core)
        self.assertIn("references/root-cause-quality-gates.md",core)
        self.assertIn("按需参考",core)
        self.assertIn("仅供",quality)
        self.assertIn("不为满足模板扩大调查范围",quality)

    def test_code_defect_and_individual_incident_are_separate(self) -> None:
        core,quality,report=read(CORE),read(QUALITY),read(REPORT)
        self.assertIn("代码级缺陷与当次事故归因分别证明",core)
        self.assertIn("代码级 confirmed，事故级 unknown/hypothesis",quality)
        self.assertIn("不能用相关性冒充因果",quality)
        self.assertIn("将“代码缺陷已确认”和“这次用户事故由该缺陷导致”分别给出结论",report)

    def test_primary_sources_and_competing_hypothesis_disproof(self) -> None:
        quality = read(QUALITY)
        for phrase in (
            "仓库/分支/Commit",
            "不能把源码的“可能执行”直接写成那次线上请求“已经执行”",
            "模板提示词不等于最终发送给模型的提示词",
            "最少足以改变决策",
            "能推翻它的观察",
            "最小下一条证据",
            "blocked",
            "不得按猜测补全链路",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, quality)

    def test_solution_review_checks_consumers_and_avoids_scope_sprawl(self) -> None:
        quality, core = read(QUALITY), read(CORE)
        for phrase in (
            "实际调用方和消费者",
            "错误传播、重试和兜底",
            "主动攻击方案",
            "修正方案及其**理由**",
            "不能写“绝无副作用”",
            "DECISION_REQUIRED",
            "不得顺手构造新功能设计",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, quality)
        self.assertIn("反例", core)

    def test_verification_levels_and_permissions_are_preserved(self) -> None:
        quality, core, report = read(QUALITY), read(CORE), read(REPORT)
        self.assertIn("源码/静态检查", quality)
        self.assertIn("函数级实际复现", quality)
        self.assertIn("Unit / Integration", quality)
        self.assertIn("真实消费终点/真实环境", quality)
        self.assertIn("跳过、无匹配、截断", quality)
        self.assertIn("不机械要求运行", quality)
        self.assertIn("调查和文档不代表已完成修复", core)
        self.assertIn("遵守环境授权", core)
        self.assertIn("非平凡方案记录已检查的影响面", report)

    def test_merged_investigation_preserves_authority_and_conditional_methods(self) -> None:
        core=read(CORE)
        for term in ("默认只读","不自动修改代码或创建文档、Issue","未确定根因不可伪装","github/github-issue-manager","reasoning/scientific-reasoning"):
            self.assertIn(term,core)
        metadata=json.loads(read(PLUGIN))
        self.assertEqual(metadata["version"],"3.0.0")
        proc=subprocess.run(["node","skill-runtime.js","skill","development/code-investigation"],cwd=ROOT,capture_output=True,text=True,check=True)
        data=json.loads(proc.stdout)["skill"]
        self.assertEqual(data["name"],"code-investigation")
        self.assertEqual(data["phase"],"research")
        self.assertEqual(data["optionalUses"],["github/github-issue-manager","reasoning/scientific-reasoning"])

    def test_regression_cases_cover_updated_evidence_gate(self) -> None:
        with BASELINE.open(encoding="utf-8", newline="") as f:
            rows = {row["id"]: row for row in csv.DictReader(f)}
        cases = {
            "RCQ001": "development/code-investigation",
            "RCQ002": "development/code-investigation",
            "RCQ003": "development/code-investigation",
            "RCQ004": "development/code-investigation",
            "RCQ005": "development/code-investigation",
            "RCQ006": "development/code-investigation",
            "RCQ007": "development/verification",
            "RCQ008": "development/code-investigation",
            "RCQ009": "development/code-investigation",
            "RCQ010": "development/code-investigation",
            "RCQ011": "product/product-research",
            "RCQ012": "development/code-investigation",
        }
        for case_id, target in cases.items():
            with self.subTest(case_id=case_id):
                self.assertIn(case_id, rows)
                self.assertIn(target, rows[case_id]["expected"])


if __name__ == "__main__":
    unittest.main()
