#!/usr/bin/env python3
"""Facebook copy of a FLOW card where the chart's SECTIONS ARRIVE ONE AT A TIME (user, 5 Dec 2026: "I don't want any zoom. Instead sections should
be added onto the chart separately or move themselves"). No zoom, no camera: the card never moves; each flow ribbon grows along its own direction,
already carrying its moving streaks, one after another. Then the whole chart stays on screen and the video ends once (nothing plays twice, which is
what Meta's "looping video" rule is about).

  python3 fb_build.py CHART.svg OUT-fb.mp4 --style auto --series <id> --log playbook/league/fb_build_log.jsonl [--order 2,0,1] [--build 3.2] [--seed N] [--no-cover] [--src FLAT.mp4]
  --style sweep | still | auto. sweep = sections grow in one by one (the approved look); still = a PICTURE of the finished chart for Facebook
  (written as OUT with .png, 4:5 with a random equal border 20-100 px; post it as a picture, not a reel). auto = one of the two at random, never
  three the same in a row for a series. together / rise / widen / fade were retired by the user on 5 Dec (only if named, never auto).
  Build time and how sharply sections settle also vary a little per post. Every run appends what it used to the log.
  env: LOOP_LEN (>= 10), AUDIO, SEED and any look env, exactly as for the main video (it renders its own flat source with video_card_flat.py).

What is on screen:
  0.0-0.2 s   the WHOLE finished chart (so the cover / thumbnail is the full card; skip with --no-cover)
  then        title, takeaway, source, logo and the labels where each section STARTS are there from the first frame; nothing from the END of the chart is
              shown before its section reaches it (end labels, values and node bars arrive with their section). The sections
              (the flow / vflow ribbons in CHART.anim.json, in --order or in story order: by stage, then top to bottom) grow in one by one,
              each moving from its first frame; all in within about 4.5 s
  then        the whole chart for at least 5 s, streaks still running
  last 1.2 s  the streaks settle to the clean chart and the music fades
Prints "ok <seconds>s sections=<n>". Exit 5 = video too short (use a longer loop); exit 6 = the card has no flow sections (use fb_solid.py)."""
import os, re, json, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
a = sys.argv[1:]; opt = lambda f, d=None: (a[a.index(f) + 1] if f in a else d)
SVG, OUT = a[0], a[1]; COVER = "--no-cover" not in a
here = os.path.dirname(os.path.abspath(__file__)); FW, FH, FPS, CX, CY = 1080, 1920, 30, 66, 310; XF, HOLD = 0.7, 1.2
anim = {}
for p_ in (SVG.replace(".svg", ".anim.json"), SVG.replace(".svg", ".ribbons.json")):
    if os.path.exists(p_):
        d_ = json.load(open(p_)); anim.update(d_ if isinstance(d_, dict) else ({"flow": d_} if "flow" not in anim else {}))
secs = [("h", f) for f in anim.get("flow", [])] + [("v", f) for f in anim.get("vflow", [])]
if not secs and opt("--style") != "still": print("no flow sections on this card"); sys.exit(6)   # a still picture works for any card (Facebook pictures only, 6 Dec)
if opt("--order"): secs = [secs[int(i)] for i in opt("--order").split(",")]
else: secs.sort(key=lambda s_: (round(s_[1][0] / 40), min(s_[1][1], s_[1][2])))          # by stage (start position), then top to bottom / left to right
# BUILD STYLES (user 5 Dec 2026: "each time should be animated slightly differently, just not zoomed in"). No style moves the camera.
#   sweep     each section grows along its own direction, one after another (the approved Berkshire sample)
#   together  all sections grow along their direction at once, slightly staggered
#   rise      each section rises from its lowest edge upwards (vflow: from its left edge), one after another
#   widen     each section opens out from its centre line to its full thickness, one after another
#   fade      each section fades in, one after another, streaks already running
STYLES = ("sweep", "still")                     # user 5 Dec 15:08: rise, widen, fade and together "don't look good" -> retired (still callable by name, never auto);
OLD_STYLES = ("together", "rise", "widen", "fade")  # "still" = the Facebook post is a PICTURE of the finished chart instead of a reel
import random, datetime
STYLE = opt("--style", "sweep"); LOG = opt("--log"); SERIES = opt("--series", "")
past = []
if LOG and os.path.exists(LOG):
    past = [json.loads(l_) for l_ in open(LOG) if l_.strip()]
rng = random.Random(opt("--seed", os.path.basename(OUT)))
if STYLE == "auto":                                    # least used lately for this series, never the same as its previous post
    mine = [r_["style"] for r_ in past if r_.get("series") == SERIES][-6:]
    cands = list(STYLES)
    if len(mine) >= 2 and mine[-1] == mine[-2]: cands = [st for st in cands if st != mine[-1]]          # never three the same in a row
    STYLE = rng.choice(cands)
assert STYLE in STYLES + OLD_STYLES, f"--style one of {STYLES} or auto"
n = len(secs); T0 = 0.2 if COVER else 0.0
TB = float(opt("--build", round(min(4.4, max(2.4, 1.3 * n)) * rng.uniform(0.85, 1.1), 2)))          # build time varies a little per post
EXPO = rng.choice((2.0, 2.4, 3.0))                                                                   # how sharply each section settles
if STYLE == "together": step = min(0.3, TB / (4 * n)); dur_s = TB - step * (n - 1)
else: step = TB / (n + 0.35); dur_s = step * 1.35
NEED = T0 + TB + float(os.environ.get("FB_MINHOLD", 5.0)) - HOLD          # FB_MINHOLD: whole-chart hold (TikTok build uses 3.5 to stay <= 10 s)
if float(os.environ.get("LOOP_LEN", 10)) < NEED - 0.05 and not opt("--src"): print(f"too short: LOOP_LEN {os.environ.get('LOOP_LEN', 10)} s, needs {NEED:.1f} s"); sys.exit(5)
src = opt("--src") or OUT[:-4] + "-flat.mp4"
if not opt("--src"): subprocess.check_call([sys.executable, "-I", os.path.join(here, "video_card_flat.py"), SVG, src], env=dict(os.environ, TE_SOLID=os.environ.get("FB_SRC_SOLID", "1"), OUT_H="1920"), stdout=subprocess.DEVNULL)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
if dur < NEED - 0.05: print(f"too short: {dur:.1f} s video, needs {NEED:.1f} s"); sys.exit(5)
if STYLE == "still":
    # a clean picture of the finished chart (streaks removed by taking the median of many frames), then the normal Facebook picture rules
    # the card file itself has no streaks (they are added by the video), so draw it directly on the video's own background: no smudges
    r0 = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.5", "-i", src, "-frames:v", "1", "-vf", f"scale={FW}:{FH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    f0 = np.frombuffer(r0.stdout, np.uint8).reshape(FH, FW, 3); bgc = tuple(int(v) for v in f0[20:40, 20:40].reshape(-1, 3).mean(0))
    subprocess.run(["rsvg-convert", "-w", "1896", SVG, "-o", "/tmp/_fbcard.png"], check=True)
    card = Image.open("/tmp/_fbcard.png").convert("RGBA").resize((948, 1300), Image.LANCZOS)
    canvas = Image.new("RGB", (FW, FH), bgc); canvas.paste(card, (CX, CY), card)
    png = OUT[:-4] + ".png"; tmpv = OUT[:-4] + "-still.mp4"; canvas.save("/tmp/_fbstill.png")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", "/tmp/_fbstill.png", "-vf", "format=yuv420p,loop=-1:1,trim=duration=2", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", tmpv])
    r_ = subprocess.run([sys.executable, os.path.join(here, "feed_image.py"), tmpv, png], env=dict(os.environ, FEED_EQ=os.environ.get("FEED_EQ", "20-100"), FEED_H=os.environ.get("FEED_H", "1350")), capture_output=True, text=True)
    os.remove(tmpv)
    if not opt("--src"): os.remove(src)
    if r_.returncode != 0: print("still picture failed: " + (r_.stdout + r_.stderr).strip()[-200:]); sys.exit(8)
    if LOG: open(LOG, "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": SERIES, "file": os.path.basename(png), "style": "still"}) + "\n")
    print(f"ok style=still picture {png} (post it to Facebook as a PICTURE, not a reel) | " + r_.stdout.strip().splitlines()[-1]); sys.exit(0)
def bez(p0, p1, p2, p3, k=40):
    t = np.linspace(0, 1, k)[:, None]; return ((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3)
masks = []; xx = np.arange(FW, dtype=np.float32)[None, :]; yy = np.arange(FH, dtype=np.float32)[:, None]
for kind, f in secs:
    s0, a0, a1, s1, b0, b1 = [float(v) for v in f[:6]]; sm = (s0 + s1) / 2
    if kind == "h": top = bez(np.array([s0, a0]), np.array([sm, a0]), np.array([sm, b0]), np.array([s1, b0])); bot = bez(np.array([s1, b1]), np.array([sm, b1]), np.array([sm, a1]), np.array([s0, a1]))
    else: top = bez(np.array([a0, s0]), np.array([a0, sm]), np.array([b0, sm]), np.array([b0, s1])); bot = bez(np.array([b1, s1]), np.array([b1, sm]), np.array([a1, sm]), np.array([a1, s0]))
    poly = [(CX + x, CY + y) for x, y in np.vstack([top, bot])]; im = Image.new("L", (FW, FH), 0); ImageDraw.Draw(im).polygon(poly, fill=255)
    m = np.asarray(im.filter(ImageFilter.MaxFilter(7)), np.float32) / 255                # a little wider than the ribbon so its edge and inner labels come with it
    lo, hi = ((CX + s0, CX + s1) if kind == "h" else (CY + s0, CY + s1)); masks.append((kind, m[..., None], lo, hi))
# every other chart pixel (end labels, values, node bars) belongs to the NEAREST section and arrives with that section's front, so nothing from the
# end of the chart is on screen before its section gets there (user 5 Dec: "shouldn't show the end part to start with"). Start-side labels stay.
from scipy import ndimage
svg_ = open(SVG).read(); groups_ = dict(re.findall(r'<g id="(\w+)">(.*?)\n</g>', svg_, re.S))
body_ = "".join(f"<g>{c}</g>" for g, c in groups_.items() if g not in ("title", "footer", "source", "logo"))
open("/tmp/_fbb.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 948 1300" width="948" height="1300">{body_}</svg>')
subprocess.run(["rsvg-convert", "-w", "948", "/tmp/_fbb.svg", "-o", "/tmp/_fbb.png"], check=True)
cm_ = Image.new("L", (FW, FH), 0); cm_.paste(Image.open("/tmp/_fbb.png").convert("RGBA").split()[3].point(lambda v: 255 if v > 8 else 0), (CX, CY))
chart = np.asarray(cm_.filter(ImageFilter.MaxFilter(5)), np.float32)[..., None] / 255
dists = np.stack([ndimage.distance_transform_edt(m[..., 0] < 0.5) for _, m, _, _ in masks]); owner = dists.argmin(0)
extra = [(chart * (owner == i)[..., None] * (1 - m)).astype(np.float32) for i, (_, m, _, _) in enumerate(masks)]     # section i's own labels / bars outside its ribbon
norm = []; bounds = []
for kind, m, lo, hi in masks:
    inside = m[..., 0] > 0.5; ys_, xs_ = np.where(inside); bounds.append((xs_.min(), xs_.max(), ys_.min(), ys_.max()))
    if STYLE == "widen":
        dd = ndimage.distance_transform_edt(inside); mx = dd.max(0 if kind == "h" else 1, keepdims=True); norm.append(np.where(mx > 0, dd / np.maximum(mx, 1e-6), 0)[..., None].astype(np.float32))
    else: norm.append(None)
startzone = np.zeros((FH, FW, 1), np.float32)
for kind, m, lo, hi in masks:
    sg_ = 1 if hi >= lo else -1; c_ = (xx if kind == "h" else yy)
    startzone = np.maximum(startzone, np.clip(((lo + 120 * sg_) - c_) * sg_ / 10 + 0.5, 0, 1)[..., None] * np.ones((FH, FW, 1), np.float32))
ease = lambda x: (lambda x: 1 - (1 - x) ** EXPO)(min(max(x, 0.0), 1.0))                   # moves from its first frame, settles gently
smooth = lambda x: (lambda x: x * x * (3 - 2 * x))(min(max(x, 0.0), 1.0))
N = int(round(dur * FPS)); NX = round(XF * FPS)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={FW}:{FH}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-", "-stream_loop", "-1", "-i", src, "-map", "0:v", "-map", "1:a?",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                        "-af", f"afade=t=out:st={dur - 0.3:.2f}:d={HOLD + 0.2:.2f}", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
fi = 0; tail = []; samp = []; bg = None
BGIMG = os.environ.get("FB_BGIMG")               # paper background: hide with the empty paper itself, not a flat colour
if BGIMG: bg = np.asarray(Image.open(BGIMG).convert("RGB").resize((FW, FH)), np.float32)
while True:
    raw = dec.stdout.read(FW * FH * 3)
    if len(raw) < FW * FH * 3: break
    fr = np.frombuffer(raw, np.uint8).reshape(FH, FW, 3).astype(np.float32); t = fi / FPS
    if bg is None: bg = fr[20:40, 20:40].reshape(-1, 3).mean(0)
    o = fr
    if t >= T0 and t < T0 + TB + 0.05:
        hide = np.zeros((FH, FW, 1), np.float32)
        for i, (kind, m, lo, hi) in enumerate(masks):
            p = ease((t - T0 - i * step) / dur_s)
            if p >= 1: continue
            p = p * 1.04                                                                 # run slightly past the end so end labels and bars are fully in when it lands
            coord = xx if kind == "h" else yy; sgn = 1 if hi >= lo else -1
            start_side = np.clip(((lo + 120 * sgn) - coord) * sgn / 10 + 0.5, 0, 1)[..., None]                    # labels at the section's start are there from the first frame
            if STYLE in ("sweep", "together", "rise"):
                if STYLE == "rise":                                                     # front moves across the section's thickness instead of its length
                    x0, x1, y0, y1 = bounds[i]; lo_, hi_ = ((y1, y0) if kind == "h" else (x0, x1)); coord = yy if kind == "h" else xx
                else: lo_, hi_ = lo, hi
                sg = 1 if hi_ >= lo_ else -1; edge = lo_ + (hi_ - lo_) * p
                sh = (np.clip((edge - coord) * sg / 26 + 0.5, 0, 1) if p > 0 else np.zeros_like(coord))[..., None] * np.ones((1, 1, 1), np.float32)
                ex = (np.clip((edge - 6 * sg - coord) * sg / 26 + 0.5, 0, 1) if p > 0 else np.zeros_like(coord))[..., None]
            elif STYLE == "widen":
                sh = np.clip((norm[i] - (1 - p)) / 0.08 + 0.5, 0, 1) if p > 0 else np.zeros((FH, FW, 1), np.float32); ex = np.float32(min(max((p - 0.75) / 0.25, 0), 1))
            else:                                                                       # fade
                sh = np.float32(min(max(p, 0), 1)); ex = np.float32(min(max((p - 0.6) / 0.4, 0), 1))
            hide = np.maximum(hide, m * (1 - sh))
            hide = np.maximum(hide, extra[i] * (1 - np.maximum(ex, start_side)))
        ink = np.clip((175 - fr.max(2, keepdims=True)) / 60, 0, 1)                          # dark text inside a ribbon's start zone (e.g. "$1,000") is never cut
        hide = hide * (1 - ink * startzone)
        o = fr * (1 - hide) + bg * hide
    o = np.clip(o, 0, 255).astype(np.uint8)
    if t > T0 + TB + 0.4 and fi % 6 == 0: samp.append(o)
    if fi >= N - NX: tail.append(o)
    else: enc.stdin.write(o.tobytes())
    fi += 1
still = np.median(np.stack(samp), 0)
for i, o in enumerate(tail): k = smooth((i + 1) / len(tail)); enc.stdin.write(np.clip(o * (1 - k) + still * k, 0, 255).astype(np.uint8).tobytes())
sb = still.astype(np.uint8).tobytes()
for _ in range(round(HOLD * FPS)): enc.stdin.write(sb)
enc.stdin.close(); enc.wait()
if not opt("--src"): os.remove(src)
order_ = opt("--order", "story")
if LOG: open(LOG, "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": SERIES, "file": os.path.basename(OUT), "style": STYLE, "order": order_, "build_s": round(TB, 2), "settle": EXPO}) + "\n")
print(f"ok {fi / FPS + HOLD:.1f}s style={STYLE} sections={n} build {TB:.1f}s full-chart hold {dur - T0 - TB + HOLD:.1f}s")
