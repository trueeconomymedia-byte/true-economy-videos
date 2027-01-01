#!/usr/bin/env python3
"""1 Jan 2027 trend post: Canada buys more US cars and trucks than seven countries combined (US exports HS 8703+8704, 2025).
draft.py SPEC.json OUT.svg   forms: cols | split | hbars | units | circles ; numbers come from post.json only."""
import sys, json, math, subprocess, html, os
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo, te_headbar
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
PJ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "post.json")))
P = PJ["rows"]; CAN = P[0]; SEV = P[1:]
assert abs(sum(r["v"] for r in SEV) - PJ["seven"]) < 0.01 and CAN["v"] > PJ["seven"]
SEVEN = PJ["seven"]; DIFF = CAN["v"] - SEVEN
def fmt(v): return f"${v:.1f}bn"
assert fmt(SEVEN) == "$19.7bn" and fmt(CAN["v"]) == "$24.9bn" and 5.0 < DIFF < 5.2
GAPW = "over $5bn"
SHORT = {"United Kingdom": "UK", "South Korea": "South Korea"}
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FBF9F0"), S.get("ink", "#111111"), S.get("muted", "#5A554B"), S.get("grid", "#D5CDBD")
CC = S.get("can", "#D94437")
SC = S.get("sev", ["#E8B83A", "#2E8F6C", "#1F2F63", "#B5CBE6", "#9C4A8C", "#EFA9A3", "#3A6FC4"])
F = S.get("fonts", {"title": ["Gloock", 400], "body": ["Libre Franklin", 400], "num": ["Libre Franklin", 600]})
FT, FB, FN = F["title"], F["body"], F["num"]
def lum(h): r, g, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g + 0.114 * b
def on(c): return "#FFFFFF" if lum(c) < 150 else "#111111"
_fc = {}
def fpath(fam, wt, it=False):
    k = (fam, wt, it)
    if k not in _fc: _fc[k] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(wt, 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
    return _fc[k]
def tw(t, f, size, it=False):
    ft = ImageFont.truetype(fpath(f[0], f[1], it), 200)
    try: ft.set_variation_by_axes([f[1] if a["name"] in (b"Weight", "Weight") else a["default"] for a in ft.get_variation_axes()])
    except Exception: pass
    return ft.getlength(t) * size / 200
def fit(t, f, size, maxw, it=False): return min(size, size * 0.98 * maxw / max(tw(t, f, size, it), 1))
o = []
def T(x, y, t, f, size, fill=None, anchor="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{size:.1f}" fill="{fill or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, fill, r=0): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" fill="{fill}" rx="{r}"/>')
def L(x1, y1, x2, y2, col, sw=2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}" stroke-linecap="round"' if dash else "") + "/>")
def C(x, y, r, fill): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"/>')
R(0, 0, W, H, bg)
left, right = B, W - B; form = S["form"]; rad = S.get("radius", 0); chart_first = S.get("layout") == "chart first"
TWO = PJ["twoway"]; BUY = TWO["buys"]; SELL = TWO["sells"]; TB, TS = sum(BUY.values()), sum(SELL.values())
assert round(TB) == 42 and round(TS) == 39 and sum(round(v) for v in BUY.values()) == 42 and sum(round(v) for v in SELL.values()) == 39 and round(TB - TS) == 3
V2 = S.get("form", "").startswith("two")
title = S.get("title", ["The US buys $42bn of cars and parts", "from Canada, and sells $39bn back"] if V2 else ["Canada buys more US cars and trucks", "than seven countries combined"])
sub = S.get("sub", "US trade with Canada in cars, trucks and parts, 2025, US dollars" if V2 else "US exports of cars and trucks by destination, 2025, US dollars")
take = S.get("take", "The trade almost balances: a gap of about $3bn" if V2 else f"Canada alone buys {GAPW} more than the seven together"); take_on = S.get("take_on", True)
src = S.get("source", "Source: US Census Bureau trade data via UN Comtrade (HS 8703, 8704, 8708), 2025" if V2 else "Source: US Census Bureau trade data via UN Comtrade (HS 8703 and 8704), 2025")
logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); it_sub = S.get("italic_sub", False)
if logo == "full":
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 46), size=16, ink=ink, muted=muted, font=FB[0], bleed_right=W); o.append(svg_)
else:
    T(left, H - B - 4, src, FB, fit(src, FB, 17, right - left - (170 if logo == "text" else 0)), muted); ftop = H - B - 30
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, draw=True):
    ctr = S.get("align") == "centre"; bar = S.get("bar"); lx = left; avail = right - left
    if bar and bar.startswith("left"): s = te_headbar.SHAPES[bar]; lx = left + s["t"] + s["gap"]; avail = right - lx
    ts = min([S.get("tsize", 60)] + [fit(l, FT, 200, avail) for l in title])
    if bar and bar.startswith("top"):
        if draw: o.append(te_headbar.svg(bar, left, y, ink=ink))
        y += te_headbar.SHAPES[bar]["t"] + 26
    cap = 0.72 * ts
    for i, l in enumerate(title):
        yb = y + cap + i * ts * 1.16
        if draw: T(W / 2 if ctr else lx, yb, l, FT, ts, ink, "middle" if ctr else "start")
    if bar and bar.startswith("left") and draw: o.append(te_headbar.svg(bar, left, y, yb + ts * 0.04, ink=ink))
    y = yb + ts * 0.2
    if sub:
        z = fit(sub, FB, S.get("sub_size", 26), avail, it_sub); y += 18 + z * 0.8
        if draw: T(W / 2 if ctr else lx, y, sub, FB, z, muted, "middle" if ctr else "start", it_sub)
        y += 8
    return y
if S.get("nohead"):
    y0 = B + 10; y1 = ftop - 30
    if sub: T(left, B + 22, sub, FB, fit(sub, FB, 26, right - left), muted); y0 = B + 60
elif chart_first: bh = block(0, False); ty = ftop - 40 - bh; block(ty); y0, y1, take_on = B + 10, ty - 60, False
else: y0 = block(B) + 40; y1 = ftop - 30
if take_on:
    z = fit(take, FN, 26, right - left); T(left, ftop - 26, take, FN, z, ink); y1 = ftop - 26 - z - 34
x0, x1 = left, right; vs = S.get("val_size", 30); ns = S.get("name_size", 24)

def stack_labels(items, xl, size, maxw, minpitch):
    """items: (centre_y, text_name, text_val, colour). Spread labels to at least minpitch apart, keep order; leaders when moved."""
    ys = [c for c, *_ in items]; n = len(ys); pos = ys[:]
    for _ in range(200):
        moved = False
        for i in range(1, n):
            if pos[i - 1] - pos[i] < minpitch:   # items listed bottom-up: y decreasing
                d = (minpitch - (pos[i - 1] - pos[i])) / 2; pos[i - 1] += d; pos[i] -= d; moved = True
        if not moved: break
    for (c, nm, val, col), p in zip(items, pos):
        if abs(p - c) > 3: L(xl - 30, c, xl - 8, p - size * 0.32, muted, 1.5)
        T(xl, p + size * 0.35, nm, FN, size, ink); T(xl + tw(nm, FN, size) + 10, p + size * 0.35, val, FB, size, muted)

if form == "cols":
    base = y1 - ns * 1.9; top = y0 + vs + 20; Y = lambda v: base - (base - top) * v / CAN["v"]
    bw = S.get("bw", 250); gap = S.get("gap", 70); cx1 = x0 + bw / 2 + S.get("indent", 10); cx2 = cx1 + bw + gap
    R(cx1 - bw / 2, Y(CAN["v"]), bw, base - Y(CAN["v"]), CC, rad)
    T(cx1, Y(CAN["v"]) - 14, fmt(CAN["v"]), FN, vs * 1.15, ink, "middle")
    T(cx1, base + ns * 1.35, "Canada", FN, ns, ink, "middle")
    yb = base; items = []
    for r, col in zip(SEV, SC):
        h = base - Y(r["v"]); R(cx2 - bw / 2, yb - h, bw, h, col, 0); items.append((yb - h / 2, SHORT.get(r["name"], r["name"]), fmt(r["v"]), col)); yb -= h
    if S.get("seams", True):
        yb = base
        for r in SEV[:-1]: yb -= base - Y(r["v"]); L(cx2 - bw / 2, yb, cx2 + bw / 2, yb, bg, 2)
    T(cx2, Y(SEVEN) - 14, fmt(SEVEN), FN, vs * 1.15, ink, "middle")
    T(cx2, base + ns * 1.35, "Seven countries", FN, fit("Seven countries", FN, ns, bw + gap - 10), ink, "middle")
    T(cx2, base + ns * 2.55, "combined", FB, ns * 0.9, muted, "middle")
    if S.get("ref", True):
        L(cx1 + bw / 2 + 6, Y(CAN["v"]), cx2 + bw / 2, Y(CAN["v"]), muted, 2, "1 8")
        T(cx2, (Y(CAN["v"]) + Y(SEVEN) - vs * 1.15 - 14) / 2 + 8, f"{GAPW} less", FB, 22, muted, "middle")
    stack_labels(items, cx2 + bw / 2 + 38, S.get("lab_size", 24), x1 - cx2 - bw / 2 - 40, S.get("lab_pitch", 34))
    R(x0, base - 1.5, cx2 + bw / 2 - x0 + 10, 3, ink)
elif form == "split":
    lw = S.get("lw", 0); bh = S.get("bh", 110); mw = x1 - x0 - lw; X = lambda v: x0 + lw + mw * v / CAN["v"]
    yy = y0 + 20
    T(x0, yy + 30, "Canada", FN, 32, ink); T(x0 + tw("Canada", FN, 32) + 14, yy + 30, fmt(CAN["v"]), FB, 32, muted); yy += 50
    R(X(0), yy, X(CAN["v"]) - X(0), bh, CC, rad); ycan = yy; yy += bh + 60
    T(x0, yy + 30, "Seven countries combined", FN, 32, ink); T(x0 + tw("Seven countries combined", FN, 32) + 14, yy + 30, fmt(SEVEN), FB, 32, muted); yy += 50
    xs = X(0); segs = []
    for r, col in zip(SEV, SC): w = X(r["v"]) - X(0); R(xs, yy, w, bh, col, 0); segs.append((xs, w)); xs += w
    L(X(CAN["v"]), ycan, X(CAN["v"]), yy + bh, muted, 2, "1 8"); T(X(CAN["v"]) - 8, yy + bh / 2 + 8, f"{GAPW} short", FB, 22, muted, "end") if X(CAN["v"]) - xs > 150 else None
    yy += bh + 50; cols_ = 2 if S.get("key_cols", 2) == 2 else 1; kw = (x1 - x0) / cols_; kp = S.get("key_pitch", 46)
    rows_ = math.ceil(len(SEV) / cols_)
    for i, (r, col) in enumerate(zip(SEV, SC)):
        cx_ = x0 + (i // rows_) * kw; cy_ = yy + (i % rows_) * kp
        R(cx_, cy_, 26, 26, col, 3); nm = SHORT.get(r["name"], r["name"]); T(cx_ + 40, cy_ + 22, nm, FN, 25, ink); T(cx_ + 40 + tw(nm, FN, 25) + 10, cy_ + 22, fmt(r["v"]), FB, 25, muted)
elif form == "hbars":
    rows = [(CAN["name"], CAN["v"], [CC])] + [(r["name"], r["v"], [c]) for r, c in zip(SEV, SC)] + [("All seven together", SEVEN, SC)]
    n = len(rows); pitch = (y1 - y0) / (n + 0.4); lw = S.get("lw", 250); mw = x1 - x0 - lw - tw("$24.9bn", FB, 28) - 16; X = lambda v: x0 + lw + mw * v / CAN["v"]
    for i, (nm, v, cols) in enumerate(rows):
        yt = y0 + i * pitch + (pitch * 0.4 if i == n - 1 else 0); bh_ = pitch * 0.62; cy = yt + pitch / 2
        if i == n - 1: L(x0, yt - pitch * 0.05, x1, yt - pitch * 0.05, grid, 2)
        T(x0, cy + 9, SHORT.get(nm, nm) if nm != "All seven together" else nm, FN if i in (0, n - 1) else FB, fit(nm, FN, 25, lw - 14), ink)
        if len(cols) == 1: R(X(0), cy - bh_ / 2, X(v) - X(0), bh_, cols[0], rad)
        else:
            xs = X(0)
            for r, c in zip(SEV, cols): w = X(r["v"]) - X(0); R(xs, cy - bh_ / 2, w, bh_, c, 0); xs += w
        T(X(v) + 12, cy + 10, fmt(v), FN if i in (0, n - 1) else FB, 28, ink)
    L(X(CAN["v"]), y0 + pitch * 0.2, X(CAN["v"]), y1, muted, 2, "1 8")
    R(X(0) - 1.5, y0 + pitch * 0.15, 3, y1 - y0 - pitch * 0.15, ink)
elif form == "units":                              # 1 square = $0.1bn, counts rounded to the nearest $0.1bn
    per = S.get("per", 10); nc = round(CAN["v"] * 10); ns_ = [round(r["v"] * 10) for r in SEV]; assert nc == 249 and sum(ns_) == 197
    hd = 70; gap = S.get("gap", 80); bwid = (x1 - x0 - gap) / 2; cell = bwid / per
    rows_c = math.ceil(nc / per); kp = 34; krows = 4; avail = y1 - y0 - hd - 10 - krows * kp - 30
    if rows_c * cell > avail: cell = avail / rows_c
    bwid = cell * per; xa = x0 + (x1 - x0 - 2 * bwid - gap) / 2; xb = xa + bwid + gap; yb_ = y0 + hd + rows_c * cell
    T(xa, y0 + 30, "Canada", FN, 30, ink); T(xa, y0 + 60, fmt(CAN["v"]), FB, 26, muted)
    T(xb, y0 + 30, "Seven countries combined", FN, fit("Seven countries combined", FN, 30, bwid + 60), ink); T(xb, y0 + 60, fmt(SEVEN), FB, 26, muted)
    for j in range(nc): R(xa + (j % per) * cell, yb_ - (j // per + 1) * cell, cell * 0.84, cell * 0.84, CC, S.get("cr", 2))
    j = 0
    for k, col in zip(ns_, SC):
        for _ in range(k): R(xb + (j % per) * cell, yb_ - (j // per + 1) * cell, cell * 0.84, cell * 0.84, col, S.get("cr", 2)); j += 1
    ky = yb_ + 46; kw_ = (x1 - x0) / 2
    for i, (r, col) in enumerate(zip(SEV, SC)):
        kx = x0 + (i // krows) * kw_; yy = ky + (i % krows) * kp; R(kx, yy - 20, 20, 20, col, 3); nm = SHORT.get(r["name"], r["name"]); T(kx + 30, yy - 2, nm, FN, 22, ink); T(kx + 30 + tw(nm, FN, 22) + 8, yy - 2, fmt(r["v"]), FB, 22, muted)
    T(x1, ky + 3 * kp - 2, "One square = $0.1bn", FB, 22, muted, "end")
    T(x1, y0 + 30, "One square = $0.1bn", FB, 22, muted, "end") if S.get("unit_note_top", False) else None
elif form == "circles":                            # area = value
    big = [(CAN["name"], CAN["v"], CC), ("Seven countries combined", SEVEN, S.get("sev_one", "#3A6FC4"))]
    rmax = min((x1 - x0 - 60) / 4, (y1 - y0) * 0.24); k = rmax / math.sqrt(CAN["v"])
    cy = y0 + rmax + 20; cxs = [x0 + (x1 - x0) * 0.27, x0 + (x1 - x0) * 0.73]
    for (nm, v, col), cx in zip(big, cxs):
        r = math.sqrt(v) * k; C(cx, cy + rmax - r, r, col); T(cx, cy + rmax - r + 14, fmt(v), FN, 40, on(col), "middle"); T(cx, cy + rmax + 44, nm, FN, fit(nm, FN, 26, (x1 - x0) / 2 - 10), ink, "middle")
    yy = cy + rmax + 100; T(x0, yy, "The seven, same scale", FN, 24, muted); yy += 20; xs = x0; rs = [math.sqrt(r["v"]) * k for r in SEV]; gp = (x1 - x0 - 2 * sum(rs)) / 6
    gp = max(gp, 8); m = max(rs)
    for r_, rr, col in zip(SEV, rs, SC):
        cx = xs + rr; C(cx, yy + m * 2 - rr, rr, col); nm = SHORT.get(r_["name"], r_["name"])
        T(cx, yy + m * 2 + 32, nm, FN, fit(nm, FN, 21, max(2 * rr + gp - 4, 90)), ink, "middle"); T(cx, yy + m * 2 + 58, fmt(r_["v"]), FB, 20, muted, "middle"); xs += 2 * rr + gp
CATC = S.get("cat", {"Cars": "#3A6FC4", "Trucks": "#1F2F63", "Parts": "#E8B83A"})
def wb(v): return f"${round(v)}bn"
if form == "twoway":                               # two stacked horizontal bars on one scale, same colour per category
    rows = [("The US buys from Canada", BUY, TB), ("The US sells to Canada", SELL, TS)]
    bh = S.get("bh", 150); hs = S.get("head_size", 32); mw = x1 - x0; X = lambda v: x0 + mw * v / TB
    gapb = S.get("row_gap", 70); tot_h = 2 * (hs + 22 + bh) + gapb + 46 + 50
    yy = y0 + max(0, (y1 - y0 - tot_h) / 2)
    for nm, parts, tot in rows:
        T(x0, yy + hs, nm, FN, hs, ink); T(x0 + tw(nm, FN, hs) + 14, yy + hs, wb(tot), FB, hs, muted); yy += hs + 22
        xs = X(0)
        for k, v in parts.items():
            w = X(v) - X(0); c = CATC[k]; R(xs, yy, w - 3, bh, c, rad)
            lab1, lab2 = k, wb(v); z = fit(lab1, FN, 26, w - 24)
            if w > 90:
                ls_ = S.get("lab_size", 28); T(xs + 16, yy + 18 + ls_, lab1, FN, fit(lab1, FN, ls_, w - 28), on(c)); T(xs + 16, yy + 18 + ls_ + ls_ * 1.55, lab2, FB, min(ls_ * 1.35, fit(lab2, FB, ls_ * 1.35, w - 28)), on(c))
            xs += w
        yy += bh + gapb
    yb = yy - gapb
    if S.get("ref", True):
        ytop_b = yb - bh; ybot_a = ytop_b - gapb - hs - 22
        L(X(TS), ytop_b - 2, X(TS), ybot_a + 2, muted, 2, "1 8")
        T(X(TS) - 12, ybot_a + 34, "about $3bn less", FB, 22, muted, "end")
    if S.get("note", True):
        nt = S.get("note_text", "The new 35% tariff is on Canadian cars and core parts, charged on their non-US content")
        T(x0, yb + 50, nt, FB, fit(nt, FB, 22, x1 - x0), muted)

open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
print("ok", OUT)
