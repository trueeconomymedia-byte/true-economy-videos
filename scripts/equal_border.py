#!/usr/bin/env python3
"""Equal border on all four sides at ANY post size (user, 6 Dec 2026: "the borders should always be even either side, so things will need
stretching to fit"). The content is never cropped or distorted: the EMPTY horizontal gaps inside it (title -> chart, chart -> takeaway,
takeaway -> source ...) are squeezed when the content is too tall for the size, or opened up when it is too wide, until its shape matches the
space inside the border exactly. Text and chart keep their proportions.

  from equal_border import fit
  img, info = fit(content_rgba, bg_rgb, PW, PH, B)       # content_rgba: the card with a transparent background (or RGB on bg_rgb)
      info = {"ok": True/False, "border": B, "sides": mx, "top": my, "note": ...}
  python3 equal_border.py IN.png OUT.png 1080x1080 [--border 60] [--bg 251,249,240]
If squeezing every gap to its minimum is still not enough (a tall card asked to be square), info["ok"] is False and the note says to rebuild
the card at that shape (TE_CARD_H) or choose a taller size. Opening gaps is capped so no gap grows more than 5x (and 260 px)."""
import sys
import numpy as np
from PIL import Image
def _bands(mask_rows, min_len):
    out, st = [], None
    for y, filled in enumerate(list(mask_rows) + [True]):
        if not filled: st = y if st is None else st
        elif st is not None:
            if y - st >= min_len: out.append((st, y - st))
            st = None
    return out
def fit(content, bg, PW, PH, B):
    im = content.convert("RGBA") if content.mode != "RGBA" else content
    a = np.asarray(im).astype(np.int16)
    if (a[..., 3] < 255).any(): mask = a[..., 3] > 8
    else: mask = np.abs(a[..., :3] - np.array(bg)).sum(2) > 30
    ys, xs = np.where(mask)
    if not len(ys): return Image.new("RGB", (PW, PH), tuple(bg)), {"ok": False, "note": "empty content"}
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); mask = mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    w, h = im.size; target_h = w * (PH - 2 * B) / (PW - 2 * B)        # the height this content needs for the inner box's shape
    rows = mask.mean(1) > 0.0004; bands = [b for b in _bands(rows, 8) if b[0] > 0 and b[0] + b[1] < h]
    plan = {}                                                           # band start -> new length
    need = h - target_h
    if need > 0.5:                                                      # too tall: squeeze gaps (each keeps >= 15% and >= 6 px)
        for kf in (0.5, 0.3, 0.15):
            spare = {b0: bl - max(6, int(-(-bl * kf // 1))) for b0, bl in bands}
            if sum(spare.values()) >= need: break
        tot = sum(spare.values())
        if tot > 0:
            take = min(1.0, need / tot); plan = {b0: bl - round(spare[b0] * take) for b0, bl in bands}
    elif need < -0.5 and bands:                                         # too wide: open the gaps, biggest first, each up to 5x / +260 px
        extra = -need; room = {b0: min(bl * 4, 260) for b0, bl in bands}; tot = sum(room.values())
        if tot > 0:
            give = min(1.0, extra / tot); plan = {b0: bl + round(room[b0] * give) for b0, bl in bands}
    if plan:                                                            # rebuild the content with the new gap heights
        parts, y = [], 0
        for b0, bl in sorted(bands):
            parts.append(im.crop((0, y, w, b0))); nl = plan.get(b0, bl)
            parts.append(Image.new("RGBA", (w, max(0, nl)), (0, 0, 0, 0))); y = b0 + bl
        parts.append(im.crop((0, y, w, h)))
        nh = sum(p.height for p in parts); new = Image.new("RGBA", (w, nh), (0, 0, 0, 0)); yy = 0
        for p in parts:
            new.paste(p, (0, yy)); yy += p.height
        im = new; h = nh
    k = min((PW - 2 * B) / w, (PH - 2 * B) / h); pw, ph = round(w * k), round(h * k)
    canvas = Image.new("RGB", (PW, PH), tuple(int(v) for v in bg)); part = im.resize((pw, ph), Image.LANCZOS)
    mx, my = (PW - pw) // 2, (PH - ph) // 2; canvas.paste(part, (mx, my), part)
    ok = abs(mx - my) <= 2
    note = "equal on all four sides" if ok else (f"NOT equal (sides {mx}, top/bottom {my}): the card is too tall for {PW}x{PH} even with every gap squeezed; rebuild it at this shape (TE_CARD_H) or pick a taller size" if mx > my else f"NOT equal (sides {mx}, top/bottom {my}): too wide even with gaps opened; rebuild taller or pick a wider size")
    return canvas, {"ok": ok, "border": B, "sides": mx, "top": my, "note": note}
if __name__ == "__main__":
    a = sys.argv[1:]; opt = lambda k, d=None: (a[a.index(k) + 1] if k in a else d)
    PW, PH = (int(v) for v in a[2].lower().split("x")); B = int(opt("--border", 60)); bg = tuple(int(v) for v in opt("--bg", "251,249,240").split(","))
    img, info = fit(Image.open(a[0]), bg, PW, PH, B); img.save(a[1]); print(("ok " if info["ok"] else "") + info["note"], a[1]); sys.exit(0 if info["ok"] else 5)
