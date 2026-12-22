#!/usr/bin/env python3
"""Parametric picture builder, biggest_companies 18 Dec 2026 (Britain's biggest supermarkets): A-F looks, R-Z and J-M drafts. draft.py SPEC.json OUT.svg"""
import sys, json, math, subprocess, html, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, HERE)
from PIL import ImageFont
import te_footer, te_logo, te_headbar, te_lib
from data import ROWS as RAW, OTHERS
ROWS = [(n.replace("'", "’"), v, o) for n, v, o in RAW]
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
BR = {"Tesco": "#3A6FC4", "Sainsbury’s": "#DD7F2E", "Asda": "#2E8F6C", "Aldi": "#1F2F63", "Lidl": "#E8B83A", "Morrisons": "#0B6348", "Co-op": "#B5CBE6", "Waitrose": "#B5D9CB", "Ocado": "#9C4A8C", "Iceland": "#D94437"}
UP = ("Lidl", "Ocado")
col = lambda n: BR.get(n, "#A3978A") if g("brand") else HI if n in UP else LO
pc = lambda v: f"{v:.1f}%"; N = len(ROWS); TOP = ROWS[0][1]
R(0, 0, W, H, bg); left, right = B, W - B; cw = right - left; ctr = g("text_align") == "centre"
title = g("title", ["Britain’s biggest supermarkets"]); sub = g("sub", "Share of grocery sales, 12 weeks to 29 November 2026")
take = g("takeaway"); src = g("source", "Source: Worldpanel by Numerator, 8 December 2026 · Great Britain · M&S not included")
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
if take: T(left, ft - 20, take, FN, fit(take, FN, g("take_size", 22), cw), g("notecol", ink)); y1 = ft - 72
x0, x1 = left, right; form = g("form", "hbars")
def rows(y0, y1, R_=ROWS): p = (y1 - y0) / len(R_); return [(y0 + (i + .5) * p, p, *r) for i, r in enumerate(R_)]
def note(x, y, n, s_=20):
    if n in UP and g("notes", True): T(x, y, f"up {dict((a, round(b - c, 1)) for a, b, c in ROWS)[n]} points in a year", FN, s_, g("notecol", HI))
def seam(x, y, w, h): R(x, y, w, h, bg)
vs = g("val_size", 31); ns = g("name_size", 26)
if form in ("hbars", "lolli", "inside"):
    bx = x0 if form == "inside" else x0 + max(tw(r[0], FN, ns) for r in ROWS) + 24; mw = x1 - bx - tw("28.0%", FN, vs) - 16
    for yc, p, n, v, o_ in rows(y0, y1):
        w = mw * v / TOP; nx = bx + w + 12 + tw(pc(v), FN, vs) + 14
        if form != "inside": T(x0, yc + ns*.36, n, FN, ns)
        if form == "lolli": L(bx, yc, bx + w, yc, col(n), 5); C(bx + w, yc, 14, col(n)); T(bx + w + 25, yc + vs*.36, pc(v), FN, vs); note(nx + 14, yc + 7, n); continue
        bh = p * (g("bar_frac", .58) if form == "hbars" else .8); R(bx, yc - bh/2, w, bh, col(n), rad)
        if form == "inside":
            need = tw(n, FN, ns) + 30
            if need < w: T(bx + 16, yc + ns*.36, n, FN, ns, on(col(n))); T(bx + w + 12, yc + vs*.36, pc(v), FN, vs); note(nx, yc + 7, n)
            else: T(bx + w + 12, yc + ns*.36, n, FN, ns); e = bx + w + 12 + tw(n, FN, ns) + 14; T(e, yc + vs*.36, pc(v), FN, vs); note(e + tw(pc(v), FN, vs) + 14, yc + 7, n)
        else: T(bx + w + 12, yc + vs*.36, pc(v), FN, vs); note(nx, yc + 7, n)
    if form == "hbars": R(bx - 3, y0, 3, y1 - y0, ink)
    if form == "lolli": L(bx, y0, bx, y1, muted, 1.5)
elif form == "cols":
    py1 = y1 - 34; p = (x1 - x0) / N; bw = p * g("bar_frac", .68); py0 = y0 + 36
    for i, (n, v, o_) in enumerate(ROWS):
        cx = x0 + (i + .5) * p; h = (py1 - py0) * v / TOP; R(cx - bw/2, py1 - h, bw, h, col(n), rad); T(cx, py1 - h - 10, pc(v), FN, fit(pc(v), FN, vs, p - 4), a="middle"); T(cx, py1 + 30, n, FN, fit(n, FN, 20, p - 4), a="middle")
    R(x0, py1, x1 - x0, 3, ink)
    if g("notes", True): tx = x1; R(tx - 330, y0 + 40, 20, 20, HI); T(tx - 302, y0 + 57, "Gained most share in a year", FB, 21)
elif form == "receipt":
    rw = min(x1 - x0, 760); rx = (W - rw) / 2; z = 13; top = y0; bot = y1; pts = [(rx, top)]
    k = int(rw // (2*z)); st = rw / k
    for i in range(k): pts += [(rx + (i + .5) * st, top + z), (rx + (i + 1) * st, top)]
    pts.append((rx + rw, bot)); 
    for i in range(k, 0, -1): pts += [(rx + (i - .5) * st, bot - z), (rx + (i - 1) * st, bot)]
    o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="#FFFFFF" stroke="{grid}" stroke-width="2"/>')
    ix, ax = rx + 46, rx + rw - 46; R_ = [(n, v) for n, v, _ in ROWS] + [("Everyone else", OTHERS)]; a0 = top + 44; a1 = bot - 118; p = (a1 - a0) / len(R_)
    for i, (n, v) in enumerate(R_):
        yy = a0 + (i + .5) * p + 10; c_ = HI if n in UP else muted if i == 10 else ink; T(ix, yy, n, FN, 30, c_); t_ = f"£{v:.2f}"; T(ax, yy, t_, FN, 30, c_, "end"); L(ix + tw(n, FN, 30) + 14, yy - 4, ax - tw(t_, FN, 30) - 14, yy - 4, grid, 2.5, "2 9")
    assert abs(sum(v for _, v in R_) - 100) < 1e-6; L(ix, a1 + 10, ax, a1 + 10, ink, 3); T(ix, a1 + 64, "Total", FN, 40); T(ax, a1 + 64, "£100.00", FN, 40, a="end")
elif form == "waffle":                                   # 10 x 10 squares = 100%, filled continuously so part-squares are exact
    sz = min(y1 - y0, (x1 - x0) * .58); cell = sz / 10; gp = cell * .1; cum = 0; alt = g("alt", [LO, MID]); wc = {}; j = 0; R_ = [(n, v) for n, v, _ in ROWS] + [("Everyone else", OTHERS)]
    for i, (n, v) in enumerate(R_):
        if n in UP: c_ = HI
        elif i == 10: c_ = g("rest", "#D9CFBF")
        else: c_ = alt[j % 2]; j += 1
        wc[n] = c_; a, b = cum, cum + v; cum = b
        for q in range(int(a), min(100, math.ceil(b - 1e-9))):
            f0, f1 = max(0, a - q), min(1, b - q); cw_ = cell - gp; R(x0 + (q % 10) * cell + cw_ * f0, y0 + (q // 10) * cell, cw_ * (f1 - f0), cw_, c_)
    lx = x0 + sz + 34; p = sz / 11
    for i, (n, v) in enumerate(R_): yy = y0 + (i + .5) * p; R(lx, yy - 11, 22, 22, wc[n]); T(lx + 34, yy + 8, n, FN, 23); T(x1, yy + 8, pc(v), FN, 24, a="end")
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
        n, v = r; c_ = g("rest", "#D9CFBF") if n == "Others" else col(n); R(x + 3, y + 3, w - 6, h - 6, c_, rad); k = on(c_); big = v > 15
        if h < 90: T(x + 14, y + h/2 + 8, f"{n} {pc(v)}", FN, fit(f"{n} {pc(v)}", FN, 22, w - 26), k); return
        s1 = fit(n, FN, 44 if big else 27, w - 30); T(x + 16, y + 12 + s1 * .85, n, FN, s1, k); s2 = fit(pc(v), FN, 60 if big else 31, w - 30); T(x + 16, y + 18 + s1 * .95 + s2 * .9, pc(v), FN, s2, k)
    sq([(n, v) for n, v, _ in ROWS] + [("Others", OTHERS)], x0, y0, x1 - x0, y1 - y0)
elif form == "tins":                                      # unit columns: one tin = 1% of sales, last tin cut to the exact part
    T(x0, y0 + 10, "Each tin = 1% of grocery sales", FB, 21, muted); py1 = y1 - 34; p = (x1 - x0) / N; per = 2; st = (py1 - y0 - 60) / 14; tw_ = min(p * .42, st * 1.25); th = st * .84
    for i, (n, v, _) in enumerate(ROWS):
        cx = x0 + (i + .5) * p
        for q in range(math.ceil(v - 1e-9)):
            fr = min(1, v - q); xx = cx - tw_ - 1 + (q % 2) * (tw_ + 2); yb = py1 - (q // 2) * st - 2; hh = th * fr; R(xx, yb - hh, tw_, hh, col(n), 3 if fr == 1 else 0)
            if fr == 1: R(xx, yb - th * .66, tw_, th * .30, bg)
        T(cx, py1 - math.ceil(math.ceil(v) / 2) * st - 8, pc(v), FN, fit(pc(v), FN, 25, p - 6), a="middle"); T(cx, py1 + 30, n, FN, fit(n, FN, 20, p - 4), a="middle")
    R(x0, py1, x1 - x0, 3, ink)
elif form == "steps":                                     # running total
    bx = x0 + max(tw(r[0], FN, ns) for r in ROWS) + 22; mw = x1 - bx; X = lambda v: bx + mw * v / 100; y0 += 44; cum = 0
    L(X(50), y0 - 8, X(50), y1, ink, 2.5, "3 8"); T(X(50), y0 - 18, "Half of all grocery sales", FN, 22, a="middle"); R_ = rows(y0, y1)
    for i, (yc, p, n, v, o_) in enumerate(R_):
        bh = p * .6; T(x0, yc + ns*.36, n, FN, ns); R(X(cum), yc - bh/2, X(v) - bx, bh, col(n), rad); cum += v; lb = f"{cum:.1f}%"
        if cum < 85: R(X(cum) + 6, yc - 16, tw(lb, FN, 26) + 12, 34, bg); T(X(cum) + 12, yc + 9, lb, FN, 26)
        else: T(X(cum - v) - 12, yc + 9, lb, FN, 26, a="end")
        if i < N - 1: L(X(cum), yc + bh/2, X(cum), R_[i+1][0] - bh/2, muted, 1.5)
elif form == "pairs":                                     # Aldi + Lidl as one bar
    d = {n: v for n, v, _ in ROWS}; G = sorted([(n, [(n, v)]) for n, v in d.items() if n not in ("Aldi", "Lidl")] + [("Aldi + Lidl", [("Aldi", d["Aldi"]), ("Lidl", d["Lidl"])])], key=lambda q: -sum(v for _, v in q[1]))
    bx = x0 + max(tw(q[0], FN, ns) for q in G) + 22; mw = x1 - bx - tw("28.0%", FN, vs) - 16; p = (y1 - y0) / len(G)
    for i, (n, ps) in enumerate(G):
        yc = y0 + (i + .5) * p; bh = p * .6; T(x0, yc + ns*.36, n, FN, ns); xx = bx; duo = len(ps) > 1
        for j, (m, v) in enumerate(ps):
            w = mw * v / TOP; c_ = (HI if j == 0 else g("hi2", MID)) if duo else LO; R(xx, yc - bh/2, w, bh, c_)
            if duo: T(xx + 14, yc + 8, f"{m} {v:.1f}", FN, 23, on(c_))
            xx += w
        T(xx + 12, yc + vs*.36, pc(sum(v for _, v in ps)), FN, vs)
    R(bx - 3, y0, 3, y1 - y0, ink)
elif form == "strip":
    R_ = [(n, v) for n, v, _ in ROWS] + [("Everyone else", OTHERS)]; sh = min(170, (y1 - y0) * .24); xx = x0; alt = g("alt", [LO, MID]); j = 0; cs = {}
    for i, (n, v) in enumerate(R_):
        if n in UP: c_ = HI
        elif i == 10: c_ = g("rest", "#D9CFBF")
        else: c_ = alt[j % 2]; j += 1
        cs[n] = c_; w = (x1 - x0) * v / 100; R(xx, y0, w - 2, sh, c_)
        if w > 100: T(xx + 10, y0 + sh - 16, n, FN, fit(n, FN, 22, w - 18), on(c_))
        if w > 70: T(xx + 10, y0 + 36, pc(v), FN, fit(pc(v), FN, 28, w - 18), on(c_))
        xx += w
    ly = y0 + sh + 40; cols_ = 2; cwid = (x1 - x0 - 50) / 2; p = (y1 - ly) / 6
    for i, (n, v) in enumerate(R_):
        cx = x0 + (i // 6) * (cwid + 50); yy = ly + (i % 6 + .5) * p; R(cx, yy - 12, 24, 24, cs[n]); T(cx + 36, yy + 9, (f"{i+1}. " if i < 10 else "") + n, FN, 26); T(cx + cwid, yy + 9, pc(v), FN, 28, a="end"); L(cx, yy + p/2, cx + cwid, yy + p/2, grid, 1.5)
elif form == "table":
    hx = [x0, x0 + 54, x0 + (x1-x0)*.36]; T(hx[1], y0 + 14, "Supermarket", FB, 19, muted); T(hx[2], y0 + 14, "Share of grocery sales", FB, 19, muted); yy = y0 + 28; L(x0, yy, x1, yy, ink, 2.5); mw = x1 - hx[2] - tw("28.0%", FN, 29) - 14
    for i, (yc, p, n, v, o_) in enumerate(rows(yy, y1)):
        T(x0, yc + 9, str(i + 1), FN, 26, muted); T(hx[1], yc + 9, n, FN, 27); w = mw * v / TOP; R(hx[2], yc - p*.2, w, p*.4, col(n), rad); T(hx[2] + w + 12, yc + 10, pc(v), FN, 29); note(hx[2] + w + 12 + tw(pc(v), FN, 29) + 14, yc + 8, n, 19); L(x0, yc + p/2, x1, yc + p/2, grid, 1.5)
if logo == "full" and chart_first: o.append(te_logo.logo(W - 44, y1 - 64, 56))
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
