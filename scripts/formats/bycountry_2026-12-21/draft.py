#!/usr/bin/env python3
"""21 Dec 2026 bycountry (who owns their home outright, OECD) - from the 15 Dec builder; parametric builder for A-F, R-Z, J-M. usage: draft.py SPEC.json OUT.svg"""
import sys, json, math, re
src_ = open("/tmp/tev/scripts/formats/biggest_companies_2026-12-14/draft.py").read()
head = re.sub(r"CO = \[.*?\nW, H, B", "W, H, B", src_[:src_.index("R(0, 0, W, H, bg)")], flags=re.S); exec(head)
D = json.load(open("/tmp/tev/playbook/animated/still_data/bycountry-home-outright-2026-12-21.json")); ROW = [(r["name"], *r["values"]) for r in D["rows"]]
for r in ROW: assert sum(r[1:]) == 100
if S.get("no_ea"): ROW = [r for r in ROW if r[0] != "UK"]
R(0, 0, W, H, bg); left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"
COL = [S.get("cash", "#1F2F63"), S.get("card", "#E8B83A"), S.get("phone", "#B5CBE6"), S.get("other", "#A3978A")]; LAB = ["Owned outright", "With a mortgage", "Rented", "Other"]
form, rad = S["form"], S.get("radius", 0); BB = [FN[0], 700]
title = S.get("title", ["Who owns their", "home outright?"]); full = S.get("title_mode") == "full"; it = S.get("italic_sub", False)
sub = S.get("sub", D["subtitle"]); take = S.get("takeaway", D["footer"])
src = D["source"]; logo = S.get("logo", "full"); tl = S.get("logo_top")
if logo == "full" and not tl:
    g, ftop = te_footer.footer(S.get("footer", "rule_above"), left, right, H - B, src, h=44, size=16, ink=ink, muted=muted, font=FB[0], italic=it, bleed_right=W); o.append(g)
else:
    T(left, H - B - 6, src, FB, fit(src, FB, 17, CW - 160, it), muted, it=it); ftop = H - B - 34
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, m=False):
    ax, an = (W / 2, "middle") if ctr else (left, "start"); hd = S.get("header", "plain")
    if hd in ("rule", "bar"):
        if not m: R(left, y, 96 if hd == "rule" else 64, 8, S.get("accent", ink))
        y += 28
    if title:
        ls = [" ".join(title)] if full else title; ts = min(fit(l, FT, S.get("tsize", 84 if full else 60), CW * S.get("tscale", 1)) for l in ls)
        for l in ls:
            y += ts * .9
            if not m: T(ax, y, l, FT, ts, ink, an)
            y += ts * .17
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
    if take: tz = fit(take, BB, 28, CW); T(W / 2 if ctr else left, ftop - 20, take, BB, tz, ink, "middle" if ctr else "start"); y1 = ftop - 20 - tz - 22
x0, x1 = left, right; N = len(ROW); EA = lambda n: n == "UK"
nf = lambda n: BB if EA(n) else FB
def key(y, a, b, idx=(0, 1, 2, 3), size=23, centre=False):
    z = size; w = lambda z: sum(34 + tw(LAB[i], BB, z) for i in idx)
    while w(z) + 24 * (len(idx) - 1) > b - a: z -= .5
    g = min((b - a - w(z)) / max(1, len(idx) - 1), 50); x = a + ((b - a - w(z) - g * (len(idx) - 1)) / 2 if centre else 0)
    for i in idx: R(x, y - 15, 24, 15, COL[i]); T(x + 34, y, LAB[i], BB, z); x += 34 + tw(LAB[i], BB, z) + g
def names_w(z): return 1.07 * max(tw(r[0], nf(r[0]), z) for r in ROW)
if form == "hbars":
    z = S.get("nsize", 25); lx = x0 + names_w(z) + 18; key(y0 + 16, lx, x1); a = y0 + 34; p = (y1 - a) / N; bh = p * S.get("fat", .7)
    for i, r in enumerate(ROW):
        y = a + i * p + (p - bh) / 2; x = lx; T(lx - 16, y + bh / 2 + z * .35, r[0], nf(r[0]), z, ink, "end")
        for j in range(4):
            w = (x1 - lx) * r[j + 1] / 100; R(x, y, w + (.5 if j < 3 else 0), bh, COL[j])
            if j < 3: s = min(25, bh * .56, w * .42); T(x + w / 2, y + bh / 2 + s * .35, f"{r[j+1]}%", BB, s, on(COL[j]), "middle")
            x += w
elif form == "vcols":
    key(y0 + 16, x0, x1, centre=ctr); a = y0 + 38; b = y1 - 34; p = CW / N; w = p * .84
    z = min(fit(r[0], nf(r[0]), 23, p * .97) for r in ROW)
    for i, r in enumerate(ROW):
        x = x0 + i * p + (p - w) / 2; y = b
        for j in range(4):
            h = (b - a) * r[j + 1] / 100; y -= h; R(x, y, w, h + (.5 if j else 0), COL[j])
            if j < 3: s = min(25, h * .75); T(x + w / 2, y + h / 2 + s * .35, f"{r[j+1]}%", BB, s, on(COL[j]), "middle")
        T(x + w / 2, b + 26, r[0], nf(r[0]), z, ink, "middle")
elif form == "waffle":
    key(y0 + 16, x0, x1); nc = S.get("nc", 5); nr = -(-N // nc); a = y0 + 34; gx = 26; pw = (CW - gx * (nc - 1)) / nc; ph = (y1 - a) / nr; vals = S.get("vals")
    s = min(pw, ph - (66 if vals else 44)); q = s / 10
    for i, r in enumerate(ROW):
        px = x0 + (i % nc) * (pw + gx) + (pw - s) / 2; py = a + (i // nc) * ph; seq = [j for j in range(4) for _ in range(r[j + 1])]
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
        for j in range(4): v = r[j + 1]; o.append(f'<circle cx="{cx}" cy="{cy}" r="{ro}" fill="none" stroke="{COL[j]}" stroke-width="{sw}" stroke-dasharray="{ci*v/100} {ci}" transform="rotate({-90 + 3.6 * cum} {cx} {cy})"/>'); cum += v
        T(cx, cy + 5, f"{r[1]}%", BB, rr * .42, ink, "middle"); T(cx, cy + 5 + rr * .23, "outright", FB, rr * .22, muted, "middle")
        T(cx, cy + rr + 26, f"Mortgage {r[2]}%", FB, 20, ink, "middle"); T(cx, cy + rr + 50, f"Rent {r[3]}%", FB, 20, ink, "middle")
elif form == "table":
    z = 27; lx = x0 + names_w(z) + 22; cw = (x1 - lx) / 4; a = y0 + 40; p = (y1 - a) / N
    for j in range(4): T(lx + cw * (j + .5), y0 + 24, LAB[j], BB, fit(LAB[j], BB, 24, cw - 8), ink, "middle")
    for i, r in enumerate(ROW):
        y = a + i * p; T(lx - 18, y + p / 2 + 9, r[0], nf(r[0]), z, ink, "end")
        for j in range(4):
            v = r[j + 1]; c = mix(bg, COL[j], .12 + .88 * v / 92); R(lx + j * cw + 2, y + 2, cw - 4, p - 4, c); T(lx + cw * (j + .5), y + p / 2 + 11, f"{v}%", BB, 31, "#FFFFFF" if lum(c) < 140 else ink, "middle")
elif form == "ticks":
    z = 25; lx = x0 + names_w(z) + 18; key(y0 + 16, lx, x1); a = y0 + 32; p = (y1 - a) / N; q = (x1 - lx) / 100; bh = p * .5
    for i, r in enumerate(ROW):
        y = a + i * p + 30; T(lx - 16, y + bh / 2 + 9, r[0], nf(r[0]), z, ink, "end"); k = 0
        for j in range(4):
            if j < 3:
                 near = j < 2 and tw(f"{r[j+1]}%", BB, 20) + 4 > r[j + 1] * q
                 T(lx + (k + r[j + 1]) * q - 7 if near and k else lx + k * q, y - 6, f"{r[j+1]}%", BB, 20, ink, "end" if near and k else "start")
            for _ in range(r[j + 1]): R(lx + k * q + q * .14, y, q * .72, bh, COL[j]); k += 1
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(x for x in o if x) + "</svg>")
