#!/usr/bin/env python3
"""No-rules drafts (R-Z, J-M) for the 22 Dec NATO defence wedges post. python3 drafts.py SPEC.json OUT(no ext)
SPEC: {"form": ..., "kit": <kit_pick line>, "W":1080, "H":..., "title": [...], "logo": "full|text|none", "footer": variant, "bar": shape|null}"""
import sys, json, math, subprocess, html
sys.path.insert(0, "/tmp/tev/scripts")
from te_footer import footer
from te_logo import logo
import te_headbar as HB
from PIL import ImageFont
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]; K = S["kit"]; W, H = S.get("W", 1080), S["H"]
ROWS = [("Poland", "pl", 1.86, 4.68), ("United States", "us", 3.71, 3.17), ("Germany", "de", 1.16, 2.69), ("United Kingdom", "gb", 2.13, 2.56), ("France", "fr", 1.82, 2.22)]
def tint(h, t):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) for i in (0, 2, 4)]; return "#%02X%02X%02X" % tuple(round(v + (255 - v) * t) for v in c)
COL = {"pl": K["main"], "us": K["second"], "de": K["third"], "gb": K["rest"], "fr": tint(K["second"], 0.55)}
INK, MUT, BG, GRID = K["ink"], K["muted"], K["bg"], K["grid"]
TF, TW = K["fonts"]["title"]; BF, BW = K["fonts"]["body"]; NF, NW = K["fonts"]["num"]
E = lambda t: html.escape(str(t), quote=False)
o = []
def T(x, y, s, size, fill=INK, fam=None, wt=None, anchor="start", italic=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam or BF}" font-size="{size}" font-weight="{wt or BW}" fill="{fill}" text-anchor="{anchor}"'
             + (' font-style="italic"' if italic else "") + f'>{E(s)}</text>')
def fpath(fam, wt):
    return subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200}.get(wt, 80)}"], capture_output=True, text=True).stdout
def tw(s, size, fam=None, wt=None): return ImageFont.truetype(fpath(fam or BF, wt or BW), 100).getlength(s) * size / 100
def lum(h): h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)); return .2126 * r + .7152 * g + .0722 * b
def on(c): return "#FFFFFF" if lum(c) < .5 else INK
M = S.get("M", 60)
# header
y = M; x0 = M
lines = S["title"]; bar = S.get("bar")
if bar:
    sp = HB.spec(bar)
    if sp["kind"] == "top": o.append(HB.svg(bar, M, y, ink=INK)); y += sp["t"] + sp["gap"]
    else: x0 = M + sp["t"] + sp["gap"]
ts = S.get("ts", K.get("title_size", 60))
while max(tw(l, ts, TF, TW) for l in lines) > W - M - x0: ts -= 1
y0 = y
for i, l in enumerate(lines): T(x0, y + ts * .82 + i * ts * 1.12, l, ts, INK, TF, TW)
yb = y + ts * 1.12 * len(lines)
if bar and HB.spec(bar)["kind"] == "left": o.append(HB.svg(bar, M, y0 + 4, yb - 8, ink=INK))
sub = S.get("sub", "Core defence spending, % of GDP, 2014 vs 2026 (NATO estimate)")
T(x0, yb + 26, sub, 22, MUT); top = yb + 60
# footer
src = "Source: NATO, Defence Investment of NATO Countries (2014-2026), Jul 2026"
lg = S.get("logo", "full")
if lg == "full": fs, bot = footer(S.get("footer", "rule_above"), M, W - M, H - 36, src, font=BF, ink=INK, muted=MUT, bleed_right=W); o.append(fs)
else:
    T(M, H - 44, src, 15, MUT); bot = H - 74
    if lg == "text": o.append(logo(W - M, H - 92, 56, mark=False))
    o.append(f'<rect x="{M}" y="{H - 70}" width="{(W - 2 * M) if lg == "none" else W - 2 * M - 190}" height="2" fill="{INK}"/>')
    bot = H - 100
cb = bot - 10   # chart bottom
form = S["form"]
def name_flag(cx, y, r): T(cx, y, r[0], 20, INK, BF, 700, "middle")
if form in ("dumbbell", "dumbbell_tall"):
    lo, hi = 0, 5.0; xl, xr = M + 210, W - M - 20; X = lambda v: xl + (v - lo) / (hi - lo) * (xr - xl)
    n = len(ROWS); top2 = top + 50; step = (cb - top2 - 40) / n
    for v in (0, 1, 2, 3, 4, 5):
        o.append(f'<line x1="{X(v):.1f}" y1="{top2 - 10}" x2="{X(v):.1f}" y2="{cb - 30}" stroke="{GRID}" stroke-width="1.5"' + (' stroke-dasharray="3 6"' if v else "") + "/>")
        T(X(v), cb - 6, f"{v}%", 17, MUT, anchor="middle")
    for v, lab in ((2, "old 2% guideline"), (3.5, "3.5% goal for 2035")):
        o.append(f'<line x1="{X(v):.1f}" y1="{top2 - 24}" x2="{X(v):.1f}" y2="{cb - 30}" stroke="{INK}" stroke-width="2" stroke-dasharray="7 5"/>')
        T(X(v), top2 - 32, lab, 16, INK, BF, 700, "middle")
    for i, (nm, c, a, b) in enumerate(sorted(ROWS, key=lambda r: -r[3])):
        yy = top2 + step * (i + .5); col = COL[c]
        T(M, yy + 7, nm, 21, INK, BF, 700)
        o.append(f'<line x1="{X(a):.1f}" y1="{yy}" x2="{X(b):.1f}" y2="{yy}" stroke="{col}" stroke-width="6"/>')
        o.append(f'<circle cx="{X(a):.1f}" cy="{yy}" r="9" fill="{BG}" stroke="{col}" stroke-width="4"/>')
        o.append(f'<circle cx="{X(b):.1f}" cy="{yy}" r="13" fill="{col}"/>')
        left, right = (a, b) if a < b else (b, a)
        T(X(left) - 18, yy + 6, f"{left:.2f}%", 17, MUT if left == a else INK, NF, NW, "end")
        T(X(right) + 20, yy + 6, f"{right:.2f}%", 19 if right == b else 17, INK if right == b else MUT, NF, NW)
    T(xl, top + 18, "○ 2014   ● 2026", 18, INK, BF, 700)
elif form in ("bars", "bars_tall"):
    xl, xr = M + 210, W - M - 80; X = lambda v: xl + v / 5.0 * (xr - xl)
    rows = sorted(ROWS, key=lambda r: -r[3]); n = len(rows); top2 = top + 40; step = (cb - top2) / n; bh = min(46, step * .45)
    T(M, top + 14, "Bar = 2026  ·  thin line = 2014", 18, MUT)
    for i, (nm, c, a, b) in enumerate(rows):
        yy = top2 + step * (i + .5); col = COL[c]
        T(M, yy + 7, nm, 21, INK, BF, 700)
        o.append(f'<rect x="{xl}" y="{yy - bh / 2:.1f}" width="{X(b) - xl:.1f}" height="{bh:.1f}" fill="{col}" rx="{K.get("radius", 0)}"/>')
        o.append(f'<rect x="{X(a) - 2:.1f}" y="{yy - bh / 2 - 9:.1f}" width="4" height="{bh + 18:.1f}" fill="{INK}"/>')
        T(X(max(a, b)) + 12, yy + 8, f"{b:.2f}%", 21, INK, NF, NW)
        T(X(a), yy - bh / 2 - 14, f"2014: {a:.2f}%", 14, MUT, anchor="middle")
elif form == "change":
    rows = sorted(ROWS, key=lambda r: -(r[3] - r[2])); xm = M + 360; sc = (W - M - 90 - xm) / 3.0
    n = len(rows); top2 = top + 30; step = (cb - top2) / n; bh = min(50, step * .5)
    o.append(f'<line x1="{xm}" y1="{top2}" x2="{xm}" y2="{cb}" stroke="{INK}" stroke-width="2"/>')
    for i, (nm, c, a, b) in enumerate(rows):
        yy = top2 + step * (i + .5); d = round(b - a, 2); col = K["third"] if d > 0 else K["main"]
        if c == "pl": col = K["main"] if d > 0 else col
        col = K["second"] if d > 0 else K["main"]
        w = d * sc; x = xm if d > 0 else xm + w
        o.append(f'<rect x="{x:.1f}" y="{yy - bh / 2:.1f}" width="{abs(w):.1f}" height="{bh:.1f}" fill="{col}"/>')
        T(M, yy + 2, nm, 21, INK, BF, 700); T(M, yy + 26, f"{a:.2f}% → {b:.2f}%", 16, MUT)
        lab = f"{'+' if d > 0 else '−'}{abs(d):.2f} pts"
        if d > 0: T(xm + w + 12, yy + 8, lab, 21, INK, NF, NW)
        else: T(xm + 12, yy + 8, lab, 21, INK, NF, NW)
    T(xm, top + 8, "Change in share of GDP since 2014, percentage points", 17, MUT, anchor="start")
elif form == "slope":
    xa, xb = M + 260, W - M - 260; lo, hi = 0, 5.0; Y = lambda v: cb - 20 - v / hi * (cb - 20 - top - 60)
    T(xa, top + 26, "2014", 22, INK, BF, 700, "middle"); T(xb, top + 26, "2026", 22, INK, BF, 700, "middle")
    o.append(f'<line x1="{xa}" y1="{top + 40}" x2="{xa}" y2="{cb}" stroke="{GRID}" stroke-width="2"/><line x1="{xb}" y1="{top + 40}" x2="{xb}" y2="{cb}" stroke="{GRID}" stroke-width="2"/>')
    la, lb = {}, {}
    for nm, c, a, b in ROWS: la[c] = Y(a); lb[c] = Y(b)
    def spread(d):
        ks = sorted(d, key=lambda k: d[k]); ys = [d[k] for k in ks]
        for i in range(1, len(ys)):
            if ys[i] - ys[i - 1] < 26: ys[i] = ys[i - 1] + 26
        return dict(zip(ks, ys))
    la2, lb2 = spread(la), spread(lb)
    for nm, c, a, b in ROWS:
        col = COL[c]; wdt = 7 if c in ("pl", "us") else 4
        o.append(f'<line x1="{xa}" y1="{Y(a):.1f}" x2="{xb}" y2="{Y(b):.1f}" stroke="{col}" stroke-width="{wdt}"/>')
        o.append(f'<circle cx="{xa}" cy="{Y(a):.1f}" r="7" fill="{col}"/><circle cx="{xb}" cy="{Y(b):.1f}" r="9" fill="{col}"/>')
        T(xa - 16, la2[c] + 6, f"{nm} {a:.2f}%", 17, INK, BF, 600, "end"); T(xb + 16, lb2[c] + 6, f"{b:.2f}% {nm}", 18, INK, BF, 700)
elif form in ("circles", "circles_tall"):
    tall = form == "circles_tall"; grid = [ROWS[:3], ROWS[3:]] if tall else [ROWS]
    T(M, top + 10, "Circle area = share of GDP  ·  outline = 2014, filled = 2026", 17, MUT)
    avail = cb - top - 40; rowh = avail / len(grid); cwmax = (W - 2 * M) / max(len(g) for g in grid)
    rmax = min(cwmax * .46, (rowh - 110) / 2); k = rmax / math.sqrt(4.68)
    for gi, g in enumerate(grid):
        base = top + 40 + rowh * gi + (rowh - 110 - 2 * rmax) / 2 + 2 * rmax; cw = (W - 2 * M) / len(g)
        for i, (nm, c, a, b) in enumerate(g):
            cx = M + cw * (i + .5); col = COL[c]; rb, ra = k * math.sqrt(b), k * math.sqrt(a)
            o.append(f'<circle cx="{cx:.1f}" cy="{base - rb:.1f}" r="{rb:.1f}" fill="{col}"/>')
            o.append(f'<circle cx="{cx:.1f}" cy="{base - ra:.1f}" r="{ra:.1f}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="6 5"/>')
            T(cx, base + 34, nm if (tall or len(nm) < 12) else ("US" if c == "us" else "UK"), 20 if not tall else 24, INK, BF, 700, "middle")
            T(cx, base + 64, f"{b:.2f}%", 26 if not tall else 30, INK, NF, NW, "middle"); T(cx, base + 90, f"2014: {a:.2f}%", 15 if not tall else 18, MUT, anchor="middle")
elif form in ("fan", "rose_target", "rose_rank"):
    # wedges: fan = half circle of 5 x 36 deg; rose_target = full rose with dotted 3.5% ring; rose_rank = rose + ranked list on the right
    full = form != "fan"; n = 5; th = (360 if full else 180) / n
    if form == "rose_rank": cx, R = M + (W - 2 * M) * .36, min((W - 2 * M) * .33, (cb - top - 60) / 2)
    else: cx, R = W / 2, (min((W - 2 * M) / 2 - 90, (cb - top - 90) / 2) if full else min((W - 2 * M) / 2 - 110, cb - top - 120))
    cy = (top + cb) / 2 + 10 if full else cb - 60
    k = R / math.sqrt(4.68); start = -90 if full else 180
    rows = sorted(ROWS, key=lambda r: -r[3])
    def P(r, a): return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
    for i, (nm, c, a, b) in enumerate(rows):
        a0 = start + i * th; a1 = a0 + th; am = (a0 + a1) / 2; col = COL[c]; rb, ra = k * math.sqrt(b), k * math.sqrt(a)
        x0, y0 = P(rb, a0); x1, y1 = P(rb, a1)
        o.append(f'<path d="M{cx:.1f},{cy:.1f} L{x0:.1f},{y0:.1f} A{rb:.1f},{rb:.1f} 0 0 1 {x1:.1f},{y1:.1f} Z" fill="{col}" stroke="{BG}" stroke-width="4"/>')
        q0, q1 = P(ra, a0 + 2), P(ra, a1 - 2); dc = on(col) if ra < rb else INK
        o.append(f'<path d="M{q0[0]:.1f},{q0[1]:.1f} A{ra:.1f},{ra:.1f} 0 0 1 {q1[0]:.1f},{q1[1]:.1f}" fill="none" stroke="{dc}" stroke-width="3" stroke-dasharray="6 5"/>')
        rv = (ra + rb) / 2 if (ra < rb and rb - ra >= 55) else (rb * .40 if ra < rb else rb * .62)
        vx, vy = P(rv, am); T(vx, vy + 8, f"{b:.2f}%", 22 if rb > 150 else 18, on(col), NF, NW, "middle")
        if form != "rose_rank":
            lx, ly = P(max(ra, rb) + 26, am); anc = "middle" if abs(math.cos(math.radians(am))) < .3 else ("start" if math.cos(math.radians(am)) > 0 else "end")
            T(lx, ly + (0 if math.sin(math.radians(am)) < 0 else 14), nm, 19, INK, BF, 700, anc); T(lx, ly + 20 + (0 if math.sin(math.radians(am)) < 0 else 14), f"2014: {a:.2f}%", 15, MUT, anchor=anc)
    if form == "rose_target":
        rt = k * math.sqrt(3.5); o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rt:.1f}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="2 5"/>')
        T(M, top + 14, "Dotted ring = NATO's 3.5% goal for 2035 · dashed arc = 2014 · area to scale", 16, MUT)
    else: T(M, top + 14, "Wedge = 2026 · dashed arc = 2014 · area drawn to scale", 16, MUT)
    if form == "rose_rank":
        lx = W - M - 330; ly = top + 80
        for i, (nm, c, a, b) in enumerate(rows):
            yy = ly + i * ((cb - ly) / 5)
            o.append(f'<rect x="{lx}" y="{yy - 18}" width="22" height="22" fill="{COL[c]}"/>'); T(lx + 34, yy, nm, 22, INK, BF, 700)
            T(lx + 34, yy + 30, f"{a:.2f}% → {b:.2f}%", 19, MUT, NF, NW)
elif form == "table":
    rows = sorted(ROWS, key=lambda r: -r[3]); top2 = top + 60; step = (cb - top2) / 5
    cols = [M, M + 330, M + 480, M + 640]
    for x, h in zip(cols[1:], ("2014", "2026", "Change")): T(x, top + 30, h, 19, MUT, BF, 700)
    for i, (nm, c, a, b) in enumerate(rows):
        yy = top2 + step * (i + .5); d = b - a
        o.append(f'<line x1="{M}" y1="{yy - step / 2:.1f}" x2="{W - M}" y2="{yy - step / 2:.1f}" stroke="{GRID}" stroke-width="1.5"/>')
        T(M + 0, yy + 8, nm, 23, INK, BF, 700)
        T(cols[1], yy + 8, f"{a:.2f}%", 22, MUT, NF, NW); T(cols[2], yy + 8, f"{b:.2f}%", 24, INK, NF, NW)
        bw = abs(d) / 3 * (W - M - cols[3] - 120); col = K["second"] if d > 0 else K["main"]
        o.append(f'<rect x="{cols[3]}" y="{yy - 12}" width="{bw:.1f}" height="24" fill="{col}"/>')
        T(cols[3] + bw + 10, yy + 8, f"{'+' if d > 0 else '−'}{abs(d):.2f} pts", 19, INK, NF, NW)
open(OUT + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>' + "".join(o) + "</svg>")
subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), OUT + ".svg", "-o", OUT + ".png"], check=True); print("ok", OUT)
