#!/usr/bin/env python3
"""Softer card paper + printed ink for still pictures (user, 8 Dec 2026, Sized pie: "like a softer version of the card and printed ink";
chose strength 2 of 3 = 60%).
  python3 soft_paper.py FLAT.png OUT.png [--strength 0.6] [--seed N]
Runs paperize.py on the finished flat picture, then blends the result with the flat picture: 1.0 = the full paper look, 0 = flat.
Layout, borders and colours are untouched."""
import os, sys, subprocess, tempfile
from PIL import Image
a = sys.argv[1:]
def opt(k, d): return a[a.index(k) + 1] if k in a else d
k = float(opt("--strength", 0.6)); seed = opt("--seed", "812"); src, out = a[0], a[1]
tmp = tempfile.mktemp(suffix=".png")
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "paperize.py"), src, tmp, "--seed", seed], check=True, stdout=subprocess.DEVNULL)
Image.blend(Image.open(src).convert("RGB"), Image.open(tmp).convert("RGB"), k).save(out); os.remove(tmp)
print(f"ok soft paper {k:.2f} {out}")
