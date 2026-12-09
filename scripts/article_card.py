#!/usr/bin/env python3
"""ARTICLE CARD variant (user 9 Dec 2026, from an Economist post): chart on top in a panel, then a bigger black section that reads
like the top of an article - a short coloured kicker, a serif headline, an italic standfirst of one or two lines that explains the chart,
and the logo on the right. For charts that need more explaining.

  python3 article_card.py CHART.png OUT.png --kicker "..." --title "..." --stand "..." [--kicker-col #E8553F] [--corners auto|round|square]

CHART.png = the chart rendered with its subheading and source but WITHOUT its headline (the chart's own TE logo can stay)."""
import sys, os, io, base64, subprocess, html, argparse, random, zlib
import numpy as np
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_logo import te_only
ap = argparse.ArgumentParser(); ap.add_argument("chart"); ap.add_argument("out")
ap.add_argument("--kicker", default=""); ap.add_argument("--title", required=True); ap.add_argument("--stand", default="")
ap.add_argument("--kicker-col", default="#E8553F"); ap.add_argument("--corners", default="auto"); ap.add_argument("--long", type=int, default=0)
ap.add_argument("--hfont", default="Newsreader"); ap.add_argument("--hwt", type=int, default=500); ap.add_argument("--sfont", default="Newsreader")   # 9 Dec: fancier fonts
a = ap.parse_args(); W = 1080; BG = "#111111"
def font(fam, wt=400, italic=False):
    sty = ":slant=100" if italic else ""
    p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}{sty}"], capture_output=True, text=True).stdout
    f = ImageFont.truetype(p, 100)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
def wrap(s, f, sz, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) * sz / 100 <= maxw or not cur: cur = t
        else: out.append(cur); cur = w
    return out + [cur] if cur else out
# chart panel: trim the chart to its content, give it an even inner border, put it on a cream panel inset from the black edge
ch = Image.open(a.chart).convert("RGB"); arr = np.asarray(ch).astype(int); bgc = arr[2:10, 2:10].reshape(-1, 3).mean(0)
ys, xs = np.where(np.abs(arr - bgc).sum(2) > 40); ch = ch.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
OM, IM = 26, 50; pw = W - 2 * OM; cw = pw - 2 * IM; ch = ch.resize((cw, round(ch.size[1] * cw / ch.size[0])), Image.LANCZOS)
ph = ch.size[1] + 2 * IM; PANEL = "#%02X%02X%02X" % tuple(int(v) for v in bgc)
buf = io.BytesIO(); ch.save(buf, "PNG"); b64 = base64.b64encode(buf.getvalue()).decode()
rounded = a.corners == "round" or (a.corners == "auto" and random.Random(zlib.crc32(os.path.basename(a.out).encode())).random() < 0.5)
RAD = 22 if rounded else 0
# article section, left-aligned with generous margins
L = 96; LOGO = 92; tw_max = W - 2 * L; sw_max = W - 2 * L - LOGO - 40
fk, fh, fs = font("Libre Franklin", 650), font(a.hfont, a.hwt), font(a.sfont, 400, True)
ks, hs, ss = 30, 62, 36
hl = wrap(a.title, fh, hs, tw_max)
while len(hl) > 3: hs -= 2; hl = wrap(a.title, fh, hs, tw_max)
sl = wrap(a.stand, fs, ss, sw_max) if a.stand else []
y = ph + OM + 78; o = []
e = lambda t: html.escape(t, quote=False)
if a.kicker:
    o.append(f'<text x="{L}" y="{y + ks * 0.72:.1f}" font-family="Libre Franklin" font-weight="650" font-size="{ks}" fill="{a.kicker_col}">{e(a.kicker)}</text>')
    y += ks * 0.72 + 34
for i, ln in enumerate(hl):
    y += hs * (0.72 if i == 0 else 1.14)
    o.append(f'<text x="{L}" y="{y:.1f}" font-family="{a.hfont}" font-weight="{a.hwt}" font-size="{hs}" fill="#FFFFFF">{e(ln)}</text>')
sy0 = y + 40
for i, ln in enumerate(sl):
    y += ss * (1.6 if i == 0 else 1.42) + (8 if i == 0 else 0)
    o.append(f'<text x="{L}" y="{y:.1f}" font-family="{a.sfont}" font-style="italic" font-size="{ss}" fill="#E6E2DA">{e(ln)}</text>')
if sl:                                               # logo to the right of the standfirst, centred on it
    mid = (sy0 + y) / 2 - ss * 0.3
    o.append(te_only(W - L, mid - LOGO * 0.42, LOGO * 0.84, colour="#FFFFFF"))
H = round(y + 96)
if H > 1.25 * W: print(f"note: {W}x{H} is taller than 4:5 - shorten the standfirst or the chart")
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="{W}" height="{H}" fill="{BG}"/><rect x="{OM}" y="{OM}" width="{pw}" height="{ph}" rx="{RAD}" fill="{PANEL}"/>'
       f'<image x="{OM + IM}" y="{OM + IM}" width="{cw}" height="{ch.size[1]}" href="data:image/png;base64,{b64}"/>' + "".join(o) + "</svg>")
open(a.out[:-4] + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert"] + (["-h", str(a.long)] if a.long else []) + [a.out[:-4] + ".svg", "-o", a.out], check=True)
print("ok", a.out, f"{W}x{H}")
