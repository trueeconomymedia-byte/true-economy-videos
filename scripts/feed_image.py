#!/usr/bin/env python3
"""Still card -> feed picture (user rule, 1 Dec 2026: "if there's no motion in the video it should use a still image ... crop it to
the optimal Instagram/Facebook size and post it as an image there instead of a reel").

    python3 feed_image.py <final video.mp4> <out.jpg>

Prints one line and exits:
  STILL ok 1080x1350 <out.jpg>     exit 0   the video never moves -> out.jpg is the 4:5 feed picture (centre crop of the 9:16 frame)
  MOTION ...                        exit 2   something moves in the video -> NO picture; post the video as a reel as always
  OUTSIDE ...                       exit 3   the video is still, but text or chart would be cut off by the 4:5 crop -> NO picture; post the reel
Never crops content: the strips that the crop removes must be empty background."""
import sys, subprocess, numpy as np
from PIL import Image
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
    im.crop((0, y0, W, y0 + ch)).resize((1080, 1350), Image.LANCZOS).save(out, "JPEG", quality=95, subsampling=0, optimize=True)
    print(f"STILL ok 1080x1350 {out}")
if __name__ == "__main__": main()
