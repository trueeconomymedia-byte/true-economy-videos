#!/usr/bin/env python3
"""16 Dec 2026 mapfill main post: runs the unchanged make_mapfill_bar.py, then sets the headline in today's approved headline font
(TE_TITLE_FAMILY) and levels the border to 66 px on all four sides. usage: build.py DATA.json OUT_PREFIX"""
import sys, os, re, subprocess, json
D, O = sys.argv[1:3]; sys.path.insert(0, "/tmp/tev/scripts")
env = dict(os.environ); r = subprocess.run(["python3", "/tmp/tev/scripts/make_mapfill_bar.py", D, O], env=env, capture_output=True, text=True); print(r.stdout, r.stderr[-600:])
from PIL import ImageFont
s = open(O + ".svg").read(); fam = os.environ["TE_TITLE_FAMILY"]; f = os.environ["TE_TITLE_FONT"]; T = json.load(open(D))["title"]; sz = 100
while max(ImageFont.truetype(f, sz).getlength(t) for t in T) > 948: sz -= 1
sz = min(sz, 92); cap = -ImageFont.truetype(f, sz).getbbox("T", anchor="ls")[1]
y1 = 66 + cap; y2 = y1 + sz * 1.06; ys = y2 + 52
tx = re.findall(r'<text x="66" y="[^"]+" font-family="DM Sans" font-weight="700"[^>]*>.*?</text>', s); assert len(tx) == 2
for old, t, y in zip(tx, T, (y1, y2)): s = s.replace(old, f'<text x="66" y="{y:.1f}" font-family="{fam}" font-weight="700" font-size="{sz}" fill="#111111">{t}</text>')
s = re.sub(r'(<text x="66" y=")262(")', rf'\g<1>{ys:.0f}\2', s)
s = s.replace('<g id="te_footer">', '<g id="te_footer" transform="translate(0,-14)">')
def nudge(a, b, dy):   # spread the two smallest labels so they do not touch (each stays beside its own bar section)
    global s
    for t in (a, b):
        m = re.search(r'<text x="([\d.]+)" y="([\d.]+)"([^>]*)>' + re.escape(t) + "</text>", s); s = s.replace(m[0], f'<text x="{m[1]}" y="{float(m[2]) + dy:.1f}"{m[3]}>{t}</text>')
nudge("13%", "Africa, Asia, S. America", -15); nudge("6%", "Everywhere else", 13)
open(O + ".svg", "w").write(s); print("title", sz)
