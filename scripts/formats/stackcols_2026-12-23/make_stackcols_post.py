#!/usr/bin/env python3
"""PER-POST COPY (23 Dec 2026 Championship): total label moved into the right-hand label column, level with the last column's top (above it, it hit the taller summer columns) and optional layer "label_col" (gold fill, dark-gold label text: gold is never small text). Otherwise identical to scripts/make_stackcols.py.
STACKED COLUMNS default look (user 8 Dec 2026, modelled on Steve Rattner's "AI hardware is now more than half of the trade deficit"):
many thin columns (24-40, monthly where the data exists), ONE story layer at the bottom in a strong colour that matches its meaning,
everything else in one quiet grey above it, a simple key at the top left INSIDE the chart, value labels at the right end of the last
column for each layer (story layer with its share), the total above the last column, one short note under the chart for any odd spike.
Landscape 3:2 (1080x720; Facebook at 2048 wide). Instagram gets the 4:5 refit (ig_fit.py keeps heading+subheading and note+source together).

  python3 make_stackcols.py DATA.json OUT_PREFIX [--long 2048]  -> OUT.svg + OUT.png

DATA.json: "title", "sub", "source", optional "note"
  "x": ["2023-11", ...]                    periods (YYYY-MM for months, YYYY for years)
  "layers": [{"name": "Gas", "col": "#DD7F2E", "values": [...]}, {"name": "Everything else", "values": [...]}]   story layer FIRST (bottom)
            rest layers default to grey #B8B3AA; at most 3 layers (story + 1-2 greys)
  "prefix": "$", "suffix": "B", "decimals": 0, optional "size": [1080, 720], "bg", "font"
"""
import sys, os, json, math, html, subprocess, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo, te_only
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]
LONG = int(sys.argv[sys.argv.index("--long") + 1]) if "--long" in sys.argv else 0
W, H = D.get("size", [1080, 720]); F = D.get("font", "Lora"); BG = D.get("bg", "#FAF7F0")
INK, MUT, GRID = "#1A1A1A", "#5A564F", "#DDD8CE"; GREYS = ["#B8B3AA", "#D3CFC7"]
e = lambda t: html.escape(str(t), quote=False)
X = D["x"]; n = len(X); LY = D["layers"][:3]
for i, l in enumerate(LY[1:]): l.setdefault("col", GREYS[i])
pre, suf, dec = D.get("prefix", ""), D.get("suffix", ""), int(D.get("decimals", 0))
fmt = lambda v: f"{pre}{v:,.{dec}f}{suf}"
afmt = lambda v: f"{pre}{v:,.{dec}f}{D.get('axis_suffix', suf)}"
tot = [sum(l["values"][i] for l in LY) for i in range(n)]; mx = max(tot)
e10 = 10 ** math.floor(math.log10(mx / 4)); step = next(k * e10 for k in (1, 2, 2.5, 5, 10) if mx / (k * e10) <= 7)
top = math.ceil(mx * 1.12 / step) * step
L, R, T, B = 104, W - 190, 150, H - 118             # right margin holds the end labels
y = lambda v: B - v / top * (B - T)
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
k = 0
while k * step <= top + 1e-9:                       # gridlines + left values
    yy = y(k * step)
    o.append(f'<line x1="{L}" y1="{yy:.1f}" x2="{R + 6}" y2="{yy:.1f}" stroke="{GRID if k else INK}" stroke-width="{1 if k else 1.6}"/>')
    o.append(f'<text x="{L - 10}" y="{yy + 6:.1f}" font-family="{F}" font-size="19" fill="{MUT}" text-anchor="end">{e(afmt(k * step))}</text>')
    k += 1
cw = (R - L) / n; bw = cw * 0.74
for i in range(n):
    x = L + i * cw + (cw - bw) / 2; acc = 0.0
    for l in LY:
        v = l["values"][i]; o.append(f'<rect x="{x:.2f}" y="{y(acc + v):.2f}" width="{bw:.2f}" height="{y(acc) - y(acc + v):.2f}" fill="{l["col"]}"/>'); acc += v
MON = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sep.", "Oct.", "Nov.", "Dec."]
for i, lab in enumerate(X):                         # Jan. and July under the axis, year under that
    s = str(lab); xm = L + i * cw + cw / 2
    if len(s) == 7 and s[5:7] in ("01", "07"):
        o.append(f'<line x1="{xm:.1f}" y1="{B}" x2="{xm:.1f}" y2="{B + 6}" stroke="{INK}" stroke-width="1.2"/>')
        o.append(f'<text x="{xm:.1f}" y="{B + 26}" font-family="{F}" font-size="17" fill="{MUT}" text-anchor="middle">{MON[int(s[5:7]) - 1]}</text>')
        o.append(f'<text x="{xm:.1f}" y="{B + 46}" font-family="{F}" font-size="17" fill="{MUT}" text-anchor="middle">{s[:4]}</text>')
    elif len(s) == 4 and (n <= 16 or i % 2 == 0):
        o.append(f'<text x="{xm:.1f}" y="{B + 26}" font-family="{F}" font-size="17" fill="{MUT}" text-anchor="middle">{s}</text>')
# end labels: total above the last column, each layer's value at the right, story layer with its share
xe = L + (n - 1) * cw + cw / 2
o.append(f'<line x1="{xe + bw / 2 + 4:.1f}" y1="{y(tot[-1]):.1f}" x2="{R + 12}" y2="{y(tot[-1]):.1f}" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<text x="{R + 16}" y="{y(tot[-1]) - 4:.1f}" font-family="{F}" font-size="20" font-weight="700" fill="{INK}">Total:</text>')
o.append(f'<text x="{R + 16}" y="{y(tot[-1]) + 20:.1f}" font-family="{F}" font-size="20" font-weight="700" fill="{INK}">{e(fmt(tot[-1]))}</text>')
acc = 0.0; xl = R + 16; used = []
for j, l in enumerate(LY):
    v = l["values"][-1]; mid = y(acc + v / 2); acc += v
    lines = textwrap.wrap(l["name"] + ":", 14) + [fmt(v) + (f" ({round(100 * v / tot[-1])}%)" if j == 0 else "")]
    yy = mid - (len(lines) - 1) * 11
    for u in used:                                  # keep label blocks apart
        if abs(yy - u) < 26 * len(lines): yy = u - 26 * len(lines)
    used.append(yy); col = l["col"] if j == 0 else MUT
    o.append(f'<line x1="{xe + bw / 2 + 4:.1f}" y1="{mid:.1f}" x2="{xl - 4}" y2="{mid:.1f}" stroke="{l.get("label_col", col)}" stroke-width="1.6"/>')
    for t, ln in enumerate(lines):
        o.append(f'<text x="{xl}" y="{yy + 7 + t * 23:.1f}" font-family="{F}" font-size="20" font-weight="700" fill="{(l.get("label_col", col)) if j == 0 else MUT}">{e(ln)}</text>')
# key at the top left inside the chart
kx = L + 18; ky = T + 6
for l in LY:
    o.append(f'<rect x="{kx}" y="{ky - 14}" width="30" height="17" fill="{l["col"]}"/>')
    o.append(f'<text x="{kx + 40}" y="{ky + 1}" font-family="{F}" font-size="20" fill="{INK}">{e(l["name"])}</text>')
    kx += 40 + len(l["name"]) * 10.5 + 34
ts = 38
while ts > 28 and len(D["title"]) * ts * 0.56 > (W - 90) - (L - 10): ts -= 1   # title never runs under the logo
_lp = D.get("logo_pos", "footer"); TX = L - 10
if _lp == "topleft":                                # TE before the headline, same height as its capitals, chart grey-dark
    _h = ts * 0.70; _b64w = te_only(0, 0, _h); import re as _re
    _w = float(_re.search(r'width="([\d.]+)"', _b64w).group(1)); o.append(te_only(TX + _w, 62 - _h, _h, colour="#89847C")); TX += _w + ts * 0.45
o.append(f'<text x="{TX}" y="62" font-family="{F}" font-size="{ts}" font-weight="700" fill="{INK}">{e(D["title"])}</text>')
o.append(f'<text x="{L - 10}" y="98" font-family="{F}" font-size="21" font-style="italic" fill="{MUT}">{e(D["sub"])}</text>')
foot = ((D.get("note", "") + " ") if D.get("note") else "") + D["source"]
for j, ln in enumerate(textwrap.wrap(foot, 118)[:2]):
    o.append(f'<text x="{L - 10}" y="{H - 22 + j * 18 - (18 if len(textwrap.wrap(foot, 118)) > 1 else 0)}" font-family="{F}" font-size="14" font-style="italic" fill="{MUT}">{e(ln)}</text>')
LP = D.get("logo_pos", "footer")   # user chose bottom right in the chart grey (8 Dec 21:10)                     # user 8 Dec 2026: small black TE only (no circle, no words); placement options below
if LP == "title":                                   # same height as the headline's capitals, sitting on the headline's baseline
    o.append(te_only(W - 40, 62 - ts * 0.70, ts * 0.70))
elif LP == "key":                                   # on the key's line at the chart's right edge, with a short red rule under it (signature style)
    o.append(te_only(R + 6, T - 12, 24)); o.append(f'<rect x="{R + 6 - 34}" y="{T + 18}" width="34" height="4" fill="#D94437"/>')
elif LP == "topleft":
    pass                                            # drawn with the headline
elif LP == "topleft_above":                         # small TE above the headline, top left
    o.append(te_only(L - 10 + 17, 12, 22, colour="#89847C"))
elif LP == "footer":                                # bottom right, level with the source line
    o.append(te_only(W - 16, H - 16 - 24, 24, colour="#89847C"))   # user 8 Dec 21:11/21:13: mid grey, tucked into the bottom-right corner (16 px in; safe zones ignored for the logo)
elif LP == "none":
    pass                                            # no logo on the chart: it goes in the header/footer section instead (user 9 Dec 02:06)
else:
    o.append(te_only(W - 40, 36, 30))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert"] + (["-w", str(round(LONG * W / max(W, H)))] if LONG else []) + [OUT + ".svg", "-o", OUT + ".png"], check=True)
print("ok", OUT + ".png")
