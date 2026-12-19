#!/usr/bin/env python3
"""Check HTML file for title, meta description, canonical, og:title/description/image. Stdlib, read-only."""
import re,sys
t=open(sys.argv[1],errors="ignore").read()
need={"title":r"<title>.+?</title>","meta description":r'name=["\']description["\']',
"canonical":r'rel=["\']canonical["\']',"og:title":r'property=["\']og:title["\']',
"og:description":r'property=["\']og:description["\']',"og:image":r'property=["\']og:image["\']'}
missing=[k for k,pat in need.items() if not re.search(pat,t,re.I|re.S)]
print("FAIL missing "+", ".join(missing) if missing else "PASS title/meta/canonical/OG present")
sys.exit(1 if missing else 0)
