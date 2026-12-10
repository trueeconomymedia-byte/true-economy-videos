#!/usr/bin/env python3
"""Donut: where the average US household's spending went in 2025 (BLS Consumer Expenditures 2025, released 29 Oct 2026).
  python3 donut_spending_2026-12-10.py SPEC.json OUT.svg
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. Spec keys (all optional): W H B bg ink muted grid cols(10 hex,
largest part first) fonts{title,body,num:[family,weight]} title[lines] tsize title_mode(lines|full) title_align(left|centre) sub show_title
show_sub italic_sub takeaway take_pos(chart|title|none) form(donut|list|bars|treemap|waffle) footer(variant|source|none) logo(full|text|none)
layout(normal|chart first) header(plain|rule|bar) radius dollars(show $ under each label) half(arc marking housing + transport).
Data: BLS Consumer Expenditures 2025 news release (USDL-26-1619) Tables 1 and 2; dollars per consumer unit, shares as published.
Angles and areas are drawn from the DOLLARS (share = dollars / $81,905); labels print the published one-decimal shares."""
import sys, os, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import te_logo, te_footer
from PIL import ImageFont
TOTAL = 81905
# name, dollars, published share (Table 2); "Other" = personal care 986 + alcohol 630 + tobacco 365 + reading 114 + miscellaneous 1,335
P = [("Housing", 27790, 33.9), ("Transport", 13492, 16.5), ("Food", 10633, 13.0), ("Insurance, pensions", 10175, 12.4),
     ("Healthcare", 6470, 7.9), ("Entertainment", 4084, 5.0), ("Gifts and donations", 2237, 2.7), ("Clothing", 2010, 2.5),
     ("Education", 1583, 1.9), ("Everything else", 986 + 630 + 365 + 114 + 1335, 4.2)]
assert sum(d for _, d, _ in P) == TOTAL - 1          # published total $81,905 vs $81,904 by addition (rounding in the release)
assert abs(sum(s for _, _, s in P) - 100) < 0.11
for n, d, s in P: assert abs(d / TOTAL * 100 - s) < 0.06, (n, d / TOTAL * 100, s)
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#CFC8B8",
     "cols": ["#3670D0", "#22387F", "#E58A2E", "#249972", "#A8479B", "#F0C33A", "#B2DCCE", "#B3CDEC", "#EDC1E4", "#A3978A"],
     "fonts": {"title": ["DM Serif Display", 400], "body": ["Lora", 500], "num": ["Lora", 700]},
     "title": ["Half of what US households spend", "goes on housing and transport"], "tsize": 58, "title_mode": "lines", "title_align": "left",
     "sub": "Average yearly spending per US household, 2025 · total $81,905", "show_title": True, "show_sub": True, "italic_sub": True,
     "takeaway": "Housing alone takes about 34 cents of every dollar spent.", "take_pos": "chart", "form": "donut",
     "footer": "divider", "logo": "full", "layout": "normal", "header": "plain", "accent": "#D94437",
     "src": "Source: US Bureau of Labor Statistics, Consumer Expenditures 2025", "logo_h": 43, "radius": 0, "dollars": True, "half": False}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]): S.update(json.load(open(sys.argv[1])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]; C = S["cols"]
FT, FB, FN = S["fonts"]["title"], S["fonts"]["body"], S["fonts"]["num"]
_fc = {}
def tw(s, fam, wt, size, italic=False):
    k = (fam, wt, italic)
    if k not in _fc:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={200 if wt >= 600 else 80}" + (":slant=100" if italic else "")], capture_output=True, text=True).stdout
        f = ImageFont.truetype(p, 200)
        try: f.set_variation_by_axes([wt])
        except Exception: pass
        _fc[k] = f
    return _fc[k].getlength(s) * size / 200
def lum(h): r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)); return 0.2126 * r + 0.7152 * g + 0.0722 * b
def on(h): return "#FFFFFF" if lum(h) < 0.45 else INK
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, size, f=None, fill=None, anchor="start", italic=False):
    f = f or FB
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-size="{size:.1f}" font-weight="{f[1]}" fill="{fill or INK}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + f'>{esc(s)}</text>')
def R(x, y, w, h, fill, rx=0): out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"' + (f' rx="{rx}"' if rx else '') + '/>')
def LN(x1, y1, x2, y2, col=None, w=1.6, dash=None):
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col or INK}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
L, Rr = B, W - B
def money(d): return f"${d:,}"
def pct(s): return f"{s:.1f}%"

def draw_footer(bottom):
    lh = S["logo_h"]; src = S["src"]
    if S["footer"] == "none": return bottom
    if S["footer"] == "source":
        T(L, bottom - 4, src, 15, FB, MUT, italic=S["italic_sub"]); return bottom - 30
    if S["logo"] == "full":
        bottom -= S.get("foot_lift", 0)
        svg, top = te_footer.footer(S["footer"], L, Rr, bottom, src, h=lh, size=15, ink=INK, muted=MUT, font=FB[0], italic=S["italic_sub"], bleed_right=W)
        g = S.get("rule_gap", 0)
        if g and S["footer"] == "rule_above":      # user 10 Dec: more space between the rule and the logo below it
            import re
            svg = re.sub(r'(<rect x="[^"]+" y=")([0-9.]+)', lambda m: m.group(1) + f"{float(m.group(2)) - g:.1f}", svg, count=1); top -= g
        out.append(svg); return top
    if S["logo"] == "text":
        hh = lh * 1.2; top = bottom - hh; ry = top - 10
        R(L, ry, Rr - L, 2.4, INK); out.append(te_logo.logo(Rr, top - 0.07 * hh, hh, mark=False))
        T(L, bottom - 6, src, 14.5, FB, MUT, italic=S["italic_sub"]); return ry
    ry = bottom - 34; R(L, ry, Rr - L, 2.4, INK); T(L, bottom - 6, src, 15, FB, MUT, italic=S["italic_sub"]); return ry

def title_block(y, measure=False):
    global out
    keep = out
    if measure: out = []
    aw = Rr - L; al = S["title_align"]; ax = L if al == "left" else W / 2; anc = "start" if al == "left" else "middle"
    if S["header"] == "rule": R(L, y, aw, 3, S["accent"]); y += 26
    elif S["header"] == "bar": R(L, y, 72, 9, S["accent"]); y += 32
    if S["show_title"]:
        lines = [" ".join(S["title"])] if S["title_mode"] == "full" else S["title"]; ts = S["tsize"] if S["title_mode"] != "full" else 96
        while max(tw(t, FT[0], FT[1], ts) for t in lines) > aw: ts -= 1
        y += ts * 0.80
        for t in lines: T(ax, y, t, ts, FT, INK, anc); y += ts * 1.13
        y -= ts * 1.13; y += ts * 0.24
    if S["show_sub"]:
        ss = 24
        while tw(S["sub"], FB[0], FB[1], ss, S["italic_sub"]) > aw: ss -= 0.5
        y += ss + 12; T(ax, y, S["sub"], ss, FB, MUT, anc, italic=S["italic_sub"]); y += 8
    if S["take_pos"] == "title" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > aw: s2 -= 0.5
        y += s2 + 16; T(ax, y, S["takeaway"], s2, FN, INK, anc); y += 8
    if measure: out = keep
    return y

def arc_path(cx, cy, r0, r1, a0, a1):
    """ring segment between angles a0..a1 (degrees clockwise from 12 o'clock)"""
    def pt(r, a): t = math.radians(a); return cx + r * math.sin(t), cy - r * math.cos(t)
    big = 1 if a1 - a0 > 180 else 0
    x0, y0 = pt(r1, a0); x1, y1 = pt(r1, a1); x2, y2 = pt(r0, a1); x3, y3 = pt(r0, a0)
    if r0 <= 0: return f"M{cx:.2f},{cy:.2f} L{x0:.2f},{y0:.2f} A{r1},{r1} 0 {big} 1 {x1:.2f},{y1:.2f} Z"
    return f"M{x0:.2f},{y0:.2f} A{r1},{r1} 0 {big} 1 {x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} A{r0},{r0} 0 {big} 0 {x3:.2f},{y3:.2f} Z"

def spread(items, lo, hi, gap):
    """items: list of [y, ...] sorted by y; push apart so consecutive y differ by >= gap, inside lo..hi"""
    for i in range(1, len(items)):
        if items[i][0] < items[i - 1][0] + gap: items[i][0] = items[i - 1][0] + gap
    if items and items[-1][0] > hi:
        items[-1][0] = hi
        for i in range(len(items) - 2, -1, -1):
            if items[i][0] > items[i + 1][0] - gap: items[i][0] = items[i + 1][0] - gap
    if items and items[0][0] < lo:
        items[0][0] = lo
        for i in range(1, len(items)):
            if items[i][0] < items[i - 1][0] + gap: items[i][0] = items[i - 1][0] + gap
    return items

def centre_text(cx, cy, r0):
    s = min(76, r0 * 0.62)
    while tw("$81,905", FN[0], FN[1], s) > r0 * 1.62: s -= 1
    T(cx, cy + s * 0.18, "$81,905", s, FN, INK, "middle")
    T(cx, cy + s * 0.18 + 34, "spent per household", 21, FB, MUT, "middle", italic=S["italic_sub"])

def chart_donut(y0, y1):
    """ring, largest part first clockwise from 12 o'clock; labels outside with leader lines: share, name, dollars (three short lines)"""
    WL = S.get("label_w", 196); lab_h = 74 if S["dollars"] else 54
    R1 = min((y1 - y0) / 2 - 10, (Rr - L) / 2 - 70 - WL); R0 = R1 * S.get("ring", 0.60); cx, cy = W / 2, (y0 + y1) / 2
    a = S.get("rot", 133.6); segs = []     # start angle chosen so the six small parts sit together at 3 o'clock (labels in order, no crossing)
    for (n, d, s), col in zip(P, C):
        a1 = a + d / (TOTAL - 1) * 360; segs.append((n, d, s, col, a, a1)); a = a1
    for n, d, s, col, a0, a1 in segs:
        out.append(f'<path d="{arc_path(cx, cy, R0, R1, a0, a1)}" fill="{col}" stroke="{BG}" stroke-width="2.5" stroke-linejoin="round"/>')
    centre_text(cx, cy, R0)
    right, left = [], []
    for n, d, s, col, a0, a1 in segs:
        m = ((a0 + a1) / 2) % 360; t = math.radians(m); ex, ey = cx + (R1 + 6) * math.sin(t), cy - (R1 + 6) * math.cos(t)
        (right if m < 180 else left).append([cy - (R1 + 30) * math.cos(t) - lab_h / 2 + 22, n, d, s, col, ex, ey, m])
    right.sort(key=lambda r: r[0]); left.sort(key=lambda r: r[0])
    spread(right, y0 + 26, y1 - lab_h + 26, lab_h); spread(left, y0 + 26, y1 - lab_h + 26, lab_h)
    for side, items in ((1, right), (-1, left)):
        for ly, n, d, s, col, ex, ey, m in items:
            lx = cx + side * (R1 + 44); tx = lx + side * 10; anc = "start" if side > 0 else "end"; mid = ly + 4
            out.append(f'<polyline points="{ex:.1f},{ey:.1f} {lx - side * 12:.1f},{mid:.1f} {lx:.1f},{mid:.1f}" fill="none" stroke="{MUT}" stroke-width="1.4"/>')
            big = 28 if s >= 5 else 24
            T(tx, ly + 12, pct(s), big, FN, INK, anc); T(tx, ly + 36, n, 19.5, FN, INK, anc)
            if S["dollars"]: T(tx, ly + 58, money(d) + " a year", 16.5, FB, MUT, anc, italic=S["italic_sub"])
    return cx, cy, R1

def chart_list(y0, y1):
    """donut on the left (no labels on it), ranked list on the right: colour square, name, share, dollars"""
    R1 = min((y1 - y0) / 2 - 8, (Rr - L) * 0.205); R0 = R1 * S.get("ring", 0.60); cx, cy = L + R1 + 4, (y0 + y1) / 2
    a = 0.0
    for (n, d, s), col in zip(P, C):
        a1 = a + d / (TOTAL - 1) * 360
        out.append(f'<path d="{arc_path(cx, cy, R0, R1, a, a1)}" fill="{col}" stroke="{BG}" stroke-width="2.5" stroke-linejoin="round"/>'); a = a1
    centre_text(cx, cy, R0)
    x0 = cx + R1 + 44; x1 = Rr; rows = len(P); pitch = min(66, (y1 - y0) / rows); ytop = cy - pitch * rows / 2
    fs = min(24, pitch * 0.42)
    while tw("Gifts and donations", FN[0], FN[1], fs) + fs * 0.9 + 12 + tw("33.9%", FN[0], FN[1], fs) + tw("$27,790", FB[0], FB[1], fs - 3) + 44 > x1 - x0: fs -= 0.5
    wd = tw("$27,790", FB[0], FB[1], fs - 3) + 18
    for i, ((n, d, s), col) in enumerate(zip(P, C)):
        y = ytop + i * pitch + pitch * 0.62
        R(x0, y - fs * 0.8, fs * 0.9, fs * 0.9, col, S["radius"] and 3)
        T(x0 + fs * 0.9 + 12, y, n, fs, FN, INK)
        T(x1 - wd, y, pct(s), fs, FN, INK, "end"); T(x1, y, money(d), fs - 3, FB, MUT, "end", italic=S["italic_sub"])
        if i < rows - 1: LN(x0, ytop + (i + 1) * pitch + 4, x1, ytop + (i + 1) * pitch + 4, S["grid"], 1)

def chart_bars(y0, y1):
    """ranked horizontal bars on one scale from zero; share at the bar end, dollars in grey"""
    rows = len(P); pitch = (y1 - y0) / rows; bh = pitch * 0.56; fs = min(22, pitch * 0.36)
    lw = max(tw(n, FN[0], FN[1], fs) for n, _, _ in P) + 16; x0 = L + lw; x1 = Rr - 170; k = (x1 - x0) / P[0][1]
    for i, ((n, d, s), col) in enumerate(zip(P, C)):
        y = y0 + i * pitch + (pitch - bh) / 2
        T(x0 - 14, y + bh * 0.5 + fs * 0.36, n, fs, FN, INK, "end"); R(x0, y, d * k, bh, col, S["radius"])
        T(x0 + d * k + 10, y + bh * 0.5 + fs * 0.36, pct(s), fs, FN, INK)
        T(x0 + d * k + 18 + tw(pct(s), FN[0], FN[1], fs) * 1.08, y + bh * 0.5 + fs * 0.36, money(d), fs - 3, FB, MUT, italic=S["italic_sub"])
    LN(x0, y0, x0, y1, INK, 2.4)

def squarify(items, x, y, w, h):
    """squarified treemap; items [(value, payload)] sorted desc; returns [(x, y, w, h, payload)], area proportional to value"""
    res = []; items = list(items)
    def worst(row, side):
        s = sum(v for v, _ in row); return max(max(side * side * v / (s * s), (s * s) / (side * side * v)) for v, _ in row)
    tot = sum(v for v, _ in items); scale = w * h / tot; items = [(v * scale, p) for v, p in items]
    while items:
        side = min(w, h); row = [items.pop(0)]
        while items and worst(row + [items[0]], side) <= worst(row, side): row.append(items.pop(0))
        s = sum(v for v, _ in row)
        if w >= h:
            cw = s / h; yy = y
            for v, p in row: res.append((x, yy, cw, v / cw, p)); yy += v / cw
            x += cw; w -= cw
        else:
            rh = s / w; xx = x
            for v, p in row: res.append((xx, y, v / rh, rh, p)); xx += v / rh
            y += rh; h -= rh
    return res

def chart_treemap(y0, y1):
    """area-true squarified treemap; names and shares inside each block, small blocks named in a key line"""
    cells = squarify([(d, (n, d, s, col)) for (n, d, s), col in zip(P, C)], L, y0, Rr - L, y1 - y0 - S.get("key_room", 40))
    tiny = []
    for x, y, w, h, (n, d, s, col) in cells:
        g = 3; R(x + g / 2, y + g / 2, w - g, h - g, col, S["radius"])
        fs = 26 if s > 10 else 20
        lines = [pct(s), n] + ([money(d)] if S["dollars"] and h > 110 else [])
        if w - 24 > max(tw(t, FN[0], FN[1], fs) for t in lines[:2]) and h > fs * 2.6:
            yy = y + 14 + fs
            for j, t in enumerate(lines):
                T(x + 14, yy, t, fs if j == 0 else fs - 4, FN if j < 2 else FB, on(col), italic=(j == 2 and S["italic_sub"])); yy += fs + 2
        else: tiny.append((n, s, col, x, y, w, h))
    x = L; ky = y1 - 8
    for n, s, col, cx, cy, w, h in tiny:
        lab = f"{n} {pct(s)}"; lw = tw(lab, FN[0], FN[1], 17) * 1.1
        if x + 22 + lw > Rr: x = L; ky += 26
        R(x, ky - 15, 16, 16, col); x += 22; T(x, ky, lab, 17, FN, INK); x += lw + 24

def chart_waffle(y0, y1):
    """100 squares, one square = 1% of spending (largest-remainder rounding of the published shares, so the squares add to 100)"""
    raw = [s for _, _, s in P]; base = [int(r) for r in raw]; rem = 100 - sum(base)
    for i in sorted(range(len(raw)), key=lambda i: raw[i] - base[i], reverse=True)[:rem]: base[i] += 1
    assert sum(base) == 100
    side = min(y1 - y0 - 10, (Rr - L) * 0.56); cs = side / 10; x0 = L; yq = y0 + (y1 - y0 - side) / 2; k = 0
    owner = [i for i, n in enumerate(base) for _ in range(n)]
    for j in range(100):
        r, c = divmod(j, 10); R(x0 + c * cs + 2, yq + r * cs + 2, cs - 4, cs - 4, C[owner[j]], S["radius"] and 3)
    xl = x0 + side + 44; pitch = side / len(P)
    for i, ((n, d, s), col) in enumerate(zip(P, C)):
        y = yq + i * pitch + pitch * 0.66
        R(xl, y - 17, 19, 19, col, S["radius"] and 3); T(xl + 30, y, f"{pct(s)}  {n}", 21, FN, INK)
    T(L, yq + side + 30, "One square = 1% of spending (rounded)", 16.5, FB, MUT, italic=S["italic_sub"])

CH = {"donut": chart_donut, "list": chart_list, "bars": chart_bars, "treemap": chart_treemap, "waffle": chart_waffle}

if S["layout"] == "chart first":
    lg = S["logo"]; S["footer"] = "source"
    if lg == "full": out.append(te_logo.lockup(Rr, B - 8, S["logo_h"]))
    elif lg == "text": out.append(te_logo.logo(Rr, B - 10, S["logo_h"] * 1.2, mark=False))
ftop = draw_footer(H - B)
if S["layout"] == "chart first":
    S["take_pos"] = "none"; hb = title_block(0, measure=True); ty = ftop - 40 - hb; title_block(ty); ca, cb = B + (40 if S["logo"] != "none" else 0), ty - 44
else:
    y = title_block(B if S["show_title"] or S["show_sub"] else B - 20); bottom = ftop - 24
    if S["take_pos"] == "chart" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > Rr - L: s2 -= 0.5
        T(L, bottom, S["takeaway"], s2, FN); bottom -= s2 + 26
    ca, cb = y + 22, bottom
CH[S["form"]](ca, cb)
out.append("</svg>"); open(sys.argv[2], "w").write("\n".join(out))
k = [d / (TOTAL - 1) * 360 for _, d, _ in P]
print("ok", sys.argv[2], "| parts", len(P), "| angle/dollar k:", sorted(set(round(a / d * 1e6, 3) for a, (_, d, _) in zip(k, P))), "| sum of angles", round(sum(k), 6))
