#!/usr/bin/env python3
"""v3 (user 16 Dec): the v1 picture untouched (map, bar, arrows, placement) + headline bar + the two grouped labels replaced by six small ones.
usage: build_v3.py V1.svg OUT.svg"""
import sys, re
sys.path.insert(0, "/tmp/tev/scripts"); import te_headbar
from PIL import ImageFont
s = open(sys.argv[1]).read()
# headline + subtitle: bar on the left margin, text 44 px to its right
x = 66 + 12 + 44; f = "/tmp/tev/scripts/assets/fonts/headline/FrankRuhlLibre-Bold.ttf"; T = ["The UK produces 58%", "of the food it eats"]; sz = 88
while max(ImageFont.truetype(f, sz).getlength(t) for t in T) > 1014 - x: sz -= 1
cap = -ImageFont.truetype(f, sz).getbbox("T", anchor="ls")[1]; y1 = 66 + cap; y2 = y1 + sz * 1.06; n = 0
for t, y in zip(T, (y1, y2)): s, k = re.subn(r'<text x="66" y="[\d.]+"([^>]*)font-size="\d+"([^>]*)>' + re.escape(t) + "</text>", f'<text x="{x}" y="{y:.1f}"\\1font-size="{sz}"\\2>{t}</text>', s); n += k
s, k = re.subn(r'<text x="66" y="\d+"([^>]*)>(Share of food[^<]*)</text>', rf'<text x="{x}" y="{y2 + 52:.0f}"\1>\2</text>', s); n += k; assert n == 3
s = s.replace('<g id="te_footer"', te_headbar.svg("left_thick_44", 66, 66, round(y2 + 3)) + '<g id="te_footer"', 1)
# page coordinates of the 100% bar (inside the scaled chart group)
m = re.search(r'translate\(([\d.]+),([\d.]+)\) scale\(([\d.]+)\) translate\((-?[\d.]+),(-?[\d.]+)\)', s); a, b, k, c, d = map(float, m.groups())
X = lambda v: a + k * (v + c); Y = lambda v: b + k * (v + d)
R = [tuple(map(float, r)) for r in re.findall(r'<rect x="690" y="([\d.]+)" width="60" height="([\d.]+)"', s)]; assert len(R) == 4
top, bot = Y(R[0][0]), Y(R[3][0] + R[3][1]); H = bot - top; bx0, bx1 = X(690), X(750)
for t in ("13%", "Africa, Asia, S. America", "6%", "Everywhere else"): s, q = re.subn(r"<text [^>]*>" + re.escape(t) + "</text>", "", s); assert q == 1
D = [("Africa", 5), ("Asia", 4), ("South America", 4), ("Rest of Europe", 3), ("North America", 2), ("Australasia", 1)]; o = []; acc = 81; mids = []
for i, (nm, v) in enumerate(D):
    mids.append(top + H * (acc + v / 2) / 100); acc += v
    if i not in (2, 5): yy = top + H * acc / 100; o.append(f'<line x1="{bx0:.1f}" x2="{bx1:.1f}" y1="{yy:.2f}" y2="{yy:.2f}" stroke="#FAF7F0" stroke-width="1.8"/>')
P = 28; ys = [mids[0] - 4 + P * i for i in range(6)]; lx = X(778)
for (nm, v), m_, y in zip(D, mids, ys):
    o.append(f'<polyline points="{bx1 + 4:.1f},{m_:.1f} {lx - 7:.1f},{y:.1f}" fill="none" stroke="#A3978A" stroke-width="1.3"/>')
    o.append(f'<text x="{lx:.1f}" y="{y + 7.5:.1f}" font-family="DM Sans" font-weight="700" font-size="22" fill="#141414">{v}%</text><text x="{lx + 42:.1f}" y="{y + 7.5:.1f}" font-family="DM Sans" font-weight="500" font-size="21" fill="#333">{nm}</text>')
s = s.replace('<g id="te_footer"', "".join(o) + '<g id="te_footer"', 1); open(sys.argv[2], "w").write(s); print("title", sz, "bar", round(top), round(bot), "labels", [round(y) for y in ys], "mids", [round(v) for v in mids])
