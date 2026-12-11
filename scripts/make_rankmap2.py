#!/usr/bin/env python3
"""RANKED MAP - six layout variations (user 11 Dec 2026 01:15: the first sample looked too close to the Visual Capitalist post; wants 6
variations to pick a new default from). Same DATA as make_rankmap.py.
  python3 make_rankmap2.py DATA.json OUT_PREFIX --layout A|B|C|D|E|F
A map hero + two-column ranked table   B tile map (one square per country, value inside)   C values written on the map + legend
D map + dot scale (every country on one number line)   E dark: big map, slim ranked list on the right   F ranked columns + map inset"""
import sys, os, json, subprocess, html, shutil
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_footer import footer, pick as fpick
from te_headline import pick as hpick
a = sys.argv[1:]; D = json.load(open(a[0])); OUT = a[1]; LAY = a[a.index("--layout") + 1] if "--layout" in a else "A"
E = lambda t: html.escape(str(t), quote=False)
W, H, M = 1080, 1350, 56
DARK = LAY == "E"; BG = "#141414" if DARK else D.get("bg", "#FAF7F0"); INK = "#F4F1EA" if DARK else "#141414"
GREY = "#A8A39A" if DARK else "#5A5A5A"; LAND = "#2A2A2A" if DARK else "#E6E1D8"; EDGE = BG
rows = sorted(D["rows"], key=lambda r: -r["value"]); n = len(rows); rank = {r["name"]: i + 1 for i, r in enumerate(rows)}
vmax = max(r["value"] for r in rows); vmin = min(r["value"] for r in rows)
STOPS = ["#F8E4A6", "#F0C33A", "#E58A2E", "#D94437", "#8E2620"]
def hx(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def heat(v):
    t = (v - vmin) / (vmax - vmin or 1); t = 1 - t if D.get("reverse") else t
    k = min(len(STOPS) - 2, int(t * (len(STOPS) - 1))); f = t * (len(STOPS) - 1) - k
    x, y = hx(STOPS[k]), hx(STOPS[k + 1]); return "#%02X%02X%02X" % tuple(round(x[i] + (y[i] - x[i]) * f) for i in range(3))
def dark(c): r, g, b = hx(c); return 0.299 * r + 0.587 * g + 0.114 * b < 150
def on(c): return "#FFFFFF" if dark(c) else "#141414"
def fmt(v, unit=True): d = D.get("decimals", 0); return f'{D.get("prefix", "")}{v:,.{d}f}' + (D.get("unit", "") if unit else "")
ISO = {"Greece": "GR", "Italy": "IT", "France": "FR", "Belgium": "BE", "United Kingdom": "UK", "Spain": "ES", "Portugal": "PT", "Finland": "FI",
       "Austria": "AT", "Hungary": "HU", "Slovenia": "SI", "Poland": "PL", "Germany": "DE", "Norway": "NO", "Slovakia": "SK", "Romania": "RO",
       "Croatia": "HR", "Cyprus": "CY", "Latvia": "LV", "Malta": "MT", "Czechia": "CZ", "Lithuania": "LT", "Netherlands": "NL", "Ireland": "IE",
       "Sweden": "SE", "Bulgaria": "BG", "Luxembourg": "LU", "Denmark": "DK", "Estonia": "EE", "Switzerland": "CH", "Iceland": "IS"}
code = lambda r: ISO.get(r["name"], r["name"][:2].upper())
lab = lambda r: r.get("label", r["name"])
G = "/tmp/geo"
def geo(MW, MH):
    if not os.path.exists(f"{G}/node_modules/d3-geo"):
        os.makedirs(G, exist_ok=True); subprocess.run(["npm", "i", "--prefix", G, "topojson-client", "d3-geo"], check=True, capture_output=True)
    shutil.copy(os.path.join(HERE, "geo_region.mjs"), f"{G}/geo_region.mjs"); lo0, lo1, la0, la1 = D.get("region", [-11, 35, 34, 71.5])
    subprocess.run(["node", f"{G}/geo_region.mjs", str(MW), str(MH), str(lo0), str(lo1), str(la0), str(la1), OUT + "-geo.json",
                    os.path.join(HERE, "assets", "geo", "countries-10m.json")], check=True, capture_output=True)
    g = {x["name"]: x for x in json.load(open(OUT + "-geo.json")) if x["area"] < MW * MH * 0.5}
    miss = [r["name"] for r in rows if r["name"] not in g]
    if miss: print("not on the map:", miss); sys.exit(4)
    return g
def draw_map(o, X, Y, MW, MH, labels="rank", ring=True):
    g = geo(MW, MH); o.append(f'<g transform="translate({X},{Y})">')
    for nm, x in g.items():
        if nm not in rank: o.append(f'<path d="{x["d"]}" fill="{LAND}" stroke="{EDGE}" stroke-width="0.8"/>')
    for r in rows: o.append(f'<path d="{g[r["name"]]["d"]}" fill="{heat(r["value"])}" stroke="{EDGE}" stroke-width="1"/>')
    for r in rows:
        x = g[r["name"]]; c = heat(r["value"])
        if labels == "rank":
            o.append(f'<circle cx="{x["cx"]:.1f}" cy="{x["cy"]:.1f}" r="11" fill="{c}" stroke="{on(c)}" stroke-width="1.3"/>'
                     f'<text x="{x["cx"]:.1f}" y="{x["cy"] + 4.2:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="12" fill="{on(c)}">{rank[r["name"]]}</text>')
        elif labels == "value":
            small = x["area"] < 900
            col = INK if small else on(c); halo = BG if small else c
            o.append(f'<text x="{x["cx"]:.1f}" y="{x["cy"] + 6:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{15 if small else 18}" '
                     f'fill="{col}" stroke="{halo}" stroke-width="{4 if small else 0}" paint-order="stroke">{fmt(r["value"], False)}</text>')
        elif labels == "code":
            o.append(f'<text x="{x["cx"]:.1f}" y="{x["cy"] + 5:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="13" fill="{on(c)}" '
                     f'stroke="{c}" stroke-width="3" paint-order="stroke">{code(r)}</text>')
    o.append('</g>'); return g
def legend(o, x, y, w, h=14, ticks=True):
    o.append(f'<defs><linearGradient id="lg">' + "".join(f'<stop offset="{i / (len(STOPS) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(STOPS if not D.get("reverse") else STOPS[::-1])) + '</linearGradient></defs>')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="url(#lg)"/>')
    if ticks:
        o.append(f'<text x="{x}" y="{y + h + 20}" font-family="Inter" font-weight="700" font-size="16" fill="{GREY}">{fmt(vmin)}</text>')
        o.append(f'<text x="{x + w}" y="{y + h + 20}" text-anchor="end" font-family="Inter" font-weight="700" font-size="16" fill="{GREY}">{fmt(vmax)}</text>')
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>']
hp, hfam = hpick("rankmap"); hw = "400" if hfam in ("DM Serif Display", "Gloock") else "700"
lines = D["title"] if isinstance(D["title"], list) else [D["title"]]; ts = 56; fnt = ImageFont.truetype(hp, ts)
centre = LAY in ("B", "C")
while max(fnt.getlength(l) for l in lines) > W - 2 * M and ts > 40: ts -= 2; fnt = ImageFont.truetype(hp, ts)
y = M + ts * 0.9; tx, ta = (W / 2, "middle") if centre else (M, "start")
for l in lines: o.append(f'<text x="{tx}" y="{y:.0f}" text-anchor="{ta}" font-family="{hfam}" font-weight="{hw}" font-size="{ts}" fill="{INK}">{E(l)}</text>'); y += ts * 1.08
o.append(f'<text x="{tx}" y="{y + 8:.0f}" text-anchor="{ta}" font-family="Inter" font-size="23" fill="{GREY}">{E(D["sub"])}</text>'); y += 8
svgf, ftop = footer(fpick("rankmap"), M, W - M, H - 36, D["source"], h=40, size=15, bleed_right=W, **({"ink": INK, "muted": GREY, "dark": True} if DARK else {}))
top = y + 30
if LAY == "A":   # map hero + two-column table
    MH = 560; draw_map(o, M - 10, top, W - 2 * M + 20, MH, "rank")
    t0 = top + MH + 24; half = (n + 1) // 2; rh = (ftop - 20 - t0) / half; cw = (W - 2 * M - 40) / 2
    for i, r in enumerate(rows):
        col, k = divmod(i, half); x = M + col * (cw + 40); cy = t0 + rh * (k + 0.5); c = heat(r["value"])
        o.append(f'<rect x="{x}" y="{cy - rh / 2 + 2:.1f}" width="{cw:.1f}" height="{rh - 4:.1f}" rx="6" fill="{c}" opacity="0.22"/>')
        o.append(f'<circle cx="{x + 18}" cy="{cy:.1f}" r="12" fill="{c}"/><text x="{x + 18}" y="{cy + 4.5:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="12.5" fill="{on(c)}">{i + 1}</text>')
        o.append(f'<text x="{x + 42}" y="{cy + 6:.1f}" font-family="Inter" font-weight="600" font-size="18" fill="{INK}">{E(lab(r))}</text>')
        o.append(f'<text x="{x + cw - 12:.1f}" y="{cy + 6.5:.1f}" text-anchor="end" font-family="Inter" font-weight="800" font-size="19" fill="{INK}">{fmt(r["value"])}</text>')
elif LAY == "B":   # tile map
    GRID = {"NO": (4, 0), "SE": (5, 0), "FI": (6, 0), "EE": (7, 0), "IE": (0, 1), "UK": (1, 1), "DK": (4, 1), "LV": (7, 1), "BE": (1, 2), "NL": (2, 2),
            "DE": (3, 2), "PL": (4, 2), "LT": (6, 2), "FR": (1, 3), "LU": (2, 3), "CZ": (3, 3), "SK": (4, 3), "HU": (5, 3), "RO": (6, 3),
            "PT": (0, 4), "ES": (1, 4), "CH": (2, 4), "AT": (3, 4), "SI": (4, 4), "HR": (5, 4), "BG": (6, 4), "IT": (3, 5), "GR": (6, 5),
            "CY": (7, 5), "MT": (3, 6), "IS": (0, 0)}
    S = 116; GAP = 8; gx = (W - (8 * S + 7 * GAP)) / 2; gy = top + 40
    legend(o, W / 2 - 220, top - 4, 440)
    for r in rows:
        cx_, cy_ = GRID[code(r)]; x = gx + cx_ * (S + GAP); yy = gy + cy_ * (S + GAP); c = heat(r["value"])
        o.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{S}" height="{S}" rx="12" fill="{c}"/>')
        o.append(f'<text x="{x + 12:.1f}" y="{yy + 28:.1f}" font-family="Inter" font-weight="800" font-size="20" fill="{on(c)}">{code(r)}</text>')
        o.append(f'<text x="{x + S - 12:.1f}" y="{yy + 26:.1f}" text-anchor="end" font-family="Inter" font-weight="600" font-size="14" fill="{on(c)}" opacity="0.8">#{rank[r["name"]]}</text>')
        o.append(f'<text x="{x + S / 2:.1f}" y="{yy + S - 22:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="32" fill="{on(c)}">{fmt(r["value"], False)}<tspan font-size="18">{E(D.get("unit", ""))}</tspan></text>')
    hi, lo = rows[0], rows[-1]
    o.append(f'<text x="{W / 2}" y="{ftop - 30}" text-anchor="middle" font-family="Inter" font-size="21" fill="{GREY}">Highest: <tspan font-weight="800" fill="{INK}">{E(lab(hi))} {fmt(hi["value"])}</tspan>   ·   Lowest: <tspan font-weight="800" fill="{INK}">{E(lab(lo))} {fmt(lo["value"])}</tspan></text>')
elif LAY == "C":   # values on the map
    legend(o, W / 2 - 220, top, 440); MT = top + 50
    draw_map(o, 10, MT, W - 20, ftop - 70 - MT, "value")
    hi, lo = rows[0], rows[-1]
    o.append(f'<text x="{W / 2}" y="{ftop - 26}" text-anchor="middle" font-family="Inter" font-size="21" fill="{GREY}">Highest: <tspan font-weight="800" fill="{INK}">{E(lab(hi))} {fmt(hi["value"])}</tspan>   ·   Lowest: <tspan font-weight="800" fill="{INK}">{E(lab(lo))} {fmt(lo["value"])}</tspan></text>')
elif LAY == "D":   # map + dot scale
    MH = 560; draw_map(o, M - 10, top, W - 2 * M + 20, MH, "code")
    sy = ftop - 110; x0, x1 = M + 20, W - M - 20
    import math
    top_ = math.ceil(vmax / 20) * 20; sx = lambda v: x0 + (x1 - x0) * v / top_
    o.append(f'<line x1="{x0}" y1="{sy}" x2="{x1}" y2="{sy}" stroke="{INK}" stroke-width="2"/>')
    for t in range(0, top_ + 1, 20 if top_ <= 160 else 50):
        o.append(f'<line x1="{sx(t):.1f}" y1="{sy}" x2="{sx(t):.1f}" y2="{sy + 8}" stroke="{INK}" stroke-width="2"/><text x="{sx(t):.1f}" y="{sy + 30}" text-anchor="middle" font-family="Inter" font-size="16" fill="{GREY}">{fmt(t)}</text>')
    placed = []; R_ = 17
    for r in sorted(rows, key=lambda r: r["value"]):
        x = sx(r["value"]); lvl = 0
        while any(abs(x - px) < 2 * R_ + 2 and pl == lvl for px, pl in placed): lvl += 1
        placed.append((x, lvl)); cy = sy - R_ - 6 - lvl * (2 * R_ + 3); c = heat(r["value"])
        o.append(f'<circle cx="{x:.1f}" cy="{cy:.1f}" r="{R_}" fill="{c}" stroke="{BG}" stroke-width="2"/><text x="{x:.1f}" y="{cy + 4.5:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="12.5" fill="{on(c)}">{code(r)}</text>')
    hi, lo = rows[0], rows[-1]
    o.append(f'<text x="{x1}" y="{sy + 62}" text-anchor="end" font-family="Inter" font-size="19" fill="{GREY}">Highest <tspan font-weight="800" fill="{INK}">{E(lab(hi))} {fmt(hi["value"])}</tspan> · lowest <tspan font-weight="800" fill="{INK}">{E(lab(lo))} {fmt(lo["value"])}</tspan></text>')
elif LAY == "E":   # dark: big map + slim list on the right
    LW = 330; draw_map(o, 0, top, W - LW - M + 10, ftop - 20 - top, "rank")
    rh = (ftop - 20 - top) / n; x = W - M - LW + 20; bw = 70
    for i, r in enumerate(rows):
        cy = top + rh * (i + 0.5); c = heat(r["value"])
        o.append(f'<text x="{x}" y="{cy + 5:.1f}" font-family="Inter" font-weight="700" font-size="14" fill="{GREY}">{i + 1}</text>')
        o.append(f'<text x="{x + 26}" y="{cy + 5.5:.1f}" font-family="Inter" font-weight="600" font-size="16" fill="{INK}">{E(lab(r))}</text>')
        L = bw * r["value"] / vmax; o.append(f'<rect x="{W - M - bw - 46:.1f}" y="{cy - 5:.1f}" width="{L:.1f}" height="10" rx="5" fill="{c}"/>')
        o.append(f'<text x="{W - M}" y="{cy + 5.5:.1f}" text-anchor="end" font-family="Inter" font-weight="800" font-size="16" fill="{INK}">{fmt(r["value"])}</text>')
elif LAY == "F":   # ranked columns + map inset
    base = ftop - 70; ch = base - (top + 40); cw = (W - 2 * M) / n
    MW_, MH_ = 560, 520; draw_map(o, W - M - MW_ + 10, top + 30, MW_, MH_, "rank")
    for i, r in enumerate(rows):
        x = M + i * cw; h = ch * r["value"] / vmax; c = heat(r["value"])
        o.append(f'<rect x="{x + 2:.1f}" y="{base - h:.1f}" width="{cw - 4:.1f}" height="{h:.1f}" rx="3" fill="{c}"/>')
        o.append(f'<text x="{x + cw / 2:.1f}" y="{base - h - 8:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="13" fill="{INK}">{fmt(r["value"], False)}</text>')
        o.append(f'<text x="{x + cw / 2:.1f}" y="{base + 20:.1f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="12.5" fill="{INK}">{code(r)}</text>')
        o.append(f'<text x="{x + cw / 2:.1f}" y="{base + 38:.1f}" text-anchor="middle" font-family="Inter" font-size="11" fill="{GREY}">{i + 1}</text>')
    o.append(f'<line x1="{M}" y1="{base}" x2="{W - M}" y2="{base}" stroke="{INK}" stroke-width="1.5"/>')
o.append(svgf); o.append('</svg>')
open(OUT + ".svg", "w").write("\n".join(o))
subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), OUT + ".svg", "-o", OUT + ".png"], check=True)
print("ok", OUT + ".png", LAY, hfam)
