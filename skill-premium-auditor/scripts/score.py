#!/usr/bin/env python3
"""Deterministic scoring arithmetic for an auditor-filled evidence file.

The auditor supplies evidence and sub-scores; this script only adds, caps,
and levels. It never invents points.
Usage: python3 score.py evidence.json
Evidence shape: see assets/evidence.schema.json. Caps are read from the
"hard_caps" list of integers in the evidence file.
"""
import json
import sys
from pathlib import Path

LEVELS = [(90, "Premium / flagship"), (75, "Professional"),
           (60, "Solid ordinary"), (40, "Draft"), (0, "Not publishable")]


def level(total: int) -> str:
    for floor, name in LEVELS:
        if total >= floor:
            return name
    return "Not publishable"


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: score.py evidence.json", file=sys.stderr)
        return 2
    evidence = json.loads(Path(sys.argv[1]).read_text())
    categories = evidence.get("categories", [])
    raw = 0
    maximum = 0
    for category in categories:
        points, cap = category["points"], category["max"]
        if not (0 <= points <= cap):
            print(f"error: {category.get('name')} points {points} "
                  f"outside 0-{cap}", file=sys.stderr)
            return 2
        if points and not category.get("citations"):
            print(f"error: {category.get('name')} has points but no "
                  f"citations", file=sys.stderr)
            return 2
        raw += points
        maximum += cap
    caps = sorted(evidence.get("hard_caps", []))
    final = min([raw, *caps]) if caps else raw
    print(json.dumps({
        "skill": evidence.get("skill"),
        "revision": evidence.get("revision"),
        "raw_total": raw,
        "maximum": maximum,
        "hard_caps_applied": caps,
        "final_total": final,
        "level": level(final),
        "security_verdict": evidence.get("security_verdict"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
