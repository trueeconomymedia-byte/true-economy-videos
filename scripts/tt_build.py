#!/usr/bin/env python3
"""TikTok BUILD animation for flow cards (user approved 6 Dec 2026 on the Nvidia card: "start with the full chart for a short time for the
thumbnail, then start with the first column already showing, then build each section one at a time"; the older fb_build sweep looked glitchy).

  python3 tt_build.py CARD.svg OUT.mp4        (CARD.anim.json next to it; env LOOP_LEN, AUDIO, SEED, TE_SOLID / TE_BG_RGB as for video_card_flat.py)

What it does
  0.0-0.2 s  the whole finished chart (the thumbnail)
  then       the FIRST column is already on screen with its streaks moving (everything left of / in the first stage of ribbons)
  then       each later STAGE (all ribbons that start at the same column) grows along its length with a smooth ease, one stage at a time;
             the stage's node bars and labels fade in WHOLE as it lands (text is never wiped through)
  then       the whole chart holds with the flow running to the end of the loop
  Cards whose ribbons all start in one column (wave / two-column cards): the ribbons grow in one at a time, top to bottom, left labels showing.
How: renders the card twice with video_card_flat.py (A = full card, B = card without its text and marks, same streaks), plus an empty frame for
the background, then composites. Text = every chart element that is neither a ribbon path nor a plain rectangle. Groups title, footer, source,
logo and kpis always stay on screen.
Exit 5 = loop too short for the stages (needs about 0.7 s + 0.95 s per stage + 2.5 s hold); exit 9 = card has no flow / mixes flow and vflow.
Prints "ok build <s>s stages=<n>"."""
import os, re, sys, json, subprocess, tempfile, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SVG, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
FW, FH, FPS, CX, CY = 1080, 1920, 30, 66, 310
KEEP = ("title", "footer", "source", "logo", "kpis")
an = json.load(open(SVG[:-4] + ".anim.json"))
hz, vt = an.get("flow") or [], an.get("vflow") or []
if bool(hz) == bool(vt): print("needs flow OR vflow ribbons (not none, not both)"); sys.exit(9)
VERT = bool(vt); flows = vt if VERT else hz
LOOP = float(os.environ.get("LOOP_LEN", 10))
work = tempfile.mkdtemp(prefix="ttb_", dir=os.path.dirname(OUT))
svg = open(SVG).read()
groups = re.findall(r'<g id="(\w+)">(.*?)\n</g>', svg, re.S)
RIB = re.compile(r'M[-\d.]+,[-\d.]+ C[-\d.]+,[-\d.]+ [-\d.]+,[-\d.]+ [-\d.]+,[-\d.]+ L[-\d.]+,[-\d.]+ C[-\d.]+,[-\d.]+ [-\d.]+,[-\d.]+ [-\d.]+,[-\d.]+ Z')
RECT = re.compile(r'M[-\d.]+,[-\d.]+ H[-\d.]+ V[-\d.]+ H[-\d.]+ Z')
def kind(el):
    m = re.match(r'<path d="([^"]*)"', el)
    if m and RIB.fullmatch(m.group(1).strip()): return "rib"
    if m and RECT.fullmatch(m.group(1).strip()): return "bar"
    return "item"
def filt(content, keep):   # keep only self-closing elements of the given kinds (group wrappers and defs stay)
    out = re.sub(r'<(?!/)(\w+)\b[^>]*?/>', lambda m: m.group(0) if kind(m.group(0)) in keep else "", content)
    return re.sub(r'\n+(?=</g>)', '', re.sub(r'\n{2,}', '\n', out))    # a nested </g> must never start a line (renderers split groups on "\n</g>")
def card_with(keep):       # chart groups filtered, KEEP groups unchanged
    s = svg
    for g, c in groups:
        if g not in KEEP: s = s.replace(f'<g id="{g}">{c}\n</g>', f'<g id="{g}">{filt(c, keep)}\n</g>', 1)
    return s
def chart_only(keep):
    body = "".join(f"<g>{filt(c, keep)}</g>" for g, c in groups if g not in KEEP)
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 948 1300" width="948" height="1300">{body}</svg>'
def place(svgtext, name):
    open(f"{work}/{name}.svg", "w").write(svgtext); subprocess.run(["rsvg-convert", "-w", "948", f"{work}/{name}.svg", "-o", f"{work}/{name}.png"], check=True)
    a = np.asarray(Image.open(f"{work}/{name}.png").convert("RGBA"))[..., 3]; m = np.zeros((FH, FW), bool); m[CY:CY + 1300, CX:CX + 948] = a > 8; return m
items_m, bars_m = place(chart_only({"item"}), "items"), place(chart_only({"bar"}), "bars")
if not items_m.any() and not bars_m.any(): print("could not find labels or bars on the card"); sys.exit(9)
# ---- renders (one after another: video_card_flat uses fixed temp names)
def render(svgtext, name, loop=None, audio=True, still=False):
    p = f"{work}/{name}.svg"; open(p, "w").write(svgtext); json.dump({} if still else an, open(p[:-4] + ".anim.json", "w"))
    env = dict(os.environ, OUT_H="1920"); env.pop("TT_RIGHT", None)
    if still: env["TE_SOLID"] = os.environ.get("TE_SOLID", "0")     # the empty frame: no streaks, same background as the moving card (paper unless set)
    if loop: env["LOOP_LEN"] = str(loop)
    if not audio: env["AUDIO"] = ""
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "video_card_flat.py"), p, p[:-4] + ".mp4"], env=env, capture_output=True, text=True)
    if r.returncode: print("render failed:", (r.stdout + r.stderr)[-300:]); sys.exit(1)
    return p[:-4] + ".mp4"
A = render(svg, "A"); B = render(card_with({"rib", "bar"}), "B")
blank = re.sub(r'(<g id="\w+">)(.*?)(\n</g>)', r'\1\3', svg, flags=re.S); E = render(blank, "E", loop=1, audio=False, still=True)
bg = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", E, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(FH, FW, 3).astype(np.float32)
# ---- geometry in a common frame: P = along the flow, Q = across it (x, y for flow; y, x for vflow)
def bez(p0, p1, p2, p3, k=60):
    t = np.linspace(0, 1, k)[:, None]; return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
PQ = (lambda x, y: (y, x)) if VERT else (lambda x, y: (x, y))
pp = (np.arange(FH, dtype=np.float32)[:, None] - CY) if VERT else (np.arange(FW, dtype=np.float32)[None, :] - CX)
rib = []
for q in flows:
    s0, a0, a1, s1, b0, b1 = [float(v) for v in q[:6]]; sm = (s0 + s1) / 2
    top = bez(np.array([s0, a0]), np.array([sm, a0]), np.array([sm, b0]), np.array([s1, b0])); bot = bez(np.array([s1, b1]), np.array([sm, b1]), np.array([sm, a1]), np.array([s0, a1]))
    pts = [PQ(p_, q_) for p_, q_ in np.vstack([top, bot])]
    im = Image.new("L", (FW, FH), 0); ImageDraw.Draw(im).polygon([(CX + x, CY + y) for x, y in pts], fill=255)
    rib.append(dict(m=(np.asarray(im.filter(ImageFilter.MaxFilter(5)), np.float32) / 255)[..., None], s0=s0, s1=s1, a=(a0, a1), b=(b0, b1)))
cols = []
for s in sorted(r["s0"] for r in rib):
    if not cols or s - cols[-1] > 25: cols.append(s)
colidx = lambda s: min(range(len(cols)), key=lambda i: abs(cols[i] - s))
if len(cols) >= 2:
    for r in rib: r["st"] = colidx(r["s0"])                       # stage 0 = the first column, already showing
else:
    for i, r in enumerate(sorted(rib, key=lambda r: min(r["a"]))): r["st"] = i + 1   # one column: ribbons one at a time, top to bottom
S = max(r["st"] for r in rib)
END_P = max(r["s1"] for r in rib); TOPQ = min(min(r["a"]) for r in rib)
def end_stage(cq):
    return min(((min(abs(cq - (r["b"][0] + r["b"][1]) / 2), abs(cq - r["b"][0]), abs(cq - r["b"][1])), r["st"]) for r in rib if abs(r["s1"] - END_P) < 3))[1]
def inside(cp, cq):
    for r in rib:
        x, y = (cq, cp) if VERT else (cp, cq)
        if r["m"][int(CY + y), int(CX + x), 0] > 0.5: return r
def comps(mask, is_bar):
    # words join sideways, separate lines and stacked node bars stay apart (wave stacks have 4-5 px gaps)
    lab, n = ndimage.label(mask if is_bar else ndimage.binary_dilation(mask, structure=np.ones((5, 17), bool))); out = []
    for i in range(1, n + 1):
        c = (lab == i) & mask; ys, xs = np.where(c)
        if not len(xs): continue
        x0, x1, cx_, cy_ = xs.min() - CX, xs.max() - CX, xs.mean() - CX, ys.mean() - CY
        if VERT: p0, p1, cp, cq = ys.min() - CY, ys.max() - CY, cy_, cx_
        else: p0, p1, cp, cq = x0, x1, cx_, cy_
        if p1 > END_P - (20 if is_bar else 40) and p0 > cols[0] + 10: st = end_stage(cq)
        elif p1 < cols[0] + 6: st = 0
        elif len(cols) == 1:
            r = inside(cp, cq); st = r["st"] if r else 0
        elif is_bar:
            k = colidx(p1 + 1); st = k if cq < TOPQ - 1 else max(k - 1, 0)
        else:
            k = max(i_ for i_, c_ in enumerate(cols) if c_ <= p0 + 6)
            if cq < TOPQ - 60: st = 0
            elif cq < TOPQ - 2: st = k
            else:
                r = inside(cp, cq)
                st = k if (r and r["st"] == k and cq > TOPQ + 90 and k == len(cols) - 1) else max(k - 1, 0)
        out.append((c, min(st, S)))
    return out
soft = lambda c, f: (np.asarray(Image.fromarray((c * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(f)), np.float32) / 255)[..., None]
def by_stage(cs, f, first=0):        # one mask per stage (fast compositing); stage-0 labels stay (they come from the full render)
    out = {}
    for c, s in cs: out[s] = out.get(s, 0) + c
    return [(soft(np.clip(m, 0, 1), f), s) for s, m in sorted(out.items()) if s >= first]
Tm = by_stage(comps(items_m, False), 1)
barall = soft(bars_m, 0); Bs = by_stage(comps(bars_m, True), 0, first=1)
# ---- timing
T0, H0 = 0.2, 0.45; STEP = min(0.95, 3.8 / S); D = max(0.35, STEP * 0.9)
start = lambda s: T0 + H0 + (s - 1) * STEP; BUILT = start(S) + D + 0.4
if LOOP < BUILT + 2.5 - 0.05: print(f"too short: LOOP_LEN {LOOP} s, needs {BUILT + 2.5:.1f} s"); sys.exit(5)
cub = lambda x: (lambda x: 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2)(min(max(x, 0.0), 1.0))
sm = lambda x: (lambda x: x * x * (3 - 2 * x))(min(max(x, 0.0), 1.0))
p_ = lambda s, t: 1.0 if s == 0 else cub((t - start(s)) / D)
ta_ = lambda s, t: 1.0 if s == 0 else sm((t - start(s) - D * 0.7) / 0.35)
ba_ = lambda s, t: 1.0 if s == 0 else sm((t - start(s) - D * 0.8) / 0.2)
dec = lambda f: subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
dA, dB = dec(A), dec(B)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", "30", "-i", "-", "-i", A, "-map", "0:v", "-map", "1:a?",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "10", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-color_range", "tv", "-c:a", "copy", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
fi = 0
while True:
    ra, rb = dA.stdout.read(FW * FH * 3), dB.stdout.read(FW * FH * 3)
    if len(ra) < FW * FH * 3 or len(rb) < FW * FH * 3: break
    fa = np.frombuffer(ra, np.uint8).reshape(FH, FW, 3).astype(np.float32); fb = np.frombuffer(rb, np.uint8).reshape(FH, FW, 3).astype(np.float32); t = fi / FPS
    if t < T0 or t > BUILT: o = fa
    else:
        hide = np.zeros((FH, FW, 1), np.float32)
        for r in rib:
            if r["st"] == 0: continue
            p = p_(r["st"], t)
            if p >= 1: continue
            edge = r["s0"] + (r["s1"] - r["s0"]) * p * 1.03; sg = 1 if r["s1"] >= r["s0"] else -1
            sh = np.clip((edge - pp) * sg / 22 + 0.5, 0, 1)[..., None] if p > 0 else np.zeros_like(pp)[..., None]
            hide = np.maximum(hide, r["m"] * (1 - sh))
        hide = hide * (1 - barall)
        for c, s in Bs:
            a = ba_(s, t)
            if a < 1: hide = np.maximum(hide, c * (1 - a))
        o = fb * (1 - hide) + bg * hide
        for c, s in Tm:
            a = ta_(s, t)
            if a > 0: o = o * (1 - c * a) + fa * (c * a)
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes()); fi += 1
enc.stdin.close(); enc.wait()
subprocess.run(["rm", "-rf", work])
print(f"ok build {fi / FPS:.1f}s stages={S}")
