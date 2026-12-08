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
ap.add_argument("--bg", default="#22387F"); ap.add_argument("--ink", default="#FFFFFF"); ap.add_argument("--sub-ink", default=None)
ap.add_argument("--logo", default="white"); ap.add_argument("--size", default="1080x1350"); ap.add_argument("--long", type=int, default=0)
a = ap.parse_args(); W, H = map(int, a.size.split("x"))
ch = Image.open(a.chart).convert("RGB"); ch = ch.resize((W, round(ch.size[1] * W / ch.size[0])), Image.LANCZOS)
bh = H - ch.size[1]
if bh < 180: sys.exit(f"band only {bh} px tall - render the chart shorter")
buf = io.BytesIO(); ch.save(buf, "PNG"); b64 = base64.b64encode(buf.getvalue()).decode()
FP = next(p for p in ("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", os.path.join(HERE, "assets", "Lora-Bold.ttf")) if os.path.exists(p))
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
M = 60; maxw = W - 2 * M - (70 if a.logo != "none" else 0); sub_ink = a.sub_ink or a.ink
for ts in range(78, 34, -2):                       # biggest headline that fits the band in <= 3 lines with the subheading
    tl = wrap(a.title, ts, maxw); ss = max(22, round(ts * 0.42)); sl = wrap(a.sub, ss, maxw, 400) if a.sub else []
    need = len(tl) * ts * 1.12 + (len(sl) * ss * 1.35 + ts * 0.35 if sl else 0)
    if len(tl) <= 3 and need <= bh - 2 * 48: break
by = 0 if a.pos == "top" else H - bh; cy = ch.size[1] if a.pos == "bottom" else 0
y0 = by + (bh - need) / 2 + ts * 0.85               # block centred in the band
e = lambda t: html.escape(t, quote=False)
o = [f'<rect width="{W}" height="{H}" fill="#FAF7F0"/>', f'<image x="0" y="{bh if a.pos == "top" else 0}" width="{W}" height="{ch.size[1]}" href="data:image/png;base64,{b64}"/>',
     f'<rect x="0" y="{by}" width="{W}" height="{bh}" fill="{a.bg}"/>']
for i, ln in enumerate(tl):
    o.append(f'<text x="{M}" y="{y0 + i * ts * 1.12:.1f}" font-family="Lora" font-weight="700" font-size="{ts}" fill="{a.ink}">{e(ln)}</text>')
yy = y0 + (len(tl) - 1) * ts * 1.12 + ts * 0.35 + ss * 1.1
for i, ln in enumerate(sl):
    o.append(f'<text x="{M}" y="{yy + i * ss * 1.35:.1f}" font-family="Lora" font-style="italic" font-size="{ss}" fill="{sub_ink}">{e(ln)}</text>')
if a.logo != "none":
    lh = 34; col = "#FFFFFF" if a.logo == "white" else "#141414"
    o.append(te_only(W - M + 8, by + 44 if a.pos == "top" else by + bh - 44 - lh, lh, colour=col))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(a.out[:-4] + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert"] + (["-h", str(a.long)] if a.long else []) + [a.out[:-4] + ".svg", "-o", a.out], check=True)
print("ok", a.out, f"band {bh}px {a.pos}, headline {ts}px x{len(tl)} lines")
