#!/usr/bin/env python3
"""No ALL-CAPS headlines (user, 6 Dec 2026). python3 caps_check.py FILE.svg [...]: exit 3 if any text of 36px or more is in all capitals.
Allowed: numbers, and short acronyms/brands of up to 4 letters inside a normal-case line (US, UK, AI, GDP, R&D, EU). Small labels may be caps."""
import re, sys, html
bad = []
for p in sys.argv[1:]:
    s = open(p).read()
    for m in re.finditer(r'<text[^>]*font-size="([\d.]+)"[^>]*>(.*?)</text>', s, re.S):
        size = float(m.group(1)); t = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
        letters = re.sub(r"[^A-Za-z]", "", t)
        if size >= 36 and len(letters) >= 5 and letters.isupper():
            words = [w for w in re.findall(r"[A-Za-z&]+", t)]
            if not all(len(w) <= 4 for w in words) or len(words) > 2: bad.append((p, size, t))
for p, size, t in bad: print(f"ALL CAPS headline in {p} ({size:.0f}px): {t!r} -> write it in normal case")
sys.exit(3 if bad else 0)
