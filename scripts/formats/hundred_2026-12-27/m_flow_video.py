#!/usr/bin/env python3
"""TEST (27 Dec 2026, user asked for it): the 'Who gets what' video built from the picked M picture (Red rule kit, top 1% at the top).
The finished M card (1080x1350) is drawn into a 1440x2560 frame (the card exactly fills Instagram's 4:5 feed crop, y 380-2180) and
money streaks flow left to right along every ribbon, in the 13 Dec flow-video style: short equal streaks, same speed, random lanes,
a soft solid colour (ribbon fill mixed 42% toward its node colour, so overlaps never darken), clipped to the ribbons, seamless loop.
  python3 m_flow_video.py CARD.svg OUT.mp4 [--secs 8.8] [--audio loop.wav]"""
import sys, re, subprocess, os, random, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
SVG, OUT = a[0], a[1]; SECS = float(opt("--secs", 8.8)); AUD = opt("--audio"); FPS = 30
FW, FH = 1440, 2560; S = FW / 1080; OY = (FH - 1350 * S) / 2; SS = 2          # supersample the streak layer
svg = open(SVG).read()
bg = re.search(r'<rect width="1080" height="1350" fill="(#[0-9A-Fa-f]{6})"', svg).group(1)
rib = re.findall(r'<path d="M([\d.]+),([\d.]+)C[\d.]+,[\d.]+ [\d.]+,[\d.]+ ([\d.]+),([\d.]+)V([\d.]+)C[\d.]+,[\d.]+ [\d.]+,[\d.]+ [\d.]+,([\d.]+)Z" fill="(#\w{6})"/><rect[^>]*fill="(#\w{6})"', svg)
hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
subprocess.run(["rsvg-convert", "-w", str(FW), SVG, "-o", "/tmp/mcard.png"], check=True)
card = Image.open("/tmp/mcard.png").convert("RGB")
base = Image.new("RGB", (FW, FH), bg); base.paste(card, (0, int(round(OY))))
cub = lambda p0, p1, p2, p3, t: (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3
X = lambda v: v * S; Y = lambda v: v * S + OY
R = []
for xa, y0, xb, y1, y1b, y0b, fill, node in rib:
    xa, y0, xb, y1, y1b, y0b = map(float, (xa, y0, xb, y1, y1b, y0b))
    col = tuple(int(v) for v in hx(fill) * 0.58 + hx(node) * 0.42)
    R.append(dict(xa=xa, xb=xb, t0=y0, t1=y1, b0=y0b, b1=y1b, fill=hx(fill), col=col))
# chart box (streak layer covers only this, at 2x)
bx0, bx1 = X(min(r["xa"] for r in R)) - 4, X(max(r["xb"] for r in R)) + 4
by0, by1 = Y(min(r["t0"] for r in R)) - 4, Y(max(max(r["b0"], r["b1"]) for r in R)) + 4
BW, BH = int((bx1 - bx0) * SS), int((by1 - by0) * SS)
def pt(r, t, v):
    x = cub(r["xa"], (r["xa"] + r["xb"]) / 2, (r["xa"] + r["xb"]) / 2, r["xb"], t)
    top = cub(r["t0"], r["t0"], r["t1"], r["t1"], t); bot = cub(r["b0"], r["b0"], r["b1"], r["b1"], t)
    return ((X(x) - bx0) * SS, (Y(top + v * (bot - top)) - by0) * SS)
# ribbon masks (eroded 2 px) so no streak leaves its own ribbon
masks = []
for r in R:
    m = Image.new("L", (BW, BH), 0); d = ImageDraw.Draw(m)
    poly = [pt(r, t / 120, 0) for t in range(121)] + [pt(r, t / 120, 1) for t in range(120, -1, -1)]
    d.polygon(poly, fill=255); masks.append(m.filter(ImageFilter.MinFilter(5)))
rnd = random.Random(20261227); LEN, WID = 18 * S * SS, 5 * S * SS
streaks = []
for i, r in enumerate(R):
    area = (abs(r["b0"] - r["t0"]) + abs(r["b1"] - r["t1"])) / 2 * (r["xb"] - r["xa"])
    n = max(4, int(area / 21 ** 2)); arclen = (r["xb"] - r["xa"]) * 1.08
    cyc = max(1, round(70 * SECS / (arclen * S / S)))            # ~70 px/s (card units), whole passes per loop
    for k in range(n): streaks.append((i, rnd.uniform(0.1, 0.9), (k + rnd.random() * 0.6) / n, cyc))
N = int(round(SECS * FPS)); os.makedirs("/tmp/mframes", exist_ok=True)
ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-"]
                      + (["-stream_loop", "-1", "-i", AUD, "-shortest", "-c:a", "aac", "-b:a", "192k"] if AUD else [])
                      + ["-c:v", "libx264", "-preset", "slow", "-crf", "10", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                         "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", "-t", f"{SECS}", OUT], stdin=subprocess.PIPE)
crop = base.crop((int(bx0), int(by0), int(bx0) + int(BW / SS), int(by0) + int(BH / SS)))
for f in range(N):
    ph = f / N; layers = [Image.new("RGBA", (BW, BH), (0, 0, 0, 0)) for _ in R]; dr = [ImageDraw.Draw(l) for l in layers]
    for i, v, p0, cyc in streaks:
        r = R[i]; t = (p0 + ph * cyc) % 1.0
        fade = min(1, t / 0.06, (1 - t) / 0.06)                       # ends fade by colour, not transparency
        c = tuple(int(r["fill"][j] + (r["col"][j] - r["fill"][j]) * fade) for j in range(3))
        dt = LEN / ((r["xb"] - r["xa"]) * S * SS) / 2
        a_, b_ = pt(r, max(0, t - dt), v), pt(r, min(1, t + dt), v)
        dr[i].line([a_, b_], fill=c + (255,), width=int(WID))
    fr = crop.copy().convert("RGBA")
    for l, m in zip(layers, masks):
        l.putalpha(Image.fromarray(np.minimum(np.asarray(l.split()[3]), np.asarray(m))))
        fr.alpha_composite(l.resize(crop.size, Image.BOX))
    out = base.copy(); out.paste(fr.convert("RGB"), (int(bx0), int(by0)))
    ff.stdin.write(out.tobytes())
ff.stdin.close(); ff.wait(); print("done", OUT, N, "frames")
