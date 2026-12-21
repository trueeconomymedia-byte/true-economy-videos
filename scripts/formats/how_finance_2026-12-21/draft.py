#!/usr/bin/env python3
"""Parametric picture builder, how_finance 21 Dec 2026 (credit card minimum payments): A-F looks, R-Z and J-M drafts. draft.py SPEC.json OUT.svg"""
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
title = g("title", ["How credit card minimum payments work"]); sub = g("sub", "A £1,000 debt at 21.48%, the UK average rate, with no new spending")
take = g("takeaway"); src = g("source", "Source: Bank of England, Oct 2026; our calculation, £5 lowest payment")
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

CI, CD = g("ci", "#D94437"), g("cd", "#3A6FC4"); vs, ns = g("val_size", 34), g("name_size", 24); ROWS = (("Minimum only", "19 years", IM, TM, 229), ("£28 every month", "under 5 years", IF, TF, 58))
gbp = lambda v: f"£{v:,.0f}"
def wrap(t, f, s, mw):
    out, cur = [], ""
    for w in t.split():
        if cur and tw(cur + " " + w, f, s) > mw: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur]
def TL(x, y, t, f, s, mw, fill=None, a="start", lh=1.2):
    L_ = wrap(t, f, s, mw)
    for i, l in enumerate(L_): T(x, y + i * s * lh, l, f, s, fill, a)
    return len(L_)
def ribV(ya, a, w1, yb, b, w2, c, t=.36):
    m = (ya + yb) / 2; o.append(f'<path d="M{a:.1f},{ya:.1f} C{a:.1f},{m:.1f} {b:.1f},{m:.1f} {b:.1f},{yb:.1f} H{b+w2:.1f} C{b+w2:.1f},{m:.1f} {a+w1:.1f},{m:.1f} {a+w1:.1f},{ya:.1f} Z" fill="{mix(bg, c, t)}"/>')
def ribbons(a, b):                                       # the first payment as two ribbons
    ya = a + vs + 40; yb = b - vs - 48; w = cw * .8; k = w / P1; x = x0 + cw * .1; wi, wd = I1 * k, D1 * k; e = 13
    T(W / 2, a + vs * .8, "£28 first minimum payment", FN, vs, ink, "middle"); T(W / 2, a + vs * .8 + 28, "the month’s interest plus 1% of the debt", FB, 22, ink, "middle")
    ribV(ya + e, x, wi, yb, x0, wi, CI); ribV(ya + e, x + wi, wd, yb, x1 - wd, wd, CD); R(x, ya, wi, e, CI); R(x + wi, ya, wd, e, CD); R(x0, yb, wi, e, CI); R(x1 - wd, yb, wd, e, CD)
    T(x0 + wi / 2, yb + e + vs, "£18 is interest", FN, vs, CI, "middle"); T(x0 + wi / 2, yb + e + vs + 28, "kept by the card company", FB, 22, ink, "middle")
    T(x1 - wd / 2, yb + e + vs, "£10 off debt", FN, min(vs, 36), CD, "middle"); T(x1 - wd / 2, yb + e + vs + 28, "£990 still to pay", FB, 22, ink, "middle")
def strip(a, b):                                         # the first payment as one split bar
    T(x0, a + 26, "First minimum payment: £28", FN, 28); y = a + 46; hh = b - y - 40; k = cw / P1
    R(x0, y, I1 * k, hh, CI, rad); R(x0 + I1 * k, y, D1 * k, hh, CD, rad); T(x0 + 18, y + hh / 2 + 11, "£18 interest", FN, 31, on(CI)); T(x0 + I1 * k + 18, y + hh / 2 + 11, "£10 off the debt", FN, 31, on(CD))
    T(x0, b - 8, "The minimum is the month’s interest plus 1% of the debt", FB, 22, muted)
def coins(a, b, n=None):                                 # 28 one-pound coins
    T(x0, a + 28, "First minimum payment: £28", FN, 30); n = n or g("ncol", 10); r_ = math.ceil(28 / n); lab = 92; s = min(cw / n, (b - a - 50 - lab) / r_); gx = x0; y = a + 50
    if g("cx"): gx = (W - s * n) / 2
    for i in range(28): c = CI if i < 18 else CD; X, Y = gx + (i % n + .5) * s, y + (i // n + .5) * s; C(X, Y, s * .44, c); T(X, Y + s * .13, "£1", FN, s * .36, on(c), "middle")
    yy = y + r_ * s + 38; T(x0, yy, "£18 is interest", FN, 32, CI); T(x0, yy + 32, "kept by the card company", FB, 22); T(x1, yy, "£10 off the debt", FN, 32, CD, "end"); T(x1, yy + 32, "£990 still to pay", FB, 22, ink, "end")
def bars(a, b):                                          # total paid, two stacked bars
    p = (b - a) / 2; k = cw / TM; hh = min(p - 62, g("bar_h", 130))
    for i, (n, t, I_, tot, m) in enumerate(ROWS):
        y = a + i * p + (p - hh - 46) / 2 + 46; q = tw(f"{gbp(tot)} paid", FN, 28); T(x0, y - 15, f"{n}: {t}", FN, 28); w = 1000 * k; R(x0, y, w, hh, CD, rad); R(x0 + w, y, I_ * k, hh, CI, rad)
        T(x0 + 18, y + hh / 2 + 10, "£1,000 debt", FN, 28, on(CD)); T(x0 + w + 18, y + hh / 2 + 10, f"{gbp(I_)} interest", FN, fit("£609 interest", FN, 28, IF * k - 28), on(CI))
        (T(x1, y - 15, f"{gbp(tot)} paid", FN, 28, ink, "end") if i == 0 else T(x0 + tot * k + 16, y + hh / 2 + 10, f"{gbp(tot)} paid", FN, 28))
def area(a, b):                                          # what is still owed, month by month
    lx = x0 + 88; yb = b - 44; yt = a + 24; X = lambda m: lx + (x1 - lx) * m / 240; Y = lambda v: yb - (yb - yt) * v / 1000
    for v in (0, 250, 500, 750, 1000): L(lx, Y(v), x1, Y(v), ink if v == 0 else grid, 3 if v == 0 else 2); T(lx - 12, Y(v) + 7, gbp(v), FB, 21, muted, "end")
    for y in range(0, 21, 5): T(X(y * 12), yb + 32, "Start" if y == 0 else f"{y} years", FB, 21, muted, "start" if y == 0 else "end" if y == 20 else "middle")
    pl = lambda B_, c, op: o.append(f'<path d="M{X(0):.1f},{yb:.1f} ' + " ".join(f"L{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(B_)) + f' Z" fill="{mix(bg, c, op)}"/><path d="M' + " L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(B_)) + f'" fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>')
    pl(BAL, CI, .30); pl(BALF, CD, .45); 
    T(X(80), Y(500) - 48, "Paying only the minimum", FN, 28, CI); T(X(80), Y(500) - 15, f"19 years, {gbp(IM)} interest", FB, 24)
    T(X(63), yb - 48, "£28 every month", FN, 25, CD); T(X(63), yb - 18, f"under 5 years, {gbp(IF)} interest", FN, 21)
def dots(a, b):                                          # one circle per monthly payment
    nc = g("nc", 29); r1 = math.ceil(229 / nc); r2 = math.ceil(58 / nc); s = min(cw / nc, (b - a - 156) / (r1 + r2)); y = a + 28 + max(0, (b - a - 156 - s * (r1 + r2)) / 2)
    for (n, t, I_, tot, m), c in zip(ROWS, (CI, CD)):
        T(x0, y, f"{n}: {m} payments", FN, 29, c); T(x1, y, f"{t}, {gbp(tot)} paid", FN, 26, ink, "end"); y += 20
        for i in range(m): C(x0 + (i % nc + .5) * s, y + (i // nc + .5) * s, s * .38, c)
        y += math.ceil(m / nc) * s + 66
def paycols(a, b):                                       # monthly payment at the start of each year, interest and debt part
    lab = 40; n = 19; pp = cw / n; bw = pp * .78; yb = b - lab; yt = a + 84; k = (yb - yt) / P1
    T(x0, a + 26, "What the monthly minimum is made of, year by year", FB, 24); xk = x1 - tw("Interest", FN, 24) - tw("Off the debt", FN, 24) - 90
    ky = a + 74; R(xk, ky - 19, 22, 22, CI); T(xk + 30, ky, "Interest", FN, 24); xk += tw("Interest", FN, 24) + 60; R(xk, ky - 19, 22, 22, CD); T(xk + 30, ky, "Off the debt", FN, 24)
    for y in range(n):
        i, p = INT[y * 12], PAY[y * 12]; x = x0 + y * pp + (pp - bw) / 2; R(x, yb - p * k, bw, (p - i) * k, CD); R(x, yb - i * k, bw, i * k, CI); T(x + bw / 2, yb - p * k - 9, gbp(p), FN, min(24, bw * .56), ink, "middle"); T(x + bw / 2, yb + 28, str(y + 1), FB, 21, muted, "middle")
    R(x0, yb, cw, 3, ink)
def cols(a, b):                                          # total paid as columns beside what was borrowed
    C3 = [("Borrowed", "", 0), ("£28 every month", "under 5 years", IF), ("Minimum only", "19 years", IM)]; lab = 72; yb = b - lab; k = (yb - a - 46) / TM; pp = cw / 3; bw = pp * .74
    for i, (n, t, I_) in enumerate(C3):
        x = x0 + i * pp + (pp - bw) / 2; R(x, yb - 1000 * k, bw, 1000 * k, CD); R(x, yb - (1000 + I_) * k, bw, I_ * k, CI); m = x + bw / 2; T(m, yb - (1000 + I_) * k - 14, gbp(1000 + I_), FN, 38, ink, "middle")
        T(m, yb - 500 * k, "£1,000", FN, 32, on(CD), "middle"); T(m, yb - 500 * k + 30, "debt", FB, 24, on(CD), "middle")
        if I_: T(m, yb - (1000 + I_ / 2) * k + 2, gbp(I_), FN, 32, on(CI), "middle"); T(m, yb - (1000 + I_ / 2) * k + 32, "interest", FB, 24, on(CI), "middle")
        T(m, yb + 34, n, FN, 25, ink, "middle"); T(m, yb + 64, t, FB, 23, muted, "middle")
    R(x0, yb, cw, 3, ink)
def table(a, b):
    rw = [("", "Minimum only", "£28 every month"), ("First payment", "£28", "£28"), ("Payment after 4 years", gbp(PAY[48]), "£28"), ("Still owed after 4 years", gbp(BAL[48]), gbp(BALF[48])), ("Time to clear", "19 years", "under 5 years"), ("Interest paid", gbp(IM), gbp(IF)), ("Total paid", gbp(TM), gbp(TF))]
    u = (b - a) / 7; c2, c3 = x0 + cw * .69, x1 - 12; R(x0, a + 5 * u, cw, u, mix(bg, CI, .22))
    for i, (n, p, q) in enumerate(rw):
        y = a + (i + .5) * u + 10; big = i > 0; T(x0 + 12, y, n, FB, 29); T(c2, y, p, FN, 36 if big else 27, CI, "end"); T(c3, y, q, FN, fit("under 5 years", FN, 36, cw * .29) if big else 27, CD, "end"); L(x0, a + (i + 1) * u, x1, a + (i + 1) * u, ink if i == 0 else grid, 3 if i == 0 else 2)
def circles(a, b):                                       # area-true
    hh = b - a; k = min(cw * .228, hh * .345) / math.sqrt(IM); Q = [("£1,000", "borrowed", 1000, CD, .17, .32), (gbp(IM), "interest, paying only the minimum", IM, CI, .64, .37), (gbp(IF), "interest, paying £28 every month", IF, mix(bg, CI, .55), .26, .815)]
    for v, t, val, c, px, py in Q:
        r = math.sqrt(val) * k; X, Y = x0 + max(px * cw, r), a + py * hh; C(X, Y, r, c); f_ = on(c); T(X, Y + (4 if val != IF else 16), v, FN, r * .42, f_, "middle")
        if val == IM: T(X, Y + r * .30, "interest if you pay", FB, 27, f_, "middle"); T(X, Y + r * .30 + 33, "only the minimum", FB, 27, f_, "middle")
        elif val == 1000: T(X, Y + r * .36, "borrowed", FB, 26, f_, "middle")
        else: T(X + r + 22, Y + 40, "interest if you pay", FB, 27); T(X + r + 22, Y + 73, "£28 every month", FN, 27)
def steps(a, b):
    st = [("The card adds interest", "£1,000 at 21.48% a year is £18 for the month", "£18", CI), ("You pay the minimum", "That interest plus 1% of the debt", "£28", ink), ("Your debt barely moves", "£990 is still owed, and next month starts again", "−£10", CD), ("The minimum shrinks", "After five years it is down to £15 a month", "£15", ink), ("Paid off after 19 years", f"The interest alone comes to {gbp(IM)}", gbp(TM), CI), ("Or pay £28 every month", f"Under 5 years, with {gbp(IF)} interest", gbp(TF), CD)]
    u = (b - a) / 6; L(x0 + 32, a + u * .5, x0 + 32, a + u * 5.5, grid, 6)
    for i, (h_, d, v, c) in enumerate(st): y = a + (i + .5) * u; C(x0 + 32, y, 32, c); T(x0 + 32, y + 12, str(i + 1), FN, 34, on(c), "middle"); T(x0 + 92, y - 4, h_, FN, 33); T(x0 + 92, y + 31, d, FB, fit(d, FB, 24, cw - 92 - 175), muted); T(x1, y + 14, v, FN, 42, c, "end")
FM = dict(ribbons=ribbons, strip=strip, coins=coins, bars=bars, area=area, dots=dots, paycols=paycols, cols=cols, table=table, circles=circles, steps=steps)
P_ = form.split("+")
if len(P_) == 1: FM[form](y0, y1)
else: m = y0 + (y1 - y0) * g("split", .5); FM[P_[0]](y0, m - 22); FM[P_[1]](m + 22, y1)
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
