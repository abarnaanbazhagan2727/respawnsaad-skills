#!/usr/bin/env python3
"""Weighted ranking. Input JSON file: {"weights":{"a":2},"entries":[{"name":"X","scores":{"a":8}}]}
Scores must cover every weight; missing score = error, never invented."""
import json,sys
d=json.load(open(sys.argv[1])); w=d["weights"]
rows=[]
for e in d["entries"]:
    missing=[k for k in w if k not in e["scores"]]
    if missing: sys.exit(f"FAIL {e['name']} missing scores {missing}")
    rows.append((sum(e["scores"][k]*w[k] for k in w)/sum(w.values()),e["name"]))
for i,(score,name) in enumerate(sorted(rows,reverse=True),1): print(f"{i}. {name} {score:.2f}")
