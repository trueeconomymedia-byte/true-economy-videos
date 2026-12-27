#!/usr/bin/env python3
"""27 Dec 2026 copy of make_mapfill_bar.py (unchanged look) that draws only Japan's main islands via geo_main.mjs (data key "box": lon/lat window).
COUNTRY IN COLOUR - MAIN STYLE "map + 100% bar" (user-approved 7 Dec 2026 on "Who owns the UK's stock market?": "Perfect").
The country's map filled with straight area-true bands (as make_mapfill.py) PLUS a 100% bar to its right split by the same shares;
a dotted arrow runs from each band's area-middle to the middle of its own bar section; labels (big % + name, long names stacked with
"\n" in the data) sit beside each bar section, vertically centred on it. The map + bar + labels block is shrunk to 90% and placed on
the VISUAL centre: horizontally centred, then nudged 22 px right and 32 px up (data keys chart_scale / chart_dx / chart_dy override).
Title, subtitle, source and logo exactly as make_mapfill.py. Same data JSON as make_mapfill.py.
  python3 make_mapfill_bar.py DATA.json OUT_PREFIX   -> OUT_PREFIX.png (1080x1350) + .svg; prints the area check and the bar check."""

import sys, os, json, subprocess, html, numpy as np
from PIL import Image
HERE = "/tmp/tev/scripts"; sys.path.insert(0, HERE)
from te_logo import logo
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]
parts = list(D["parts"]) + ([dict(D["rest"], pct=round(100 - sum(p["pct"] for p in D["parts"]), 2), rest=True)] if D.get("rest") else [])
tot = sum(p["pct"] for p in parts)
if abs(tot - 100) > 0.6: print(f"parts add to {tot}, not 100: fix the data or add a 'rest' part"); sys.exit(4)
W, H = 1080, 1350; MX, MY, MW, MH = -50, 296, int(D.get("mw", 640)), int(D.get("mh", 945))
G = "/tmp/geo"
if not os.path.exists(f"{G}/node_modules/d3-geo"):
    os.makedirs(G, exist_ok=True); subprocess.run(["npm", "i", "--prefix", G, "topojson-client", "d3-geo"], check=True, capture_output=True)
subprocess.run(["cp", os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "geo_main.mjs"), f"{G}/geo_main.mjs"], check=True)
pp = f"{OUT}.path"; subprocess.run(["node", f"{G}/geo_main.mjs", D["country"], str(MW), str(MH), os.path.abspath(pp), os.path.join(HERE, "assets", "geo", "countries-10m.json")] + [str(v) for v in D["box"]], check=True)
P = open(pp).read()
open(f"{OUT}-mask.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{MW}" height="{MH}"><path d="{P}" fill="#000"/></svg>')
subprocess.run(["rsvg-convert", "-z", "2", f"{OUT}-mask.svg", "-o", f"{OUT}-mask.png"], check=True)
m = np.asarray(Image.open(f"{OUT}-mask.png").convert("RGBA"))[..., 3].astype(float) / 255; rows = m.sum(1); cum = np.cumsum(rows) / rows.sum()
ys = np.where(rows > 0)[0]; top, bot = ys.min() / 2, (ys.max() + 1) / 2
_xs = np.where(m.max(0) > 0.5)[0]; MX = 66 + 24 - _xs.min() / 2
cuts = [top]; acc = 0
for k in parts[:-1]: acc += k["pct"] / tot; cuts.append(np.searchsorted(cum, acc) / 2)
cuts.append(bot)
def right_edge(y):
    r = m[int(min(max(y * 2, 0), m.shape[0] - 1))]; xs = np.where(r > 0.5)[0]; return (xs.max() / 2 if len(xs) else MW / 2)
E_ = lambda t: html.escape(str(t), quote=False).replace("&amp;amp;", "&amp;")
F = D.get("font", "DM Sans"); INK = "#141414"; BG = D.get("bg", "#FAF7F0")
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', '<g id="chart">', f'<defs><clipPath id="c"><path d="{P}" transform="translate({MX},{MY})"/></clipPath></defs>', '<g clip-path="url(#c)">']
for k, (y0, y1) in zip(parts, zip(cuts[:-1], cuts[1:])): o.append(f'<rect x="{MX}" y="{MY + y0:.2f}" width="{MW}" height="{y1 - y0 + 0.6:.2f}" fill="{k["col"]}"/>')
for y in cuts[1:-1]: o.append(f'<line x1="{MX}" y1="{MY + y:.2f}" x2="{MX + MW}" y2="{MY + y:.2f}" stroke="{BG}" stroke-width="3"/>')
o.append("</g>")
BX, BW = (MX + _xs.max() / 2 + float(D.get("bar_gap", 70))), 60; by0, by1 = MY + cuts[0], MY + cuts[-1]; bh = by1 - by0; yy = by0; LX = BX + BW + 28
segs = []
for k in parts:
    h = bh * k["pct"] / tot; o.append(f'<rect x="{BX}" y="{yy:.2f}" width="{BW}" height="{h:.2f}" fill="{k["col"]}"/>')
    cy = yy + h / 2
    nl = k["name"].split("\n"); cy -= (len(nl) - 1) * 15
    o.append(f'<text x="{LX}" y="{cy - 2:.1f}" font-family="{F}" font-weight="700" font-size="46" fill="{"#6B6B6B" if k.get("rest") else INK}">{k["pct"]:g}%</text>')
    for j, ln in enumerate(nl): o.append(f'<text x="{LX}" y="{cy + 32 + j * 30:.1f}" font-family="{F}" font-weight="500" font-size="25" fill="#333">{E_(ln)}</text>')
    from PIL import ImageFont as _IF
    _f = _IF.truetype(os.path.join(HERE, "assets", "fonts", "family", F.replace(" ", ""), "Bold.ttf"), 46); _g = _IF.truetype(os.path.join(HERE, "assets", "fonts", "family", F.replace(" ", ""), "Bold.ttf"), 25)
    RIGHT = max(globals().get("RIGHT", 0), LX + max([_f.getlength(f'{k["pct"]:g}%')] + [_g.getlength(ln) for ln in nl]))
    segs.append((yy, yy + h)); yy += h
for (s0, s1) in segs[:-1]: o.append(f'<line x1="{BX}" y1="{s1:.2f}" x2="{BX + BW}" y2="{s1:.2f}" stroke="{BG}" stroke-width="3"/>')
acc = 0
for k, (s0, s1) in zip(parts, segs):
    midf = acc + k["pct"] / tot / 2; acc += k["pct"] / tot
    my = np.searchsorted(cum, midf) / 2                     # the band's area-middle row
    x0, y0 = MX + right_edge(my) + 12, MY + my; x1, y1 = BX - 10, (s0 + s1) / 2
    ang = np.arctan2(y1 - y0, x1 - x0); ah = 13
    o.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="4.5" fill="{INK}"/>')
    o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1 - ah * np.cos(ang):.1f}" y2="{y1 - ah * np.sin(ang):.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="4 6"/>')
    pts = [(x1, y1), (x1 - ah * np.cos(ang) + 7 * np.sin(ang), y1 - ah * np.sin(ang) - 7 * np.cos(ang)), (x1 - ah * np.cos(ang) - 7 * np.sin(ang), y1 - ah * np.sin(ang) + 7 * np.cos(ang))]
    o.append('<polygon points="' + " ".join(f"{p:.1f},{q:.1f}" for p, q in pts) + f'" fill="{INK}"/>')
    print("link", k["name"], "map area-mid y", round(float(y0)), "-> bar mid y", round(float(y1)))
LEFT = MX + _xs.min() / 2; DX = (W - (LEFT + RIGHT)) / 2; o.append("</g>"); SC = float(os.environ.get("CHART_SCALE", D.get("chart_scale", 0.9))); CY = MY + (cuts[0] + cuts[-1]) / 2; o[1] = f'<g transform="translate({W/2 + float(os.environ.get("CHART_DX", D.get("chart_dx", 22))):.1f},{CY + float(os.environ.get("CHART_DY", D.get("chart_dy", -32))):.1f}) scale({SC}) translate({-W/2 + DX:.1f},{-CY:.1f})">'
print("centred: left", round(LEFT + DX), "right gap", round(W - RIGHT - DX))
print("bar check", [round((b1 - by0) / bh * 100, 1) for _, b1 in segs])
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
