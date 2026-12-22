#!/usr/bin/env python3
"""FUNNEL series - Facebook + Instagram PICTURE ("wide funnel", user-approved 9 Dec 2026 on Dollar General Q3 2026, saved as the
funnel's main picture style: "remember this way of showing it for Facebook and insta").

The animated funnel's finished frame is tall and narrow. For the feed pictures the same funnel is REDRAWN as a vector picture that
spans the full width and runs all the way down to the footer:
  - two-line QUESTION headline at the top (PT Serif Bold, left), italic grey subheading under it;
  - the funnel mouth across the full width (up to 3 segment bands, value + name inside), the running column on the left, each cost
    peeling off to the right as a light-red ribbon ending on a red bar with "-$X" + name under it (gains join in teal);
  - every stage labelled to the left of the column like the video: big value (blue), stage name, share line ("31c per $1"), note;
  - the FINAL amount is labelled the same way in GOLD (#E0A800) with "Profit kept" + share - NO gold box (user 9 Dec);
  - one of the four fixed footers (te_footer, rotating per series) with the one-line source and the TE lockup;
  - NO flow dashes by default (user 9 Dec 2026 chose the clean version); --dashes adds static ones (never across the mouth labels).
Numbers, widths and labels come from the SAME data.json as the video (company or generic format, see funnel_short.py) through
funnel_short.from_company, so the picture and the video always agree; one scale (k) for the column, the peels and the red bars.

  python3 funnel_picture.py data.json OUTPREFIX [--dashes] [--title "line1|line2"] [--sub "..."] [--series funnel]
  -> OUTPREFIX-fb.png (1638x2048, Facebook) and OUTPREFIX-ig.png (1080x1350, Instagram and TikTok photo), plus OUTPREFIX.svg
Title default: company -> "How much of every $1 did <Company> keep?"; generic -> headline_q lines. Sub default: company ->
"Sales to profit, <period>"; generic -> data "fb_sub" or nothing. LOOK at the result: labels clear of ribbons, nothing clipped."""
import sys, os, json, random, subprocess
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "funnel_short"))
from funnel_short import from_company
from te_footer import footer, pick
from PIL import ImageFont
a = sys.argv[1:]
def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
raw = json.load(open(a[0])); OUT = a[1]; DASH = "--dashes" in a          # user 9 Dec 2026: no flow dashes on the still pictures by default
COMPANY = "rev" in raw and "steps" not in raw
g = from_company(raw) if COMPANY else raw
C = dict(blue='#3670D0', lblue='#B3CDEC', red='#D94437', lred='#F2C4BC', gold='#F0C33A', lgold='#FBE3A0', dgold='#E0A800',
         teal='#249972', lteal='#B2DCCE', ink='#161616', grey='#5A554B')
BG = "#FAF8F0"; W, H, M = 1080, int(opt("--h", 1920)), 64
CT, CB = int(opt("--ct", 285)), int(opt("--cb", 1635))   # Instagram 4:5 feed crop of the 9:16 frame: text + chart inside, logo above it   # --h: taller canvas for the video (10 Dec 20:32: stretch the chart to fill the 9:16 screen)
F = dict(prefix='$', suffix='B', decimals=1, small='M'); F.update(g.get("fmt") or {})
def money(v):
    x = abs(v)
    if F['suffix'] == 'B' and x < 1 and F['small'] == 'M': return f"{F['prefix']}{round(x*1000)}M"
    return f"{F['prefix']}{x:,.{F['decimals']}f}{F['suffix']}"
rev = g["start"]["value"]
def share(v):
    sh = g.get("share")
    if not sh: return None
    if sh["style"] == "per": return f"{round(v/rev*100)}{sh['sym']} per {sh['of']}"
    if sh["style"] == "pct": return f"{round(v/rev*100)}% of {sh['of']}"
steps = g["steps"]
if COMPANY and raw.get("other", 0) < 0:          # name the small merged item (e.g. interest) instead of "other costs"
    for s in steps:
        if s.get("note") and raw.get("other_label"): s["note"] = "−" + money(-raw["other"]) + " " + raw["other_label"]
o = [] if "--nobg" in a else [f'<rect width="{W}" height="{H}" fill="{BG}"/>']; rnd = random.Random(OUT)
def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, size, fill, anchor="start", w=800, fam="Inter", style=""):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{style}>{esc(s)}</text>')
_f = {}
def tw(t, fam, size, wt=200):
    if fam not in _f: _f[fam] = ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={wt}"], capture_output=True, text=True).stdout, 100)
    return _f[fam].getlength(t) * size / 100
AVOID = []; RIB = []
def sm(t): return t * t * (3 - 2 * t)
def ribbon(a0, a1, y0, b0, b1, y1, fill, dash, n):
    m = (y0 + y1) / 2
    o.append(f'<path d="M{a0:.1f},{y0} C{a0:.1f},{m} {b0:.1f},{m} {b0:.1f},{y1} L{b1:.1f},{y1} C{b1:.1f},{m} {a1:.1f},{m} {a1:.1f},{y0} Z" fill="{fill}"/>')
    RIB.append(dict(a0=a0, a1=a1, y0=y0, b0=b0, b1=b1, y1=y1, dash=dash, n=n))   # for funnel_loop.py (moving dashes)
    if not DASH: return
    for _ in range(n):
        t = 0.06 + 0.86 * rnd.random(); u = 0.12 + 0.76 * rnd.random(); Ln = 0.035 + 0.03 * rnd.random()
        def pt(t):
            s = sm(t); xa = a0 + (b0 - a0) * s; xb = a1 + (b1 - a1) * s
            return xa + (xb - xa) * u, y0 + (y1 - y0) * t
        (x1, q1), (x2, q2) = pt(t), pt(min(0.97, t + Ln))
        if any(bx0 - 8 < xx < bx1 + 8 and by0 - 8 < yy < by1 + 8 for (bx0, by0, bx1, by1) in AVOID for xx, yy in ((x1, q1), (x2, q2))): continue
        o.append(f'<line x1="{x1:.1f}" y1="{q1:.1f}" x2="{x2:.1f}" y2="{q2:.1f}" stroke="{dash}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
def bar(x0, x1, y, f): o.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="{max(x1-x0,2):.1f}" height="14" fill="{f}"/>')

# ---- header ----
if opt("--title"): lines = opt("--title").split("|")
elif COMPANY:
    q = f"How much of every $1 did {raw['company']} keep?"; ws = q.split(); best = None
    for i in range(1, len(ws)):
        l1, l2 = " ".join(ws[:i]), " ".join(ws[i:]); d = abs(len(l1) - len(l2))
        if best is None or d < best[0]: best = (d, [l1, l2])
    lines = best[1]
else: lines = g["headline_q"][:2]
sub = opt("--sub", f"Sales to profit, {raw.get('period', '')}" if COMPANY else g.get("fb_sub", ""))
ts = 60
while max(tw(l, "PT Serif", ts) for l in lines) > W - 2 * M and ts > 36: ts -= 1
# user 10 Dec 2026 20:29: title + subheading CENTRED; the uploaded company logo (scripts/assets/logos/<key>.png) centred ABOVE the title
import base64
from PIL import Image as _I
_key = "".join(ch if ch.isalnum() else "-" for ch in str(raw.get("logo_key") or raw.get("company") or "none").lower()).strip("-")
LOGO = opt("--logo") or raw.get("logo") or os.path.join(HERE, "assets", "logos", f"{_key}.png"); TOP = M
if os.path.exists(LOGO) and "--no-logo" not in a:
    li = _I.open(LOGO); LHh = 92; lw = min(320, li.width * LHh / li.height); lh = lw * li.height / li.width
    b64 = base64.b64encode(open(LOGO, "rb").read()).decode()
    o.append(f'<image x="{(W - lw) / 2:.1f}" y="{CT - 22 - lh:.1f}" width="{lw:.1f}" height="{lh:.1f}" href="data:image/png;base64,{b64}"/>')
TOP = CT + 6
for i, l in enumerate(lines): T(W / 2, TOP + 58 + i * ts * 1.1, l, ts, C['ink'], "middle", w=700, fam="PT Serif")
ytxt = TOP + 58 + (len(lines) - 1) * ts * 1.1
SUB_BELOW = "--video" in a   # user 10 Dec 20:36: in the VIDEO the subheading goes UNDER the chart (above the source) and the chart moves up
if sub and not SUB_BELOW: T(W / 2, ytxt + 46, sub, 24, C['grey'], "middle", w=400, style=' font-style="italic"'); ytxt += 46
if "--video" in a:   # user 10 Dec 20:31: the VIDEO has no footer (taller chart): one small source line + a small TE, no rule/lockup
    from te_logo import te_only
    svgf = (f'<text x="{M}" y="{CB - 14}" font-family="Inter" font-weight="500" font-size="15" fill="{C["grey"]}">{esc(g["source"])}</text>'
            + te_only(W - M, CB - 14 - 26, 26, colour="#141414")); ftop = CB - 24
    if sub: svgf = f'<text x="{M}" y="{CB - 48}" font-family="Inter" font-weight="400" font-size="24" fill="{C["grey"]}" font-style="italic">{esc(sub)}</text>' + svgf; ftop = CB - 80
else: svgf, ftop = footer(pick(opt("--series", "funnel")), M, W - M, H - 36, g["source"].replace("Source: ", "Source: "), h=40, size=15, bleed_right=W)

# ---- geometry ----
MX0, MX1, YT = 64, 1016, ytxt + 66 + 66   # room for the segment labels ABOVE the mouth (user 13 Dec: no text inside the chart at the top)
L, WMAX, RX = 300, 520, 640; k = WMAX / rev; BAR = 14
Y0 = YT + int(opt("--mouth", 300)); n = len(steps); DY = (ftop - 30 - 100 - Y0) / n
segs = g.get("segments") or [{"lines": [g["start"]["label"]], "value": rev}]
if len(segs) > 3:
    srt = sorted(segs, key=lambda s: -s["value"]); keep = srt[:2]
    segs = [s for s in segs if s in keep] + [{"lines": ["Other"], "value": sum(s["value"] for s in srt[2:])}]
stot = sum(s["value"] for s in segs); xt, xb = MX0, L
for i, s in enumerate(segs):
    wt = (MX1 - MX0) * s["value"] / stot; wb = WMAX * s["value"] / stot; g1 = 3 if i else 0; g2 = 3 if i < len(segs) - 1 else 0
    big = 50 if wt > 300 else 36 if wt > 150 else 28; smz = 26 if wt > 300 else 21 if wt > 150 else 18
    right = i == len(segs) - 1 and len(segs) > 1 and wt < 260; x = xt + wt - 16 if right else xt + 34; anc = "end" if right else "start"
    ribbon(xt + g1, xt + wt - g2, YT + BAR, xb + g1 / 2, xb + wb - g2 / 2, Y0, C['lblue'], C['blue'], max(6, int(wt / 13)))
    bar(xt + g1, xt + wt - g2, YT, C['blue'])
    vb, nm_ = 40, " ".join(s["lines"]); vw = tw(money(s["value"]), "Inter", vb, 800)
    if right:   # last band: right-aligned on the band's right edge, name then value
        T(xt + wt, YT - 20, money(s["value"]), vb, C['blue'], "end"); T(xt + wt - vw - 12, YT - 20, nm_, 24, C['ink'], "end", 600)
    else:
        T(xt + g1, YT - 20, money(s["value"]), vb, C['blue']); T(xt + g1 + vw + 12, YT - 20, nm_, 24, C['ink'], "start", 600)
    xt += wt; xb += wb
def stage(y, big, a_, b=None, c=None, col=None):
    T(L - 16, y + 20, big, 46, col or C['blue'], "end"); T(L - 16, y + 52, a_, 23, C['ink'], "end", 600)
    if b: T(L - 16, y + 80, b, 21, C['ink'], "end", 500)
    if c: T(L - 16, y + 104, c, 17, C['blue'], "end", 600)
bar(L, L + WMAX, Y0, C['blue']); stage(Y0, money(rev), g["start"]["label"])
cur1 = L + WMAX; y0 = Y0
for j, s in enumerate(steps):
    y1 = y0 + DY; final = j == n - 1
    if s["kind"] == "cost":
        w = (s.get("width_amt") or s["amt"]) * k; nxt = cur1 - w
        ribbon(L, nxt, y0 + BAR, L, L + s["val"] * k, y1, C['lgold'] if final else C['lblue'], '#C89B12' if final else C['blue'], max(2, int((nxt - L) / 12)))
        ey = y0 + DY * 0.8; E1 = RX + s["amt"] * k
        ribbon(nxt, cur1, y0 + BAR, RX, E1, ey, C['lred'], C['red'], max(1, int(w / 10)))
        bar(RX, E1, ey, C['red']); T(RX, ey + 56, "−" + money(s["amt"]), 46, C['red']); T(RX, ey + 84, s["name"], 22, C['ink'], w=600)
    else:
        w = s["amt"] * k; sy = y0 + DY * 0.3
        ribbon(L, cur1, y0 + BAR, L, cur1 - L + L, y1, C['lgold'] if final else C['lblue'], '#C89B12' if final else C['blue'], max(2, int((cur1 - L) / 12)))
        ribbon(RX, RX + w, sy + BAR, cur1, cur1 + w, y1, C['lteal'], C['teal'], max(1, int(w / 10)))
        bar(RX, RX + w, sy, C['teal']); T(RX, sy - 46, "+" + money(s["amt"]), 46, C['teal']); T(RX, sy - 16, s["name"], 22, C['ink'], w=600)
    if not final: bar(L, L + s["val"] * k, y1, C['blue']); stage(y1, money(s["val"]), s["stage"], share(s["val"]), s.get("note"))
    else:
        bar(L, L + s["val"] * k, y1, C['dgold'])
        stage(y1, money(s["val"]), "Profit kept" if COMPANY else s.get("stage", "Left"), share(s["val"]), None, C['dgold'])
    cur1 = L + s["val"] * k; y0 = y1
o.append(svgf)
if opt("--geom"): json.dump({"W": W, "H": H, "ribbons": RIB, "avoid": AVOID, "bg": BG}, open(opt("--geom"), "w"))
open(OUT + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">' + "".join(o) + "</svg>")
subprocess.run(["rsvg-convert", "-h", "2048", OUT + ".svg", "-o", OUT + "-fb.png"], check=True)
subprocess.run(["rsvg-convert", "-w", "1080", OUT + ".svg", "-o", OUT + "-ig.png"], check=True)
print("ok", OUT + "-fb.png", OUT + "-ig.png", "dashes" if DASH else "no dashes")
