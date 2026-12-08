#!/usr/bin/env python3
"""COUNTRY IN COLOUR (new series, user 6 Dec 2026): a country's map filled with straight bands, one per percentage, each band covering
exactly its share of the country's AREA (cut lines found from the rasterised outline, so the picture is honest). Big two-line title,
simple subheading, labels off the right with leader lines, source bottom left, True Economy logo bottom right. Still series: Facebook and
Instagram pictures only (1080x1350), no TikTok.
  python3 make_mapfill.py DATA.json OUT_PREFIX
DATA: {"country": "United Kingdom" (Natural Earth name), "title": ["line 1", "line 2"], "sub": "...", "source": "Source: ...",
       "parts": [{"name": "Gas", "pct": 30.4, "col": "#E58A2E"}, ...]   (largest first; top band first),
       optional "rest": {"name": "Everyone else", "col": "#D9D4CB"}  -> for ONE (or few) percentages: the remainder is filled plain and labelled,
       optional "font": "DM Sans" (series font checklist), "bg": "#FAF7F0", "paper": true (paper background)}
Parts plus rest must add to 100 (+-0.6, rounding); the script refuses otherwise (exit 4). Text needing & is escaped automatically.
Prints the area check (each band's real share of the map area)."""
import sys, os, json, subprocess, html, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_logo import logo
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]
parts = list(D["parts"]) + ([dict(D["rest"], pct=round(100 - sum(p["pct"] for p in D["parts"]), 2), rest=True)] if D.get("rest") else [])
tot = sum(p["pct"] for p in parts)
if abs(tot - 100) > 0.6: print(f"parts add to {tot}, not 100: fix the data or add a 'rest' part"); sys.exit(4)
W, H = 1080, 1350; MX, MY, MW, MH = 60, 215, 620, 1010
G = "/tmp/geo"
if not os.path.exists(f"{G}/node_modules/d3-geo"):
    os.makedirs(G, exist_ok=True); subprocess.run(["npm", "i", "--prefix", G, "topojson-client", "d3-geo"], check=True, capture_output=True)
subprocess.run(["cp", os.path.join(HERE, "geo_path.mjs"), f"{G}/geo_path.mjs"], check=True)
pp = f"{OUT}.path"; subprocess.run(["node", f"{G}/geo_path.mjs", D["country"], str(MW), str(MH), os.path.abspath(pp), os.path.join(HERE, "assets", "geo", "countries-10m.json")], check=True)
P = open(pp).read()
open(f"{OUT}-mask.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{MW}" height="{MH}"><path d="{P}" fill="#000"/></svg>')
subprocess.run(["rsvg-convert", "-z", "2", f"{OUT}-mask.svg", "-o", f"{OUT}-mask.png"], check=True)
m = np.asarray(Image.open(f"{OUT}-mask.png").convert("RGBA"))[..., 3].astype(float) / 255; rows = m.sum(1); cum = np.cumsum(rows) / rows.sum()
ys = np.where(rows > 0)[0]; top, bot = ys.min() / 2, (ys.max() + 1) / 2
cuts = [top]; acc = 0
for k in parts[:-1]: acc += k["pct"] / tot; cuts.append(np.searchsorted(cum, acc) / 2)
cuts.append(bot)
def right_edge(y):
    r = m[int(min(max(y * 2, 0), m.shape[0] - 1))]; xs = np.where(r > 0.5)[0]; return (xs.max() / 2 if len(xs) else MW / 2)
E_ = lambda t: html.escape(str(t), quote=False).replace("&amp;amp;", "&amp;")
F = D.get("font", "DM Sans"); INK = "#141414"; BG = D.get("bg", "#FAF7F0")
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', f'<defs><clipPath id="c"><path d="{P}" transform="translate({MX},{MY})"/></clipPath></defs>', '<g clip-path="url(#c)">']
for k, (y0, y1) in zip(parts, zip(cuts[:-1], cuts[1:])): o.append(f'<rect x="{MX}" y="{MY + y0:.2f}" width="{MW}" height="{y1 - y0 + 0.6:.2f}" fill="{k["col"]}"/>')
for y in cuts[1:-1]: o.append(f'<line x1="{MX}" y1="{MY + y:.2f}" x2="{MX + MW}" y2="{MY + y:.2f}" stroke="{BG}" stroke-width="3"/>')
o.append("</g>")
mids = [(a + b) / 2 for a, b in zip(cuts[:-1], cuts[1:])]; LY = []; last = -1e9
for y in mids: yy = max(MY + y, last + 92); LY.append(yy); last = yy
over = LY[-1] - 1150 if LY else 0
if over > 0: LY = [y - over for y in LY]                      # keep the last label above the source line
LX = 760
for k, y, ly in zip(parts, mids, LY):
    ex = MX + right_edge(y) + 10
    o.append(f'<polyline points="{ex:.1f},{MY + y:.1f} {LX - 70:.1f},{MY + y:.1f} {LX - 18:.1f},{ly:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<text x="{LX}" y="{ly + 4:.1f}" font-family="{F}" font-weight="700" font-size="44" fill="{"#6B6B6B" if k.get("rest") else INK}">{k["pct"]:g}%</text>')
    o.append(f'<text x="{LX}" y="{ly + 36:.1f}" font-family="{F}" font-weight="500" font-size="24" fill="#333">{E_(k["name"])}</text>')
from PIL import ImageFont                                            # title as big as fits the width between equal side margins
_fd = os.path.join(HERE, "assets", "fonts", "family", F.replace(" ", ""), "Bold.ttf"); TS = 76
if os.path.exists(_fd):
    while TS > 48 and max(ImageFont.truetype(_fd, TS).getlength(t) for t in D["title"]) > W - 2 * 66: TS -= 2
o.append(f'<text x="66" y="128" font-family="{F}" font-weight="700" font-size="{TS}" fill="{INK}">{E_(D["title"][0])}</text>')
o.append(f'<text x="66" y="{128 + TS * 1.1:.0f}" font-family="{F}" font-weight="700" font-size="{TS}" fill="{INK}">{E_(D["title"][1])}</text>')
o.append(f'<text x="66" y="262" font-family="{F}" font-weight="400" font-size="28" fill="#444">{E_(D["sub"])}</text>')
if os.environ.get("TE_FOOTER"):   # one of the four fixed footers (user 8 Dec 2026, te_footer.py)
    from te_footer import footer as _tef
    o.append(_tef(os.environ["TE_FOOTER"], 66, 1014, 1298, D['source'], h=50, size=19, muted='#555', font=F, bleed_right=1080)[0])
else:
    o.append(f'<text x="66" y="1290" font-family="{F}" font-weight="400" font-size="19" fill="#555">{E_(D["source"])}</text>')
    o.append(logo(1014, 1250, 58))
open(f"{OUT}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}">' + "".join(o) + "</svg>")
subprocess.run(["rsvg-convert", f"{OUT}.svg", "-o", f"{OUT}.png"], check=True)
if D.get("paper"):
    from paperize import paperize; paperize(Image.open(f"{OUT}.png")).save(f"{OUT}.png")
chk = [round(float(cum[min(int(c * 2), len(cum) - 1)]) * 100, 1) for c in cuts[1:-1]]
print("ok", f"{OUT}.png", "| band edges at cumulative area %:", chk)
