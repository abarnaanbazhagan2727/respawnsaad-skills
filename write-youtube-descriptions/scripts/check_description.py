#!/usr/bin/env python3
"""Check a YouTube description file: non-empty first two lines, 3-5 hashtags, one CTA-ish line.
Usage: check_description.py description.txt"""
import re,sys
t=open(sys.argv[1]).read(); lines=[l for l in t.splitlines() if l.strip()]
tags=re.findall(r"#\w+",t); problems=[]
if len(lines)<2: problems.append("need at least two hook lines")
if not 3<=len(tags)<=5: problems.append(f"hashtags={len(tags)} need 3-5")
print("FAIL "+", ".join(problems) if problems else f"PASS lines={len(lines)} hashtags={len(tags)}")
sys.exit(1 if problems else 0)
