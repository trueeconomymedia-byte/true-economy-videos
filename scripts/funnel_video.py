#!/usr/bin/env python3
"""FUNNEL series VIDEO (user 10 Dec 2026 20:38, "save this for that animated series"): the wide-funnel STILL with money flowing down it
as a 6 s seamless loop - replaces the count-down build of funnel_short.py for TikTok + Instagram reels.
  python3 funnel_video.py data.json OUTDIR SLUG [--secs 6] [--paper auto|yes|no]      env AUDIO=<loop.wav> (optional music)
-> OUTDIR/SLUG-auto.mp4 (1080x1920, the Buffer file for TikTok + Instagram reel), OUTDIR/SLUG-thumb.png (frame at 0.5 s),
   OUTDIR/SLUG-video-card.svg. Facebook/Instagram STILL pictures still come from funnel_picture.py (normal footer, subtitle on top).
Layout (approved 10 Dec): company logo (scripts/assets/logos/<logo_key or company>.png) centred ABOVE the centred title; subtitle UNDER the
chart above a one-line source + small TE (no footer lockup); EVERYTHING - logo included - inside the 4:5 centre crop (y 285-1635) that
Instagram feed/Explore shows (card 1080x1390 scaled 0.97 = 1348 px tall); flow pieces at density 2.6; paper or flat by COIN FLIP."""
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
data, outdir, slug = a[0], a[1], a[2]; os.makedirs(outdir, exist_ok=True); pre = os.path.join(outdir, slug + "-video-card")
subprocess.run([sys.executable, os.path.join(HERE, "funnel_picture.py"), data, pre, "--geom", pre + "-geom.json", "--video", "--h", "1390"], check=True)
for x in ("-fb.png", "-ig.png"):
    if os.path.exists(pre + x): os.remove(pre + x)            # the video card is not a feed picture
out = os.path.join(outdir, slug + "-auto.mp4"); cmd = [sys.executable, os.path.join(HERE, "funnel_loop.py"), pre + ".svg", pre + "-geom.json", out,
       "--secs", opt("--secs", "6"), "--paper", opt("--paper", "auto"), "--scale", "0.97"]
if os.environ.get("AUDIO"): cmd += ["--audio", os.environ["AUDIO"]]
r = subprocess.run(cmd, capture_output=True, text=True); print(r.stdout.strip(), r.stderr.strip()[-400:])
if r.returncode: sys.exit(r.returncode)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", out, "-frames:v", "1", os.path.join(outdir, slug + "-thumb.png")], check=True)
print("ok", out)
