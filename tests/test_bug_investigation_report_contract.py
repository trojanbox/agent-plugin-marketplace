"""Defect investigation Markdown delivery: routing, disclosure, and evidence gates."""
from __future__ import annotations

import csv
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEVELOPMENT = ROOT / "plugins/development"
BUG = DEVELOPMENT / "skills/code-investigation"
RESEARCH = DEVELOPMENT / "skills/code-investigation"
REPORT = BUG / "references/markdown-investigation-report.md"
BASELINE = (
    ROOT / "plugins/ai-workflow/skills/skill-system-design/"
    "references/semantic-routing-regression.csv"
)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class BugInvestigationReportContractTest(unittest.TestCase):
    def test_default_analysis_does_not_create_file_or_issue(self) -> None:
        skill=read(BUG/"SKILL.md")
        self.assertIn("默认只读",skill)
        self.assertIn("不自动修改代码或创建文档、Issue",skill)
        self.assertIn("已有用户/项目授权",skill)

    def test_only_explicit_report_loads_its_reference(self) -> None:
        skill,reference=read(BUG/"SKILL.md"),read(REPORT)
        self.assertIn("用户明确要求正式缺陷 Markdown 文件时读",skill)
        self.assertIn("references/markdown-investigation-report.md",skill)
        self.assertIn("仅当用户明确要求正式缺陷 Markdown 文件时使用",reference)
        self.assertIn("默认分析模式不得加载本文件",reference)
        self.assertLessEqual(len(skill),5000)
        self.assertLessEqual(len(reference),6000)

    def test_report_is_self_contained_grounded_and_download_verified(self) -> None:
        reference = read(REPORT)
        for requirement in (
            "独立可读、可转发",
            "仓库/分支/Commit",
            "## 1. 一页摘要",
            "## 2. 问题场景与边界",
            "## 3. 现有实现与调用链",
            "## 4. 缺陷逐项分析",
            "## 5. 可追溯源码与运行证据",
            "## 6. 复现与验证",
            "## 7. 永久解决方向及可能副作用",
            "## 8. 回归范围与验收标准",
            "## 9. 结论与后续决策",
            "verified_fact",
            "inference",
            "hypothesis",
            "unknown",
            "函数级复现不能冒称 E2E",
            "实际 UTF-8 Markdown 文件",
            "检查文件确实存在、非空、可读取",
            "不能凭目录名虚构",
            "回退为可直接复制的完整 Markdown 文本",
            "未触发未经授权的 Issue",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, reference)

    def test_investigation_modes_share_one_owner_and_keep_issue_authorization(self) -> None:
        skill=read(BUG/"SKILL.md")
        plugin=json.loads(read(DEVELOPMENT/"plugin.json"))
        self.assertEqual(plugin["version"],"3.0.0")
        self.assertIn("根因定位",plugin["description"])
        self.assertIn("正式源码调研报告",skill)
        self.assertIn("正式缺陷 Markdown 文件",skill)
        self.assertIn("github/github-issue-manager",skill)
        self.assertIn("已有用户/项目授权",skill)
        self.assertIn("未触发未经授权的 Issue",read(REPORT))

    def test_runtime_discovers_merged_investigation_and_report_mode(self) -> None:
        proc=subprocess.run(["node","skill-runtime.js","skill","development/code-investigation","--json"],cwd=ROOT,check=True,text=True,capture_output=True)
        discovered=json.loads(proc.stdout)["skill"]
        self.assertEqual(discovered["name"],"code-investigation")
        self.assertEqual(discovered["phase"],"research")
        self.assertIn("缺陷/调研报告",discovered["description"])
        self.assertIn("正式缺陷 Markdown 文件",read(BUG/"SKILL.md"))

    def test_semantic_regression_has_report_and_neighbor_cases(self) -> None:
        with BASELINE.open(encoding="utf-8", newline="") as handle:
            rows = {row["id"]: row for row in csv.DictReader(handle)}
        cases = {
            "MDIR001": "development/code-investigation",
            "MDIR002": "development/code-investigation",
            "MDIR003": "development/code-investigation",
            "MDIR004": "development/code-investigation",
            "MDIR005": "development/code-investigation",
            "MDIR006": "github/github-issue-manager",
            "MDIR007": "development/code-investigation",
            "MDIR008": "development/implementation",
            "MDIR009": "writing/clear-writing",
            "MDIR010": "development/code-investigation",
        }
        for case_id, expected in cases.items():
            with self.subTest(case_id=case_id):
                self.assertIn(case_id, rows)
                self.assertIn(expected, rows[case_id]["expected"])


if __name__ == "__main__":
    unittest.main()
