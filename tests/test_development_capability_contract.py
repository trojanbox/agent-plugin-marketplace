"""Development v3: capability discovery, scoped execution and portable resources."""
import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "plugins/development"
PUBLIC = {
    "code-investigation", "technical-design", "implementation",
    "verification", "implementation-plan", "repository-export",
}


def read(name, relative="SKILL.md"):
    return (DEV / "skills" / name / relative).read_text(encoding="utf-8")


def runtime(*args):
    return json.loads(subprocess.run(
        ["node", "skill-runtime.js", *args, "--json"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout)


class DevelopmentCapabilityTests(unittest.TestCase):
    def test_exact_six_capabilities_no_legacy_aliases(self):
        catalog = runtime("catalog")
        self.assertEqual(
            {x["id"] for x in catalog["skills"] if x["id"].startswith("development/")},
            {"development/" + name for name in PUBLIC},
        )
        self.assertEqual(runtime("list", "development")["internalSkillCount"], 0)
        for name in PUBLIC:
            self.assertEqual(runtime("skill", "development/" + name)["skill"]["name"], name)

    def test_implementation_accepts_authorized_tasks_regardless_of_size(self):
        text = read("implementation")
        for term in ("复杂度只决定", "TDD", "真实业务闭环", "现有实现", "Git", "止损"):
            self.assertIn(term, text)
        self.assertNotIn("patch_fast_lane_eligible", text)
        self.assertNotIn("ready_for_spec", text)

    def test_contract_authority_and_change_boundaries(self):
        policy = (DEV / "shared/references/engineering-principles.md").read_text()
        for term in ("唯一权威所有者", "唯一事实源", "新增或变更关键合同", "依赖实现前", "明确授权", "既有合同直接实施", "不得擅自变更", "长期保留"):
            with self.subTest(term=term):
                self.assertIn(term, policy)
        impl = read("implementation")
        for term in ("权威合同", "缺失的关键合同", "technical-design", "暂停受影响部分", "私有实现", "不得擅自修改"):
            with self.subTest(term=term):
                self.assertIn(term, impl)

    def test_design_contract_is_concrete_and_bounded(self):
        design = read("technical-design")
        for term in ("完整签名", "模块职责", "依赖方向", "数据所有权", "一致性", "确认"):
            with self.subTest(term=term):
                self.assertIn(term, design)
        reference = read("technical-design", "references/design-and-decisions.md")
        for term in ("合同所有者", "必填", "副作用", "允许与禁止", "更简单", "现有权威载体", "无需新增"):
            with self.subTest(term=term):
                self.assertIn(term, reference)

    def test_all_consumers_preserve_contract_and_acceptance(self):
        for name in ("code-investigation", "implementation-plan", "verification"):
            with self.subTest(skill=name):
                self.assertIn("权威合同", read(name))
        self.assertIn("不得重新设计", read("implementation-plan"))
        self.assertIn("已确认合同", read("implementation-plan", "references/small-model-dispatch.md"))
        verification = read("verification")
        for term in ("缺失", "不完整", "违反合同", "未授权新增", "不得修改合同"):
            with self.subTest(term=term):
                self.assertIn(term, verification)

    def test_read_only_and_explicit_outputs(self):
        self.assertIn("默认只读", read("code-investigation"))
        self.assertIn("明确授权", read("technical-design"))
        self.assertIn("只要求方案", read("verification"))
        self.assertIn("不强制", read("implementation-plan"))

    def test_long_goal_course_correction(self):
        text = (ROOT / "plugins/ai-workflow/skills/agent-prompt-design/SKILL.md").read_text()
        for term in ("真实业务闭环", "止损", "执行进度 Issue", "上下文压缩"):
            self.assertIn(term, text)

    def test_github_triage_is_a_mode_not_a_second_skill(self):
        catalog = runtime("catalog")
        self.assertEqual({s["id"] for s in catalog["skills"] if s["id"].startswith("github/")},
                         {"github/github-issue-manager", "github/github-issue-handoff-sync"})
        manager = (ROOT / "plugins/github/skills/github-issue-manager/SKILL.md").read_text()
        self.assertIn("只查重", manager)
        self.assertIn("已关闭", manager)

    def test_relative_resources_exist(self):
        for p in DEV.glob("skills/*/SKILL.md"):
            for ref in re.findall(r"[`(]((?:references/|\.\./\.\./shared/)[\w./-]+\.(?:md|py))[`)]", p.read_text()):
                self.assertTrue((p.parent / ref).resolve().is_file(), f"{p}: {ref}")
