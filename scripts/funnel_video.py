#!/usr/bin/env python3
"""FUNNEL series VIDEO (user 10 Dec 2026 20:38, "save this for that animated series"): the wide-funnel STILL with money flowing down it
as a 6 s seamless loop - replaces the count-down build of funnel_short.py for TikTok + Instagram reels.
  python3 funnel_video.py data.json OUTDIR SLUG [--secs 6] [--paper auto|yes|no]      env AUDIO=<loop.wav> (optional music)
-> OUTDIR/SLUG-auto.mp4 (1080x1920, the Buffer file for TikTok + Instagram reel), OUTDIR/SLUG-thumb.png (frame at 0.5 s),
   OUTDIR/SLUG-video-card.svg. Facebook/Instagram STILL pictures still come from funnel_picture.py (normal footer, subtitle on top).
Layout (approved 10 Dec): company logo (scripts/assets/logos/<logo_key or company>.png) centred ABOVE the centred title; subtitle UNDER the
chart above a one-line source + small TE (no footer lockup); EVERYTHING - logo included - inside the 4:5 centre crop (y 285-1635) that
Instagram feed/Explore shows (card 1080x1390 scaled 0.97 = 1348 px tall); flow pieces at density 2.6; paper or flat by COIN FLIP.
UPDATED 13 Dec 2026 (user, Broadcom tests, "Nice that's better remember that for this series"): the video card is funnel_video_card.py at the
full 1080x1920 frame: company logo ABOVE the Instagram 4:5 crop (only the title, chart, subtitle and source are inside y 285-1635), taller
chart, segment labels ("$26.5B Chips") on one line ABOVE the funnel mouth (no text inside the chart); funnel_loop.py streaks match the
proven flow videos (random lanes, even phases, ~18 px long, same ~70 px/s speed, dense) in a SOFT SOLID shade (ribbon fill mixed 42% toward
the dash colour) so overlapping streaks never get darker."""
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
data, outdir, slug = a[0], a[1], a[2]; os.makedirs(outdir, exist_ok=True); pre = os.path.join(outdir, slug + "-video-card")
subprocess.run([sys.executable, os.path.join(HERE, "funnel_video_card.py"), data, pre, "--geom", pre + "-geom.json", "--video", "--h", "1920"], check=True)   # user 13 Dec 2026: full 9:16 card, logo above the 4:5 crop, labels above the mouth
for x in ("-fb.png", "-ig.png"):
    if os.path.exists(pre + x): os.remove(pre + x)            # the video card is not a feed picture
out = os.path.join(outdir, slug + "-auto.mp4"); cmd = [sys.executable, os.path.join(HERE, "funnel_loop.py"), pre + ".svg", pre + "-geom.json", out,
       "--secs", opt("--secs", "6"), "--paper", opt("--paper", "auto"), "--scale", "1.0"]
if os.environ.get("AUDIO"): cmd += ["--audio", os.environ["AUDIO"]]
r = subprocess.run(cmd, capture_output=True, text=True); print(r.stdout.strip(), r.stderr.strip()[-400:])
if r.returncode: sys.exit(r.returncode)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", out, "-frames:v", "1", os.path.join(outdir, slug + "-thumb.png")], check=True)
print("ok", out)
