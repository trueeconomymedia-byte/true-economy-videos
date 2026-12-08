#!/usr/bin/env python3
"""Still card -> feed picture (user rule, 1 Dec 2026: "if there's no motion in the video it should use a still image ... crop it to
the optimal Instagram/Facebook size and post it as an image there instead of a reel").

    python3 feed_image.py <final video.mp4> <out.jpg>

Prints one line and exits:
  STILL ok 1080x1350 <out.jpg>     exit 0   the video never moves -> out.jpg is the 4:5 feed picture (the card content centred with an even border; FEED_FIT=crop = old centre crop)
  MOTION ...                        exit 2   something moves in the video -> NO picture; post the video as a reel as always
  OUTSIDE ...                       exit 3   the video is still, but text or chart would be cut off by the 4:5 crop -> NO picture; post the reel
Never crops content: the strips that the crop removes must be empty background."""
import os, sys, subprocess, numpy as np
from PIL import Image
def _fmt(out):   # 2 Dec 2026 (user): lossless PNG pictures when the file name ends .png; JPEG 95 otherwise
    return {"format": "PNG", "optimize": True} if out.lower().endswith(".png") else {"format": "JPEG", "quality": 95, "subsampling": 0, "optimize": True}
def frame(path, t, w=None):
    vf = ["-vf", f"scale={w}:-2"] if w else []
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", *vf, "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    if not r.stdout: raise SystemExit(f"could not read a frame at {t:.2f}s")
    import io; return Image.open(io.BytesIO(r.stdout)).convert("RGB")
def main():
    src, out = sys.argv[1], sys.argv[2]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
    ts = [dur * k / 8 for k in range(8)]; base = np.asarray(frame(src, ts[0], 360).convert("L"), np.float32); worst = 0.0
    for t in ts[1:]:
        f = np.asarray(frame(src, t, 360).convert("L"), np.float32); d = np.abs(f - base)
        worst = max(worst, float((d > 14).mean()))                      # share of pixels that changed clearly (compression shimmer stays far below)
    if worst > 0.0008: print(f"MOTION {worst:.4f} of the frame changes: post the video as a reel"); sys.exit(2)
    im = frame(src, min(0.5, dur / 2)); W, H = im.size; ch = round(W * 1.25); y0 = (H - ch) // 2
    if ch > H: print("OUTSIDE the video is not tall enough for a 4:5 crop"); sys.exit(3)
    a = np.asarray(im.convert("L"), np.float32)
    for nm, strip in (("top", a[:y0]), ("bottom", a[y0 + ch:])):
        if strip.size == 0: continue
        dev = np.abs(strip - np.median(strip)); frac = float((dev > 60).mean())
        if frac > 0.0015: print(f"OUTSIDE content in the {nm} strip would be cut off ({frac:.4f}): post the video as a reel"); sys.exit(3)
    # EVEN BORDER (user 1 Dec 2026: "a more consistent border, shift the title down and source and subheading up"): find the
    # content box on the solid background and fit it into 1080x1350 with the same margin on every side (MARGIN env, default 7% of
    # the width), centred, on the background colour. No redesign needed; FEED_FIT=crop restores the old plain centre crop.
    import os
    if os.environ.get("FEED_FIT", "even") == "crop":
        im.crop((0, y0, W, y0 + ch)).resize((1080, 1350), Image.LANCZOS).save(out, **_fmt(out))
        print(f"STILL ok 1080x1350 {out}"); return
    rgb = np.asarray(im, np.float32); bg = np.median(rgb.reshape(-1, 3)[:: 97], 0)
    cs = max(8, W // 20)
    if float(rgb[4:cs, 4:cs].std(axis=(0, 1)).max()) > 2.0:          # TEXTURED PAPER (old look, TE_SOLID=0): no clean content edge, so the border rule
        im.crop((0, y0, W, y0 + ch)).resize((1080, 1350), Image.LANCZOS).save(out, **_fmt(out))   # cannot work -> plain centre crop (2 Dec 2026)
        print(f"STILL ok 1080x1350 {out}"); return
    mask = np.abs(rgb - bg).max(2) > 24
    rows = np.where(mask.mean(1) > 0.0004)[0]; cols = np.where(mask.mean(0) > 0.0004)[0]
    if rows.size == 0: print("OUTSIDE no content found: post the video as a reel"); sys.exit(3)
    bx0, bx1, by0, by1 = cols[0], cols[-1] + 1, rows[0], rows[-1] + 1
    if (bx1 - bx0) > 0.97 * W and (by1 - by0) > 0.9 * H:             # textured background (TE_SOLID=0): no clean box -> old centre crop
        im.crop((0, y0, W, y0 + ch)).resize((1080, 1350), Image.LANCZOS).save(out, **_fmt(out))
        print(f"STILL ok 1080x1350 {out}"); return
    OW, OH = 1080, 1350; M = float(os.environ.get("MARGIN", 0.07)) * OW
    FH_ = os.environ.get("FEED_H")                # FACEBOOK PICTURE SIZE (user 5 Dec 2026: "different image dimensions for Facebook image posts"): FEED_H=1080-1350
    if FH_:                                       # picks one height in that range per file name (square 1:1 up to 4:5); Facebook's feed shows 1:1 to 4:5 uncropped
        import random as _r, zlib as _z
        lo_h, hi_h = [int(float(v)) for v in (FH_.split("-") + [FH_])[:2]] if "-" in FH_ else (int(float(FH_)), int(float(FH_)))
        OH = _r.Random(_z.crc32(("h" + os.path.basename(out)).encode())).choice([h for h in (1080, 1128, 1152, 1200, 1260, 1296, 1350) if lo_h <= h <= hi_h] or [hi_h])
    TB = float(os.environ.get("FEED_TB", 40))     # 40 PX TOP AND BOTTOM (user, 2 Dec 2026: "a 40px border top and bottom would look the best"): the card
    if TB > 0: M = TB                             # fills the height with exactly TB px above the title and below the source; the sides get at least TB px
                                                  # (usually more: the card keeps its own shape). FEED_TB=0 restores the 1 Dec equal-border rule.
    EQ = os.environ.get("FEED_EQ")                # FACEBOOK PICTURE (user, 5 Dec 2026): "vary it each post at random, anywhere from 20-60px border, equal on
    if EQ:                                        # all 4 sides". FEED_EQ=20-60 (or one number): the border is drawn from that range, fixed per file name, and the
        import random, zlib                       # card's empty gaps are squeezed or opened so the SAME border fits on all four sides. Instagram does not set it.
        lo_, hi_ = (EQ.split("-") + [EQ])[:2] if "-" in EQ else (EQ, EQ)
        M = float(random.Random(zlib.crc32(os.path.basename(out).encode())).randint(round(float(lo_)), round(float(hi_)))); TB = 0
        # TOP/BOTTOM BORDER VARIES (user 8 Dec 2026: "sometimes the top and bottom margin looks a little too much ... vary it from its max to being
        # half as wide as the left and right margin"): top/bottom = F x the side border, F drawn per file from FEED_TBR (default 0.5-1), never under 16 px.
        _tbr = os.environ.get("FEED_TBR", "0.5-1"); _a, _b = (_tbr.split("-") + [_tbr])[:2]
        FR = random.Random(zlib.crc32(("tb" + os.path.basename(out)).encode())).uniform(float(_a), float(_b))
    else:
        FR = 1.0
    MT = lambda m: max(16.0, m * FR) if EQ else m
    bw_, bh_ = bx1 - bx0, by1 - by0
    # TIGHTEN THE EMPTY GAPS FIRST (user 1 Dec 2026: the equal border alone looked "super zoomed out"): the tall card is
    # made 4:5-shaped by taking some height out of the EMPTY horizontal gaps inside it (subtitle -> chart, axis -> footer,
    # footer -> source), never out of text or chart. Each gap keeps at least half its height (and 8 px). Then the border can be
    # the same thin margin on all four sides without shrinking the card.
    part = im.crop((bx0, by0, bx1, by1)); rowc = mask[by0:by1].mean(1) > 0.0004
    need = bh_ - bw_ * (OH - 2 * MT(M)) / (OW - 2 * M)
    if need > 0 and os.environ.get("FEED_TIGHTEN", "1") == "1":
        bands, st = [], None
        for y in range(len(rowc)):
            if not rowc[y]: st = y if st is None else st
            elif st is not None: bands.append((st, y - st)); st = None
        rem = [(b0, bl, max(0, bl - max(8, -(-bl // 2)))) for b0, bl in bands if bl >= 12]
        if EQ:                                    # equal border: squeeze only as hard as needed - gaps keep 50%, then 30%, then 15% (never under 6 px)
            for kf in (0.5, 0.3, 0.15):
                rem = [(b0, bl, max(0, bl - max(6, int(-(-bl * kf // 1))))) for b0, bl in bands if bl >= 8]
                if sum(r for _, _, r in rem) >= need: break
        tot = sum(r for _, _, r in rem)
        if tot > 0:
            take = min(1.0, need / tot); drop = set()
            for b0, bl, r in rem:
                n = int(round(r * take)); keep_from = b0 + (bl - n) // 2
                drop.update(range(keep_from, keep_from + n))      # remove from the middle of the gap
            keep = [y for y in range(bh_) if y not in drop]
            arr = np.asarray(part)[keep]; part = Image.fromarray(arr); bh_ = arr.shape[0]
    if EQ:                                        # card too short for the chosen border: open the empty gaps (background rows only) until it fits
        need2 = bw_ * (OH - 2 * MT(M)) / (OW - 2 * M) - bh_
        if need2 > 1:
            arr = np.asarray(part); rc = (np.abs(arr.astype(np.float32) - bg).max(2) > 24).mean(1) > 0.0004; bands, st = [], None
            for y in range(len(rc)):
                if not rc[y]: st = y if st is None else st
                elif st is not None: bands.append((st, y - st)); st = None
            bands = [(b0, bl) for b0, bl in bands if bl >= 12]; tot = sum(bl for _, bl in bands)
            if tot > 0:
                idx = list(range(arr.shape[0])); ins = {b0 + bl // 2: int(round(need2 * bl / tot)) for b0, bl in bands}
                rows_ = []
                for y in idx: rows_.extend([y] * (1 + ins.get(y, 0)))
                arr = arr[rows_]; part = Image.fromarray(arr); bh_ = arr.shape[0]
    bx1, by1 = bx0 + bw_, by0 + bh_
    # EQUAL BORDER ON ALL FOUR SIDES (user 1 Dec 2026: "the headline has more space to the left of it than on top"): solve
    # (OW - 2m) / (OH - 2m) = content width / content height for m, so top, bottom, left and right margins are the same.
    # Used when m lands between 5% and 18% of the width; otherwise the minimum-margin fit below.
    if bh_ != bw_:
        m_eq = (OW * bh_ - OH * bw_) / (2 * (bh_ - bw_))
        if not EQ and TB <= 0 and M <= m_eq <= 0.18 * OW and os.environ.get("FEED_EQUAL", "1") == "1": M = m_eq
        if EQ:                                    # sides = m, top/bottom = F*m: solve (OW - 2m) / (OH - 2Fm) = content shape
            m_f = (OW * bh_ - OH * bw_) / (2 * (bh_ - FR * bw_)) if bh_ != FR * bw_ else M
            if abs(m_f - M) > 1 and float(lo_) <= m_f <= float(hi_): M = m_f     # the drawn border did not fit this card: use the equal border that does, if it is inside the range
    k = min((OW - 2 * M) / bw_, (OH - 2 * MT(M)) / bh_)
    pw, ph = round((bx1 - bx0) * k), round((by1 - by0) * k)
    # HIGHER QUALITY FACEBOOK PICTURE (user 8 Dec 2026): FEED_LONG=2048 draws the SAME layout at 2048 px on the long side (Facebook keeps
    # up to 2048 and compresses bigger uploads more gently). Layout is worked out at 1080 and only the output is scaled, from the full-size
    # source frame, so borders/gaps stay identical. Instagram and TikTok stay 1080 wide (their maximum).
    S = float(os.environ.get("FEED_LONG", 0) or 0) / max(OW, OH) if os.environ.get("FEED_LONG") else 1.0
    S = max(1.0, S); OWs, OHs = round(OW * S), round(OH * S); pws, phs = round(pw * S), round(ph * S)
    if pws > part.size[0] * 1.02: print(f"note: source is {part.size[0]} px wide, picture part {pws} px - slightly enlarged")
    part = part.resize((pws, phs), Image.LANCZOS)
    canvas = Image.new("RGB", (OWs, OHs), tuple(int(round(v)) for v in bg))
    canvas.paste(part, ((OWs - pws) // 2, (OHs - phs) // 2))
    canvas.save(out, **_fmt(out))
    if EQ:
        mx, my = round(((OWs - pws) // 2) / S), round(((OHs - phs) // 2) / S)
        print(f"border sides {round(M)} px, top/bottom {round(MT(M))} px ({FR:.2f} x) " + ("as planned" if abs(my - MT(M)) <= 2 and abs(mx - M) <= 2 else f"NOT equal: sides {mx} px, top/bottom {my} px (card could not be reshaped enough)"))
    if os.environ.get("FB_PAPER") == "1":                     # paper background option for Facebook/Instagram stills (user 6 Dec 2026)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paperize import paperize
        paperize(Image.open(out), bg).save(out, **_fmt(out)); print("paper background")
    print(f"STILL ok {OWs}x{OHs} {out}")
if __name__ == "__main__":
    _fh = os.environ.get("FEED_H", "")
    if "-" in _fh and len(sys.argv) > 2:          # size range: try the size drawn for this file first, then the next taller sizes, until the border can be equal
        import random as _r, zlib as _z
        lo_h, hi_h = [int(float(v)) for v in _fh.split("-")[:2]]; sizes = [h for h in (1080, 1128, 1152, 1200, 1260, 1296, 1350) if lo_h <= h <= hi_h] or [hi_h]
        first = _r.Random(_z.crc32(("h" + os.path.basename(sys.argv[2])).encode())).choice(sizes); tried = [first] + [h for h in sizes if h > first]
        for h in tried:
            r = subprocess.run([sys.executable] + sys.argv, env=dict(os.environ, FEED_H=str(h)), capture_output=True, text=True)
            if r.returncode != 0 or "NOT equal" not in r.stdout or h == tried[-1]: print(r.stdout, end=""); print(r.stderr, end="", file=sys.stderr); sys.exit(r.returncode)
    main()
