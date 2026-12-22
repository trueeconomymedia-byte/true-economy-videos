#!/usr/bin/env python3
"""FLAG PATH (series flagpath, user 17 Dec 2026 "the same size with some line of arrows going between them"): a top 15/20/25 as
SAME-SIZE flags in rows of five, joined in rank order by a dotted ink line with arrowheads that snakes row to row; under each
flag: rank, country, figure and ONE short fact line. For any ranking where each country also has a fact worth reading.
  python3 make_flagpath.py DATA.json OUT_PREFIX     (DATA: see te_flags.py; rows in multiples of 5: 15, 20 or 25)"""
from te_flags import *
D = load(sys.argv[1]); rows = D["rows"]; M = 56; S = "flagpath"; cols = 5
hd, yb = head(S, D, M); ft, y1 = foot(S, D, M); o = [hd]
nr = math.ceil(len(rows) / cols); y0 = yb + 40; ch = (y1 - 4 - y0) / nr; cw = (W - 2 * M) / cols; FW = min(124, (ch - 96) / .75); FH = FW * .75
ST = f'fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-dasharray="0.1 8"'
def arrow(x, y, d): return f'<polygon points="{x:.1f},{y:.1f} {x - d * 12:.1f},{y - 6.5:.1f} {x - d * 12:.1f},{y + 6.5:.1f}" fill="{INK}"/>'
pos = []
for i in range(len(rows)):
    k, j = divmod(i, cols); c = j if k % 2 == 0 else cols - 1 - j; pos.append((M + (c + .5) * cw, y0 + k * ch + FH / 2, 1 if k % 2 == 0 else -1))
for i in range(len(rows) - 1):
    (x, y, d), (x2, y2, _) = pos[i], pos[i + 1]; a = x + d * (FW / 2 + 9)
    if y == y2: b = x2 - d * (FW / 2 + 7); o.append(f'<path d="M{a:.1f},{y:.1f} L{b - d * 12:.1f},{y:.1f}" {ST}/>'); o.append(arrow(b, y, d))
    else: o.append(f'<path d="M{a:.1f},{y:.1f} C{a + d * 58:.1f},{y:.1f} {a + d * 58:.1f},{y2:.1f} {a + d * 18:.1f},{y2:.1f}" {ST}/>'); o.append(arrow(a, y2, -d))
for i, r in enumerate(rows):
    cx, cy, d = pos[i]; base = cy + FH / 2; x0 = cx - (tw(r["name"], 19) + 32) / 2
    o.append(flag(r["code"], cx - FW / 2, cy - FH / 2, FW)); o.append(dot(x0 + 12, base + 19, 12, i + 1))
    o.append(T(x0 + 32, base + 26, r["name"], 19, INK, 600)); o.append(T(cx, base + 51, r["label"], 23, INK, 800, anchor="middle"))
    if r.get("fact"): o.append(T(cx, base + 69, r["fact"], 14.5, GREY, anchor="middle"))
o.append(ft); save("".join(o), sys.argv[2])
