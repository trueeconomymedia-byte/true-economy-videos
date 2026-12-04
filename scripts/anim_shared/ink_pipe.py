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
    ff.stdin.write(ink.compose(rgba).tobytes()); n += 1
if ff is None: sys.exit('ink_pipe: no frames')
ff.stdin.close(); code = ff.wait()
print(f"ink_pipe: {n} frames, ffmpeg exit {code}", file=sys.stderr); sys.exit(code)
