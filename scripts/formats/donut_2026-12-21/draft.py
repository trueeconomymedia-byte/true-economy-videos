#!/usr/bin/env python3
"""Donut 21 Dec 2026: where each £1 of National Lottery sales goes (Gambling Commission). draft.py SPEC.json OUT.svg
forms: list (main style) | over | donut | bars | stack | rows | bands | fork | left | strip | minis | squares | ledger. Shapes are drawn from the
published £m in data.json; pence labels are the published whole pence (they add to 100)."""
import sys, json, math, subprocess, html, os
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H0, "..", ".."))
from PIL import ImageFont
import te_footer, te_logo, te_headbar
S = json.load(open(sys.argv[1])); DJ = json.load(open(os.path.join(H0, "data.json"))); P = DJ["items"]; TOT = DJ["total"]; N = len(P)
assert round(sum(i[2] for i in P), 1) == TOT and sum(i[3] for i in P) == 100 and all(abs(i[2] / TOT * 100 - i[3]) < 0.5 for i in P)
def mix(a, b, t=.5): return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02X}" for i in (1, 3, 5))
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 72)
bg, ink, muted, grid = S.get("bg", "#FFFFFF"), S.get("ink", "#141414"), S.get("muted", "#5A554B"), S.get("grid", "#D5CDBD")
C = S.get("cols", ["#E8B83A", "#2E8F6C", "#1F2F63", "#3A6FC4", "#B5CBE6"])   # prizes gold, good causes green, tax navy, operator blue, shops light blue
F = S.get("fonts", {"title": ["DM Serif Display", 400], "body": ["Lora", 500], "num": ["Lora", 700]}); FT, FB, FN = F["title"], F["body"], F["num"]
def lum(h): r, g_, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g_ + 0.114 * b
def on(c): return "#FFFFFF" if lum(c) < 150 else "#111111"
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
m = lambda v: f"£{v / 1000:.2f}bn" if v >= 1000 else f"£{v:.0f}m"
R(0, 0, W, H, bg); left, right = B, W - B; form = S["form"]; rad = min(S.get("radius", 0), 6); it = S.get("italic_sub", False)
title = S.get("title", ["Where each £1 of lottery money goes"]); sub = S.get("sub", "National Lottery ticket sales, April 2025 to March 2026")
take = S.get("take", "For every £1 spent on tickets, 55p comes back to players as prizes."); take_on = S.get("take_on", True)
src = S.get("source", "Source: Gambling Commission, November 2026"); logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); cf = S.get("layout") == "chart first"
bot = H - B - S.get("foot_lift", 0)
if logo == "full":
    s_, ftop = te_footer.footer(fv, left, right, bot, src, h=S.get("logo_h", 43), size=16, ink=ink, muted=muted, font=FB[0], italic=it, bleed_right=W)
    rg = S.get("rule_gap", 0)
    if rg and fv == "rule_above":
        import re
        s_ = re.sub(r'(<rect x="[^"]+" y=")([0-9.]+)', lambda q: q.group(1) + f"{float(q.group(2)) - rg:.1f}", s_, count=1); ftop -= rg
    o.append(s_)
else:
    T(left, bot - 4, src, FB, 17, muted, it=it); ftop = bot - 30
    if logo == "text": o.append(te_logo.logo(right, bot - 46, 46, mark=False)); ftop = bot - 56
def block(y, draw=True):
    ctr = S.get("align") == "centre"; n = len(title); bar = S.get("bar"); lx = left; av = right - left
    if bar and bar.startswith("left"): q = te_headbar.SHAPES[bar]; lx = left + q["t"] + q["gap"]; av = right - lx
    ts = min([S.get("tsize", 96)] + [fit(l, FT, 200, av) for l in title])
    if bar and bar.startswith("top"):
        if draw: o.append(te_headbar.svg(bar, left, y, ink=ink))
        y += te_headbar.SHAPES[bar]["t"] + 26
    for i, l in enumerate(title):
        yb = y + 0.74 * ts + i * ts * 1.14
        if draw: T(W / 2 if ctr else lx, yb, l, FT, ts, ink, "middle" if ctr else "start")
    if bar and bar.startswith("left") and draw: o.append(te_headbar.svg(bar, left, y, yb + ts * 0.04, ink=ink))
    y = yb + ts * 0.22
    if sub:
        z = fit(sub, FB, S.get("sub_size", 26), av, it); y += 18 + z * 0.8
        if draw: T(W / 2 if ctr else lx, y, sub, FB, z, muted, "middle" if ctr else "start", it)
        y += 8
    return y
if S.get("nohead"):
    y0 = B
    if sub: T(left, B + 22, sub, FB, fit(sub, FB, 26, right - left, it), muted, it=it); y0 = B + 54
    y1 = ftop - 30
elif cf: bh = block(0, False); ty = ftop - 40 - bh; block(ty); y0, y1, take_on = B, ty - 60, False
else: y0 = block(B) + 34; y1 = ftop - 30
if take_on:
    z = fit(take, FN, 26, right - left); T(left, ftop - 26, take, FN, z, ink); y1 = ftop - 26 - z - 24
x0, x1 = left, right; SEAM = S.get("seam", 2.5)
def arc(cx, cy, r0, r1, a0, a1, col, st=None):
    p = lambda r, a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))); big = 1 if a1 - a0 > 180 else 0
    (a, b), (c, d), (e, f_), (g_, h) = p(r1, a0), p(r1, a1), p(r0, a1), p(r0, a0)
    o.append(f'<path d="M{a:.2f},{b:.2f} A{r1:.2f},{r1:.2f} 0 {big} 1 {c:.2f},{d:.2f} L{e:.2f},{f_:.2f} A{r0:.2f},{r0:.2f} 0 {big} 0 {g_:.2f},{h:.2f} Z" fill="{col}" stroke="{st or bg}" stroke-width="{SEAM}" stroke-linejoin="round"/>')
def ring(cx, cy, R1, a=0.0):
    R0 = R1 * S.get("ring", 0.60); mids = []
    for (n, s_, v, p), c in zip(P, C): a1 = a + v / TOT * 360; arc(cx, cy, R0, R1, a, a1, c); mids.append((a + a1) / 2); a = a1
    z = fit("£7.9bn", FN, 92, R0 * 1.5); T(cx, cy + z * 0.2, "£7.9bn", FN, z, ink, "middle"); z2 = fit("spent on tickets", FB, 26, R0 * 1.42, it); T(cx, cy + z * 0.2 + z2 * 1.5, "spent on tickets", FB, z2, muted, "middle", it)
    return mids
def rowlist(lx, rx, ytop, pitch, fs, amt=True, sq=True, rule=True):
    """rank rows: colour square, bold name + small explanation, pence, amount (stackamt: the amount sits under the pence)"""
    if S.get("stackamt"):
        av = rx - lx - fs * 1.3 - max(tw("55p", FN, fs * 1.35), tw("£4.38bn", FB, fs * 0.72, it)) - 18; f2 = min(fs, fit("The operator, Allwyn", FN, fs, av)); s2 = min(fs * 0.72, fit(P[1][1], FB, fs * 0.72, av, it))
        for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
            y = ytop + (i + 0.5) * pitch - fs * 0.10; R(lx, y - f2 * 0.8, f2 * 0.9, f2 * 0.9, c, rad and 3); tx = lx + f2 * 0.9 + 14
            T(tx, y, n, FN, f2); T(tx, y + fs * 1.06, s_, FB, s2, muted, it=it); T(rx, y, f"{p}p", FN, fs * 1.35, anchor="end"); T(rx, y + fs * 1.06, m(v), FB, fs * 0.72, muted, "end", it)
            if rule and i < N - 1: L(lx, ytop + (i + 1) * pitch, rx, ytop + (i + 1) * pitch, grid, 1.4)
        return
    fs = min(fs, fit("The operator, Allwyn", FN, fs, rx - lx - fs * 1.3 - tw("55p", FN, fs * 1.25) - (tw("£4.38bn", FB, fs * 0.86) + 26 if amt else 0) - 16)); s2 = min(fs * 0.74, fit(P[1][1], FB, fs * 0.74, rx - lx - fs * 1.3 - tw("55p", FN, fs * 1.25) - (tw("£4.38bn", FB, fs * 0.86) + 26 if amt else 0) - 12, it))
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
        yc = ytop + (i + 0.5) * pitch; y = yc - fs * 0.12
        if sq: R(lx, y - fs * 0.8, fs * 0.9, fs * 0.9, c, rad and 3)
        tx = lx + (fs * 0.9 + 14 if sq else 0); T(tx, y, n, FN, fs); T(tx, y + s2 * 1.4, s_, FB, s2, muted, it=it)
        ya = yc + fs * 0.36
        if amt: T(rx, ya, m(v), FB, fs * 0.86, muted, "end", it)
        T(rx - (tw("£4.38bn", FB, fs * 0.86) + 24 if amt else 0), ya, f"{p}p", FN, fs * 1.25, anchor="end")
        if rule and i < N - 1: L(lx, ytop + (i + 1) * pitch, rx, ytop + (i + 1) * pitch, grid, 1.4)
if form == "list":                           # MAIN STYLE: donut left, ranked list right
    R1 = min((y1 - y0) / 2 - 8, (x1 - x0) * S.get("rk", 0.215)); cx, cy = x0 + R1 + 2, (y0 + y1) / 2; ring(cx, cy, R1)
    pt = min(S.get("pitch", 118), (y1 - y0) / N); rowlist(cx + R1 + 42, x1, cy - pt * N / 2, pt, S.get("fs", 28))
elif form == "over":                         # ring on top, list below
    pt = S.get("pitch", 84); lh = pt * N; R1 = min((y1 - y0 - lh - 26) / 2, 360); ring(W / 2, y0 + R1, R1); rowlist(x0, x1, y1 - lh, pt, S.get("fs", 32))
elif form == "overline":                     # big ring on top, list below with one line per row (user, 21 Dec)
    pt = S.get("pitch", 57); lh = pt * N; fs = S.get("fs", 31); R1 = min((y1 - y0 - lh - S.get("mid", 34)) / 2, (x1 - x0) / 2); ring(W / 2, y0 + R1, R1); ly = y1 - lh; wa = tw("£4.38bn", FB, fs * 0.8, it) + 26
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
        y = ly + i * pt + pt * 0.66; R(x0, y - fs * 0.8, fs * 0.9, fs * 0.9, c, rad and 3); tx = x0 + fs * 0.9 + 14; T(tx, y, n, FN, fs); q = tx + tw(n, FN, fs) + 16; pe = x1 - wa; T(q, y, s_, FB, fit(s_, FB, fs * 0.74, pe - tw("55p", FN, fs * 1.2) - 16 - q, it), muted, it=it)
        T(pe, y, f"{p}p", FN, fs * 1.2, anchor="end"); T(x1, y, m(v), FB, fs * 0.8, muted, "end", it)
        if i < N - 1: L(x0, ly + (i + 1) * pt, x1, ly + (i + 1) * pt, grid, 1.4)
elif form == "donut":                        # labels outside
    WL = S.get("label_w", 215); R1 = min((y1 - y0) / 2 - 24, (x1 - x0) / 2 - 46 - WL); cx, cy = W / 2, (y0 + y1) / 2 + S.get("dy", 0); mids = ring(cx, cy, R1, S.get("rot", 30)); sides = {1: [], -1: []}; lab = S.get("lab", 96)
    for (n, s_, v, p), a in zip(P, mids):
        a %= 360; t = math.radians(a); k = 1 if a < 180 else -1; sides[k].append([cy - (R1 + 26) * math.cos(t), n, p, v, cx + (R1 + 5) * math.sin(t), cy - (R1 + 5) * math.cos(t)])
    for k, q in sides.items():
        q.sort(key=lambda r: r[0])
        for i in range(1, len(q)): q[i][0] = max(q[i][0], q[i - 1][0] + lab)
        ov = q[-1][0] - (y1 - 60) if q else 0
        if ov > 0:
            q[-1][0] -= ov
            for i in range(len(q) - 2, -1, -1): q[i][0] = min(q[i][0], q[i + 1][0] - lab)
        for ly, n, p, v, ex, ey in q:
            lx = cx + k * (R1 + 34); o.append(f'<polyline points="{ex:.1f},{ey:.1f} {lx - k * 12:.1f},{ly:.1f} {lx:.1f},{ly:.1f}" fill="none" stroke="{muted}" stroke-width="1.6"/>')
            an = "start" if k > 0 else "end"; av = (x1 - lx - 10) if k > 0 else (lx - 10 - x0); nm = "Allwyn, operator" if "Allwyn" in n else n
            T(lx + k * 9, ly + 10, f"{p}p", FN, 40, anchor=an); T(lx + k * 9, ly + 38, nm, FN, fit(nm, FN, 24, av), anchor=an); T(lx + k * 9, ly + 62, m(v), FB, 20, muted, an, it)
elif form == "bars":
    lw = S.get("lw", 300); pitch = (y1 - y0) / N; bh = pitch * S.get("bk", 0.6); mw = x1 - x0 - lw - 120
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
        y = y0 + i * pitch + (pitch - bh) / 2; T(x0, y + bh / 2 - 2, n, FN, fit(n, FN, 28, lw - 16)); T(x0, y + bh / 2 + 24, m(v) if S.get("amt_lab") else s_, FB, fit(m(v) if S.get("amt_lab") else s_, FB, 20, lw - 16, it), muted, it=it)
        w = mw * v / P[0][2]; R(x0 + lw, y, w, bh, c, rad); T(x0 + lw + w + 14, y + bh / 2 + 15, f"{p}p", FN, 42)
    L(x0 + lw, y0, x0 + lw, y1, ink, 2.6)
elif form == "stack":                        # one column = £1
    bw = S.get("bw", 330); y = y0; k = (y1 - y0) / TOT; pos = []; gap = S.get("gap", 92)
    for (n, s_, v, p), c in zip(P, C): R(x0, y, bw, v * k, c); L(x0, y, x0 + bw, y, bg, 2.5 if y > y0 else 0); pos.append(y + v * k / 2); y += v * k
    ly = pos[:]; ly[-1] = min(ly[-1], y1 - 34)
    for i in range(N - 2, -1, -1): ly[i] = min(ly[i], ly[i + 1] - gap)
    for i, (n, s_, v, p) in enumerate(P):
        o.append(f'<polyline points="{x0 + bw + 6:.1f},{pos[i]:.1f} {x0 + bw + 40:.1f},{ly[i]:.1f} {x0 + bw + 58:.1f},{ly[i]:.1f}" fill="none" stroke="{muted}" stroke-width="1.6"/>'); lx = x0 + bw + 70; pw = 118; z = 52 if i < 2 else 42
        T(lx, ly[i] + z * 0.34, f"{p}p", FN, z); T(lx + pw, ly[i] - 3, n, FN, fit(n, FN, 29, x1 - lx - pw)); t = s_ if S.get("why") else m(v); T(lx + pw, ly[i] + 25, t, FB, fit(t, FB, 21, x1 - lx - pw, it), muted, it=it)
elif form == "rows":                         # rows of little tickets, one ticket = 1p
    lw = S.get("lw", 0); per = S.get("per", 20); rows_ = [math.ceil(p / per) for *_, p in P]; hd = S.get("hd", 46); gp = S.get("gp", 20); cw = (x1 - x0) / per; ch = min((y1 - y0 - N * hd - (N - 1) * gp) / sum(rows_), cw * 0.72); used = N * hd + (N - 1) * gp + ch * sum(rows_); y = y0 + (y1 - y0 - used) / 2; tot_ = 0
    for (n, s_, v, p), c, rw in zip(P, C, rows_):
        t = f"{p}p"; T(x0, y + 30, t, FN, 38); T(x0 + tw(t, FN, 38) + 14, y + 30, n, FN, 28); q = x0 + tw(t, FN, 38) + 14 + tw(n, FN, 28) + 14; T(q, y + 30, s_ + " · " + m(v), FB, fit(s_ + " · " + m(v), FB, 21, x1 - q, it), muted, it=it); y += hd
        for j in range(p):
            X, Y = x0 + (j % per) * cw + 3, y + (j // per) * ch + 3; w_, h_ = cw - 6, ch - 6; r_ = h_ * 0.17; tot_ += 1
            o.append(f'<path d="M{X:.1f},{Y:.1f} h{w_:.1f} v{h_/2-r_:.1f} a{r_:.1f},{r_:.1f} 0 0 0 0,{2*r_:.1f} v{h_/2-r_:.1f} h{-w_:.1f} v{-(h_/2-r_):.1f} a{r_:.1f},{r_:.1f} 0 0 0 0,{-2*r_:.1f} Z" fill="{c}"/>')
        y += rw * ch + gp
    assert tot_ == 100
elif form == "bands":                        # a £1 coin cut into level bands, AREA true
    R1 = min((y1 - y0) / 2 - 2, (x1 - x0) * S.get("rk", 0.27)); cx, cy = x0 + R1 + 2, (y0 + y1) / 2
    seg = lambda h: (math.acos(1 - h) - (1 - h) * math.sqrt(max(0, 2 * h - h * h))) / math.pi      # share of the circle above depth h (0..2, radius 1)
    def depth(s_):
        a, b = 0.0, 2.0
        for _ in range(60): c_ = (a + b) / 2; a, b = (c_, b) if seg(c_) < s_ else (a, c_)
        return (a + b) / 2
    cum = 0; hs = [0.0]
    for *_, v, p in P: cum += v; hs.append(2.0 if cum >= TOT - 0.01 else depth(cum / TOT))
    print("band areas %", [round((seg(b) - seg(a)) * 100, 2) for a, b in zip(hs, hs[1:])]); o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R1:.1f}" fill="{C[0]}"/>'); pos = []
    for i in range(N):
        ya, yb = cy - R1 + hs[i] * R1, cy - R1 + hs[i + 1] * R1; wa, wb = math.sqrt(max(0, R1 ** 2 - (ya - cy) ** 2)), math.sqrt(max(0, R1 ** 2 - (yb - cy) ** 2)); pos.append((ya + yb) / 2)
        big = 1 if False else 0
        def side(y_a, y_b, w_a, w_b, s_): return f"A{R1:.2f},{R1:.2f} 0 {1 if (i == 0 and y_b > cy) else 0} {s_} "
        if i == 0: dp = f"M{cx - wb:.2f},{yb:.2f} A{R1:.2f},{R1:.2f} 0 {1 if yb > cy else 0} 1 {cx + wb:.2f},{yb:.2f} Z"
        else: dp = f"M{cx - wa:.2f},{ya:.2f} L{cx + wa:.2f},{ya:.2f} A{R1:.2f},{R1:.2f} 0 0 1 {cx + wb:.2f},{yb:.2f} L{cx - wb:.2f},{yb:.2f} A{R1:.2f},{R1:.2f} 0 0 1 {cx - wa:.2f},{ya:.2f} Z"
        o.append(f'<path d="{dp}" fill="{C[i]}" stroke="{bg}" stroke-width="2.5"/>')
    gap = S.get("gap", 92); ly = pos[:]; ly[-1] = min(max(ly[-1], ly[-2]), y1 - 34)
    for i in range(N - 2, -1, -1): ly[i] = min(ly[i], ly[i + 1] - gap)
    lx = cx + R1 + 74
    for i, (n, s_, v, p) in enumerate(P):
        e = cx + math.sqrt(max(0, R1 ** 2 - (pos[i] - cy) ** 2)); o.append(f'<polyline points="{e + 5:.1f},{pos[i]:.1f} {cx + R1 + 12:.1f},{pos[i]:.1f} {lx - 24:.1f},{ly[i]:.1f} {lx - 10:.1f},{ly[i]:.1f}" fill="none" stroke="{muted}" stroke-width="1.6"/>')
        z = 50 if i < 2 else 40; pw = 112; T(lx, ly[i] + z * 0.34, f"{p}p", FN, z); T(lx + pw, ly[i] - 3, n, FN, fit(n, FN, 27, x1 - lx - pw)); t = m(v) if not S.get("why") else s_; T(lx + pw, ly[i] + 24, t, FB, fit(t, FB, 20, x1 - lx - pw, it), muted, it=it)
elif form == "fork":                         # bar 1: back to players vs the rest; bar 2 opens the rest on a bigger scale
    bw = (x1 - x0) * 0.30; gx = (x1 - x0) * 0.16; h = y1 - y0 - 40; ya = y0 + 40; k = h / TOT; hp = P[0][2] * k; X2 = x0 + bw + gx; rest = TOT - P[0][2]; k2 = h / rest
    T(x0, y0 + 14, "Every £1 spent", FN, 25); T(X2, y0 + 14, "The other 45p, enlarged", FN, 25)
    o.append(f'<path d="M{x0 + bw:.1f},{ya + hp:.1f} L{X2:.1f},{ya:.1f} L{X2:.1f},{ya + h:.1f} L{x0 + bw:.1f},{ya + h:.1f} Z" fill="{mix(bg, C[3], .22) if S.get("wedge") is None else S["wedge"]}"/>')
    R(x0, ya, bw, hp - 2, C[0], rad); R(x0, ya + hp + 1, bw, h - hp - 1, S.get("restcol", muted), rad)
    for yy, hh, a, b, c in ((ya, hp, "55p", "back as prizes · £4.38bn", C[0]), (ya + hp, h - hp, "45p", "everything else · £3.56bn", S.get("restcol", muted))): T(x0 + bw / 2, yy + hh / 2 + 14, a, FN, 78, on(c), "middle"); T(x0 + bw / 2, yy + hh / 2 + 50, b, FB, fit(b, FB, 26, bw - 24), on(c), "middle")
    y = ya
    for (n, s_, v, p), c in list(zip(P, C))[1:]:
        hh = v * k2; R(X2, y + 1, bw * 0.55, hh - 2, c, rad); zq = min(44, hh * 0.62); T(X2 + bw * 0.275, y + hh / 2 + zq * 0.31, f"{p}p", FN, zq, on(c), "middle"); lx = X2 + bw * 0.55 + 18; big_ = hh > 60
        if hh > 58: T(lx, y + hh / 2 - 2, n, FN, fit(n, FN, 28, x1 - lx)); hh > 90 and T(lx, y + hh / 2 + 52, m(v), FB, 21, muted); T(lx, y + hh / 2 + 25, s_, FB, fit(s_, FB, 21, x1 - lx), muted)
        else: T(lx, y + hh / 2 + 9, n + " · " + m(v), FN, fit(n + " · " + m(v), FN, 27, x1 - lx))
        y += hh
elif form == "left":                         # what is left of £1 after each slice
    pitch = (x1 - x0) / N; bwid = pitch * 0.84; base = y1 - 86; top = y0 + 52; k = (base - top) / TOT; run = TOT; rp = 100
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
        cx = x0 + (i + 0.5) * pitch; h = run * k; hv = v * k; R(cx - bwid / 2, base - h, bwid, hv, c, rad)
        if h - hv > 1: R(cx - bwid / 2, base - h + hv, bwid, h - hv, S.get("ghost", mix(bg, muted, .16)), 0)
        T(cx, base - h - 13, f"{p}p", FN, 44, anchor="middle"); run -= v; rp -= p
        nm = {"The operator, Allwyn": ["The operator,", "Allwyn"], "Good causes": ["Good", "causes"], "Tax": ["Lottery", "tax"], "Prizes": ["Prizes to", "players"], "Shops": ["Shops'", "commission"]}[n]
        for j, w_ in enumerate(nm): T(cx, base + 32 + j * 28, w_, FN, fit("The operator,", FN, 25, pitch - 8), anchor="middle")
        if rp >= 20: T(cx, base - (h - hv) / 2 + 9, f"{rp}p left", FB, 24, muted, "middle")
    R(x0, base - 1.5, x1 - x0, 3, ink)
elif form == "strip":                        # one long ticket cut into five
    hh = min(S.get("sh", 300), y1 - y0 - 230); y = y0 + (y1 - y0 - hh - 215) / 2; k = (x1 - x0) / TOT; X = x0; pos = []
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
        w = v * k; R(X, y, w, hh, c)
        if i: L(X, y, X, y + hh, bg, 4, "9 9")
        if w > 60: T(X + w / 2, y + hh / 2 + min(96, w * 0.42) * 0.35, f"{p}p", FN, min(96, w * 0.42), on(c), "middle")
        pos.append(X + w / 2); X += w
    for i in range(1, 0, -1): pass
    r_ = hh * 0.09
    for X_ in (x0, x1): o.append(f'<circle cx="{X_:.1f}" cy="{y + hh / 2:.1f}" r="{r_:.1f}" fill="{bg}"/>')
    cw = (x1 - x0) / 5; yl = y + hh + 62; cxs = [x0 + cw * (i + 0.5) for i in range(N)]
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
        o.append(f'<polyline points="{pos[i]:.1f},{y + hh + 6:.1f} {pos[i]:.1f},{y + hh + 18:.1f} {cxs[i]:.1f},{yl - 26:.1f} {cxs[i]:.1f},{yl - 14:.1f}" fill="none" stroke="{muted}" stroke-width="1.6"/>'); T(cxs[i], yl + 24, f"{p}p", FN, 46, anchor="middle")
        nm = {"The operator, Allwyn": ["Operator", "(Allwyn)"], "Good causes": ["Good", "causes"], "Tax": ["Lottery", "tax"], "Prizes": ["Prizes to", "players"], "Shops": ["Shops'", "commission"]}[n]
        for j, w_ in enumerate(nm): T(cxs[i], yl + 58 + j * 27, w_, FN, fit("commission", FN, 25, cw - 10), anchor="middle")
        T(cxs[i], yl + 118, m(v), FB, 21, muted, "middle", it)
elif form == "minis":                        # five small rings, each part on its own (2 + 3)
    rows_ = [[0, 1], [2, 3, 4]] if not S.get("wide") else [[0, 1, 2, 3, 4]]; rh = (y1 - y0) / len(rows_)
    for r, q in enumerate(rows_):
        cw = (x1 - x0) / len(q); R1 = min((rh - 104) / 2, (x1 - x0) / 3 / 2 - 12)
        for j, i in enumerate(q):
            n, s_, v, p = P[i]; cx, cy = x0 + (j + 0.5) * cw, y0 + r * rh + R1 + 4; sh = v / TOT * 360; SEAM = 0; arc(cx, cy, R1 * 0.68, R1, 0, 180, S.get("ghost", mix(bg, muted, .18))); arc(cx, cy, R1 * 0.68, R1, 180, 359.99, S.get("ghost", mix(bg, muted, .18))); arc(cx, cy, R1 * 0.68, R1, 0, sh, C[i])
            T(cx, cy + R1 * 0.17, f"{p}p", FN, R1 * 0.5, anchor="middle"); T(cx, cy + R1 + 40, n, FN, fit(n, FN, 28, cw - 12), anchor="middle"); T(cx, cy + R1 + 68, s_, FB, fit(s_, FB, 20, cw - 14, it), muted, "middle", it)
elif form == "squares":                      # one square = £1 of sales; nested corner squares, areas true to the money
    sd = min(y1 - y0 - 8, (x1 - x0) * 0.56); yb = y0 + (y1 - y0 - sd) / 2 + sd; lx = x0 + sd + 60; k = sd / math.sqrt(P[0][2])
    pos = []
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)): q = math.sqrt(v) * k; R(x0, yb - q, q, q, c); pos.append((x0 + q, yb - q)); L(x0, yb - q, x0 + q, yb - q, bg, 2.5 if i else 0); L(x0 + q, yb - q, x0 + q, yb, bg, 2.5 if i else 0)
    for i, (n, s_, v, p) in enumerate(P):
        X, Y = pos[i]; nxt = pos[i + 1][1] if i < N - 1 else yb; ty = (Y + nxt) / 2 if i < N - 1 else yb - math.sqrt(v) * k / 2; zz = min(58, (nxt - Y) * 0.6); T(x0 + 14, ty + zz * 0.35, f"{p}p", FN, zz, on(C[i])); o.append(f'<polyline points="{X + 5:.1f},{ty:.1f} {lx - 14:.1f},{ty:.1f}" fill="none" stroke="{muted}" stroke-width="1.4"/>')
        T(lx, ty + (1 if nxt - Y > 60 else 9), n, FN, fit(n, FN, 28, x1 - lx))
        if nxt - Y > 60: T(lx, ty + 28, s_, FB, fit(s_, FB, 20, x1 - lx, it), muted, it=it)
elif form == "ledger":                       # a ticket: perforated card listing where the pound goes
    pp = S.get("paper", "#FFFFFF"); R(x0, y0, x1 - x0, y1 - y0, pp, 10); r_ = 15; q = y0 + 34
    while q < y1 - 20:
        for X in (x0, x1): o.append(f'<circle cx="{X}" cy="{q:.1f}" r="{r_}" fill="{bg}"/>')
        q += 46
    a, e = x0 + 54, x1 - 54; T(a, y0 + 66, "Every £1 spent on tickets", FN, 34); T(e, y0 + 66, "100p", FN, 40, anchor="end"); L(a, y0 + 92, e, y0 + 92, ink, 2.6); pt = (y1 - y0 - 92 - 96) / N; bx = a
    for i, ((n, s_, v, p), c) in enumerate(zip(P, C)):
        y = y0 + 92 + i * pt; T(a, y + pt * 0.42, n, FN, 36); T(a, y + pt * 0.42 + 31, s_ + " · " + m(v), FB, fit(s_ + " · " + m(v), FB, 23, e - a - 130, it), muted, it=it); T(e, y + pt * 0.5, f"{p}p", FN, 60, anchor="end"); R(a, y + pt * 0.72, (e - a) * v / P[0][2], pt * 0.13, c)
    L(a, y1 - 88, e, y1 - 88, ink, 2.6); T(a, y1 - 36, "Total ticket sales, 12 months", FN, 28); T(e, y1 - 36, "£7.93bn", FN, 36, anchor="end")
else: raise SystemExit("unknown form " + form)
open(sys.argv[2], "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
print("ok", form, "deg per £m:", round(360 / TOT, 6))
