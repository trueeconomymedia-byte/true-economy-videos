#!/usr/bin/env python3
"""The True Economy logo for drafts and any hand-built picture (user, 6 Dec 2026: "it should always either use my logo with my logo's True
Economy text, or just the logo without the text" - never plain "TRUE ECONOMY" lettering).

  from te_logo import logo
  svg_snippet = logo(right_x, top_y, height, text=True, dark=False)
      right_x/top_y: the logo's top-RIGHT corner (logos sit bottom right or top right only, feedback 6 Dec 02:48)
      height: circle diameter in px (48-90 suits a 1080-wide picture); text=False gives the circle mark alone
      dark=True for dark backgrounds: white circle with a dark E, white "True / Economy"
  python3 te_logo.py demo OUT.svg   # both versions on light and dark
The circle is scripts/assets/te_logo_circle.png; the words are Lora Bold, stacked "True" / "Economy", as on the cards (te_lib.Card._logo)."""
import os, sys, io, base64
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image, ImageOps
_cache = {}
def _png(dark):
    if dark not in _cache:
        im = Image.open(os.path.join(HERE, "assets", "te_logo_circle.png")).convert("RGBA")
        if dark: r, g, b, a = im.split(); im = Image.merge("RGBA", (*ImageOps.invert(Image.merge("RGB", (r, g, b))).split(), a))
        buf = io.BytesIO(); im.save(buf, "PNG"); _cache[dark] = base64.b64encode(buf.getvalue()).decode()
    return _cache[dark]
def logo(right_x, top_y, height, text=True, dark=False):
    D = float(height); ink = "#FFFFFF" if dark else "#141414"; parts = []
    if text:
        from te_lib import width
        ts = D * 0.40; lh = ts * 0.98; gap = D * 0.13
        tw = max(width("cb", w, ts) for w in ("True", "Economy")); x0 = right_x - (D + gap + tw)
        cy = top_y + D / 2; y1 = cy - (0.655 * ts + lh) / 2 + 0.655 * ts
        tx = x0 + D + gap
        parts.append(f'<text x="{tx:.1f}" y="{y1:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="{ink}">True</text>'
                     f'<text x="{tx:.1f}" y="{y1 + lh:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="{ink}">Economy</text>')
    else: x0 = right_x - D
    parts.insert(0, f'<image x="{x0:.1f}" y="{top_y:.1f}" width="{D:.1f}" height="{D:.1f}" href="data:image/png;base64,{_png(dark)}"/>')
    return "<g>" + "".join(parts) + "</g>"
if __name__ == "__main__" and len(sys.argv) >= 3 and sys.argv[1] == "demo":
    s = '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="400"><rect width="540" height="400" fill="#FBF9F0"/><rect x="540" width="540" height="400" fill="#0D1117"/>'
    s += logo(500, 60, 80) + logo(500, 240, 80, text=False) + logo(1040, 60, 80, dark=True) + logo(1040, 240, 80, text=False, dark=True) + "</svg>"
    open(sys.argv[2], "w").write(s); print("ok", sys.argv[2])
