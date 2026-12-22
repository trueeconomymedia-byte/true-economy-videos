#!/usr/bin/env python3
"""TikTok video for FLOW cards (user, 6 Dec 2026): each post picks at random
  ANIMATION  flow  = the plain card animation (streaks moving along the flows, as before)
             build = tt_build.py (user approved 6 Dec 2026): 0.2 s of the finished card (the thumbnail), then the first column already flowing, then each
                    stage grows in one at a time with a smooth ease, its labels fading in whole; then the whole chart holds. Falls back to fb_build "sweep".
  BACKGROUND any flat shade from white to cream (a random point between the two, not just the ends), or the textured card paper (1 in 3)
and keeps TikTok's 6-10 s and the right-hand button column clear (the chart part ends at card x 840, like TT_RIGHT).

  python3 tt_flow.py CARD.svg OUT.mp4 --series <id> [--log playbook/league/tt_flow_log.jsonl] [--anim flow|build] [--bg paper|0.0-1.0] [--seed N]
  env AUDIO=<loop.wav> (music), LOOP_LEN=<6-10> for both animations (build needs about 0.7 s + 0.95 s per stage + 2.5 s).
Prints: ok tt <seconds>s anim=<flow|build> bg=<paper|#hex>. Never three of the same animation in a row for a series (from the log)."""
import os, sys, re, json, random, datetime, subprocess, shutil
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
a = sys.argv[1:]; opt = lambda k, d=None: (a[a.index(k) + 1] if k in a else d)
SVG, OUT = os.path.abspath(a[0]), os.path.abspath(a[1]); SERIES = opt("--series", ""); LOG = opt("--log")
WHITE, CREAM = np.array((255, 255, 255)), np.array((251, 249, 240))
rng = random.Random(opt("--seed")) if opt("--seed") else random.SystemRandom()
past = [json.loads(l) for l in open(LOG)] if LOG and os.path.exists(LOG) else []
mine = [p["anim"] for p in past if p.get("series") == SERIES][-2:]
anim = opt("--anim") or "flow"          # user 6 Dec 2026 20:43: the plain flow loop is the default (proven to work); build only with --anim build
bgo = opt("--bg") or ("paper" if rng.random() < 1 / 3 else f"{rng.random():.3f}")
env = dict(os.environ, OUT_H="1920")
if bgo == "paper": env["TE_SOLID"] = "0"; env.pop("TE_BG_RGB", None); bgname = "paper"
else:
    rgb = np.round(WHITE + (CREAM - WHITE) * float(bgo)).astype(int); env["TE_SOLID"] = "1"; env["TE_BG_RGB"] = ",".join(map(str, rgb)); bgname = "#%02X%02X%02X" % tuple(rgb)
tmp = OUT[:-4] + "-ttwork"; os.makedirs(tmp, exist_ok=True)
def vcf(svg, out, e): return subprocess.run([sys.executable, "-I", os.path.join(HERE, "video_card_flat.py"), svg, out], env=e, capture_output=True, text=True)
if anim == "flow":
    r = vcf(SVG, OUT, dict(env, TT_RIGHT="840"))
    if r.returncode == 7: r = vcf(SVG, OUT, env)                         # chart already clear of the buttons
    if r.returncode: print("flow render failed:", (r.stdout + r.stderr)[-300:]); sys.exit(1)
else:
    # squeeze the chart part so it ends at card x 840 (same rule as TT_RIGHT), moving the flow geometry with it, then build in
    svg = open(SVG).read(); groups = dict(re.findall(r'<g id="(\w+)">(.*?)\n</g>', svg, re.S)); KEEP = ("title", "footer", "source", "logo")
    body = "".join(f"<g>{c}</g>" for g, c in groups.items() if g not in KEEP)
    open(f"{tmp}/body.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 948 1300" width="948" height="1300">{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", "948", f"{tmp}/body.svg", "-o", f"{tmp}/body.png"], check=True)
    al = np.asarray(Image.open(f"{tmp}/body.png").convert("RGBA"))[..., 3] > 8; ys, xs = np.where(al)
    L, R, cy = xs.min(), xs.max() + 1, (ys.min() + ys.max() + 1) / 2; s = min(1.0, (840 - L) / max(1, R - L))
    an_p = SVG[:-4] + ".anim.json"; an = json.load(open(an_p)) if os.path.exists(an_p) else {}
    if s < 1:
        tr = f'translate({L * (1 - s):.2f},{cy * (1 - s):.2f}) scale({s:.4f})'
        for g, c in groups.items():
            if g not in KEEP: svg = svg.replace(f'<g id="{g}">{c}\n</g>', f'<g id="{g}"><g transform="{tr}">{c}</g>\n</g>', 1)
        fx = lambda v: L + s * (v - L); fy = lambda v: cy + s * (v - cy)
        an["flow"] = [[fx(q[0]), fy(q[1]), fy(q[2]), fx(q[3]), fy(q[4]), fy(q[5])] + list(q[6:]) for q in an.get("flow", [])]
        if an.get("vflow"): an["vflow"] = [[fy(q[0]), fx(q[1]), fx(q[2]), fy(q[3]), fx(q[4]), fx(q[5])] + list(q[6:]) for q in an["vflow"]]
        if not an["flow"]: an.pop("flow")
    open(f"{tmp}/tt.svg", "w").write(svg); json.dump(an, open(f"{tmp}/tt.anim.json", "w"))
    r = subprocess.run([sys.executable, os.path.join(HERE, "tt_build.py"), f"{tmp}/tt.svg", OUT], env=env, capture_output=True, text=True)
    print((r.stdout + r.stderr).strip()[-300:])
    if r.returncode == 0: built = True
    else: built = False; print("tt_build failed, falling back to the fb_build sweep")
if anim == "build" and not built:
    e2 = dict(env, LOOP_LEN="8.8"); r = vcf(f"{tmp}/tt.svg", f"{tmp}/src.mp4", e2)
    if r.returncode: print("source render failed:", (r.stdout + r.stderr)[-300:]); sys.exit(1)
    fe = dict(env, FB_MINHOLD="3.5")
    if bgname == "paper":                                                  # the empty paper, so hidden parts show paper texture, not a flat patch
        blank = re.sub(r'(<g id="\w+">)(.*?)(\n</g>)', r'\1\3', svg, flags=re.S); open(f"{tmp}/blank.svg", "w").write(blank)
        vcf(f"{tmp}/blank.svg", f"{tmp}/blank.mp4", dict(env, LOOP_LEN="1", AUDIO=""))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/blank.mp4", "-frames:v", "1", "-vf", "scale=1080:1920", f"{tmp}/blank.png"], check=True); fe["FB_BGIMG"] = f"{tmp}/blank.png"
    r = subprocess.run([sys.executable, os.path.join(HERE, "fb_build.py"), f"{tmp}/tt.svg", OUT, "--style", "sweep", "--src", f"{tmp}/src.mp4"], env=fe, capture_output=True, text=True)
    if r.returncode: print("build failed:", (r.stdout + r.stderr)[-300:]); sys.exit(1)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout)
shutil.rmtree(tmp, ignore_errors=True)
if LOG: open(LOG, "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": SERIES, "file": os.path.basename(OUT), "anim": anim, "bg": bgname, "s": round(dur, 1)}) + "\n")
print(f"ok tt {dur:.1f}s anim={anim} bg={bgname}")
