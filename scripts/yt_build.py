#!/usr/bin/env python3
"""YouTube-only copy of a card video with a BUILD-IN opening (user, 1 Dec 2026: for still cards and flow charts "when the schedule
makes my YouTube copy it could animate it ... Only for the YouTube copy, not for other places").

    python3 yt_build.py CHART.svg MAIN.mp4 OUT-youtube.mp4 [--reveal lr|tb|bt]

The card draws itself in about 4 seconds: title and logo are there from the start, the chart is revealed (lr = left to right:
time series, flows; tb = top to bottom: rows, rankings, downward flows; bt = bottom to top: columns that grow), then its labels
fade in, then the takeaway line under the chart. It then runs straight into MAIN.mp4 (the normal video, with its flow loop if it
has one), joined with a short dissolve. Same paper, print finish, size and colour labels as MAIN.mp4; the music is MAIN's own
loop carried on underneath. Nothing about the card's content changes. Prints "ok <seconds>s" on success.
TikTok, Instagram and Facebook never use this file."""
import os, sys, re, json, subprocess, numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
for d_ in (os.path.join(here, "anim_shared"), "/tmp/tev/scripts/anim_shared"):
    if os.path.exists(os.path.join(d_, "ink.py")): sys.path.insert(0, d_); break
from ink import Inker, solid_for
a = [x for x in sys.argv[1:] if not x.startswith("--")]; SVG, MAIN, OUT = a[0], a[1], a[2]
REV = sys.argv[sys.argv.index("--reveal") + 1] if "--reveal" in sys.argv else "lr"
assert REV in ("lr", "tb", "bt"), "--reveal lr|tb|bt"
W, H, FPS, CH_X, CH_Y, BUILD, XF = 2160, 3840, 30, 132, 620, 4.2, 0.3
aj = SVG.replace(".svg", ".anim.json"); anim = json.load(open(aj)) if os.path.exists(aj) else {}
INK = Inker(W, H, clean=anim.get("ink_clean")) if "ink_clean" in anim else Inker(W, H)
if any(v for k, v in anim.items() if k not in ("red_behind", "ink_clean")) and not solid_for(True):   # same look as MAIN (user 4 Dec 2026: moving videos textured)
    INK = Inker(W, H, solid=False)
svg = open(SVG).read(); groups = dict(re.findall(r'<g id="(\w+)">(.*?)\n</g>', svg, re.S))
def render(ids, name):
    if not ids: return None
    body = "".join(f'<g id="{i}">{groups[i]}</g>' for i in ids)
    open(f"/tmp/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 948 1300" width="1896" height="2600">{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", "1896", f"/tmp/{name}.svg", "-o", f"/tmp/{name}.png"], check=True)
    return np.asarray(Image.open(f"/tmp/{name}.png").convert("RGBA"), np.float32)
HEAD = [g for g in groups if g in ("title", "logo", "source")]
KEY = [g for g in groups if g == "key"]
TOP = [g for g in groups if g == "labels" or g.startswith("top")]
FOOT = [g for g in groups if g == "footer"]
BODY = [g for g in groups if g not in HEAD + KEY + TOP + FOOT]
L = {k: render(v, "yt_" + k) for k, v in (("head", HEAD), ("key", KEY), ("body", BODY), ("top", TOP), ("foot", FOOT))}
def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def over(dst, src, k):
    if src is None or k <= 0: return dst
    sa = src[..., 3:4] / 255 * k; da = dst[..., 3:4] / 255; oa = sa + da * (1 - sa)
    rgb = (src[..., :3] * sa + dst[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6)
    return np.concatenate([rgb, oa * 255], axis=2)
# where the body's ink actually is, so the reveal runs across the chart itself and not across empty margins
if L["body"] is not None:
    al = L["body"][..., 3] > 8; xs = np.where(al.any(0))[0]; ys = np.where(al.any(1))[0]
    x0, x1, y0, y1 = (xs[0], xs[-1], ys[0], ys[-1]) if len(xs) else (0, 1895, 0, 2599)
gx = np.arange(1896, dtype=np.float32)[None, :, None]; gy = np.arange(2600, dtype=np.float32)[:, None, None]; SOFT = 70.0
def body_mask(p):
    if REV == "lr": e = x0 - SOFT + (x1 - x0 + 2 * SOFT) * p; return np.clip((e - gx) / SOFT, 0, 1)
    if REV == "tb": e = y0 - SOFT + (y1 - y0 + 2 * SOFT) * p; return np.clip((e - gy) / SOFT, 0, 1)
    e = y1 + SOFT - (y1 - y0 + 2 * SOFT) * p; return np.clip((gy - e) / SOFT, 0, 1)
def chart(t):
    c = np.zeros((2600, 1896, 4), np.float32); c = over(c, L["head"], 1.0); c = over(c, L["key"], ease((t - 0.2) / 0.5))
    if L["body"] is not None:
        b = L["body"].copy(); b[..., 3:4] *= body_mask(ease((t - 0.5) / 2.5)); c = over(c, b, 1.0)
    c = over(c, L["top"], ease((t - 2.9) / 0.6)); c = over(c, L["foot"], ease((t - 3.5) / 0.5))
    return np.clip(c, 0, 255).astype(np.uint8)
def probe(k): return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", k, "-of", "csv=p=0", MAIN], capture_output=True, text=True).stdout.strip().split("\n")[0]
mw, mh = [int(v) for v in probe("stream=width,height").split(",")[:2]]; mdur = float(probe("format=duration"))
COL = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
tmp = OUT[:-4] + "-build.mp4"
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                       "-vf", f"scale={mw}:{mh}:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", *COL, tmp], stdin=subprocess.PIPE)
n = round(BUILD * FPS); last = None
for f in range(n):
    t = f / FPS
    if t <= 4.05 or last is None:
        full = np.zeros((H, W, 4), np.uint8); full[CH_Y:CH_Y + 2600, CH_X:CH_X + 1896] = chart(t); last = np.ascontiguousarray(INK.compose(full)).tobytes()
    ff.stdin.write(last)
ff.stdin.close(); ff.wait()
total = BUILD + mdur - XF
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", MAIN, "-stream_loop", "-1", "-i", MAIN,
                       "-filter_complex", f"[0:v]fps={FPS},format=yuv420p[a];[1:v]fps={FPS},format=yuv420p[b];[a][b]xfade=transition=fade:duration={XF}:offset={BUILD - XF}[v]",
                       "-map", "[v]", "-map", "2:a", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", *COL,
                       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT])
os.remove(tmp)
print(f"ok {total:.1f}s {mw}x{mh} reveal={REV}")
