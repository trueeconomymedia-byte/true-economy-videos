#!/usr/bin/env python3
"""29 Dec 2026 bycountry (how Europe's new cars are powered, ACEA Jan-Nov 2026) - from the 21 Dec builder; parametric builder for A-F, R-Z, J-M. usage: draft.py SPEC.json OUT.svg"""
import sys, json, math, re
src_ = open("/tmp/tev/scripts/formats/biggest_companies_2026-12-14/draft.py").read()
head = re.sub(r"CO = \[.*?\nW, H, B", "W, H, B", src_[:src_.index("R(0, 0, W, H, bg)")], flags=re.S); exec(head)
D = json.load(open("/tmp/tev/playbook/animated/still_data/bycountry-new-cars-by-fuel-2026-12-29.json")); ROW = [(r["name"], *r["values"]) for r in D["rows"]]
for r in ROW: assert sum(r[1:]) == 100, r
if S.get("no_ea"): ROW = [r for r in ROW if r[0] != "EU average"]
R(0, 0, W, H, bg); left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"
COL = [S.get("cash", "#3A6FC4"), S.get("card", "#2E8F6C"), S.get("phone", "#E8B83A")] + S.get("extra", ["#9C4A8C", "#1F2F63", "#DD7F2E", "#EFA9A3"])[:len(D["categories"]) - 4] + [S.get("other", "#D9CFBF")]; NC = len(COL); LAB = [c["name"] for c in D["categories"]]
form, rad = S["form"], S.get("radius", 0); BB = [FN[0], 700]
title = S.get("title", ["Where Europe's", "household money goes"]); full = S.get("title_mode") == "full"; it = S.get("italic_sub", False)
sub = S.get("sub", D["subtitle"]); take = S.get("takeaway", D["footer"])
src = D["source"]; logo = S.get("logo", "full"); tl = S.get("logo_top")
if logo == "full" and not tl:
    g, ftop = te_footer.footer(S.get("footer", "rule_above"), left, right, H - B, src, h=44, size=16, ink=ink, muted=muted, font=FB[0], italic=it, bleed_right=W); o.append(g)
else:
    T(left, H - B - 6, src, FB, fit(src, FB, 17, CW - 160, it), muted, it=it); ftop = H - B - 34
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, m=False):
    ax, an = (W / 2, "middle") if ctr else (left + (46 if S.get("left_bar") else 0), "start"); ytop = y; hd = S.get("header", "plain")
    if hd in ("rule", "bar"):
        if not m: R(left, y, 96 if hd == "rule" else 64, 8, S.get("accent", ink))
        y += 28
    if title:
        ls = [" ".join(title)] if full else title; ts = min(fit(l, FT, S.get("tsize", 84 if full else 60), CW * S.get("tscale", 1)) for l in ls)
        for l in ls:
            y += ts * .9
            if not m: T(ax, y, l, FT, ts, ink, an)
            y += ts * .17
        if S.get('left_bar') and not m: R(left, ytop + 8, 12, y - ytop - 4, ink)
        y += 8
    if sub:
        z = fit(sub, FB, 25, CW, it); y += z * 1.28
        if not m: T(ax, y, sub, FB, z, muted, an, it)
    return y + 8
if S.get("layout") == "chart first":
    bh = block(0, True); ty = ftop - 36 - bh; block(ty); y0, y1 = B, ty - 50
    if tl: o.append(te_logo.logo(right, B - 6, 44)); y0 += 58
else:
    y0 = block(B) + 32; y1 = ftop - 24
    if take: tz = fit(take, BB, 28, CW * .93); T(W / 2 if ctr else left, ftop - 20, take, BB, tz, ink, "middle" if ctr else "start"); y1 = ftop - 20 - tz - 22
x0, x1 = left, right; N = len(ROW); EA = lambda n: n == "EU average"
nf = lambda n: BB if EA(n) else FB
def key(y, a, b, idx=None, size=23, centre=False):
    idx = idx or tuple(range(NC))
    z = size; w = lambda z: sum(34 + tw(LAB[i], BB, z) for i in idx)
    while w(z) + 24 * (len(idx) - 1) > b - a: z -= .5
    g = min((b - a - w(z)) / max(1, len(idx) - 1), 50); x = a + ((b - a - w(z) - g * (len(idx) - 1)) / 2 if centre else 0)
    for i in idx: R(x, y - 15, 24, 15, COL[i]); T(x + 34, y, LAB[i], BB, z); x += 34 + tw(LAB[i], BB, z) + g
def names_w(z): return 1.07 * max(tw(r[0], nf(r[0]), z) for r in ROW)
if form == "hbars":
    z = S.get("nsize", 25); lx = x0 + names_w(z) + 18; key(y0 + 16, lx, x1); a = y0 + 34; p = (y1 - a) / N; bh = p * S.get("fat", .7)
    for i, r in enumerate(ROW):
        y = a + i * p + (p - bh) / 2; x = lx; T(lx - 16, y + bh / 2 + z * .35, r[0], nf(r[0]), z, ink, "end")
        for j in range(NC):
            w = (x1 - lx) * r[j + 1] / 100; R(x, y, w + (.5 if j < NC - 1 else 0), bh, COL[j])
            if j < NC - 1: s = min(25, bh * .56, w * .42); T(x + w / 2, y + bh / 2 + s * .35, f"{r[j+1]}%", BB, s, on(COL[j]), "middle")
            x += w
elif form == "vcols":
    key(y0 + 16, x0, x1, centre=ctr); a = y0 + 38; b = y1 - 34; p = CW / N; w = p * .84
    z = min(fit(r[0], nf(r[0]), 23, p * .97) for r in ROW)
    for i, r in enumerate(ROW):
        x = x0 + i * p + (p - w) / 2; y = b
        for j in range(NC):
            h = (b - a) * r[j + 1] / 100; y -= h; R(x, y, w, h + (.5 if j else 0), COL[j])
            if j < NC - 1: s = min(25, h * .75); T(x + w / 2, y + h / 2 + s * .35, f"{r[j+1]}%", BB, s, on(COL[j]), "middle")
        T(x + w / 2, b + 26, r[0], nf(r[0]), z, ink, "middle")
elif form == "waffle":
    key(y0 + 16, x0, x1); nc = S.get("nc", 5); nr = -(-N // nc); a = y0 + 34; gx = 26; pw = (CW - gx * (nc - 1)) / nc; ph = (y1 - a) / nr; vals = S.get("vals")
    s = min(pw, ph - (66 if vals else 44)); q = s / 10
    for i, r in enumerate(ROW):
        px = x0 + (i % nc) * (pw + gx) + (pw - s) / 2; py = a + (i // nc) * ph; seq = [j for j in range(NC) for _ in range(r[j + 1])]
        T(px, py + 26, r[0], BB, fit(r[0], BB, 25, s), ink)
        for k, j in enumerate(seq):
            cx, cy = px + (k % 10 + .5) * q, py + 38 + (k // 10 + .5) * q
            if S.get("square"): R(cx - q * .44, cy - q * .44, q * .88, q * .88, COL[j])
            else: C(cx, cy, q * .42, COL[j])
        if vals: T(px, py + 38 + s + 22, f"{r[1]}% outright, {r[3]}% rent", FB, fit(f"{r[1]}% outright, {r[3]}% rent", FB, 19, s), muted)
elif form == "butterfly":
    z = 25; nw = names_w(z) + 30; mid = W / 2; k = (CW / 2 - nw / 2 - 62) / 92; a = y0 + 34; p = (y1 - a) / N; bh = p * .7
    T(mid - nw / 2, y0 + 18, "Owned outright", BB, 27, COL[0] if lum(COL[0]) < 150 else ink, "end"); T(mid + nw / 2, y0 + 18, "Rented", BB, 27, COL[2] if lum(COL[2]) < 150 else ink)
    for i, r in enumerate(ROW):
        y = a + i * p + (p - bh) / 2; T(mid, y + bh / 2 + 9, r[0], nf(r[0]), z, ink, "middle")
        for v, sg, c, win in ((r[1], -1, COL[0], r[1] > r[3]), (r[3], 1, COL[2], r[3] > r[1])):
            w = v * k; xx = mid + sg * nw / 2; R(xx - w if sg < 0 else xx, y, w, bh, c if win else mix(bg, c, .42), rad); T(xx + sg * (w + 10), y + bh / 2 + 9, f"{v}%", BB, 25, ink, "end" if sg < 0 else "start")
elif form == "bubbles":
    z = 25; lx = x0 + names_w(z) + 10; cw = (x1 - lx) / 3; a = y0 + 34; p = (y1 - a) / N; rr = min(p * .56, cw * .4); 
    for j in range(3): T(lx + cw * (j + .5), y0 + 18, LAB[j], BB, 25, ink, "middle")
    for i, r in enumerate(ROW):
        y = a + (i + .5) * p; L(x0, y + p / 2, x1, y + p / 2, grid, 1.2) if i < N - 1 else None; T(x0, y + 9, r[0], nf(r[0]), z)
        for j in range(3): v = r[j + 1]; q = rr * .86 * math.sqrt(v / 92); C(lx + cw * (j + .5) - 30, y, q, COL[j]); T(lx + cw * (j + .5) - 30 + rr * .86 + 12, y + 9, f"{v}%", BB, 25)
elif form == "pairs":
    z = 25; lx = x0 + names_w(z) + 30; xr = x1 - 34; key(y0 + 16, lx, xr, (0, 1, 2)); a = y0 + 38; b = y1 - 30; p = (b - a) / N; X = lambda v: lx + (xr - lx) * v / 96
    for t in (0, 20, 40, 60, 80): L(X(t), a, X(t), b, grid, 1.5); T(X(t), b + 24, f"{t}%", FB, 19, muted, "middle")
    for i, r in enumerate(ROW):
        y = a + (i + .5) * p; T(lx - 24, y + 9, r[0], nf(r[0]), z, ink, "end"); L(X(min(r[1:4])), y, X(max(r[1:4])), y, mix(bg, muted, .4), 5); near = abs(X(r[1]) - X(r[2])) < 46
        rr = min(23, p * .37)
        for j in (2, 1, 0) if r[1] > r[2] else (2, 0, 1):
            C(X(r[j + 1]), y, rr, COL[j]) if not (near and j < 2) else None
            if not (near and j < 2): T(X(r[j + 1]), y + 6, str(r[j + 1]), BB, rr * .85, on(COL[j]), "middle")
        if near:
            for j in (0, 1):
                d = -1 if r[j + 1] < r[2 - j] else 1; C(X(r[j + 1]), y, rr * .5, COL[j]); R(X(r[j + 1]) + (rr * .6 if d > 0 else -rr * 2.1), y - 10, rr * 1.5, 20, bg); T(X(r[j + 1]) + d * rr * .75, y + 7, str(r[j + 1]), BB, rr * .85, ink, "start" if d > 0 else "end")
elif form == "split":
    z = 25; lx = x0 + names_w(z) + 18; g = 78; k = (x1 - lx - g * 3 + 18) / (92 + 47 + 61); xs = [lx, lx + 92 * k + g, lx + 139 * k + 2 * g]; a = y0 + 34; p = (y1 - a) / N; bh = p * .7
    for j in range(3): t = LAB[j]; T(xs[j], y0 + 18, t, BB, 24)
    for i, r in enumerate(ROW):
        y = a + i * p + (p - bh) / 2; T(lx - 16, y + bh / 2 + 9, r[0], nf(r[0]), z, ink, "end")
        for j in range(3): w = r[j + 1] * k; R(xs[j], y, w, bh, COL[j], rad); T(xs[j] + w + 8, y + bh / 2 + 9, f"{r[j+1]}%", BB, 23)
elif form == "gap":
    z = 25; nw = names_w(z); ds = [r[1] - r[3] for r in ROW]; xa = x0 + nw + 100; k = (x1 - xa - 70) / (88 + 56); zx = xa + 56 * k; a = y0 + 40; p = (y1 - a) / N; bh = p * .7
    T(zx + 14, y0 + 20, "More own outright", BB, 25, COL[0] if lum(COL[0]) < 150 else ink); T(zx - 14, y0 + 20, "More rent", BB, 25, COL[1] if lum(COL[1]) < 150 else ink, "end")
    for i, (r, v) in enumerate(zip(ROW, ds)):
        y = a + i * p + (p - bh) / 2; w = abs(v) * k; T(x0, y + bh / 2 + 9, r[0], nf(r[0]), z); R(zx if v > 0 else zx - w, y, w, bh, COL[0] if v > 0 else COL[2], rad)
        T(zx + (w + 10 if v > 0 else -w - 10), y + bh / 2 + 9, f"{abs(v)} pts" if abs(v) > 1 else "1 pt", BB, 25, ink, "start" if v > 0 else "end")
    L(zx, a - 6, zx, y1, ink, 2.5)
elif form == "scatter":
    lo, hi = 20, 65; s = min(CW - 70, y1 - y0 - 66); ox = x0 + 64; oy = y0 + s + 4; wd = x1 - ox; X = lambda v: ox + wd * (v - lo) / (hi - lo); Y = lambda v: oy - s * (v - lo) / (hi - lo)
    o.append(f'<polygon points="{ox},{oy} {X(hi)},{oy} {X(hi)},{Y(hi)}" fill="{mix(bg, COL[0], .14)}"/><polygon points="{ox},{oy} {ox},{Y(hi)} {X(hi)},{Y(hi)}" fill="{mix(bg, COL[1], .14)}"/>')
    for t in (20, 30, 40, 50, 60): T(X(t), oy + 26, f"{t}%", FB, 19, muted, "middle"); T(ox - 10, Y(t) + 7, f"{t}%", FB, 19, muted, "end"); L(X(t), oy, X(t), Y(hi), grid, 1); L(ox, Y(t), X(hi), Y(t), grid, 1)
    L(ox, oy, X(hi), Y(hi), muted, 2.5, "7 7"); T(X(hi), oy + 54, "Share paid in cash", BB, 22, ink, "end"); T(ox + 14, Y(hi) + 30, "Share paid by physical card", BB, 22)
    T(X(hi) - 14, oy - 18, "Cash ahead", BB, 26, COL[0] if lum(COL[0]) < 150 else ink, "end"); T(X(43), Y(60) + 9, "Cards ahead", BB, 26, COL[1] if lum(COL[1]) < 150 else ink)
    off = {"Spain": (0, 36, "middle"), "Italy": (18, -8, "start"), "Austria": (18, 20, "start"), "UK": (-18, -4, "end"), "Ireland": (-18, 22, "end")}
    for r in ROW: c = COL[0] if r[1] > r[2] else COL[1]; C(X(r[1]), Y(r[2]), 12, c); dx, dy, an = off.get(r[0], (18, 8, "start")); T(X(r[1]) + dx, Y(r[2]) + dy, r[0], BB if EA(r[0]) else FB, 24, ink, an)
elif form == "slope":
    xa, xb = x0 + CW * .31, x1 - CW * .31; a = y0 + 52; lo, hi = 24, 64; Y = lambda v: y1 - 6 - (y1 - a - 6) * (v - lo) / (hi - lo)
    for x, t, c in ((xa, "Cash", COL[0]), (xb, "Physical card", COL[1])): T(x, y0 + 22, t, BB, 27, ink, "middle"); L(x, a - 14, x, y1, grid, 3)
    def spread(vals, g):
        idx = sorted(range(N), key=lambda i: (-vals[i], i)); ys = [Y(vals[i]) for i in idx]
        for _ in range(400):
            for q in range(N - 1):
                d = g - (ys[q + 1] - ys[q])
                if d > 0: ys[q] -= d / 2; ys[q + 1] += d / 2
        lift = min(0, y1 - ys[-1]); ys = [y + lift for y in ys]; return dict(zip(idx, ys))
    ya, yb = spread([r[1] for r in ROW], 30), spread([r[2] for r in ROW], 30)
    for i, r in enumerate(ROW):
        c = COL[0] if r[1] > r[2] else COL[1]; L(xa, Y(r[1]), xb, Y(r[2]), c, 7 if EA(r[0]) else 4.5); C(xa, Y(r[1]), 9, c); C(xb, Y(r[2]), 9, c)
        for x, v, y, d in ((xa, r[1], ya[i], -1), (xb, r[2], yb[i], 1)):
            L(x + d * 11, Y(v), x + d * 34, y, muted, 1.3); t = f"{r[0]} {v}%" if d < 0 else f"{v}% {r[0]}"; T(x + d * 40, y + 8, t, nf(r[0]), 24, ink, "end" if d < 0 else "start")
elif form == "donuts":
    key(y0 + 16, x0, x1); nc = S.get("nc", 5); nr = -(-N // nc); a = y0 + 30; pw = CW / nc; ph = (y1 - a) / nr; rr = min(pw * .44, (ph - 100) / 2); ro = rr * .82; sw = rr * .36; ci = 2 * math.pi * ro
    for i, r in enumerate(ROW):
        cx = x0 + (i % nc + .5) * pw; top = a + (i // nc) * ph; cy = top + 44 + rr; T(cx, top + 28, r[0], BB, 25, ink, "middle"); cum = 0
        for j in range(NC): v = r[j + 1]; o.append(f'<circle cx="{cx}" cy="{cy}" r="{ro}" fill="none" stroke="{COL[j]}" stroke-width="{sw}" stroke-dasharray="{ci*v/100} {ci}" transform="rotate({-90 + 3.6 * cum} {cx} {cy})"/>'); cum += v
        T(cx, cy + 5, f"{r[1]}%", BB, rr * .42, ink, "middle"); T(cx, cy + 5 + rr * .23, "outright", FB, rr * .22, muted, "middle")
        T(cx, cy + rr + 26, f"Mortgage {r[2]}%", FB, 20, ink, "middle"); T(cx, cy + rr + 50, f"Rent {r[3]}%", FB, 20, ink, "middle")
elif form == "table":
    z = 27; lx = x0 + names_w(z) + 22; cw = (x1 - lx) / NC; a = y0 + 40; p = (y1 - a) / N
    for j in range(NC): T(lx + cw * (j + .5), y0 + 24, LAB[j], BB, fit(LAB[j], BB, 24, cw - 8), ink, "middle")
    for i, r in enumerate(ROW):
        y = a + i * p; T(lx - 18, y + p / 2 + 9, r[0], nf(r[0]), z, ink, "end")
        for j in range(NC):
            v = r[j + 1]; c = mix(bg, COL[j], .12 + .88 * v / 92); R(lx + j * cw + 2, y + 2, cw - 4, p - 4, c); T(lx + cw * (j + .5), y + p / 2 + 11, f"{v}%", BB, min(31, cw * .3), "#FFFFFF" if lum(c) < 140 else ink, "middle")
elif form == "ticks":
    z = 25; lx = x0 + names_w(z) + 18; key(y0 + 16, lx, x1); a = y0 + 32; p = (y1 - a) / N; q = (x1 - lx) / 100; bh = p * .5
    for i, r in enumerate(ROW):
        y = a + i * p + 30; T(lx - 16, y + bh / 2 + 9, r[0], nf(r[0]), z, ink, "end"); k = 0
        for j in range(NC):
            if j < NC - 1 and r[j + 1] >= 2:
                 near = j < NC - 1 and tw(f"{r[j+1]}%", BB, 20) + 4 > r[j + 1] * q
                 T(lx + (k + r[j + 1]) * q - 7 if near and k else lx + k * q, y - 6, f"{r[j+1]}%", BB, 20, ink, "end" if near and k else "start")
            for _ in range(r[j + 1]): R(lx + k * q + q * .14, y, q * .72, bh, COL[j]); k += 1
elif form == "houses":      # ten houses per country, one house = 10%
    z = 25; lx = x0 + names_w(z) + 18; key(y0 + 16, lx, x1); a = y0 + 36; p = (y1 - a) / N; hw = (x1 - lx) / 10; s = min(hw * .86, p * .84)
    for i, r in enumerate(ROW):
        y = a + i * p + (p - s) / 2; T(lx - 16, y + s * .72, r[0], nf(r[0]), z, ink, "end"); cum = 0
        d_ = "".join(f"M{lx+k*hw+(hw-s)/2:.1f},{y+s*.46:.1f} l{s/2:.1f},{-s*.46:.1f} l{s/2:.1f},{s*.46:.1f} v{s*.54:.1f} h{-s:.1f} z " for k in range(10))
        o.append(f'<clipPath id="h{i}"><path d="{d_}"/></clipPath><g clip-path="url(#h{i})">')
        for j in range(NC):
            if not r[j + 1]: continue
            pos = lambda v: lx + (v // 10) * hw + (hw - s) / 2 + (v % 10) / 10 * s if v < 100 else x1
            R(pos(cum), y, pos(cum + r[j + 1]) - pos(cum), s, COL[j]); cum += r[j + 1]
        o.append("</g>")
elif form == "treemap":     # one square per country, area = share
    key(y0 + 16, x0, x1); nc = 5; a = y0 + 34; gx = 20; pw = (CW - gx * 4) / 5; ph = (y1 - a) / 2; s = min(pw, ph - 82)
    for i, r in enumerate(ROW):
        px = x0 + (i % 5) * (pw + gx) + (pw - s) / 2; py = a + (i // 5) * ph; T(px, py + 27, r[0], BB, 25); py += 38; v = r[1:]
        w0 = s * v[0] / 100; R(px, py, w0, s, COL[0]); rest = s - w0; yy = py
        for j in (1, 2, 3): h = s * v[j] / (100 - v[0]); R(px + w0, yy, rest, h, COL[j]); (T(px + w0 + rest / 2, yy + h / 2 + 7, f"{v[j]}%", BB, 21, on(COL[j]), "middle") if j < NC - 1 and h > 24 and rest > 44 else None); yy += h
        T(px, py + s + 27, f"{v[0]}% outright", BB, 22, ink)
elif form == "street":      # the UK as 100 houses, the others as small bars
    uk = [r for r in ROW if r[0] == "UK"][0]; LAB = [f"{uk[j+1]} {t.lower()}" for j, t in enumerate(["Owned outright", "With a mortgage", "Rented", "Other"])]; key(y0 + 16, x0, x1, (0, 1, 2)); gw = CW * .56; q = min(gw / 10, (y1 - y0 - 40) / 10); a = y0 + 36 + ((y1 - y0 - 40) - q * 10) / 2; seq = [j for j in range(NC) for _ in range(uk[j + 1])]
    for k, j in enumerate(seq):
        x, y, s = x0 + (k % 10) * q, a + (k // 10) * q, q * .82; o.append(f'<path d="M{x:.1f},{y+s*.45:.1f} l{s/2:.1f},{-s*.45:.1f} l{s/2:.1f},{s*.45:.1f} v{s*.55:.1f} h{-s:.1f} z" fill="{COL[j]}"/>')
    lx = x0 + gw + 44; T(lx, a + 20, "Owned outright elsewhere", BB, fit("Owned outright elsewhere", BB, 25, x1 - lx)); oth = [r for r in ROW if r[0] != "UK"]; p = (q * 10 - 44) / 9; nwz = 1.05 * max(tw(r[0], FB, 23) for r in oth); k_ = (x1 - lx - nwz - 74) / 92
    for i, r in enumerate(oth): y = a + 40 + i * p; T(lx, y + p * .62, r[0], FB, 23); R(lx + nwz + 10, y + p * .2, r[1] * k_, p * .6, COL[0]); T(lx + nwz + 16 + r[1] * k_, y + p * .62, f"{r[1]}%", BB, 22)
elif form == "groups":      # what is most common in each country
    cw = (CW - 40) / 3; hd = ["Most own outright" if False else "Owning outright", "Having a mortgage", "Renting"]; mx = 6; a = y0 + 8; hh = 74; p = (y1 - a - hh - 10) / mx
    for j in range(3):
        x = x0 + j * (cw + 20); R(x, a, cw, hh, COL[j], rad); T(x + cw / 2, a + 47, hd[j], BB, fit(hd[j], BB, 29, cw - 24), on(COL[j]), "middle")
        g = sorted([r for r in ROW if max(r[1:4]) == r[j + 1]], key=lambda r: -r[j + 1])
        for i, r in enumerate(g):
            y = a + hh + 10 + i * p; R(x, y, cw, p - 8, "#FFFFFF", rad); T(x + 18, y + p / 2 + 5, r[0], nf(r[0]), fit(r[0], nf(r[0]), 28, cw - 118)); T(x + cw - 18, y + p / 2 + 8, f"{r[j+1]}%", BB, 36, ink, "end")
elif form == "halfs":       # half rings
    key(y0 + 16, x0, x1); nc = S.get("nc", 5); nr = -(-N // nc); a = y0 + 40; pw = CW / nc; ph = (y1 - a) / nr; rr = min(pw * .43, ph - 56); ro = rr * .8; sw = rr * .4; hc = math.pi * ro
    for i, r in enumerate(ROW):
        cx = x0 + (i % nc + .5) * pw; cy = a + (i // nc) * ph + (ph - rr - 44) / 2 + rr; cum = 0
        for j in range(NC): v = r[j + 1]; o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{ro:.1f}" fill="none" stroke="{COL[j]}" stroke-width="{sw:.1f}" stroke-dasharray="{hc*v/100:.2f} {hc*4:.1f}" transform="rotate({180 + 1.8 * cum:.2f} {cx:.1f} {cy:.1f})"/>') if v else None; cum += v
        T(cx, cy - 3, f"{r[1]}%", BB, rr * .36, ink, "middle"); T(cx, cy + 32, r[0], BB if S.get("bn", 1) else FB, 25, ink, "middle")
elif form == "minicols":    # three columns per country
    key(y0 + 16, x0, x1, (0, 1, 2)); a = y0 + 40; ph = (y1 - a) / 2; pw = CW / 5; k = (ph - 74) / max(max(r[1:4]) for r in ROW)
    for i, r in enumerate(ROW):
        px = x0 + (i % 5) * pw; b = a + (i // 5) * ph + ph - 40; w = pw * .27; L(px + 4, b, px + pw - 14, b, ink, 2)
        for j in range(3): x = px + 8 + j * (w + 3); h = r[j + 1] * k; R(x, b - h, w, h, COL[j], 0); T(x + w / 2, b - h - 7, str(r[j + 1]), BB, 22, ink, "middle")
        T(px + (pw - 10) / 2, b + 28, r[0], BB if r[0] == "UK" else FB, 24, ink, "middle")
elif form == "roofs":       # house-shaped columns
    key(y0 + 16, x0, x1, centre=ctr); a = y0 + 34; b = y1 - 34; p = CW / N; w = p * .8; rh = w * .5; z = min(fit(r[0], nf(r[0]), 23, p * .97) for r in ROW)
    for i, r in enumerate(ROW):
        x = x0 + i * p + (p - w) / 2; y = b; o.append(f'<path d="M{x-5:.1f},{a+rh:.1f} L{x+w/2:.1f},{a:.1f} L{x+w+5:.1f},{a+rh:.1f} z" fill="{mix(bg, ink, .82)}"/>')
        for j in range(NC):
            h = (b - a - rh - 4) * r[j + 1] / 100; y -= h; R(x, y, w, h + (.5 if j else 0), COL[j])
            if j < NC - 1: s = min(26, h * .72); T(x + w / 2, y + h / 2 + s * .35, f"{r[j+1]}%", BB, s, on(COL[j]), "middle") if s > 9 else None
        T(x + w / 2, b + 27, r[0], nf(r[0]), z, ink, "middle")
elif form == "strips":      # three ladders, countries at their value
    cw = CW / 3; a = y0 + 56; b = y1 - 8; Y = lambda v: b - (b - a) * v / 95
    for j in range(3):
        x = x0 + j * cw + 26; T(x - 12, y0 + 22, LAB[j], BB, 27); L(x, a - 10, x, b, COL[j], 9)
        rs = sorted(ROW, key=lambda r: -r[j + 1]); ys = [Y(r[j + 1]) for r in rs]
        for _ in range(600):
            for q in range(N - 1):
                d = 29 - (ys[q + 1] - ys[q])
                if d > 0: ys[q] -= d / 2; ys[q + 1] += d / 2
            m = ys[-1] - b
            if m > 0: ys[-1] = b
        for q in range(N - 2, -1, -1): ys[q] = min(ys[q], ys[q + 1] - 29)
        for r, yy in zip(rs, ys): C(x, Y(r[j + 1]), 9, ink if r[0] == "UK" else COL[j]); C(x, Y(r[j + 1]), 4, bg); L(x + 11, Y(r[j + 1]), x + 36, yy, muted, 1.2); T(x + 42, yy + 8, f"{r[j+1]}% {r[0]}", nf(r[0]), 23)
elif form == "diverge":     # owners left, renters right
    z = 25; nw = names_w(z) + 14; mxo = max(r[1] + r[2] for r in ROW); k = (CW - nw - 4) / (mxo + 61); zx = x0 + nw + mxo * k; a = y0 + 46; p = (y1 - a) / N; bh = p * .7
    T(zx - 14, y0 + 20, "Owners", BB, 27, ink, "end"); T(zx + 14, y0 + 20, "Renters", BB, 27)
    w1 = tw("Owners", BB, 27) + 40; lab = "outright"; xx = zx - 14 - w1
    T(xx, y0 + 20, "with a mortgage", FB, 22, ink, "end"); xx -= tw("with a mortgage", FB, 22) + 10; R(xx - 20, y0 + 4, 20, 17, COL[1]); xx -= 44; T(xx, y0 + 20, "outright", FB, 22, ink, "end"); xx -= tw("outright", FB, 22) + 10; R(xx - 20, y0 + 4, 20, 17, COL[0])
    for i, r in enumerate(ROW):
        y = a + i * p + (p - bh) / 2; T(x0, y + bh / 2 + 9, r[0], nf(r[0]), z); xx = zx - 3
        for j in (1, 0): w = r[j + 1] * k; R(xx - w, y, w + (.5 if j == 0 else 0), bh, COL[j]); (T(xx - w / 2, y + bh / 2 + 8, f"{r[j+1]}%", BB, 23 if w > 46 else 17, on(COL[j]), "middle") if w > (46 if j == 0 else 30) else None); xx -= w
        w = r[3] * k; R(zx + 3, y, w, bh, COL[2]); T(zx + 3 + w / 2, y + bh / 2 + 8, f"{r[3]}%", BB, 23, on(COL[2]), "middle") if w > 46 else T(zx + 11 + w, y + bh / 2 + 8, f"{r[3]}%", BB, 23)
        if r[1] * k <= 46: T(xx - 8, y + bh / 2 + 8, f"{r[1]}%", BB, 23, ink, "end")
elif form == "twobars":     # owners bar over renters bar
    z = 27; lx = x0 + names_w(z) + 18; key(y0 + 16, lx, x1); a = y0 + 32; p = (y1 - a) / N; bh = p * .36; k = (x1 - lx - 6) / 93
    for i, r in enumerate(ROW):
        y = a + i * p + p * .13; T(lx - 16, y + bh + 9, r[0], nf(r[0]), z, ink, "end"); w0, w1, w2, w3 = [v * k for v in r[1:]]
        R(lx, y, w0, bh, COL[0]); R(lx + w0, y, w1, bh, COL[1]); R(lx, y + bh + 2, w2, bh, COL[2]); R(lx + w2, y + bh + 2, w3, bh, COL[3])
        for x, w, v, c in ((lx, w0, r[1], COL[0]), (lx + w0, w1, r[2], COL[1])): T(x + w / 2, y + bh / 2 + 8, f"{v}%", BB, 22 if w > 46 else 19, on(c), "middle") if w > 34 else None
        if w2 > 44: T(lx + w2 / 2, y + bh * 1.5 + 10, f"{r[3]}%", BB, 22, on(COL[2]), "middle")
        else: T(lx + w2 + w3 + 10, y + bh * 1.5 + 10, f"{r[3]}% rented", BB, 22)
elif form == "numlist":     # typographic list, thin bar under each
    cols_ = [x0 + CW * .53, x0 + CW * .77, x1]; a = y0 + 42; p = (y1 - a) / N
    for j in range(3): T(cols_[j], y0 + 24, LAB[j], BB, 25, ink, "end")
    for i, r in enumerate(ROW):
        y = a + i * p; b = y + p - 24; T(x0, b - 12, r[0], nf(r[0]), 32); xx = x0
        for j in range(3): T(cols_[j], b - 10, f"{r[j+1]}%", BB, 46 if j == 0 else 32, COL[j] if lum(COL[j]) < 150 else ink, "end")
        for j in range(NC): R(xx, b, CW * r[j + 1] / 100 + (.5 if j < NC - 1 else 0), 12, COL[j]); xx += CW * r[j + 1] / 100
elif form == "steps":       # one joined landscape
    a = y0 + 10; b = y1 - 62; p = CW / N
    for i, r in enumerate(ROW):
        x = x0 + i * p; y = b
        for j in range(NC):
            h = (b - a) * r[j + 1] / 100; y -= h; R(x, y, p + (.6 if i < N - 1 else 0), h + (.6 if j else 0), COL[j])
            if j < NC - 1 and h > 26: T(x + p / 2, y + (30 if j == 0 else h / 2 + 8), f"{r[j+1]}%", BB, 25, on(COL[j]), "middle")
        s = min(fit(q[0], BB, 24, p * .97) for q in ROW); T(x + p / 2, b + 28, r[0], nf(r[0]), s, ink, "middle")
        if min(r[1:4]) * (b - a) / 100 <= 26: jj = [j for j in range(3) if r[j + 1] * (b - a) / 100 <= 26]; T(x + p / 2, b + 52, " / ".join(f"{r[j+1]}%" + (" mortgage" if j == 1 else "") for j in jj), FB, 17, muted, "middle")
    T(x0 + 22, b - 22, LAB[0], BB, 38, on(COL[0])); T(x0 + p * 6.05, b - (b - a) * .36, "", BB, 30); T(x1 - 20, a + 48, LAB[2], BB, 34, on(COL[2]), "end"); T(x0 + p * 6, b - (b - a) * .59, LAB[1], BB, fit(LAB[1], BB, 30, p * 1.84), on(COL[1]), "middle")
elif form == "bighouse":    # each country is a house, floors = shares
    key(y0 + 16, x0, x1); a = y0 + 32; nc = 5; pw = CW / 5; ph = (y1 - a) / 2; w = pw * .84; rh = w * .42; bh = ph - rh - 56
    for i, r in enumerate(ROW):
        x = x0 + (i % 5) * pw + (pw - w) / 2; t = a + (i // 5) * ph + 8; y = t + rh + bh; o.append(f'<path d="M{x-7:.1f},{t+rh:.1f} L{x+w/2:.1f},{t:.1f} L{x+w+7:.1f},{t+rh:.1f} z" fill="{ink}"/>')
        T(x + w / 2, t + rh * .84, "", BB, 20)
        for j in range(NC):
            h = bh * r[j + 1] / 100; y -= h; R(x, y, w, h + (.5 if j else 0), COL[j]); (T(x + w / 2, y + h / 2 + min(30, h * .8) * .35, f"{r[j+1]}%", BB, min(30, h * .8), on(COL[j]), "middle") if j < NC - 1 and h > 14 else None)
        T(x + w / 2, t + rh + bh + 32, r[0], BB, 25, ink, "middle")
elif form == "splitwide":   # user 21 Dec: split bars, names above, chart from margin to margin
    g = 84; MX = [max(r[j + 1] for r in ROW) for j in range(3)]; k = (CW - 3 * g + 14) / sum(MX); xs = [x0, x0 + MX[0] * k + g, x0 + (MX[0] + MX[1]) * k + 2 * g]; a = y0 + 34; p = (y1 - a) / N; bh = p * .54
    for j in range(3): T(xs[j], y0 + 18, LAB[j], BB, 25 if j != 1 else 24)
    for i, r in enumerate(ROW):
        y = a + i * p; T(x0, y + p * .30, r[0], nf(r[0]), 24); y += p * .38
        for j in range(3): w = r[j + 1] * k; R(xs[j], y, w, bh, COL[j]); T(xs[j] + w + 8, y + bh / 2 + 9, f"{r[j+1]}%", BB, 26)
elif form == "solidwide":   # one solid bar per country, names above, full width
    if NC > 6:   # two-row key in aligned columns (v3, eight parts)
        cwk = CW / 4; kz = min(fit(l, BB, 22, cwk - 44) for l in LAB)
        for i in range(NC):
            kx = x0 + (i % 4) * cwk; ky = y0 + 16 + (i // 4) * 34; R(kx, ky - 15, 24, 15, COL[i]); T(kx + 34, ky, LAB[i], BB, kz)
        y0 += 34
    else: key(y0 + 16, x0, x1)
    a = y0 + 30; p = (y1 - a) / N; bh = p * .58
    for i, r in enumerate(ROW):
        y = a + i * p; T(x0, y + p * .30, r[0], nf(r[0]), 24); y += p * .38; x = x0
        for j in range(NC):
            w = CW * r[j + 1] / 100; R(x, y, w + (.5 if j < NC - 1 else 0), bh, COL[j])
            if w > 26: z_ = 26 if w > 60 else (19 if w > 36 else 15); T(x + w / 2, y + bh / 2 + z_ * .35, f"{r[j+1]}%", BB, z_, on(COL[j]), "middle")
            x += w
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(x for x in o if x) + "</svg>")
