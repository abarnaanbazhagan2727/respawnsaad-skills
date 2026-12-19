#!/usr/bin/env python3
"""Check ffprobe JSON against Rec.709 limited-range delivery expectations. Stdlib, read-only.
Usage: ffprobe -v error -select_streams v:0 -show_streams -of json in.mp4 | python3 qc_check.py
Exit 0 pass, 1 fail with reasons."""
import json,sys
data=json.load(sys.stdin); s=(data.get("streams") or [{}])[0]
checks=[("codec_name",s.get("codec_name")=="h264"),("pix_fmt",s.get("pix_fmt")=="yuv420p"),
("color_space",s.get("color_space")=="bt709"),("color_primaries",s.get("color_primaries")=="bt709"),
("color_transfer",s.get("color_transfer")=="bt709"),("color_range",s.get("color_range")=="tv")]
bad=[f"{k}={s.get(k)!r}" for k,ok in checks if not ok]
print("FAIL "+", ".join(bad) if bad else "PASS Rec.709 limited h264 yuv420p")
sys.exit(1 if bad else 0)
