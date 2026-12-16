#!/usr/bin/env python3
"""16 Dec 2026 mapfill (where the UK's food comes from, Defra AUK 2025) parametric builder for A-F, R-Z, J-M. usage: draft.py SPEC.json OUT.svg"""
import sys, json, math, re, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
src_ = open("/tmp/tev/scripts/formats/biggest_companies_2026-12-14/draft.py").read()
exec(re.sub(r"CO = \[.*?\nW, H, B", "W, H, B", src_[:src_.index("R(0, 0, W, H, bg)")], flags=re.S))
import te_headbar
P8 = json.load(open("/tmp/tev/playbook/animated/still_data/mapfill-where-uk-food-comes-from-2026-12-16.json"))["published"]; assert sum(P8.values()) == 100
C4 = [S["uk"], S["eu"], S["aas"], S["els"]]; V4 = [58, 23, 13, 6]; N4 = ["The UK", "The EU", "Africa, Asia, S. America", "Everywhere else"]
ORD = [("The UK", 58, 0), ("The EU", 23, 1), ("Africa", 5, 2), ("Asia", 4, 2), ("South America", 4, 2), ("Rest of Europe", 3, 3), ("North America", 2, 3), ("Australasia", 1, 3)]
assert sum(v for _, v, _ in ORD) == 100 and sum(V4) == 100
BB = [FN[0], FN[1]]; R(0, 0, W, H, bg); left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"; form = S["form"]; rad = S.get("radius", 0)
title = S.get("title", ["The UK produces 58%", "of the food it eats"]); sub = S.get("sub", "Share of food eaten in the UK by origin, 2025, by farm-gate value"); src = "Source: Defra, Agriculture in the United Kingdom 2025"
logo = S.get("logo", "full"); cf = S.get("layout") == "chart first"; hb = S.get("headbar")
if logo == "full" and not cf:
    g, ftop = te_footer.footer(S.get("footer", "rule_above"), left, right, H - B, src, h=46, size=17, ink=ink, muted=muted, font=FB[0], bleed_right=W); o.append(g)
else:
    T(left, H - B - 4, src, FB, fit(src, FB, 18, CW - (170 if logo == "text" else 0)), muted); ftop = H - B - 30
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, m=False):
    if not title: 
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
    z = fit(sub, FB, S.get("sub_size", 26), right - x); yy += ts * .30 + z * 1.0 + 6
    if not m: T(ax, yy, sub, FB, z, muted, an)
    return yy + 12
if cf: bh = block(0, True); ty = ftop - 34 - bh; block(ty); y0, y1 = B, ty - 74
else: y0 = block(B) + S.get("gap_top", 34); y1 = ftop - S.get("gap_bot", 34)
if cf and logo == "full": o.append(te_logo.logo(right, 40, 50))
x0, x1 = left, right
PATH = open(HERE + "/uk.path").read(); M = np.asarray(Image.open(HERE + "/uk-mask.png").convert("RGBA"))[..., 3] / 255.; _r = np.where(M.sum(1) > .5)[0]; _c = np.where(M.sum(0) > .5)[0]
MX0, MX1, MY0, MY1 = _c.min() / 2, _c.max() / 2, _r.min() / 2, _r.max() / 2; CUM = np.cumsum(M.sum(1)) / M.sum(); MA = (MX1 - MX0) / (MY1 - MY0)
def ukmap(x, y, h, shares, cols, gap=3, up=False):
    """area-true bands; returns [(y_mid, right edge x)] per band in picture units"""
    k = h / (MY1 - MY0); tx, ty = x - MX0 * k, y - MY0 * k; cid = f"c{len(o)}"; out = []
    o.append(f'<defs><clipPath id="{cid}"><path d="{PATH}" transform="translate({tx:.2f},{ty:.2f}) scale({k:.4f})"/></clipPath></defs><g clip-path="url(#{cid})">')
    at = lambda f: np.searchsorted(CUM, min(max(f, 0), 1)) / 2; a = 0; chk = []
    for s, c in zip(shares, cols):
        f0, f1 = (1 - a - s / 100, 1 - a) if up else (a, a + s / 100); q0 = MY0 if f0 < .001 else at(f0); q1 = MY1 + 1 if f1 > .999 else at(f1)
        o.append(f'<rect x="{x - 4:.1f}" y="{ty + q0 * k:.2f}" width="{h * MA + 8:.1f}" height="{(q1 - q0) * k + .5:.2f}" fill="{c}"/>')
        r = at((f0 + f1) / 2); row = np.where(M[int(min(r * 2, len(M) - 1))] > .5)[0]; near = M[int(max(0, r * 2 - 14)):int(r * 2 + 14)]; xs = np.where(near.max(0) > .5)[0]
        out.append((ty + r * k, tx + xs.max() / 2 * k, tx + xs.min() / 2 * k)); a += s / 100; chk.append((q0, q1))
    for q0, q1 in (chk[:-1] if not up else chk[1:]): pass
    for q0, q1 in chk:
        if q0 > MY0: o.append(f'<line x1="{x - 4:.1f}" x2="{x + h * MA + 8:.1f}" y1="{ty + q0 * k:.2f}" y2="{ty + q0 * k:.2f}" stroke="{bg}" stroke-width="{gap}"/>')
    o.append("</g>"); print("area", [round(100 * float(CUM[min(int(q1 * 2), len(CUM) - 1)] - CUM[int(q0 * 2)]), 1) for q0, q1 in chk]); return out
def arrow(xa, ya, xb, yb):
    an = math.atan2(yb - ya, xb - xa); C(xa, ya, 4.5, ink); L(xa, ya, xb - 12 * math.cos(an), yb - 12 * math.sin(an), ink, 2, "4 6")
    p = [(xb, yb)] + [(xb - 13 * math.cos(an) + s * 6.5 * math.sin(an), yb - 13 * math.sin(an) - s * 6.5 * math.cos(an)) for s in (1, -1)]; o.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in p) + f'" fill="{ink}"/>')
def labels(x, mids, vals, names, big=46, sm=25, mn=None):
    """number above name, spread so no two touch"""
    ht = big * .74 + 10 + sm; ys = list(mids); g = ht + 17
    for _ in range(600):
        for i in range(len(ys) - 1):
            d = g - (ys[i + 1] - ys[i])
            if d > 0: ys[i] -= d / 2; ys[i + 1] += d / 2
    if mn and ys[-1] + ht / 2 > mn:
        ys[-1] = mn - ht / 2
        for i in range(len(ys) - 2, -1, -1): ys[i] = min(ys[i], ys[i + 1] - g)
    for y, v, n in zip(ys, vals, names): T(x, y - ht / 2 + big * .74, f"{v}%", BB, big); T(x, y + ht / 2 - 4, n, FB, sm, ink)
def vbar(x, y, w, h, vals=V4, cols=C4):
    a = y; out = []
    for v, c in zip(vals, cols): q = h * v / 100; R(x, a, w, q + .4, c, 0); out.append(a + q / 2); a += q
    a = y
    for v in vals[:-1]: a += h * v / 100; L(x, a, x + w, a, bg, 3)
    return out
if form == "mapbar":
    h = min(y1 - y0, S.get("maxh", 2000)); y = y0 + (y1 - y0 - h) / 2; big = S.get("big", 46); sm = S.get("sm", 25); lw = max(max(tw(n, FB, sm) for n in N4), 1); mw = h * MA; bw = S.get("bw", 56); ga = min(170, CW - mw - bw - 26 - lw); tot = mw + ga + bw + 26 + lw; xs = x0 + (CW - tot) / 2
    pts = ukmap(xs, y, h, V4, C4, up=S.get("up", False)); bx = xs + mw + ga; order = list(range(4))
    if S.get("up"): ms = vbar(bx, y, bw, h, V4[::-1], C4[::-1])[::-1]
    else: ms = vbar(bx, y, bw, h)
    for (py, px, _), m in zip(pts, ms): arrow(px + 12, py, bx - 9, m)
    if S.get("up"): labels(bx + bw + 26, ms[::-1], V4[::-1], N4[::-1], big, sm)
    else: labels(bx + bw + 26, ms, V4, N4, big, sm, mn=y + h + 16)
elif form == "bag":      # a shopping bag whose straight body is the 100% bar
    hh = 110; a = y0 + hh; h = y1 - a; w = min(CW * .46, h * .72); bx = x0 + 10; cx = bx + w / 2
    o.append(f'<path d="M{cx - w*.22:.1f},{a+2:.1f} V{a-hh*.45:.1f} a{w*.22:.1f},{hh*.5:.1f} 0 0 1 {w*.44:.1f},0 V{a+2:.1f}" fill="none" stroke="{ink}" stroke-width="11"/>')
    ms = vbar(bx, a, w, h); lx = bx + w + 50
    for m, c in zip(ms, C4): L(bx + w + 8, m, lx - 10, m, ink, 2)
    labels(lx, ms, V4, N4, 48, 27, mn=y1 + 4)
elif form == "receipt":
    w = CW * .74; rx = (W - w) / 2; R(rx, y0, w, y1 - y0, "#FFFFFF"); o.append(f'<rect x="{rx:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{y1-y0:.1f}" fill="none" stroke="{grid}" stroke-width="2"/>')
    a = rx + 40; b = rx + w - 40; z = 29; T(a, y0 + 54, "£100 of food eaten in the UK", BB, 31); L(a, y0 + 76, b, y0 + 76, ink, 2, "6 6"); n = len(ORD); rowh = (y1 - y0 - 76 - 104) / n
    for i, (nm, v, c) in enumerate(ORD): yy = y0 + 76 + (i + .5) * rowh + 10; R(a, yy - 19, 21, 21, C4[c]); T(a + 36, yy, nm, FB, z); T(b, yy, f"£{v}", BB, z, ink, "end")
    L(a, y1 - 98, b, y1 - 98, ink, 2, "6 6"); T(a, y1 - 48, "Total", BB, 34); T(b, y1 - 48, "£100", BB, 34, ink, "end")
elif form in ("bars", "abroad", "cols"):
    D = ORD if form != "abroad" else [x for x in ORD if x[1] != 58]; n = len(D); mx = D[0][1]
    if form == "cols":
        p = CW / n; w = p * .66; b = y1 - 66
        for i, (nm, v, c) in enumerate(D):
            h = (b - y0 - 50) * v / mx; x = x0 + i * p + (p - w) / 2; R(x, b - h, w, h, C4[c], 0); T(x + w / 2, b - h - 14, f"{v}%", BB, 32, ink, "middle")
            for j, t in enumerate(nm.split(" ") if nm != "Rest of Europe" else ["Rest of", "Europe"]): T(x + w / 2, b + 28 + j * 25, t, FB, 22, ink, "middle")
        L(x0, b, x1, b, ink, 2)
    else:
        z = S.get("nsize", 28); lx = x0 + max(tw(d[0], FB, z) for d in D) + 22; p = (y1 - y0) / n; bh = p * S.get("fat", .62); k = (x1 - lx - 80) / mx
        for i, (nm, v, c) in enumerate(D): yy = y0 + i * p + (p - bh) / 2; T(lx - 18, yy + bh / 2 + z * .35, nm, FB, z, ink, "end"); R(lx, yy, v * k, bh, C4[c], min(rad, 4)); T(lx + v * k + 12, yy + bh / 2 + 11, f"{v}%", BB, 31)
        L(lx, y0, lx, y1, ink, 2)
elif form == "waterfall":
    n = len(ORD) + 1; p = CW / n; w = p * .74; b = y1 - 62; s = (b - y0 - 34) / 100; a = 0
    for i, (nm, v, c) in enumerate(ORD + [("All food", 100, None)]):
        x = x0 + i * p + (p - w) / 2
        if c is None: R(x, b - 100 * s, w, 100 * s, "#A3978A"); T(x + w / 2, b - 100 * s - 12, "100%", BB, 27, ink, "middle")
        else: R(x, b - (a + v) * s, w, max(v * s, 1), C4[c]); T(x + w / 2, b - (a + v) * s - 12, f"{v}%" if i == 0 else f"+{v}%", BB, 27, ink, "middle"); a += v; L(x + w, b - a * s, x + p + (p - w) * 0, b - a * s, muted, 2, "3 5")
        ls = {"Rest of Europe": ["Rest of", "Europe"], "All food": ["All", "food"]}.get(nm, nm.split(" ")); z = min(fit(t, FB, 22, p * 1.0) for t in ls)
        for j, t in enumerate(ls): T(x + w / 2, b + 27 + j * 24, t, FB, z, ink, "middle")
    L(x0, b, x1, b, ink, 2)
elif form == "onenum":
    h = y1 - y0; mw = h * MA; xs = x0 + (CW - mw - 70 - 320) / 2; pts = ukmap(xs, y0, h, [58, 42], [C4[0], C4[3]]); lx = xs + mw + 70
    for (py, px, _), v, t in zip(pts, (58, 42), (("produced", "in the UK"), ("produced", "abroad"))):
        yy = py - 10; L(px + 14, yy + 2, lx - 14, yy + 2, ink, 2); C(px + 14, yy + 2, 5, ink); z = 108; T(lx, yy + 38, f"{v}%", BB, z, C4[0] if v == 58 else ink); T(lx + 4, yy + 78, " ".join(t), FB, 32)
elif form == "plates":   # ten plates, one plate = 10%
    nc = 5; gx = 22; s = (CW - gx * 4) / 5; leg = 150; rowg = 30; tot = 2 * s + rowg; a = y0 + max(0, (y1 - leg - y0 - tot) / 2); cum = np.cumsum([0] + V4)
    for i in range(10):
        cx = x0 + (i % 5) * (s + gx) + s / 2; cy = a + (i // 5) * (s + rowg) + s / 2; C(cx, cy, s / 2, ink); C(cx, cy, s / 2 - 2.5, "#FFFFFF"); ri = s * .40
        for j in range(4):
            lo, hi = max(cum[j], i * 10), min(cum[j + 1], i * 10 + 10)
            if hi <= lo: continue
            if hi - lo == 10: C(cx, cy, ri, C4[j]); continue
            t0, t1 = [2 * math.pi * (u - i * 10) / 10 - math.pi / 2 for u in (lo, hi)]; o.append(f'<path d="M{cx:.1f},{cy:.1f} L{cx+ri*math.cos(t0):.1f},{cy+ri*math.sin(t0):.1f} A{ri:.1f},{ri:.1f} 0 {int(hi-lo>5)} 1 {cx+ri*math.cos(t1):.1f},{cy+ri*math.sin(t1):.1f} Z" fill="{C4[j]}"/>')
    T(W / 2, a + tot + 48, "One plate = 10% of the food eaten in the UK", FB, 23, muted, "middle"); w4 = CW / 4
    nm4 = [["The UK"], ["The EU"], ["Africa, Asia,", "S. America"], ["Everywhere", "else"]]
    for j in range(4): x = x0 + j * w4; R(x, y1 - 66, 20, 20, C4[j]); T(x + 30, y1 - 46, f"{V4[j]}%", BB, 36); [T(x + 30, y1 - 18 + q * 25, t, FB, 22) for q, t in enumerate(nm4[j])]
elif form == "barcode":  # 100 stripes, one stripe = 1%
    p = CW / 100; b = y1 - 108; i = 0
    for j in range(4):
        for _ in range(V4[j]): R(x0 + i * p + p * .14, y0, p * .72, b - y0, C4[j]); i += 1
    nm4 = [["The UK"], ["The EU"], ["Africa, Asia,", "S. America"], ["Other"]]; a = 0
    for j in range(4):
        x = x0 + a * p + p * .14; an = "start"; xx = x if j < 3 else x1; an = "start" if j < 3 else "end"
        T(xx, b + 46, f"{V4[j]}%", BB, 42, ink, an); [T(xx, b + 76 + q * 26, t, FB, 20, ink, an) for q, t in enumerate(nm4[j])]; a += V4[j]
elif form == "mapall":   # map in eight bands, every origin named by its own band
    h = y1 - y0; z = 27; lw = max(tw(d[0], FB, z) for d in ORD) + 88; mw = h * MA; tot = mw + 110 + lw; xs = x0 + max(0, (CW - tot) / 2); cols = []; tint = {3: 0, 4: .38, 2: -.0}
    shade = {"Africa": 0, "Asia": .3, "South America": .55, "Rest of Europe": 0, "North America": .3, "Australasia": .55}
    cols = [mix(C4[c], bg, shade.get(nm, 0)) for nm, v, c in ORD]; pts = ukmap(xs, y0, h, [v for _, v, _ in ORD], cols, gap=2); lx = xs + mw + 110; ys = [p[0] for p in pts]; g = 46
    for _ in range(900):
        for i in range(7):
            d = g - (ys[i + 1] - ys[i])
            if d > 0: ys[i] -= d / 2; ys[i + 1] += d / 2
    sh = max(0, ys[-1] + 14 - y1); ys = [y - (sh if i > 0 else 0) for i, y in enumerate(ys)]
    for (nm, v, c), (py, px, _), yy, cc in zip(ORD, pts, ys, cols): C(px + 10, py, 4, ink); L(px + 10, py, lx - 12, yy, ink, 1.6); T(lx, yy + 10, f"{v}%", BB, 31); T(lx + 78, yy + 10, nm, FB, z)
elif form == "mapbar8":  # v2 (user 16 Dec): saved map + 100% bar, all eight origins named, tints of the same four colours
    shade = {"Asia": .28, "South America": .5, "North America": .28, "Australasia": .5}; cols = [mix(C4[c], bg, shade.get(nm, 0)) for nm, v, c in ORD]; vals = [v for _, v, _ in ORD]
    h = y1 - y0; z = 26; big = 33; lw = 84 + max(tw(d[0], FB, z) for d in ORD); mw = h * MA; bw = 54; lead = 52; ga = min(150, CW - mw - bw - lead - lw); xs = x0 + (CW - mw - ga - bw - lead - lw) / 2
    pts = ukmap(xs, y0, h, vals, cols, gap=2); bx = xs + mw + ga; ms = vbar(bx, y0, bw, h, vals, cols)
    R(bx, y0, 0, 0, bg); g4 = [(0, 0), (1, 1), (2, 4), (5, 7)]
    for a, b in g4:
        i = (a + b) // 2; m = (ms[a] - h * vals[a] / 200 + ms[b] + h * vals[b] / 200) / 2; arrow(pts[i][1] + 12, pts[i][0], bx - 9, m)
    ys = list(ms); g = 45; ys[-1] = y1 + 2 - 10
    for i in range(6, -1, -1): ys[i] = min(ys[i], ys[i + 1] - g)
    lx = bx + bw + lead
    for (nm, v, c), m, yy in zip(ORD, ms, ys): o.append(f'<polyline points="{bx+bw+5:.1f},{m:.1f} {lx-10:.1f},{yy:.1f}" fill="none" stroke="{ink}" stroke-width="1.8"/>'); T(lx, yy + 11, f"{v}%", BB, big); T(lx + 84, yy + 10, nm, FB, z)
elif form == "mapzoom":  # map 58 / 42, then the 42 opened up as its own bar list
    h = y1 - y0; mw = h * MA; pts = ukmap(x0, y0, h, [58, 42], [C4[0], C4[1]]); lx = x0 + mw + 80; py, px, _ = pts[0]
    L(px + 12, py - 60, lx - 14, py - 60, ink, 2); C(px + 12, py - 60, 4.5, ink) if False else None; T(lx, py - 46, "58%", BB, 70, C4[0]); T(lx + 3, py - 10, "from the UK", FB, 29)
    D = [x for x in ORD if x[0] != "The UK"]; rows = 46; top = y1 - rows * 7; T(lx, top - 52, "42%", BB, 70, C4[1]); T(lx + 3, top - 16, "from abroad", FB, 29); py, px, _ = pts[1]; L(px + 12, py, lx - 14, top - 70, ink, 2)
    z = 23; nx = lx + max(tw(d[0], FB, z) for d in D) + 14; k = (x1 - nx - 58) / 23
    for i, (nm, v, c) in enumerate(D): yy = top + i * rows + 12; T(lx + 3, yy + 22, nm, FB, z); R(nx, yy + 1, v * k, 28, C4[1]); T(nx + v * k + 9, yy + 23, f"{v}%", BB, 24)
elif form == "mapstrip": # map with bands, one wide split bar under it
    h = y1 - y0 - 200; mw = h * MA; mx = (W - mw) / 2; ukmap(mx, y0, h, V4, C4); b = y1 - 160; a = x0; nm4 = [["The UK"], ["The EU"], ["Africa, Asia,", "S. America"], ["Other"]]
    for j in range(4):
        w = CW * V4[j] / 100; R(a, b, w, 56, C4[j]); (L(a, b, a, b + 56, bg, 3) if j else None); xx, an = (a, "start") if j < 3 else (x1, "end")
        T(xx, b + 98, f"{V4[j]}%", BB, 40, ink, an); [T(xx, b + 128 + q * 25, t, FB, 20, ink, an) for q, t in enumerate(nm4[j])]; a += w
elif form == "mapdirect": # bands stacked from the bottom up, labels either side, no bar
    h = y1 - y0; mw = h * MA; mx = (W - mw) / 2 - 40; pts = ukmap(mx, y0, h, V4, C4, up=True); z = 52
    for j, (py, px, pl) in enumerate(pts):
        if j == 0: lx = px + 70; T(lx, py + 4, "58%", BB, 84); T(lx + 3, py + 44, "The UK", FB, 30); L(px + 12, py - 24, lx - 12, py - 24, ink, 2)
        else: lx = x1 - 250; yy = {1: py, 2: py, 3: py - 10}[j]; L(px + 12, py, lx - 12, yy, ink, 2); T(lx, yy + 10, f"{V4[j]}%", BB, z); T(lx + 2, yy + 44, N4[j], FB, fit(N4[j], FB, 25, 250))
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(x for x in o if x) + "</svg>")
