#!/usr/bin/env python3
"""Facebook reel with ONLY THE CHART in the feed preview (user, 5 Dec 2026: "for animated reels have some with the headline and source and logo
outside the safe zone so in the Facebook feed it will just show the chart until they click on it ... give it different ranges so it's not
exactly the same each time").

Facebook's feed shows a reel cropped to 4:5 around the middle. This re-lays the finished Facebook reel so that:
  - the CHART fills the 4:5 preview (y 285 to 1635), coming close to its edges: a gap of 6 to 36 px from the TOP of the preview (the chart sits
    up there) and 18 to 56 px at the sides, drawn per post; the chart is scaled up as a whole until the tighter limit is reached;
  - the TITLE (and subtitle) sits ABOVE y 273, the top drawn from 60 to 140 px;
  - the TAKEAWAY, SOURCE and LOGO sit BELOW y 1647 (the logo left, centre or right, drawn per post).
So in the feed only the chart shows; tapped open, the full reel shows the headline above and the source below. Nothing is cropped or
stretched: each part is moved and scaled as a whole. Works on any finished 1080x1920 Facebook reel of a card (fb_solid.py or fb_build.py sweep).

  python3 fb_split.py IN-fb.mp4 CARD.svg|auto OUT-fb.mp4      (auto = the animated HTML series: header, chart and footer found from the video) [--seed N] [--auto --series ID --log playbook/league/fb_split_log.jsonl]
--auto: decides per post whether to split at all (about half the posts, never three the same in a row for a series); prints
"SKIP" and exits 7 when this post keeps the normal layout (then post IN unchanged). Exit 4 = the title or the bottom block cannot fit
outside the preview without going under 60% of its size (post IN unchanged and say so). Prints "ok split ..." with the drawn values."""
import os, re, sys, json, random, subprocess, datetime, numpy as np
from PIL import Image
a = sys.argv[1:]; opt = lambda f, d=None: (a[a.index(f) + 1] if f in a else d)
IN, SVG, OUT = a[0], a[1], a[2]; FW, FH, CX, CY = 1080, 1920, 66, 310
TOP_LIMIT, BOT_LIMIT = 273, 1647                       # 4:5 crop of 1080x1920 = y 285..1635; 12 px clear of it
rng = random.Random(opt("--seed", os.path.basename(OUT)))
LOG = opt("--log"); SERIES = opt("--series", "")
if "--auto" in a:
    past = [json.loads(l_) for l_ in open(LOG)] if LOG and os.path.exists(LOG) else []
    mine = [r_["split"] for r_ in past if r_.get("series") == SERIES][-2:]
    split = rng.random() < 0.5
    if len(mine) == 2 and mine[0] == mine[1]: split = not mine[1]
    if not split:
        if LOG: open(LOG, "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": SERIES, "file": os.path.basename(OUT), "split": False}) + "\n")
        print("SKIP: this post keeps the normal layout"); sys.exit(7)
AUTO = SVG == "auto"                              # the animated HTML series have no card SVG: find header, chart and footer bands from the video itself
svg = "" if AUTO else open(SVG).read(); groups = dict(re.findall(r'<g id="(\w+)">(.*?)\n</g>', svg, re.S))
MASK = {}
def box(ids, key=None):
    body = "".join(f"<g>{groups[i]}</g>" for i in ids if i in groups)
    if not body: return None
    open("/tmp/_fs.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 948 1300" width="948" height="1300">{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", "948", "/tmp/_fs.svg", "-o", "/tmp/_fs.png"], check=True)
    m = np.asarray(Image.open("/tmp/_fs.png").convert("RGBA"))[..., 3] > 8
    if not m.any(): return None
    if key:                                       # the part's own shape (grown a few px) in frame coordinates: parts are cut along their shapes, not rectangles
        full = Image.new("L", (FW, FH), 0); full.paste(Image.fromarray((m * 255).astype(np.uint8)), (CX, CY))
        from PIL import ImageFilter
        MASK[key] = full.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.2))
    ys, xs = np.where(m); return (CX + xs.min() - 4, CY + ys.min() - 4, CX + xs.max() + 5, CY + ys.max() + 5)
def bands():
    """header / chart / footer as full-width bands split at the widest empty gaps (over EVERY frame, so nothing that moves crosses a cut)"""
    from PIL import ImageFilter
    d0 = subprocess.Popen(["ffmpeg", "-v", "error", "-i", IN, "-vf", f"fps=3,scale={FW}:{FH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    U = None; bgc = None
    while True:
        raw = d0.stdout.read(FW * FH * 3)
        if len(raw) < FW * FH * 3: break
        f = np.frombuffer(raw, np.uint8).reshape(FH, FW, 3).astype(np.int16)
        if bgc is None: bgc = np.median(np.concatenate([f[:40, :40].reshape(-1, 3), f[-40:, -40:].reshape(-1, 3)]), 0)
        m = np.abs(f - bgc).max(2) > 34
        U = m if U is None else (U | m)
    U = np.asarray(Image.fromarray((U * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))) > 0       # drop paper-grain specks
    rows = U.mean(1) > 0.0015; ys = np.where(rows)[0]
    if not len(ys): return None
    top, bot = ys[0], ys[-1]; gaps = []; y = top
    while y <= bot:
        if not rows[y]:
            y0 = y
            while y <= bot and not rows[y]: y += 1
            gaps.append((y0, y))
        y += 1
    span = bot - top
    hg = [g for g in gaps if g[0] < top + 0.45 * span and g[1] - g[0] >= 18]; fg = [g for g in gaps if g[1] > bot - 0.30 * span and g[1] - g[0] >= 18]
    if not hg or not fg: return None
    h = max(hg, key=lambda g: g[1] - g[0]); fo = max(fg, key=lambda g: g[1] - g[0])
    if h[1] >= fo[0]: return None
    def xb(y0, y1):
        cols = np.where(U[y0:y1].any(0))[0]; return (max(0, cols[0] - 4), y0, min(FW, cols[-1] + 5), y1)
    return {"title": xb(top - 4, h[0] + 2), "chart": xb(h[1] - 2, fo[0] + 2), "footer": xb(fo[1] - 2, bot + 5), "source": None, "logo": None}
FIX = ("title", "footer", "source", "logo"); CH = [g for g in groups if g not in FIX]
if AUTO:
    B = bands()
    if not B: print("could not find a clear header, chart and footer in this video"); sys.exit(4)
    for k_, b_ in B.items():
        if b_: MASK[k_] = Image.new("L", (FW, FH), 255)
else: B = {"title": box(["title"], "title"), "chart": box(CH, "chart"), "footer": box(["footer"], "footer"), "source": box(["source"], "source"), "logo": box(["logo"], "logo")}
if not B["title"] or not B["chart"]: print("card has no title or chart group"); sys.exit(4)
# ---- draw this post's layout
band_h = 1350; band_top = (FH - band_h) // 2                     # the 4:5 feed preview (user 5 Dec: "I don't think it's ever cropped as a square")
inner = rng.randint(6, 36); side = rng.randint(18, 56)                 # how close the chart comes to the preview's edges varies per post
cw, ch = B["chart"][2] - B["chart"][0], B["chart"][3] - B["chart"][1]
cs = min((FW - 2 * side) / cw, (band_h - 2 * inner) / ch); cx = (FW - cw * cs) / 2; cy = band_top + inner     # pushed up to the top of the preview (user 5 Dec: "the chart can pan up closer"); the gap is drawn per post
t_top = rng.randint(60, 140); tw, th = B["title"][2] - B["title"][0], B["title"][3] - B["title"][1]
ts = min(rng.uniform(0.85, 1.1), (TOP_LIMIT - t_top) / th, (FW - 2 * 66) / tw)
if ts < 0.6:
    t_top = 40; ts = min((TOP_LIMIT - t_top) / th, (FW - 2 * 66) / tw)
    if ts < 0.6: print(f"title too tall to sit above the preview (would be {ts:.0%} of its size)"); sys.exit(4)
tx = 66 if rng.random() < 0.7 else (FW - tw * ts) / 2
parts = [k for k in ("footer", "source") if B[k]]; gap = rng.randint(10, 22)
bh = sum((B[k][3] - B[k][1]) for k in parts) + gap * (len(parts) - 1); bw = max((B[k][2] - B[k][0]) for k in parts) if parts else 0
lw, lh = ((B["logo"][2] - B["logo"][0]), (B["logo"][3] - B["logo"][1])) if B["logo"] else (0, 0)
logo_side = rng.choice(("left", "right", "centre")) if B["logo"] else None
need_h = bh + ((lh + gap) if logo_side == "centre" else 0); avail = FH - 60 - BOT_LIMIT
bs = min(1.0, avail / max(need_h, 1), (FW - 2 * 66 - (lw + 24 if logo_side in ("left", "right") else 0)) / max(bw, 1))
if bs < 0.6: print(f"takeaway and source too big to sit below the preview ({bs:.0%})"); sys.exit(4)
b_top = BOT_LIMIT + rng.randint(0, max(0, int(avail - need_h * bs)) // 2)
place = {}; y = b_top; x0 = 66 + ((lw + 24) if logo_side == "left" else 0)
if logo_side == "centre": place["logo"] = (1.0, (FW - lw) / 2, y); y += lh + gap
for k in parts:
    place[k] = (bs, x0 if logo_side != "centre" else (FW - (B[k][2] - B[k][0]) * bs) / 2, y); y += (B[k][3] - B[k][1]) * bs + gap
if logo_side == "left": place["logo"] = (1.0, 66, b_top)
if logo_side == "right": place["logo"] = (1.0, FW - 66 - lw, b_top)
place["title"] = (ts, tx, t_top); place["chart"] = (cs, cx, cy)
for k, (s_, x_, y_) in place.items():
    w_, h_ = (B[k][2] - B[k][0]) * s_, (B[k][3] - B[k][1]) * s_
    if x_ < 0 or y_ < 0 or x_ + w_ > FW or y_ + h_ > FH: print(f"{k} would leave the frame"); sys.exit(4)
assert place["title"][2] + th * ts <= TOP_LIMIT + 0.5 and min(v[2] for k, v in place.items() if k not in ("title", "chart")) >= BOT_LIMIT - 0.5
# ---- re-lay every frame
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", IN], capture_output=True, text=True).stdout.strip()
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", IN, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
r0 = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", IN], capture_output=True, text=True).stdout.strip().split(",")
if (int(r0[0]), int(r0[1])) != (FW, FH): print(f"expects a 1080x1920 reel, got {r0[0]}x{r0[1]}"); sys.exit(4)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", r0[2], "-i", "-", "-i", IN, "-map", "0:v", "-map", "1:a?",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                        "-c:a", "copy", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
bg = None; n = 0
while True:
    raw = dec.stdout.read(FW * FH * 3)
    if len(raw) < FW * FH * 3: break
    fr = Image.frombuffer("RGB", (FW, FH), raw)
    if bg is None: bg = tuple(int(v) for v in np.asarray(fr)[20:40, 20:40].reshape(-1, 3).mean(0))
    out = Image.new("RGB", (FW, FH), bg)
    for k, (s_, x_, y_) in place.items():
        b = B[k]; piece = fr.crop(b); pm = MASK[k].crop(b)
        if abs(s_ - 1) > 1e-3:
            sz = (max(1, round(piece.width * s_)), max(1, round(piece.height * s_))); piece = piece.resize(sz, Image.LANCZOS); pm = pm.resize(sz, Image.LANCZOS)
        out.paste(piece, (round(x_), round(y_)), pm)
    enc.stdin.write(out.tobytes()); n += 1
enc.stdin.close(); enc.wait()
info = {"band_h": band_h, "chart_scale": round(cs, 3), "title_top": t_top, "title_scale": round(ts, 3), "logo": logo_side, "bottom_scale": round(bs, 3)}
if LOG: open(LOG, "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": SERIES, "file": os.path.basename(OUT), "split": True} | info) + "\n")
print("ok split " + json.dumps(info))
