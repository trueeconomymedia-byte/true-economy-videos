#!/usr/bin/env python3
"""THE LONG VIEW, upgraded look (user 7 Dec 2026 20:57: "upgrade the long view to become more like the example" - the Norway
electric-car share chart: a landscape 100% stacked area, real data points never smoothed, bold flat colours, labels INSIDE the bands,
one short note, minimal text above and below).

  python3 make_longview_area.py DATA.json OUT_PREFIX      -> OUT.svg + OUT.png (1080x720, 3:2 landscape)

DATA.json:
  "title": "one line", "sub": "one line", "source": "Source: ...",
  "x": [1990, 1991, ...]                      (years, quarters as decimals, or month numbers as decimals: 2014.0833 = Feb 2014)
  "bands": [{"name": "Coal", "col": "#3A3A3A", "values": [..]}, ...]   BOTTOM band first; values are shares (they are normalised to 100%
           per point; the script refuses a point whose raw total is off 100 by more than 1.5 unless "raw": true)
  "ticks": [1990, 1995, ...]  (optional), "note": {"x": 2016, "y": 0.62, "text": ["Coal: 65% in 1990,", "under 1% in 2024"], "col": "#fff"} (y = 0-1 up the chart)
  optional "label_col": {"Coal": "#FFFFFF"}, "font": "Lora", "bg": "#EEEAE2", "logo": "auto" | "top right" | "bottom right"
Labels: each band's name sits inside the band at its widest point if it fits (height >= 30 px there); otherwise at the right edge beside
the band's last value with a short leader. Every band is named."""
import sys, os, json, subprocess, html
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_logo import logo
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H = 1080, 720; F = D.get("font", "Lora"); BG = D.get("bg", "#EEEAE2"); INK = "#1A1A1A"; MUT = "#55524C"
X = D["x"]; B = D["bands"]; n = len(X)
for i in range(n):
    tot = sum(b["values"][i] for b in B)
    if not D.get("raw") and abs(tot - 100) > 1.5: print(f"point {X[i]} adds to {tot:.2f}, not 100"); sys.exit(4)
# plot box
L, R, T, BOT = 92, W - 40, 128, H - 70
if D.get("right_labels", True): R = W - 150                       # room for the names of thin bands at the right edge
x0, x1 = min(X), max(X)
px = lambda x: L + (x - x0) / (x1 - x0) * (R - L)
py = lambda f: BOT - f * (BOT - T)
cum = [[0.0] * n]
for b in B:
    prev = cum[-1]; tot = [sum(bb["values"][i] for bb in B) for i in range(n)]
    cum.append([prev[i] + b["values"][i] / tot[i] for i in range(n)])
e = lambda t: html.escape(str(t), quote=False)
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
for k, b in enumerate(B):
    lo, hi = cum[k], cum[k + 1]
    pts = [f"{px(X[i]):.2f},{py(hi[i]):.2f}" for i in range(n)] + [f"{px(X[i]):.2f},{py(lo[i]):.2f}" for i in reversed(range(n))]
    o.append(f'<polygon points="{" ".join(pts)}" fill="{b["col"]}" stroke="{b["col"]}" stroke-width="0.6"/>')
# axis labels
for p in (0, 20, 40, 60, 80, 100):
    o.append(f'<text x="{L - 10}" y="{py(p / 100) + 6:.1f}" font-family="{F}" font-size="17" fill="{MUT}" text-anchor="end">{p}%</text>')
for t in D.get("ticks", []):
    o.append(f'<text x="{px(t):.1f}" y="{BOT + 26}" font-family="{F}" font-size="18" fill="{INK}" text-anchor="middle">{e(str(t).split(".")[0])}</text>')
# band labels
from PIL import ImageFont
ffile = None
for cand in ("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", os.path.join(HERE, "assets", "Lora-Variable.ttf")):
    if os.path.exists(cand): ffile = cand; break
tw = (lambda s, sz: ImageFont.truetype(ffile, sz).getlength(s)) if ffile else (lambda s, sz: len(s) * sz * 0.5)
outside = []
for k, b in enumerate(B):
    lo, hi = cum[k], cum[k + 1]; sz = 21; wl = tw(b["name"], sz) + 16
    best = None
    for i in range(n):
        xa = px(X[i]); xs = [j for j in range(n) if abs(px(X[j]) - xa) <= wl / 2]
        if not xs or xa - wl / 2 < L or xa + wl / 2 > R: continue
        top = max(py(hi[j]) for j in xs); bot = min(py(lo[j]) for j in xs); th = bot - top
        if best is None or th > best[0]: best = (th, xa, (top + bot) / 2)
    lc = D.get("label_col", {}).get(b["name"], "#FFFFFF")
    if best and best[0] >= 30:
        o.append(f'<text x="{best[1]:.1f}" y="{best[2] + 7:.1f}" font-family="{F}" font-size="{sz}" fill="{lc}" text-anchor="middle">{e(b["name"])}</text>')
    else: outside.append((k, b))
if outside:                                  # small bands: name at the right edge, stacked so they never collide
    ys = []
    for k, b in outside:
        mid = py((cum[k][-1] + cum[k + 1][-1]) / 2); ys.append([mid, k, b])
    ys.sort()
    for i in range(1, len(ys)): ys[i][0] = max(ys[i][0], ys[i - 1][0] + 20)
    for y, k, b in ys:
        mid = py((cum[k][-1] + cum[k + 1][-1]) / 2)
        o.append(f'<line x1="{R + 2}" y1="{mid:.1f}" x2="{R + 8}" y2="{y:.1f}" stroke="{INK}" stroke-width="1"/>')
        o.append(f'<text x="{R + 11}" y="{y + 5:.1f}" font-family="{F}" font-size="15" fill="{INK}">{e(b["name"])}</text>')
nt = D.get("note")
if nt:
    for j, line in enumerate(nt["text"]):
        o.append(f'<text x="{px(nt["x"]):.1f}" y="{py(nt["y"]) + j * 24:.1f}" font-family="{F}" font-size="20" font-style="italic" fill="{nt.get("col", "#FFFFFF")}" text-anchor="middle">{e(line)}</text>')
o.append(f'<text x="{L - 50}" y="66" font-family="{F}" font-size="44" font-weight="500" fill="{INK}">{e(D["title"])}</text>')
o.append(f'<text x="{L - 50}" y="100" font-family="{F}" font-size="21" fill="{MUT}">{e(D["sub"])}</text>')
o.append(f'<text x="{L - 50}" y="{H - 18}" font-family="{F}" font-size="14" fill="{MUT}">{e(D["source"])}</text>')
o.append(logo(W - 40, 30, 50))                                        # top right, clear of the plot
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}">' + "".join(o) + "</svg>"
open(OUT + ".svg", "w").write(svg); subprocess.run(["rsvg-convert", OUT + ".svg", "-o", OUT + ".png"], check=True); print("ok", OUT + ".png")
