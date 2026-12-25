#!/usr/bin/env python3
"""Highlighted spread: S&P 500 total return (dividends included) in every year 1928-2025, Damodaran (NYU Stern) histretSP.xls, Jan 2026
(fetched 10 Dec 2026 via data/requests/spread-2026-12-10.json; checked against slickcharts.com/sp500/returns 25 Dec 2026: every year has the
same sign, 26 falls in both, 14 of them under 10%, the same six falls of 20%+).
  python3 spread_sp500_2026-12-25.py SPEC.json OUT.svg
Spec keys (all optional): W H B bg ink muted grid c_story c_rest fonts{title,body,num:[family,weight]} title[lines] tsize title_mode(lines|full)
title_align(left|centre) sub show_title show_sub italic_sub takeaway take_pos(chart|title|none) form(blocks|cols|timeline|sorted|decades|hbars|split)
footer(variant|source|none) logo(full|text|none) layout(normal|chart first) headbar(shape|none) counts annot key radius labels(years on blocks).
Bands are 5 points wide: lo <= return < lo + 5 (return in % to two decimals as published)."""
import sys, os, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import te_logo, te_footer, te_headbar
from PIL import ImageFont
Y = [tuple(x) for x in json.load(open(os.path.join(HERE, "spread_2026-12-25", "data.json")))["years"]]
assert len(Y) == 98 and Y[0][0] == 1928 and Y[-1][0] == 2025
LO = -45; NB = 20
def bi(v): return int(math.floor(v / 5)) - LO // 5
BANDS = [[] for _ in range(NB)]
for y, v in Y: BANDS[bi(v)].append((y, v))
CNT = [len(b) for b in BANDS]; MAXC = max(CNT); DOWN = [(y, v) for y, v in Y if v < 0]; BIG = [y for y, v in Y if v <= -20]
assert sum(CNT) == 98 and len(DOWN) == 26 and sum(1 for y, v in DOWN if v > -10) == 14 and BIG == [1930, 1931, 1937, 1974, 2002, 2008] and MAXC == 13
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#D5CDBD",
     "c_story": "#D94437", "c_rest": "#D9CFBF", "fonts": {"title": ["DM Serif Display", 400], "body": ["Lora", 500], "num": ["Lora", 700]},
     "title": ["US stocks have fallen in only", "26 of the last 98 years"], "tsize": 64, "title_mode": "lines", "title_align": "left",
     "sub": "S&P 500 return in each year from 1928 to 2025, dividends included", "show_title": True, "show_sub": True, "italic_sub": True,
     "takeaway": "Most falls were small: 14 of the 26 were less than 10%.", "take_pos": "chart", "form": "blocks", "footer": "logo_underline_bleed",
     "logo": "full", "layout": "normal", "headbar": "top_thin", "src": "Source: Aswath Damodaran, NYU Stern, S&P 500 total returns 1928-2025 (January 2026)",
     "logo_h": 43, "counts": False, "annot": True, "key": True, "radius": 0, "labels": True, "num_ink": None}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]): S.update(json.load(open(sys.argv[1])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]; CS, CR = S["c_story"], S["c_rest"]
FT, FB, FN = S["fonts"]["title"], S["fonts"]["body"], S["fonts"]["num"]
_fc = {}
def tw(s, fam, wt, size, italic=False):
    k = (fam, wt, italic)
    if k not in _fc:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={200 if wt >= 600 else 80}" + (":slant=100" if italic else "")], capture_output=True, text=True).stdout
        f = ImageFont.truetype(p, 200)
        try:
            ax = f.get_variation_axes()
            f.set_variation_by_axes([max(a["minimum"], min(a["maximum"], wt)) if "eight" in str(a.get("name", "")) else a["default"] for a in ax])
        except Exception: pass
        _fc[k] = f
    return _fc[k].getlength(s) * size / 200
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
def lum(h): h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4)); return 0.299 * r + 0.587 * g + 0.114 * b
def on(col): return "#FFFFFF" if lum(col) < 150 else INK
def pct(v): return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):.0f}%"

def draw_footer(bottom):
    lh = S["logo_h"]; src = S["src"]
    if S["footer"] == "none": return bottom
    if S["footer"] == "source":
        T(L, bottom - 4, src, 15, FB, MUT, italic=S["italic_sub"]); return bottom - 30
    if S["logo"] == "full":
        svg, top = te_footer.footer(S["footer"], L, Rr, bottom, src, h=lh, size=15, ink=INK, muted=MUT, font=FB[0], italic=S["italic_sub"], bleed_right=W)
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
    hb = S["headbar"]
    if S["show_title"] and hb and hb != "none" and te_headbar.SHAPES[hb]["kind"] == "top" and al == "left":
        sp = te_headbar.spec(hb, W); out.append(te_headbar.svg(hb, L, y, card_w=W, ink=INK)); y += sp["t"] + sp["gap"]
    if S["show_title"]:
        lines = [" ".join(S["title"])] if S["title_mode"] == "full" else S["title"]; ts = S["tsize"] if S["title_mode"] != "full" else 80
        while max(tw(t, FT[0], FT[1], ts) for t in lines) > aw: ts -= 1
        y += ts * 0.74
        for t in lines: T(ax, y, t, ts, FT, INK, anc); y += ts * 1.12
        y -= ts * 1.12; y += ts * 0.24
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

def key(x, y, size=20, extra="one block = one year"):
    items = ((CS, "A year stocks fell (26)"), (CR, "A year stocks rose (72)")); wid = lambda t, z: tw(t, FN[0], FN[1], z) * 1.04
    while sum(size * 0.82 + 8 + wid(l, size) + 28 for _, l in items) + (tw(extra, FB[0], FB[1], size - 2) if extra else 0) > Rr - L: size -= 0.5
    for col, lab in items:
        R(x, y - size * 0.78, size * 0.82, size * 0.82, col, S["radius"] and 3); x += size * 0.82 + 8
        T(x, y, lab, size, FN); x += wid(lab, size) + 28
    if extra: T(x, y, extra, size - 2, FB, MUT, italic=S["italic_sub"])
    return y + 10

def axis_x(x0, bw, base, step=20):
    X = lambda r: x0 + (r - LO) / 5 * bw
    R(x0, base, NB * bw, 2.6, INK)
    for r in range(-40, 60, step):
        LN(X(r), base, X(r), base + 9, INK, 2); T(X(r), base + 34, "0%" if r == 0 else pct(r), 21, FN, INK, "middle")
    T(x0 + NB * bw / 2, base + 60, "Return in the year · each column is 5 percentage points wide", 15.5, FB, MUT, "middle", italic=S["italic_sub"])
    return X

def annot_big(x0, bw, base, pitch, X):
    # bracket over the six falls of 20% or more (bands -45 to -20)
    xa, xb = x0 + 2, X(-20) - 2; hmax = max(CNT[:5]); ty = base - hmax * pitch - 26
    LN(xa, ty, xb, ty, CS, 2.4); LN(xa, ty, xa, ty + 9, CS, 2.4); LN(xb, ty, xb, ty + 9, CS, 2.4)
    T(xa, ty - 66, "Six falls of 20% or more:", 21, FN, CS); T(xa, ty - 40, "1930, 1931, 1937,", 19, FN, CS); T(xa, ty - 16, "1974, 2002 and 2008", 19, FN, CS)

def chart_blocks(y0, y1, solid=False):
    if S["key"]: key(L, y0 + 22, extra=("column height = number of years" if solid else "one block = one year")); y0 += 46
    x0, x1 = L, Rr; base = y1 - 76; top = y0 + 30; bw = (x1 - x0) / NB; gx = max(3.0, bw * 0.10); cw = bw - gx
    pitch = (base - top) / MAXC; gap = 0 if solid else min(3.0, pitch * 0.07)
    lsz = min(cw * 0.33, pitch * 0.42, 15.5)
    for i in range(NB):
        cx = x0 + i * bw + gx / 2; band = sorted(BANDS[i])
        lo = LO + 5 * i; col = CS if lo < 0 else CR
        if solid:
            if band: R(cx, base - len(band) * pitch, cw, len(band) * pitch, col, S["radius"])
        else:
            for k, (yy, v) in enumerate(band):
                R(cx, base - (k + 1) * pitch + gap, cw, pitch - gap, col, S["radius"] and 2)
                if S["labels"]: T(cx + cw / 2, base - k * pitch - pitch / 2 + lsz * 0.36 + gap / 2, str(yy), lsz, FN, on(col), "middle")
        if (S["counts"] or solid) and band: T(cx + cw / 2, base - len(band) * pitch - 8, str(len(band)), 16, FN, MUT, "middle")
    X = axis_x(x0, bw, base)
    LN(X(0), top - 20, X(0), base, INK, 1.6, "3 5")
    if S["annot"]: annot_big(x0, bw, base, pitch, X)

def chart_hbars(y0, y1):
    """side-on: one row per band, best at the top"""
    if S["key"]: key(L, y0 + 22, extra="one block = one year"); y0 += 46
    lw = 132; x0 = L + lw; x1 = Rr - 10; rh = (y1 - y0 - 10) / NB; bh = rh * 0.8; k = (x1 - x0) / MAXC
    for j in range(NB):
        i = NB - 1 - j; y = y0 + j * rh; lo = LO + 5 * i; col = CS if lo < 0 else CR
        lab = f"{pct(lo)} to {pct(lo + 5)}".replace("−5% to 0%", "−5% to 0%")
        T(x0 - 12, y + bh * 0.5 + 6, lab, 15.5, FN, CS if lo < 0 else INK, "end")
        for n, (yy, v) in enumerate(sorted(BANDS[i])):
            R(x0 + n * k + 1, y, k - 2, bh, col, S["radius"] and 2)
            if S["labels"] and k > 40: T(x0 + n * k + k / 2, y + bh * 0.5 + 5, str(yy), min(14, bh * 0.55), FN, on(col), "middle")
    LN(x0, y0 - 4, x0, y1 - 10, INK, 2.4)
    yz = y0 + 11 * rh - (rh - bh) / 2; LN(x0 - lw + 10, yz, x1, yz, INK, 1.4, "3 5")

def chart_timeline(y0, y1):
    """every year in date order, a column up or down from zero"""
    if S["key"]: key(L, y0 + 22, extra=""); y0 += 46
    x0 = L + 58; x1 = Rr; top = y0 + 20; base = y1 - 40; n = len(Y); bw = (x1 - x0) / n
    yz = top + (base - top) * 55 / 100; k = (base - top) / 100
    for g in (-40, -20, 20, 40):
        LN(x0, yz - g * k, x1, yz - g * k, S["grid"], 1.3, "2 7"); T(x0 - 10, yz - g * k + 6, pct(g), 17, FB, MUT, "end")
    T(x0 - 10, yz + 6, "0%", 17, FB, MUT, "end")
    for j, (yy, v) in enumerate(Y):
        h = v * k; R(x0 + j * bw + 0.8, yz - max(h, 0), bw - 1.6, abs(h), CS if v < 0 else CR)
    LN(x0, yz, x1, yz, INK, 2.2)
    for yy in (1930, 1950, 1970, 1990, 2010, 2025):
        j = yy - 1928; T(x0 + j * bw + bw / 2, base + 30, str(yy), 19, FN, INK, "middle")
    if S["annot"]:
        for yy in (1931, 2008):
            j = yy - 1928; v = dict(Y)[yy]; T(x0 + j * bw + bw + 6, yz - v * k + 6, str(yy), 17, FN, CS)

def chart_sorted(y0, y1):
    """all 98 years sorted worst to best, a staircase; the falls are the red left end"""
    if S["key"]: key(L, y0 + 22, extra="one bar = one year"); y0 += 46
    x0 = L + 58; x1 = Rr; top = y0 + 20; base = y1 - 40; srt = sorted(Y, key=lambda t: t[1]); n = len(srt); bw = (x1 - x0) / n
    yz = top + (base - top) * 55 / 100; k = (base - top) / 100
    for g in (-40, -20, 20, 40):
        LN(x0, yz - g * k, x1, yz - g * k, S["grid"], 1.3, "2 7"); T(x0 - 10, yz - g * k + 6, pct(g), 17, FB, MUT, "end")
    T(x0 - 10, yz + 6, "0%", 17, FB, MUT, "end")
    for j, (yy, v) in enumerate(srt):
        h = v * k; R(x0 + j * bw + 0.8, yz - max(h, 0), bw - 1.6, abs(h), CS if v < 0 else CR)
    LN(x0, yz, x1, yz, INK, 2.2)
    xs = x0 + 26 * bw; LN(xs, yz - 30 * k, xs, yz + 46 * k, INK, 1.4, "3 5")
    T(xs - 8, yz + 44 * k, "26 falls", 20, FN, CS, "end"); T(xs + 8, yz - 22 * k, "72 rises", 20, FN, INK)
    if S["annot"]:
        T(x0 + 4, yz + 52 * k, "Worst year: 1931", 16.5, FB, MUT, italic=S["italic_sub"])

def chart_decades(y0, y1):
    """one row per decade, each year a dot placed at its return (strip plot)"""
    if S["key"]: key(L, y0 + 22, extra="one dot = one year"); y0 += 46
    lw = 92; x0 = L + lw; x1 = Rr - 6; decs = list(range(1920, 2030, 10)); rh = (y1 - y0 - 60) / len(decs)
    X = lambda v: x0 + (v - LO) / (100) * (x1 - x0)
    for g in range(-40, 60, 20):
        LN(X(g), y0, X(g), y1 - 56, INK if g == 0 else S["grid"], 1.8 if g == 0 else 1.3, "3 5" if g == 0 else "2 7"); T(X(g), y1 - 26, "0%" if g == 0 else pct(g), 19, FN, INK, "middle")
    r = min(rh * 0.3, 11)
    for d, dec in enumerate(decs):
        yc = y0 + d * rh + rh / 2; T(x0 - 14, yc + 6, f"{dec}s", 18, FN, INK, "end")
        pts = sorted([(v, yy) for yy, v in Y if dec <= yy < dec + 10]); placed = []
        for v, yy in pts:
            x = X(v); off = 0
            for (px, po) in placed:
                if abs(px - x) < 2 * r and po == off: off = -off + (2.1 * r if off <= 0 else 0)
            placed.append((x, off))
            out.append(f'<circle cx="{x:.1f}" cy="{yc + off:.1f}" r="{r:.1f}" fill="{CS if v < 0 else CR}" stroke="{BG}" stroke-width="1.5"/>')

def chart_split(y0, y1):
    """histogram with the rises growing up and the falls hanging down from one baseline"""
    if S["key"]: key(L, y0 + 22, extra="one block = one year"); y0 += 46
    x0, x1 = L, Rr; bw = (x1 - x0) / NB; gx = max(3.0, bw * 0.10); cw = bw - gx
    up = max(CNT[9:]); dn = max(CNT[:9]); LS = 40; pitch = (y1 - y0 - 60 - LS) / (up + dn); mid = y0 + 20 + up * pitch; gap = min(3, pitch * 0.07)
    lsz = min(cw * 0.33, pitch * 0.42, 15.5)
    for i in range(NB):
        cx = x0 + i * bw + gx / 2; lo = LO + 5 * i; col = CS if lo < 0 else CR
        for k, (yy, v) in enumerate(sorted(BANDS[i], reverse=lo < 0)):
            yb = mid - (k + 1) * pitch if lo >= 0 else mid + LS + k * pitch
            R(cx, yb + gap / 2, cw, pitch - gap, col, S["radius"] and 2)
            if S["labels"] and pitch >= 24: T(cx + cw / 2, yb + pitch / 2 + lsz * 0.36, str(yy), lsz, FN, on(col), "middle")
    LN(x0, mid + 2, x1, mid + 2, INK, 2.6)
    X = lambda r: x0 + (r - LO) / 5 * bw
    for r in range(-40, 60, 20): LN(X(r), mid + 2, X(r), mid + 10, INK, 2); T(X(r), mid + 31, "0%" if r == 0 else pct(r), 19, FN, INK, "middle")
    LN(X(0), mid - up * pitch, X(0), mid, INK, 1.4, "3 5")
    T(X(30), y1 - 10, "Rises stack up, falls hang down · 5-point columns", 15.5, FB, MUT, "middle", italic=S["italic_sub"])

CH = {"blocks": chart_blocks, "cols": lambda a, b: chart_blocks(a, b, solid=True), "hbars": chart_hbars, "timeline": chart_timeline,
      "sorted": chart_sorted, "decades": chart_decades, "split": chart_split}

if S["layout"] == "chart first":
    lg = S["logo"]; S["footer"] = "source"
    if lg == "full": out.append(te_logo.lockup(Rr, B - 8, S["logo_h"]))
    elif lg == "text": out.append(te_logo.logo(Rr, B - 10, S["logo_h"] * 1.2, mark=False))
ftop = draw_footer(H - B)
if S["layout"] == "chart first":
    S["take_pos"] = "none"; hb = title_block(0, measure=True); ty = ftop - 40 - hb; title_block(ty); ca, cb = B + (40 if S["logo"] != "none" else -6), ty - 44
else:
    y = title_block(B if S["show_title"] or S["show_sub"] else B - 20); bottom = ftop - 26
    if S["take_pos"] == "chart" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > Rr - L: s2 -= 0.5
        T(L, bottom, S["takeaway"], s2, FN); bottom -= s2 + 22
    ca, cb = y + 16, bottom
CH[S["form"]](ca, cb)
out.append("</svg>"); open(sys.argv[2], "w").write("\n".join(out))
print("ok", sys.argv[2], "| years", len(Y), "| falls", len(DOWN), "| bands", CNT)
