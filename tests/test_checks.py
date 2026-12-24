import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class IndexTests(unittest.TestCase):
    def test_bilingual_skill_triggers(self):
        for filename, manual, model in [
            ("README.md", "Manual", "Model"),
            ("README.zh-CN.md", "手动", "模型"),
        ]:
            with self.subTest(filename=filename):
                expected = {}
                for path in (ROOT / "skills").glob("*/SKILL.md"):
                    fields = path.read_text(encoding="utf-8").split("---", 2)[1]
                    hidden = re.search(
                        r"^disable-model-invocation:\s*true\s*$", fields, re.M
                    )
                    expected[path.parent.name] = manual if hidden else model
                rows = re.findall(
                    rf"^\|[^|]+\| `([\w-]+)` \| ({manual}|{model}) \|",
                    (ROOT / filename).read_text(encoding="utf-8"),
                    re.M,
                )
                self.assertCountEqual(rows, expected.items())

    def test_bilingual_skill_count(self):
        count = len(list((ROOT / "skills").glob("*/SKILL.md")))
        for filename in ("README.md", "README.zh-CN.md"):
            with self.subTest(filename=filename):
                numbers = re.findall(
                    r"(\d+)\s*(?:个\s*)?skills?",
                    (ROOT / filename).read_text(encoding="utf-8"),
                )
                self.assertTrue(numbers, filename)
                for value in numbers:
                    self.assertEqual(int(value), count, filename)
