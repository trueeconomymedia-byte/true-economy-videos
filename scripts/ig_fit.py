#!/usr/bin/env python3
"""Instagram picture from the Facebook picture (user, 6 Dec 2026: "Instagram pictures only now, the same as the Facebook ones, but if it's chosen
a different size for Facebook it should be re-adjusted for Instagram's size").
  python3 ig_fit.py FACEBOOK.png INSTAGRAM.png [--border N]
- Already 1080x1350 (the normal Facebook picture): copied unchanged, so both platforms post the identical picture.
- Any other shape (a U-Z style experiment that is landscape, square or 9:16): the content (everything that is not background) is cut out
  WITHOUT cropping anything and laid out again on a 1080x1350 canvas in the same background colour, centred, with an equal border on all
  four sides (the border it already had, measured, kept between 20 and 100 px; --border to set it).
Prints: IG ok 1080x1350 <out> (copied | refitted, border N)."""
import sys, shutil, numpy as np
from PIL import Image
a = sys.argv[1:]; src, out = a[0], a[1]
im = Image.open(src).convert("RGB")
if im.size == (1080, 1350): shutil.copy(src, out); print(f"IG ok 1080x1350 {out} (copied)"); sys.exit(0)
from PIL import ImageFilter
arr = np.asarray(im.filter(ImageFilter.MedianFilter(5))).astype(np.int16); H, W, _ = arr.shape   # median: paper texture specks are not content (8 Dec)
corners = np.concatenate([arr[:8, :8].reshape(-1, 3), arr[:8, -8:].reshape(-1, 3), arr[-8:, :8].reshape(-1, 3), arr[-8:, -8:].reshape(-1, 3)])
bg = np.median(corners, 0); diff = np.abs(arr - bg).sum(2) > 30
if np.abs(np.asarray(im).astype(np.int16)[:60, :60] - bg).sum(2).std() > 6:   # refit the FLAT picture, then add the paper finish (feedback 8 Dec)
    print("WARNING: this picture already has the paper texture - refit the flat picture instead, then run soft_paper on the result")
rows, cols = np.where(diff.any(1))[0], np.where(diff.any(0))[0]
if rows.size == 0: print("no content found"); sys.exit(3)
y0, y1, x0, x1 = rows[0], rows[-1] + 1, cols[0], cols[-1] + 1
B = int(a[a.index("--border") + 1]) if "--border" in a else int(min(100, max(20, round(min(x0, y0, W - x1, H - y1) * 1080 / W))))
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__))); from equal_border import fit   # equal border on all four sides (user 6 Dec 15:09)
canvas, info = fit(im.crop((x0, y0, x1, y1)), tuple(int(v) for v in bg), 1080, 1350, B, centre_chart=True)
if not info["ok"]:
    for B2 in (100, 80, 60, 40, 20):
        canvas, info = fit(im.crop((x0, y0, x1, y1)), tuple(int(v) for v in bg), 1080, 1350, B2, centre_chart=True)
        if info["ok"]: B = B2; break
canvas.save(out, **({"format": "PNG", "optimize": True} if out.lower().endswith(".png") else {"format": "JPEG", "quality": 95, "subsampling": 0}))
print(f"IG ok 1080x1350 {out} (refitted from {W}x{H}, border {B})")
