"""Local workspace templates, task cards and privacy checks."""

import os
from pathlib import Path
import re
import stat


KIT_DIR = Path(__file__).resolve().parent
LOG_TEMPLATES = {
    ".collab/tasks.md": "# 任务清单\n\n| 任务卡 | 执行角色 | 状态 | 交付文件 |\n"
                       "| --- | --- | --- | --- |\n",
    ".collab/dispatch-log.md": "# 派单台账\n\n| 任务卡 | 派单角色 | 接单角色 | 状态 |\n"
                              "| --- | --- | --- | --- |\n",
    ".collab/handoff.md": "# 交接记录\n\n<!-- 每次交接记录任务、相对路径、自查结果和下一棒。 -->\n",
}
EMPTY_CARD = """# 任务卡

## 目标

<描述要完成的动作和可见结果，必要时附输入文件的相对路径。>

## 交付文件

<写明交付文件的相对路径和格式。>

## 验收条件

- [ ] <写明接手人可以复核的具体条件。>
"""

SENSITIVE_PATTERNS = {
    "本机用户路径": re.compile(
        "|".join(re.escape("/" + name + "/") for name in ("Users", "home"))
        + r"""[^\s/`"'<>]+|[a-z]:\\Users\\[^\s\\`"'<>]+""",
        re.IGNORECASE,
    ),
    "邮箱": re.compile(r"\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b"),
    "手机号": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
    "凭据特征": re.compile(
        r"\b(?:sk-[\w-]{16,}|gh[pousr]_[a-zA-Z0-9]{16,}|"
        r"github_pat_[\w]{16,}|AKIA[A-Z0-9]{16}|AIza[\w-]{35}|"
        r"xox[baprs]-[\w-]{12,}|Bearer[ \t]+[\w.-]{16,})\b"
        r"|-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----",
        re.IGNORECASE,
    ),
    "疑似明文凭据": re.compile(
        r"""\b(?:[\w-]*api[_-]?key|access[_-]?token|secret[_-]?key|password)"""
        r"""["']?\s*[:=]\s*["']?[\w./+-]{8,}""",
        re.IGNORECASE,
    ),
    "私有会话链接": re.compile(r"\b(?:codex|workbuddy|gemini)://[^\s`]+", re.IGNORECASE),
}
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}


def initialize(root):
    """Create missing workspace files and return (relative path, created) pairs."""
    templates = {
        name: (KIT_DIR / name).read_text(encoding="utf-8")
        for name in (".collab/spec.md", "AGENTS.md")
    }
    templates.update(LOG_TEMPLATES)

    for directory in (root, root / ".collab"):
        if directory.is_symlink():
            raise OSError("初始化目录不能是符号链接，请指定实际目录")
        directory.mkdir(parents=True, exist_ok=True)

    results = []
    for name, template in templates.items():
        relative = Path(name)
        target = root / relative
        try:
            with target.open("x", encoding="utf-8", newline="\n") as file:
                file.write(template)
        except FileExistsError:
            if not stat.S_ISREG(target.lstat().st_mode):
                raise OSError("模板位置必须是普通文件：{}".format(relative.as_posix()))
            results.append((relative, False))
        else:
            results.append((relative, True))
    return results


def render_task_card(example=False):
    """Return a blank card or the bundled example in Markdown."""
    if example:
        return (KIT_DIR / "examples" / "task-card.md").read_text(encoding="utf-8")
    return EMPTY_CARD


def _raise_walk_error(error):
    raise error


def check_local_files(root):
    """Check local UTF-8 text, report locations, and skip binaries and caches."""
    if root.is_symlink() or not root.is_dir():
        raise OSError("请指定可读取的实际目录")

    findings = []
    for folder, directories, files in os.walk(root, onerror=_raise_walk_error):
        directory = Path(folder)
        # Record links without following them outside the workspace.
        for name in sorted(set(directories) - SKIP_DIRS):
            if (directory / name).is_symlink():
                relative = (directory / name).relative_to(root).as_posix()
                findings.append("{}: 符号链接".format(relative))
        directories[:] = [
            name for name in sorted(directories)
            if name not in SKIP_DIRS and not (directory / name).is_symlink()
        ]
        for name in sorted(files):
            path = directory / name
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                findings.append("{}: 符号链接".format(relative))
                continue
            if not stat.S_ISREG(path.stat().st_mode):
                continue
            try:
                with path.open(encoding="utf-8") as file:
                    contents = file.read()
            except UnicodeDecodeError:
                continue
            if "\x00" in contents:
                continue
            for number, line in enumerate(contents.splitlines(), start=1):
                for label, pattern in SENSITIVE_PATTERNS.items():
                    if pattern.search(line):
                        findings.append("{}:{}: {}".format(relative, number, label))
    return findings
