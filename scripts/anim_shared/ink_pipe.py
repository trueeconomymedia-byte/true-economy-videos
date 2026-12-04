#!/usr/bin/env python3
"""Streams RGBA PNG frames (4-byte big-endian length + PNG bytes on stdin) through the printed-ink finish (ink.py)
and encodes them with ffmpeg. Usage: ink_pipe.py OUT.mp4 [_ _ FPS] (the size is read from the first frame). A zero-length record ends the stream."""
import sys, os, struct, subprocess, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import Inker, solid_for
out = sys.argv[1]; FPS = sys.argv[4] if len(sys.argv) > 4 else "30"
ink = ff = None; W = H = 0
def start(w, h):                                   # the frame size comes from the frames themselves (1440x2560 since 29 Nov 2026; any size works)
    global ink, ff, W, H
    W, H = w, h; ink = Inker(W, H, solid=solid_for(True))   # animated Shorts move: textured paper + printed ink (user 4 Dec 2026)
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", FPS, "-i", "-",
                       "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-vf", "scale=flags=accurate_rnd+full_chroma_int+full_chroma_inp:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", out], stdin=subprocess.PIPE)
# TIKTOK COPY (user rule, 4 Dec 2026): env TT_RIGHT=<card x, normally 840> (+ optional TT_ZONE="y0,y1" in 1080x1920 design units,
# default "500,1720" = everything under the title). For the TikTok copy ONLY, that zone is made a little smaller, anchored on the
# left safe-zone edge (x 60) and its own vertical centre, so content that ran to the right safe-zone edge (x 1020) now ends at
# frame x 66 + TT_RIGHT and leaves clear paper under TikTok's button column. One uniform scale: nothing is redrawn or re-timed.
TT = os.environ.get("TT_RIGHT"); TZ = [float(v) for v in os.environ.get("TT_ZONE", "500,1720").split(",")]
def tt_fit(rgba):
    h, w = rgba.shape[:2]; k = w / 1080.0; s_ = (66 + float(TT) - 60) / (1020 - 60)
    if s_ >= 0.999: return rgba
    y0, y1 = int(round(TZ[0] * k)), int(round(TZ[1] * k)); band = rgba[y0:y1].astype(np.float32)
    al = band[..., 3:4] / 255.0; band[..., :3] *= al                                    # premultiply so edges stay clean
    nw, nh = int(round(w * s_)), int(round((y1 - y0) * s_)); sm = cv2.resize(band, (nw, nh), interpolation=cv2.INTER_AREA)
    a2 = np.maximum(sm[..., 3:4] / 255.0, 1e-6); sm[..., :3] = np.where(sm[..., 3:4] > 0.5, sm[..., :3] / a2, 0)
    out = rgba.copy(); out[y0:y1] = 0
    ox = int(round(60 * k * (1 - s_))); oy = y0 + ((y1 - y0) - nh) // 2
    out[oy:oy + nh, ox:ox + nw] = np.clip(sm, 0, 255).astype(np.uint8)
    return out
inp = sys.stdin.buffer; n = 0
while True:
    hdr = inp.read(4)
    if len(hdr) < 4: break
    ln = struct.unpack(">I", hdr)[0]
    if ln == 0: break
    buf = inp.read(ln)
    bgra = cv2.imdecode(np.frombuffer(buf, np.uint8), cv2.IMREAD_UNCHANGED)
    rgba = cv2.cvtColor(bgra, cv2.COLOR_BGRA2RGBA)
    if ff is None: start(rgba.shape[1], rgba.shape[0])
    if TT: rgba = tt_fit(rgba)
    ff.stdin.write(ink.compose(rgba).tobytes()); n += 1
if ff is None: sys.exit('ink_pipe: no frames')
ff.stdin.close(); code = ff.wait()
print(f"ink_pipe: {n} frames, ffmpeg exit {code}", file=sys.stderr); sys.exit(code)
