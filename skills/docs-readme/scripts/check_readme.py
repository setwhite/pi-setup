"""README 结构校验（零第三方依赖）。

检查项：
1. 恰好一个 H1。
2. H1 后首个非空行（一句话定义）不超过 120 字符，不以 > 开头。
3. 超过 100 行时必须带目录锚点链接。
4. 必备节：Install、Usage、License（中英标题都认）。
5. License 是最后一个二级节。
6. 相对链接指向的文件存在。
7. 目录内 README.md 与 README.zh-CN.md 并存时，两版二级节数量一致。

用法：uv run python scripts/check_readme.py <文件或目录>...
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

MAX_SUMMARY = 120
TOC_MIN_LINES = 100

REQUIRED = {
    "Install": ("install", "安装"),
    "Usage": ("usage", "用法", "使用"),
    "License": ("license", "licence", "许可", "许可证"),
}

HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
LINK = re.compile(r"\]\(([^)\s]+)\)")


def fenced_flags(lines: list[str]) -> list[bool]:
    flags: list[bool] = []
    inside = False
    for line in lines:
        if line.lstrip().startswith("```"):
            flags.append(True)
            inside = not inside
            continue
        flags.append(inside)
    return flags


def plain(text: str) -> str:
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    return text.strip()


def is_chrome(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped.startswith("!["):
        return True
    return "](" in stripped and len(plain(stripped)) < 40


def headings(lines: list[str], flags: list[bool], level: int) -> list[tuple[int, str]]:
    found = []
    for index, line in enumerate(lines):
        if flags[index]:
            continue
        match = HEADING.match(line)
        if match and len(match.group(1)) == level:
            found.append((index, match.group(2).strip()))
    return found


def normalize(title: str) -> str:
    return re.sub(r"[^a-z\u4e00-\u9fff ]", "", title.lower()).strip()


def check(path: Path) -> list[str]:
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    flags = fenced_flags(lines)

    h1 = headings(lines, flags, 1)
    if len(h1) != 1:
        errors.append(f"需要恰好一个 H1，实际 {len(h1)} 个")
        return errors

    h2 = headings(lines, flags, 2)
    titles = [normalize(title) for _, title in h2]

    start = h1[0][0] + 1
    first = next((i for i in range(start, len(lines)) if not is_chrome(lines[i])), None)
    if first is None:
        errors.append("H1 之后没有一句话定义")
    else:
        summary = plain(lines[first])
        if summary.startswith(">"):
            errors.append("一句话定义不要用 > 引用块")
        if len(summary) > MAX_SUMMARY:
            errors.append(f"一句话定义 {len(summary)} 字符，上限 {MAX_SUMMARY}")

    if len(lines) > TOC_MIN_LINES and not any("](#" in line for line in lines):
        errors.append(f"{len(lines)} 行，超过 {TOC_MIN_LINES} 行但没有目录锚点链接")

    for name, aliases in REQUIRED.items():
        if not any(any(alias in title for alias in aliases) for title in titles):
            errors.append(f"缺少必备节：{name}")

    if titles and not any(alias in titles[-1] for alias in REQUIRED["License"]):
        errors.append(f"License 必须是最后一个二级节，当前最后是「{h2[-1][1]}」")

    for index, line in enumerate(lines):
        if flags[index]:
            continue
        for target in LINK.findall(line):
            if target.startswith(("http://", "https://", "mailto:", "#", "/")):
                continue
            local = unquote(target.split("#")[0].split("?")[0])
            if not local:
                continue
            if not (path.parent / local).exists():
                errors.append(f"断链：{target}")

    return errors


def check_pair(directory: Path, report: dict[Path, list[str]]) -> None:
    english = directory / "README.md"
    chinese = directory / "README.zh-CN.md"
    if not (english in report and chinese in report):
        return
    counts = []
    for path in (english, chinese):
        lines = path.read_text(encoding="utf-8").splitlines()
        counts.append(len(headings(lines, fenced_flags(lines), 2)))
    if counts[0] != counts[1]:
        report[chinese].append(f"双语节数不一致：README.md 有 {counts[0]} 个二级节，本文件有 {counts[1]} 个")


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    targets = [Path(arg) for arg in argv] or [Path(".")]
    files: list[Path] = []
    for target in targets:
        if target.is_dir():
            files.extend(sorted(target.glob("README*.md")))
        elif target.is_file():
            files.append(target)
        else:
            print(f"跳过不存在的路径：{target}")
    files = list(dict.fromkeys(files))
    if not files:
        print("没有找到 README 文件")
        return 1

    report: dict[Path, list[str]] = {path: check(path) for path in files}
    for directory in dict.fromkeys(path.parent for path in files):
        check_pair(directory, report)

    failed = 0
    for path in files:
        errors = report[path]
        if errors:
            failed += 1
            print(f"\n{path}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"{path}  通过")

    print(f"\n共 {len(files)} 个文件，{failed} 个不合格。")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
