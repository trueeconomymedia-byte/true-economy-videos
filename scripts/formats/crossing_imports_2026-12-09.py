#!/usr/bin/env python3
"""Crossing waves: where America buys its goods - US goods imports from Mexico, China and Canada, 1985-2025 (US Census Bureau, Census basis).
  python3 crossing_imports_2026-12-09.py SPEC.json OUT.svg
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. Spec keys (all optional): W H B bg ink muted grid
c_mx c_cn c_ca fonts{title,body,num:[family,weight]} title[lines] tsize title_mode(lines|full) title_align(left|centre) sub show_title
show_sub italic_sub takeaway take_pos(chart|title|none) form(area|lines|multiples|cols|step) footer(variant) logo(full|text|none)
layout(normal|chart first) fill(0-1 area opacity) lw(line width) annot(true/false) peak(true/false) axis(left|right|none) grid(true/false)
from_year radius header(plain|rule|bar) accent.
Data: data.json next to this file (Census country.xlsx, IYR / 1000 = $bn), fetched 9 Dec 2026 via data/requests/crossing-2026-12-09.json."""
import sys, os, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import te_logo, te_footer
from PIL import ImageFont

DATA = json.load(open(os.path.join(HERE, "crossing_2026-12-09", "data.json")))
YEARS = list(range(1985, 2026))
V = {c: [DATA[c][str(y)] for y in YEARS] for c in ("Mexico", "China", "Canada")}
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#CFC8B8",
     "c_mx": "#3670D0", "c_cn": "#D94437", "c_ca": "#A3978A", "accent": "#F0C33A",
     "fonts": {"title": ["Liberation Serif", 700], "body": ["Lora", 500], "num": ["Lora", 700]},
     "title": ["Mexico has overtaken China", "as America's biggest supplier"], "tsize": 68, "title_mode": "lines", "title_align": "left",
     "sub": "US goods imports from each country, $ billions a year, 1985-2025", "show_title": True, "show_sub": True, "italic_sub": True,
     "takeaway": "China's 2025 total was 43% below its 2018 peak.", "take_pos": "chart",
     "form": "area", "footer": "logo_underline_bleed", "logo": "full", "layout": "normal", "header": "plain",
     "src": "Source: US Census Bureau, US goods imports by country (Census basis), 1985-2025", "logo_h": 43,
     "fill": 0.16, "lw": 6, "annot": True, "peak": True, "axis": "left", "grid": True, "from_year": 1985, "radius": 0}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]): S.update(json.load(open(sys.argv[1])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]
FT, FB, FN = S["fonts"]["title"], S["fonts"]["body"], S["fonts"]["num"]
COL = {"Mexico": S["c_mx"], "China": S["c_cn"], "Canada": S["c_ca"]}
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
               + (' font-style="italic"' if italic else '') + (f' stroke="{BG}" stroke-width="7" paint-order="stroke" stroke-linejoin="round"' if halo else '') + f'>{esc(s)}</text>')
def R(x, y, w, h, fill, rx=0): out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"' + (f' rx="{rx}"' if rx else '') + '/>')
def bn(v): return f"${v:,.1f}bn" if v < 10 else f"${v:,.0f}bn"
L, Rr = B, W - B

def draw_footer(bottom):
    lh = S["logo_h"]; src = S["src"]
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
    if S["header"] in ("rule", "redrule", "goldrule"): R(L, y, aw, 3, S["accent"]); y += 26
    elif S["header"] in ("bar", "shortbar"): R(L, y, 72, 9, S["accent"]); y += 32
    if S["show_title"]:
        lines = [" ".join(S["title"])] if S["title_mode"] == "full" else S["title"]; ts = S["tsize"] if S["title_mode"] != "full" else 96
        while max(tw(t, FT[0], FT[1], ts) for t in lines) > aw: ts -= 1
        y += ts * 0.80
        for t in lines: T(ax, y, t, ts, FT, INK, anc); y += ts * 1.13
        y -= ts * 1.13; y += ts * 0.24
    if S["show_sub"]:
        ss = 25
        while tw(S["sub"], FB[0], FB[1], ss, S["italic_sub"]) > aw: ss -= 0.5
        y += ss + 12; T(ax, y, S["sub"], ss, FB, MUT, anc, italic=S["italic_sub"]); y += 8
    if S["take_pos"] == "title" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > aw: s2 -= 0.5
        y += s2 + 16; T(ax, y, S["takeaway"], s2, FN, INK, anc); y += 8
    if measure: out = keep
    return y

# ---------------- chart helpers ----------------
def end_labels(x, ys, size=24):
    """name + value at the right end, pushed apart so they never overlap; ys = {country: y of the 2025 point}"""
    order = sorted(ys, key=lambda c: ys[c]); pos = {}; pitch = size * 2.25; last = -1e9
    for c in order: pos[c] = max(ys[c], last + pitch); last = pos[c]
    for c in order:
        y = pos[c]; T(x, y - 4, c, size, FN, COL[c] if c != "Canada" else MUT)
        T(x, y + size * 0.95, bn(V[c][-1]), size * 0.92, FN, INK)
    return pos

def plot_xy(x0, x1, y0, y1, vmax=600, years=None):
    years = years or YEARS
    X = lambda yr: x0 + (x1 - x0) * (yr - years[0]) / (years[-1] - years[0]); Y = lambda v: y1 - (y1 - y0) * v / vmax
    return X, Y

def axis(X, Y, x0, x1, y1, vmax=600, step=100, tick_years=(1985, 1995, 2005, 2015, 2025), size=18):
    if S["grid"]:
        for gv in range(step, vmax + 1, step):
            out.append(f'<line x1="{x0}" y1="{Y(gv):.1f}" x2="{x1:.1f}" y2="{Y(gv):.1f}" stroke="{S["grid"]}" stroke-width="1.5" stroke-dasharray="2 7"/>')
    if S["axis"] == "left":
        for gv in range(step, vmax + 1, step): T(x0 - 10, Y(gv) + 6, f"${gv}bn" if gv == vmax else f"{gv}", size, FB, MUT, "end")
    R(x0, y1, x1 - x0, 3, INK)
    for yr in tick_years:
        if yr < YEARS[0] or yr > YEARS[-1]: continue
        anc = "start" if yr == tick_years[0] else ("end" if yr == tick_years[-1] else "middle")
        T(X(yr), y1 + 32, str(yr), size + 4, FN, INK, anc)

def series_pts(c, X, Y, years=None):
    years = years or YEARS
    return [(X(y), Y(DATA[c][str(y)])) for y in years]

def chart_area(y0, y1, filled=True, step=False):
    lab_w = 150; ox = 58 if S["axis"] == "left" else 0; x0 = L + ox; x1 = Rr - lab_w; top = y0 + 30; base = y1 - 46
    X, Y = plot_xy(x0, x1, top, base); axis(X, Y, x0, x1, base)
    for c in ("Canada", "China", "Mexico"):
        pts = series_pts(c, X, Y)
        if step:
            sp = []
            for i, (x, y) in enumerate(pts):
                if i: sp.append((x, pts[i - 1][1]))
                sp.append((x, y))
            pts = sp
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        if filled and S["fill"] > 0 and (c != "Canada" or S.get("fill_ca")):
            out.append(f'<polygon points="{pts[0][0]:.1f},{base} {poly} {pts[-1][0]:.1f},{base}" fill="{COL[c]}" fill-opacity="{S["fill"]}"/>')
        lw = S["lw"] if c != "Canada" else S["lw"] * 0.7
        out.append(f'<polyline points="{poly}" fill="none" stroke="{COL[c]}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"/>')
    marks(X, Y, top, base)
    for c in ("Canada", "China", "Mexico"):
        out.append(f'<circle cx="{X(2025):.1f}" cy="{Y(V[c][-1]):.1f}" r="{S["lw"] * 1.3:.1f}" fill="{COL[c]}"/>')
    end_labels(x1 + 16, {c: Y(V[c][-1]) for c in V})

def marks(X, Y, top, base):
    if S["peak"]:   # China's 2018 peak
        px, py = X(2018), Y(DATA["China"]["2018"])
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{S["lw"] * 1.25:.1f}" fill="{BG}" stroke="{COL["China"]}" stroke-width="{S["lw"] * 0.6:.1f}"/>')
        if py - 22 < top + 40: T(px - 16, py + 26, "China's 2018 peak: " + bn(DATA["China"]["2018"]), 20, FN, COL["China"], "end", halo=True)
        else: T(px, py - 22, "China's 2018 peak: " + bn(DATA["China"]["2018"]), 20, FN, COL["China"], "end", halo=True)
    if S["annot"]:   # the crossing: Mexico passes China in 2023
        cx = X(2022) + (X(2023) - X(2022)) * crossing_t(); cy = Y(DATA["China"]["2022"] + (DATA["China"]["2023"] - DATA["China"]["2022"]) * crossing_t())
        out.append(f'<line x1="{X(2023):.1f}" y1="{top - 6:.1f}" x2="{X(2023):.1f}" y2="{base:.1f}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 6"/>')
        for c in ("Mexico", "China"):
            out.append(f'<circle cx="{X(2023):.1f}" cy="{Y(DATA[c]["2023"]):.1f}" r="{S["lw"] * 1.25:.1f}" fill="{COL[c]}" stroke="{BG}" stroke-width="2"/>')
        T(X(2023) - 10, top + 8, "2023: Mexico passes China", 20, FN, INK, "end", halo=True)

def crossing_t():
    a0 = DATA["Mexico"]["2022"] - DATA["China"]["2022"]; a1 = DATA["Mexico"]["2023"] - DATA["China"]["2023"]
    return a0 / (a0 - a1)

def chart_multiples(y0, y1):
    """three small panels, each country in colour with the other two faint grey behind, on ONE shared scale"""
    order = ["Mexico", "China", "Canada"]; g = 26; ph = (y1 - y0 - 2 * g) / 3; ox = 58; x0 = L + ox; x1 = Rr - 10
    for k, c in enumerate(order):
        top = y0 + k * (ph + g) + 34; base = y0 + k * (ph + g) + ph - 34
        X, Y = plot_xy(x0, x1, top, base)
        for gv in (200, 400, 600):
            out.append(f'<line x1="{x0}" y1="{Y(gv):.1f}" x2="{x1:.1f}" y2="{Y(gv):.1f}" stroke="{S["grid"]}" stroke-width="1.2" stroke-dasharray="2 7"/>')
            T(x0 - 10, Y(gv) + 5, f"${gv}bn" if gv == 600 else str(gv), 15, FB, MUT, "end")
        for o in order:
            if o == c: continue
            out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in series_pts(o, X, Y))}" fill="none" stroke="{S["grid"]}" stroke-width="3"/>')
        pts = series_pts(c, X, Y); poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        out.append(f'<polygon points="{x0:.1f},{base} {poly} {x1:.1f},{base}" fill="{COL[c]}" fill-opacity="{max(S["fill"], 0.2)}"/>')
        out.append(f'<polyline points="{poly}" fill="none" stroke="{COL[c]}" stroke-width="{S["lw"]}" stroke-linejoin="round"/>')
        R(x0, base, x1 - x0, 2.5, INK)
        T(x0, top - 8, c, 26, FN, COL[c] if c != "Canada" else MUT); T(x1, top - 8, "2025: " + bn(V[c][-1]), 24, FN, INK, "end")
        if c == "China" and S["peak"]:
            px, py = X(2018), Y(DATA["China"]["2018"]); out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="{COL[c]}"/>')
            T(px - 12, py - 4, "2018 peak " + bn(DATA["China"]["2018"]), 18, FN, COL[c], "end")
        if c == "Mexico" and S["annot"]:
            out.append(f'<line x1="{X(2023):.1f}" y1="{top:.1f}" x2="{X(2023):.1f}" y2="{base:.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 6"/>')
            T(X(2023) - 10, top + 22, "2023: passes China", 18, FN, INK, "end")
        if k == 2:
            for yr in (1985, 2005, 2025): T(X(yr), base + 28, str(yr), 19, FN, INK, "start" if yr == 1985 else ("end" if yr == 2025 else "middle"))

def chart_cols(y0, y1):
    """grouped columns for key years, one scale from zero"""
    yrs = [1985, 2002, 2007, 2018, 2023, 2025]; order = ["Mexico", "China", "Canada"]; ox = 58; x0 = L + ox; x1 = Rr; top = y0 + 70; base = y1 - 70
    X, Y = plot_xy(x0, x1, top, base); gw = (x1 - x0) / len(yrs); bw = gw * 0.25
    key(L, y0 + 30)
    for gv in (100, 200, 300, 400, 500, 600):
        if S["grid"]: out.append(f'<line x1="{x0}" y1="{Y(gv):.1f}" x2="{x1:.1f}" y2="{Y(gv):.1f}" stroke="{S["grid"]}" stroke-width="1.5" stroke-dasharray="2 7"/>')
        T(x0 - 10, Y(gv) + 6, f"${gv}bn" if gv == 600 else str(gv), 17, FB, MUT, "end")
    for i, yr in enumerate(yrs):
        gx = x0 + i * gw + (gw - 3 * bw) / 2
        for j, c in enumerate(order):
            v = DATA[c][str(yr)]; R(gx + j * bw, Y(v), bw - 3, base - Y(v), COL[c], S["radius"])
            if yr in (2018, 2025, 1985) or (yr == 2023):
                T(gx + j * bw + bw / 2 - 1.5, Y(v) - 8, f"{v:,.0f}", 14.5, FN, INK, "middle")
        T(x0 + i * gw + gw / 2, base + 34, str(yr), 24, FN, INK, "middle")
    R(x0, base, x1 - x0, 3, INK)

def key(x, y, size=22):
    for c in ("Mexico", "China", "Canada"):
        R(x, y - size * 0.8, size * 0.85, size * 0.85, COL[c], S["radius"] and 4); x += size * 0.85 + 9
        T(x, y, c, size, FN); x += tw(c, FN[0], FN[1], size) + 30

def chart_gap(y0, y1):
    """Mexico and China lines with the space BETWEEN them filled in the leader's colour; Canada a thin grey context line"""
    lab_w = 150; ox = 58 if S["axis"] == "left" else 0; x0 = L + ox; x1 = Rr - lab_w; top = y0 + 30; base = y1 - 46
    X, Y = plot_xy(x0, x1, top, base); axis(X, Y, x0, x1, base)
    m = V["Mexico"]; c = V["China"]
    for i in range(len(YEARS) - 1):
        a0, a1 = m[i] - c[i], m[i + 1] - c[i + 1]; xa, xb = X(YEARS[i]), X(YEARS[i + 1])
        segs = [(0.0, 1.0)] if a0 * a1 >= 0 else [(0.0, a0 / (a0 - a1)), (a0 / (a0 - a1), 1.0)]
        for t0, t1 in segs:
            tm = (t0 + t1) / 2; lead = "Mexico" if (a0 + (a1 - a0) * tm) > 0 else "China"
            P = lambda arr, t: arr[i] + (arr[i + 1] - arr[i]) * t
            pts = [(xa + (xb - xa) * t0, Y(P(m, t0))), (xa + (xb - xa) * t1, Y(P(m, t1))), (xa + (xb - xa) * t1, Y(P(c, t1))), (xa + (xb - xa) * t0, Y(P(c, t0)))]
            out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{COL[lead]}" fill-opacity="{max(S["fill"], 0.3)}"/>')
    for k in ("Canada", "China", "Mexico"):
        lw = S["lw"] if k != "Canada" else S["lw"] * 0.55
        out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in series_pts(k, X, Y))}" fill="none" stroke="{COL[k]}" stroke-width="{lw}" stroke-linejoin="round"' + (' stroke-dasharray="2 6" stroke-linecap="round"' if k == "Canada" else '') + '/>')
    marks(X, Y, top, base)
    for k in V: out.append(f'<circle cx="{X(2025):.1f}" cy="{Y(V[k][-1]):.1f}" r="{S["lw"] * 1.3:.1f}" fill="{COL[k]}"/>')
    end_labels(x1 + 16, {k: Y(V[k][-1]) for k in V})

def chart_slope(y0, y1):
    """slope chart across four turning-point years: 1985, 2007 (China passes Canada), 2018 (China's peak), 2025"""
    yrs = [1985, 2007, 2018, 2025]; x0 = L + 150; x1 = Rr - 150; top = y0 + 80; base = y1 - 60
    X = lambda i: x0 + (x1 - x0) * i / 3; Y = lambda v: base - (base - top) * v / 600
    for i, yr in enumerate(yrs):
        out.append(f'<line x1="{X(i):.1f}" y1="{top - 20:.1f}" x2="{X(i):.1f}" y2="{base:.1f}" stroke="{S["grid"]}" stroke-width="2"/>')
        T(X(i), base + 44, str(yr), 26, FN, INK, "middle")
    T(X(1), top - 34, "China passes Canada", 17, FB, MUT, "middle", italic=S["italic_sub"]); T(X(2), top - 34, "China's peak", 17, FB, MUT, "middle", italic=S["italic_sub"])
    R(x0, base, x1 - x0, 3, INK)
    for c in ("Canada", "China", "Mexico"):
        pts = [(X(i), Y(DATA[c][str(yr)])) for i, yr in enumerate(yrs)]
        out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{COL[c]}" stroke-width="{S["lw"]}" stroke-linejoin="round"/>')
        for (x, y), yr in zip(pts, yrs): out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{S["lw"] * 1.4:.1f}" fill="{COL[c]}"/>')
    # values beside every dot, pushed apart so none overlap (left column to the left, others to the right)
    for i, yr in enumerate(yrs):
        ys = sorted(((Y(DATA[c][str(yr)]), c) for c in V), reverse=True); last = 1e9; pos = {}
        for y, c in ys: pos[c] = min(y + 7, last - 26, base - 10); last = pos[c]
        for c in V:
            v = DATA[c][str(yr)]; txt = f"{c} {bn(v)}" if i == 3 else bn(v)
            T(X(i) + (-16 if i == 0 else 18), pos[c], txt, 20 if i == 3 else 18, FN, COL[c] if c != "Canada" else MUT, "end" if i == 0 else "start", halo=True)

CH = {"gap": chart_gap, "slope": chart_slope, "area": chart_area, "lines": lambda a, b: chart_area(a, b, filled=False), "step": lambda a, b: chart_area(a, b, filled=True, step=True),
      "multiples": chart_multiples, "cols": chart_cols}

ftop = draw_footer(H - B)
if S["layout"] == "chart first":
    S["take_pos"] = "none"; hb = title_block(0, measure=True); ty = ftop - 64 - hb; title_block(ty)
    CH[S["form"]](B - 10, ty - 56)
else:
    y = title_block(B); bottom = ftop - 26
    if S["take_pos"] == "chart" and S["takeaway"]:
        s2 = 26
        while tw(S["takeaway"], FN[0], FN[1], s2) > Rr - L: s2 -= 0.5
        T(L, bottom, S["takeaway"], s2, FN); bottom -= s2 + 30
    CH[S["form"]](y + 14, bottom)
out.append("</svg>"); open(sys.argv[2], "w").write("\n".join(out))
print("ok", sys.argv[2], "| crossing at", round(2022 + crossing_t(), 2), "| 2025:", {c: round(V[c][-1], 1) for c in V})
