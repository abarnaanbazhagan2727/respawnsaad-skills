#!/usr/bin/env python3
"""92/100 fail-closed gate. Usage: score_gate.py total critical_failures
PASS only if total>=92 and critical_failures==0."""
import sys
total=float(sys.argv[1]); crit=int(sys.argv[2])
ok=total>=92 and crit==0
print(f"{'PASS' if ok else 'FAIL'} total={total} critical={crit} (need >=92 and 0 critical)")
sys.exit(0 if ok else 1)
