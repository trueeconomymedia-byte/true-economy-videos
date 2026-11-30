#!/usr/bin/env python3
"""Facebook-only SOLID version of a card video (user 30 Nov 2026: textured posts look wrong on Facebook only).
usage: python3 fb_solid.py CHART.svg OUT-fb.mp4      (same env as the main render: LOOP_LEN, AUDIO, SEED)
Re-renders the SAME card through video_card_flat.py with TE_SOLID=1 (flat #FAF6F0 background, flat ink, no texture or
sharpening; animations unchanged) straight at 1080x1920, BT.709 labelled, then checks it with fb_copy.py's label test.
Works for every card the Daily Post / Markets Daily / 5pm still series make, money-flow cards included."""
import os, sys, subprocess
here = os.path.dirname(os.path.abspath(__file__))
svg, out = sys.argv[1], sys.argv[2]
env = dict(os.environ, TE_SOLID="1", OUT_H="1920")
raw = out[:-4] + "-raw.mp4"
subprocess.check_call([sys.executable, "-I", os.path.join(here, "video_card_flat.py"), svg, raw], env=env)
subprocess.check_call([sys.executable, os.path.join(here, "fb_copy.py"), raw, out])
os.remove(raw)
