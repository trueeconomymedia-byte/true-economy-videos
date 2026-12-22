#!/usr/bin/env python3
"""15 Dec 2026 how_business (cinema: snacks vs ticket) parametric builder for A-F, R-Z, J-M. usage: draft.py SPEC.json OUT.svg"""
import sys, json, math, re
sys.path.insert(0, "/tmp/work")
from nums import *
src_ = open("/tmp/tev/scripts/formats/biggest_companies_2026-12-14/draft.py").read()
head = src_[:src_.index("R(0, 0, W, H, bg)")]
head = re.sub(r"CO = \[.*?\nW, H, B", "W, H, B", head, flags=re.S)
exec(head)
R(0, 0, W, H, bg); left, right = B, W - B; CWd = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "cols"); rad = S.get("radius", 0)
KEEP, COST, BLU = S.get("keep", "#249972"), S.get("cost", "#CFC8BC"), S.get("second", "#3670D0")
title = S.get("title", ["Cinemark keeps more from your", "snacks than from your ticket"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "Average per visitor at its US cinemas, July to September 2026, before staff, rent and other bills")
take = S.get("takeaway", f"It keeps {PT}c of each ticket dollar and {PS}c of each snack dollar")
src = S.get("source", "Source: Cinemark Q3 2026 results and 10-Q filing, US segment"); logo = S.get("logo", "full"); it_sub = S.get("italic_sub", True)
top_logo = S.get("logo_top")
if logo == "full" and not top_logo:
    g, ftop = te_footer.footer(S.get("footer", "divider"), left, right, H - B, src, h=44, size=16, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W); o.append(g)
else:
    T(left, H - B - 6, src, FB, fit(src, FB, 17, CWd - 160, it_sub), muted, it=it_sub); ftop = H - B - 34
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, m=False):
    ax, an = (W / 2, "middle") if ctr else (left, "start"); hd = S.get("header", "plain")
    if hd in ("rule", "bar"):
        if not m: R(left, y, 96 if hd == "rule" else 64, 8, S.get("accent", ink))
        y += 28
    if title:
        lines = [" ".join(title)] if full else title; ts = min(fit(l, FT, S.get("tsize", 84 if full else 60), CWd) for l in lines)
        for l in lines:
            y += ts * .9
            if not m: T(ax, y, l, FT, ts, ink, an)
            y += ts * .17
        y += 8
    if sub:
        words = sub.split(); one = fit(sub, FB, 25, CWd, it_sub)
        ls = [sub] if one >= 19 else [sub[:sub.rindex(", before") + 1], sub[sub.rindex(", before") + 2:]]
        sz = min(fit(l, FB, 25, CWd, it_sub) for l in ls)
        for l in ls:
            y += sz * 1.28
            if not m: T(ax, y, l, FB, sz, muted, an, it_sub)
    return y + 8
if S.get("layout") == "chart first":
    bh = block(0, True); ty = ftop - 36 - bh; block(ty); y0, y1 = B, ty - 50
    if top_logo: o.append(te_logo.logo(right, B - 10, 48))
else:
    y0 = block(B) + 34; y1 = ftop - 24
    if take: tz = fit(take, FN, 29, CWd); T(W / 2 if ctr else left, ftop - 20, take, FN, tz, ink, "middle" if ctr else "start"); y1 = ftop - 20 - tz - 22
x0, x1 = left, right; D = [("Ticket", TK, FC, TL, "film costs", PT), ("Snacks and drinks", SN, SC, SL, "buying them in", PS)]
def ticket(x, y, s, c=None):
    w, h, r = 1.7 * s, s, .17 * s
    o.append(f'<path d="M{x},{y} H{x+w} V{y+h/2-r} A{r},{r} 0 0 0 {x+w},{y+h/2+r} V{y+h} H{x} V{y+h/2+r} A{r},{r} 0 0 0 {x},{y+h/2-r} Z" fill="{c or BLU}"/>'); L(x + w * .68, y + h * .14, x + w * .68, y + h * .88, bg, 3, "5 5")
    for k, d in ((.3, .38), (.5, .3), (.7, .38)): R(x + w * .16, y + h * k - 2, w * d, 4, bg)
def popcorn(x, y, s):
    w, t, b = .92 * s, y + .34 * s, y + s
    for px, py, r in ((.16, .28, .15), (.84, .27, .15), (.28, .33, .13), (.73, .33, .13)): C(x + w * px, y + s * py, r * s, "#F7E5B6")
    for px, py, r in ((.38, .17, .17), (.62, .15, .17), (.5, .3, .17)): C(x + w * px, y + s * py, r * s, "#F0C33A")
    for i in range(5):
        a, c, n = i / 5, (i + 1) / 5, .13 * w; f = lambda q: x + n + (w - 2 * n) * q
        o.append(f'<polygon points="{x+w*a},{t} {x+w*c},{t} {f(c)},{b} {f(a)},{b}" fill="{"#D94437" if i % 2 == 0 else "#FFFFFF"}"/>')
def icon(i, x, yb, s): (ticket(x, yb - s * .72, s * .72) if i == 0 else popcorn(x, yb - s, s)); return s * 1.22 if i == 0 else s * .92
def headr(i, x, yb, maxw, size=34, s=62, anchor=None):
    t = f"{D[i][0]}: ${D[i][1]:.2f}"; iw = (s * 1.22 if i == 0 else s * .92) + 14; z = fit(t, FN, size, maxw - iw); icon(i, x, yb, s); T(x + iw, yb - 12, t, FN, z, ink)
m_ = lambda v: f"${v:.2f}"
if form == "cols":
    gap = CWd * S.get("gap", .13); cw = (CWd - gap) / 2; yt = y0 + 74; k = (y1 - yt) / TK
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        x = x0 + i * (cw + gap); a = y1 - tot * k; b = y1 - kp * k; headr(i, x, a - 10, cw)
        R(x, a, cw, b - a, COST, rad); R(x, b, cw, y1 - b, KEEP, rad)
        v = min(44, (b - a) * .42); c = (a + b) / 2
        if b - a > 78: T(x + 22, c + 2, m_(cost), FN, v, on(COST)); T(x + 22, c + v * .82, "goes on " + cl, FB, fit("goes on " + cl, FB, 25, cw - 40), on(COST))
        else: T(x + 22, c + 9, f"{m_(cost)} goes on {cl}", FN, fit(f"{m_(cost)} goes on {cl}", FN, 26, cw - 40), on(COST))
        c = (b + y1) / 2; v = min(78, (y1 - b) * .4); T(x + 22, c + v * .18, m_(kp), FN, v, on(KEEP)); T(x + 22, c + v * .18 + max(34, v * .5), "left for the cinema", FB, fit("left for the cinema", FB, 30, cw - 40), on(KEEP))
    L(x0, y1, x1, y1, ink, 3)
elif form == "hstack":
    ph = (y1 - y0) / 2; k = CWd / TK
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        a = y0 + i * ph; headr(i, x0, a + 66, CWd, 36); by = a + 80; bh = ph - 80 - (22 if i == 0 else 0)
        R(x0, by, kp * k, bh, KEEP, rad); R(x0 + kp * k, by, cost * k, bh, COST, rad); z = min(62, bh * .42); c = by + bh / 2
        T(x0 + 22, c + z * .15, m_(kp), FN, z, on(KEEP)); T(x0 + 22, c + z * .15 + 34, "left for the cinema", FB, 26, on(KEEP))
        w = cost * k; tx = x0 + kp * k + 18
        if w > 260: T(tx, c + z * .15, m_(cost), FN, z * .75, on(COST)); T(tx, c + z * .15 + 34, "goes on " + cl, FB, 26, on(COST))
        else:
            T(tx, c + z * .0, m_(cost), FN, fit(m_(cost), FN, 34, w - 28), on(COST)); T(tx, c + 28, "buying", FB, 20, on(COST)); T(tx, c + 50, "them in", FB, 20, on(COST))
elif form == "waterfall":
    gap = 60; cw = (CWd - gap) / 6; yt = y0 + 98; yb = y1 - 62; k = (yb - yt) / TK
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        gx = x0 + i * (3 * cw + gap); headr(i, gx, y0 + 46, 3 * cw, 30, 54)
        for j, (v, a, c, l1, l2) in enumerate(((tot, tot, BLU, "you", "spend"), (cost, tot, COST, "goes on", cl), (kp, kp, KEEP, "left for", "the cinema"))):
            x = gx + j * cw; w = cw * .84; R(x, yb - a * k, w, v * k, c, rad); t = ("−" if j == 1 else "") + m_(v)
            T(x + w / 2, yb - a * k - 10, t, FN, fit(t, FN, 27, cw), ink, "middle")
            T(x + w / 2, yb + 26, l1, FB, 20, ink, "middle"); T(x + w / 2, yb + 49, l2, FB, fit(l2, FB, 20, cw - 4), ink, "middle")
            if j < 2: yy = yb - (tot if j == 0 else kp) * k; L(x + w, yy, x + cw, yy, muted, 2, "3 5")
        L(gx, yb, gx + 2.84 * cw, yb, ink, 2.5)
elif form == "slope":
    xa, xb = x0 + CWd * .27, x1 - CWd * .27; yt, yb = y0 + 66, y1; lo = 0; k = (yb - yt) / 12; Y = lambda v: yb - v * k
    for x, t in ((xa, "Spent per visitor"), (xb, "Left for the cinema")): T(x, y0 + 22, t, FN, 25, ink, "middle"); L(x, yt - 12, x, yb, grid, 3)
    L(x0, yb, x1, yb, ink, 2); T(x0, yb - 8, "$0", FB, 18, muted)
    for i, c in ((0, BLU), (1, KEEP)):
        n, a, b = D[i][0], D[i][1], D[i][3]; L(xa, Y(a), xb, Y(b), c, 9); C(xa, Y(a), 14, c); C(xb, Y(b), 14, c)
        T(xa - 26, Y(a) + 4, m_(a), FN, 42, ink, "end"); T(xb + 26, Y(b) + 4, m_(b), FN, 42, ink)
        nm = "Snacks, drinks" if i else "Ticket"; T(xa - 26, Y(a) + 34, nm, FB, 23, ink, "end"); T(xb + 26, Y(b) + 34, nm, FB, 23, ink)
elif form in ("dots", "donut"):
    gap = 80; cw = (CWd - gap) / 2; sz = min(cw, y1 - y0 - 138)
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        x = x0 + i * (cw + gap) + (cw - sz) / 2; t = f"Each {'ticket' if i == 0 else 'snack'} dollar"; iw = icon(i, x, y0 + 54, 54); T(x + iw + 14, y0 + 40, t, FN, fit(t, FN, 31, sz - iw - 14), ink); gy = y0 + 74
        if form == "dots":
            q = sz / 10
            for j in range(100): C(x + (j % 10 + .5) * q, gy + (9 - j // 10 + .5) * q, q * .41, KEEP if j < p else COST)
        else:
            r = sz / 2 * .8; cx, cy = x + sz / 2, gy + sz / 2; ci = 2 * math.pi * r; sw = sz * .19
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{COST}" stroke-width="{sw}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{KEEP}" stroke-width="{sw}" stroke-dasharray="{ci*p/100} {ci}" transform="rotate(-90 {cx} {cy})"/>')
            T(cx, cy + sz * .05, f"{p}c", FN, sz * .22, ink, "middle"); T(cx, cy + sz * .13, "left", FB, sz * .075, ink, "middle")
        t1 = f"{p}c left for the cinema"; t2 = f"{100-p}c goes on {cl}"; T(x + sz / 2, gy + sz + 34, t1, FN, fit(t1, FN, 29, cw), KEEP if lum(KEEP) < 135 else ink, "middle"); T(x + sz / 2, gy + sz + 62, t2, FB, fit(t2, FB, 23, cw), muted, "middle")
elif form == "blocks":                       # area-true squares split by area
    s1 = min((CWd - 60) / (1 + math.sqrt(SN / TK)), y1 - y0 - 80); s2 = s1 * math.sqrt(SN / TK); xs = [x0, x0 + s1 + 60]; yb = y0 + 74 + s1
    extra = y1 - yb - 34; yb += max(0, extra / 2)
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        s = (s1, s2)[i]; x = xs[i]; a = yb - s; h = s * cost / tot; headr(i, x, a - 10, s, 31, 56); R(x, a, s, h, COST, rad); R(x, a + h, s, s - h, KEEP, rad)
        if h > 110: T(x + 20, a + h / 2 + 2, m_(cost), FN, 40, on(COST)); T(x + 20, a + h / 2 + 34, "goes on " + cl, FB, 24, on(COST))
        else: t = f"{m_(cost)} goes on {cl}"; T(x + 20, a + h / 2 + 9, t, FN, fit(t, FN, 25, s - 36), on(COST))
        c = a + (h + s) / 2; T(x + 20, c + 8, m_(kp), FN, 66, on(KEEP)); T(x + 20, c + 44, "left for the cinema", FB, fit("left for the cinema", FB, 27, s - 36), on(KEEP))
    T(x1, yb + 26, "Area of each square = dollars per visitor", FB, 17, muted, "end", it_sub)
elif form == "paired":
    gap = CWd * .1; gw = (CWd - gap) / 2; yt = y0 + 112; yb = y1 - 38; k = (yb - yt) / TK
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        gx = x0 + i * (gw + gap); icon(i, gx, y0 + 46, 54); T(gx + 76, y0 + 34, n, FN, fit(n, FN, 30, gw - 80), ink)
        for j, (v, c, l) in enumerate(((tot, COST, "spent"), (kp, KEEP, "left for cinema"))):
            w = gw * .46; x = gx + j * gw * .52; R(x, yb - v * k, w, v * k, c, rad); T(x + w / 2, yb - v * k - 10, m_(v), FN, 36, ink, "middle"); T(x + w / 2, yb + 28, l, FB, fit(l, FB, 22, w + 8), ink, "middle")
    L(x0, yb, x1, yb, ink, 3)
elif form == "receipt":
    rw = min(CWd, 760); rx = W / 2 - rw / 2; n_ = 26; z = rw / n_; ph = y1 - y0; pts = [(rx, y0)] + [(rx + i * z, y0 + (12 if i % 2 else 0)) for i in range(n_ + 1)] + [(rx + rw - i * z, y1 - (12 if i % 2 else 0)) for i in range(n_ + 1)]
    o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="#FFFFFF" stroke="{grid}" stroke-width="2.5"/>'); a, b = rx + 44, rx + rw - 44; q = (ph - 60) / 7.75; y = y0 + 34
    def ln(l, r, f, s, c=None): T(a, y, l, f, s, c); T(b, y, r, f, s, c, "end")
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        y += q * .95; iw = icon(i, a, y + 12, 56); T(a + iw + 14, y, n, FN, 35, ink); T(b, y, m_(tot), FN, 35, ink, "end")
        y += q * .9; ln(("Film costs" if i == 0 else "Buying them in"), "−" + m_(cost), FB, 30, muted)
        y += q * .45; L(a, y, b, y, ink, 2, "6 6"); y += 12; R(a - 14, y, rw - 60, q * .95, KEEP, rad); y += q * .95 / 2 + 13; T(a + 4, y, "Left for the cinema", FN, 35, on(KEEP)); T(b - 4, y, m_(kp), FN, 46, on(KEEP), "end"); y += q * .95 / 2 - 13 + q * .55
elif form == "fill":                         # ticket and popcorn tub filled to the exact share of their AREA
    gap = 70; cw = (CWd - gap) / 2; h = y1 - y0 - 150; 
    for i, (n, tot, cost, kp, cl, p) in enumerate(D):
        x = x0 + i * (cw + gap); w = cw * .92; xx = x + (cw - w) / 2; yb = y0 + h + 22; ya = y0 + 40 if i == 0 else y0 + 110; hh = yb - ya
        if i == 0:
            r = 30; d = f"M{xx},{ya} H{xx+w} V{ya+hh*.3-r} A{r},{r} 0 0 0 {xx+w},{ya+hh*.3+r} V{yb} H{xx} V{ya+hh*.3+r} A{r},{r} 0 0 0 {xx},{ya+hh*.3-r} Z"
            A = w * hh - math.pi * r * r; fh = A * p / 100 / w
        else:
            n_ = .11 * w; d = f"M{xx},{ya} H{xx+w} L{xx+w-n_},{yb} H{xx+n_} Z"; wb = w - 2 * n_; A = (w + wb) / 2 * hh; s_ = 2 * n_ / hh; fh = (-wb + math.sqrt(wb * wb + 2 * s_ * A * p / 100)) / s_
            for j in range(9): C(xx + w * (.06 + .11 * j), ya - 8 - (26 if j % 2 else 4), 36, "#F0C33A" if j % 2 else "#F7E5B6")
        if i == 0: assert yb - fh > ya + hh * .3 + r
        o.append(f'<clipPath id="k{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{COST}"/><g clip-path="url(#k{i})"><rect x="{xx}" y="{yb-fh}" width="{w}" height="{fh}" fill="{KEEP}"/></g>')
        if i == 0: L(xx + 34, ya + hh * .3, xx + w - 34, ya + hh * .3, bg, 4, "8 8")
        T(xx + w / 2, yb - fh / 2 + 22, f"{p}%", FN, 92, on(KEEP), "middle"); T(xx + w / 2, yb - fh / 2 + 58, "left for the cinema", FB, fit("left for the cinema", FB, 27, w * .74), on(KEEP), "middle")
        T(x + cw / 2, yb + 44, f"{n}: {m_(tot)}", FN, fit(f"{n}: {m_(tot)}", FN, 33, cw), ink, "middle"); T(x + cw / 2, yb + 78, f"{m_(kp)} left after {cl}", FB, fit(f"{m_(kp)} left after {cl}", FB, 25, cw), muted, "middle")
elif form == "sankey":
    nw = 24; tot = TK + SN; g = 46; yt = y0 + 40; k = (y1 - yt - 2 * g) / tot; xs = [x0, x1 - nw]
    tops = [yt + g / 2, yt + g / 2 + TK * k + g]; K = TL + SL; yk = yt; yf = yk + K * k + g; ys = yf + FC * k + g
    fl = [(0, 0, TL, yk, KEEP), (0, TL, FC, yf, COST), (1, 0, SL, yk + TL * k, KEEP), (1, SL, SC, ys, COST)]
    for i, off, v, yd, c in fl:
        a = tops[i] + off * k; h = v * k; xm = W / 2; q0, q1 = x0 + nw, x1 - nw
        o.append(f'<path d="M{q0},{a} C{xm},{a} {xm},{yd} {q1},{yd} V{yd+h} C{xm},{yd+h} {xm},{a+h} {q0},{a+h} Z" fill="{mix(bg, c, .55)}"/>')
        T(q0 + 190 if False else xm, 0, "", FB, 10)
    for i in (0, 1): R(x0, tops[i], nw, D[i][1] * k, (BLU, S.get("third", "#F0C33A"))[i]); c = tops[i] + D[i][1] * k / 2; c += (50 if i == 0 else 0); T(x0 + nw + 16, c, m_(D[i][1]), FN, 44, ink); T(x0 + nw + 16, c + 32, D[i][0], FB, 25, ink)
    R(x1 - nw, yk, nw, K * k, KEEP); T(x1, yk - 16, f"Left for the cinema: {m_(K)}", FN, 30, ink, "end")
    for y, v, l in ((yk, TL, "from the ticket"), (yk + TL * k, SL, "from snacks and drinks")): m = y + v * k / 2; T(x1 - nw - 16, m + 2, m_(v), FN, 46, ink, "end"); T(x1 - nw - 16, m + 34, l, FB, 24, ink, "end")
    for y, v, l in ((yf, FC, "goes on film costs"), (ys, SC, "goes on buying them in")):
        R(x1 - nw, y, nw, v * k, COST); m = y + v * k / 2
        if v * k > 110: T(x1 - nw - 16, m, m_(v), FN, 40, ink, "end"); T(x1 - nw - 16, m + 32, l, FB, 24, ink, "end")
        else: T(x1 - nw - 16, m + 9, f"{m_(v)} {l}", FN, 24, ink, "end")
elif form == "lines":                        # line-by-line horizontal waterfall
    rows = [("Ticket", TK, 0, BLU), ("Film costs", FC, TL, COST), ("Left from the ticket", TL, 0, KEEP), None, ("Snacks and drinks", SN, 0, BLU), ("Buying them in", SC, SL, COST), ("Left from snacks and drinks", SL, 0, KEEP)]
    u = (y1 - y0) / 6.5; y = y0; k = (CWd - 130) / TK
    for r in rows:
        if r is None: y += u * .5; continue
        n, v, s, c = r; big = c == KEEP; T(x0, y + 25, n, FN if big else FB, 26, ink); R(x0 + s * k, y + 38, v * k, u - 62, c, rad); t = ("−" if c == COST else "") + m_(v); T(x0 + (s + v) * k + 12, y + 38 + (u - 62) / 2 + 12, t, FN, 36, ink); y += u
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(x for x in o if x) + "</svg>")
