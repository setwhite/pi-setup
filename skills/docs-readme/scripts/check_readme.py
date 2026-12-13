"""校验双语 README 的结构、目录与链接。"""

from __future__ import annotations

import io
import re
import sys
from pathlib import Path
from urllib.parse import unquote

MAX_SUMMARY = 120
TOC_MIN_LINES = 100

SECTIONS = {
    "Install": ("install", "installation", "安装"),
    "Quick start": ("quick start", "quickstart", "快速开始", "快速上手"),
    "Why": ("why", "为什么用它", "为什么"),
    "Features": ("features", "功能", "特性"),
    "Usage": ("usage", "用法", "使用"),
    "Configuration": ("configuration", "配置"),
    "Docs": ("docs", "documentation", "文档"),
    "Contributing": ("contributing", "参与贡献", "贡献"),
    "License": ("license", "licence", "许可", "许可证"),
}
REQUIRED = ("Install", "Usage", "License")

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


def section(title: str) -> str | None:
    title = re.sub(r"[^a-z\u4e00-\u9fff ]", "", plain(title).lower()).strip()
    return next((key for key, names in SECTIONS.items() if title in names), None)


def heading_anchors(lines: list[str], flags: list[bool]) -> dict[int, str]:
    anchors = {}
    used = set()
    for i, line in enumerate(lines):
        match = HEADING.match(line)
        if flags[i] or not match:
            continue
        slug = re.sub(r"[^\w -]", "", plain(match[2]).lower()).replace(" ", "-")
        anchor = slug
        suffix = 0
        while anchor in used:
            suffix += 1
            anchor = f"{slug}-{suffix}"
        used.add(anchor)
        anchors[i] = anchor
    return anchors


def check(path: Path) -> list[str]:
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    flags = fenced_flags(lines)

    h1 = headings(lines, flags, 1)
    if len(h1) != 1:
        errors.append(f"需要恰好一个 H1，实际 {len(h1)} 个")
        return errors

    h2 = headings(lines, flags, 2)
    titles = [section(title) for _, title in h2]
    anchors = heading_anchors(lines, flags)

    start = h1[0][0] + 1
    first = next((i for i in range(start, len(lines)) if not is_chrome(lines[i])), None)
    if first is None or HEADING.match(lines[first]):
        errors.append("H1 之后没有一句话定义")
    else:
        summary = plain(lines[first])
        if summary.startswith(">"):
            errors.append("一句话定义不要用 > 引用块")
        if len(summary) > MAX_SUMMARY:
            errors.append(f"一句话定义 {len(summary)} 字符，上限 {MAX_SUMMARY}")

    if len(lines) > TOC_MIN_LINES and h2:
        toc = {
            unquote(link[1:])
            for i in range(start, h2[0][0])
            if not flags[i]
            for link in LINK.findall(lines[i])
            if link.startswith("#")
        }
        for i, _ in h2:
            if anchors[i] not in toc:
                errors.append(f"超过 {TOC_MIN_LINES} 行，目录缺少 #{anchors[i]}")

    for name in REQUIRED:
        if name not in titles:
            errors.append(f"缺少必备节：{name}")
    order = [list(SECTIONS).index(t) for t in titles if t]
    if order != sorted(order) or len(set(order)) != len(order):
        errors.append("二级节重复或顺序错误：" + " → ".join(SECTIONS))
    if titles and titles[-1] != "License":
        errors.append(f"License 必须是最后一个二级节，当前最后是「{h2[-1][1]}」")

    for index, line in enumerate(lines):
        if flags[index]:
            continue
        for target in LINK.findall(line):
            if target.startswith("#"):
                if unquote(target[1:]) not in anchors.values():
                    errors.append(f"无效锚点：{target}")
                continue
            if target.startswith(("http://", "https://", "mailto:", "/")):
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
    sections = []
    for path in (english, chinese):
        lines = path.read_text(encoding="utf-8").splitlines()
        sections.append(
            [section(t) for _, t in headings(lines, fenced_flags(lines), 2)]
        )
    if sections[0] != sections[1]:
        report[chinese].append("双语二级节数量或顺序不一致，请对照 README.md")


def main(argv: list[str]) -> int:
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    targets = [Path(arg) for arg in argv] or [Path(".")]
    files: list[Path] = []
    missing: set[Path] = set()
    for target in targets:
        if target.is_dir():
            files.extend(sorted(target.glob("README*.md")))
            for name in ("README.md", "README.zh-CN.md"):
                if not (target / name).is_file():
                    missing.add(target / name)
        elif target.is_file():
            files.append(target)
        else:
            missing.add(target)
    if missing:
        for path in sorted(missing):
            print(f"缺少文件：{path}")
        return 1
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
