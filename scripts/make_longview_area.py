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
MODE = D.get("labels", "mixed")   # user 7 Dec 22:19: big clear names in the bands that can hold one; a small key bottom right for the rest ("key" = all in key, "on chart" = old leaders)
L, R, T, BOT = 92, W - 40, 128, (H - 96 if MODE == "key" else H - 70)
if D.get("right_labels", False): R = W - 150                      # only when a band is too thin to carry its name (user wants names on the chart)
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
def label_ink(hexcol):                               # user 7 Dec 22:30: black names look best on every band except very dark ones (coal) -> white there
    h = hexcol.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return "#FFFFFF" if 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2] < 0.08 else "#1A1A1A"
keyed = []
if MODE in ("on chart", "mixed"):                   # names inside the bands
    from PIL import ImageFont
    ffile = None
    for cand in ("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", os.path.join(HERE, "assets", "Lora-Variable.ttf")):
        if os.path.exists(cand): ffile = cand; break
    tw = (lambda s, sz: ImageFont.truetype(ffile, sz).getlength(s)) if ffile else (lambda s, sz: len(s) * sz * 0.5)
    outside = []
    def place(k, sz):                                 # best spot inside band k for a label of size sz: (clearance, x, y) or None
        lo, hi = cum[k], cum[k + 1]; wl = tw(B[k]["name"], sz) + 10; best = None
        for i in range(n):
            for xa in (px(X[i]), (px(X[i]) + px(X[min(i + 1, n - 1)])) / 2):
                if xa - wl / 2 < L + 2 or xa + wl / 2 > R - 2: continue
                xs = [L + (R - L) * q / 400 for q in range(401)]; xs = [xx for xx in xs if abs(xx - xa) <= wl / 2]
                def at(f, xx):                       # interpolate a cumulative line at plot x
                    t = x0 + (xx - L) / (R - L) * (x1 - x0); j = max(0, min(n - 2, max(jj for jj in range(n) if X[jj] <= t) if t >= X[0] else 0))
                    u = (t - X[j]) / (X[j + 1] - X[j]); return f[j] + u * (f[j + 1] - f[j])
                top = max(py(at(hi, xx)) for xx in xs); bot = min(py(at(lo, xx)) for xx in xs); th = bot - top
                if best is None or th > best[0]: best = (th, xa, (top + bot) / 2)
        return best
    boxes = []
    for k, b in enumerate(B):                         # user 7 Dec 21:02: names ON the chart, smaller if needed, never at the side
        lc = D.get("label_col", {}).get(b["name"], label_ink(b["col"])); done = False
        for sz in ((24, 22, 20, 18) if MODE == "mixed" else (21, 19, 17, 15, 13, 12, 11, 10)):
            best = place(k, sz)
            if best and best[0] >= sz * 0.95 + 2:
                o.append(f'<text x="{best[1]:.1f}" y="{best[2] + sz * 0.34:.1f}" font-family="{F}" font-size="{sz}" fill="{lc}" text-anchor="middle">{e(b["name"])}</text>'); done = True
                wl_ = tw(b["name"], sz); boxes.append((best[1] - wl_ / 2, best[2] - sz * 0.7, best[1] + wl_ / 2, best[2] + sz * 0.5)); break
        if not done: outside.append((k, b))
    if MODE == "mixed": keyed = [b for k, b in outside]; outside = []
    for k, b in outside:                              # too thin to hold its name: name it ON the chart beside the band, with a short leader,
        lo, hi = cum[k], cum[k + 1]; lc = D.get("leader_col", "#FFFFFF"); wl_ = tw(b["name"], 15); put = None
        order = sorted(range(n), key=lambda j: -(hi[j] - lo[j]))[:8]      # in a clear spot that touches no other name
        for i in order:
            xa = min(max(px(X[i]), L + 6), R - 6); ya = py((lo[i] + hi[i]) / 2)
            for dy, side in ((-24, -1), (30, 1), (-40, -1), (46, 1)):
                for anchor in ("end", "start"):
                    tx = xa - 8 if anchor == "end" else xa + 8; ty = ya + dy
                    bx = (tx - wl_, ty - 12, tx, ty + 4) if anchor == "end" else (tx, ty - 12, tx + wl_, ty + 4)
                    if bx[0] < L + 4 or bx[2] > R - 4 or bx[1] < T + 2 or bx[3] > BOT - 2: continue
                    if any(not (bx[2] < c[0] - 6 or bx[0] > c[2] + 6 or bx[3] < c[1] - 4 or bx[1] > c[3] + 4) for c in boxes): continue
                    put = (xa, ya, tx, ty, anchor, bx); break
                if put: break
            if put: break
        if not put: print(f"WARNING: no clear spot for '{b['name']}': merge it into a neighbour or Other"); continue
        xa, ya, tx, ty, anchor, bx = put; boxes.append(bx)
        o.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{(bx[2] if anchor == "end" else bx[0]) + (2 if anchor == "end" else -2):.1f}" y2="{ty - 4:.1f}" stroke="{lc}" stroke-width="1.3"/>')
        o.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-family="{F}" font-size="15" fill="{lc}" text-anchor="{anchor}">{e(b["name"])}</text>')
else:
    keyed = list(B)
if keyed:                                             # user 7 Dec 22:16: small but readable key at the bottom right
    from PIL import ImageFont
    ffile = next((c for c in ("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", os.path.join(HERE, "assets", "Lora-Variable.ttf")) if os.path.exists(c)), None)
    tw = (lambda s_, sz: ImageFont.truetype(ffile, sz).getlength(s_)) if ffile else (lambda s_, sz: len(s_) * sz * 0.5)
    items = list(reversed(keyed)); gap = 18; src_end = (L - 50) + tw(D["source"], 14) + 30
    for ks in (17, 16, 15, 14):
        rows = [items] if (MODE != "key" or len(items) <= 4) else [items[:(len(items) + 1) // 2], items[(len(items) + 1) // 2:]]
        colw = [max(ks + 7 + tw(r[c]["name"], ks) for r in rows if c < len(r)) for c in range(max(len(r) for r in rows))]
        total = sum(colw) + gap * (len(colw) - 1)
        if R - total >= src_end: break
    if R - total < src_end: print("WARNING: key overlaps the source line - shorten names or use labels: key")
    for ri, row in enumerate(rows):                   # columns line up across rows, right edge = chart edge
        x = R - total; y = H - 16 - (len(rows) - 1 - ri) * 25
        for c, bb in enumerate(row):
            o.append(f'<rect x="{x:.1f}" y="{y - ks + 3:.1f}" width="{ks - 3}" height="{ks - 3}" rx="2" fill="{bb["col"]}"/>')
            o.append(f'<text x="{x + ks + 3:.1f}" y="{y:.1f}" font-family="{F}" font-size="{ks}" fill="{INK}">{e(bb["name"])}</text>')
            x += colw[c] + gap
nt = D.get("note")
if nt:
    for j, line in enumerate(nt["text"]):
        o.append(f'<text x="{px(nt["x"]):.1f}" y="{py(nt["y"]) + j * 24:.1f}" font-family="{F}" font-size="20" font-style="italic" fill="{nt.get("col", "#FFFFFF")}" text-anchor="middle">{e(line)}</text>')
o.append(f'<text x="{L}" y="66" font-family="{F}" font-size="44" font-weight="500" fill="{INK}">{e(D["title"])}</text>')     # user 7 Dec 21:04: in line with the chart's left edge
o.append(f'<text x="{L}" y="100" font-family="{F}" font-size="21" fill="{MUT}">{e(D["sub"])}</text>')
o.append(f'<text x="{L - 50}" y="{H - 18}" font-family="{F}" font-size="14" fill="{MUT}">{e(D["source"])}</text>')
o.append(f'<g opacity="0.75">{logo(W - 40, 36, 36)}</g>')                # user 7 Dec 21:04: smaller and more transparent                                        # top right, clear of the plot
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}">' + "".join(o) + "</svg>"
open(OUT + ".svg", "w").write(svg); subprocess.run(["rsvg-convert", OUT + ".svg", "-o", OUT + ".png"], check=True); print("ok", OUT + ".png")
