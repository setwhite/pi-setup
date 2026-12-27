"""离线模拟 Pi 的 JSON 事件，不调用模型。"""

import json
import sys
import unittest
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
with patch.object(sys, "path", [str(SCRIPTS), *sys.path]):
    import blind


def events(user, answer, stop="stop", model="test"):
    messages = [
        {"role": "user", "content": user},
        {
            "role": "assistant", "model": model, "stopReason": stop,
            "content": [{"type": "text", "text": answer}],
            "usage": {"totalTokens": 42},
        },
    ]
    lines = [json.dumps({"type": "message_end", "message": m}) for m in messages]
    return CompletedProcess(["pi"], 0, ("\n".join(lines) + "\n").encode("utf-8"))


class BlindTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        request = root / "task.md"
        request.write_text("原始任务\n只看结果", encoding="utf-8")
        self.out = root / "pair"
        self.source = root / "AGENTS.md"
        self.source.write_text("candidate\n第二行", encoding="utf-8")
        self.args = ["--model", "local/test", str(request), "-", str(self.source), str(self.out)]
        self.enterContext(patch.object(blind.shutil, "which", return_value="pi"))
        self.pi = self.enterContext(patch.object(blind.subprocess, "run"))

    def test_pair_and_private_key(self):
        def respond(command, *, cwd, input, **kwargs):
            self.assertIn("--no-session", command)
            self.assertIn("--no-tools", command)
            self.assertEqual(input, "原始任务\n只看结果".encode("utf-8"))
            prompt = cwd / command[command.index("--append-system-prompt") + 1]
            raw = prompt.read_bytes()
            self.assertIn(raw, (b"", "candidate\n第二行".encode("utf-8")))
            return events(input.decode("utf-8"), "candidate" if raw else "baseline")

        self.pi.side_effect = respond
        blind.main(self.args)
        review = json.loads((self.out / "review.json").read_text(encoding="utf-8"))
        key = json.loads((self.out / "key.json").read_text(encoding="utf-8"))
        self.assertEqual(set(review), {"task", "A", "B"})
        self.assertEqual({review["A"], review["B"]}, {"baseline", "candidate"})
        for label in "AB":
            expected = str(self.source) if review[label] == "candidate" else "-"
            self.assertEqual(key[label]["source"], expected)
            self.assertEqual(key[label]["usage"]["totalTokens"], 42)
        with self.assertRaises(FileExistsError):
            blind.main(self.args)
        self.assertEqual(self.pi.call_count, 2)

    def test_truncated_reply_with_zero_exit_status(self):
        self.pi.side_effect = [events("q", "first"), events("q", "partial", "length")]
        with self.assertRaisesRegex(ValueError, "length"):
            blind.main(self.args)
        self.assertFalse((self.out / "review.json").exists())
        key = json.loads((self.out / "key.json").read_text(encoding="utf-8"))
        self.assertEqual(key["B"]["stopReason"], "length")

    def test_unexpanded_skill(self):
        skill = self.source.parent / "example" / "SKILL.md"
        skill.parent.mkdir()
        skill.write_text("unrecognized", encoding="utf-8")
        self.args[4] = str(skill)
        self.pi.return_value = events("/skill:example q", "answer")
        with self.assertRaisesRegex(ValueError, "技能未展开"):
            blind.main(self.args)
        self.assertFalse((self.out / "review.json").exists())

    def test_different_models(self):
        self.pi.side_effect = [events("q", "first"), events("q", "second", model="other")]
        with self.assertRaisesRegex(ValueError, "model"):
            blind.main(self.args)
        self.assertFalse((self.out / "review.json").exists())
