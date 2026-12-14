#!/usr/bin/env python3
"""Parametric builder for the 14 Dec 2026 wealth_gap post (US household wealth by generation, Fed DFA Q2 2026), used for the A-F looks
and the R-Z / J-M drafts. usage: draft.py SPEC.json OUT.svg   (numbers come from post.json; every derived figure is computed here)"""
import sys, json, math, subprocess, html
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
P = json.load(open("/tmp/work/post.json")); G = P["gens"]
TW = sum(g["networth_musd"] for g in G); TH = sum(g["households"] for g in G)
for g in G:
    g["w"] = 100 * g["networth_musd"] / TW; g["h"] = 100 * g["households"] / TH; g["tn"] = g["networth_musd"] / 1e6
    g["avg"] = g["networth_musd"] * 1e6 / g["households"]
    assert abs(g["w"] - g["share_pub"]) < 0.06
assert [f"{g['h']:.1f}" for g in G] == ["6.6", "30.4", "25.8", "37.2"] and [f"{g['w']:.1f}" for g in G] == ["10.7", "52.5", "25.7", "11.2"]
assert f"{TW/1e6:.1f}" == "185.7" and f"{TH/1e6:.1f}" == "135.2"
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FBF9F0"), S.get("ink", "#111111"), S.get("muted", "#5A554B"), S.get("grid", "#CFC8B8")
COLS = S.get("cols", ["#A8479B", "#3670D0", "#F0C33A", "#D94437"])          # Silent, boomers, Gen X, millennials and Gen Z
F = S.get("fonts", {"title": ["PT Serif", 700], "body": ["Liberation Serif", 400], "num": ["Liberation Serif", 700]})
FT, FB, FN = F["title"], F["body"], F["num"]
NAME = ["Silent generation and older", "Baby boomers", "Generation X", "Millennials and Gen Z"]
NAME2 = [["Silent generation", "and older"], ["Baby boomers"], ["Generation X"], ["Millennials", "and Gen Z"]]
SHORT = ["Silent and older", "Baby boomers", "Gen X", "Millennials and Gen Z"]
BORN = ["born before 1946", "born 1946–64", "born 1965–80", "born 1981 or later"]
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; Bb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, Bb))
def lum(h): r, g, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g + 0.114 * b
def on(c): return "#FFFFFF" if lum(c) < 150 else ink
_fc = {}
def fpath(fam, wt, it=False):
    k = (fam, wt, it)
    if k not in _fc: _fc[k] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(wt, 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
    return _fc[k]
def tw(t, f, size, it=False): return ImageFont.truetype(fpath(f[0], f[1], it), 200).getlength(t) * size / 200
def fit(t, f, size, maxw, it=False): return min(size, size * 0.97 * maxw / max(tw(t, f, size, it), 1))
o = []
def T(x, y, t, f, size, fill=None, anchor="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{size:.1f}" fill="{fill or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, fill, r=0): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" fill="{fill}" rx="{r}"/>')
def L(x1, y1, x2, y2, col, sw=2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def C(x, y, r, fill): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"/>')
def PATH(d, fill): o.append(f'<path d="{d}" fill="{fill}"/>')
R(0, 0, W, H, bg)
left, right = B, W - B; CWd = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "flow"); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["Baby boomers own more than half", "of America's household wealth"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "Each generation's share of US households and of household wealth · Q2 2026")
take = S.get("takeaway", "Millennials and Gen Z: 37% of households, 11% of the wealth"); take_pos = S.get("take_pos", "under")
src = S.get("source", "Source: Federal Reserve, Distributional Financial Accounts · Q2 2026 · wealth = net worth")
logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); it_sub = S.get("italic_sub", True)
if S.get("no_source_row"): ftop = H - B + 10
elif logo == "full" and not S.get("logo_top"):
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 44), size=16, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
    o.append(svg_)
else:
    ss = fit(src, FB, 16, CWd - (150 if logo == "text" else 0), it_sub); T(left, H - B - 6, src, FB, ss, muted, it=it_sub); ftop = H - B - 34
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, measure=False):
    ax = W / 2 if ctr else left; an = "middle" if ctr else "start"
    if S.get("show_title", True):
        hd = S.get("header", "plain")
        if hd == "rule" and not measure: R(left, y, 96, 7, S.get("accent", COLS[3]))
        if hd == "bar" and not measure: R(left, y, 64, 9, ink)
        if hd in ("rule", "bar"): y += 30
        lines = [" ".join(title)] if full else title
        ts = min(fit(l, FT, S.get("tsize", 96 if full else 60), CWd) for l in lines)
        if full and ts < 44: lines = title; ts = min(fit(l, FT, 80, CWd) for l in lines)
        for l in lines:
            y += ts * 0.92
            if not measure: T(ax, y, l, FT, ts, ink, an)
            y += ts * S.get("lead", 0.16)
        y += 10
    if sub:
        ssz = fit(sub, FB, S.get("sub_size", 25), CWd, it_sub); y += ssz * 1.25
        if not measure: T(ax, y, sub, FB, ssz, muted, an, it_sub)
    if take and take_pos == "title":
        y += 40; tz = fit(take, FN, 27, CWd)
        if not measure: T(ax, y, take, FN, tz, ink, an)
    return y + 12
if chart_first:
    bh = block(0, True); ty = ftop - 40 - bh; block(ty); cy0 = B; cy1 = ty - 62
    if logo == "full" and S.get("logo_top"): o.append(te_logo.logo(right, B - 6, 50)); cy0 = B + 62
else:
    cy0 = block(B) + 30; cy1 = ftop - 26
    if take and take_pos == "under": tz = fit(take, FN, 28, CWd); T(left, ftop - 22, take, FN, tz, ink); cy1 = ftop - 22 - tz - 26
x0, x1, y0, y1 = left, right, cy0, cy1
pct = lambda v: f"{v:.1f}%"; tn = lambda g: f"${g['tn']:.1f}tn"
def mavg(v): return f"${v/1e6:.2f}m" if v >= 1e6 else f"${round(v, -3):,.0f}"
def names_left(xr, cy, i, big=25, small=17, born=True, lines=None):
    ls = [(n, big, ink, FN, False) for n in (lines or NAME2[i])] + ([(BORN[i], small, muted, FB, it_sub)] if born else [])
    th = sum(s_ * 1.18 for _, s_, _, _, _ in ls); yy = cy - th / 2
    for t, s_, col, f, it in ls:
        yy += s_ * 1.18; T(xr, yy - s_ * 0.28, t, f, s_, col, "end", it)
def band(xa, a0, a1, xb, b0, b1, fill):
    xm = (xa + xb) / 2; PATH(f"M{xa:.1f},{a0:.1f} C{xm:.1f},{a0:.1f} {xm:.1f},{b0:.1f} {xb:.1f},{b0:.1f} L{xb:.1f},{b1:.1f} C{xm:.1f},{b1:.1f} {xm:.1f},{a1:.1f} {xa:.1f},{a1:.1f} Z", fill)
def hband(ya, a0, a1, yb, b0, b1, fill):
    ym = (ya + yb) / 2; PATH(f"M{a0:.1f},{ya:.1f} C{a0:.1f},{ym:.1f} {b0:.1f},{ym:.1f} {b0:.1f},{yb:.1f} L{b1:.1f},{yb:.1f} C{b1:.1f},{ym:.1f} {a1:.1f},{ym:.1f} {a1:.1f},{ya:.1f} Z", fill)
if form == "flow":
    lw = max(tw(n, FN, 25) for i in range(4) for n in NAME2[i]) + 18; rw = (tw("$97.4tn", FN, 32) + 22) if S.get("tn", True) else S.get("rpad", 0)
    cw = min(S.get("cw", 200), (x1 - x0 - lw - rw) * 0.31); A0 = x0 + lw; A1 = A0 + cw; B1 = x1 - rw; B0 = B1 - cw; py0 = y0 + 64; k = (y1 - py0) / 100
    T((A0 + A1) / 2, py0 - (40 if S.get("notes", True) else 20), "Share of households", FN, 24, ink, "middle"); S.get("notes", True) and T((A0 + A1) / 2, py0 - 14, f"{TH/1e6:.0f} million households = 100%", FB, 16, muted, "middle", it_sub)
    T((B0 + B1) / 2, py0 - (40 if S.get("notes", True) else 20), "Share of wealth", FN, 24, ink, "middle"); S.get("notes", True) and T((B0 + B1) / 2, py0 - 14, f"${TW/1e6:.1f} trillion = 100%", FB, 16, muted, "middle", it_sub)
    ya = yb = py0
    for i, g in enumerate(G):
        ha, hb = g["h"] * k, g["w"] * k; c = COLS[i]
        band(A1, ya, ya + ha, B0, yb, yb + hb, mix(c, bg, S.get("tint", 0.68))); R(A0, ya + 1.5, cw, ha - 3, c); R(B0, yb + 1.5, cw, hb - 3, c)
        names_left(A0 - 18, ya + ha / 2, i, born=S.get("born", True))
        fs = 42 if ha > 70 else 30; T((A0 + A1) / 2, ya + ha / 2 + fs * 0.34, pct(g["h"]), FN, fs, on(c), "middle")
        fs = 42 if hb > 70 else 30; T((B0 + B1) / 2, yb + hb / 2 + fs * 0.34, pct(g["w"]), FN, fs, on(c), "middle")
        S.get("tn", True) and T(B1 + 18, yb + hb / 2 + 11, tn(g), FN, 32, ink); ya += ha; yb += hb
elif form == "hflow":
    py0 = y0 + 126; bh = min(120, (y1 - py0 - 70) * 0.30); pa = py0; pb = y1 - bh - 60; k = (x1 - x0) / 100
    T(x0, pa - 92, f"Share of US households ({TH/1e6:.0f} million = 100%)", FN, 23, ink); T(x0, pb + bh + 32, f"Share of household wealth (${TW/1e6:.1f} trillion = 100%)", FN, 23, ink)
    xa = xb = x0
    for i, g in enumerate(G):
        wa, wb = g["h"] * k, g["w"] * k; c = COLS[i]
        hband(pa + bh, xa, xa + wa, pb, xb, xb + wb, mix(c, bg, 0.68)); R(xa + 1.5, pa, wa - 3, bh, c); R(xb + 1.5, pb, wb - 3, bh, c)
        fs = min(38, wa * 0.26); T(xa + wa / 2, pa + bh / 2 + fs * 0.34, pct(g["h"]), FN, fs, on(c), "middle")
        fs = min(38, wb * 0.26); T(xb + wb / 2, pb + bh / 2 + fs * 0.34, pct(g["w"]), FN, fs, on(c), "middle")
        nm = ["Silent", "and older"] if i == 0 else [SHORT[i]] if wa > 220 else SHORT[i].replace(" and ", " and|").split("|")
        for j, n in enumerate(nm): T(xa + (2 if i == 0 else 8), pa - 12 - (len(nm) - 1 - j) * 19 - (27 if i == 0 else 0), n, FN, 17 if i == 0 else 21, ink)
        xa += wa; xb += wb
elif form in ("pairs", "avg"):
    lw = max(tw(n, FN, 26) for n in NAME) + 20 if x1 - x0 > 700 else 0; bx = x0 + lw; py0 = y0 + (54 if form == "pairs" else 10); pitch = (y1 - py0) / 4
    if form == "pairs":
        VM = 56.0; mw = x1 - bx - tw("52.5% · $97.4tn" if S.get("show_tn") else "52.5%", FN, 30) - 16; bh = min(46, pitch * 0.30)
        R(bx, y0 + 6, 22, 22, mix(ink, bg, 0.72)); T(bx + 30, y0 + 25, "share of households", FN, 21, ink)
        kx = bx + 30 + tw("share of households", FN, 21) + 28; R(kx, y0 + 6, 22, 22, COLS[1]); T(kx + 30, y0 + 25, "share of wealth", FN, 21, ink)
        for i, g in enumerate(G):
            cy = py0 + i * pitch + pitch / 2; c = COLS[i]
            names_left(bx - 20, cy, i, 26, 17)
            R(bx, cy - bh - 3, mw * g["h"] / VM, bh, mix(ink, bg, 0.72)); T(bx + mw * g["h"] / VM + 10, cy - bh / 2 + 7, pct(g["h"]), FN, 26, muted)
            R(bx, cy + 3, mw * g["w"] / VM, bh, c); T(bx + mw * g["w"] / VM + 10, cy + bh / 2 + 14, pct(g["w"]) + (f" · {tn(g)}" if S.get("show_tn") else ""), FN, 30, ink)
        L(bx, py0, bx, y1, ink, 3)
    else:
        VM = 2.5e6; mw = x1 - bx - tw("$2.37m", FN, 40) - 18; bh = min(74, pitch * 0.46)
        for i, g in enumerate(G):
            cy = py0 + i * pitch + pitch / 2; c = COLS[i]
            names_left(bx - 20, cy - 8, i, 26, 17)
            R(bx, cy - bh / 2 - 8, mw * g["avg"] / VM, bh, c); T(bx + mw * g["avg"] / VM + 12, cy + 6, mavg(g["avg"]), FN, 40, ink)
            cap = f"{pct(g['h'])} of households, {pct(g['w'])} of the wealth ({tn(g)})"; T(bx + 12, cy + bh / 2 + 18, cap, FB, fit(cap, FB, 19, x1 - bx - 12), muted, it=it_sub)
        L(bx, py0, bx, y1, ink, 3)
elif form == "cols":
    py0 = y0 + 50; py1 = y1 - 66; VM = 60.0; Y = lambda v: py1 - (py1 - py0) * v / VM; pitch = (x1 - x0) / 4; bw = pitch * 0.30
    for v in (20, 40, 60): L(x0, Y(v), x1, Y(v), grid, 1.5, "2 8"); T(x0, Y(v) - 6, f"{v}%", FB, 18, muted)
    for i, g in enumerate(G):
        cx = x0 + i * pitch + pitch / 2; c = COLS[i]
        R(cx - bw - 3, Y(g["h"]), bw, py1 - Y(g["h"]), mix(c, bg, 0.55)); R(cx + 3, Y(g["w"]), bw, py1 - Y(g["w"]), c)
        T(cx - bw / 2 - 6, Y(g["h"]) - 10, pct(g["h"]), FN, 21, muted, "middle"); T(cx + bw / 2 + 6, Y(g["w"]) - 10, pct(g["w"]), FN, 23, ink, "middle")
        nm = NAME2[i] if i != 0 else ["Silent generation", "and older"]
        for j, n in enumerate(nm): T(cx, py1 + 34 + j * 25, n, FN, fit(n, FN, 22, pitch - 10), ink, "middle")
    R(x0, py1 - 1.5, x1 - x0, 3, ink)
    T(x1, py0 - 22, "pale = share of households · strong = share of wealth", FB, fit("pale = share of households · strong = share of wealth", FB, 19, CWd), muted, "end", it_sub)
elif form == "slope":
    lw = max(tw(n, FN, 23) for n in SHORT) + tw("37.2%  ", FN, 26) + 16; rw = tw("52.5%", FN, 34) + tw("$97.4tn", FB, 20) + 42
    xa, xb = x0 + lw, x1 - rw; py0 = y0 + 70; py1 = y1 - 16; VM = 56.0; Y = lambda v: py1 - (py1 - py0) * v / VM
    T(xa, py0 - 44, "Share of households", FN, 23, ink, "middle"); T(xb, py0 - 44, "Share of wealth", FN, 23, ink, "middle")
    L(xa, py0 - 22, xa, py1, grid, 2); L(xb, py0 - 22, xb, py1, grid, 2)
    for v in (0, 25, 50): L(xa, Y(v), xb, Y(v), grid, 1.5, "2 8"); T(xa + 10, Y(v) - 6, f"{v}%", FB, 16, muted) if v != 25 else None
    ly = {0: -14, 2: 16}                                   # label nudges so the left labels never touch (Silent 6.6 low; Gen X 25.8 / boomers 30.4 close)
    for i, g in enumerate(G):
        c = COLS[i]; L(xa, Y(g["h"]), xb, Y(g["w"]), c, 7 if i in (1, 3) else 5); C(xa, Y(g["h"]), 9, c); C(xb, Y(g["w"]), 9, c)
        yl = Y(g["h"]) + 8 + (-18 if i == 1 else 18 if i == 2 else 0)
        T(xa - 18, yl, f"{SHORT[i]}  {pct(g['h'])}", FN, 23, ink, "end")
        yr = Y(g["w"]) + 11 + (-16 if i == 3 else 16 if i == 0 else 0)
        T(xb + 18, yr, pct(g["w"]), FN, 34 if i in (1, 3) else 26, ink); T(xb + 38 + tw(pct(g["w"]), FN, 34 if i in (1, 3) else 26), yr, tn(g), FB, 20, muted)
elif form == "dots":
    def lr(vals):
        fl = [math.floor(v) for v in vals]; rem = sorted(range(4), key=lambda i: vals[i] - fl[i], reverse=True)
        for i in rem[:100 - sum(fl)]: fl[i] += 1
        return fl
    nh, nw = lr([g["h"] for g in G]), lr([g["w"] for g in G]); assert sum(nh) == sum(nw) == 100
    kh = S.get("key_h", 4 * 46 + 10); gap = 70; d = min((x1 - x0 - gap) / 20, (y1 - y0 - 60 - kh) / 10); gw = 10 * d; ox = x0 + (x1 - x0 - 2 * gw - gap) / 2; py0 = y0 + 52
    for gi, (cnt, lab) in enumerate(((nh, "100 households"), (nw, "$100 of wealth"))):
        gx = ox + gi * (gw + gap); T(gx + gw / 2, py0 - 18, lab, FN, 26, ink, "middle"); seq = [i for i in range(4) for _ in range(cnt[i])]
        for n, i in enumerate(seq):
            R(gx + (n % 10) * d + d * 0.08, py0 + (n // 10) * d + d * 0.08, d * 0.84, d * 0.84, COLS[i], S.get("dot_r", 3))
    ky = py0 + 10 * d + 44
    for i, g in enumerate(G):
        yy = ky + i * 46; R(x0, yy - 22, 26, 26, COLS[i], S.get("dot_r", 3)); T(x0 + 38, yy, NAME[i], FN, 24, ink)
        t2 = f"{pct(g['h'])} of households · {pct(g['w'])} of wealth"; T(x1, yy, t2, FN, fit(t2, FN, 23, x1 - x0 - 60 - tw(NAME[i], FN, 24)), ink, "end")
    T(x0, ky + 4 * 46 - 6, "Each square is 1 in 100, rounded to whole squares", FB, 17, muted, it=it_sub)
elif form == "blocks":
    py0 = y0 + 40; hh = y1 - py0; ww = x1 - x0; T(x0, y0 + 22, f"The whole rectangle is US household wealth, ${TW/1e6:.1f} trillion. Area = share", FB, fit(f"The whole rectangle is US household wealth, ${TW/1e6:.1f} trillion. Area = share", FB, 21, CWd), muted, it=it_sub)
    bw_ = ww * G[1]["w"] / 100; rest = [2, 3, 0]; rsum = sum(G[i]["w"] for i in rest); yy = py0
    def lab(x, y, w, h, i, big):
        g = G[i]; c = COLS[i]; R(x + 2, y + 2, w - 4, h - 4, c); f = on(c)
        T(x + 20, y + big * 0.95 + 12, pct(g["w"]), FN, big, f); T(x + 20, y + big * 0.95 + 44, SHORT[i] if w < 420 else NAME[i], FN, fit(SHORT[i] if w < 420 else NAME[i], FN, 26, w - 36), f)
        if h > big + 100: T(x + 20, y + big * 0.95 + 74, f"{tn(g)} · {pct(g['h'])} of households", FB, fit(f"{tn(g)} · {pct(g['h'])} of households", FB, 21, w - 36), f)
    lab(x0, py0, bw_, hh, 1, 110)
    for i in rest:
        h_ = hh * G[i]["w"] / rsum; lab(x0 + bw_, yy, ww - bw_, h_, i, 54); yy += h_
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
