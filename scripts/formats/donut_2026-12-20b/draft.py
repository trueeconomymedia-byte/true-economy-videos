#!/usr/bin/env python3
"""Donut 20 Dec 2026: what a Christmas dinner for four costs (Worldpanel). draft.py SPEC.json OUT.svg
forms: list (main style) | donut | bars | treemap | groups | waterfall | pennies | receipt | stack | change | circles | cols. All numbers from data.json only;
the donut merges parsnips + carrots (10 parts); receipt and change show all 11 items."""
import sys, json, math, subprocess, html, os
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H0, "..", ".."))
from PIL import ImageFont
import te_footer, te_logo, te_headbar
S = json.load(open(sys.argv[1])); DJ = json.load(open(os.path.join(H0, "data.json"))); TOT = DJ["total"]; LN_ = DJ["lines"]
assert sum(v[0] for v in LN_.values()) == TOT and sum(v[1] for v in LN_.values()) == DJ["total_prev"]
G_ = [("TV programmes", ["Watch"]), ("Broadcasting and delivery", ["Content delivery"]), ("Radio and audio", ["Listen"]), ("Overheads and support", ["Audience support", "Corporate overheads"]),
      ("World Service", ["World Service licence fee", "World Service grant"]), ("Earning other income", ["Costs to generate non-licence-fee income"]), ("Collecting the licence fee", ["Licence fee collection"]),
      ("Websites and apps", ["Browse"]), ("S4C, Welsh-language TV", ["S4C"]), ("Everything else", ["Monitoring", "Restructuring", "Pension deficit"])]
P = [(n, sum(LN_[k][0] for k in ks)) for n, ks in G_]; PREV = [sum(LN_[k][1] for k in ks) for _, ks in G_]
assert sum(v for _, v in P) == TOT and [v for _, v in P] == sorted([v for _, v in P], reverse=True)
LONG = max((n for n, _ in P), key=len)
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 72)
bg, ink, muted, grid = S.get("bg", "#FFFFFF"), S.get("ink", "#141414"), S.get("muted", "#5A554B"), S.get("grid", "#D5CDBD")
# turkey, wine, pudding, gravy, four greens (vegetables), stuffing, cranberry
C = S.get("cols", ["#3A6FC4", "#1F2F63", "#2E8F6C", "#E8B83A", "#9C4A8C", "#D94437", "#DD7F2E", "#B5CBE6", "#B5D9CB", "#A3978A"])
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
m = lambda v: f"£{v:,}m"
pc = lambda v: f"{v / TOT * 100:.1f}%"
R(0, 0, W, H, bg); left, right = B, W - B; form = S["form"]; rad = min(S.get("radius", 0), 6); it = S.get("italic_sub", False)
title = S.get("title", ["What the BBC spends its money on"]); sub = S.get("sub", "BBC public services, year to March 2026 · total £4,515m")
take = S.get("take", "TV programmes take the most: 41p of every £1 spent."); take_on = S.get("take_on", True)
src = S.get("source", "Source: BBC Annual Report and Accounts 2025/26"); logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); cf = S.get("layout") == "chart first"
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
x0, x1 = left, right
def arc(cx, cy, r0, r1, a0, a1, col):
    p = lambda r, a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))); big = 1 if a1 - a0 > 180 else 0
    (a, b), (c, d), (e, f_), (g_, h) = p(r1, a0), p(r1, a1), p(r0, a1), p(r0, a0)
    o.append(f'<path d="M{a:.2f},{b:.2f} A{r1:.2f},{r1:.2f} 0 {big} 1 {c:.2f},{d:.2f} L{e:.2f},{f_:.2f} A{r0:.2f},{r0:.2f} 0 {big} 0 {g_:.2f},{h:.2f} Z" fill="{col}" stroke="{bg}" stroke-width="{S.get("seam", 2.5)}" stroke-linejoin="round"/>')
def ring(cx, cy, R1, a=0.0):
    R0 = R1 * S.get("ring", 0.60); mids = []
    for (n, v), c in zip(P, C): a1 = a + v / TOT * 360; arc(cx, cy, R0, R1, a, a1, c); mids.append((a + a1) / 2); a = a1
    z = fit(m(TOT), FN, 80, R0 * 1.62); T(cx, cy + z * 0.2, m(TOT), FN, z, ink, "middle"); T(cx, cy + z * 0.2 + 32, "spent in a year", FB, fit("spent in a year", FB, 21, R0 * 1.4, it), muted, "middle", it)
    return mids
def ledger(lx, ytop, pitch, fs):
    wd = tw("£1,829m", FB, fs - 2) + 18
    for i, ((n, v), c) in enumerate(zip(P, C)):
        y = ytop + i * pitch + pitch * 0.62; R(lx, y - fs * 0.8, fs * 0.9, fs * 0.9, c, rad and 3); T(lx + fs * 0.9 + 12, y, n, FN, fs)
        a, b = (pc(v), m(v)) if not S.get("price_first") else (m(v), pc(v))
        T(x1 - wd, y, a, FN, fs, anchor="end"); T(x1, y, b, FB, fs - 2, muted, "end", it)
        if i < 9: L(lx, ytop + (i + 1) * pitch + 4, x1, ytop + (i + 1) * pitch + 4, grid, 1.2)
if form == "list":
    R1 = min((y1 - y0) / 2 - 8, (x1 - x0) * S.get("rk", 0.205)); cx, cy = x0 + R1 + 2, (y0 + y1) / 2; ring(cx, cy, R1)
    lx = cx + R1 + 40; pitch = min(S.get("pitch", 66), (y1 - y0) / 10); fs = min(24, pitch * 0.42); need = lambda f_: tw(LONG, FN, f_) + f_ * 0.9 + 12 + tw("40.5%", FN, f_) + tw("£1,829m", FB, f_ - 2) + 20 + 18
    while need(fs) > x1 - lx: fs -= 0.5
    ledger(lx, cy - pitch * 5, pitch, fs)
elif form == "over":                         # ring on top, two-column ledger below
    half = S.get("lh", 60); lh = half * 5 + 10; R1 = min((y1 - y0 - lh - 24) / 2, 330); ring(W / 2, y0 + R1, R1); ly = y1 - lh; cw = (x1 - x0 - 44) / 2
    for i, ((n, v), c) in enumerate(zip(P, C)):
        bx = x0 + (i // 5) * (cw + 44); y = ly + (i % 5) * half + half * 0.66; fs = min(24, half * 0.42)
        while tw(LONG, FN, fs) + fs * 2 + 18 + tw("£1,829m", FN, fs) > cw: fs -= 0.5
        R(bx, y - fs * 0.8, fs * 0.9, fs * 0.9, c, rad and 3); T(bx + fs * 0.9 + 12, y, n, FN, fs); T(bx + cw, y, m(v), FN, fs, anchor="end")
        if i % 5 < 4: L(bx, y + half * 0.36, bx + cw, y + half * 0.36, grid, 1.2)
elif form == "donut":                        # labels outside
    WL = S.get("label_w", 205); R1 = min((y1 - y0) / 2 - 24, (x1 - x0) / 2 - 46 - WL); cx, cy = W / 2, (y0 + y1) / 2; mids = ring(cx, cy, R1, S.get("rot", 110)); sides = {1: [], -1: []}; lab = 58
    for (n, v), c, a in zip(P, C, mids):
        a %= 360; t = math.radians(a); s_ = 1 if a < 180 else -1; sides[s_].append([cy - (R1 + 26) * math.cos(t), n, v, cx + (R1 + 5) * math.sin(t), cy - (R1 + 5) * math.cos(t)])
    for s_, q in sides.items():
        q.sort(key=lambda r: r[0])
        for i in range(1, len(q)): q[i][0] = max(q[i][0], q[i - 1][0] + lab)
        over = q[-1][0] - (y1 - 34)
        if over > 0:
            q[-1][0] -= over
            for i in range(len(q) - 2, -1, -1): q[i][0] = min(q[i][0], q[i + 1][0] - lab)
        for ly, n, v, ex, ey in q:
            lx = cx + s_ * (R1 + 34); o.append(f'<polyline points="{ex:.1f},{ey:.1f} {lx - s_ * 12:.1f},{ly:.1f} {lx:.1f},{ly:.1f}" fill="none" stroke="{muted}" stroke-width="1.4"/>')
            an = "start" if s_ > 0 else "end"; av = (x1 - lx - 10) if s_ > 0 else (lx - 10 - x0); T(lx + s_ * 9, ly + 4, m(v), FN, 27, anchor=an); T(lx + s_ * 9, ly + 27, n, FB, fit(n, FB, 21, av), anchor=an)
elif form == "bars":
    lw = S.get("lw", 250); pitch = (y1 - y0) / 10; bh = pitch * 0.62; mw = x1 - x0 - lw - 105; fs = min(25, pitch * 0.4)
    for i, ((n, v), c) in enumerate(zip(P, C)):
        y = y0 + i * pitch + (pitch - bh) / 2; T(x0, y + bh / 2 + fs * 0.35, n, FN, fit(n, FN, fs, lw - 14)); w = mw * v / P[0][1]; R(x0 + lw, y, w, bh, c, rad); T(x0 + lw + w + 12, y + bh / 2 + fs * 0.36, m(v), FN, fs + 1)
    L(x0 + lw, y0, x0 + lw, y1, ink, 2.4)
elif form == "cols":
    pitch = (x1 - x0) / 10; bw = pitch * 0.8; base = y1 - 62; top = y0 + 36
    for i, ((n, v), c) in enumerate(zip(P, C)):
        cx = x0 + (i + 0.5) * pitch; h = (base - top) * v / P[0][1]; R(cx - bw / 2, base - h, bw, h, c, rad); T(cx, base - h - 11, m(v), FN, fit(m(v), FN, 25, pitch * 0.98), anchor="middle")
        ws = {LONG: ["Parsnips,", "carrots"], "Cauliflower": ["Cauli-", "flower"]}.get(n, n.split())
        for j, w_ in enumerate(ws): T(cx, base + 27 + j * 23, w_, FN, fit("Christmas", FN, 20, pitch * 0.97), anchor="middle")
    R(x0, base - 1.5, x1 - x0, 3, ink)
elif form == "treemap":
    def sq(items, x, y, w, h):
        k = w * h / sum(v for v, _ in items); items = [(v * k, p) for v, p in items]; res = []
        wr = lambda row, s: max(max(s * s * v / sum(a for a, _ in row) ** 2, sum(a for a, _ in row) ** 2 / (s * s * v)) for v, _ in row)
        while items:
            s = min(w, h); row = [items.pop(0)]
            while items and wr(row + [items[0]], s) <= wr(row, s): row.append(items.pop(0))
            t = sum(v for v, _ in row)
            if w >= h:
                cw = t / h; yy = y
                for v, p in row: res.append((x, yy, cw, v / cw, p)); yy += v / cw
                x += cw; w -= cw
            else:
                rh = t / w; xx = x
                for v, p in row: res.append((xx, y, v / rh, rh, p)); xx += v / rh
                y += rh; h -= rh
        return res
    for x, y, w, h, i in sq([(v, i) for i, (n, v) in enumerate(P)], x0, y0, x1 - x0, y1 - y0):
        n, v = P[i]; c = C[i]; R(x + 2, y + 2, w - 4, h - 4, c, rad); ls = {LONG: ["Parsnips", "and carrots"]}.get(n, n.split() if i else [n]); zz = 52 if i == 0 else 36 if i == 1 else 27
        zz = fit(m(v), FN, zz, w - 24); T(x + 14, y + 12 + zz * 0.8, m(v), FN, zz, on(c)); z2 = min([zz * 0.62 if i < 2 else 21] + [fit(l, FN, 60, w - 24) for l in ls])
        for j, l in enumerate(ls): T(x + 14, y + 12 + zz * 0.8 + (j + 1) * z2 * 1.18 + 6, l, FN, z2, on(c))
elif form == "pennies":                      # each square = 1p of every £1 spent (largest remainder, adds to 100)
    raw = [v / TOT * 100 for _, v in P]; b = [int(r) for r in raw]
    for i in sorted(range(10), key=lambda i: raw[i] - b[i], reverse=True)[:100 - sum(b)]: b[i] += 1
    assert sum(b) == 100; own = [i for i, n in enumerate(b) for _ in range(n)]; sd = min(y1 - y0, (x1 - x0) * 0.55); cs = sd / 10; yq = y0 + (y1 - y0 - sd) / 2; circ = S.get("round")
    for j in range(100):
        r, c = divmod(j, 10)
        if circ: o.append(f'<circle cx="{x0 + (c + .5) * cs:.1f}" cy="{yq + (r + .5) * cs:.1f}" r="{cs * 0.43:.1f}" fill="{C[own[j]]}"/>')
        else: R(x0 + c * cs + 2, yq + r * cs + 2, cs - 4, cs - 4, C[own[j]], rad)
    lx = x0 + sd + 36; pt = sd / 10; fs = fit(LONG, FN, 24, x1 - lx - 76)
    for i, ((n, v), c) in enumerate(zip(P, C)): y = yq + (i + 0.64) * pt; R(lx, y - 17, 20, 20, c, rad and 3); T(lx + 30, y, n, FN, fs); T(x1, y, f"{b[i]}p", FN, 25, anchor="end")
elif form == "receipt":
    pw = S.get("pw", 760); px = (W - pw) / 2; R(px, y0, pw, y1 - y0, S.get("paper", "#FFFFFF")); L(px, y0, px + pw, y0, ink, 2, "10 8"); L(px, y1, px + pw, y1, ink, 2, "10 8")
    a, e = px + 36, px + pw - 36; pitch = (y1 - y0 - 150) / 11; T(a, y0 + 40, "Item", FB, 20, muted); T(e, y0 + 40, "Price", FB, 20, muted, "end"); L(a, y0 + 54, e, y0 + 54, ink, 1.6)
    for i, (n, q, v, ch) in enumerate(IT):
        y = y0 + 62 + (i + 0.66) * pitch; fs = min(28, pitch * 0.52); T(a, y, n, FN, fs); T(a + tw(n, FN, fs) + 12, y, q, FB, fs * 0.8, muted); T(e, y, m(v), FN, fs, anchor="end")
        ql = a + tw(n, FN, fs) + 24 + tw(q, FB, fs * 0.8); L(ql, y - 5, e - tw(m(v), FN, fs) - 12, y - 5, muted, 1.6, "2 7")
    L(a, y1 - 80, e, y1 - 80, ink, 3); T(a, y1 - 30, "Total for four", FN, 38); T(e, y1 - 30, m(TOT), FN, 46, C[0], "end")
elif form == "stack":                        # one column = the whole bill, height = price
    bw = S.get("bw", 330); y = y0; k = (y1 - y0) / TOT; lab = 34; pos = []
    for (n, v), c in zip(P, C): R(x0, y, bw, v * k, c); L(x0, y, x0 + bw, y, bg, 2); pos.append(y + v * k / 2); y += v * k
    ly = pos[:]; gap = S.get("gap", 46)
    G = lambda i: gap * (1.3 if i == 2 else 1)
    for i in range(1, 10): ly[i] = max(ly[i], ly[i - 1] + G(i))
    if ly[-1] > y1 - 14:
        ly[-1] = y1 - 14
        for i in range(8, -1, -1): ly[i] = min(ly[i], ly[i + 1] - G(i + 1))
    for i, ((n, v), c) in enumerate(zip(P, C)):
        o.append(f'<polyline points="{x0 + bw + 6:.1f},{pos[i]:.1f} {x0 + bw + 40:.1f},{ly[i]:.1f} {x0 + bw + 56:.1f},{ly[i]:.1f}" fill="none" stroke="{muted}" stroke-width="1.6"/>')
        z = 36 if i < 2 else 26; zf = fit(n, FN, z, x1 - x0 - bw - 68 - 130); T(x0 + bw + 68, ly[i] + z * 0.35, n, FN, zf); T(x1, ly[i] + z * 0.35, m(v), FN, z, anchor="end")
elif form == "change":                       # price change on a year earlier, all 11 items
    q = sorted(IT, key=lambda r: -r[3]); pitch = (y1 - y0) / 11; lw = S.get("lw", 245); xm = x0 + lw + 9.4 * ((x1 - x0 - lw - 190) / 16.4) + 80; k = (x1 - x0 - lw - 190) / 16.4; bh = pitch * 0.62
    for i, (n, _, v, ch) in enumerate(q):
        y = y0 + i * pitch + (pitch - bh) / 2; c = S.get("up", "#D94437") if ch > 0 else S.get("down", "#2E8F6C"); w = abs(ch) * k; R(xm if ch > 0 else xm - w, y, w, bh, c, 0)
        T(x0, y + bh / 2 + 9, n, FN, fit(n, FN, 25, lw - 12)); t = f"{ch:+.1f}%".replace("-", "−"); T(xm + w + 10 if ch > 0 else xm - w - 10, y + bh / 2 + 9, t, FN, 25, anchor="start" if ch > 0 else "end")
    L(xm, y0, xm, y1, ink, 2.6)
elif form == "groups":                       # five courses, vegetables and trimmings stacked from their parts
    GR = [("Turkey", [0]), ("Wine", [1]), ("Vegetables", [7, 6, 5, 4]), ("Trimmings", [9, 8, 3]), ("Pudding", [2])]; tot_ = [round(sum(P[i][1] for i in q), 2) for _, q in GR]; assert tot_ == [14.34, 6.71, 5.08, 3.92, 3.53] and round(sum(tot_), 2) == TOT
    pitch = (x1 - x0) / 5; bw = pitch * 0.8; base = y1 - 44; top = y0 + 44; k = (base - top) / 14.34
    for j, ((n, q), t_) in enumerate(zip(GR, tot_)):
        cx = x0 + bw / 2 + j * (x1 - x0 - bw) / 4; y = base
        for i in q[::-1]:
            h = P[i][1] * k; y -= h; R(cx - bw / 2, y + 1, bw, h - 2, C[i], rad)
            if len(q) > 1: nm = {LONG: "Parsnips, carrots"}.get(P[i][0], P[i][0]); z = min(19, h * 0.62); T(cx, y + h / 2 + z * 0.34, nm, FB, fit(nm, FB, z, bw - 10), on(C[i]), "middle")
        T(cx, y - 12, m(t_), FN, 34, anchor="middle"); T(cx, base + 32, n, FN, fit(n, FN, 26, pitch), anchor="middle")
    R(x0, base - 1.5, x1 - x0, 3, ink)
elif form == "waterfall":                    # running total from nothing to the full bill
    pitch = (y1 - y0) / 11; lw = S.get("lw", 250); k = (x1 - x0 - lw - 90) / TOT; run = 0; bh = pitch * 0.66
    for i, (n, v) in enumerate(P):
        y = y0 + i * pitch + (pitch - bh) / 2; T(x0, y + bh / 2 + 9, n, FN, fit(n, FN, 25, lw - 14)); X = x0 + lw + run * k; R(X, y, v * k, bh, C[i], 0); run += v; e = x0 + lw + run * k
        if i == 0: T(X + v * k - 12, y + bh / 2 + 9, m(v), FN, 25, on(C[i]), "end")
        elif e + 84 < x1 + 2: T(e + 10, y + bh / 2 + 9, m(v), FN, 25)
        else: T(X - 10, y + bh / 2 + 9, m(v), FN, 25, anchor="end")
        L(e, y + bh, e, y + pitch, muted, 1.4, "2 4")
    y = y0 + 10 * pitch + (pitch - bh) / 2; T(x0, y + bh / 2 + 9, "Total", FN, 27); R(x0 + lw, y, TOT * k, bh, C[1]); T(x0 + lw + TOT * k - 12, y + bh / 2 + 10, m(TOT), FN, 28, bg, "end"); L(x0 + lw, y0, x0 + lw, y1, ink, 2.4)
elif form == "circles":                      # area carries the price
    rows = [[0, 1], [2, 3, 4, 5], [6, 7, 8, 9]]; lh = 62; gx = 26; d = [math.sqrt(v) for _, v in P]
    k = min((y1 - y0 - 3 * lh) / sum(max(d[i] for i in r) for r in rows), (x1 - x0 - 120) / sum(d[:2])); yy = y0 + max(0, (y1 - y0 - 3 * lh - k * sum(max(d[i] for i in r) for r in rows)) / 2)
    for r in rows:
        mx = max(d[i] for i in r) * k; sl = (x1 - x0) / len(r)
        if len(r) == 2: sl = None; xs = [W / 2 - (d[0] + d[1]) * k / 2 - 40 + d[0] * k / 2, W / 2 + (d[0] + d[1]) * k / 2 + 40 - d[1] * k / 2]
        else: xs = [x0 + (j + 0.5) * sl for j in range(len(r))]
        for cx, i in zip(xs, r):
            rr = d[i] * k / 2; cy = yy + mx - rr; n, v = P[i]; o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{C[i]}"/>'); z = fit(m(v), FN, 64 if i == 0 else 46, rr * 1.72); T(cx, cy + z * 0.34, m(v), FN, z, on(C[i]), "middle")
            T(cx, yy + mx + 29, n, FN, fit(n, FN, 23, (sl or 400) - 8), anchor="middle")
        yy += mx + lh
open(sys.argv[2], "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
print("ok", form, "deg per £:", round(360 / TOT, 4))
