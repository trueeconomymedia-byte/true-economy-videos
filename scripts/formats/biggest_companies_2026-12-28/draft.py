#!/usr/bin/env python3
"""Parametric picture builder, biggest_companies 28 Dec 2026 (world's most valuable brands, Interbrand 2026): A-F looks, R-Z and J-M drafts. draft.py SPEC.json OUT.svg"""
import sys, json, math, subprocess, html, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, HERE)
from PIL import ImageFont
import te_footer, te_logo, te_headbar, te_lib
from data import ROWS as _R, OTHER
ROWS = [(n, v, None) for n, v in _R]
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]; g = S.get
W, H, B = g("W", 1080), g("H", 1350), g("B", 64)
bg, ink, muted, grid = g("bg", "#FBF9F0"), g("ink", "#111111"), g("muted", "#5A554B"), g("grid", "#D5CDBD")
HI, LO, MID = g("hi", "#D94437"), g("lo", "#3A6FC4"), g("mid", "#B5CBE6")
F = g("fonts", {}); FT = F.get("title", ["PT Serif", 700]); FB = F.get("body", ["Libre Franklin", 500]); FN = F.get("num", ["Libre Franklin", 700])
WT = {400: 80, 500: 100, 600: 180, 700: 200}
_c = {}
def fnt(f, it=False):
    k = (f[0], f[1], it)
    if k not in _c:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{f[0]}:weight={WT.get(f[1], 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
        x = ImageFont.truetype(p, 200)
        try: x.set_variation_by_axes([f[1]] if len(x.get_variation_axes()) == 1 else [a["default"] if b"eight" not in a["name"] else f[1] for a in x.get_variation_axes()])
        except Exception: pass
        _c[k] = x
    return _c[k]
def tw(t, f, s, it=False): return fnt(f, it).getlength(t) * s / 200
def fit(t, f, s, mw, it=False): return min(s, s * .985 * mw / max(tw(t, f, s, it), 1))
o = []
def T(x, y, t, f, s, fill=None, a="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{s:.1f}" fill="{fill or ink}" text-anchor="{a}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, c, r=0): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{c}" rx="{r}"/>')
def L(a, b, c, d, col, sw=2, dash=None): o.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def C(x, y, r, c): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}"/>')
def mix(a, b, t): return "#" + "".join("%02X" % round(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t) for i in (1, 3, 5))
def lum(h): r, g_, b = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return .299*r + .587*g_ + .114*b
on = lambda c: "#FFFFFF" if lum(c) < 150 else ink
BR = {"Apple": "#1F2F63", "Microsoft": "#3A6FC4", "Google": "#2E8F6C", "Amazon": "#DD7F2E", "Samsung": "#17458F", "Nvidia": "#0B6348", "Instagram": "#9C4A8C", "Coca-Cola": "#D94437", "Toyota": "#9F130E", "YouTube": "#EFA9A3"}
UP = ()
col = lambda n: "#D9CFBF" if n.startswith("Other") else BR.get(n, "#A3978A") if g("brand") else HI if n in UP else LO
pc = lambda v: f"${v:,.1f}bn" if v < 1000 else f"${v/1000:.2f}tn"; N = len(ROWS); TOP = ROWS[0][1]
R(0, 0, W, H, bg); left, right = B, W - B; cw = right - left; ctr = g("text_align") == "centre"
title = g("title", ["The world’s most valuable brands"]); sub = g("sub", "Brand value in 2026, US dollars")
take = g("takeaway"); src = g("source", "Source: Interbrand Best Global Brands 2026 (October 2026)")
logo = g("logo", "full"); chart_first = g("layout") == "chart first"; it = g("italic_sub", False); rad = g("radius", 0); bar = g("headbar")
if logo == "full" and not chart_first and not g("logo_chart"):
    s_, ft = te_footer.footer(g("footer", "rule_above"), left, right, H - B, src, h=44, size=16, ink=ink, muted=muted, font=FB[0], bleed_right=W); o.append(s_)
else:
    lw = 110 if logo == "text" else 0
    T(left, H - B - 4, src, FB, fit(src, FB, 16, cw - lw), muted); ft = H - B - 30
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ft = H - B - 54
def block(y, draw=True):
    bx = left; x = W / 2 if ctr else left; an = "middle" if ctr else "start"; mw = cw
    if bar and bar.startswith("top"):
        if draw: o.append(te_headbar.svg(bar, W / 2 - 48 if ctr else left, y, card_w=1080, ink=ink))
        sp = te_headbar.spec(bar); y += sp["t"] + sp["gap"]
    if bar and bar.startswith("left"): sp = te_headbar.spec(bar); x = left + sp["t"] + sp["gap"]; mw = right - x
    ts = min(fit(l, FT, g("tsize", 60), mw) for l in title); y0 = y
    for i, l in enumerate(title):
        y += ts * (.78 if i == 0 else 1.1)
        if draw: T(x, y, l, FT, ts, ink, an)
    if sub:
        ss = fit(sub, FB, g("sub_size", 24), mw, it); y += ts * .22 + ss * 1.25
        if draw: T(x, y, sub, FB, ss, muted, an, it)
    return y + 8
if not title: y0 = B + (34 if sub else 0); y1 = ft - 24; (T(left, B + 18, sub, FB, fit(sub, FB, 24, cw, it), muted, it=it) if sub else None)
elif chart_first:
    bh = block(0, False); ty = ft - 34 - bh; block(ty); y0 = B; y1 = ty - 56
else: y0 = block(B) + g("gap_top", 34); y1 = ft - 26
if take: T(left, ft - 20, take, FN, fit(take, FN, g("take_size", 22), cw), g("notecol", ink)); y1 = ft - 72
x0, x1 = left, right; form = g("form", "hbars")
def rows(y0, y1, R_=ROWS): p = (y1 - y0) / len(R_); return [(y0 + (i + .5) * p, p, *r) for i, r in enumerate(R_)]
chs = lambda c: "" if c is None else f"{'+' if c > 0 else '−'}{abs(c)}%"
GC, RC = g("up", "#2E8F6C"), g("down", "#D94437")
def note(x, y, n, c, s_=20):
    if n in UP and g("notes", True): T(x, y, f"{chs(c)} in a year", FN, s_, g("notecol", HI))
vs = g("val_size", 31); ns = g("name_size", 26)
if form in ("hbars", "lolli", "inside"):
    bx = x0 if form == "inside" else x0 + max(tw(r[0], FN, ns) for r in ROWS) + 24; mw = x1 - bx - tw("$514.6bn", FN, vs) - 16
    for yc, p, n, v, c in rows(y0, y1):
        w = mw * v / TOP; nx = bx + w + 12 + tw(pc(v), FN, vs) + 14
        if form != "inside": T(x0, yc + ns*.36, n, FN, ns)
        if form == "lolli": L(bx, yc, bx + w, yc, col(n), 5); C(bx + w, yc, 14, col(n)); T(bx + w + 25, yc + vs*.36, pc(v), FN, vs); note(bx + w + 25 + tw(pc(v), FN, vs) + 14, yc + 7, n, c); continue
        bh = p * (g("bar_frac", .58) if form == "hbars" else .8); R(bx, yc - bh/2, w, bh, col(n), rad)
        if form == "inside":
            need = tw(n, FN, ns) + 30
            if need < w: T(bx + 16, yc + ns*.36, n, FN, ns, on(col(n))); T(bx + w + 12, yc + vs*.36, pc(v), FN, vs); note(nx, yc + 7, n, c)
            else: T(bx + w + 12, yc + ns*.36, n, FN, ns); e = bx + w + 12 + tw(n, FN, ns) + 14; T(e, yc + vs*.36, pc(v), FN, vs); note(e + tw(pc(v), FN, vs) + 14, yc + 7, n, c)
        else: T(bx + w + 12, yc + vs*.36, pc(v), FN, vs); note(nx, yc + 7, n, c)
    if form == "hbars": R(bx - 3, y0, 3, y1 - y0, ink)
    if form == "lolli": L(bx, y0, bx, y1, muted, 1.5)
elif form == "cols":
    py1 = y1 - 40; p = (x1 - x0) / N; bw = p * g("bar_frac", .66); py0 = y0 + 50
    for i, (n, v, c) in enumerate(ROWS):
        cx = x0 + (i + .5) * p; h = (py1 - py0) * v / TOP; R(cx - bw/2, py1 - h, bw, h, col(n), rad); T(cx, py1 - h - 12, pc(v), FN, fit(pc(v), FN, vs, p - 4), a="middle"); T(cx, py1 + 32, n, FN, fit(n, FN, 22, p - 4), a="middle")
        if n in UP and g("notes", True): T(cx, py1 - h - 12 - vs * 1.1, chs(c) + " in a year", FN, fit(chs(c) + " in a year", FN, 20, p + 40), HI, "middle")
    R(x0, py1, x1 - x0, 3, ink)
elif form == "table":
    hx = [x0, x0 + 46, x0 + (x1-x0)*.33]; T(hx[1], y0 + 14, "Company", FB, 19, muted); T(hx[2], y0 + 14, "Sales, 2025", FB, 19, muted); T(x1, y0 + 14, "Change on 2024", FB, 19, muted, "end"); yy = y0 + 28; L(x0, yy, x1, yy, ink, 2.5); mw = x1 - hx[2] - tw("$514.6bn", FN, 29) - 130
    for i, (yc, p, n, v, c) in enumerate(rows(yy, y1)):
        T(x0, yc + 9, str(i + 1), FN, 26, muted); T(hx[1], yc + 9, n, FN, 27); w = mw * v / TOP; R(hx[2], yc - p*.2, w, p*.4, col(n), rad); T(hx[2] + w + 12, yc + 10, pc(v), FN, 29); T(x1, yc + 10, chs(c), FN, 29, GC if c > 0 else RC, "end"); L(x0, yc + p/2, x1, yc + p/2, grid, 1.5)
elif form == "treemap":
    def sq(it_, x, y, w, h):
        if not it_: return
        if len(it_) == 1: draw(it_[0], x, y, w, h); return
        tot = sum(v for _, v in it_); acc = 0; i = 0
        while i < len(it_) - 1 and acc + it_[i][1] / 2 < tot / 2: acc += it_[i][1]; i += 1
        i = max(i, 1); acc = sum(v for _, v in it_[:i])
        if w >= h: sq(it_[:i], x, y, w * acc / tot, h); sq(it_[i:], x + w * acc / tot, y, w * (1 - acc / tot), h)
        else: sq(it_[:i], x, y, w, h * acc / tot); sq(it_[i:], x, y + h * acc / tot, w, h * (1 - acc / tot))
    def draw(r, x, y, w, h):
        n, v = r; c_ = col(n); R(x + 3, y + 3, w - 6, h - 6, c_, rad); k = on(c_); big = v > 200
        if h < 90 or w < 120: T(x + 12, y + h/2 + 8, f"{n} {pc(v)}", FN, fit(f"{n} {pc(v)}", FN, 22, w - 22), k); return
        s1 = fit(n, FN, 46 if big else 28, w - 30); T(x + 16, y + 12 + s1 * .85, n, FN, s1, k); s2 = fit(pc(v), FN, 64 if big else 32, w - 30); T(x + 16, y + 18 + s1 * .95 + s2 * .9, pc(v), FN, s2, k)
    sq([(n, v) for n, v, _ in ROWS] + ([("Other 90 brands", OTHER)] if g("others") else []), x0, y0, x1 - x0, y1 - y0)
elif form == "bubbles":                                   # area-true circles in one row, bottom-aligned
    gp = 44; tot = sum(math.sqrt(v / TOP) for _, v, _ in ROWS); d0 = (x1 - x0 - gp * (N - 1)) / tot; base = y0 + (y1 - y0) * .70; xx = x0
    for n, v, c in ROWS:
        d = d0 * math.sqrt(v / TOP); cx = xx + d / 2; C(cx, base - d / 2, d / 2, col(n))
        s1 = fit(n, FN, 24, d + gp - 4) if d < 120 else 24; T(cx, base + 36, n, FN, fit(n, FN, 24, d + gp - 8), a="middle"); T(cx, base + 68, pc(v), FN, 26, muted, "middle")
        if n in UP: T(cx, base - d - 14, chs(c) + " in a year", FN, 20, HI, "middle")
        xx += d + gp
    T(x1, y1 - 4, "Circle area = brand value", FB, 19, muted, "end")
elif form == "growth":                                    # change on 2024, diverging from zero, name left
    bx = x0 + max(tw(r[0], FN, ns) for r in ROWS) + 30; R2 = sorted(ROWS, key=lambda r: -r[2]); zx = bx + (x1 - bx) * .16; mw = x1 - zx - 110; lo = min(r[2] for r in ROWS)
    sc = mw / 185; T(zx, y0 + 4, "Change in sales, 2025 vs 2024 (own currency)", FB, 20, muted, "start"); y0 += 30
    for yc, p, n, v, c in rows(y0, y1, R2):
        T(x0, yc + ns*.36, n, FN, ns); w = c * sc; bh = p * .5; k = GC if c > 0 else RC
        if c >= 0: R(zx, yc - bh/2, w, bh, k, rad); T(zx + w + 10, yc + 10, chs(c), FN, 28, k)
        else: R(zx + w, yc - bh/2, -w, bh, k, rad); T(zx + 8, yc + 10, chs(c), FN, 28, k)
    L(zx, y0, zx, y1, ink, 2.5)
elif form == "blocks":                                    # unit blocks: one block = $0.25bn, last block cut to the exact part
    u = 10; bx = x0 + max(tw(r[0], FN, ns) for r in ROWS) + 24; per = 10; cell = min((x1 - bx - 4) / 27, 22); gap = 3
    T(x0, y0 + 8, "Each block = $10bn of brand value", FB, 20, muted); y0 += 30
    for yc, p, n, v, c in rows(y0, y1):
        T(x0, yc + ns*.36, n, FN, ns); k = int(math.ceil(v / u - 1e-9)); cols_ = math.ceil(k / 2)
        for q in range(k):
            fr = min(1, v / u - q); xx = bx + (q // 2) * (cell + gap); yy = yc - cell - gap/2 + (q % 2) * (cell + gap); R(xx, yy, (cell) * fr, cell, col(n), 2)
        T(bx + cols_ * (cell + gap) + 10, yc + 10, pc(v), FN, 26)
elif form == "tiles":                                     # 2 x 3 big-number tiles
    cols_, rws = 2, 3; gw = 18; tw_ = (x1 - x0 - gw) / 2; th = (y1 - y0 - 2 * gw) / 3
    for i, (n, v, c) in enumerate(ROWS):
        tx = x0 + (i % 2) * (tw_ + gw); ty = y0 + (i // 2) * (th + gw); fill = col(n) if n in UP or i == 0 else g("tile", mix(bg, ink, .06)); k = on(fill)
        R(tx, ty, tw_, th, fill, max(rad, 4)); T(tx + 24, ty + 44, f"{i+1}. {n}", FN, 26, k); T(tx + 24, ty + th * .62, pc(v), FN, fit(pc(v), FN, 64, tw_ - 48), k)
        T(tx + 24, ty + th - 22, chs(c) + " on 2024", FN, 22, k if fill != g("tile", mix(bg, ink, .06)) else (GC if c > 0 else RC))
elif form == "strip":                                     # share of the six companies' combined sales
    tot = sum(v for _, v, _ in ROWS); sh = min(170, (y1 - y0) * .26); xx = x0; T(x0, y0 + 4, f"Share of the top 10’s combined ${tot:,.1f}bn", FB, 21, muted); y0 += 26
    for n, v, c in ROWS:
        w = (x1 - x0) * v / tot; R(xx, y0, w - 3, sh, col(n))
        if w > 90: T(xx + 10, y0 + 34, f"{v/tot*100:.0f}%", FN, 26, on(col(n)))
        xx += w
    ly = y0 + sh + 36; p = (y1 - ly) / N
    for i, (n, v, c) in enumerate(ROWS):
        yy = ly + (i + .5) * p; R(x0, yy - 12, 24, 24, col(n)); T(x0 + 36, yy + 9, f"{i+1}. {n}", FN, 26); T(x1 - 150, yy + 9, pc(v), FN, 27, a="end"); T(x1, yy + 9, chs(c), FN, 25, GC if (c or 0) > 0 else RC, "end"); L(x0, yy + p/2, x1, yy + p/2, grid, 1.5)
if logo == "full" and chart_first: o.append(te_logo.logo(W - 44, y1 - 64, 56))
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
