#!/usr/bin/env python3
"""Read-only inventory of a skill repository. Never executes target code.

Usage: python3 inventory.py <target-dir> [--json out.json]
Classifies every file, including hidden files and symlinks, and hashes
regular files so an audit can pin exactly what was graded.
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

EXECUTABLE_SUFFIXES = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".ts",
                       ".rb", ".pl", ".ps1", ".bat", ".cmd", ".exe", ".dll",
                       ".so", ".dylib", ".bin"}
ARCHIVE_SUFFIXES = {".zip", ".tar", ".gz", ".tgz", ".xz", ".7z", ".rar"}
CONFIG_NAMES = {"plugin.json", "marketplace.json", "hooks.json", ".mcp.json",
                "openai.yaml", "package.json", "pyproject.toml"}


def classify(path: Path, rel: str) -> str:
    parts = set(Path(rel).parts)
    name = path.name
    if name == "SKILL.md" or "references" in parts:
        return "instruction-bearing"
    if "hooks" in parts or name in CONFIG_NAMES or rel.startswith(".github/"):
        return "configuration"
    if "evals" in parts or "tests" in parts or name.startswith("test_"):
        return "test-or-eval"
    if path.suffix.lower() in EXECUTABLE_SUFFIXES or os.access(path, os.X_OK):
        return "executable"
    if path.suffix.lower() in ARCHIVE_SUFFIXES:
        return "archive"
    if path.suffix.lower() in {".md", ".txt", ".rst"}:
        return "documentation"
    return "asset"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target")
    parser.add_argument("--json", dest="json_out")
    args = parser.parse_args()
    root = Path(args.target).resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        if ".git" in dirnames:
            dirnames.remove(".git")
        dirnames.sort()
        for name in sorted(filenames):
            path = Path(dirpath) / name
            rel = path.relative_to(root).as_posix()
            entry = {"path": rel, "kind": classify(path, rel),
                     "symlink": path.is_symlink()}
            if path.is_symlink():
                entry["symlink_target"] = os.readlink(path)
            try:
                data = path.read_bytes()
                entry["bytes"] = len(data)
                entry["sha256"] = hashlib.sha256(data).hexdigest()
                if path.suffix.lower() in {".md", ".py", ".sh", ".json",
                                           ".yaml", ".yml", ".toml", ".txt"}:
                    entry["lines"] = data.count(b"\n") + (1 if data else 0)
            except OSError as exc:
                entry["error"] = str(exc)
            files.append(entry)
    skills = sorted({str(Path(f["path"]).parent) for f in files
                     if Path(f["path"]).name == "SKILL.md"})
    result = {"target": str(root), "file_count": len(files),
              "skill_dirs": skills, "files": files}
    text = json.dumps(result, indent=2)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
