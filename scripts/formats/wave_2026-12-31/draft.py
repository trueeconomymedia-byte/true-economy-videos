#!/usr/bin/env python3
"""Parametric picture builder, wave 31 Dec 2026 (military spending by country): A-F looks, R-Z and J-M drafts. draft.py SPEC.json OUT.svg"""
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
title = g("title", ["Who spends the most on their military?"]); sub = g("sub", "Military spending a year, billion US dollars at 2024 prices · 2000 vs 2025")
take = g("takeaway"); src = g("source", "Source: SIPRI Military Expenditure Database, 2026 · some figures SIPRI estimates")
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
x0, x1, form = left, right, g("form")
rest = g("rest", "#D9CFBF"); SEC, THD = g("second", "#1F2F63"), g("third", "#2E8F6C"); f1 = lambda v: f"{v:,.0f}" if v >= 100 else f"{v:.1f}"; hh = y1 - y0
col = (lambda n: FC[n]) if g("flagcol") else (lambda n: HI if n == "China" else SEC if n == "US" else THD if n == g("third_on", "UK") else rest)
MX = max(max(B25.values()), max(A.values())) * 1.01; MX2 = max(max(B25[n], A[n]) for n in ORD[5:]) * 1.05
pale = lambda c: mix(c, bg, .62); ns = g("name_size", 22); vs = g("val_size", 22); nw = max(tw(n, FB, ns) for n in ORD) + 14
def key2(x, y, c0, t0, c1, t1, s=19):
    R(x, y - 15, 18, 18, c0); T(x + 26, y, t0, FB, s, muted); x += 26 + tw(t0, FB, s) + 34; R(x, y - 15, 18, 18, c1); T(x + 26, y, t1, FB, s, muted)
if form == "ribbon":
    ins = g("inside", True); GAP = 5; yt = y0 + 34; k = (y1 - yt - 9 * GAP) / sum(B25.values()); ls = g("label", 19)
    lw = max(tw(n, FB, ls) for n in ORD) + (26 if ins else 58); X0, X1 = x0 + lw, x1 - lw; G1 = {}; y = yt
    for n in ORD: G1[n] = (y, B25[n] * k); y += B25[n] * k + GAP
    h0 = {n: A[n] * k for n in A}; gp = [max(GAP, ls * 1.15 - (h0[a] + h0[b]) / 2) for a, b in zip(ORD0, ORD0[1:])]; y = y1 - sum(h0.values()) - sum(gp); G0 = {}; top0 = y
    for i, n in enumerate(ORD0): G0[n] = (y, h0[n]); y += h0[n] + (gp[i] if i < 9 else 0)
    xm = (X0 + X1) / 2
    for n in ["China"] + [m for m in ORD if m != "China"]:
        (a, h), (b, h2) = G0[n], G1[n]
        o.append(f'<path d="M{X0:.1f},{a:.1f} C{xm:.1f},{a:.1f} {xm:.1f},{b:.1f} {X1:.1f},{b:.1f} L{X1:.1f},{b+h2:.1f} C{xm:.1f},{b+h2:.1f} {xm:.1f},{a+h:.1f} {X0:.1f},{a+h:.1f} Z" fill="{mix(col(n), bg, g("tint", .45))}"/>')
    for n in ORD:
        (a, h), (b, h2) = G0[n], G1[n]; R(X0 - 12, a, 12, h, col(n)); R(X1, b, 12, h2, col(n)); c0, c1 = a + h / 2 + ls * .35, b + h2 / 2 + ls * .35
        if ins:
            T(X0 - 22, c0, n, FB, ls, a="end"); T(X1 + 22, c1, n, FB, ls); s0, s1 = min(ls, h * 1.45), min(ls * (1.5 if h2 > 60 else 1), h2 * 1.45)
            T(X0 + 9, a + h / 2 + s0 * .35, f1(A[n]), FN, s0); T(X1 - 9, b + h2 / 2 + s1 * .35, f1(B25[n]), FN, s1, a="end")
        else: T(X0 - 22, c0, f"{n} {f1(A[n])}", FB, ls, a="end"); T(X1 + 22, c1, f"{n} {f1(B25[n])}", FN if n in ("China", "US", "UK") else FB, ls)
    T(X0, top0 - 14, "2000", FN, 27, a="end" if not ins else "middle"); T(X1 + 12, yt - 13, "2025", FN, 27, a="end")
elif form == "cars":                              # pictogram, 1 car = 1 million, last car cut to the exact fraction
    rh = (y1 - y0 - 34) / 10; X0 = x0 + nw; pw = (x1 - X0 - 62) / 35; cs = pw * .86
    CAR = "M0,.62 Q0,.44 .12,.42 L.24,.4 L.36,.12 Q.38,.06 .46,.06 L.7,.06 Q.77,.06 .8,.12 L.9,.38 Q1,.42 1,.54 L1,.7 L.9,.7 A.11,.11 0 0 1 .68,.7 L.34,.7 A.11,.11 0 0 1 .12,.7 L0,.7 Z"
    for i, n in enumerate(ORD):
        yy = y0 + i * rh; T(x0, yy + rh * .5 + ns * .3, n, FB, ns)
        for V, dy, c, w in ((A, .10, g("ghost", mix(ink, bg, .72)), "2000"), (B25, .50, col(n) if col(n) != rest else g("plain", SEC), "2025")):
            cid = f"c{i}{w}"; o.append(f'<clipPath id="{cid}"><rect x="{X0}" y="{yy + dy*rh - 4:.1f}" width="{V[n] * pw:.2f}" height="{cs:.1f}"/></clipPath><g clip-path="url(#{cid})">')
            for j in range(math.ceil(V[n])):
                px, py = X0 + j * pw, yy + dy * rh; o.append(f'<g transform="translate({px:.2f} {py:.2f}) scale({cs:.2f})"><path d="{CAR}" fill="{c}"/><circle cx=".23" cy=".7" r=".085" fill="{c}"/><circle cx=".79" cy=".7" r=".085" fill="{c}"/></g>')
            o.append("</g>"); T(X0 + V[n] * pw + 8, yy + dy * rh + cs * .72, f1(V[n]), FN if w == "2025" else FB, 20 if w == "2025" else 17, ink if w == "2025" else muted)
        if i: L(x0, yy - 3, x1, yy - 3, grid, 1.2)
    T(x0, y1, "One car = 1 million vehicles. Top line of each pair: 2000. Bottom line: 2025.", FB, 19, muted)
elif form == "change":
    rows = sorted(ORD, key=lambda n: -(B25[n] - A[n])); rh = hh / 10; _mu = max(B25[n] - A[n] for n in ORD); _md = max(A[n] - B25[n] for n in ORD); k = (x1 - 90 - (x0 + nw + 80)) / (_mu + _md); X0 = x0 + nw + 80 + _md * k; up, dn = g("up", THD), g("down", HI)
    for i, n in enumerate(rows):
        d = B25[n] - A[n]; yy = y0 + i * rh; bh = rh * .56; w = abs(d) * k; c = up if d > 0 else dn
        T(x0, yy + rh * .5 + ns * .34, n, FB, ns); R(X0 if d > 0 else X0 - w, yy + rh * .22, w, bh, c, rad); t = ("+" if d > 0 else "−") + f1(abs(d))
        T(X0 + w + 10 if d > 0 else X0 - w - 10, yy + rh * .5 + vs * .34, t, FN, vs, c if lum(c) < 150 else ink, "start" if d > 0 else "end")
    L(X0, y0, X0, y1, ink, 2.4)
elif form == "balance":
    nx = ORD[1:7]; tot = sum(B25[n] for n in nx); yb = y1 - 38; k = (yb - y0 - 44) / max(B25["US"], tot); cw_ = g("colw", 250); xa, xb = x0 + cw * .06, x0 + cw * .5; h = B25["US"] * k
    R(xa, yb - h, cw_, h, HI); T(xa + cw_ / 2, yb - h / 2, f1(B25["US"]), FN, 70, on(HI), "middle"); T(xa + cw_ / 2, yb - h / 2 + 38, "billion $", FB, 26, on(HI), "middle"); T(xa + cw_ / 2, yb + 32, "US", FN, 27, a="middle")
    y = yb
    for n, c in zip(nx[::-1], g("five", ["#B5CBE6", "#E8B83A", "#2E8F6C", "#9C4A8C", "#3A6FC4"])):
        hn = B25[n] * k; y -= hn; R(xb, y + 1.5, cw_, hn - 3, c); T(xb + cw_ / 2, y + hn / 2 + 9, f1(B25[n]), FN, 26, on(c), "middle"); T(xb + cw_ + 18, y + hn / 2 + 9, n, FB, 25)
    T(xb + cw_ / 2, y - 14, f"${tot:,.0f}bn", FN, 25, a="middle"); T(xb + cw_ / 2, yb + 32, g("next_label", "The next six together"), FN, 27, a="middle"); L(x0, yb, x1, yb, ink, 2.4)
elif form == "rank":
    rh = (hh - 40) / 10; Y = lambda i: y0 + 40 + rh * (i + .5); X0, X1 = x0 + nw + 62, x1 - nw - 62; r = min(21, rh * .36)
    T(X0, y0 + 18, "2000", FN, 26, a="middle"); T(X1, y0 + 18, "2025", FN, 26, a="middle")
    for n in sorted(ORD, key=lambda n: n in ("China", "UK", "India")):
        a, b = Y(ORD0.index(n)), Y(ORD.index(n)); c = col(n) if n in ("China", "US", "UK") else mix(rest, ink, .12); m = (X0 + X1) / 2
        o.append(f'<path d="M{X0},{a:.1f} C{m},{a:.1f} {m},{b:.1f} {X1},{b:.1f}" fill="none" stroke="{bg}" stroke-width="17"/><path d="M{X0},{a:.1f} C{m},{a:.1f} {m},{b:.1f} {X1},{b:.1f}" fill="none" stroke="{c}" stroke-width="10"/>')
        for X, yy, i, V, an, s in ((X0, a, ORD0.index(n), A, "end", -1), (X1, b, ORD.index(n), B25, "start", 1)):
            C(X, yy, r, c); T(X, yy + 7, str(i + 1), FN, 20, on(c), "middle"); hot = n in ("China", "US", "UK"); T(X + s * (r + 10), yy + 8, f"{n} {f1(V[n])}", FN if hot else FB, ns, a=an)
elif form == "squares":
    RW1 = max(max(B25[n], A[n]) for n in ORD[:3]); RW2 = max(max(B25[n], A[n]) for n in ORD[3:])
    U = min((cw - 2 * 60 - 40) / sum(math.sqrt(max(B25[n], A[n])) for n in ORD[:3]), (hh - 140) / (math.sqrt(RW1) + math.sqrt(RW2))); yb1 = y0 + math.sqrt(RW1) * U; yb2 = y1 - 50
    for row, yb in ((ORD[:3], yb1), (ORD[3:], yb2)):
        ws = [max(math.sqrt(max(B25[n], A[n])) * U, tw(n, FB, 18)) for n in row]; gap = (cw - sum(ws)) / (len(row) - 1 if len(row) > 3 else 2.0); gap = min(gap, 90); x = x0 + (cw - sum(ws) - gap * (len(row) - 1)) / 2
        for n, w in zip(row, ws):
            s, s0 = math.sqrt(B25[n]) * U, math.sqrt(A[n]) * U; R(x, yb - s, s, s, col(n)); o.append(f'<rect x="{x:.1f}" y="{yb - s0:.1f}" width="{s0:.1f}" height="{s0:.1f}" fill="none" stroke="{bg if n in ("China", "India") and lum(col(n)) < 150 else ink}" stroke-width="2.4" stroke-dasharray="6 5"/>')
            big = len(row) == 3; T(x, yb + 24, n, FN, 21 if big else 17); T(x, yb + (48 if big else 43), f"{f1(A[n])} → {f1(B25[n])}", FB, 20 if big else 16, muted); x += w + gap
    assert yb2 - math.sqrt(6.5) * U > yb1 + 56, (yb1, yb2, U)
elif form == "donuts":
    parts = [("US", SEC), ("China", HI), ("Russia", THD), ("Everyone else", rest)]; r = min(cw * .215, hh * .43); ri = r * .58
    for j, (V, tot, yr) in enumerate(((A, WT0, "2000"), (B25, WT1, "2025"))):
        cx, cy = x0 + cw * (.245 + .51 * j), y0 + hh * .47; a = -math.pi / 2; sh = [V[n] / tot for n, _ in parts[:3]]; sh.append(1 - sum(sh)); rd = [round(s * 100, 1) for s in sh]; assert abs(sum(rd) - 100) < .11, rd; rd[3] = round(100 - sum(rd[:3]), 1)
        for (n, c), s, p in zip(parts, sh, rd):
            b = a + s * 2 * math.pi; big = 1 if b - a > math.pi else 0; pt = lambda q, w: f"{cx + q*math.cos(w):.2f},{cy + q*math.sin(w):.2f}"
            o.append(f'<path d="M{pt(r, a)} A{r:.2f},{r:.2f} 0 {big} 1 {pt(r, b)} L{pt(ri, b)} A{ri:.2f},{ri:.2f} 0 {big} 0 {pt(ri, a)} Z" fill="{c}" stroke="{bg}" stroke-width="2.5"/>'); m = (a + b) / 2; q = (r + ri) / 2
            if s > .06: T(cx + q * math.cos(m), cy + q * math.sin(m) + 9, f"{p}%", FN, 23, on(c), "middle")
            else: T(cx + (r + 8) * math.cos(m), cy + (r + 8) * math.sin(m), f"{p}%", FN, 24, a="start")
            a = b
        T(cx, cy - 2, yr, FN, 38, a="middle"); T(cx, cy + 30, f"${tot:,.0f}bn", FB, 21, muted, "middle")
    xx = x0 + (cw - sum(tw(n, FB, 22) + 62 for n, _ in parts) + 34) / 2
    for n, c in parts: R(xx, y1 - 18, 20, 20, c); T(xx + 28, y1, n, FB, 22); xx += tw(n, FB, 22) + 62
elif form == "ghostcols":
    gw = cw / 10; yb = y1 - 34; k = (yb - y0 - 34) / MX; L(x0, yb, x1, yb, ink, 2.4); bw = gw * .56
    for i, n in enumerate(ORD):
        cx = x0 + gw * (i + .5); h, h0_ = B25[n] * k, A[n] * k; c = col(n); R(cx - bw / 2, yb - h, bw, h, c); o.append(f'<rect x="{cx - bw/2 - 5:.1f}" y="{yb - h0_:.1f}" width="{bw + 10:.1f}" height="{h0_:.1f}" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="3 4"/>')
        T(cx, yb - max(h, h0_) - 10, f1(B25[n]), FN, 24, a="middle"); T(cx, yb + 25, n.replace("South Korea", "S. Korea"), FB, fit(n.replace("South Korea", "S. Korea"), FB, 20, gw - 4), a="middle")
    kx = x0 + cw * .34; R(kx, y0 + 20, 24, 24, g("keycol", mix(ink, bg, .55))); T(kx + 36, y0 + 40, "2025", FN, 22); o.append(f'<rect x="{kx}" y="{y0 + 62}" width="24" height="24" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="3 4"/>'); T(kx + 36, y0 + 82, "2000", FB, 22)
elif form == "tornado":
    rh = (hh - 44) / 10; mid = x0 + cw * g("mid_at", .37); nw2 = nw / 2 + 12; k = (x1 - mid - nw2 - 76) / MX; c0 = g("ghost", mix(SEC, bg, .55))
    T(mid - nw2, y0 + 20, "2000", FN, 27, a="end"); T(mid + nw2, y0 + 20, "2025", FN, 27)
    for i, n in enumerate(ORD):
        yy = y0 + 44 + i * rh; bh = rh * .62; T(mid, yy + rh / 2 + ns * .34, n, FB, ns, a="middle"); R(mid - nw2 - A[n] * k, yy + rh * .19, A[n] * k, bh, c0, rad); R(mid + nw2, yy + rh * .19, B25[n] * k, bh, col(n) if col(n) != rest else g("plain", SEC), rad)
        T(mid - nw2 - A[n] * k - 8, yy + rh / 2 + vs * .34, f1(A[n]), FB, vs, a="end"); T(mid + nw2 + B25[n] * k + 8, yy + rh / 2 + vs * .34, f1(B25[n]), FN, vs)
elif form == "minute":
    rh = hh / 10; X0 = x0 + nw; k = (x1 - X0 - 70) / 65.7
    for i, n in enumerate(ORD):
        v = B25[n] * 1e6 / 525600; yy = y0 + i * rh; R(X0, yy + rh * .18, v * k, rh * .64, col(n), rad); T(x0, yy + rh / 2 + ns * .34, n, FB, ns); T(X0 + v * k + 10, yy + rh / 2 + 9, f1(v) if v < 10 else f"{v:.0f}", FN, 25)
elif form == "arrows":
    rh = (hh - 40) / 10; X0 = x0 + nw + 10; k = (x1 - X0 - 64) / MX; X = lambda v: X0 + v * k
    for v in (0, 250, 500, 750): L(X(v), y0 + 30, X(v), y1, grid, 1.6); T(X(v), y0 + 18, f"${v}bn" if v else "0", FB, 19, muted, "middle")
    for i, n in enumerate(ORD):
        yy = y0 + 40 + (i + .5) * rh; a, b = X(A[n]), X(B25[n]); s = 1 if b > a else -1; c = g("up", THD) if s > 0 else g("down", HI); T(x0, yy + ns * .34, n, FB, ns)
        hd = min(17, abs(b - a) * .75); R(min(a, b - s * hd * .8), yy - 4, abs(b - s * hd * .8 - a), 8, c); o.append(f'<path d="M{b:.1f},{yy:.1f} L{b - s*hd:.1f},{yy - 12:.1f} L{b - s*hd:.1f},{yy + 12:.1f} Z" fill="{c}"/>')
        T(a - s * 9, yy + 7, f1(A[n]), FB, 19, muted, "end" if s > 0 else "start"); T(b + s * 9, yy + 8, f1(B25[n]), FN, 23, a="start" if s > 0 else "end")
    ky = y1 - rh * 1.5 ; kx = x0 + cw * .58
    for t, c, dy in (("Spends more than in 2000", g("up", THD), 0), ("Spends less than in 2000", g("down", HI), 34)): R(kx, ky + dy - 16, 20, 20, c); T(kx + 30, ky + dy + 1, t, FB, 22)
elif form == "panels":
    pw_ = cw / 5; k = (hh - 250) / (MX + MX2); phs = [MX * k + 125, MX2 * k + 125]
    for i, n in enumerate(ORD):
        px, yb = x0 + (i % 5) * pw_, (y0 + phs[0] if i < 5 else y0 + sum(phs)) - 72; bw = pw_ * .33; c = col(n) if col(n) != rest else g("plain", SEC); L(px + 6, yb, px + pw_ - 6, yb, ink, 2)
        for V, dx, cc, yr in ((A, .14, g("ghost", rest), "2000"), (B25, .53, c, "2025")): R(px + pw_ * dx, yb - V[n] * k, bw, V[n] * k, cc); T(px + pw_ * dx + bw / 2, yb - V[n] * k - 9, f1(V[n]), FN, 23, a="middle"); T(px + pw_ * dx + bw / 2, yb + 22, yr, FB, 17, muted, "middle")
        T(px + pw_ / 2, yb + 50, n, FN, 23, a="middle")
elif form == "lists":                              # two ranked lists with bars on one scale, joined by lines
    rh = (hh - 46) / 10; Lw = cw * .36; k = (cw * .42) / MX; XR = x1 - cw * .42 - 4
    T(x0, y0 + 22, "2000", FN, 30); T(XR, y0 + 22, "2025", FN, 30)
    for n in ORD:
        a, b = y0 + 46 + (ORD0.index(n) + .5) * rh, y0 + 46 + (ORD.index(n) + .5) * rh; c = col(n); cc = c if c != rest else mix(rest, ink, .25); hot = c != rest
        o.append(f'<path d="M{x0 + Lw:.1f},{a:.1f} C{(x0+Lw+XR)/2:.1f},{a:.1f} {(x0+Lw+XR)/2:.1f},{b:.1f} {XR - 10:.1f},{b:.1f}" fill="none" stroke="{cc}" stroke-width="{5 if hot else 2.2}"/>')
        for X, yy, V, i in ((x0, a, A, ORD0.index(n)), (XR, b, B25, ORD.index(n))): T(X, yy - 5, f"{i + 1}  {n}", FN if hot else FB, 23); R(X, yy + 5, V[n] * k, rh * .24, cc); T(X + V[n] * k + 8 if V[n] < MX * .8 else X + V[n] * k, (yy + 5 + rh * .21) if V[n] < MX * .8 else yy - 5, f1(V[n]), FN, 21, a="start" if V[n] < MX * .8 else "end")
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
