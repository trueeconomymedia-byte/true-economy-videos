#!/usr/bin/env python3
"""True Economy lockup for the half fan post (user 8 Dec 2026): black TE lettering (scripts/assets/te_mark_black.png) beside the
stacked 'True / Economy' words (Lora Bold, left-aligned), optional underline under the whole lockup.
  python3 logo_lockup.py OUT.svg [--te-dy F] [--rule] [--h 400]
--te-dy moves the TE up (negative) or down as a fraction of its height."""
import sys, base64
from PIL import Image, ImageFont
a = sys.argv[1:]; out = a[0]
def opt(k, d): return type(d)(a[a.index(k) + 1]) if k in a else d
H = opt("--h", 400.0); dy = opt("--te-dy", 0.0); rule = "--rule" in a
mp = "/tmp/tev/scripts/assets/te_mark_black.png"; mw, mh = Image.open(mp).size
f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", 1000)
try: f.set_variation_by_axes([700])
except Exception: pass
bh = H; ts = bh / (0.70 + 0.98 + 0.27); lh = ts * 0.98
th = (0.70 * ts + lh) if "--te-cap" in a else bh   # --te-cap: TE from the top of True to the baseline of Economy
bw = th * mw / mh; gap = 0.22 * bh; pad = 0.25 * bh
mx = pad; my = pad + dy * bh; tx = mx + bw + gap; ty = pad + 0.70 * ts
ww = f.getlength("Economy") * ts / 1000; W = tx + ww + pad; Ht = pad + bh + (0.2 * bh + 0.06 * bh if rule else 0) + pad
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{Ht:.0f}" viewBox="0 0 {W:.1f} {Ht:.1f}"><rect width="100%" height="100%" fill="#FBF6EA"/>',
     f'<image x="{mx:.1f}" y="{my:.1f}" width="{bw:.1f}" height="{th:.1f}" href="data:image/png;base64,{base64.b64encode(open(mp, "rb").read()).decode()}"/>',
     f'<text x="{tx:.1f}" y="{ty:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="#141414">True</text>',
     f'<text x="{tx:.1f}" y="{ty + lh:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="#141414">Economy</text>']
if rule: s.append(f'<rect x="{mx:.1f}" y="{pad + bh + 0.2 * bh:.1f}" width="{tx + ww - mx:.1f}" height="{0.055 * bh:.1f}" fill="#141414"/>')
open(out, "w").write("".join(s) + "</svg>"); print("ok", out)
