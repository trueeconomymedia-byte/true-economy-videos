#!/usr/bin/env python3
"""MIRROR TOTALS series (user 8 Dec 2026, from The European Correspondent's "Kyiv aid, Moscow cash" chart):
two running totals on ONE scale, one growing UP from a middle axis and one growing DOWN, one thin column per period, so the
viewer sees which pile is bigger and when the gap opened. Top pile may be stacked (e.g. petroleum inside total fossil fuels).

  python3 make_mirror_totals.py DATA.json OUT_PREFIX [--long 2048]   -> OUT.svg + OUT.png (1080 x 1350 by default; "size": [1080, 1080] for square)

DATA.json:
  "title", "sub", "source"
  "x": ["2022-01", ...]                    one label per period (months "YYYY-MM", quarters "YYYY-Qn" or years)
  "top":    {"label": "What America bought from China", "parts": [{"name": "...", "col": "#D94437", "values": [...]}, ...]}  (first part = bottom of stack)
  "bottom": {"label": "What America sold to China",     "parts": [{"name": "...", "col": "#3670D0", "values": [...]}]}
  "cumulative": true                       values are per-period amounts -> the script adds them up (false = already running totals)
  "prefix": "$", "suffix": "bn", "divide": 1000 (optional, e.g. millions -> billions)
  optional "note": {"i": 12, "side": "top", "text": ["By 2023 ...", "..."]}, "bg": "#F6F1E7", "font": "Lora"
Rules: same units per pixel above and below (heights split in proportion to each side's largest total, so it stays honest);
end totals written at the right of each pile; years under the axis; logo bottom right."""
import sys, os, json, subprocess, html, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_logo import logo
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]
LONG = int(sys.argv[sys.argv.index("--long") + 1]) if "--long" in sys.argv else 0
W, H = D.get("size", [1080, 1350]); F = D.get("font", "Lora"); BG = D.get("bg", "#F6F1E7"); INK = "#1A1A1A"; MUT = "#5A564F"; GRID = "#D9D3C7"
e = lambda t: html.escape(str(t), quote=False)
X = D["x"]; n = len(X); div = float(D.get("divide", 1)); pre, suf = D.get("prefix", ""), D.get("suffix", "")
def run(side):
    parts = D[side]["parts"]; out = []
    for p in parts:
        v = [float(a) / div for a in p["values"]]
        if D.get("cumulative", True):
            s = 0.0; c = []
            for a in v: s += a; c.append(s)
            v = c
        out.append(v)
    return out
TOP, BOTV = run("top"), run("bottom")
tot_top = [sum(p[i] for p in TOP) for i in range(n)]; tot_bot = [sum(p[i] for p in BOTV) for i in range(n)]
mt, mb = max(tot_top), max(tot_bot)
def nice(m):                                      # gridline step giving 3-5 lines
    e10 = 10 ** math.floor(math.log10(m / 4)); return min((k * e10 for k in (1, 2, 2.5, 5, 10) if m / (k * e10) <= 5), default=10 * e10)
step = nice(max(mt, mb))
# layout
import textwrap
tl = textwrap.wrap(D["title"], 30 if W < 1200 else 40); sl = textwrap.wrap(D["sub"], 62)
sy = 88 + (len(tl) - 1) * 56 + 44
L, R = 120, W - 190; TTOP = sy + (len(sl) - 1) * 28 + 78; BOTTOM = H - 150
gap_mid = 46                                      # year labels live between the halves
avail = BOTTOM - TTOP - gap_mid
gt, gb = mt * 1.03, mb * 1.03                     # piles end at their own top: no empty gridline band
upx = avail / (gt + gb)                            # pixels per unit, same both sides
ax_top = TTOP + gt * upx; ax_bot = ax_top + gap_mid
cw = (R - L) / n; bw = max(2.0, cw - (2 if cw > 6 else 1))
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
fmt = lambda v: f"{pre}{v:,.0f}{suf}" if v >= 10 else f"{pre}{v:,.1f}{suf}"
for k in range(1, int(gt // step) + 1):
    y = ax_top - k * step * upx; o.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1.2"/>')
    o.append(f'<text x="{L - 12}" y="{y + 6:.1f}" font-family="{F}" font-size="19" fill="{MUT}" text-anchor="end">{e(fmt(k * step))}</text>')
for k in range(1, int(gb // step) + 1):
    y = ax_bot + k * step * upx; o.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1.2"/>')
    o.append(f'<text x="{L - 12}" y="{y + 6:.1f}" font-family="{F}" font-size="19" fill="{MUT}" text-anchor="end">{e(fmt(k * step))}</text>')
for i in range(n):
    x = L + i * cw + (cw - bw) / 2; base = ax_top
    acc = 0.0
    for p, part in zip(TOP, D["top"]["parts"]):
        h = p[i] * upx; o.append(f'<rect x="{x:.2f}" y="{ax_top - acc - h:.2f}" width="{bw:.2f}" height="{h:.2f}" fill="{part["col"]}"/>'); acc += h
    acc = 0.0
    for p, part in zip(BOTV, D["bottom"]["parts"]):
        h = p[i] * upx; o.append(f'<rect x="{x:.2f}" y="{ax_bot + acc:.2f}" width="{bw:.2f}" height="{h:.2f}" fill="{part["col"]}"/>'); acc += h
o.append(f'<line x1="{L - 4}" y1="{ax_top:.1f}" x2="{R + 6}" y2="{ax_top:.1f}" stroke="{INK}" stroke-width="2.2"/>')
o.append(f'<line x1="{L - 4}" y1="{ax_bot:.1f}" x2="{R + 6}" y2="{ax_bot:.1f}" stroke="{INK}" stroke-width="2.2"/>')
last = None                                       # year labels at the first period of each year, between the two axes
for i, lab in enumerate(X):
    yr = str(lab)[:4]
    if yr != last:
        o.append(f'<text x="{L + i * cw + 2:.1f}" y="{ax_top + gap_mid / 2 + 7:.1f}" font-family="{F}" font-size="19" fill="{INK}">{e(yr)}</text>'); last = yr
# end labels: running total at the right of each pile, side label in the corner
def endlab(y, name, val, col):
    o.append(f'<text x="{R + 14}" y="{y - 4:.1f}" font-family="{F}" font-size="21" font-weight="700" fill="{INK}">{e(fmt(val))}</text>')
    for j, ln in enumerate(name):
        o.append(f'<text x="{R + 14}" y="{y + 20 + j * 21:.1f}" font-family="{F}" font-size="17" fill="{MUT}">{e(ln)}</text>')
yt = ax_top - tot_top[-1] * upx; yb = ax_bot + tot_bot[-1] * upx
endlab(max(yt + 26, TTOP + 26), textwrap.wrap(D["top"].get("end", D["top"]["parts"][-1]["name"]), 15), tot_top[-1], None)
endlab(min(yb - 40, BOTTOM - 40), textwrap.wrap(D["bottom"].get("end", D["bottom"]["parts"][-1]["name"]), 15), tot_bot[-1], None)
if len(D["top"]["parts"]) > 1:                    # stacked top: name the lower part at the right edge of its band
    p0 = TOP[0][-1]; ym = ax_top - p0 * upx / 2
    o.append(f'<text x="{R + 14}" y="{ym + 6:.1f}" font-family="{F}" font-size="17" fill="{MUT}">{e(D["top"]["parts"][0]["name"])}</text>')
o.append(f'<text x="{L - 12}" y="{TTOP - 22}" font-family="{F}" font-size="21" font-weight="700" fill="{INK}">{e(D["top"]["label"])}</text>')
o.append(f'<text x="{L - 12}" y="{BOTTOM + 34}" font-family="{F}" font-size="21" font-weight="700" fill="{INK}">{e(D["bottom"]["label"])}</text>')
nt = D.get("note")
if nt:
    i = nt["i"]; x = L + i * cw + cw / 2; yv = ax_top - tot_top[i] * upx
    o.append(f'<line x1="{x:.1f}" y1="{yv - 6:.1f}" x2="{x:.1f}" y2="{yv - 34:.1f}" stroke="{INK}" stroke-width="1.6"/>')
    for j, ln in enumerate(nt["text"]):
        o.append(f'<text x="{x:.1f}" y="{yv - 44 - (len(nt["text"]) - 1 - j) * 22:.1f}" font-family="{F}" font-size="18" fill="{INK}" text-anchor="middle">{e(ln)}</text>')
for j, ln in enumerate(tl):
    o.append(f'<text x="{L - 12}" y="{88 + j * 56}" font-family="{F}" font-size="50" font-weight="600" fill="{INK}">{e(ln)}</text>')
for j, ln in enumerate(sl):
    o.append(f'<text x="{L - 12}" y="{sy + j * 28}" font-family="{F}" font-size="22" fill="{MUT}">{e(ln)}</text>')
if os.environ.get("TE_FOOTER"):   # one of the four fixed footers (user 8 Dec 2026, te_footer.py)
    from te_footer import footer as _tef
    o.append(_tef(os.environ["TE_FOOTER"], L - 12, W - 40, H - 30, D["source"], h=42, size=15, muted=MUT, font=F, bleed_right=W)[0])
else:
    o.append(f'<text x="{L - 12}" y="{H - 40}" font-family="{F}" font-size="15" fill="{MUT}">{e(D["source"])}</text>')
    o.append(logo(W - 40, H - 86, 46))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT + ".svg", "w").write(svg)
cmd = ["rsvg-convert"] + ((["-w", str(round(LONG * W / max(W, H)))]) if LONG else []) + [OUT + ".svg", "-o", OUT + ".png"]
subprocess.run(cmd, check=True); print("ok", OUT + ".png")
