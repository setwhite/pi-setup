"""核对通用文档检查与旧任务格式的边界。"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class DocsModeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.todo = self.root / "docs/todos/export.md"
        self.todo.parent.mkdir(parents=True)
        self.todo.write_text("# 导出待办\n", encoding="utf-8")

    def check(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).with_name("check_docs.py")),
             str(self.root), *args],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_project_without_ac_format(self):
        (self.todo.parent / "README.md").write_text("# 索引\n", encoding="utf-8")
        self.check("--structure-only")
        self.assertIn("缺少 Spec", self.check(expected=1))

    def test_broken_link_in_both_modes(self):
        self.todo.write_text("[导出](missing.md)\n", encoding="utf-8")
        for args in ((), ("--structure-only",)):
            with self.subTest(args=args):
                self.assertIn("missing.md", self.check(*args, expected=1))

    def test_legacy_binding(self):
        spec = self.root / "docs/specs/export.md"
        spec.parent.mkdir()
        spec.write_text("AC1 导出首行\n", encoding="utf-8")
        task = "- [-] 进行中\n- Spec: docs/specs/export.md\n- 验收: AC1\n\n## 前置\n无\n"
        self.todo.write_text(task, encoding="utf-8")
        self.check()
        self.todo.write_text(task.replace("AC1", "AC2"), encoding="utf-8")
        self.assertIn("未定义 AC2", self.check(expected=1))


if __name__ == "__main__":
    unittest.main()
