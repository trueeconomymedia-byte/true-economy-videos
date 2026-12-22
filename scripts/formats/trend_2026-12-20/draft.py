#!/usr/bin/env python3
"""20 Dec 2026 trend post: GTA VI first-day sales vs the four highest-grossing films. draft.py SPEC.json OUT.svg
forms: cols | ghost | hbars | table | circles | squares | units | behind | nested ; numbers come from post.json only."""
import sys, json, math, subprocess, html, os
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo, te_headbar
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "post.json")))["rows"]
for r in P:
    if "bom" in r: assert round(r["bom"] / 1e9, 2) == r["v"] and abs(r["bom"] / r["numbers"] - 1) < 0.01
assert [r["v"] for r in P] == sorted([r["v"] for r in P], reverse=True)
TWO = {"GTA VI": ["GTA VI"], "Avengers: Endgame": ["Avengers:", "Endgame"], "Avatar": ["Avatar"], "Spider-Man: Brand New Day": ["Spider-Man:", "Brand New Day"],
       "Avatar: The Way of Water": ["Avatar: The", "Way of Water"], "GTA V": ["GTA V"]}
WHEN = ["first day", "since 2019", "since 2009", "since July", "since 2022", "first day, 2013"]
LONG = ["first day on sale", "in cinemas since 2019", "in cinemas since 2009", "in cinemas since July", "in cinemas since 2022", "first day on sale, 2013"]
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FBF9F0"), S.get("ink", "#111111"), S.get("muted", "#5A554B"), S.get("grid", "#D5CDBD")
G1, G2, FI = S.get("game", "#9C4A8C"), S.get("game2", "#E8C3E0"), S.get("film", "#B5CBE6")
COL = [G1, FI, FI, FI, FI, G2]
F = S.get("fonts", {"title": ["Gloock", 400], "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]})
FT, FB, FN = F["title"], F["body"], F["num"]
def lum(h): r, g, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g + 0.114 * b
def on(c): return "#FFFFFF" if lum(c) < 150 else "#111111"
_fc = {}
def fpath(fam, wt, it=False):
    k = (fam, wt, it)
    if k not in _fc: _fc[k] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(wt, 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
    return _fc[k]
def tw(t, f, size, it=False):
    ft = ImageFont.truetype(fpath(f[0], f[1], it), 200)
    try: ft.set_variation_by_axes([f[1] if a["name"] in (b"Weight", "Weight") else a["default"] for a in ft.get_variation_axes()])
    except Exception: pass
    return ft.getlength(t) * size / 200
def fit(t, f, size, maxw, it=False): return min(size, size * 0.98 * maxw / max(tw(t, f, size, it), 1))
o = []
def T(x, y, t, f, size, fill=None, anchor="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{size:.1f}" fill="{fill or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, fill, r=0, stroke=None): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" fill="{fill}" rx="{r}"' + (f' stroke="{stroke}" stroke-width="2" stroke-dasharray="3 7"' if stroke else "") + '/>')
def L(x1, y1, x2, y2, col, sw=2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}" stroke-linecap="round"' if dash else "") + "/>")
def C(x, y, r, fill, stroke=None): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="3"' if stroke else "") + '/>')
R(0, 0, W, H, bg)
left, right = B, W - B; form = S["form"]; rad = S.get("radius", 0); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["GTA VI made more in a day than", "any film has made in cinemas"])
sub = S.get("sub", "Worldwide sales in US dollars, not adjusted for inflation")
take = S.get("take", "Games show first-day sales. Films show every cinema ticket so far."); take_on = S.get("take_on", True)
src = S.get("source", "Source: Take-Two (company estimates) · Box Office Mojo, 19 December 2026")
logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); it_sub = S.get("italic_sub", False)
if logo == "full":
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 46), size=16, ink=ink, muted=muted, font=FB[0], bleed_right=W); o.append(svg_)
else:
    T(left, H - B - 4, src, FB, fit(src, FB, 17, right - left - (160 if logo == "text" else 0)), muted); ftop = H - B - 30
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, draw=True):
    ctr = S.get("align") == "centre"; n = len(title); bar = S.get("bar"); lx = left; avail = right - left
    if bar and bar.startswith("left"): s = te_headbar.SHAPES[bar]; lx = left + s["t"] + s["gap"]; avail = right - lx
    ts = min([S.get("tsize", 62)] + [fit(l, FT, 200, avail) for l in title]); y0_ = y
    if bar and bar.startswith("top"):
        if draw: o.append(te_headbar.svg(bar, left, y, ink=ink))
        y += te_headbar.SHAPES[bar]["t"] + 26
    cap = 0.72 * ts
    for i, l in enumerate(title):
        yb = y + cap + i * ts * 1.16
        if draw: T(W / 2 if ctr else lx, yb, l, FT, ts, ink, "middle" if ctr else "start")
    if bar and bar.startswith("left") and draw: o.append(te_headbar.svg(bar, left, y, yb + ts * 0.04, ink=ink))
    y = yb + ts * 0.2
    if sub:
        z = fit(sub, FB, S.get("sub_size", 27), avail, it_sub); y += 18 + z * 0.8
        if draw: T(W / 2 if ctr else lx, y, sub, FB, z, muted, "middle" if ctr else "start", it_sub)
        y += 8
    return y
if S.get("nohead"):
    y0 = B; y1 = ftop - 30
    if sub: T(left, B + 22, sub, FB, fit(sub, FB, 27, right - left), muted); y0 = B + 52
elif chart_first: bh = block(0, False); ty = ftop - 40 - bh; block(ty); y0, y1, take_on = B, ty - 60, False
else: y0 = block(B) + 34; y1 = ftop - 30
if take_on:
    z = fit(take, FN, 26, right - left); T(left, ftop - 26, take, FN, z, ink); y1 = ftop - 26 - z - 30
x0, x1 = left, right; VM = 3.79; GAME = "Biggest game launch"
small = H < 1000
def names(cx, y, i, maxw, size=23, when=True):
    ls = TWO[P[i]["name"]]
    for j, l in enumerate(ls): T(cx, y + j * size * 1.18, l, FN, fit(l, FN, size, maxw), ink, "middle")
    if when: T(cx, y + 2 * size * 1.18 + 2 if S.get("align_when", form in ("cols", "ghost")) else y + len(ls) * size * 1.18, WHEN[i], FB, fit(WHEN[i], FB, size * 0.9, maxw), muted, "middle")
if form in ("cols", "ghost"):
    ns = S.get("name_size", 23); base = y1 - ns * 4.0; top = y0 + 46; Y = lambda v: base - (base - top) * v / VM
    g = S.get("gapgame", 0); pitch = (x1 - x0) / 6; bw = pitch * S.get("bw", 0.8); vs = S.get("val_size", 34)
    for i, r in enumerate(P):
        cx = x0 + bw / 2 + i * (x1 - x0 - bw) / 5; v = r["v"]; lab = r["label"] if i < 5 else ("over $0.8bn" if S.get("over1") else "$0.8bn+")
        if form == "ghost": R(cx - bw / 2 + 1, top, bw - 2, base - top, "none", rad, muted) if i else None
        R(cx - bw / 2, Y(v), bw, base - Y(v), COL[i], rad)
        T(cx, Y(v) - 13, lab, FN, fit(lab, FN, vs * (1.15 if i == 0 else 1), bw * (0.86 if form == "ghost" and i else 1 if i in (0, 5) else 1.12)), ink, "middle")
        if i == 0 and S.get("inbar", True):
            for q, w_ in enumerate(("in one", "day")): T(cx, Y(v) + bw * 0.36 + q * bw * 0.27, w_, FN, bw * 0.245, on(COL[0]), "middle")
        if form == "ghost" and i: T(cx, base - 16, f"{v / VM * 100:.0f}%" + ("+" if i == 5 else ""), FN, 26, on(COL[i]), "middle")
        names(cx, base + ns * 1.4, i, bw + (0 if i in (0, 5) else min(26, (x1 - x0 - bw) / 5 - bw - 8)), ns)
    if form == "cols":
        xa = x0 + bw + 14; L(xa, top, x1, top, G1, 3, "1 9")
        mid = x0 + bw / 2 + 2.5 * (x1 - x0 - bw) / 5; zs = S.get("note_size", 25); gp = Y(P[1]["v"]) - 13 - vs - top
        if S.get("note", True): T(mid, top + gp * 0.5 - 2, "The four highest-grossing films ever", FN, zs, ink, "middle"); T(mid, top + gp * 0.5 + zs * 1.15, "each one's whole time in cinemas", FB, zs * 0.92, muted, "middle")
    R(x0, base - 1.5, x1 - x0, 3, ink)
elif form == "hbars":
    pitch = (y1 - y0) / 6; inline = S.get("labels_above", False); lw = 0 if inline else S.get("lw", 270); mw = x1 - x0 - lw - tw("$3.79bn", FN, 32) - 16
    for i, r in enumerate(P):
        yt = y0 + i * pitch; lab = r["label"] if i < 5 else "over $0.8bn"
        if inline:
            T(x0, yt + 26, r["name"], FN, 26, ink); T(x0 + tw(r["name"], FN, 26) + 14, yt + 26, LONG[i], FB, 22, muted); by, bh = yt + 40, pitch - 40 - S.get("gap", 22)
        else:
            by, bh = yt + pitch * 0.15, pitch * 0.7; ls = TWO[r["name"]]; n = len(ls) + 1; q = 24 if pitch < 105 else 28; yy = by + bh / 2 - (n - 1) * q / 2 + 7
            for j, l in enumerate(ls): T(x0, yy + j * q, l, FN, fit(l, FN, 25 if q > 24 else 22, lw - 16), ink)
            T(x0, yy + len(ls) * q, WHEN[i], FB, 21 if q > 24 else 19, muted)
        w = mw * r["v"] / VM; R(x0 + lw, by, w, bh, COL[i], rad); T(x0 + lw + w + 14, by + bh / 2 + 11, lab, FN, 32, ink)
elif form == "table":
    hy = y0 + 18; cols_ = [x0 + 12, x0 + 400, x0 + 640]; pitch = (y1 - hy - 14) / 6; mw = x1 - cols_[2] - 130
    for t_, x_ in zip(("Title", "Counted over", "Sales"), cols_): T(x_, hy, t_, FB, 20, muted)
    L(x0, hy + 14, x1, hy + 14, ink, 2)
    cnt = ["its first day", "7 years", "17 years", "under 5 months", "4 years", "its first day"]
    for i, r in enumerate(P):
        yt = hy + 14 + i * pitch; cy = yt + pitch / 2
        if i: L(x0, yt, x1, yt, grid, 1.5)
        ls = TWO[r["name"]]
        for j, l in enumerate(ls): T(cols_[0], cy + 9 - (len(ls) - 1) * 15 + j * 30, l, FN, 27, ink)
        T(cols_[1], cy + 8, cnt[i], FB, 25, ink if i in (0, 5) else muted)
        w = mw * r["v"] / VM; R(cols_[2], cy - pitch * 0.2, w, pitch * 0.4, COL[i], rad); T(cols_[2] + w + 10, cy + 9, r["label"] if i < 5 else "$0.8bn+", FN, 27, ink)
    L(x0, y1, x1, y1, ink, 2)
elif form in ("circles", "squares"):              # area carries the value: side / radius by square root
    sq = form == "squares"; rows = S.get("rows", [[0, 1, 2], [3, 4, 5]]); gx = S.get("gx", 30); lh = 112
    k = min(min((x1 - x0 - gx * (len(r) - 1)) / sum(math.sqrt(P[i]["v"]) for i in r) for r in rows), (y1 - y0 - lh * len(rows)) / sum(max(math.sqrt(P[i]["v"]) for i in r) for r in rows))
    tot = sum(max(math.sqrt(P[i]["v"]) for i in r) * k + lh for r in rows); yy = y0 + (y1 - y0 - tot) / 2
    for r in rows:
        ds = [math.sqrt(P[i]["v"]) * k for i in r]; m = max(ds); sp = (x1 - x0 - sum(ds)) / (len(r) - 1); xx = x0
        sp = min(sp, 90); xx = x0 + (x1 - x0 - sum(ds) - sp * (len(r) - 1)) / 2
        for i, d in zip(r, ds):
            cx = xx + d / 2; (R(xx, yy + m - d, d, d, COL[i], rad) if sq else C(cx, yy + m - d / 2, d / 2, COL[i]))
            lab = P[i]["label"] if i < 5 else "$0.8bn+"; T(cx, yy + m - d / 2 + 13, lab, FN, fit(lab, FN, 46 if i == 0 else 38, d * 0.84), on(COL[i]), "middle")
            names(cx, yy + m + 30, i, max(d + sp - 8, 120), 23); xx += d + sp
        yy += m + lh
elif form == "units":                              # 1 square = $10 million, counts exact to the nearest $10m
    n = [round(r["v"] * 100) for r in P]; assert n == [379, 294, 292, 254, 233, 80]; hd = 46; tot = y1 - y0; per = S.get("per", 60)
    cell = (x1 - x0) / per; rows_ = [math.ceil(v / per) for v in n]; gp = (tot - sum(rows_) * cell - 6 * hd) / 6
    if gp < 8: cell = (tot - 6 * hd - 6 * 12) / sum(rows_); gp = 12
    yy = y0
    for i, v in enumerate(n):
        T(x0, yy + 28, P[i]["name"], FN, 25, ink); T(x0 + tw(P[i]["name"], FN, 25) + 12, yy + 28, LONG[i], FB, 21, muted); T(x1, yy + 28, P[i]["label"], FN, 28, ink, "end"); yy += hd
        for j in range(v): R(x0 + (j % per) * cell, yy + (j // per) * cell, cell * 0.8, cell * 0.8, COL[i] if i not in (1, 2, 3, 4) else S.get("film_dot", FI))
        yy += rows_[i] * cell + gp
elif form == "behind":                             # how far behind GTA VI's first day each one is
    idx = [1, 2, 3, 4, 5]; gapv = [round(3.79 - P[i]["v"], 2) for i in idx]; assert gapv == [0.85, 0.87, 1.25, 1.46, 2.99]
    lw = S.get("lw", 260); xb = x1; pitch = (y1 - y0 - 80) / 5; mw = x1 - x0 - lw; X = lambda v: x0 + lw + mw * v / VM
    T(X(VM), y0 + 24, "GTA VI's first day: $3.79bn", FN, 28, G1, "end"); L(X(VM) - 2, y0 + 40, X(VM) - 2, y1, G1, 4)
    for j, i in enumerate(idx):
        yt = y0 + 70 + j * pitch; by, bh = yt + pitch * 0.14, pitch * 0.72; ls = TWO[P[i]["name"]]; yy = by + bh / 2 - len(ls) * 14 + 8
        for q, l in enumerate(ls): T(x0, yy + q * 28, l, FN, fit(l, FN, 25, lw - 14), ink)
        T(x0, yy + len(ls) * 28, WHEN[i], FB, 21, muted)
        R(X(0), by, X(P[i]["v"]) - X(0), bh, COL[i], rad); lab = P[i]["label"] if i < 5 else "$0.8bn+"; wv = X(P[i]["v"]) - X(0)
        T(X(0) + 14, by + bh / 2 + 11, lab, FN, fit(lab, FN, 30, wv - 24), on(COL[i]))
        g_ = f"${gapv[j]:.2f}bn less" if i < 5 else "almost $3bn less"; L(X(P[i]["v"]) + 6, by + bh / 2, X(VM) - 8, by + bh / 2, muted, 2, "1 8")
        wl = tw(g_, FB, 22); mx = (X(P[i]["v"]) + X(VM)) / 2; gsp = X(VM) - X(P[i]["v"])
        zz = fit(g_, FB, 23, gsp - 26); T(mx, by + bh / 2 - 12, g_, FB, zz, ink, "middle")
elif form == "nested":                             # squares sharing one corner, area = sales
    sd = min(y1 - y0, (x1 - x0) * S.get("sq_w", 0.62)); oy = y0 + (y1 - y0 + sd) / 2; k = sd / math.sqrt(VM); order = [0, 1, 3, 4, 5]
    shades = S["shades"]
    pos = {i: math.sqrt(P[i]["v"]) * k for i in range(6)}
    for i, c in zip([0, 1, 3, 4, 5], shades): R(x0, oy - pos[i], pos[i], pos[i], c, 0)
    lx = x0 + sd + 34; step = sd / 6
    for i, r in enumerate(P):
        yy = oy - sd + i * step; c = {0: shades[0], 1: shades[1], 2: shades[1], 3: shades[2], 4: shades[3], 5: shades[4]}[i]
        R(lx, yy + 4, 24, 24, c); T(lx + 36, yy + 26, r["label"], FN, 31, ink); nm = r["name"]; T(lx + 36, yy + 54, nm, FN, fit(nm, FN, 22, x1 - lx - 38), ink); T(lx + 36, yy + 80, LONG[i], FB, fit(LONG[i], FB, 20, x1 - lx - 38), muted)
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
