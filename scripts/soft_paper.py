#!/usr/bin/env python3
"""Card texture + printed ink finish for STILL pictures, on ANY background colour, with separate softness for the paper and the ink
(user, 8 Dec 2026: "softer version of the card and printed ink"; then "vary the softness of the texture of the card and the ink ...
it can apply to already different coloured backgrounds and cards").
  python3 soft_paper.py FLAT.png OUT.png --paper 0.6 --ink 0.8 [--seed N]      (--strength S sets both)
The picture keeps its own background colour and layout: only the card paper's light and shade (its tooth) is laid over it.
  --paper  how visible the card grain is on the empty background   (0 = flat, 0.6 = the look the user approved, ALLOWED 0.30-0.70)
  --ink    how much the printed parts (bars, wedges, text, logo) take the paper's tooth   (ALLOWED 0.45-1.20; may be stronger than the paper)
Choose the values with finish_pick.py (50% of posts flat, 50% textured), never by hand."""
import os, sys, random
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "anim_shared"))
from ink import paper_png
a = sys.argv[1:]
def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
s = opt("--strength"); kp = float(opt("--paper", s or 0.6)); ki = float(opt("--ink", s or 0.6)); seed = opt("--seed", "812")
img = Image.open(a[0]).convert("RGB"); A = np.asarray(img, np.float32); H, W, _ = A.shape
PW = 1080 if W <= 1080 else 2160; paper = paper_png(PW, PW * 16 // 9)
if W != PW: paper = np.asarray(Image.fromarray(paper.astype(np.uint8)).resize((W, round(W * 16 / 9)), Image.LANCZOS), np.float32)
if paper.shape[0] < H: paper = np.asarray(Image.fromarray(paper.astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)
y0 = random.Random(seed).randint(0, max(0, paper.shape[0] - H)); win = paper[y0:y0 + H, :W]
relief = win.mean(2) / win.mean()                                           # the tooth only: 1.0 = flat, no colour of its own
c = np.concatenate([A[:6, :6].reshape(-1, 3), A[:6, -6:].reshape(-1, 3), A[-6:, :6].reshape(-1, 3), A[-6:, -6:].reshape(-1, 3)]); bg = np.median(c, 0)
mask = (np.abs(A - bg).sum(2) > 36).astype(np.uint8) * 255                  # printed parts
mask = np.asarray(Image.fromarray(mask).filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255
k = kp + (ki - kp) * mask
out = A * (1 + k * (relief - 1))[..., None]
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(a[1])
print(f"ok finish paper {kp:.2f} ink {ki:.2f} bg {tuple(int(v) for v in bg)} {a[1]}")
