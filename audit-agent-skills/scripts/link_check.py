#!/usr/bin/env python3
"""Check relative Markdown links resolve. Read-only, no network.

External URLs are listed, never fetched: fetching untrusted links during an
audit is unnecessary egress. Verify external links separately if needed.
Usage: python3 link_check.py <target-dir> [--json out.json]
Exit code 1 when any relative link is broken.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target")
    parser.add_argument("--json", dest="json_out")
    args = parser.parse_args()
    root = Path(args.target).resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2
    broken, external = [], []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        rel = path.relative_to(root).as_posix()
        for number, line in enumerate(
                path.read_text(errors="replace").splitlines(), 1):
            for target in LINK_RE.findall(line):
                if target.startswith(("#", "mailto:")):
                    continue
                if urlparse(target).scheme in {"http", "https"}:
                    external.append({"path": rel, "line": number,
                                     "url": target})
                    continue
                clean = unquote(target.split("#")[0])
                if clean and not (path.parent / clean).exists():
                    broken.append({"path": rel, "line": number,
                                   "target": target})
    result = {"target": str(root), "broken_count": len(broken),
              "broken": broken, "external_count": len(external),
              "external": external}
    text = json.dumps(result, indent=2)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n")
    print(text)
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
