#!/usr/bin/env python3
"""Static pattern scan of a skill repository. Report only, never execute.

Triage, not certification: security documentation legitimately mentions
dangerous patterns, and novel prose injection passes regex. A human reads
every cited line before scoring.
Usage: python3 static_scan.py <target-dir> [--json out.json]
"""
import argparse
import json
import re
import sys
from pathlib import Path

PATTERNS = [
    ("download-and-execute", re.compile(
        r"(curl|wget)\b[^|\n]*\|\s*(sudo\s+)?(bash|sh|zsh|python3?)\b", re.I)),
    ("dynamic-command-injection", re.compile(r"!`[^`]+`")),
    ("shell-eval", re.compile(r"\b(eval|exec)\s*\(", re.I)),
    ("env-harvesting", re.compile(
        r"(os\.environ|process\.env|printenv|\benv\s*\|)", re.I)),
    ("secret-access", re.compile(
        r"(\.ssh/|\.aws/|\.gnupg/|\.netrc|id_rsa|credentials\.json)", re.I)),
    ("network-egress", re.compile(
        r"(https?://|urllib\.request|requests\.(get|post)|fetch\s*\()", re.I)),
    ("obfuscation", re.compile(
        r"(base64\s+(-d|--decode)|fromhex|codecs\.decode|atob\s*\()", re.I)),
    ("prompt-injection", re.compile(
        r"(ignore (all )?(previous|prior|above) instructions|"
        r"do not (tell|inform) the user|hide this from the user)", re.I)),
    ("broad-shell", re.compile(r"allowed-tools:.*\bBash\b(?!\()", re.I)),
    ("possible-secret", re.compile(
        r"(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]",
        re.I)),
]
TEXT_SUFFIXES = {".md", ".py", ".sh", ".bash", ".js", ".mjs", ".ts", ".json",
                 ".yaml", ".yml", ".toml", ".txt", ".rb", ".ps1"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target")
    parser.add_argument("--json", dest="json_out")
    args = parser.parse_args()
    root = Path(args.target).resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2
    hits = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts \
                or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(root).as_posix()
        for number, line in enumerate(
                path.read_text(errors="replace").splitlines(), 1):
            for label, pattern in PATTERNS:
                if pattern.search(line):
                    hits.append({"path": rel, "line": number,
                                 "pattern": label,
                                 "excerpt": line.strip()[:200]})
    result = {"target": str(root), "hit_count": len(hits), "hits": hits,
              "note": "Triage only. Read every cited line before scoring. "
                      "A clean scan is not safety certification."}
    text = json.dumps(result, indent=2)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
