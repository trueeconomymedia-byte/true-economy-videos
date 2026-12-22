#!/usr/bin/env python3
"""Paper background for Facebook / Instagram STILL pictures (user, 6 Dec 2026: "add paper background as a background option for Facebook
and Instagram stills").
  python3 paperize.py FLAT.png OUT.png [--bg R,G,B] [--seed N]
FLAT.png is the finished flat picture (any size up to 1080 wide x 1920 tall, e.g. the 1080x1350 Facebook picture with its equal border).
Every pixel is "printed" onto the True Economy card paper (assets_public/True-Economy_card-paper_*.png): out = pixel / background * paper,
so the background becomes the paper exactly and the ink takes the paper's light and shade (the printed-ink look of the moving videos).
Borders, layout and colours stay exactly as they were. The paper window is taken from a random spot of the full paper (seeded)."""
import os, sys, random
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "anim_shared"))
from ink import paper_png
def paperize(img, bg=None, seed=None):
    a = np.asarray(img.convert("RGB"), np.float32); H, W, _ = a.shape
    if bg is None:
        c = np.concatenate([a[:6, :6].reshape(-1, 3), a[:6, -6:].reshape(-1, 3), a[-6:, :6].reshape(-1, 3), a[-6:, -6:].reshape(-1, 3)])
        bg = np.median(c, 0)
    bg = np.maximum(np.array(bg, np.float32), 1)
    PW = 1080 if W <= 1080 else 2160; paper = paper_png(PW, PW * 16 // 9)
    if W != PW: paper = np.asarray(Image.fromarray(paper.astype(np.uint8)).resize((W, round(W * 16 / 9)), Image.LANCZOS), np.float32)
    rng = random.Random(seed); y0 = rng.randint(0, max(0, paper.shape[0] - H))
    if paper.shape[0] < H: paper = np.asarray(Image.fromarray(paper.astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32); y0 = 0
    win = paper[y0:y0 + H, :W]
    out = np.clip(a / bg * win, 0, 255).astype(np.uint8)
    return Image.fromarray(out)
if __name__ == "__main__":
    a = sys.argv[1:]; opt = lambda k, d=None: (a[a.index(k) + 1] if k in a else d)
    bg = [float(v) for v in opt("--bg").split(",")] if opt("--bg") else None
    im = paperize(Image.open(a[0]), bg, opt("--seed")); im.save(a[1]); print("ok paper", a[1], im.size)
