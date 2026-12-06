#!/usr/bin/env python3
"""Facebook dice: picture or reel? (user, 6 Dec 2026: "for animated Facebook posts that realistically can also be image posts it rolls a dice
and decides whether to make it as a still image post or an animated reel post").

  python3 fb_dice.py roll <series> [--log playbook/league/fb_dice_log.jsonl] [--seed N]
      prints  STILL  or  REEL  (and why). A fair 50/50 roll for a series whose finished frame tells the whole story
      (looks.json series[<series>].still_ok true). still_ok false (the story needs the motion: rounds, a path in order) -> always REEL.
      Logged so the weekly Brain can compare picture posts with reels.
  python3 fb_dice.py still <finished Facebook video.mp4> <out.png> [--at SECONDS]
      the Facebook PICTURE for an animated series with no card SVG: the finished frame (0.4 s before the end, or --at), then the normal
      Facebook picture rules (feed_image.py, FEED_EQ=20-100 equal border, FEED_H=1350, always 4:5 - user 6 Dec).
      Card series use `fb_build.py CARD.svg OUT --style still` instead (drawn straight from the SVG, sharper).
Exit 0 ok, 8 picture failed (then post the reel and say so)."""
import os, sys, json, random, datetime, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
a = sys.argv[1:]
def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
if not a: print(__doc__); sys.exit(1)
if a[0] == "roll":
    s = a[1]; series = json.load(open(os.path.join(ROOT, "playbook/league/looks.json")))["series"].get(s, {})
    ok = series.get("still_ok", True)
    if json.load(open(os.path.join(ROOT, "playbook/league/looks.json"))).get("facebook_pictures_only"):   # user 6 Dec 2026 00:11: Facebook = pictures only, no reels
        res = "STILL"; why = "Facebook pictures only (user 6 Dec)" + ("" if ok else "; finished frame used although this series normally needs motion")
        if opt("--log"): open(opt("--log"), "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": s, "result": "still", "why": why}) + "\n")
        print(res, "|", why); sys.exit(0)
    seed = opt("--seed"); rng = random.Random(seed) if seed else random.SystemRandom()
    if not ok: res, why = "REEL", "still_ok false: this series needs the motion"
    else: d = rng.randint(1, 6); res, why = ("STILL" if d <= 3 else "REEL"), f"dice {d} (1-3 picture, 4-6 reel)"
    if opt("--log"): open(opt("--log"), "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": s, "result": res.lower(), "why": why}) + "\n")
    print(res, "|", why); sys.exit(0)
if a[0] == "still":
    src, out = a[1], a[2]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
    t = float(opt("--at", max(0.0, dur - 0.4))); png = "/tmp/_dice_frame.png"; tmpv = "/tmp/_dice_still.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", png], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", png, "-vf", "format=yuv420p,loop=-1:1,trim=duration=2", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", tmpv], check=True)
    r = subprocess.run([sys.executable, os.path.join(HERE, "feed_image.py"), tmpv, out], capture_output=True, text=True,
                       env=dict(os.environ, FEED_EQ=os.environ.get("FEED_EQ", "20-100"), FEED_H=os.environ.get("FEED_H", "1350")))
    os.remove(tmpv)
    if r.returncode != 0: print("still picture failed: " + (r.stdout + r.stderr).strip()[-200:]); sys.exit(8)
    print("ok picture", out, "|", r.stdout.strip().splitlines()[-1]); sys.exit(0)
print(__doc__); sys.exit(1)
