#!/usr/bin/env python3
"""Facebook copy of a FLOW / moving card with an OPENING CAMERA MOVE and one clean ending (user, 5 Dec 2026).
Why: Meta does not pay for "looping videos" (content that shows the same segment several times) or static videos. This copy has a
start, a middle and an end: nothing in it plays twice. The move is chosen PER CHART by the run - never the same move every time
(user: "the Facebook animation should be what is most likely to work for that specific chart ... can't just do that every time").

  python3 fb_motion.py CHART.svg OUT-fb.mp4 --move pullback|pan|pushin --focus X,Y [--focus2 X,Y] [--zoom 2.3] [--no-cover]
  env: LOOP_LEN (>= 10), AUDIO, SEED exactly as for the main video (it renders its own flat 4K source with video_card_flat.py).
  X,Y are in the card's own units (0-948 across, 0-1300 down), the same units as the SVG.

  pullback  starts close on --focus (where the story STARTS: the first year, the source of the flow) and pulls back to the whole chart
  pan       starts close on --focus, travels to --focus2 (the end of the story), then pulls back to the whole chart
  pushin    starts on the whole chart, pushes in to --focus (the key number), rests there, and comes back out

Always: the camera moves from the very first frame (no slow start); the first 0.2 s is the WHOLE chart so the cover / thumbnail is the full
card (skip with --no-cover; pushin already starts on it); title, takeaway, source and logo never move; the whole chart is then on screen
for at least 5 s with the flow still running; the last second settles to the clean chart and the music fades. Output 1080x1920, BT.709.
Prints "ok <seconds>s move=<move>". Exit 5 = the video would be too short for the move plus the 5 s hold (use a longer loop)."""
import os, re, subprocess, sys, numpy as np
from PIL import Image, ImageFilter
a = sys.argv[1:]; opt = lambda f, d=None: (a[a.index(f) + 1] if f in a else d)
SVG, OUT = a[0], a[1]; MOVE = opt("--move", "pullback"); Z0 = float(opt("--zoom", 2.3)); COVER = "--no-cover" not in a and MOVE != "pushin"
assert MOVE in ("pullback", "pan", "pushin"), "--move pullback|pan|pushin"
here = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, CX, CY = 2160, 3840, 30, 132, 620; XF, HOLD = 0.7, 1.2
pt = lambda s_: tuple(CX + 2 * float(v) if i == 0 else CY + 2 * float(v) for i, v in enumerate(s_.split(",")))
F1 = pt(opt("--focus", "0,1300")); F2 = pt(opt("--focus2")) if opt("--focus2") else F1
TMOVE = {"pullback": 4.4, "pan": 5.2, "pushin": 5.4}[MOVE]
NEED = TMOVE + 0.2 + 5.0 - HOLD                    # the move, then the whole chart for 5 s (the settled last second counts)
if float(os.environ.get("LOOP_LEN", 10)) < NEED - 0.05 and not opt("--src"): print(f"too short: LOOP_LEN {os.environ.get('LOOP_LEN', 10)} s, this move needs {NEED:.1f} s"); sys.exit(5)
src = opt("--src") or OUT[:-4] + "-src4k.mp4"      # --src: an existing FLAT 2160x3840 render of the same card (testing)
if not opt("--src"): subprocess.check_call([sys.executable, "-I", os.path.join(here, "video_card_flat.py"), SVG, src], env=dict(os.environ, TE_SOLID="1"), stdout=subprocess.DEVNULL)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
if dur < NEED - 0.05: print(f"too short: {dur:.1f} s video, this move needs {NEED:.1f} s"); sys.exit(5)
svg = open(SVG).read(); groups = dict(re.findall(r'<g id="(\w+)">(.*?)\n</g>', svg, re.S))
def alpha(ids):
    body = "".join(f"<g>{groups[i]}</g>" for i in ids)
    open("/tmp/_fm.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 948 1300" width="1896" height="2600">{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", "1896", "/tmp/_fm.svg", "-o", "/tmp/_fm.png"], check=True)
    return Image.open("/tmp/_fm.png").convert("RGBA").split()[3]
KEEP = [g for g in groups if g in ("title", "logo", "footer", "source")]
ka = Image.new("L", (W, H), 0); ka.paste(alpha(KEEP).point(lambda v: 255 if v > 8 else 0), (CX, CY)); ka = ka.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2))
kmask = np.asarray(ka.resize((1080, 1920), Image.LANCZOS), np.float32)[..., None] / 255
yy = np.arange(1920, dtype=np.float32)[:, None, None]
fa = np.asarray(alpha([g for g in KEEP if g != "title"])) > 8; ta = np.asarray(alpha(["title"])) > 8
ftop = (CY + np.where(fa.any(1))[0][0]) / 2 if fa.any() else 1900; tbot = (CY + np.where(ta.any(1))[0][-1]) / 2 + 14
cm = np.clip((ftop - 12 - yy) / 36, 0, 1); tm = np.clip((yy - tbot) / 36, 0, 1)      # while zoomed, the chart fades out softly under the title and above the takeaway
ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(min(max(x, 0.0), 1.0))
def cam(t):
    """-> zoom, fixed point (frame px)"""
    if COVER and t < 0.2: return 1.0, F1
    t = t - (0.2 if COVER else 0.0)
    if MOVE == "pullback": u = min(t / TMOVE, 1); return 1 + (Z0 - 1) * (1 - u) ** 2.6, F1
    if MOVE == "pan":
        u = min(t / (TMOVE * 0.55), 1); p = 1 - (1 - u) ** 2.0; f = (F1[0] + (F2[0] - F1[0]) * p, F1[1] + (F2[1] - F1[1]) * p)
        v = min(max(t - TMOVE * 0.5, 0) / (TMOVE * 0.5), 1); return 1 + (Z0 - 1) * (1 - ease(v)), f
    if t < 2.2: return 1 + (Z0 - 1) * (1 - (1 - t / 2.2) ** 2.4), F1                   # pushin: in fast, rest, out
    if t < 3.4: return Z0, F1
    return 1 + (Z0 - 1) * (1 - ease((t - 3.4) / (TMOVE - 3.4))), F1
N = int(round(dur * FPS)); NX = round(XF * FPS)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-stream_loop", "-1", "-i", src, "-map", "0:v", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                        "-af", f"afade=t=out:st={dur - 0.3:.2f}:d={HOLD + 0.2:.2f}", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0; tail = []; samp = []; bg = None
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    fr = Image.frombuffer("RGB", (W, H), raw); t = n / FPS
    if bg is None: bg = np.asarray(fr, np.float32)[40:80, 40:80].reshape(-1, 3).mean(0)
    small = np.asarray(fr.resize((1080, 1920), Image.LANCZOS), np.float32)
    z, (fx, fy) = cam(t)
    if z > 1.001:
        rest = Image.composite(Image.new("RGB", (W, H), tuple(int(round(v)) for v in bg)), fr, ka); sx, sy = fx * (1 - 1 / z), fy * (1 - 1 / z)
        zr = np.asarray(rest.resize((1080, 1920), Image.LANCZOS, box=(sx, sy, sx + W / z, sy + H / z)), np.float32)
        kk = min(1, (z - 1) / 0.12); m = cm * (tm * kk + (1 - kk)); o = zr * m + bg * (1 - m); o = o * (1 - kmask) + small * kmask
    else: o = small
    o = np.clip(o, 0, 255).astype(np.uint8)
    if t > TMOVE + 0.4 and n % 6 == 0: samp.append(o)
    if n >= N - NX: tail.append(o)
    else: enc.stdin.write(o.tobytes())
    n += 1
still = np.median(np.stack(samp), 0)                                                   # the chart without its moving streaks
for i, o in enumerate(tail): k = ease((i + 1) / len(tail)); enc.stdin.write(np.clip(o * (1 - k) + still * k, 0, 255).astype(np.uint8).tobytes())
sb = still.astype(np.uint8).tobytes()
for _ in range(round(HOLD * FPS)): enc.stdin.write(sb)
enc.stdin.close(); enc.wait()
if not opt("--src"): os.remove(src)
print(f"ok {n / FPS + HOLD:.1f}s move={MOVE} full-chart hold {dur - TMOVE - (0.2 if COVER else 0) + HOLD:.1f}s")
