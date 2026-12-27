#!/usr/bin/env python3
"""27 Dec 2026 mapfill main post (Japan by age): mapfill_bar_jp.py (copy of the saved map + 100% bar builder), then the headline in
today's approved headline font (TE_TITLE_FAMILY) with the picked headline bar (te_headbar) and the subheading lined up with it.
usage: build.py DATA.json OUT_PREFIX BAR"""
import sys, os, re, subprocess, json
D, O, BAR = sys.argv[1:4]; sys.path.insert(0, "/tmp/tev/scripts"); import te_headbar
H0 = os.path.dirname(os.path.abspath(__file__))
r = subprocess.run(["python3", H0 + "/mapfill_bar_jp.py", D, O], capture_output=True, text=True); print(r.stdout, r.stderr[-600:])
from PIL import ImageFont
s = open(O + ".svg").read(); fam = os.environ["TE_TITLE_FAMILY"]; f = os.environ["TE_TITLE_FONT"]; T = json.load(open(D))["title"]
sp = te_headbar.spec(BAR); x = 66 + (sp["t"] + sp["gap"] if sp["kind"] == "left" else 0); top = 66 + (sp["t"] + sp["gap"] if sp["kind"] == "top" else 0)
sz = 92
while max(ImageFont.truetype(f, sz).getlength(t) for t in T if t) > 1014 - x: sz -= 1
cap = -ImageFont.truetype(f, sz).getbbox("T", anchor="ls")[1]; y1 = top + cap; y2 = y1 + sz * 1.06 if T[1] else y1
tx = re.findall(r'<text x="66" y="[^"]+" font-family="DM Sans" font-weight="700"[^>]*>.*?</text>', s); assert len(tx) == 2, tx
for old, t, y in zip(tx, T, (y1, y2)): s = s.replace(old, f'<text x="{x:.0f}" y="{y:.1f}" font-family="{fam}" font-weight="700" font-size="{sz}" fill="#111111">{t}</text>')
s, n = re.subn(r'<text x="66" y="262"', f'<text x="{x:.0f}" y="{y2 + 50:.0f}"', s); assert n == 1
s = s.replace('<g id="te_footer"', te_headbar.svg(BAR, 66, 66 if sp["kind"] == "left" else 66, round(y2 + 3)) + '<g id="te_footer"', 1)
open(O + ".svg", "w").write(s); subprocess.run(["rsvg-convert", O + ".svg", "-o", O + ".png"], check=True)
subprocess.run(["rsvg-convert", "-w", "1638", O + ".svg", "-o", O + "-2x.png"], check=True); print("title", sz, fam, BAR)
