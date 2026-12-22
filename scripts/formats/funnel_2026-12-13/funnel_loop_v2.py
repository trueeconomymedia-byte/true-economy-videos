#!/usr/bin/env python3
"""FUNNEL series video = the "wide funnel" STILL with money flowing down it as a seamless loop (user 10 Dec 2026: "use this chart
style and have the money flow from the top to the bottom like my other loop ones, 5-7 seconds"; prefers the still to the count-down build).
  python3 funnel_picture.py data.json PRE --geom PRE-geom.json [--title ...]      (picture + ribbon geometry, no static dashes)
  python3 funnel_loop.py PRE.svg PRE-geom.json OUT.mp4 [--secs 6] [--audio loop.wav]
-> 1080x1920, 30 fps. The 4:5 picture is scaled to keep TikTok's right-hand buttons clear and centred on the same background.
Dashes travel top to bottom along every ribbon (blue column, red costs peeling off, gold to the profit), each completes whole
laps in the loop so the last frame meets the first; they fade in/out at the ends and never cross the mouth labels."""
import sys, os, json, math, random, subprocess
import cairocffi as cairo
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
SVG, GEOM, OUT = a[0], a[1], a[2]; SECS = float(opt("--secs", 6)); FPS = 30; N = int(SECS * FPS)
G = json.load(open(GEOM)); W, H = 1080, 1920; S = float(opt("--scale", 1.0)); CW = round(G["W"] * S); CH = round(G["H"] * S)   # with funnel_picture --video --h 1390: everything inside the 4:5 centre that Instagram feed/Explore shows (10 Dec 20:34)
OX, OY = 0, 0
# user 10 Dec 20:31: coin flip per post - flat background or the card PAPER (chart printed into it: multiply blend)
PM = opt("--paper", "auto"); PAPER = (random.SystemRandom().random() < 0.5) if PM == "auto" else PM in ("1", "yes", "paper")
svg = open(SVG).read()
if PAPER: svg = svg.replace(f'<rect width="{G["W"]}" height="{G["H"]}" fill="{G["bg"]}"/>', "", 1); open(OUT + ".nobg.svg", "w").write(svg); SVG = OUT + ".nobg.svg"
png = OUT + ".base.png"; subprocess.run(["rsvg-convert", "-w", str(CW), "-h", str(CH), SVG, "-o", png], check=True)
PAPER_PNG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets_public", "True-Economy_card-paper_1080x1920.png")
paper = cairo.ImageSurface.create_from_png(PAPER_PNG) if PAPER else None
base = cairo.ImageSurface.create_from_png(png)
bg = tuple(int(G["bg"][i:i + 2], 16) / 255 for i in (1, 3, 5))
def sm(t): return t * t * (3 - 2 * t)
rnd = random.Random(OUT); dashes = []
# user 13 Dec 2026: match the proven flow videos (video_card_flat.py "flow"): one streak per ~31 px square of ribbon, phases spread
# evenly with jitter, lanes random, every streak the SAME length (~30 px) and the SAME speed (~70 px/s) on every ribbon
SP = float(opt("--spacing", 21)); SPEED = float(opt("--speed", 70)); DL = float(opt("--dash", 18))
for r in G["ribbons"]:
    L_ = abs(r["y1"] - r["y0"]) + 1; wd = (abs(r["a1"] - r["a0"]) + abs(r["b1"] - r["b0"])) / 2
    k = int(max(3, round(wd * L_ / SP ** 2))); laps = int(max(1, round(SPEED * SECS / L_)))
    for i in range(k):
        dashes.append((r, (i + rnd.random() * 0.8) / k, 0.04 + 0.92 * rnd.random(), DL / L_, laps))
def pt(r, t, u):
    s = sm(t); xa = r["a0"] + (r["b0"] - r["a0"]) * s; xb = r["a1"] + (r["b1"] - r["a1"]) * s
    return xa + (xb - xa) * u, r["y0"] + (r["y1"] - r["y0"]) * t
def hidden(x, y): return any(b0 - 8 < x < b1 + 8 and c0 - 8 < y < c1 + 8 for (b0, c0, b1, c1) in G["avoid"])
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
if opt("--audio"): cmd += ["-stream_loop", "-1", "-i", opt("--audio"), "-shortest", "-c:a", "aac", "-b:a", "192k"]
cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT + ".tmp.mp4"]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); card = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
# user 13 Dec 2026 (reference: the US tax-dollar flow): streaks a SOFT shade, close to their ribbon's own light fill, and SOLID so
# overlapping streaks never get darker. Each streak = ribbon fill mixed TONE of the way toward the dash colour; the ends fade by mixing
# back to the fill (not by transparency). Streaks are drawn on the flat card first, then the card is printed onto the paper once.
FILL = {"#3670D0": "#B3CDEC", "#D94437": "#F2C4BC", "#C89B12": "#FBE3A0", "#249972": "#B2DCCE", "#F0C33A": "#FBE3A0"}
TONE = float(opt("--tone", 0.42))
hx = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
for f in range(N):
    k_ = cairo.Context(card); k_.set_operator(cairo.OPERATOR_SOURCE); k_.set_source_rgba(0, 0, 0, 0); k_.paint(); k_.set_operator(cairo.OPERATOR_OVER)
    k_.set_source_surface(base, OX, OY); k_.paint()
    k_.translate(OX, OY); k_.scale(S, S); k_.set_line_cap(cairo.LINE_CAP_BUTT); k_.set_line_width(5)
    for r, t0, u, ln, laps in dashes:
        t = (t0 + laps * f / N) % 1.0
        if t + ln > 0.98 or t < 0.02: continue
        (x1, y1), (x2, y2) = pt(r, t, u), pt(r, t + ln, u)
        if hidden(x1, y1) or hidden(x2, y2): continue
        fade = max(0.0, min(1, (t - 0.02) / 0.08, (0.98 - t - ln) / 0.08))
        dc = hx(r["dash"]); fc = hx(FILL.get(r["dash"].upper(), r["dash"])); m = TONE * fade
        k_.set_source_rgb(*(fc[i] + (dc[i] - fc[i]) * m for i in range(3))); k_.move_to(x1, y1); k_.line_to(x2, y2); k_.stroke()
    card.flush()
    c = cairo.Context(surf)
    if PAPER: c.set_source_surface(paper, 0, 0); c.paint(); c.set_operator(cairo.OPERATOR_MULTIPLY)
    else: c.set_source_rgb(*bg); c.paint()
    c.set_source_surface(card, 0, 0); c.paint()
    surf.flush(); p.stdin.write(bytes(surf.get_data()))
p.stdin.close(); p.wait(); os.replace(OUT + ".tmp.mp4", OUT); os.remove(png); print("ok", OUT, f"{SECS}s", "paper" if PAPER else "flat")
