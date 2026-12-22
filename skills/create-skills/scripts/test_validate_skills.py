"""回归：技能集合的发现边界和两种本地资源路径。"""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from validate_skills import validate


class SkillCollectionTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "skills"
        self.skill = self.root / "demo"
        self.skill.mkdir(parents=True)
        self.header = "---\nname: demo\ndescription: 示例\n---\n"
        (self.skill / "SKILL.md").write_text(self.header, encoding="utf-8")

    def check(self, expected, reason=""):
        output = StringIO()
        with redirect_stdout(output):
            actual = validate(self.root)
        self.assertEqual(actual, expected, output.getvalue())
        self.assertIn(reason, output.getvalue())

    def test_collection_shadowed_by_root_skill(self):
        self.check(0)
        (self.root / "SKILL.md").write_text(
            self.header.replace("demo", "outer"), encoding="utf-8"
        )
        self.check(1, "跳过子技能")

    def test_same_resource_with_or_without_dot(self):
        for prefix in ("", "./"):
            with self.subTest(prefix=prefix):
                (self.skill / "SKILL.md").write_text(
                    self.header + f"读 `{prefix}references/note.md`。", encoding="utf-8"
                )
                note = self.skill / "references/note.md"
                self.check(1, "references/note.md")
                note.parent.mkdir(exist_ok=True)
                note.write_text("ok", encoding="utf-8")
                self.check(0)
                note.unlink()


if __name__ == "__main__":
    unittest.main()
