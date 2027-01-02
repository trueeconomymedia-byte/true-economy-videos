#!/usr/bin/env python3
"""Parametric picture builder, where_tax_goes 2 Jan 2027 (Australia, parametrised by data.py): A-F looks, R-Z and J-M drafts. draft.py SPEC.json OUT.svg"""
import sys, json, math, subprocess, html, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, HERE)
from PIL import ImageFont
import te_footer, te_logo, te_headbar, te_lib
from data import *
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
R(0, 0, W, H, bg); left, right = B, W - B; cw = right - left; ctr = g("text_align") == "centre"
title = g("title", [f"Australia spent {SPENT} for every {CUR}1 it raised"]); sub = g("sub", f"Where the money went, in cents per A$1 raised, {YEAR}")
take = g("takeaway"); src = g("source", "Source: Australian Government, Final Budget Outcome 2025-26")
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
    if bar and bar.startswith("left") and draw: o.append(te_headbar.svg(bar, left, y0, y + ts * .06, card_w=1080, ink=ink))
    if sub:
        ss = fit(sub, FB, g("sub_size", 24), mw, it); y += ts * .22 + ss * 1.25
        if draw: T(x, y, sub, FB, ss, muted, an, it)
    return y + 8
if not title: y0 = B + (58 if sub else 0); y1 = ft - 24; (T(left, B + 18, sub, FB, fit(sub, FB, 24, cw, it), muted, it=it) if sub else None)
elif chart_first:
    bh = block(0, False); ty = ft - 34 - bh; block(ty); y0 = B; y1 = ty - 56
else: y0 = block(B) + g("gap_top", 34); y1 = ft - 26
if take: T(left, ft - 20, take, FN, fit(take, FN, g("take_size", 22), cw), g("notecol", ink)); y1 = ft - 72
x0, x1 = left, right; form = g("form", "hbars")

PAL = g("pal", ["#3A6FC4", "#B5CBE6", "#E8B83A", "#9C4A8C", "#1F2F63", "#A3978A"]); GRN, REDC = g("inc", "#2E8F6C"), g("neg", "#D94437")
C6 = dict(zip([n for n, _ in OUT6], PAL)); cl = lambda n: C6.get(n, PAL[5]); q = lambda v: f"{P(v)}{U}"; vs, ns = g("val_size", 34), g("name_size", 24)
def wrap(t, f, s, mw):
    out, cur = [], ""
    for w in t.split():
        if cur and tw(cur + " " + w, f, s) > mw: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur]
def TL(x, y, t, f, s, mw, fill=None, a="start", lh=1.12):
    for i, l in enumerate(wrap(t, f, s, mw)): T(x, y + i * s * lh, l, f, s, fill, a)
def ribH(xa, a, h1, xb, b, h2, c, t=.5):
    m = (xa + xb) / 2; o.append(f'<path d="M{xa:.1f},{a:.1f} C{m:.1f},{a:.1f} {m:.1f},{b:.1f} {xb:.1f},{b:.1f} V{b+h2:.1f} C{m:.1f},{b+h2:.1f} {m:.1f},{a+h1:.1f} {xa:.1f},{a+h1:.1f} Z" fill="{mix(bg, c, t)}"/>')
def ribV(ya, a, w1, yb, b, w2, c, t=.5):
    m = (ya + yb) / 2; o.append(f'<path d="M{a:.1f},{ya:.1f} C{a:.1f},{m:.1f} {b:.1f},{m:.1f} {b:.1f},{yb:.1f} H{b+w2:.1f} C{b+w2:.1f},{m:.1f} {a+w1:.1f},{m:.1f} {a+w1:.1f},{ya:.1f} Z" fill="{mix(bg, c, t)}"/>')
if form == "sankey":                               # left to right; "ins": taxes in -> total -> spending out
    INS = g("ins"); lw = 190 if INS else 0; rw = g("rw", 250); nw = 18; outs = OUT11 if g("all") else OUT6; n = len(outs); gp = g("gp", 26); k = (y1 - y0 - gp * (n - 1)) / TME
    xr = x1 - rw; hT = TME * k; yT = (y0 + y1 - hT) / 2; xm = x0 + (lw + (xr - x0 - lw) * .42 if INS else 170)
    ins = IN5 if INS else [("Raised", REC), ("Borrowed", BOR)]
    gi = (y1 - y0 - hT) / (len(ins) - 1) if INS else 60; hi_ = hT + gi * (len(ins) - 1); y = (y0 + y1 - hi_) / 2; yy = yT; xi = x0 + lw
    for nm, v in ins:
        h = v * k; c = REDC if nm == "Borrowed" else GRN; ribH(xi + nw, y, h, xm, yy, h, c, .38); R(xi, y, nw, h, c); m = y + h / 2
        if INS: T(xi - 14, m - 2, q(v), FN, vs, c if nm == "Borrowed" else ink, "end"); T(xi - 14, m + ns * .9, nm, FB, fit(nm, FB, ns, lw - 16), ink, "end")
        elif nm == "Raised": T(xi + nw + 14, m + 4, f"{CUR}1", FN, vs * 1.5, GRN); T(xi + nw + 14, m + ns * 1.4, "raised", FB, ns, ink)
        else: T(xi + nw + 10, y + h + vs + 2, f"+{BP}{U} deficit", FN, vs * .8, REDC)
        y += h + gi; yy += h
    R(xm, yT, nw, REC * k, GRN); R(xm, yT + REC * k, nw, BOR * k, REDC); y = y0; yy = yT
    if INS: T(xm + nw / 2, yT - 14, f"{SPENT} spent", FN, vs * .8, ink, "middle")
    for i_, (nm, v) in enumerate(outs):
        h = v * k * TME / TMESUM; ribH(xm + nw, yy, h, xr - nw, y, h, cl(nm), g("tint", .5)); R(xr - nw, y, nw, h, cl(nm)); m = y + h / 2; e = tw("88"+U, FN, vs) + 14
        T(xr + 12, m + vs * .35, q(v), FN, vs); TT = [nm] if g("all") and i_ > 4 else wrap(nm, FB, ns, rw - e - 12)
        for i, l in enumerate(TT): T(xr + 12 + e, m + ns * .35 + (i - (len(TT) - 1) / 2) * ns * 1.08, l, FB, fit(l, FB, ns, rw - e - 10))
        y += h + gp; yy += h
elif form == "jelly":
    outs = OUT6; k = (x1 - x0) * g("kw", .47) / TME; eb = 15; yb = y1 - (100 if not g("kids") else 250); ya = y0 + 78; ymid = ya + (yb - ya) * .28; wR, wB = REC * k, BOR * k; xs = (x0 + x1 - wR - wB) / 2
    for a, w, c, b in ((xs - 26, wR, GRN, xs), (xs + wR + 26, wB, REDC, xs + wR)): ribV(ya + eb, a, w, ymid, b, w, c, .38); R(a, ya, w, eb, c); R(b, ymid, w, eb, c)
    T(xs - 26 + wR / 2, ya - 42, f"{CUR}1.00", FN, 42, GRN, "middle"); T(xs - 26 + wR / 2, ya - 13, "raised in tax and other income", FB, 22, ink, "middle")
    T(xs + wR + 26 + wB / 2, ya - 42, f"+{BP}{U}", FN, 42, REDC, "middle"); T(xs + wR + 26 + wB / 2, ya - 13, "deficit", FB, 22, ink, "middle")
    T(xs - 18, ymid + 14, SPENT, FN, 40, ink, "end"); T(xs - 18, ymid + 40, "spent", FB, 22, ink, "end")
    ws = [v * k * TME / TMESUM for _, v in outs]; gp = (x1 - x0 - sum(ws) - 20) / 5; x = x0; s = xs
    for i, ((nm, v), w) in enumerate(zip(outs, ws)):
        ribV(ymid + eb, s, w, yb, x, w, cl(nm), g("tint", .5)); R(x, yb, w, eb, cl(nm)); m = min(max(x + w / 2, x0 + 62), x1 - 34)
        T(m, yb + 58, q(v), FN, 42, ink, "middle"); TL(m, yb + 85, SHORT.get(nm, nm), FB, 22, 130, ink, "middle", 1.1); x += w + gp + (20 if i == 4 else 0); s += w
    if g("kids"):
        yy = yb + 168; L(x0, yy - 24, x1, yy - 24, grid, 2); T(x0, yy + 10, "Inside “everything else”", FN, 24); kk = OUT11[5:]; st = (x1 - x0) / 6
        for i, (nm, v) in enumerate(kk): T(x0 + i * st, yy + 52, q(v), FN, 32); TL(x0 + i * st, yy + 76, nm, FB, 18, st - 8, muted)
elif form == "hbars":
    Rw = OUT11 if g("all") else OUT6; bx = x0 + max(tw(n, FN, ns) for n, _ in Rw) + 22; mw = x1 - bx - tw("31"+U, FN, vs) - 16; pp = (y1 - y0) / len(Rw)
    for i, (nm, v) in enumerate(Rw):
        yc = y0 + (i + .5) * pp; w = mw * v / max(v for _, v in Rw); c = cl(nm) if not g("mono") else (g("hi", PAL[2]) if nm == "Debt interest" else PAL[0]); R(bx, yc - pp * .31, w, pp * .62, c, rad); T(x0, yc + ns * .36, nm, FN, ns); T(bx + w + 12, yc + vs * .36, q(v), FN, vs)
    R(bx - 3, y0, 3, y1 - y0, ink)
elif form == "cols2":                              # in vs out, two stacked columns on one scale
    top = y0 + 44; k = (y1 - top) / TME; w = cw * g("colw", .24); xa = x0 + cw * .5 - w - 12; xb = x0 + cw * .5 + 12
    T(xa + w / 2, y0 + 20, "Money in", FN, 27, ink, "middle"); T(xb + w / 2, y0 + 20, "Money out", FN, 27, ink, "middle")
    greens = ["#0B6348", "#2E8F6C", "#B5D9CB", mix("#2E8F6C", "#B5D9CB", .5), "#D9CFBF"]
    for X, Rw, side in ((xa, IN5[::-1], "in"), (xb, OUT6, "out")):
        s = sum(v for _, v in Rw); y = top
        for i, (nm, v) in enumerate(Rw):
            h = v * k * TME / s; c = (REDC if nm == "Borrowed" else greens[4 - i + 1]) if side == "in" else cl(nm); R(X, y, w, h, c); L(X, y, X + w, y, bg, 3)
            T(X + w / 2, y + h / 2 + 12, q(v), FN, min(34, h * .62), on(c), "middle"); lx = X - 14 if side == "in" else X + w + 14; mw = cw * .5 - w - 30
            TT = wrap(nm, FB, ns, mw)
            for j, l in enumerate(TT): T(lx, y + h / 2 + ns * .35 + (j - (len(TT) - 1) / 2) * ns * 1.1, l, FB, ns, REDC if nm == "Borrowed" else ink, "end" if side == "in" else "start")
            y += h
elif form == "receipt":
    rw = min(cw, 780); rx = (W - rw) / 2; z = 12; kz = int(rw // (2 * z)); st = rw / kz; pts = [(rx, y0)]
    for i in range(kz): pts += [(rx + (i + .5) * st, y0 + z), (rx + (i + 1) * st, y0)]
    pts.append((rx + rw, y1))
    for i in range(kz): pts += [(rx + rw - (i + .5) * st, y1 - z), (rx + rw - (i + 1) * st, y1)]
    o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="#FFFFFF" stroke="{grid}" stroke-width="2"/>'); a, b = rx + 46, rx + rw - 46; u = (y1 - y0 - 70) / (len(OUT11) + 4.6); y = y0 + 34
    for nm, v in OUT11: y += u; T(a, y, nm, FB, 28); T(b, y, q(v), FN, 30, None, "end"); L(a + tw(nm, FB, 28) + 12, y - 4, b - tw("31"+U, FN, 30) - 12, y - 4, grid, 2, "2 7")
    y += u * .5; L(a, y, b, y, ink, 3); y += u * .95; T(a, y, "Total spent", FN, 34); T(b, y, SPENT, FN, 38, None, "end"); y += u * .95; T(a, y, "Paid from money raised", FB, 28); T(b, y, f"{CUR}1.00", FN, 30, GRN, "end")
    y += u * .35; R(a - 16, y, rw - 60, u * 1.05, REDC, rad); T(a, y + u * .7, "Shortfall (the deficit)", FN, 30, "#FFFFFF"); T(b, y + u * .72, f"{BP}{U}", FN, 38, "#FFFFFF", "end")
elif form == "waffle":                             # 108 pennies in spending order, the last 8 ringed as borrowed
    lg = 300; nc = 12; s = min((cw - lg) / nc, (y1 - y0) / 9); gx, gy = x0, (y0 + y1 - 9 * s) / 2; seq = [n for n, v in OUT6 for _ in range(P(v))]; assert len(seq) == sum(P(v) for _, v in OUT6)
    for i, nm in enumerate(seq): C(gx + (i % nc + .5) * s, gy + (i // nc + .5) * s, s * .42, cl(nm)); T(gx + (i % nc + .5) * s, gy + (i // nc + .5) * s + s * .12, "1"+U, FN, s * .32, on(cl(nm)), "middle")
    bx = gx + 4 * s; o.append(f'<rect x="{bx+1:.1f}" y="{gy+8*s+1:.1f}" width="{8*s-2:.1f}" height="{s-2:.1f}" rx="{s*.5:.1f}" fill="none" stroke="{REDC}" stroke-width="5"/>'); lx = gx + nc * s + 34; u = 9 * s / 6.9
    for i, (nm, v) in enumerate(OUT6): yy = gy + (i + .5) * u; C(lx + 13, yy, 13, cl(nm)); T(lx + 38, yy + 4, q(v), FN, 31); T(lx + 38, yy + 30, nm, FB, fit(nm, FB, 21, x1 - lx - 38))
    T(lx, gy + 8.62 * s, f"Red ring: {BP}{U} deficit", FN, fit(f"Red ring: {BP}{U} deficit", FN, 22, x1 - lx), REDC)
elif form == "treemap":
    rows_ = [[0, 5], [1, 3], [2, 4]]; A = sum(v for _, v in OUT6); colsx = [[OUT6[0][0], OUT6[5][0], OUT6[4][0]], [OUT6[1][0]], [OUT6[2][0], OUT6[3][0]]]; D6 = dict(OUT6); x = x0
    for c3 in colsx:
        sw = sum(D6[n] for n in c3); w = cw * sw / A; y = y0
        for nm in c3:
            h = (y1 - y0) * D6[nm] / sw; R(x, y, w - 5, h - 5, cl(nm), rad); f_ = on(cl(nm))
            if h < 90: T(x + 16, y + (h - 5) / 2 + 9, q(D6[nm]) + "  " + nm, FN, min(26, (h - 5) * .6), f_)
            else: T(x + 20, y + 62, q(D6[nm]), FN, 54, f_); TL(x + 20, y + 96, nm, FB, 26, w - 44, f_)
            if nm == "Everything else": None
            y += h
        x += w
elif form == "waterfall":                          # £1 running down, the last step goes below zero
    st = [("Raised", REC)] + [(n, -v * TME / TMESUM) for n, v in OUT6]; n = len(st); pp = cw / n; bw = pp * .74; top = y0 + 40; lab = 62; k = (y1 - top - lab - 34) / (REC + BOR); zero = top + REC * k; run = 0
    for i, (nm, v) in enumerate(st):
        x = x0 + i * pp + (pp - bw) / 2; a = run; run += v; hi_, lo_ = max(a, run), min(a, run)
        if lo_ < -1: R(x, zero - hi_ * k, bw, hi_ * k, cl(nm)); R(x, zero, bw, -lo_ * k, REDC); (T(x + bw / 2, zero - lo_ * k + 26, f"{BP}{U} short", FN, 25, REDC, "middle") if i == n - 1 else None)
        else: R(x, zero - hi_ * k, bw, (hi_ - lo_) * k, GRN if i == 0 else cl(nm))
        t = f"{CUR}1.00" if i == 0 else "−" + q(dict(OUT6)[nm]); T(x + bw / 2, zero - hi_ * k - 11, t, FN, 30, ink, "middle")
        if i < n - 1: L(x + bw, zero - run * k, x + pp, zero - run * k, muted, 2, "3 5")
        TL(x + bw / 2, y1 - lab + 22, nm, FB, fit(max(wrap(nm, FB, 21, pp), key=len), FB, 21, pp - 4), pp + 2, ink, "middle")
    L(x0, zero, x1, zero, ink, 3)
elif form == "rowsfall":                           # line by line, every item, horizontal bars that run out of the £1
    st = [("Raised", REC)] + OUT11; u = (y1 - y0) / len(st); bx = x0 + 300; k = (x1 - bx - 70) / (TME); run = 0; off = BOR; X = lambda v: bx + (v + off) * k; run = REC
    for i, (nm, v) in enumerate(st):
        y = y0 + i * u; yc = y + u / 2; T(x0, yc + 9, nm, FN if i == 0 else FB, fit(nm, FB, 26, 288)); h = u * .64
        if i == 0: R(X(0), yc - h / 2, v * k, h, GRN); T(X(0) + 16, yc + 11, f"{CUR}1.00", FN, 30, "#FFFFFF"); continue
        v2 = v * TME / TMESUM; a, b = run - v2, run; run = a; pos = max(a, 0)
        if b > 0: R(X(pos), yc - h / 2, (b - pos) * k, h, cl(nm) if nm in C6 else PAL[5])
        if a < 0: R(X(a), yc - h / 2, (min(b, 0) - a) * k, h, REDC)
        T((X(b) if b > 0 else X(0)) + 12, yc + 10, q(v), FN, 28); lx = (X(b) if b > 0 else X(0)) + 12 + tw(q(v), FN, 28) + 18; ly = yc + 10
    L(X(0), y0, X(0), y1, ink, 2.5); T(lx, ly, f"red: the {BP}{U} deficit", FN, 25, REDC)
elif form == "strip":                              # one long £1.08 ruler
    h = (y1 - y0) * .34; yb = y0 + (y1 - y0) * .34; k = cw / TME; x = x0
    L(x0, yb - 16, x0 + REC * k, yb - 16, GRN, 6); T(x0, yb - 34, f"{CUR}1.00 raised", FN, 34, GRN); L(x0 + REC * k + 5, yb - 16, x1, yb - 16, REDC, 6); T(x1, yb - 34, f"{BP}{U} deficit", FN, 34, REDC, "end")
    for i, (nm, v) in enumerate(OUT6):
        w = v * TME / TMESUM * k; R(x, yb, w - 4, h, cl(nm)); T(x + w / 2 - 2, yb + h / 2 + 15, q(v), FN, min(46, w * .42), on(cl(nm)), "middle"); TL(x + w / 2 - 2 - 0, yb + h + 34 + (40 if nm == OUT6[5][0] else 0), nm, FB, 23, max(w + 4, 108), ink, "middle"); (L(x + w / 2 - 2, yb + h + 6, x + w / 2 - 2, yb + h + 48, muted, 2) if nm == OUT6[5][0] else None); x += w
elif form == "vcols":
    pp = cw / 6; top = y0 + 46; lab = 62; k = (y1 - top - lab) / max(v for _, v in OUT6)
    for i, (nm, v) in enumerate(OUT6): x = x0 + i * pp; bw = pp * .72; a = x + (pp - bw) / 2; R(a, y1 - lab - v * k, bw, v * k, cl(nm), rad); T(x + pp / 2, y1 - lab - v * k - 12, q(v), FN, 40, ink, "middle"); TL(x + pp / 2, y1 - lab + 28, nm, FB, 23, pp, ink, "middle")
    R(x0, y1 - lab, cw, 3, ink)
elif form == "coins":                              # area-true circles
    rs = [math.sqrt(v) for _, v in OUT6]; pos = None; hh = y1 - y0; k = g("ck", 8.6)
    P2 = g("pos", [[.2, .33], [.56, .25], [.885, .22], [.13, .82], [.40, .80], [.74, .72]]); idx = [0, 1, 2, 3, 4, 5]; pts = []
    for j, (nm, v) in enumerate(OUT6):
        r = rs[j] * k; cx, cy = x0 + P2[j][0] * cw, y0 + P2[j][1] * hh; pts.append((cx, cy, r)); C(cx, cy, r, cl(nm)); f_ = on(cl(nm)); T(cx, cy + r * .08, q(v), FN, r * .58, f_, "middle"); TT = wrap(nm, FB, max(19, r * .19), r * 1.5)
        for i, l in enumerate(TT): T(cx, cy + r * .08 + max(24, r * .27) + i * max(20, r * .21), l, FB, fit(l, FB, max(19, r * .19), r * 1.62), f_, "middle")
    for i in range(6):
        for j in range(i): d = math.dist(pts[i][:2], pts[j][:2]) - pts[i][2] - pts[j][2]; assert d > 3, (i, j, d)
        assert x0 - 1 <= pts[i][0] - pts[i][2] and pts[i][0] + pts[i][2] <= x1 + 1 and y0 - 1 <= pts[i][1] - pts[i][2] and pts[i][1] + pts[i][2] <= y1 + 1, (i, pts[i], x0, x1, y0, y1)
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
