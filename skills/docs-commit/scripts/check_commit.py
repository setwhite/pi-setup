"""从标准输入校验一条提交信息，不修改 Git 状态。"""

import io
import re
import sys

FOOTER = "Co-Authored-By: pi <noreply@pi.dev>"


def check(message: str) -> list[str]:
    errors = []
    header, _, rest = message.rstrip().partition("\n")
    if not re.fullmatch(r"[\w-]+(?:\([^()\n]+\))?!?: \S.*", header):
        errors.append("Header 格式：type(scope): 描述，scope 可省略")
    if header.endswith((".", "。")):
        errors.append("Header 结尾不要加句号")
    limit = 30 if re.search(r"[\u3400-\u9fff]", header) else 50
    if len(header) > limit:
        errors.append(f"Header 共 {len(header)} 字符，上限 {limit}")
    if rest and not rest.startswith("\n"):
        errors.append("Header 后须空一行")
    if FOOTER not in rest.rsplit("\n\n", 1)[-1].splitlines():
        errors.append(f"末段须包含独立一行：{FOOTER}")
    return errors


if __name__ == "__main__":
    if isinstance(sys.stdin, io.TextIOWrapper):
        sys.stdin.reconfigure(encoding="utf-8")
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    problems = check(sys.stdin.read())
    for problem in problems:
        print(problem)
    sys.exit(1 if problems else 0)
