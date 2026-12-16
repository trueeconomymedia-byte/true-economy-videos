#!/usr/bin/env python3
"""Parametric picture builder, price_of 16 Dec 2026 (a tank of petrol by country): A-F looks, R-Z and J-M drafts. draft.py SPEC.json OUT.svg"""
import sys, json, math, subprocess, html, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, HERE)
from PIL import ImageFont
import te_footer, te_logo, te_headbar, te_lib
from data import ROWS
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
def flag(x, y, r, code):
    c = te_lib.Card()
    with c.group("z"): c.flag(x, y, r, code)
    t_ = "".join(str(q) for q in c.groups["z"])
    for a_, b_ in (("#1F3C88", "#17458F"), ("#2E8B57", "#2E8F6C"), ("#D7243A", "#D94437"), ("#DC143C", "#D94437"), ("#DD0000", "#D94437"), ("#F1BF00", "#E8B83A"), ("#FFCE00", "#E8B83A")): t_ = t_.replace(a_, b_)
    o.append(t_.replace('id="f', f'id="q{len(o)}f').replace("url(#f", f"url(#q{len(o)}f"))
def lum(h): r, g_, b = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return .299*r + .587*g_ + .114*b
on = lambda c: "#FFFFFF" if lum(c) < 150 else ink
col = lambda n: HI if n == "Netherlands" else LO if n == "US" else MID
usd = lambda t: f"${t:.0f}"; N = len(ROWS); TOP = ROWS[0][2]; NAME = {"Netherlands": "Netherlands"}
R(0, 0, W, H, bg); left, right = B, W - B; cw = right - left; ctr = g("text_align") == "centre"
title = g("title", ["A tank of petrol costs $116 in", "the Netherlands, $46 in the US"]); sub = g("sub", "Price of 50 litres (13.2 US gallons) of petrol, in US dollars, 7 December 2026")
take = g("takeaway"); src = g("source", "Sources: European Commission, UK DESNZ, Japan METI, US EIA, ECB · standard grade, tax included")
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
if not title: y0 = B + (34 if sub else 0); y1 = ft - 24; (T(left, B + 18, sub, FB, fit(sub, FB, 24, cw, it), muted, it=it) if sub else None)
elif chart_first:
    bh = block(0, False); ty = ft - 34 - bh; block(ty); y0 = B; y1 = ty - 56
else: y0 = block(B) + g("gap_top", 34); y1 = ft - 26
if take: T(left, ft - 20, take, FN, fit(take, FN, 26, cw), ink); y1 = ft - 72
x0, x1 = left, right; form = g("form", "hbars")
def rows(y0, y1): p = (y1 - y0) / N; return [(y0 + (i + .5) * p, p, *r) for i, r in enumerate(ROWS)]
if form in ("hbars", "lolli", "extra", "drops", "inside"):
    fl = g("flags", True) and form != "inside"; ns = g("name_size", 26)
    bx = x0 if form == "inside" else x0 + max(tw(r[0], FN, ns) for r in ROWS) + (60 if fl else 0) + 20
    vs = g("val_size", 32); mw = x1 - bx - tw("$116", FN, vs) - 16
    if form == "extra":
        US = ROWS[-1][2]; ky = y0 + 16; R(bx, ky - 16, 20, 20, LO); T(bx + 28, ky + 1, "what Americans pay", FB, 20); k2 = bx + 48 + tw("what Americans pay", FB, 20) + 20; R(k2, ky - 16, 20, 20, HI); T(k2 + 28, ky + 1, "extra paid on top", FB, 20); y0 += 44
    if form == "drops":
        n_ = 12; st = min((x1 - bx - tw("$116", FN, vs) - 18) / n_, 70); T(x0, y0 + 8, "Each drop = $10 of petrol", FB, 21, muted, it=it); y0 += 30
    for yc, p, n, l, t, cd in rows(y0, y1):
        if form == "inside":
            bh = p * .8; w = mw * t / TOP; R(x0, yc - bh/2, w, bh, col(n), rad); flag(x0 + 36, yc, min(22, bh*.36), cd); T(x0 + 70, yc + ns*.36, n, FN, ns, on(col(n))); T(x0 + w + 14, yc + vs*.36, usd(t), FN, vs)
            if g("litre", True): T(x0 + 82 + tw(n, FN, ns), yc + ns*.34, f"${l:.2f}/l", FB, 19, on(col(n))) if w > 82 + tw(n, FN, ns) + 90 else None
            continue
        if fl: flag(x0 + 22, yc, 21, cd)
        tx = x0 + (56 if fl else 0)
        if g("litre", True) and p > 62: T(tx, yc + 1, n, FN, ns); T(tx, yc + 24, f"${l:.2f} a litre", FB, 18, muted)
        else: T(tx, yc + ns*.36, n, FN, ns)
        if form == "hbars":
            bh = p * g("bar_frac", .56); w = mw * t / TOP; R(bx, yc - bh/2, w, bh, col(n), rad); T(bx + w + 12, yc + vs*.36, usd(t), FN, vs)
        elif form == "extra":
            bh = p * .58; w = mw * US / TOP; R(bx, yc - bh/2, w, bh, LO); R(bx + w, yc - bh/2, mw * (t - US) / TOP, bh, HI)
            if n != "US" and mw*(t-US)/TOP > 60: T(bx + w + mw*(t-US)/TOP/2, yc + 8, f"+{usd(round(t)-round(US))}", FN, 23 if mw*(t-US)/TOP > 80 else 20, "#FFFFFF", "middle")
            T(bx + mw*t/TOP + 12, yc + vs*.36, usd(t), FN, vs)
        elif form == "lolli":
            w = mw * t / TOP; L(bx, yc, bx + w, yc, col(n) if n in ("US", "Netherlands") else MID, 5); C(bx + w, yc, 15, col(n) if n in ("US", "Netherlands") else g("dot", MID)); T(bx + w + 26, yc + vs*.36, usd(t), FN, vs)
        elif form == "drops":
            s = min(st * .84, p * .66)
            for j in range(math.ceil(t / 10)):
                fr = min(1, t / 10 - j); cx = bx + j * st + st / 2; top = yc - s*.6; h = s * 1.2; uid = f"d{len(o)}"
                d = f"M{cx:.1f} {top:.1f}C{cx+s*.16:.1f} {top+h*.3:.1f} {cx+s*.42:.1f} {top+h*.45:.1f} {cx+s*.42:.1f} {top+h*.66:.1f}A{s*.42:.1f} {h*.34:.1f} 0 1 1 {cx-s*.42:.1f} {top+h*.66:.1f}C{cx-s*.42:.1f} {top+h*.45:.1f} {cx-s*.16:.1f} {top+h*.3:.1f} {cx:.1f} {top:.1f}Z"
                if fr > .995: o.append(f'<path d="{d}" fill="{col(n)}"/>')
                else: o.append(f'<clipPath id="{uid}"><rect x="{cx-s*.42:.1f}" y="{top:.1f}" width="{s*.84*fr:.1f}" height="{h:.1f}"/></clipPath><path d="{d}" fill="{col(n)}" clip-path="url(#{uid})"/>')
            T(x1, yc + vs*.36, usd(t), FN, vs, a="end")
    if form == "hbars": R(bx - 3, y0, 3, y1 - y0, ink)
    if form == "lolli": L(bx, y0, bx, y1, muted, 1.5)
elif form in ("cols", "tanks"):
    nb = 70; py1 = y1 - nb; p = (x1 - x0) / N; bw = p * g("bar_frac", .66); py0 = y0 + 34
    for i, (n, l, t, cd) in enumerate(ROWS):
        cx = x0 + (i + .5) * p
        if form == "cols":
            h = (py1 - py0) * t / TOP; R(cx - bw/2, py1 - h, bw, h, col(n), rad); T(cx, py1 - h - 10, usd(t), FN, g("val_size", 30), a="middle")
        else:
            lit = 50 / l; cap = 60; hh = py1 - py0; R(cx - bw/2, py0, bw, hh, g("empty", "#EDE7DA"), 10); fh = hh * lit / cap; uid = f"t{i}"
            o.append(f'<clipPath id="{uid}"><rect x="{cx-bw/2:.1f}" y="{py0:.1f}" width="{bw:.1f}" height="{hh:.1f}" rx="10"/></clipPath><rect x="{cx-bw/2:.1f}" y="{py1-fh:.1f}" width="{bw:.1f}" height="{fh:.1f}" fill="{col(n)}" clip-path="url(#{uid})"/>')
            T(cx, py1 - fh - 12, f"{lit:.1f}", FN, fit(f"{lit:.1f}", FN, 28, bw - 4), a="middle")
        flag(cx, py1 + 26, 17, cd); T(cx, py1 + 66, n, FN, fit(n, FN, 20, p - 4), a="middle")
    if form == "cols": R(x0, py1, x1 - x0, 3, ink)
elif form == "bubbles":
    rs = [ROWS[:5], ROWS[5:]]; k = min((x1 - x0) * .94 / sum(2 * math.sqrt(r[2]) for r in rs[0]), (y1 - y0 - 110) / (2 * math.sqrt(TOP) + 2 * math.sqrt(rs[1][0][2])))
    used = 2*k*(math.sqrt(TOP)+math.sqrt(rs[1][0][2])) + 110; yy = y0 + (y1 - y0 - used) / 2
    for row in rs:
        rr = [math.sqrt(r[2]) * k for r in row]; gp = ((x1 - x0) - 2 * sum(rr)) / (len(row) + (1 if len(row) < 5 else -1)); xx = x0 + (gp if len(row) < 5 else 0); m = max(rr)
        for (n, l, t, cd), r in zip(row, rr):
            c_ = col(n); C(xx + r, yy + m, r, c_); T(xx + r, yy + m + 15, usd(t), FN, 42 if r > 70 else 36, on(c_), "middle"); flag(xx + r - tw(n, FN, 21)/2 - 18, yy + 2*m + 24, 13, cd); T(xx + r, yy + 2*m + 31, n, FN, 21, a="middle"); xx += 2*r + gp
        yy += 2*m + 66
    T(x1, y1 + 4, "Circle area = price of the tank", FB, 17, muted, "end")
elif form == "strip":
    ax = y0 + (y1 - y0) * .5; X = lambda v: x0 + (x1 - x0) * v / 120; R(x0, ax - 2, x1 - x0, 4, ink)
    for v in range(0, 121, 20): L(X(v), ax - 9, X(v), ax + 9, ink, 2.5)
    lv = {"Netherlands": 1, "France": -1, "Germany": 2.15, "Italy": -2.15, "UK": 1, "Spain": -1, "Poland": 1, "Japan": -1, "US": 1}; U = (y1 - y0) * .5 / 2.95
    sh = {"Netherlands": 0, "UK": -46, "France": 46, "Germany": 0, "Italy": 0}
    for n, l, t, cd in ROWS:
        s = 1 if lv[n] > 0 else -1; tip = ax + lv[n] * U; xx = X(t); tx = min(xx + sh.get(n, 0), x1 - 46)
        o.append(f'<polyline points="{xx:.1f},{ax:.1f} {xx:.1f},{tip - s*U*.18:.1f} {tx:.1f},{tip:.1f}" fill="none" stroke="{grid}" stroke-width="2.5"/>')
        C(xx, ax, 13, col(n) if n in ("US", "Netherlands") else g("dot", MID)); yy = tip + (26 if s > 0 else -44)
        T(tx, yy + 8, usd(t), FN, 34, HI if n == "Netherlands" else LO if n == "US" else ink, "middle"); T(tx, yy + 36, n, FN, 20, muted, "middle")
    for v in (0, 120): T(X(v), ax + 38, f"${v}", FB, 18, muted, "start" if v == 0 else "end")
elif form == "board":
    hx = [x0 + 18, x0 + (x1-x0)*.60, x1 - 18]; hd = y0 + 22; T(hx[0], hd, "Country", FB, 21, muted); T(hx[1], hd, "One litre", FB, 21, muted, "end"); T(hx[2], hd, "Full tank, 50 litres", FB, 21, muted, "end"); yy0 = y0 + 40
    for i, (yc, p, n, l, t, cd) in enumerate(rows(yy0, y1)):
        c_ = HI if n == "Netherlands" else LO if n == "US" else (g("rowa", "#F3EEE2") if i % 2 else g("rowb", "#E9E2D2")); R(x0, yc - p*.46, x1 - x0, p*.92, c_, 8); k = on(c_)
        flag(hx[0] + 24, yc, 23, cd); T(hx[0] + 64, yc + 11, n, FN, 31, k); T(hx[1], yc + 11, f"${l:.2f}", FN, 30, k, "end"); T(hx[2], yc + 16, usd(t), FN, 46, k, "end")
elif form == "table":
    hx = [x0, x0 + (x1-x0)*.48, x0 + (x1-x0)*.52]; T(x0, y0 + 14, "Country", FB, 19, muted); T(hx[1], y0 + 14, "A litre", FB, 19, muted, "end"); T(hx[2], y0 + 14, "A 50-litre tank", FB, 19, muted); yy = y0 + 28; L(x0, yy, x1, yy, ink, 2.5); mw = x1 - hx[2] - tw("$116", FN, 30) - 14
    for yc, p, n, l, t, cd in rows(yy, y1):
        flag(x0 + 20, yc, 19, cd); T(x0 + 52, yc + 9, n, FN, 27); T(hx[1], yc + 9, f"${l:.2f}", FB, 26, muted, "end"); w = mw * t / TOP; R(hx[2], yc - p*.2, w, p*.4, col(n), rad); T(hx[2] + w + 12, yc + 10, usd(t), FN, 30); L(x0, yc + p/2, x1, yc + p/2, grid, 1.5)
if logo == "full" and chart_first: o.append(te_logo.logo(W - 40, H - 40 - 46, 50)) if g("logo_low") else o.append(te_logo.logo(W - 44, 0 + y1 - 64, 56))
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
