"""检查 Markdown 结构、相对链接和项目任务的验收关系。"""

from __future__ import annotations

import argparse
import io
import re
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")


def strip_fenced_code(text: str) -> str:
    return re.sub(r"```.*?```", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)


def check_tasks(root: Path, issues: list[str]) -> None:
    docs = root / "docs"
    tasks = {p.stem: p for p in sorted((docs / "todos").glob("*.md"))}
    dependencies: dict[str, list[str]] = {}
    owners: dict[tuple[Path, str], str] = {}

    for name, path in tasks.items():
        rel = path.relative_to(root)
        body = strip_fenced_code(path.read_text(encoding="utf-8")).strip()
        state = re.match(r"^- \[([ x~-])\](?:\s|$)", body)
        if not state:
            issues.append(f"{rel} 首行任务状态应为 [ ]、[-]、[~] 或 [x]")
        elif state[1] == "x" and not (docs / "audit" / path.name).is_file():
            issues.append(f"{rel} 缺少验收报告 docs/audit/{path.name}")

        section = re.search(
            r"^## 前置[ \t]*\n(.*?)(?=^## |^继续[:：]|\Z)", body, re.M | re.S
        )
        if not section:
            issues.append(f"{rel} 缺少「## 前置」，无依赖时写「无」")
        else:
            needs = section[1].strip()
            deps = (
                []
                if needs == "无"
                else [
                    line.removeprefix("- ").strip().strip("`")
                    for line in needs.splitlines()
                    if line.strip()
                ]
            )
            dependencies[name] = deps
            if not needs:
                issues.append(f"{rel} 前置为空，无依赖时写「无」")
            for dep in deps:
                if dep not in tasks:
                    issues.append(f"{rel} 前置任务不存在：{dep}")

        binding = re.search(
            r"^(?:- )?Spec[:：][ \t]*`?(docs/specs/[^`\n]+\.md)`?[ \t]*$", body, re.M
        )
        if not binding:
            issues.append(f"{rel} 缺少 Spec 路径绑定")
            continue
        spec = (root / binding[1]).resolve()
        if not spec.is_relative_to((docs / "specs").resolve()) or not spec.is_file():
            issues.append(f"{rel} 无效 Spec：{binding[1]}")
            continue

        spec_text = strip_fenced_code(spec.read_text(encoding="utf-8"))
        defined = set(
            re.findall(r"^(?:[-*] |#{2,6} |\d+\. )?\**(AC\d+)\b", spec_text, re.M)
        )
        field = re.search(r"^(?:- )?验收[:：](.*)$", body, re.M)
        assigned = re.findall(r"\bAC\d+\b", field[1]) if field else []
        if not assigned:
            issues.append(f"{rel} 未绑定 AC")
        for ac in assigned:
            if ac not in defined:
                issues.append(f"{rel} {binding[1]} 未定义 {ac}")
            elif (spec, ac) in owners:
                issues.append(f"{rel} {ac} 已分配给 {owners[spec, ac]}")
            else:
                owners[spec, ac] = name

    try:
        TopologicalSorter(dependencies).prepare()
    except CycleError as exc:
        issues.append("前置任务循环：" + " → ".join(exc.args[1]))


def check_markdown(md_file: Path, root: Path, issues: list[str]) -> None:
    rel = md_file.relative_to(root)
    raw = md_file.read_text(encoding="utf-8", errors="replace")
    clean = strip_fenced_code(raw)

    h1_count = 0
    prev_level = 0
    for lineno, line in enumerate(clean.splitlines(), 1):
        m = re.match(r"^(#{1,6})\s+", line)
        if not m:
            continue
        level = len(m.group(1))
        if level == 1:
            h1_count += 1
        if prev_level and level > prev_level + 1:
            issues.append(
                f"[heading] {rel}:{lineno} 跳级标题 H{prev_level} -> H{level}"
            )
        prev_level = level
    if h1_count > 1 and md_file.name != "AGENTS.md":
        issues.append(f"[heading] {rel} 存在 {h1_count} 个一级标题")

    for target in LINK_RE.findall(clean):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (md_file.parent / target).resolve().exists():
            issues.append(f"[link] {rel} 断链 -> {target}")


def check_docs(root: Path, *, structure_only: bool = False) -> int:
    issues: list[str] = []
    if not root.is_dir():
        print(f"项目目录不存在：{root}")
        return 1
    docs_dir = root / "docs"

    for md in sorted(root.glob("*.md")):
        check_markdown(md, root, issues)

    if docs_dir.is_dir():
        for md in sorted(docs_dir.rglob("*.md")):
            rel = md.relative_to(root)
            if not structure_only and md.name == "README.md" and md.parent != docs_dir:
                issues.append(f"[index] {rel} 无需手动维护子目录 README 索引")
            check_markdown(md, root, issues)

    if not structure_only:
        check_tasks(root, issues)
    if issues:
        print(f"发现 {len(issues)} 项文档问题：")
        for i in issues:
            print(f"  - {i}")
        return 1

    print("标题和链接检查通过。" if structure_only else "文档结构、断链与追踪检查通过。")
    return 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path.cwd())
    parser.add_argument(
        "--structure-only", action="store_true", help="只查标题和链接，跳过目录索引和任务格式"
    )
    args = parser.parse_args()
    raise SystemExit(check_docs(args.root.resolve(), structure_only=args.structure_only))
