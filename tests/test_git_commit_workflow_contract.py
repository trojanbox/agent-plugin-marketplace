import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"


class GitCommitWorkflowContractTests(unittest.TestCase):
    def test_tasks_commit_after_completion_without_implying_push(self) -> None:
        impl=(PLUGINS/"development/skills/implementation/SKILL.md").read_text()
        task=(PLUGINS/"development/skills/implementation-plan/references/small-model-dispatch.md").read_text()
        patch=(PLUGINS/"development/shared/references/workspace-patch-protocol.md").read_text()
        self.assertIn("必要验证完成后按项目规范本地 Git 提交",impl)
        self.assertIn("不自动推送/部署",impl)
        self.assertIn("独立 Git commit",task)
        self.assertIn("Write Set",task)
        self.assertIn("synthetic_local_baseline",patch)


if __name__ == "__main__":
    unittest.main()
