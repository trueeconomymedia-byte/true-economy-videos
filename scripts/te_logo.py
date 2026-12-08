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
def _e_span():
    """top and bottom of the white E as fractions of the circle height (measured from the logo artwork)."""
    if "e" not in _cache:
        import numpy as np
        A = np.asarray(Image.open(os.path.join(HERE, "assets", "te_logo_circle.png")).convert("RGBA")).astype(float); h, w = A.shape[:2]
        yy, xx = np.mgrid[:h, :w]; inside = (yy - h / 2) ** 2 + (xx - w / 2) ** 2 < (0.45 * w) ** 2
        ys = np.where(((A[..., 3] > 200) & (A[..., :3].mean(2) > 200) & inside).any(1))[0]
        _cache["e"] = (ys[0] / h, (ys[-1] + 1) / h)
    return _cache["e"]
def logo(right_x, top_y, height, text=True, dark=False, mark=True):
    D = float(height); ink = "#FFFFFF" if dark else "#141414"; parts = []
    if not mark:   # user 8 Dec 2026: logo variant "just the text" - the stacked words True / Economy alone, filling the logo's height, right-aligned
        from te_lib import width
        lh_f = 0.98; cap = 0.655; ts = D * 0.86 / (cap + lh_f); lh = ts * lh_f; y1 = top_y + D * 0.07 + cap * ts
        return ("<g>" + f'<text x="{right_x:.1f}" y="{y1:.1f}" text-anchor="end" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="{ink}">True</text>'
                f'<text x="{right_x:.1f}" y="{y1 + lh:.1f}" text-anchor="end" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="{ink}">Economy</text>' + "</g>")
    if text:
        from te_lib import width
        # user 7 Dec 2026 (rule for ALL series): the "True / Economy" text block is exactly as tall as the white E inside the circle
        # (cap top of "True" level with the E's top, "Economy" baseline on the E's base line), not 0.40 x the circle as before.
        e0, e1 = _e_span(); lh_f = 0.98; cap = 0.655
        ts = D * (e1 - e0) / (cap + lh_f); lh = ts * lh_f; gap = D * 0.13
        tw = max(width("cb", w, ts) for w in ("True", "Economy")); x0 = right_x - (D + gap + tw)
        y1 = top_y + e0 * D + cap * ts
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
