"""用两个临时 Pi 会话生成一对待盲评的回答。会调用指定模型。"""

import argparse
import json
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple


class Variant(NamedTuple):
    source: str
    skill: str
    text: str


def variant(source: str) -> Variant:
    if source == "-":
        return Variant(source, "", "")
    path = Path(source)
    if path.name not in {"AGENTS.md", "SKILL.md"}:
        raise argparse.ArgumentTypeError(f"需要 AGENTS.md、SKILL.md 或 -：{source}")
    text = path.read_text(encoding="utf-8-sig").strip()
    if not text:
        raise argparse.ArgumentTypeError(f"文件为空：{source}")
    skill = path.resolve().parent.name if path.name == "SKILL.md" else ""
    return Variant(source, skill, text)


def message_text(message: dict) -> str:
    parts = message["content"]
    if isinstance(parts, str):
        return parts
    return "\n".join(p["text"] for p in parts if p["type"] == "text")


def run(pi: str, model: str, work: Path, task: str, version: Variant) -> dict:
    # 两组使用相同路径。显式指定追加文件，避免继承本机 APPEND_SYSTEM.md。
    system = "" if version.skill else version.text
    (work / "instructions.md").write_bytes(system.encode("utf-8"))
    command = [
        pi, "--mode", "json", "--model", model, "--no-session", "--no-tools",
        "--no-extensions", "--no-mcp", "--no-approve", "--no-context-files",
        "--no-skills", "--no-prompt-templates", "--append-system-prompt", "instructions.md",
    ]
    if version.skill:
        (work / "SKILL.md").write_bytes(version.text.encode("utf-8"))
        command.extend(["--skill", "./SKILL.md"])
        task = f"/skill:{version.skill} {task}"
    # 用字节传输，避免 Windows 将模型输入的 LF 改为 CRLF。
    result = subprocess.run(
        command, cwd=work, input=task.encode("utf-8"), stdout=subprocess.PIPE, check=True
    )
    events = (json.loads(line) for line in result.stdout.split(b"\n") if line)
    messages = [e["message"] for e in events if e["type"] == "message_end"]
    users = [message_text(m) for m in messages if m["role"] == "user"]
    if version.skill and not any(u.startswith(f'<skill name="{version.skill}" ') for u in users):
        raise ValueError(f"技能未展开：{version.skill}")
    replies = [m for m in messages if m["role"] == "assistant"]
    if len(replies) != 1:
        raise ValueError("预期只有一次回答，请检查失败或重试记录")
    return replies[0]


def save(path: Path, data: dict):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, help="provider/model[:thinking]")
    parser.add_argument("request", type=Path)
    parser.add_argument("baseline", type=variant)
    parser.add_argument("candidate", type=variant)
    parser.add_argument("output", type=Path, help="尚不存在的目录")
    args = parser.parse_args(argv)
    pi = shutil.which("pi")
    # Windows 上 pi 可能是 .cmd。任务正文只走 stdin。
    if not pi or not re.fullmatch(r"[\w.-]+/[\w./:@+-]+", args.model):
        parser.error("找不到 pi 或模型名无效")
    task = args.request.read_text(encoding="utf-8-sig").strip()
    left, right = args.baseline, args.candidate
    if not task or left.text == right.text:
        parser.error("需要非空任务和两份不同的指令")
    if left.text and right.text and left.skill != right.skill:
        parser.error("请比较两个版本的 AGENTS.md 或同名技能")

    args.output.mkdir(mode=0o700)
    review = {"task": task}
    key = {}
    controls = ("provider", "model", "responseModel", "thinkingLevel")
    try:
        with TemporaryDirectory() as tmp:
            for label, version in zip("AB", random.sample([left, right], 2)):
                key[label] = {"source": version.source}
                reply = run(pi, args.model, Path(tmp), task, version)
                for field in (*controls, "usage", "stopReason"):
                    key[label][field] = reply.get(field)
                # JSON 模式下，模型报错或截断也可能返回退出码 0。
                answer = message_text(reply)
                if reply["stopReason"] != "stop" or not answer.strip():
                    raise ValueError(f"{label} 未返回完整正文：{reply['stopReason']}")
                review[label] = answer
        for field in controls:
            if key["A"][field] != key["B"][field]:
                raise ValueError(f"两次运行的 {field} 不一致")
    finally:
        save(args.output / "key.json", key)
    save(args.output / "review.json", review)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
