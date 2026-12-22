#!/usr/bin/env python3
"""Parametric builder for the 14 Dec 2026 biggest_companies post (Fortune Global 500 2026 top 10 by revenue) - R-Z / J-M drafts.
usage: draft.py SPEC.json OUT.svg"""
import sys, json, math, subprocess, html
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
CO = [("Amazon", 716.9, "US"), ("Walmart", 713.2, "US"), ("State Grid", 555.4, "CN"), ("UnitedHealth", 447.6, "US"),
      ("Saudi Aramco", 445.5, "SA"), ("Apple", 416.2, "US"), ("McKesson", 403.4, "US"), ("Alphabet", 402.8, "US"),
      ("CVS Health", 402.1, "US"), ("China National Petroleum", 401.9, "CN")]
SHORTN = {"China National Petroleum": "CNPC", "UnitedHealth": "UnitedHealth", "Saudi Aramco": "Aramco", "State Grid": "State Grid"}
assert round(CO[0][1] - CO[1][1], 1) == 3.7 and sum(1 for c in CO if c[2] == "US") == 7
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FBF9F0"), S.get("ink", "#111111"), S.get("muted", "#5A554B"), S.get("grid", "#CFC8B8")
CC = S.get("cc", {"US": "#3670D0", "CN": "#D94437", "SA": "#249972"})
CL = {"US": "US", "CN": "China", "SA": "Saudi Arabia"}
F = S.get("fonts", {"title": ["PT Serif", 700], "body": ["Liberation Serif", 400], "num": ["Liberation Serif", 700]})
FT, FB, FN = F["title"], F["body"], F["num"]
def lum(h): r, g, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g + 0.114 * b
def on(c): return "#FFFFFF" if lum(c) < 150 else ink
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; Bb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, Bb))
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
def L(x1, y1, x2, y2, col, sw=2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def C(x, y, r, fill): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"/>')
R(0, 0, W, H, bg)
left, right = B, W - B; CWd = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "hbars"); chart_first = S.get("layout") == "chart first"; rad = S.get("radius", 0)
title = S.get("title", ["Amazon is now the world's", "biggest company by revenue"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "Revenue in each company's latest financial year, US dollars")
take = S.get("takeaway", "Amazon finished just $3.7bn ahead of Walmart"); take_pos = S.get("take_pos", "under")
src = S.get("source", "Source: Fortune Global 500, 28 July 2026 · company annual results")
logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); it_sub = S.get("italic_sub", True)
if logo == "full" and not S.get("logo_top"):
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 44), size=16, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
    o.append(svg_)
else:
    ss = fit(src, FB, 16, CWd - (150 if logo == "text" else 0), it_sub); T(left, H - B - 6, src, FB, ss, muted, it=it_sub); ftop = H - B - 34
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, measure=False):
    ax = W / 2 if ctr else left; an = "middle" if ctr else "start"
    hd = S.get("header", "plain")
    if hd == "rule" and not measure: R(left, y, 96, 7, S.get("accent", ink))
    if hd == "bar" and not measure: R(left, y, 64, 9, ink)
    if hd in ("rule", "bar"): y += 30
    lines = [" ".join(title)] if full else title
    ts = min(fit(l, FT, S.get("tsize", 96 if full else 60), CWd) for l in lines)
    if full and ts < 40: lines = title; ts = min(fit(l, FT, 80, CWd) for l in lines)
    for l in lines:
        y += ts * 0.92
        if not measure: T(ax, y, l, FT, ts, ink, an)
        y += ts * 0.16
    y += 10
    if sub:
        ssz = fit(sub, FB, S.get("sub_size", 24), CWd, it_sub); y += ssz * 1.25
        if not measure: T(ax, y, sub, FB, ssz, muted, an, it_sub)
    if take and take_pos == "title":
        y += 40; tz = fit(take, FN, 26, CWd)
        if not measure: T(ax, y, take, FN, tz, ink, an)
    return y + 12
if chart_first:
    bh = block(0, True); ty = ftop - 40 - bh; block(ty); cy0 = B; cy1 = ty - 62
    if S.get("logo_top"):
        if logo == "full": o.append(te_logo.logo(right, B - 6, 50))
        cy0 = B + 62
else:
    cy0 = block(B) + 24; cy1 = ftop - 26
    if take and take_pos == "under": tz = fit(take, FN, 27, CWd); T(left, ftop - 22, take, FN, tz, ink); cy1 = ftop - 22 - tz - 26
x0, x1, y0, y1 = left, right, cy0, cy1
def key(y, x=None):
    kx = x0 if x is None else x
    for k in ("US", "CN", "SA"):
        R(kx, y - 20, 22, 22, CC[k], min(rad, 4)); T(kx + 30, y, CL[k], FB, 21, ink); kx += 30 + tw(CL[k], FB, 21) + 34
    return y
money = lambda v: f"${v:.1f}bn"
if form in ("hbars", "hbars_top"):
    key(y0 + 20); py0 = y0 + 48; n = 10; pitch = (y1 - py0) / n
    if form == "hbars":
        lw = max(tw(f"{i+1}. {SHORTN.get(c[0], c[0])}", FN, 23) for i, c in enumerate(CO)) + 18; bx = x0 + lw; bh = pitch * S.get("bar_frac", 0.62)
    else:
        bx = x0; bh = pitch * 0.38
    mw = x1 - bx - tw("$716.9bn", FN, 25) - 12
    for i, (nm, v, cc) in enumerate(CO):
        nm2 = SHORTN.get(nm, nm) if form == "hbars" else nm
        if form == "hbars":
            cy = py0 + i * pitch + pitch / 2; T(x0, cy + 8, f"{i+1}. {nm2}", FN, 23, ink); by = cy - bh / 2
        else:
            T(x0, py0 + i * pitch + pitch * 0.42, f"{i+1}. {nm2}", FN, 22, ink); by = py0 + i * pitch + pitch * 0.52
        w = mw * v / 716.9; R(bx, by, w, bh, CC[cc], rad); T(bx + w + 10, by + bh / 2 + 9, money(v), FN, 25, ink)
    if form == "hbars": L(bx, py0, bx, y1, ink, 2)
    if any(c[0] == "China National Petroleum" for c in CO) and form == "hbars":
        T(x1, y1 + 2, "CNPC = China National Petroleum", FB, 15, muted, "end", it_sub)
elif form == "cols":
    key(y0 + 20); py0 = y0 + 90; py1 = y1 - 70; Y = lambda v: py1 - (py1 - py0) * v / 800
    for v in (200, 400, 600, 800): L(x0, Y(v), x1, Y(v), grid, 1.5, "2 8"); T(x0, Y(v) - 6, f"${v}bn", FB, 16, muted)
    ax0 = x0 + 64; pitch = (x1 - ax0) / 10; bw = pitch * 0.66
    for i, (nm, v, cc) in enumerate(CO):
        cx = ax0 + i * pitch + pitch / 2; R(cx - bw / 2, Y(v), bw, py1 - Y(v), CC[cc], rad)
        T(cx, Y(v) - 8, f"{v:.1f}", FN, fit(f"{v:.1f}", FN, 19, pitch), ink, "middle")
        n2 = SHORTN.get(nm, nm); parts = n2.split(" ") if tw(n2, FN, 16) > pitch - 4 else [n2]
        for j, p in enumerate(parts): T(cx, py1 + 26 + j * 19, p, FN, fit(p, FN, 16, pitch - 4), ink, "middle")
    R(x0, py1 - 1.5, x1 - x0, 3, ink); T(x1, py0 - 26, "revenue, $bn", FB, 17, muted, "end", it_sub)
elif form == "blocks":                          # area-true squares, one per company, side = sqrt(revenue)
    key(y0 + 20); py0 = y0 + 50; tot = sum(c[1] for c in CO)
    cols_ = S.get("cols_n", 4); gapb = 14
    k = None
    for kk in [x / 100 for x in range(3000, 20, -2)]:
        sides = [math.sqrt(c[1]) * kk for c in CO]; rows = [sides[i:i + cols_] for i in range(0, 10, cols_)]
        wmax = max(sum(r) + gapb * (len(r) - 1) for r in rows); hsum = sum(max(r) + 64 for r in rows)
        if wmax <= x1 - x0 and hsum <= y1 - py0: k = kk; break
    yy = py0; idx = 0
    for r in [list(range(i, min(i + cols_, 10))) for i in range(0, 10, cols_)]:
        sides = [math.sqrt(CO[i][1]) * k for i in r]; xx = x0
        for i, s in zip(r, sides):
            nm, v, cc = CO[i]; R(xx, yy + max(sides) - s, s, s, CC[cc], rad)
            T(xx + 10, yy + max(sides) - s + 30, money(v), FN, fit(money(v), FN, 24, s - 16), on(CC[cc]))
            n2 = SHORTN.get(nm, nm); T(xx, yy + max(sides) + 26, f"{i+1}. {n2}", FN, fit(f"{i+1}. {n2}", FN, 20, s + 6), ink)
            xx += s + gapb
        yy += max(sides) + 64
    T(x1, y1 + 4, "Square area = revenue", FB, 16, muted, "end", it_sub)
elif form == "bubbles":                         # area-true circles in rank order, two rows
    key(y0 + 20); py0 = y0 + 50; rows = [CO[:5], CO[5:]]
    k = min((x1 - x0) / sum(2 * math.sqrt(c[1]) for c in rows[0]) * 0.94, (y1 - py0 - 150) / (2 * math.sqrt(716.9) + 2 * math.sqrt(416.2)))
    yy = py0
    for ri, row in enumerate(rows):
        rr = [math.sqrt(c[1]) * k for c in row]; gap_ = (x1 - x0 - sum(2 * r for r in rr)) / (len(row) - 1); xx = x0; m = max(rr)
        for (nm, v, cc), r in zip(row, rr):
            i = CO.index((nm, v, cc)); C(xx + r, yy + m, r, CC[cc]); T(xx + r, yy + m + 9, money(v), FN, fit(money(v), FN, 24, 2 * r - 10), on(CC[cc]), "middle")
            n2 = SHORTN.get(nm, nm); T(xx + r, yy + 2 * m + 28, f"{i+1}. {n2}", FN, fit(f"{i+1}. {n2}", FN, 20, 2 * r + gap_ - 6), ink, "middle"); xx += 2 * r + gap_
        yy += 2 * m + 64
    T(x1, y1 + 4, "Circle area = revenue", FB, 16, muted, "end", it_sub)
elif form == "table":                           # ranked table: rank, company, country, revenue, inline bar
    py0 = y0 + 40; pitch = (y1 - py0) / 10
    hx = [x0, x0 + 56, x0 + 420, x0 + 600]
    for t_, x_ in zip(("#", "Company", "Country", "Revenue"), hx): T(x_, py0 - 10, t_, FB, 18, muted, it=it_sub)
    L(x0, py0, x1, py0, ink, 2)
    mw = x1 - hx[3] - tw("$716.9bn", FN, 23) - 14
    for i, (nm, v, cc) in enumerate(CO):
        cy = py0 + i * pitch + pitch / 2
        if i % 2 == 0: R(x0, cy - pitch / 2, x1 - x0, pitch, mix(bg, ink, 0.04))
        T(hx[0] + 4, cy + 8, str(i + 1), FN, 23, muted); T(hx[1], cy + 8, SHORTN.get(nm, nm) if nm.startswith("China N") else nm, FN, fit(nm, FN, 23, 350), ink)
        R(hx[2], cy - 9, 18, 18, CC[cc], min(rad, 4)); T(hx[2] + 26, cy + 7, CL[cc], FB, 19, ink)
        w = mw * v / 716.9; R(hx[3], cy - pitch * 0.2, w, pitch * 0.4, CC[cc], rad); T(hx[3] + w + 10, cy + 8, money(v), FN, 23, ink)
    T(x1, y1 + 4, "CNPC = China National Petroleum", FB, 15, muted, "end", it_sub)
elif form == "split":                           # top two as a close race, then the other eight
    py0 = y0 + 10; T(x0, py0 + 26, "The race for first", FN, 26, ink)
    mw = x1 - x0 - tw("$716.9bn", FN, 34) - 14; bh = 64
    for j in range(2):
        nm, v, cc = CO[j]; yy = py0 + 74 + j * (bh + 40); T(x0, yy + 2, f"{j+1}. {nm}", FN, 24, ink)
        R(x0, yy + 12, mw * v / 716.9, bh, CC[cc], rad); T(x0 + mw * v / 716.9 + 12, yy + 12 + bh / 2 + 12, money(v), FN, 34, ink)
    T(x0, py0 + 74 + 2 * (bh + 40) + 6, "Gap: $3.7bn, about half a percent of Amazon's revenue", FB, fit("Gap: $3.7bn, about half a percent of Amazon's revenue", FB, 20, CWd), muted, it=it_sub)
    yy0 = py0 + 74 + 2 * (bh + 40) + 70; key(yy0); yy0 += 30; pitch = (y1 - yy0) / 8; lw = 190; mw2 = x1 - x0 - lw - tw("$555.4bn", FN, 22) - 12
    for i in range(2, 10):
        nm, v, cc = CO[i]; cy = yy0 + (i - 2) * pitch + pitch / 2; T(x0, cy + 7, f"{i+1}. {SHORTN.get(nm, nm)}", FN, 21, ink)
        R(x0 + lw, cy - pitch * 0.3, mw2 * v / 716.9, pitch * 0.6, CC[cc], rad); T(x0 + lw + mw2 * v / 716.9 + 10, cy + 8, money(v), FN, 22, ink)
    T(x1, y1 + 4, "Both charts on the same scale · CNPC = China National Petroleum", FB, 15, muted, "end", it_sub)
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
