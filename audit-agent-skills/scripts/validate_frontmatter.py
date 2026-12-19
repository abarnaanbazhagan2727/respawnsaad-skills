#!/usr/bin/env python3
"""Validate SKILL.md frontmatter against the portable core spec.

Read-only. Standard library only, with a deliberately small YAML subset
parser for the flat fields and one nested metadata map the spec defines.
Usage: python3 validate_frontmatter.py <target-dir> [--json out.json]
Exit code 1 when any skill is invalid.
"""
import argparse
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KNOWN_FIELDS = {"name", "description", "license", "compatibility",
                "metadata", "allowed-tools"}


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None, "missing opening ---"
    end = text.find("\n---", 4)
    if end == -1:
        return None, "missing closing ---"
    fields, current = {}, None
    for raw in text[4:end].splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")):
            if current is None:
                return None, f"indented line with no parent: {raw!r}"
            key, _, value = raw.strip().partition(":")
            fields[current][key.strip()] = value.strip().strip("\"'")
            continue
        key, sep, value = raw.partition(":")
        if not sep:
            return None, f"unparseable frontmatter line: {raw!r}"
        key, value = key.strip(), value.strip()
        if value:
            fields[key] = value.strip("\"'")
            current = None
        else:
            fields[key] = {}
            current = key
    body = text[end + 4:]
    return (fields, body), None


def validate(skill_md: Path, root: Path) -> dict:
    rel = skill_md.relative_to(root).as_posix()
    text = skill_md.read_text(errors="replace")
    parsed, error = parse_frontmatter(text)
    issues, warnings = [], []
    if error:
        return {"path": rel, "valid": False, "issues": [error], "warnings": []}
    fields, body = parsed
    name = fields.get("name", "")
    if not isinstance(name, str) or not (1 <= len(name) <= 64) \
            or not NAME_RE.match(name):
        issues.append(f"name invalid: {name!r}")
    if name != skill_md.parent.name:
        issues.append(f"name {name!r} does not match folder "
                      f"{skill_md.parent.name!r}")
    description = fields.get("description", "")
    if not isinstance(description, str) or not (1 <= len(description) <= 1024):
        issues.append(f"description length {len(description) if isinstance(description, str) else 'n/a'} outside 1-1024")
    compat = fields.get("compatibility", "")
    if isinstance(compat, str) and len(compat) > 500:
        issues.append("compatibility over 500 characters")
    for key in fields:
        if key not in KNOWN_FIELDS:
            warnings.append(f"non-portable field: {key}")
    body_lines = body.count("\n") + 1
    if body_lines > 500:
        warnings.append(f"body {body_lines} lines, over 500-line guidance")
    if "license" not in fields:
        warnings.append("no license field")
    return {"path": rel, "valid": not issues, "name": name,
            "description_chars": len(description) if isinstance(description, str) else 0,
            "body_lines": body_lines, "issues": issues, "warnings": warnings}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target")
    parser.add_argument("--json", dest="json_out")
    args = parser.parse_args()
    root = Path(args.target).resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2
    skills = sorted(p for p in root.rglob("SKILL.md") if ".git" not in p.parts)
    results = [validate(p, root) for p in skills]
    result = {"target": str(root), "skill_count": len(results),
              "all_valid": bool(results) and all(r["valid"] for r in results),
              "results": results}
    text = json.dumps(result, indent=2)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n")
    print(text)
    return 0 if result["all_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
