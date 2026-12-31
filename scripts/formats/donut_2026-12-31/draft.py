#!/usr/bin/env python3
"""Donut 31 Dec 2026: where the UK's greenhouse gases come from, 2024 (DESNZ final figures, 5 Feb 2026). draft.py SPEC.json OUT.svg
Shapes are drawn from the published MtCO2e; labels are the published whole-per-cent shares (waffle cells by largest remainder, = 100).
forms: overline (main: big ring above, one-line list) | list (ring left, rows right) | donut (labels outside) | bars | fork (home vs imports,
imports enlarged) | waffle (10x10, one square = 1%) | plate (a plate cut into level bands, area true) | flowin (origins flowing into one column)
| minis (one small ring per origin) | ledger (receipt-style list with bars)."""
import sys, json, math, subprocess, html, os
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H0, "..", ".."))
from PIL import ImageFont
import te_footer, te_logo, te_headbar
S = json.load(open(sys.argv[1])); DJ = json.load(open(os.path.join(H0, "data.json"))); TOT = DJ["total"]
assert round(sum(i[2] for i in DJ["items"]), 1) == TOT and sum(i[5] for i in DJ["items"]) == 100
P = [(i[0], i[1], i[2] / TOT * 100, i[3]) for i in DJ["items"]]; N = len(P); LAB = {i[0]: i[4] for i in DJ["items"]}; WI = [i[5] for i in DJ["items"]]
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 72)
bg, ink, muted, grid = S.get("bg", "#FFFFFF"), S.get("ink", "#141414"), S.get("muted", "#5A554B"), S.get("grid", "#D5CDBD")
C = S.get("cols", [i[3] for i in P])
F = S.get("fonts", {"title": ["Libre Caslon Text", 700], "body": ["Lora", 500], "num": ["Lora", 700]}); FT, FB, FN = F["title"], F["body"], F["num"]
def lum(h): r, g_, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g_ + 0.114 * b
def on(c): return "#FFFFFF" if lum(c) < 150 else "#111111"
def mix(a, b, t=.5): return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02X}" for i in (1, 3, 5))
_fc = {}
def tw(t, f, size, it=False):
    k = (f[0], f[1], it)
    if k not in _fc:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{f[0]}:weight={ {400: 80, 500: 100, 600: 180, 700: 200}.get(f[1], 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
        ft = ImageFont.truetype(p, 200)
        try: ft.set_variation_by_axes([f[1] if a["name"] in (b"Weight", "Weight") else a["default"] for a in ft.get_variation_axes()])
        except Exception: pass
        _fc[k] = ft
    return _fc[k].getlength(t) * size / 200
def fit(t, f, size, maxw, it=False): return min(size, size * 0.98 * maxw / max(tw(t, f, size, it), 1))
o = []
def T(x, y, t, f, size, fill=None, anchor="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{size:.1f}" fill="{fill or ink}" text-anchor="{anchor}"' + (' font-style="italic"' if it else "") + f'>{html.escape(t)}</text>')
def R(x, y, w, h, fill, r=0): o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w, 0):.2f}" height="{max(h, 0):.2f}" fill="{fill}" rx="{r}"/>')
def L(x1, y1, x2, y2, col, sw=2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def PL(pts, col=None, sw=1.6): o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{col or muted}" stroke-width="{sw}"/>')
R(0, 0, W, H, bg); left, right = B, W - B; form = S["form"]; rad = min(S.get("radius", 0), 6); it = S.get("italic_sub", True)
title = S.get("title", DJ["title"]); sub = S.get("sub", DJ["sub"])
take = S.get("take", DJ["take"]); take_on = S.get("take_on", False)
src = S.get("source", DJ["src_short"]); logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); cf = S.get("layout") == "chart first"
dark = lum(bg) < 100
bot = H - B - S.get("foot_lift", 0)
if logo == "full":
    s_, ftop = te_footer.footer(fv, left, right, bot, src, h=S.get("logo_h", 43), size=16, ink=ink, muted=muted, font=FB[0], italic=it, bleed_right=W, dark=dark)
    rg = S.get("rule_gap", 0)
    if rg and fv == "rule_above":
        import re
        s_ = re.sub(r'(<rect x="[^"]+" y=")([0-9.]+)', lambda q: q.group(1) + f"{float(q.group(2)) - rg:.1f}", s_, count=1); ftop -= rg
    o.append(s_)
else:
    T(left, bot - 4, src, FB, fit(src, FB, 17, right - left - 200, it), muted, it=it); ftop = bot - 30
    if logo == "text": o.append(te_logo.logo(right, bot - 46, 46, mark=False, dark=dark)); ftop = bot - 56
def block(y, draw=True):
    ctr = S.get("align") == "centre"; bar = S.get("bar"); lx = left; av = right - left
    if bar and bar.startswith("left"): q = te_headbar.SHAPES[bar]; lx = left + q["t"] + q["gap"]; av = right - lx
    ts = min([S.get("tsize", 72)] + [fit(l, FT, 200, av) for l in title])
    if bar and bar.startswith("top"):
        if draw: o.append(te_headbar.svg(bar, left, y, ink=ink))
        y += te_headbar.SHAPES[bar]["t"] + 26
    y_first = y
    for i, l in enumerate(title):
        yb = y + 0.74 * ts + i * ts * 1.14
        if draw: T(W / 2 if ctr else lx, yb, l, FT, ts, ink, "middle" if ctr else "start")
    if bar and bar.startswith("left") and draw: o.append(te_headbar.svg(bar, left, y_first, yb + ts * 0.04, ink=ink))
    y = yb + ts * 0.22
    if sub:
        z = fit(sub, FB, S.get("sub_size", 26), av, it); y += 18 + z * 0.8
        if draw: T(W / 2 if ctr else lx, y, sub, FB, z, muted, "middle" if ctr else "start", it)
        y += 8
    return y
tl = S.get("toplogo")
if tl:
    lx_ = right if S.get("toplogo_side", "right") == "right" else left + te_logo.lockup_width(40) + 4
    o.append(te_logo.logo(lx_, B - 4, 46, mark=(tl != "text"), dark=dark))
if S.get("nohead"):
    y0 = B
    if sub and not S.get("nosub"): T(left, B + 22, sub, FB, fit(sub, FB, 26, right - left, it), muted, it=it); y0 = B + 58
    y1 = ftop - 30
elif cf: bh = block(0, False); ty = ftop - 64 - bh; block(ty); y0, y1, take_on = B + S.get("cf_top", 0), ty - 60, False
else: y0 = block(B) + S.get("head_gap", 34); y1 = ftop - 30
if take_on:
    z = fit(take, FN, 25, right - left); T(left, ftop - 26, take, FN, z, ink); y1 = ftop - 26 - z - 26
x0, x1 = left, right; SEAM = S.get("seam", 2.5)
CEN = S.get("centre", DJ["centre"])
def arc(cx, cy, r0, r1, a0, a1, col, st=None):
    p = lambda r, a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))); big = 1 if a1 - a0 > 180 else 0
    (a, b), (c, d), (e, f_), (g_, h) = p(r1, a0), p(r1, a1), p(r0, a1), p(r0, a0)
    o.append(f'<path d="M{a:.2f},{b:.2f} A{r1:.2f},{r1:.2f} 0 {big} 1 {c:.2f},{d:.2f} L{e:.2f},{f_:.2f} A{r0:.2f},{r0:.2f} 0 {big} 0 {g_:.2f},{h:.2f} Z" fill="{col}" stroke="{st or bg}" stroke-width="{SEAM}" stroke-linejoin="round"/>')
def ring(cx, cy, R1, a=0.0, centre=True):
    R0 = R1 * S.get("ring", 0.60); mids = []
    for (n, s_, v, _), c in zip(P, C): a1 = a + v * 3.6; arc(cx, cy, R0, R1, a, a1, c); mids.append((a + a1) / 2); a = a1
    if centre:
        z = fit(CEN[0], FN, S.get("csize", 110), R0 * 1.3); T(cx, cy + z * 0.18, CEN[0], FN, z, ink, "middle")
        z2 = fit(CEN[1], FB, 28, R0 * 1.5, it); T(cx, cy + z * 0.18 + z2 * 1.55, CEN[1], FB, z2, muted, "middle", it)
    return mids
def rows(lx, rx, ytop, pitch, fs, subs=True, rule=True, sq=True):
    pw = tw("30%", FN, fs * 1.15)
    for i, ((n, s_, v, _), c) in enumerate(zip(P, C)):
        y = ytop + i * pitch + pitch * 0.64
        tx = lx
        if sq: R(lx, y - fs * 0.8, fs * 0.9, fs * 0.9, c, rad and 3); tx = lx + fs * 0.9 + 14
        T(tx, y, n, FN, fs); q = tx + tw(n, FN, fs) + 14
        if subs and s_: T(q, y, s_, FB, fit(s_, FB, fs * 0.74, rx - pw - 20 - q, it), muted, it=it)
        T(rx, y, LAB[n], FN, fs * 1.15, anchor="end")
        if rule and i < N - 1: L(lx, ytop + (i + 1) * pitch, rx, ytop + (i + 1) * pitch, grid, 1.4)
if form == "overline":
    pt = S.get("pitch", 56); lh = pt * N; fs = S.get("fs", 30); R1 = min((y1 - y0 - lh - S.get("mid", 34)) / 2, (x1 - x0) / 2); ring(W / 2, y0 + R1, R1, S.get("rot", 0)); rows(x0, x1, y1 - lh, pt, fs)
elif form == "list":
    R1 = min((y1 - y0) / 2 - 8, (x1 - x0) * S.get("rk", 0.22)); cx, cy = x0 + R1 + 2, (y0 + y1) / 2; ring(cx, cy, R1, S.get("rot", 0))
    pt = min(S.get("pitch", 80), (y1 - y0) / N); rows(cx + R1 + 40, x1, cy - pt * N / 2, pt, S.get("fs", 27), subs=False)
elif form == "donut":
    WL = S.get("label_w", 200); R1 = min((y1 - y0) / 2 - 30, (x1 - x0) / 2 - 46 - WL); cx, cy = W / 2, (y0 + y1) / 2; mids = ring(cx, cy, R1, S.get("rot", 0)); sides = {1: [], -1: []}; lab = S.get("lab", 66)
    for (n, s_, v, c), a, col in zip(P, mids, C):
        a %= 360; t = math.radians(a); k = 1 if a < 180 else -1; sides[k].append([cy - (R1 + 26) * math.cos(t), n, v, col, cx + (R1 + 5) * math.sin(t), cy - (R1 + 5) * math.cos(t)])
    for k, q in sides.items():
        q.sort(key=lambda r: r[0])
        for i in range(1, len(q)): q[i][0] = max(q[i][0], q[i - 1][0] + lab)
        ov = q[-1][0] - (y1 - 40) if q else 0
        if ov > 0:
            q[-1][0] -= ov
            for i in range(len(q) - 2, -1, -1): q[i][0] = min(q[i][0], q[i + 1][0] - lab)
        for ly, n, v, col, ex, ey in q:
            lx = cx + k * (R1 + 34); PL([(ex, ey), (lx - k * 12, ly), (lx, ly)]); an = "start" if k > 0 else "end"; av = (x1 - lx - 10) if k > 0 else (lx - 10 - x0)
            lc = col if S.get("colour_labels") and lum(col) < 150 else ink
            T(lx + k * 9, ly + 8, LAB[n], FN, 38, lc, an); T(lx + k * 9, ly + 34, n, FB, fit(n, FB, 23, av), ink, an)
elif form == "bars":
    lw = S.get("lw", 250); pitch = (y1 - y0) / N; bh = pitch * S.get("bk", 0.62); mw = x1 - x0 - lw - 100
    for i, ((n, s_, v, _), c) in enumerate(zip(P, C)):
        y = y0 + i * pitch + (pitch - bh) / 2; T(x0 + lw - 18, y + bh / 2 + 10, n, FN, fit(n, FN, 28, lw - 24), anchor="end")
        w = mw * v / P[0][2] * S.get("bscale", 0.92); R(x0 + lw, y, w, bh, c, rad); T(x0 + lw + w + 12, y + bh / 2 + 14, LAB[n], FN, 40)
    L(x0 + lw, y0, x0 + lw, y1, ink, 2.6)
    if S.get("scale_note"): T(x1, y1 + 4, S["scale_note"], FB, 18, muted, "end", it)
elif form == "fork":
    bw = (x1 - x0) * 0.28; gx = (x1 - x0) * 0.14; h = y1 - y0 - 44; ya = y0 + 44; k = h / 100; hp = P[0][2] * k; X2 = x0 + bw + gx; k2 = h / (100 - P[0][2])
    T(x0, y0 + 18, S.get("fork_a", "All emissions"), FN, 25); T(X2, y0 + 18, S.get("fork_b", "Everything else, enlarged"), FN, 25)
    o.append(f'<path d="M{x0 + bw:.1f},{ya + hp:.1f} L{X2:.1f},{ya:.1f} L{X2:.1f},{ya + h:.1f} L{x0 + bw:.1f},{ya + h:.1f} Z" fill="{S.get("wedge", mix(bg, muted, .14))}"/>')
    R(x0, ya, bw, hp - 2, C[0], rad); R(x0, ya + hp + 1, bw, h - hp - 1, S.get("restcol", mix(bg, muted, .45)), rad)
    for yy, hh, a, b, c in ((ya, hp, LAB[P[0][0]], P[0][0].lower(), C[0]), (ya + hp, h - hp, S.get("rest_lab", "70%"), "everything else", S.get("restcol", mix(bg, muted, .45)))):
        T(x0 + bw / 2, yy + hh / 2 + 14, a, FN, 72, on(c), "middle"); T(x0 + bw / 2, yy + hh / 2 + 50, b, FB, fit(b, FB, 25, bw - 24), on(c), "middle")
    y = ya
    for (n, s_, v, _), c in list(zip(P, C))[1:]:
        hh = v * k2; R(X2, y + 1, bw * 0.5, hh - 2, c, rad); lx = X2 + bw * 0.5 + 18
        if hh > 70: T(X2 + bw * 0.25, y + hh / 2 + 16, LAB[n], FN, 44, on(c), "middle"); T(lx, y + hh / 2 + 9, n, FN, fit(n, FN, 28, x1 - lx))
        else: T(lx, y + hh / 2 + 9, f"{n}  {LAB[n]}", FN, fit(f"{n}  {LAB[n]}", FN, max(15, min(27, hh * 0.8)), x1 - lx))
        y += hh
elif form == "waffle":
    kh = S.get("key_h", 0); gw = min(x1 - x0, y1 - y0 - kh - (24 if kh else 0)) if S.get("square_grid", True) else x1 - x0
    gh = gw if S.get("square_grid", True) else y1 - y0 - kh - 24; gx0 = x0 + ((x1 - x0) - gw) / 2 if S.get("centre_grid", True) else x0; cw, chh = gw / 10, gh / 10; g = S.get("gap", 5); i = 0
    for (n, s_, v, _), c, wi in zip(P, C, WI):
        for j in range(wi):
            r_, q = divmod(i, 10); R(gx0 + q * cw + g / 2, y0 + r_ * chh + g / 2, cw - g, chh - g, c, S.get("cell_r", 4)); i += 1
    assert i == 100
    if kh:
        ky = y0 + gh + 30; cols_ = S.get("key_cols", 2); kw = (x1 - x0) / cols_; per = math.ceil(N / cols_); fs = S.get("fs", 25)
        for i_, ((n, s_, v, _), c) in enumerate(zip(P, C)):
            cx_, cy_ = x0 + (i_ // per) * kw, ky + (i_ % per) * (kh / per) + fs; R(cx_, cy_ - fs * 0.8, fs * 0.9, fs * 0.9, c, 4); T(cx_ + fs * 0.9 + 12, cy_, n, FN, fs); T(cx_ + kw - 30, cy_, LAB[n], FB, fs, muted, "end")
elif form == "plate":
    R1 = min((y1 - y0) / 2 - 2, (x1 - x0) * S.get("rk", 0.27)); cx, cy = x0 + R1 + 2, (y0 + y1) / 2
    seg = lambda h: (math.acos(1 - h) - (1 - h) * math.sqrt(max(0, 2 * h - h * h))) / math.pi
    def depth(s_):
        a, b = 0.0, 2.0
        for _ in range(60): c_ = (a + b) / 2; a, b = (c_, b) if seg(c_) < s_ else (a, c_)
        return (a + b) / 2
    cum = 0; hs = [0.0]
    for *_, v, _c in P: cum += v; hs.append(2.0 if cum >= 100 else depth(cum / 100))
    ar = [round((seg(b) - seg(a)) * 100, 2) for a, b in zip(hs, hs[1:])]; print("band areas %", ar); assert all(abs(x - p[2]) < 0.05 for x, p in zip(ar, P))
    if S.get("rim"): o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R1 + 16:.1f}" fill="none" stroke="{S["rim"]}" stroke-width="10"/>')
    pos = []
    for i in range(N):
        ya, yb = cy - R1 + hs[i] * R1, cy - R1 + hs[i + 1] * R1; wa, wb = math.sqrt(max(0, R1 ** 2 - (ya - cy) ** 2)), math.sqrt(max(0, R1 ** 2 - (yb - cy) ** 2)); pos.append((ya + yb) / 2)
        if i == 0: dp = f"M{cx - wb:.2f},{yb:.2f} A{R1:.2f},{R1:.2f} 0 {1 if yb > cy else 0} 1 {cx + wb:.2f},{yb:.2f} Z"
        elif i == N - 1: dp = f"M{cx - wa:.2f},{ya:.2f} L{cx + wa:.2f},{ya:.2f} A{R1:.2f},{R1:.2f} 0 0 1 {cx - wa:.2f},{ya:.2f} Z"
        else: dp = f"M{cx - wa:.2f},{ya:.2f} L{cx + wa:.2f},{ya:.2f} A{R1:.2f},{R1:.2f} 0 0 1 {cx + wb:.2f},{yb:.2f} L{cx - wb:.2f},{yb:.2f} A{R1:.2f},{R1:.2f} 0 0 1 {cx - wa:.2f},{ya:.2f} Z"
        o.append(f'<path d="{dp}" fill="{C[i]}" stroke="{bg}" stroke-width="2"/>')
    gap = S.get("gap", 64); ly = pos[:]
    for i in range(1, N): ly[i] = max(ly[i], ly[i - 1] + gap)
    ov = ly[-1] - (y1 - 20)
    if ov > 0:
        ly[-1] -= ov
        for i in range(N - 2, -1, -1): ly[i] = min(ly[i], ly[i + 1] - gap)
    lx = cx + R1 + 70
    for i, (n, s_, v, _) in enumerate(P):
        e = cx + math.sqrt(max(0, R1 ** 2 - (pos[i] - cy) ** 2)); PL([(e + 5, pos[i]), (cx + R1 + 12, pos[i]), (lx - 24, ly[i]), (lx - 10, ly[i])])
        z = 48 if i < 2 else 36; pw = 132; T(lx, ly[i] + z * 0.34, LAB[n], FN, z); T(lx + pw, ly[i] + 9, n, FN, fit(n, FN, 27, x1 - lx - pw))
elif form == "flowin":
    nx = x0 + S.get("lw", 300); bx = x1 - S.get("bw", 150); gap = S.get("ngap", 12); h = y1 - y0 - gap * (N - 1); k = h / 100; ky = (y1 - y0) / 100; y = y0; yr = y0
    for (n, s_, v, _), c in zip(P, C):
        hh = v * k; hr = v * ky; m_ = (nx + 14 + bx) / 2
        o.append(f'<path d="M{nx + 14:.1f},{y:.1f} C{m_:.1f},{y:.1f} {m_:.1f},{yr:.1f} {bx:.1f},{yr:.1f} L{bx:.1f},{yr + hr:.1f} C{m_:.1f},{yr + hr:.1f} {m_:.1f},{y + hh:.1f} {nx + 14:.1f},{y + hh:.1f} Z" fill="{mix(c, "#FFFFFF", .45)}"/>')
        R(nx, y, 14, hh, c); R(bx, yr, x1 - bx, hr, c)
        lab = f"{n}"; fs = 27 if hh > 40 else max(17, min(24, hh + 9)); T(nx - 14, y + hh / 2 + fs * 0.36, lab, FN, fit(lab, FN, fs, nx - x0 - 90), anchor="end")
        T(nx - 14 - tw(lab, FN, fit(lab, FN, fs, nx - x0 - 90)) - 12, y + hh / 2 + fs * 0.36, LAB[n], FB, fs, muted, "end")
        y += hh + gap; yr += hr
    T((bx + x1) / 2, y0 + P[0][2] * ky / 2 + 14, LAB[P[0][0]], FN, 40, on(C[0]), "middle"); T((bx + x1) / 2, y0 - 14, S.get("col_head", "All UK emissions"), FN, 21, ink, "middle")
elif form == "minis":
    cols_ = S.get("mcols", 4); rows_ = math.ceil(N / cols_); rh = (y1 - y0) / rows_; cw = (x1 - x0) / cols_; R1 = min((rh - 90) / 2, cw / 2 - 14)
    for i, (n, s_, v, _) in enumerate(P):
        cx, cy = x0 + (i % cols_ + 0.5) * cw, y0 + (i // cols_) * rh + R1 + 6; gh_ = S.get("ghost", mix(bg, muted, .16)); global_seam = 0
        arc(cx, cy, R1 * 0.66, R1, 0, 180, gh_, gh_); arc(cx, cy, R1 * 0.66, R1, 180, 359.99, gh_, gh_); arc(cx, cy, R1 * 0.66, R1, 0, max(v * 3.6, 1.5), C[i], C[i])
        T(cx, cy + R1 * 0.17, LAB[n], FN, R1 * 0.46, anchor="middle"); T(cx, cy + R1 + 38, n, FN, fit(n, FN, 26, cw - 12), anchor="middle")
elif form == "ledger":
    pp = S.get("paper", "#FFFFFF"); R(x0, y0, x1 - x0, y1 - y0, pp, 10); r_ = 14; q = y0 + 30
    while q < y1 - 20:
        for X in (x0, x1): o.append(f'<circle cx="{X}" cy="{q:.1f}" r="{r_}" fill="{bg}"/>')
        q += 44
    a, e = x0 + 50, x1 - 50; T(a, y0 + 62, S.get("ledger_head", "UK emissions, 2024"), FN, 32); T(e, y0 + 62, DJ["total_label"], FN, 36, anchor="end"); L(a, y0 + 86, e, y0 + 86, ink, 2.6); pt = (y1 - y0 - 86 - 40) / N
    for i, ((n, s_, v, _), c) in enumerate(zip(P, C)):
        y = y0 + 86 + i * pt; T(a, y + pt * 0.5, n, FN, min(32, pt * 0.42)); T(e, y + pt * 0.5, LAB[n], FN, min(44, pt * 0.55), anchor="end"); R(a, y + pt * 0.66, max((e - a) * v / P[0][2], 3), pt * 0.14, c)
else: raise SystemExit("unknown form " + form)
open(sys.argv[2], "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
print("ok", form)
