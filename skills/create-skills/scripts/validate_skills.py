"""检查扁平技能目录、相对引用和全局规则。"""

from __future__ import annotations

import io
import re
import sys
from pathlib import Path

MAX_LINES = 200
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
RESOURCE = re.compile(
    r"(?<![\w/.-])((?:\.\./)+(?:[\w.-]+/)*[\w.-]+\.md"
    r"|(?:\./)?(?:references|scripts)/[\w./-]+\.[\w-]+)"
)


def check_references(md: Path, root: Path, names: set[str], errors: list[str]) -> None:
    rel = md.relative_to(root)
    skill = root / rel.parts[0]
    for number, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
        for ref in RESOURCE.findall(line):
            base = md.parent if ref.startswith("../") else skill
            if not (base / ref).is_file():
                errors.append(f"{rel}:{number} 找不到 {ref}")
        for name in re.findall(r"(?:skill://|/skill:)([a-z0-9-]+)", line):
            if name not in names:
                errors.append(f"{rel}:{number} 找不到 skill：{name}")


def validate(skills_root: Path) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    skill_files = sorted(skills_root.glob("*/SKILL.md"))
    if not skill_files:
        print(f"未在 {skills_root} 下找到任何 */SKILL.md")
        return 1

    if (skills_root / "SKILL.md").is_file():
        print("技能集合根目录含 SKILL.md，Pi 会跳过子技能。请将根技能移入独立子目录。")
        return 1

    skill_names = {sf.parent.name for sf in skill_files}

    parent = skills_root.parent
    for agents in (parent / "AGENTS.md", parent / "config/AGENTS.md"):
        if agents.is_file() and re.search(
            r"skill://|/skill:", agents.read_text(encoding="utf-8")
        ):
            errors.append(f"{agents} 不应依赖手动 skill")

    for md in sorted(skills_root.rglob("*.md")):
        check_references(md, skills_root, skill_names, errors)

    for sf in skill_files:
        rel = sf.relative_to(skills_root.parent)
        text = sf.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > MAX_LINES:
            warnings.append(
                f"[length] {rel} 共 {len(lines)} 行，超过 {MAX_LINES} 行上限，建议拆入 references/"
            )

        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"[frontmatter] {rel} 缺少 YAML frontmatter")
            continue
        fm = m.group(1)
        # 本仓库使用单行标量。完整 YAML 和加载行为由 pi 验证。
        fields = {}
        for key, value in re.findall(r"^([\w-]+):[ \t]*(.*)$", fm, re.M):
            if key in fields:
                errors.append(f"{rel} 重复字段：{key}")
            value = value.strip()
            fields[key] = (
                value if key == "disable-model-invocation" else value.strip("\"'")
            )

        name = fields.get("name", "")
        if not NAME.fullmatch(name) or len(name) > 64 or name != sf.parent.name:
            errors.append(
                f"{rel} name 必须与目录名一致，限 1–64 位小写字母、数字或单个连字符"
            )
        if not 1 <= len(fields.get("description", "")) <= 1024:
            errors.append(f"{rel} description 须为 1–1024 个字符")
        if fields.get("disable-model-invocation", "false") not in ("true", "false"):
            errors.append(f"{rel} disable-model-invocation 只能是 true 或 false")

    if warnings:
        print(f"警告（{len(warnings)}）：")
        for w in warnings:
            print(f"  - {w}")
    if errors:
        print(f"错误（{len(errors)}）：")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"校验通过：共 {len(skill_files)} 个 skill，零错误。")
    return 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    target = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd() / "skills"
    raise SystemExit(validate(target))
