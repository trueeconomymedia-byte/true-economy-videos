#!/usr/bin/env python3
"""RANKED FLAGS (series rankflags, user 17 Dec 2026; idea from a long "time to relax" country ranking - made to get comments):
15-30 countries ranked by ONE everyday measure: rank, flag, name, bar, value. Bars run light -> dark in ONE palette family;
ONE country ("highlight") is red with a bold name. Ties share a rank.
  python3 make_rankflags.py DATA.json OUT_PREFIX     (DATA: see te_flags.py; extra: "family": blue|green|gold|navy|plum|orange,
  "highlight": "United Kingdom" (optional), "reverse": true to rank low -> high)"""
from te_flags import *
D = load(sys.argv[1]); rows = D["rows"]; M = 64; S = "rankflags"
hd, yb = head(S, D, M); ft, y1 = foot(S, D, M); o = [hd]
y0 = yb + 30; rh = (y1 - 14 - y0) / len(rows); bh = min(26, rh * .72); fs = min(20, rh * .66)
X0 = M + 84 + max(tw(r["name"], fs, 700 if r["name"] == D.get("highlight") else 500) for r in rows) + 16
XM = W - M - max(tw(r["label"], fs + 1, 700) for r in rows) - 12
vals = [r["value"] for r in rows]; vmax, vmin = max(vals), min(vals); lt, mn, dk = P.FAMILIES[D.get("family", "green")]
def mix(a, b, t): A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; B = [int(b[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02X%02X%02X" % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))
rank = 0; prev = None
for i, r in enumerate(rows):
    if r["value"] != prev: rank = i + 1; prev = r["value"]
    cy = y0 + i * rh + rh / 2; hi = r["name"] == D.get("highlight"); t = (r["value"] - vmin) / (vmax - vmin or 1)
    col = P.FAMILIES["red"][1] if hi else (mix(lt, mn, t * 2) if t < .5 else mix(mn, dk, t * 2 - 1)); fw = min(32, rh * 1.05)
    o.append(T(M + 26, cy + fs * .35, rank, round(fs * .95, 1), GREY, 600, anchor="end")); o.append(flag(r["code"], M + 40, cy - fw * .375, fw))
    o.append(T(M + 84, cy + fs * .35, r["name"], round(fs, 1), INK, 700 if hi else 500))
    wd = (XM - X0) * r["value"] / vmax; o.append(f'<rect x="{X0:.1f}" y="{cy - bh / 2:.1f}" width="{wd:.1f}" height="{bh:.1f}" fill="{col}"/>')
    o.append(T(X0 + wd + 10, cy + fs * .37, r["label"], round(fs + 1, 1), INK, 700))
o.append(ft); save("".join(o), sys.argv[2])
