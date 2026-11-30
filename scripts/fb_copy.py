#!/usr/bin/env python3
"""Facebook copy of ANY video we post (user 30 Nov 2026: Facebook mishandles 4K/1440 uploads; it gets its recommended 1080x1920).
usage: python3 fb_copy.py IN.mp4 [OUT.mp4]   (OUT defaults to IN with "-fb" before .mp4)
Makes a 1080x1920 copy (other aspect ratios: 1080 wide, height kept in proportion) for FACEBOOK ONLY: clean Lanczos downscale, BT.709 limited range (white 235), labelled
bt709/tv, crf 18, audio copied, faststart. Other platforms keep their file unchanged. Prints the output path and its labels."""
import sys, subprocess, json
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src[:-4] + "-fb.mp4"
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src,
    "-vf", "scale=1080:-2:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp:in_range=tv:out_range=tv,format=yuv420p",
    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
    "-c:a", "copy", "-movflags", "+faststart", out])
p = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
    "stream=width,height,color_space,color_transfer,color_primaries,color_range", "-of", "json", out]))["streams"][0]
ok = p["width"] == 1080 and all(p.get(k) == v for k, v in
    (("color_space", "bt709"), ("color_transfer", "bt709"), ("color_primaries", "bt709"), ("color_range", "tv")))
print("ok" if ok else "PROBLEM", out, p)
sys.exit(0 if ok else 1)
