#!/usr/bin/env python3
"""Install the checked-out workflow bundle into a target Git repository."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def git(directory, *args):
    return subprocess.check_output(
        ["git", "-C", str(directory), *args], text=True, stderr=subprocess.PIPE
    ).strip()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe(root, relative):
    path = root
    for part in Path(relative).parts:
        if part in {"..", "."} or Path(part).is_absolute():
            raise ValueError(f"路径超出安装范围：{relative}")
        path = path / part
        if path.is_symlink():
            raise ValueError(f"符号链接需人工处理：{path}")
    return path


def install(source, target, update):
    root = Path(git(target, "rev-parse", "--show-toplevel")).resolve()
    if root != target.resolve():
        raise ValueError(f"请指定目标 Git 根目录：{root}")
    revision = git(source, "rev-parse", "HEAD")
    manifest = safe(root, ".agents/workflow-skills.json")
    previous = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
    old = previous.get("files", {})
    entries = {
        f".agents/skills/{file.relative_to(source / 'skills').as_posix()}": file.read_bytes()
        for file in sorted((source / "skills").rglob("*"))
        if file.is_file() and "__pycache__" not in file.parts
    }
    expected = {name: digest(value) for name, value in entries.items()}
    if not entries:
        raise ValueError("缺少 Skill 包文件")
    if old and old != expected and not update:
        raise ValueError("已安装其他版本。确认后使用 --update")
    changes = {}
    removals = []
    for name in sorted(set(old) | set(entries)):
        path = safe(root, name)
        current = digest(path.read_bytes()) if path.exists() else None
        if current == expected.get(name):
            continue
        if current is not None and current != old.get(name):
            raise ValueError(f"已有文件与托管版本冲突：{name}")
        if name in entries:
            changes[path] = entries[name]
        else:
            removals.append(path)
    for skill in (source / "skills").iterdir():
        existing = safe(root, f".agents/skills/{skill.name}")
        if existing.exists():
            for item in existing.rglob("*"):
                relative = item.relative_to(root).as_posix()
                if item.is_symlink() or item.is_file() and relative not in expected and relative not in old:
                    raise ValueError(f"同名 Skill 含用户文件：{relative}")
    meta = {"version": "4.0", "source_commit": revision, "files": expected}
    if not changes and not removals and previous == meta:
        return {"status": "UNCHANGED", "skills": len(list((source / "skills").glob("*/SKILL.md")))}
    for path, content in changes.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    for path in removals:
        path.unlink()
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"status": "INSTALLED", "source_commit": revision, "next": "$workflow-init"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--update", action="store_true")
    options = parser.parse_args()
    try:
        print(json.dumps(install(Path(__file__).resolve().parent, options.repo, options.update), ensure_ascii=False))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"安装失败：{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
