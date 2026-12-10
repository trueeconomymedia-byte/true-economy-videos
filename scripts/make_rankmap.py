#!/usr/bin/env python3
"""RANKED MAP (new series, user 10 Dec 2026 22:08, from a Visual Capitalist "Europe's government debt" post): a ranked bar list of
countries on the left and the SAME colours filling a heat map on the right, each country carrying its rank number - viewers find their
country by name or on the map. Sequential heat colours (pale gold -> gold -> orange -> red -> deep red), higher = hotter.

  python3 make_rankmap.py DATA.json OUT_PREFIX      -> OUT.png (1080x1350, Facebook/Instagram/TikTok picture)

DATA: "title": ["line 1", "line 2"], "sub": "Gross government debt as % of GDP, Q2 2026", "source": "Source: ...",
      "region": [lon0, lon1, lat0, lat1]   (default Europe -11, 35, 34, 71.5)
      "unit": "%" (printed after each value; "" for none), optional "prefix": "$", "decimals": 0,
      "rows": [{"name": "Greece", "label": "Greece", "value": 141.2}, ...]   (Natural Earth names; 10-30 rows, ranked high -> low here)
      optional "note": short side note (one line, italic, under the subtitle), "reverse": true (low = hot, e.g. when lower is worse)
Exit 4 if a name is not on the map. Headline font = one of the approved headline fonts (te_headline.py)."""
import sys, os, json, subprocess, html, shutil, colorsys
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_footer import footer, pick as fpick
from te_headline import pick as hpick
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]
E = lambda t: html.escape(str(t), quote=False)
W, H, M = 1080, 1350, 56; BG = D.get("bg", "#FAF7F0"); INK = "#141414"; GREY = "#5A5A5A"; LAND = "#E6E1D8"
rows = sorted(D["rows"], key=lambda r: -r["value"]); n = len(rows)
vmax = max(r["value"] for r in rows); vmin = min(r["value"] for r in rows)
STOPS = ["#F8E4A6", "#F0C33A", "#E58A2E", "#D94437", "#8E2620"]
def hx(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def heat(v):
    t = (v - vmin) / (vmax - vmin or 1); t = 1 - t if D.get("reverse") else t
    k = min(len(STOPS) - 2, int(t * (len(STOPS) - 1))); f = t * (len(STOPS) - 1) - k
    a, b = hx(STOPS[k]), hx(STOPS[k + 1]); return "#%02X%02X%02X" % tuple(round(a[i] + (b[i] - a[i]) * f) for i in range(3))
def dark(c): r, g, b = hx(c); return 0.299 * r + 0.587 * g + 0.114 * b < 150
def fmt(v): d = D.get("decimals", 0); return f'{D.get("prefix", "")}{v:,.{d}f}'
# ---- map (behind the bars) ----
G = "/tmp/geo"
if not os.path.exists(f"{G}/node_modules/d3-geo"):
    os.makedirs(G, exist_ok=True); subprocess.run(["npm", "i", "--prefix", G, "topojson-client", "d3-geo"], check=True, capture_output=True)
shutil.copy(os.path.join(HERE, "geo_region.mjs"), f"{G}/geo_region.mjs")
MX, MY, MW, MH = 440, 610, 630, 650
lo0, lo1, la0, la1 = D.get("region", [-11, 35, 34, 71.5])
subprocess.run(["node", f"{G}/geo_region.mjs", str(MW), str(MH), str(lo0), str(lo1), str(la0), str(la1), OUT + "-geo.json",
                os.path.join(HERE, "assets", "geo", "countries-10m.json")], check=True, capture_output=True)
geo = {g["name"]: g for g in json.load(open(OUT + "-geo.json")) if g["area"] < MW * MH * 0.5}   # drop inverted/odd shapes that cover the whole box
miss = [r["name"] for r in rows if r["name"] not in geo]
if miss: print("not on the map:", miss); sys.exit(4)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>']
o.append(f'<g transform="translate({MX},{MY})">')
ranked = {r["name"]: (i + 1, r) for i, r in enumerate(rows)}
for nm, g in geo.items():
    if nm in ranked: continue
    o.append(f'<path d="{g["d"]}" fill="{LAND}" stroke="{BG}" stroke-width="0.8"/>')
for nm, (k, r) in ranked.items():
    o.append(f'<path d="{geo[nm]["d"]}" fill="{heat(r["value"])}" stroke="{BG}" stroke-width="1"/>')
for nm, (k, r) in ranked.items():
    g = geo[nm]; c = heat(r["value"]); rr = 11.5
    o.append(f'<circle cx="{g["cx"]:.1f}" cy="{g["cy"]:.1f}" r="{rr}" fill="{c}" stroke="{"#FFFFFF" if dark(c) else INK}" stroke-width="1.4"/>'
             f'<text x="{g["cx"]:.1f}" y="{g["cy"] + 4.2:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="12" '
             f'fill="{"#FFFFFF" if dark(c) else INK}">{k}</text>')
o.append('</g>')
# ---- title ----
hp, hfam = hpick("rankmap"); hw = "400" if hfam in ("DM Serif Display", "Gloock") else "700"
lines = D["title"] if isinstance(D["title"], list) else [D["title"]]; ts = 56
fnt = ImageFont.truetype(hp, ts)
while max(fnt.getlength(l) for l in lines) > W - 2 * M and ts > 40: ts -= 2; fnt = ImageFont.truetype(hp, ts)
y = M + ts * 0.9
for l in lines: o.append(f'<text x="{M}" y="{y:.0f}" font-family="{hfam}" font-weight="{hw}" font-size="{ts}" fill="{INK}">{E(l)}</text>'); y += ts * 1.08
y += 2; o.append(f'<text x="{M}" y="{y + 8:.0f}" font-family="Inter" font-size="24" fill="{GREY}">{E(D["sub"])}</text>'); y += 8
# ---- bars ----
svgf, ftop = footer(fpick("rankmap"), M, W - M, H - 36, D["source"], h=40, size=15, bleed_right=W)
top = y + 34; bot = ftop - 26; rh = (bot - top) / n; bh = min(22, rh * 0.68)
inter = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 17) if os.path.exists("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf") else None
NW = max((inter.getlength(r.get("label", r["name"])) if inter else 9 * len(r.get("label", r["name"]))) for r in rows)
NX = M + NW; CX = NX + 18; BX = CX + 14; LMAX = W - M - BX - 70
for i, r in enumerate(rows):
    cy = top + rh * (i + 0.5); c = heat(r["value"]); L = max(4, LMAX * r["value"] / vmax)
    o.append(f'<text x="{NX:.0f}" y="{cy + 6:.1f}" text-anchor="end" font-family="Inter" font-weight="600" font-size="17" fill="{INK}">{E(r.get("label", r["name"]))}</text>')
    o.append(f'<rect x="{BX:.1f}" y="{cy - bh / 2:.1f}" width="{L:.1f}" height="{bh:.1f}" rx="{bh / 2:.1f}" fill="{c}"/>')
    o.append(f'<circle cx="{CX:.1f}" cy="{cy:.1f}" r="{bh / 2 + 1:.1f}" fill="{c}" stroke="{BG}" stroke-width="2"/>'
             f'<text x="{CX:.1f}" y="{cy + 4.5:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="12.5" fill="{"#FFFFFF" if dark(c) else INK}">{i + 1}</text>')
    o.append(f'<text x="{BX + L + 8:.1f}" y="{cy + 6.5:.1f}" font-family="Inter" font-weight="800" font-size="19" fill="{INK}" '
             f'stroke="{BG}" stroke-width="5" paint-order="stroke">{fmt(r["value"])}<tspan font-size="14" font-weight="700">{E(D.get("unit", ""))}</tspan></text>')
if D.get("note"):
    o.append(f'<text x="{W - M}" y="{MY - 14}" text-anchor="end" font-family="Inter" font-style="italic" font-size="17" fill="{GREY}">{E(D["note"])}</text>')
o.append(svgf); o.append('</svg>')
open(OUT + ".svg", "w").write("\n".join(o))
subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), OUT + ".svg", "-o", OUT + ".png"], check=True)
print("ok", OUT + ".png", hfam, f"{n} rows")
