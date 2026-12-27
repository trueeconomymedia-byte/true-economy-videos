#!/usr/bin/env python3
"""27 Dec 2026 mapfill (Japan's population by age, Statistics Bureau of Japan, 15 Sep 2026) parametric builder for A-F, R-Z, J-M.
Adapted from scripts/formats/mapfill_2026-12-16/draft.py. usage: draft.py SPEC.json OUT.svg
Numbers: shares 17.7 / 11.9 / 59.7 / 10.7 (= 100); people (10,000s) 2168 / 1456 / 7324 / 1313, total 12262 (the published
65+ 3624 minus 75+ 2168 gives 65-74). Pictograms use whole-percent counts by largest remainder (18 / 12 / 60 / 10) and say so."""
import sys, json, math, re, os, subprocess
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
src_ = open("/tmp/tev/scripts/formats/biggest_companies_2026-12-14/draft.py").read()
exec(re.sub(r"CO = \[.*?\nW, H, B", "W, H, B", src_[:src_.index("R(0, 0, W, H, bg)")], flags=re.S))
import te_headbar
D = json.load(open(HERE + "/data.json"))
V4 = [p["pct"] for p in D["parts"]]; assert abs(sum(V4) - 100) < 0.01
M4 = [21.7, 14.6, 73.2, 13.1]; assert abs(sum(M4) - 122.6) < 0.05      # millions, rounded from 2168 / 1456 / 7324 / 1313 (x 10,000)
I4 = [18, 12, 60, 10]; assert sum(I4) == 100                           # whole % by largest remainder, pictograms only
N4 = ["Aged 75 and over", "Aged 65 to 74", "Aged 15 to 64", "Under 15"]; S4 = ["75 and over", "65 to 74", "15 to 64", "Under 15"]
C4 = [S.get("c1", "#D94437"), S.get("c2", "#EFA9A3"), S.get("c3", "#B5CBE6"), S.get("c4", "#E8B83A")]
BB = [FN[0], FN[1]]; R(0, 0, W, H, bg); left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"; form = S["form"]; rad = S.get("radius", 0)
title = S.get("title", D["title"]); sub = S.get("sub", "Share of Japan's population by age, September 2026"); src = S.get("src", "Source: Statistics Bureau of Japan, estimates for 15 Sep 2026")
logo = S.get("logo", "full"); cf = S.get("layout") == "chart first"; hb = S.get("headbar")
if logo == "full" and not cf:
    g, ftop = te_footer.footer(S.get("footer", "rule_above"), left, right, H - B, src, h=46, size=17, ink=ink, muted=muted, font=FB[0], bleed_right=W); o.append(g)
else:
    T(left, H - B - 4, src, FB, fit(src, FB, 18, CW - (170 if logo == "text" else 0)), muted); ftop = H - B - 30
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, m=False):
    if not title:
        if not sub: return y
        z = fit(sub, FB, 26, CW); (None if m else T(left, y + z * .8, sub, FB, z, muted)); return y + z + 6
    x = left; sp = te_headbar.spec(hb) if hb else None
    if sp and sp["kind"] == "top":
        if not m: o.append(te_headbar.svg(hb, W / 2 - 48 if ctr else left, y, ink=ink))
        y += sp["t"] + sp["gap"]
    if sp and sp["kind"] == "left": x = left + sp["t"] + sp["gap"]
    ts = min(fit(l, FT, S.get("tsize", 66), right - x) for l in title); yt = y; cap = .70 * ts; ax, an = (W / 2, "middle") if ctr else (x, "start")
    for i, l in enumerate(title):
        yy = y + cap + i * ts * 1.08
        if not m: T(ax, yy, l, FT, ts, ink, an)
    if sp and sp["kind"] == "left" and not m: o.append(te_headbar.svg(hb, left, yt, yy + .04 * ts, ink="#111111"))
    if sub:
        z = fit(sub, FB, S.get("sub_size", 26), right - x); yy += ts * .30 + z * 1.0 + 6
        if not m: T(ax, yy, sub, FB, z, muted, an)
    return yy + 12
if cf: bh = block(0, True); ty = ftop - 34 - bh; block(ty); y0, y1 = B, ty - 74
else: y0 = block(B) + S.get("gap_top", 34); y1 = ftop - S.get("gap_bot", 34)
if cf and logo == "full": o.append(te_logo.logo(right, 40, 50))
x0, x1 = left, right
PATH = open(HERE + "/jp.path").read(); M = np.asarray(Image.open(HERE + "/jp-mask.png").convert("RGBA"))[..., 3] / 255.; _r = np.where(M.sum(1) > .5)[0]; _c = np.where(M.sum(0) > .5)[0]
MX0, MX1, MY0, MY1 = _c.min() / 2, _c.max() / 2, _r.min() / 2, _r.max() / 2; CUM = np.cumsum(M.sum(1)) / M.sum(); MA = (MX1 - MX0) / (MY1 - MY0)
def jpmap(x, y, h, shares, cols, gap=3, up=False):
    """area-true bands; returns [(y_mid, right edge x, left edge x)] per band in picture units"""
    k = h / (MY1 - MY0); tx, ty = x - MX0 * k, y - MY0 * k; cid = f"c{len(o)}"; out = []
    o.append(f'<defs><clipPath id="{cid}"><path d="{PATH}" transform="translate({tx:.2f},{ty:.2f}) scale({k:.4f})"/></clipPath></defs><g clip-path="url(#{cid})">')
    at = lambda f: np.searchsorted(CUM, min(max(f, 0), 1)) / 2; a = 0; chk = []
    for s, c in zip(shares, cols):
        f0, f1 = (1 - a - s / 100, 1 - a) if up else (a, a + s / 100); q0 = MY0 if f0 < .001 else at(f0); q1 = MY1 + 1 if f1 > .999 else at(f1)
        o.append(f'<rect x="{x - 4:.1f}" y="{ty + q0 * k:.2f}" width="{h * MA + 8:.1f}" height="{(q1 - q0) * k + .5:.2f}" fill="{c}"/>')
        r = at((f0 + f1) / 2); near = M[int(max(0, r * 2 - 14)):int(r * 2 + 14)]; xs = np.where(near.max(0) > .5)[0]
        out.append((ty + r * k, tx + xs.max() / 2 * k, tx + xs.min() / 2 * k)); a += s / 100; chk.append((q0, q1))
    for q0, q1 in chk:
        if q0 > MY0: o.append(f'<line x1="{x - 4:.1f}" x2="{x + h * MA + 8:.1f}" y1="{ty + q0 * k:.2f}" y2="{ty + q0 * k:.2f}" stroke="{bg}" stroke-width="{gap}"/>')
    o.append("</g>"); print("area", [round(100 * float(CUM[min(int(q1 * 2), len(CUM) - 1)] - CUM[int(q0 * 2)]), 1) for q0, q1 in chk]); return out
def arrow(xa, ya, xb, yb):
    an = math.atan2(yb - ya, xb - xa); C(xa, ya, 4.5, ink); L(xa, ya, xb - 12 * math.cos(an), yb - 12 * math.sin(an), ink, 2, "4 6")
    p = [(xb, yb)] + [(xb - 13 * math.cos(an) + s * 6.5 * math.sin(an), yb - 13 * math.sin(an) - s * 6.5 * math.cos(an)) for s in (1, -1)]; o.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in p) + f'" fill="{ink}"/>')
def labels(x, mids, vals, names, big=46, sm=25, mn=None, fmt="{}%"):
    ht = big * .74 + 10 + sm; ys = list(mids); g = ht + 17
    for _ in range(600):
        for i in range(len(ys) - 1):
            d = g - (ys[i + 1] - ys[i])
            if d > 0: ys[i] -= d / 2; ys[i + 1] += d / 2
    if mn and ys[-1] + ht / 2 > mn:
        ys[-1] = mn - ht / 2
        for i in range(len(ys) - 2, -1, -1): ys[i] = min(ys[i], ys[i + 1] - g)
    for y, v, n in zip(ys, vals, names): T(x, y - ht / 2 + big * .74, fmt.format(v), BB, big); T(x, y + ht / 2 - 4, n, FB, sm, ink)
def vbar(x, y, w, h, vals=V4, cols=C4):
    a = y; out = []
    for v, c in zip(vals, cols): q = h * v / 100; R(x, a, w, q + .4, c, 0); out.append(a + q / 2); a += q
    a = y
    for v in vals[:-1]: a += h * v / 100; L(x, a, x + w, a, bg, 3)
    return out
def person(cx, top, s, col):          # simple figure: round head + rounded body, s = cell size
    C(cx, top + s * .2, s * .17, col); o.append(f'<rect x="{cx - s * .26:.1f}" y="{top + s * .42:.1f}" width="{s * .52:.1f}" height="{s * .5:.1f}" rx="{s * .2:.1f}" fill="{col}"/>')
if form == "mapbar":
    h = min(y1 - y0, S.get("maxh", 2000)); y = y0 + (y1 - y0 - h) / 2; big = S.get("big", 46); sm = S.get("sm", 25); lw = max(max(tw(n, FB, sm) for n in N4), tw("59.7%", BB, big)); mw = h * MA; bw = S.get("bw", 56); ga = S.get("ga", 60)
    tot = mw + ga + bw + 26 + lw
    if tot > CW: h *= CW / tot; mw = h * MA; tot = CW; y = y0 + (y1 - y0 - h) / 2
    xs = x0 + (CW - tot) / 2; pts = jpmap(xs, y, h, V4, C4); bx = xs + mw + ga; ms = vbar(bx, y, bw, h)
    for (py, px, _), m in zip(pts, ms): arrow(px + 12, py, bx - 9, m)
    labels(bx + bw + 26, ms, V4, N4, big, sm, mn=y + h + 16)
elif form == "mapdirect":   # bands with labels straight off the map, no bar
    h = y1 - y0; mw = h * MA; lw = max(tw(n, FB, 25) for n in N4) + 20; tot = mw + 90 + lw
    if tot > CW: h *= CW / tot; mw = h * MA; tot = CW
    xs = x0 + (CW - tot) / 2; yv = y0 + (y1 - y0 - h) / 2; pts = jpmap(xs, yv, h, V4, C4); lx = xs + mw + 90
    ys = [p[0] for p in pts]; g = 84
    for _ in range(600):
        for i in range(3):
            d = g - (ys[i + 1] - ys[i])
            if d > 0: ys[i] -= d / 2; ys[i + 1] += d / 2
    for (py, px, _), yy, v, n in zip(pts, ys, V4, N4): C(px + 10, py, 4.5, ink); L(px + 10, py, lx - 12, yy - 10, ink, 1.8); T(lx, yy, f"{v}%", BB, 44); T(lx, yy + 30, n, FB, 24)
elif form == "mapstrip":     # map with bands, one wide split bar under it
    h = y1 - y0 - 210; mw = h * MA
    if mw > CW: h = CW / MA; mw = CW
    jpmap((W - mw) / 2, y0, h, V4, C4); b = y1 - 160; a = x0
    for j in range(4):
        w = CW * V4[j] / 100; R(a, b, w, 56, C4[j]); (L(a, b, a, b + 56, bg, 3) if j else None)
        xx, an = {0: (a, "start"), 1: (a + w / 2, "middle"), 2: (a + w / 2, "middle"), 3: (x1, "end")}[j]
        T(xx, b + 98, f"{V4[j]}%", BB, 38, ink, an); nm = {"Aged 75 and over": ["75 and", "over"]}.get(N4[j], [S4[j]]); [T(xx, b + 126 + q * 24, t, FB, 20, ink, an) for q, t in enumerate(nm)]; a += w
elif form == "bars":         # four horizontal bars, millions as the note
    z = S.get("nsize", 28); lx = x0 + max(tw(n, FB, z) for n in S4) + 22; n = 4; p = (y1 - y0) / n; bh = p * S.get("fat", .58); k = (x1 - lx - 190) / max(V4)
    for i in range(4):
        yy = y0 + i * p + (p - bh) / 2; T(lx - 18, yy + bh / 2 + z * .35, S4[i], FB, z, ink, "end"); R(lx, yy, V4[i] * k, bh, C4[i], min(rad, 4))
        T(lx + V4[i] * k + 12, yy + bh / 2 + 4, f"{V4[i]}%", BB, 33); T(lx + V4[i] * k + 12, yy + bh / 2 + 32, f"{M4[i]}m people", FB, 21, muted)
    L(lx, y0, lx, y1, ink, 2)
elif form == "cols":         # four columns, oldest first
    p = CW / 4; w = p * .62; b = y1 - 70; k = (b - y0 - 60) / max(V4)
    for i in range(4):
        hh = V4[i] * k; x = x0 + i * p + (p - w) / 2; R(x, b - hh, w, hh, C4[i], 0); T(x + w / 2, b - hh - 16, f"{V4[i]}%", BB, 36, ink, "middle")
        T(x + w / 2, b + 32, S4[i], FB, 23, ink, "middle"); T(x + w / 2, b + 58, f"{M4[i]}m", FB, 20, muted, "middle")
    L(x0, b, x1, b, ink, 2)
elif form == "compare":      # the headline pair head to head, people in millions, true scale from zero
    b = y1 - 120; p = CW / 2; w = p * .5; k = (b - y0 - 150) / 21.7
    for i, j in enumerate((0, 3)):
        hh = M4[j] * k; x = x0 + i * p + (p - w) / 2; R(x, b - hh, w, hh, C4[j], min(rad, 4)); T(x + w / 2, b - hh - 60, f"{M4[j]}m", BB, 64, ink, "middle"); T(x + w / 2, b - hh - 20, f"{V4[j]}% of people", FB, 24, muted, "middle")
        T(x + w / 2, b + 44, ["Aged 75 and over", "Children under 15"][i], FB, 30, ink, "middle")
    L(x0, b, x1, b, ink, 2); T(W / 2, b + 92, "The over-75s outnumber children by about 8.6 million", FB, fit("The over-75s outnumber children by about 8.6 million", FB, 24, CW), muted, "middle")
elif form == "people":       # 100 figures, one = 1% (rounded)
    nc = 10; s = min(CW / nc, (y1 - y0 - 150) / 10); gx = (CW - s * nc) / 2; i = 0; cols = sum(([C4[j]] * I4[j] for j in range(4)), [])
    for r in range(10):
        for c in range(nc): person(x0 + gx + c * s + s / 2, y0 + r * s, s, cols[i]); i += 1
    yk = y0 + 10 * s + 34; T(left, yk + 6, "One figure = 1% of Japan's people (rounded)", FB, 21, muted); w4 = CW / 4
    for j in range(4): x = x0 + j * w4; R(x, yk + 30, 20, 20, C4[j]); T(x + 30, yk + 50, f"{V4[j]}%", BB, 34); T(x + 30, yk + 80, S4[j], FB, 21)
elif form == "table":        # a ledger of Japan's 122.6 million people
    w = CW * S.get("tw", .86); rx = (W - w) / 2; a = rx + 30; b = rx + w - 30; rowh = (y1 - y0 - 150) / 4; z = 30
    T(a, y0 + 40, "Age group", FB, 22, muted); T(b - 190, y0 + 40, "People", FB, 22, muted, "end"); T(b, y0 + 40, "Share", FB, 22, muted, "end"); L(a, y0 + 60, b, y0 + 60, ink, 2)
    for i in range(4):
        yy = y0 + 60 + (i + .5) * rowh + 10; R(a, yy - 22, 24, 24, C4[i], min(rad, 4)); T(a + 40, yy, N4[i], FB, z); T(b - 190, yy, f"{M4[i]}m", BB, z, ink, "end"); T(b, yy, f"{V4[i]}%", BB, z, ink, "end")
        if i < 3: L(a, y0 + 60 + (i + 1) * rowh, b, y0 + 60 + (i + 1) * rowh, grid, 1.5)
    L(a, y1 - 80, b, y1 - 80, ink, 2); T(a, y1 - 30, "Japan", BB, 32); T(b - 190, y1 - 30, "122.6m", BB, 32, ink, "end"); T(b, y1 - 30, "100%", BB, 32, ink, "end")
elif form == "stack":        # one tall 100% column, oldest at the top like a population pyramid
    w = S.get("sw", 150); x = x0 + (CW - w - 40 - 330) / 2; ms = vbar(x, y0, w, y1 - y0); labels(x + w + 40, ms, V4, [f"{n} · {m}m" for n, m in zip(N4, M4)], 44, 23, mn=y1 + 10)
elif form == "barcode":      # 100 stripes, one stripe = 1% (rounded)
    p = CW / 100; b = y1 - 120; i = 0
    for j in range(4):
        for _ in range(I4[j]): R(x0 + i * p + p * .14, y0, p * .72, b - y0 - 30, C4[j]); i += 1
    T(left, b - 6, "One stripe = 1% of Japan's people (rounded)", FB, 20, muted); a = 0
    for j in range(4):
        x = x0 + a * p + p * .14; xx, an = {0: (x, "start"), 1: (x0 + (a + I4[j] / 2) * p + 18, "middle"), 2: (x0 + (a + I4[j] / 2) * p, "middle"), 3: (x1, "end")}[j]
        T(xx, b + 46, f"{V4[j]}%", BB, 40, ink, an); T(xx, b + 76, S4[j], FB, 20, ink, an); a += I4[j]
elif form == "dots10":       # ten circles, one circle = 10% of the people
    s = (CW - 4 * 22) / 5; rowg = 30; tot = 2 * s + rowg; a = y0 + max(0, (y1 - 150 - y0 - tot) / 2); cum = np.cumsum([0] + V4)
    for i in range(10):
        cx = x0 + (i % 5) * (s + 22) + s / 2; cy = a + (i // 5) * (s + rowg) + s / 2; ri = s * .46
        for j in range(4):
            lo, hi = max(cum[j], i * 10), min(cum[j + 1], i * 10 + 10)
            if hi <= lo + 1e-9: continue
            if hi - lo > 9.999: C(cx, cy, ri, C4[j]); continue
            t0, t1 = [2 * math.pi * (u - i * 10) / 10 - math.pi / 2 for u in (lo, hi)]; o.append(f'<path d="M{cx:.1f},{cy:.1f} L{cx+ri*math.cos(t0):.1f},{cy+ri*math.sin(t0):.1f} A{ri:.1f},{ri:.1f} 0 {int(hi-lo>5)} 1 {cx+ri*math.cos(t1):.1f},{cy+ri*math.sin(t1):.1f} Z" fill="{C4[j]}"/>')
    T(W / 2, a + tot + 44, "One circle = 10% of Japan's people", FB, 22, muted, "middle"); w4 = CW / 4
    for j in range(4): x = x0 + j * w4; R(x, y1 - 70, 20, 20, C4[j]); T(x + 30, y1 - 50, f"{V4[j]}%", BB, 34); T(x + 30, y1 - 20, S4[j], FB, 21)
elif form == "bignum":       # the two headline numbers with a map of the whole picture
    h = y1 - y0; mw = h * MA * .8; jpmap(x0, y0 + h * .1, h * .8, V4, C4); lx = x0 + mw + 70; z = fit("17.7%", BB, 120, x1 - lx)
    T(lx, y0 + h * .30, "17.7%", BB, z, C4[0]); T(lx + 4, y0 + h * .30 + 42, "are 75 or older", FB, 30)
    T(lx, y0 + h * .66, "10.7%", BB, z, C4[3]); T(lx + 4, y0 + h * .66 + 42, "are under 15", FB, 30)
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(x for x in o if x) + "</svg>")
