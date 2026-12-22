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

# ---- NEW DEFAULT LOGO (user, 8 Dec 2026: "save my new logo as the default for all series") ----
# The "TE lockup": the black TE lettering from the user's logo (assets/te_mark_black.png, cut from IMG_2154) beside the words
# "True" / "Economy" stacked and LEFT-aligned (Lora Bold). The TE is exactly as tall as the word block (cap top of "True" to the tail
# of the "y" in "Economy") and sits 6.75% of that height higher, so it is centred on the gap between the two words (user picked
# option 1). Reference: scripts/formats/halffan_2026-12-08/te-logo-lockup.svg, videos/anim_halffan_housing-england-tenure-2026-12-08-v17-fb.png.
# Env TE_LOGO_LOCKUP=0 restores the old circle logo only if the user asks.
LOCKUP = os.environ.get("TE_LOGO_LOCKUP", "1") != "0"
_LF = {}
def _lora_w(s, size):
    from PIL import ImageFont
    if "f" not in _LF:
        p = None
        for c in ("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", os.path.join(HERE, "assets", "Lora-Bold.ttf")):
            if os.path.exists(c): p = c; break
        f = ImageFont.truetype(p, 1000)
        try: f.set_variation_by_axes([700])
        except Exception: pass
        _LF["f"] = f
    return _LF["f"].getlength(s) * size / 1000
def _mark(dark):
    k = ("mark", dark)
    if k not in _cache:
        im = Image.open(os.path.join(HERE, "assets", "te_mark_black.png")).convert("RGBA")
        if dark: r, g, b, a = im.split(); im = Image.merge("RGBA", (Image.new("L", im.size, 255),) * 3 + (a,))
        buf = io.BytesIO(); im.save(buf, "PNG"); _cache[k] = (base64.b64encode(buf.getvalue()).decode(), im.size)
    return _cache[k]
def lockup_width(h):
    b64, (mw, mh) = _mark(False); ts = h / 1.95
    return h * mw / mh + 0.22 * h + _lora_w("Economy", ts)
def lockup(right_x, top_y, h, dark=False):
    """TE lockup whose word block (and TE) is h tall, top at top_y, right edge at right_x."""
    b64, (mw, mh) = _mark(dark); ink = "#FFFFFF" if dark else "#141414"
    ts = h / 1.95; lh = ts * 0.98; xw = right_x - _lora_w("Economy", ts); bw = h * mw / mh; mx = xw - 0.22 * h - bw; y1 = top_y + 0.70 * ts
    return ("<g>" + f'<image x="{mx:.1f}" y="{top_y - 0.0675 * h:.1f}" width="{bw:.1f}" height="{h:.1f}" href="data:image/png;base64,{b64}"/>'
            f'<text x="{xw:.1f}" y="{y1:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="{ink}">True</text>'
            f'<text x="{xw:.1f}" y="{y1 + lh:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="{ink}">Economy</text></g>')

def te_only(right_x, top_y, h, dark=False, colour=None):
    """Just the TE lettering (no circle, no words), h tall, right edge at right_x (user 8 Dec 2026, Stacked columns).
    colour="#B8B3AA" recolours it (Stacked columns: the chart's grey)."""
    b64, (mw, mh) = _mark(dark); bw = h * mw / mh
    if colour:
        im = Image.open(os.path.join(HERE, "assets", "te_mark_black.png")).convert("RGBA"); a = im.split()[3]
        c = tuple(int(colour.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
        im = Image.merge("RGBA", tuple(Image.new("L", im.size, v) for v in c) + (a,)); buf = io.BytesIO(); im.save(buf, "PNG")
        b64 = base64.b64encode(buf.getvalue()).decode()
    return f'<image x="{right_x - bw:.1f}" y="{top_y:.1f}" width="{bw:.1f}" height="{h:.1f}" href="data:image/png;base64,{b64}"/>'

def logo(right_x, top_y, height, text=True, dark=False, mark=True):
    D = float(height); ink = "#FFFFFF" if dark else "#141414"; parts = []
    if LOCKUP and text and mark: return lockup(right_x, top_y + 0.07 * D, 0.86 * D, dark)   # new default logo (8 Dec 2026)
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
