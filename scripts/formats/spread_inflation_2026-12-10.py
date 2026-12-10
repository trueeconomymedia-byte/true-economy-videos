#!/usr/bin/env python3
"""Highlighted spread: UK CPI inflation in every month, January 1989 to October 2026, sorted by rate, the 2020s in colour (ONS series D7G7).
  python3 spread_inflation_2026-12-10.py SPEC.json OUT.svg
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. Spec keys (all optional): W H B bg ink muted grid c_story c_rest
accent fonts{title,body,num:[family,weight]} title[lines] tsize title_mode(lines|full) title_align(left|centre) sub show_title show_sub
italic_sub takeaway take_pos(chart|title|none) form(blocks|cols|hbars|heat|line|dots) footer(variant) logo(full|text|none) layout(normal|chart first)
header(plain|rule|bar) counts annot target key radius panel(colour behind the chart) heat(colour steps).
Data: spread_2026-12-10/data.json (ONS generator CSV fetched 10 Dec 2026 via data/requests/spread-2026-12-10.json). Bands are half a point
wide: lo <= rate < lo + 0.5, on the published one-decimal rate."""
import sys, os, json, math, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import te_logo, te_footer
from PIL import ImageFont
M = [tuple(x) for x in json.load(open(os.path.join(HERE, "spread_2026-12-10", "data.json")))["months"]]
assert len(M) == 454 and M[0] == (1989, 1, 4.9) and M[-1] == (2026, 10, 3.6)
def bi(v): return int(math.floor(v / 0.5 + 1e-9)) + 1            # band index: 0 = -0.5 to 0.0 ... 23 = 11.0 to 11.5
NB = 24; BANDS = [[] for _ in range(NB)]
for y, m, v in M: BANDS[bi(v)].append((y, m, v))
CNT = [len(b) for b in BANDS]; STO = [sum(1 for y, m, v in b if y >= 2020) for b in BANDS]; MAXC = max(CNT)
assert sum(CNT) == 454 and sum(STO) == 82 and MAXC == 75 and sum(CNT[18:]) == 14 and sum(STO[18:]) == 14 and max(v for y, m, v in M if y < 2020) == 8.4
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#CFC8B8",
     "c_story": "#D94437", "c_rest": "#C4BFB6", "accent": "#F0C33A",
     "fonts": {"title": ["Gloock", 400], "body": ["Lora", 500], "num": ["Lora", 700]},
     "title": ["The UK's 14 highest inflation months", "since 1989 all came in 2022-23"], "tsize": 60, "title_mode": "lines", "title_align": "left",
     "sub": "Every month from January 1989 to October 2026, sorted by its annual inflation rate (CPI)", "show_title": True, "show_sub": True,
     "italic_sub": True, "takeaway": "Before 2020, the highest rate in these records was 8.4%, in 1991.", "take_pos": "chart",
     "form": "blocks", "footer": "rule_above", "logo": "full", "layout": "normal", "header": "plain",
     "src": "Source: ONS, CPI annual rate (series D7G7), January 1989 to October 2026", "logo_h": 43,
     "counts": True, "annot": True, "target": True, "key": True, "radius": 0, "panel": None,
     "heat": ["#B3CDEC", "#E9E3D5", "#F3C9A8", "#E58A2E", "#D94437", "#8E2218"]}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]): S.update(json.load(open(sys.argv[1])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]; CS, CR = S["c_story"], S["c_rest"]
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
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, size, f=None, fill=None, anchor="start", italic=False, halo=False):
    f = f or FB
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-size="{size:.1f}" font-weight="{f[1]}" fill="{fill or INK}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + (f' stroke="{S["panel"] or BG}" stroke-width="6" paint-order="stroke" stroke-linejoin="round"' if halo else '') + f'>{esc(s)}</text>')
def R(x, y, w, h, fill, rx=0): out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"' + (f' rx="{rx}"' if rx else '') + '/>')
def LN(x1, y1, x2, y2, col=None, w=1.6, dash=None):
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col or INK}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
L, Rr = B, W - B
MN = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()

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

def key(x, y, size=20, extra="one block = one month"):
    items = ((CS, "The 2020s (82 months)"), (CR, "1989 to 2019 (372 months)")); wid = lambda t, z: tw(t, FN[0], FN[1], z) * 1.07
    while sum(size * 0.82 + 8 + wid(l, size) + 30 for _, l in items) > Rr - L: size -= 0.5
    for col, lab in items:
        R(x, y - size * 0.78, size * 0.82, size * 0.82, col, S["radius"] and 3); x += size * 0.82 + 8
        T(x, y, lab, size, FN); x += wid(lab, size) + 30
    if extra and x + tw(extra, FB[0], FB[1], size - 2, S["italic_sub"]) * 1.07 <= Rr: T(x, y, extra, size - 2, FB, MUT, italic=S["italic_sub"])
    return y + 10

def chart_hist(y0, y1, blocks=True):
    """vertical histogram: one column per half-point band, months stacked oldest at the bottom, the 2020s on top in the story colour"""
    if S["key"]: key(L, y0 + 22, extra="one block = one month" if blocks else "column height = number of months"); y0 += 44
    x0, x1 = L, Rr; base = y1 - 76; top = y0 + (64 if S["target"] else 26); bw = (x1 - x0) / NB; gx = max(3.0, bw * 0.15); cw = bw - gx
    pitch = (base - top) / MAXC; gap = min(1.7, pitch * 0.2) if blocks else 0
    X = lambda rate: x0 + (rate + 0.5) / 0.5 * bw
    for i in range(NB):
        cx = x0 + i * bw + gx / 2; n, s = CNT[i], STO[i]
        if blocks:
            for k in range(n): R(cx, base - (k + 1) * pitch + gap, cw, pitch - gap, CS if k >= n - s else CR, S["radius"] and 1.5)
        else:
            if n - s: R(cx, base - (n - s) * pitch, cw, (n - s) * pitch, CR)
            if s: R(cx, base - n * pitch, cw, s * pitch, CS)
        if S["counts"]: T(cx + cw / 2, base - n * pitch - 7, str(n), 14.5, FN, MUT, "middle")
    R(x0, base, x1 - x0, 2.6, INK)
    for r in (0, 2, 4, 6, 8, 10):
        LN(X(r), base, X(r), base + 9, INK, 2); T(X(r), base + 34, f"{r}%", 21, FN, INK, "middle")
    T((x0 + x1) / 2, base + 60, "Annual inflation rate · each column is half a percentage point wide", 15.5, FB, MUT, "middle", italic=S["italic_sub"])
    if S["target"]:
        xt = X(2.0); LN(xt, top - 34, xt, base, INK, 1.6, "3 5"); T(xt + 9, top - 22, "Bank of England target: 2%", 17.5, FN, INK)
    if S["annot"]:
        # the tail: every band from 8.5 up is 2022-23 only
        xa, xb = X(8.5) + gx / 2, x1 - gx / 2; ty = base - max(CNT[18:]) * pitch - 34
        LN(xa, ty, xb, ty, CS, 2.4); LN(xa, ty, xa, ty + 9, CS, 2.4); LN(xb, ty, xb, ty + 9, CS, 2.4)
        T(xb, ty - 68, "Every month above 8.4%", 22, FN, CS, "end"); T(xb, ty - 42, "was in 2022 or 2023", 22, FN, CS, "end")
        T(xb, ty - 14, "Peak: 11.1% in October 2022", 16.5, FB, MUT, "end", italic=S["italic_sub"])
        # latest month = the top block of the 3.5 to 4.0 column
        i = bi(3.6); cx = x0 + i * bw + bw / 2; yt = base - CNT[i] * pitch - 26; ly = min(yt - 60, base - (base - top) * 0.36)
        LN(cx, yt, cx, ly + 8, INK, 1.6); T(cx - 6, ly - 22, "Latest: 3.6%", 21, FN, INK); T(cx - 6, ly - 1, "October 2026", 16.5, FB, MUT, italic=S["italic_sub"])

def chart_hbars(y0, y1):
    """horizontal histogram: one row per band, lowest rate at the top; grey = 1989-2019, story colour = the 2020s, count at the end"""
    if S["key"]: key(L, y0 + 22, extra="bar length = number of months"); y0 += 46
    lw = 118; x0 = L + lw; x1 = Rr - 44; rh = (y1 - y0) / NB; bh = rh * 0.74; k = (x1 - x0) / MAXC
    for i in range(NB):
        y = y0 + i * rh; lo = -0.5 + i * 0.5; n, s = CNT[i], STO[i]
        T(x0 - 12, y + bh * 0.5 + 6, f"{lo:.1f} to {lo + 0.5:.1f}%".replace("-0.5 to 0.0%", "below 0%"), 16.5, FN if lo >= 8.5 else FB, CS if lo >= 8.5 else INK, "end")
        if n - s: R(x0, y, (n - s) * k, bh, CR, S["radius"])
        if s: R(x0 + (n - s) * k, y, s * k, bh, CS, S["radius"])
        T(x0 + n * k + 8, y + bh * 0.5 + 6, str(n), 16, FN, MUT)
    LN(x0, y0 - 4, x0, y1 - rh + bh + 4, INK, 2.4)
    if S["target"]:
        yt = y0 + 5 * rh - (rh - bh) / 2; LN(x0 - 6, yt, x1 + 40, yt, INK, 1.5, "3 5"); T(x0 + 10, yt + (rh - bh) / 2 + bh * 0.5 + 5.5, "2% = Bank of England target", 15.5, FN, INK)
    if S["annot"]:
        ya = y0 + 18 * rh; bx = x0 + 9 * k + 44
        LN(bx, ya, bx, y1 - rh + bh, CS, 2.4); LN(bx - 9, ya, bx, ya, CS, 2.4); LN(bx - 9, y1 - rh + bh, bx, y1 - rh + bh, CS, 2.4)
        T(bx + 16, ya + 3 * rh - 16, "Every month above 8.4%", 23, FN, CS); T(bx + 16, ya + 3 * rh + 12, "was in 2022 or 2023", 23, FN, CS)
        T(bx + 16, ya + 3 * rh + 38, "Peak: 11.1% in October 2022", 16.5, FB, MUT, italic=S["italic_sub"])
        i = bi(3.6); y = y0 + i * rh + bh / 2; xx = x0 + CNT[i] * k + 34; LN(xx, y, xx + 60, y, INK, 1.6)
        T(xx + 68, y + 7, "Latest: 3.6%, October 2026", 19, FN, INK)

def heat_col(v):
    c = S["heat"]
    return c[0] if v < 1 else c[1] if v < 3 else c[2] if v < 5 else c[3] if v < 7 else c[4] if v <= 8.4 else c[5]

def chart_heat(y0, y1):
    """calendar grid: one row per year, one cell per month, colour = the rate in six steps; the top step is every month above 8.4%"""
    c = S["heat"]; labs = ["below 1%", "1 to 3%", "3 to 5%", "5 to 7%", "7 to 8.4%", "above 8.4%"]; x = L; ky = y0 + 22
    for col, lab in zip(c, labs):
        R(x, ky - 11.5, 30, 10, col); x += 37; T(x, ky, lab, 16.5, FN); x += tw(lab, FN[0], FN[1], 16.5) * 1.05 + 18   # user 10 Dec: key boxes smaller and wider
    y0 += 44; yrs = list(range(1989, 2027)); lw = 58; x0 = L + lw; x1 = Rr; rh = (y1 - y0 - 26 - (30 if S["annot"] else 0)) / len(yrs); cwd = (x1 - x0) / 12
    for j, mn in enumerate(MN): T(x0 + j * cwd + cwd / 2, y0 + 14, mn, 15, FB, MUT, "middle", italic=S["italic_sub"])
    y0 += 24; D = {(y, m): v for y, m, v in M}
    for r, yr in enumerate(yrs):
        y = y0 + r * rh
        if yr % 5 == 0 or yr in (1989, 2022, 2023, 2026): T(x0 - 10, y + rh * 0.5 + 5.5, str(yr), 15.5, FN, CS if yr in (2022, 2023) else INK, "end")
        for j in range(12):
            v = D.get((yr, j + 1))
            if v is not None: R(x0 + j * cwd + 1, y + 1, cwd - 2, rh - 2, heat_col(v), S["radius"] and 2)
    if S["annot"]:
        r = yrs.index(2022); y = y0 + r * rh
        out.append(f'<rect x="{x0 + 3 * cwd - 1:.1f}" y="{y - 1:.1f}" width="{9 * cwd + 2:.1f}" height="{rh + 2:.1f}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
        out.append(f'<rect x="{x0 - 1:.1f}" y="{y + rh - 1:.1f}" width="{5 * cwd + 2:.1f}" height="{rh + 2:.1f}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
        T(x1, y1 - 2, "Outlined: the only 14 months above 8.4%, April 2022 to May 2023 (peak 11.1%)", 17, FN, INK, "end")

def chart_line(y0, y1):
    """every month in date order: grey line to 2019, story colour for the 2020s, dotted line at the old high of 8.4%"""
    x0 = L + 50; x1 = Rr - 8; top = y0 + 40; base = y1 - 52; n = len(M)
    X = lambda k: x0 + (x1 - x0) * k / (n - 1); Y = lambda v: base - (base - top) * (v + 1) / 13.0
    for g in (0, 2, 4, 6, 8, 10, 12):
        LN(x0, Y(g), x1, Y(g), INK if g == 0 else S["grid"], 2.2 if g == 0 else 1.3, None if g == 0 else "2 7"); T(x0 - 10, Y(g) + 6, f"{g}%", 17, FB, MUT, "end")
    k20 = next(k for k, t in enumerate(M) if t[0] == 2020)
    out.append(f'<polyline points="{" ".join(f"{X(k):.1f},{Y(v):.1f}" for k, (y, m, v) in enumerate(M[:k20 + 1]))}" fill="none" stroke="{CR}" stroke-width="4" stroke-linejoin="round"/>')
    out.append(f'<polyline points="{" ".join(f"{X(k + k20):.1f},{Y(v):.1f}" for k, (y, m, v) in enumerate(M[k20:]))}" fill="none" stroke="{CS}" stroke-width="5" stroke-linejoin="round"/>')
    LN(x0, Y(8.4), x1, Y(8.4), INK, 1.6, "3 5"); T(x0 + 150, Y(8.4) - 10, "Highest before 2020: 8.4% (1991)", 17.5, FN, INK)
    if S["target"]: LN(x0, Y(2), x1, Y(2), MUT, 1.4, "3 5"); T(x0 + 8, Y(2) + 22, "2% target", 16, FN, MUT, halo=True)
    kp = M.index((2022, 10, 11.1)); out.append(f'<circle cx="{X(kp):.1f}" cy="{Y(11.1):.1f}" r="7" fill="{CS}"/>'); T(X(kp) - 14, Y(11.1) + 2, "11.1%, October 2022", 20, FN, CS, "end")
    out.append(f'<circle cx="{X(n - 1):.1f}" cy="{Y(3.6):.1f}" r="7" fill="{CS}"/>'); LN(X(n - 1), Y(3.6) - 10, X(n - 1), Y(6.6) + 6, INK, 1.4)
    T(X(n - 1) + 6, Y(6.6) - 22, "Latest: 3.6%", 19, FN, INK, "end"); T(X(n - 1) + 6, Y(6.6) - 3, "October 2026", 15, FB, MUT, "end", italic=S["italic_sub"])
    if S["annot"]: T(X(kp) - 14, Y(11.1) + 27, "14 months above the old high", 16.5, FB, MUT, "end", italic=S["italic_sub"])
    for yr in (1989, 1995, 2000, 2005, 2010, 2015, 2020, 2026):
        k = next(k for k, t in enumerate(M) if t[0] == yr); T(X(k), base + 30, str(yr), 19, FN, INK, "start" if yr == 1989 else ("end" if yr == 2026 else "middle"))

def chart_dots(y0, y1):
    """dot histogram: one dot per month stacked in its band, the 2020s in the story colour"""
    if S["key"]: key(L, y0 + 22, extra="one dot = one month"); y0 += 44
    x0, x1 = L, Rr; base = y1 - 76; top = y0 + (64 if S["target"] else 26); bw = (x1 - x0) / NB
    # two dots side by side per row so the columns stay compact
    rows = math.ceil(MAXC / 2); pitch = min((base - top) / rows, bw / 2.15); r = pitch * 0.42
    X = lambda rate: x0 + (rate + 0.5) / 0.5 * bw
    for i in range(NB):
        n, s = CNT[i], STO[i]
        for k in range(n):
            cx = x0 + i * bw + bw / 2 + (-pitch / 2 if k % 2 == 0 else pitch / 2); cy = base - (k // 2) * pitch - pitch / 2 - 2
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}" fill="{CS if k >= n - s else CR}"/>')
        if S["counts"]: T(x0 + i * bw + bw / 2, base - math.ceil(n / 2) * pitch - 9, str(n), 14.5, FN, MUT, "middle")
    R(x0, base, x1 - x0, 2.6, INK)
    for rr in (0, 2, 4, 6, 8, 10): LN(X(rr), base, X(rr), base + 9, INK, 2); T(X(rr), base + 34, f"{rr}%", 21, FN, INK, "middle")
    T((x0 + x1) / 2, base + 60, "Annual inflation rate · each column is half a percentage point wide", 15.5, FB, MUT, "middle", italic=S["italic_sub"])
    if S["target"]:
        xt = X(2.0); ty = base - rows * pitch - 40; LN(xt, ty, xt, base, INK, 1.4, "3 5"); T(xt + 9, ty + 4, "Bank of England target: 2%", 17.5, FN, INK)
    if S["annot"]:
        xa, xb = X(8.5) + 4, x1 - 4; ty = base - math.ceil(max(CNT[18:]) / 2) * pitch - 34
        LN(xa, ty, xb, ty, CS, 2.4); LN(xa, ty, xa, ty + 9, CS, 2.4); LN(xb, ty, xb, ty + 9, CS, 2.4)
        T(xb, ty - 68, "Every month above 8.4%", 22, FN, CS, "end"); T(xb, ty - 42, "was in 2022 or 2023", 22, FN, CS, "end")
        T(xb, ty - 14, "Peak: 11.1% in October 2022", 16.5, FB, MUT, "end", italic=S["italic_sub"])

CH = {"blocks": chart_hist, "cols": lambda a, b: chart_hist(a, b, blocks=False), "hbars": chart_hbars, "heat": chart_heat, "line": chart_line, "dots": chart_dots}

if S["layout"] == "chart first":      # chart on top, then one-line headline + subheading + source; logo in the top right corner (feedback 7 Dec 20:30-21:40)
    lg = S["logo"]; S["footer"] = "source"
    if lg == "full": out.append(te_logo.lockup(Rr, B - 8, S["logo_h"]))
    elif lg == "text": out.append(te_logo.logo(Rr, B - 10, S["logo_h"] * 1.2, mark=False))
ftop = draw_footer(H - B)
if S["layout"] == "chart first":
    S["take_pos"] = "none"; hb = title_block(0, measure=True); ty = ftop - 40 - hb; title_block(ty); ca, cb = B + (30 if S["logo"] != "none" else -6), ty - 40
else:
    y = title_block(B if S["show_title"] or S["show_sub"] else B - 20); bottom = ftop - 24
    if S["take_pos"] == "chart" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > Rr - L: s2 -= 0.5
        T(L, bottom, S["takeaway"], s2, FN); bottom -= s2 + 22
    ca, cb = y + 16, bottom
if S["panel"]: R(L - 18, ca - 6, Rr - L + 36, cb - ca + 12, S["panel"], 10)
CH[S["form"]](ca, cb)
out.append("</svg>"); open(sys.argv[2], "w").write("\n".join(out))
print("ok", sys.argv[2], "| months", len(M), "| 2020s", sum(STO), "| above 8.4:", sum(CNT[18:]), "all 2020s:", sum(STO[18:]) == sum(CNT[18:]), "| bands", CNT)
