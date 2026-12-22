#!/usr/bin/env python3
"""HEADLINE BAND variant (user idea 8 Dec 2026): a square or landscape chart sits under (or over) a separate band in its own background colour
that holds the big headline, the subheading and, when it looks right, the logo - so the headline reads clearly and the post fills 4:5.

  python3 header_band.py CHART_BODY.png OUT.png --title "..." --sub "..." [--pos top|bottom] [--bg #22387F] [--ink #FFFFFF]
         [--sub-ink #C9D3EA] [--logo white|black|none] [--size 1080x1350] [--long 2048]

CHART_BODY.png = the chart rendered WITHOUT its own headline/subheading (source line and key stay in it), full width.
The band takes whatever height is left; the headline is set as large as fits in at most 3 lines (Lora Bold), subheading under it."""
import sys, os, base64, io, subprocess, html, argparse
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_logo import te_only
ap = argparse.ArgumentParser(); ap.add_argument("chart"); ap.add_argument("out")
ap.add_argument("--title", required=True); ap.add_argument("--sub", default=""); ap.add_argument("--pos", default="top")
ap.add_argument("--bg", default="#1A1A1A"); ap.add_argument("--ink", default="#FFFFFF"); ap.add_argument("--sub-ink", default=None)   # user 9 Dec 00:11: black band, white headline
ap.add_argument("--logo", default="none"); ap.add_argument("--size", default="1080x1350"); ap.add_argument("--long", type=int, default=0); ap.add_argument("--align", default="centre"); ap.add_argument("--font", default="Libre Franklin"); ap.add_argument("--frame", type=int, default=1); ap.add_argument("--corners", default="auto"); ap.add_argument("--theme", default="dark")   # 9 Dec 00:21: Libre Franklin headline; black frame round the chart, rounded corners   # 9 Dec: logo + subheading on the chart; centred headline
a = ap.parse_args()
if a.theme == "light": a.bg, a.ink = "#FFFFFF", "#141414"   # user 9 Dec 02:10: white band + black headline variation (frame white too)
W, H = map(int, a.size.split("x"))
import numpy as np
# user 9 Dec 2026: "adjust each section so it fits the title with an even border; this can change the dimensions" -
# the band is exactly as tall as its text plus an even border M; the chart is trimmed to its content and given the same even border M.
M = 56
ch = Image.open(a.chart).convert("RGB"); arr = np.asarray(ch).astype(int); bgc = arr[2:10, 2:10].reshape(-1, 3).mean(0)
mask = np.abs(arr - bgc).sum(2) > 40; ys, xs = np.where(mask)
ch = ch.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); cw = W - 2 * M
ch = ch.resize((cw, round(ch.size[1] * cw / ch.size[0])), Image.LANCZOS)
CHART_BG = "#%02X%02X%02X" % tuple(int(v) for v in bgc)
buf = io.BytesIO(); ch.save(buf, "PNG"); b64 = base64.b64encode(buf.getvalue()).decode()
if a.font == "Lora":
    FP = next(p for p in ("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", os.path.join(HERE, "assets", "Lora-Bold.ttf")) if os.path.exists(p))
else:
    FP = subprocess.run(["fc-match", "-f", "%{file}", f"{a.font}:weight=200"], capture_output=True, text=True).stdout
def tw(s, sz, wt=700):
    f = ImageFont.truetype(FP, sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f.getlength(s)
def wrap(s, sz, maxw, wt=700):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if tw(t, sz, wt) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w
    return out + [cur]
if a.bg == "auto":                                    # user 9 Dec 2026: band uses a colour FROM THE CHART for cohesion - the most-used strong colour
    sm = np.asarray(ch.resize((ch.size[0] // 4, ch.size[1] // 4))).reshape(-1, 3).astype(int)
    sat = sm.max(1) - sm.min(1); lum = sm.mean(1)
    # user 9 Dec 00:07: "grey might have worked better, a bit less spammy" - prefer the chart's own quiet grey; only when the chart
    # has no grey use a soft tint of its main colour
    greys = sm[(sat < 22) & (lum > 120) & (lum < 225) & (np.abs(sm - bgc).sum(1) > 40)]
    cand = sm[sat > 60]
    if len(greys) > 0.02 * len(sm):
        q = (greys // 12) * 12 + 6; u, c = np.unique(q, axis=0, return_counts=True); col = u[c.argmax()]
        a.bg = "#%02X%02X%02X" % tuple(greys[(np.abs(greys - col).sum(1) < 30)].mean(0).astype(int))
    elif len(cand):
        q = (cand // 16) * 16 + 8; u, c = np.unique(q, axis=0, return_counts=True); col = u[c.argmax()]
        main = cand[(np.abs(cand - col).sum(1) < 48)].mean(0); tint = main * 0.35 + 255 * 0.65
        a.bg = "#%02X%02X%02X" % tuple(tint.astype(int))
    if False:
        q = (cand // 16) * 16 + 8; u, c = np.unique(q, axis=0, return_counts=True); col = u[c.argmax()]
        sel = cand[(np.abs(cand - col).sum(1) < 48)].mean(0).astype(int); a.bg = "#%02X%02X%02X" % tuple(sel)
    elif a.bg == "auto": a.bg = "#B8B3AA"
    print("band colour from the chart:", a.bg)
def _lum(hx):
    c = [int(hx.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]; c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
if a.ink == "auto":                                   # white text on darker bands, ink on light ones
    dark = _lum(a.bg) < 0.30; a.ink = "#FFFFFF" if dark else "#1A1A1A"
    if a.sub_ink in (None, "auto"): a.sub_ink = "#F2F2F2" if dark else "#3A3632"
    if a.logo == "auto": a.logo = "white" if dark else "black"
LOGO_W = 58 if a.logo != "none" else 0
OM_ = 26 if a.frame else 0; SC_ = (W - 2 * OM_) / W; MO = M - OM_ / SC_   # user 9 Dec 00:23: outer-edge and side black space = gap to the chart panel
maxw = W - 2 * MO - (2 * (LOGO_W + 64) if LOGO_W else 0)   # logo space kept on BOTH sides so the centred headline stays centred
# user 9 Dec 00:15: the headline is sized so it FILLS the band - widest line exactly as wide as the band minus the side margins,
# and the space above (to the capitals) and below (to the last baseline) equals the side margin M.
import itertools
words = a.title.split()
def split_n(n):                                       # the most balanced way to break the words into n lines
    best = None
    for cuts in itertools.combinations(range(1, len(words)), n - 1):
        lines = [" ".join(words[i:j]) for i, j in zip((0,) + cuts, cuts + (len(words),))]
        wmax = max(tw(l, 100) for l in lines)
        if best is None or wmax < best[0]: best = (wmax, lines)
    return best
opts = []
for n in (1, 2, 3):
    if n > len(words): break
    wmax, lines = split_n(n); opts.append(((maxw) * 100 / wmax, lines))
ok = [o for o in opts if 58 <= o[0] <= 100]           # headline between 58 and 100 px at 1080 wide: fewest lines that land in range
ts, tl = ok[0] if ok else min(opts, key=lambda o: abs(o[0] - 76)); ts = round(min(ts, 100), 1)
ss = max(22, round(ts * 0.40)); sl = wrap(a.sub, ss, W - 2 * M, 400) if a.sub else []
CAP, DESC = 0.70, 0.24                               # Lora cap height / descender as share of the size
block = CAP * ts + (len(tl) - 1) * ts * 1.12            # capitals of line 1 down to the last baseline
if sl: block += ts * 0.48 + len(sl) * ss * 1.32 - (ss * 1.32 - ss * (CAP + DESC)) + 0
bh = round(MO + block + M); chh = ch.size[1] + 2 * M; H = bh + chh
if H > 1.25 * W:                                      # taller charts make a taller card, but never past 4:5 - draw the chart smaller (centred)
    k = (1.25 * W - bh - 2 * M) / ch.size[1]; ch = ch.resize((round(ch.size[0] * k), round(ch.size[1] * k)), Image.LANCZOS)
    buf = io.BytesIO(); ch.save(buf, "PNG"); b64 = base64.b64encode(buf.getvalue()).decode(); chh = ch.size[1] + 2 * M; H = bh + chh
CX = (W - ch.size[0]) // 2
r = H / W
if not (0.75 <= r <= 1.25): print(f"note: picture is {W}x{H} (h/w {r:.2f}) - outside 4:3 to 4:5; Instagram refit will be needed")
by = 0 if a.pos == "top" else chh; cy = bh if a.pos == "top" else 0
e = lambda t: html.escape(t, quote=False)
if a.frame:                                          # the band colour wraps the chart section as a thin frame with rounded corners
    import random, zlib                              # user 9 Dec 00:25: vary rounded vs square panel corners (auto = 50/50 per post, fixed by file name)
    rounded = a.corners == "round" or (a.corners == "auto" and random.Random(zlib.crc32(os.path.basename(a.out).encode())).random() < 0.5)
    BW, RAD = 7, (26 if rounded else 7)
    cyt = bh if a.pos == "top" else BW; chh_in = chh - BW
    o = [f'<rect width="{W}" height="{H}" rx="{RAD}" fill="{a.bg}"/>',
         f'<rect x="{BW}" y="{cyt}" width="{W - 2 * BW}" height="{chh_in}" rx="{RAD - BW}" fill="{CHART_BG}"/>',
         f'<image x="{CX}" y="{cy + M}" width="{ch.size[0]}" height="{ch.size[1]}" href="data:image/png;base64,{b64}"/>']
else:
    o = [f'<rect width="{W}" height="{H}" fill="{CHART_BG}"/>', f'<image x="{CX}" y="{cy + M}" width="{ch.size[0]}" height="{ch.size[1]}" href="data:image/png;base64,{b64}"/>',
         f'<rect x="0" y="{by}" width="{W}" height="{bh}" fill="{a.bg}"/>']
y0 = by + (MO if a.pos == "top" else M) + CAP * ts
for i, ln in enumerate(tl):
    _x, _an = (W / 2, "middle") if a.align == "centre" else (M, "start")
    o.append(f'<text x="{_x}" y="{y0 + i * ts * 1.12:.1f}" text-anchor="{_an}" font-family="{a.font}" font-weight="700" font-size="{ts}" fill="{a.ink}">{e(ln)}</text>')
yy = y0 + (len(tl) - 1) * ts * 1.12 + ts * 0.48 + ss * 1.32 - (ss * 1.32 - ss * CAP)
sub_ink = a.sub_ink or a.ink
for i, ln in enumerate(sl):
    _x, _an = (W / 2, "middle") if a.align == "centre" else (M, "start")
    o.append(f'<text x="{_x}" y="{yy + i * ss * 1.32:.1f}" text-anchor="{_an}" font-family="Lora" font-style="italic" font-size="{ss}" fill="{sub_ink}">{e(ln)}</text>')
if a.logo != "none":                                 # logo top right of the band, its top level with the headline's capitals
    lh = CAP * ts; col = "#FFFFFF" if a.logo == "white" else "#141414"   # 9 Dec 02:09: in line with the heading - capital height, on the first line's baseline, touching the margin
    o.append(te_only(W - MO, y0 - lh, lh, colour=col))
if a.frame:                                          # the framed card sits on the chart background with a small outer margin
    OM = 26; sc = (W - 2 * OM) / W; H2 = round(H * sc + 2 * OM)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H2}" viewBox="0 0 {W} {H2}">'
           f'<rect width="{W}" height="{H2}" fill="{a.bg}"/><g transform="translate({OM},{OM}) scale({sc:.5f})">' + "".join(o) + "</g></svg>")
else:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(a.out[:-4] + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert"] + (["-h", str(a.long)] if a.long else []) + [a.out[:-4] + ".svg", "-o", a.out], check=True)
print("ok", a.out, f"{W}x{H}, band {bh}px {a.pos}, headline {ts}px x{len(tl)} lines")
