import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SKILLS = "create-skills/scripts/validate_skills.py"
DOCS = "docs-maintain/scripts/check_docs.py"
README = "docs-readme/scripts/check_readme.py"


class CheckTests(unittest.TestCase):
    def __init__(self, methodName="runTest"):
        super().__init__(methodName)
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def put(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def check(self, script, *args, error=None, stdin=""):
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", ROOT / "skills" / script, *args],
            cwd=self.root,
            input=stdin,
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(
            result.returncode, int(error is not None), result.stdout + result.stderr
        )
        if error:
            self.assertIn(error, result.stdout)

    def skill(self, name, body="", fields=""):
        self.put(
            f"skills/{name}/SKILL.md",
            f"---\nname: {name}\ndescription: 处理示例请求时使用。\n{fields}---\n{body}",
        )

    def test_sibling_skill(self):
        self.skill("plan", "读 `../design/SKILL.md`")
        self.check(SKILLS, "skills", error="design")
        self.skill("design")
        self.check(SKILLS, "skills")

    def test_scripts_in_examples_and_references(self):
        self.skill("example", "见 `references/check.md`")
        self.put(
            "skills/example/references/check.md",
            "```bash\nuv run python scripts/check.py .\n```",
        )
        self.check(SKILLS, "skills", error="check.py")
        self.put("skills/example/scripts/check.py", "")
        self.check(SKILLS, "skills")

    def test_agents_location(self):
        self.skill("example")
        self.put("config/AGENTS.md", "用 /skill:example")
        self.check(SKILLS, "skills", error="AGENTS.md")

    def test_invalid_metadata(self):
        self.skill("bad--name")
        self.check(SKILLS, "skills", error="bad--name")
        for value in ("sometimes", '"true"'):
            self.skill("other", fields=f"disable-model-invocation: {value}\n")
            self.check(SKILLS, "skills", error="disable-model-invocation")

    def test_description_need_not_match_a_phrase(self):
        self.put(
            "skills/doc/SKILL.md", "---\nname: doc\ndescription: Summarize PDFs.\n---\n"
        )
        self.check(SKILLS, "skills")

    def test_readme_pair(self):
        content = "# App\n\nFor developers\n## Install\n## Usage\n## License\n"
        self.put("README.md", content)
        self.check(README, "README.md", "README.zh-CN.md", error="README.zh-CN.md")
        self.check(README, ".", error="README.zh-CN.md")
        self.put("README.zh-CN.md", "# 应用\n给开发者\n## 安装\n## 使用\n## 许可证\n")
        self.check(README, ".")
        self.put(
            "README.md", content.replace("## Install\n## Usage", "## Usage\n## Install")
        )
        self.check(README, ".", error="顺序")

    def test_readme_toc_and_anchors(self):
        content = "# App\nFor developers\n[Install](#install)\n[License](#license)\n"
        body = "## Install\n## Usage\n## License\n" + "\n" * 100
        self.put("README.md", content + body + "```\n[Usage](#usage)\n```\n")
        self.put("README.zh-CN.md", content + "[Usage](#usage)\n" + body)
        self.check(README, ".", error="usage")
        self.put("README.md", content + "[Usage](#usage)\n" + body)
        self.check(README, ".")
        self.put(
            "README.md", content + "[Usage](#usage)\n" + body + "[broken](#missing)"
        )
        self.check(README, ".", error="#missing")

    def test_commit_message(self):
        script = "docs-commit/scripts/check_commit.py"
        footer = "Co-Authored-By: pi <noreply@pi.dev>"
        message = f"fix(ui): 修复焦点丢失\n\n保留键盘导航。\n\n{footer}\n"
        self.check(script, stdin=message)
        self.check(script, stdin=message.replace(footer, ""), error="Co-Authored-By")
        self.check(script, stdin=message.replace("丢失", "丢失。"), error="句号")
        self.check(script, stdin=message.replace("丢失", "字" * 30), error="30")
        self.check(script, stdin=message.replace("fix(ui):", "fix"), error="Header")
        self.check(script, stdin=f"feat!: {'a' * 44}\n\n{footer}", error="50")
        self.check(script, stdin=f"feat!: {'a' * 43}\n\n{footer}")

    def test_heading_line_after_code(self):
        self.put("docs/page.md", "# Title\n```\n## Example\n```\n### Details\n")
        self.check(DOCS, ".", error=":5")

    def task(self, name="login", ac="AC1", needs="无", status=" "):
        self.put(
            f"docs/todos/{name}.md",
            f"- [{status}] 登录\n- Spec: docs/specs/auth.md\n- 验收: {ac}\n\n## 前置\n{needs}\n",
        )

    def spec(self):
        self.put("docs/specs/auth.md", "## 验收\n- AC1: 允许登录\n- AC2: 允许退出\n")

    def test_task_binding(self):
        self.task()
        self.check(DOCS, ".", error="auth.md")
        self.spec()
        self.check(DOCS, ".")
        self.task(ac="AC3")
        self.check(DOCS, ".", error="AC3")
        self.task(ac="AC1")
        self.task("logout")
        self.check(DOCS, ".", error="AC1")

    def test_task_dependencies(self):
        self.spec()
        self.task(needs="- logout")
        self.check(DOCS, ".", error="logout")
        self.task("logout", "AC2", "- login")
        self.check(DOCS, ".", error="循环")
        self.task("logout", "AC2")
        self.check(DOCS, ".")

    def test_resume_note_after_dependencies(self):
        self.spec()
        self.task(status="-", needs="无\n\n继续：已实现登录，待测试")
        self.check(DOCS, ".")

    def test_task_state_and_report(self):
        self.spec()
        self.task(status="?")
        self.check(DOCS, ".", error="状态")
        self.task(status="x")
        self.check(DOCS, ".", error="audit")
        self.put("docs/audit/login.md", "验收通过")
        self.check(DOCS, ".")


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
