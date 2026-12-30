#!/usr/bin/env python3
"""Crossing waves: Amazon overtakes Walmart in annual revenue, 2007-2025 (SEC 10-K XBRL).  python3 build.py SPEC.json OUT.svg"""
import sys, os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
import te_logo, te_footer, te_headbar
from PIL import ImageFont
D = json.load(open(os.path.join(HERE, "data.json"))); YEARS = list(range(2007, 2026))
A = {y: D["amazon"][str(y)] / 1e9 for y in YEARS}; Wm = {y: D["walmart"][str(y)] / 1e9 for y in YEARS}
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#D5CDBD", "ca": "#DD7F2E", "cw": "#3A6FC4",
     "fonts": {"title": ["Liberation Serif", 700], "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 600]}, "title": ["Amazon now sells", "more than Walmart"], "tsize": 74, "one_line": False,
     "sub": "Annual revenue in US dollars, 2007-2025", "show_title": True, "italic": False, "form": "area", "footer": "rule_above", "logo": "full", "bar": None, "lw": 6,
     "src": "Source: Amazon and Walmart annual reports (SEC filings). Walmart's years end in January", "logo_h": 43, "asize": 22}
S.update(json.load(open(sys.argv[1])))
W, H, M = S["W"], S["H"], S["B"]; INK, MUT, BG, CA, CW = S["ink"], S["muted"], S["bg"], S["ca"], S["cw"]; FT, FB, FN = (S["fonts"][k] for k in ("title", "body", "num"))
L, Rr = M, W - M; out = []; _f = {}
def tw(s, f, size, it=False):
    k = (f[0], f[1], it)
    if k not in _f:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{f[0]}:weight={200 if f[1] >= 600 else 80}" + (":slant=100" if it else "")], capture_output=True, text=True).stdout
        g = ImageFont.truetype(p, 200)
        try: g.set_variation_by_axes([f[1]] if len(g.get_variation_axes()) == 1 else [14, f[1]])
        except Exception: pass
        _f[k] = g
    return _f[k].getlength(s) * size / 200
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, size, f=None, fill=None, a="start", it=False, halo=False):
    f = f or FB; h = f' stroke="{BG}" stroke-width="7" paint-order="stroke" stroke-linejoin="round"' if halo else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-size="{size:.1f}" font-weight="{f[1]}" fill="{fill or INK}" text-anchor="{a}"{" font-style=\"italic\"" if it else ""}{h}>{esc(s)}</text>')
def R(x, y, w, h, c): out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{max(h, 0):.2f}" fill="{c}"/>')
def ln(x1, y1, x2, y2, c, w=1.5, dash=None): out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def dot(x, y, r, c, hollow=False): out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BG if hollow else c}" stroke="{c if hollow else BG}" stroke-width="{4 if hollow else 2}"/>')
def path(pts, c, w): out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
def poly(pts, c, o): out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" fill-opacity="{o}"/>')
fit = lambda s, f, size, w, it=False: min(size, size * w / max(tw(s, f, size, it), 1))
def footer(bottom):
    s, top = te_footer.footer(S["footer"], L, Rr, bottom, S["src"], h=S["logo_h"], size=16, ink=INK, muted=MUT, font=FB[0], italic=S["italic"], bleed_right=W); out.append(s); return top
def header(y):
    aw = Rr - L
    if S["show_title"]:
        tt = [" ".join(S["title"])] if S["one_line"] else S["title"]; ts = S["tsize"]
        while max(tw(t, FT, ts) for t in tt) > aw: ts -= .5
        sp = te_headbar.SHAPES.get(S["bar"]) if S["bar"] else None
        if sp and sp["kind"] == "top": R(L, y, sp["w"], sp["t"], INK); y += sp["t"] + sp["gap"]
        y += ts * .74
        for t in tt: T(L, y, t, ts, FT); y += ts * 1.12
        y -= ts * .92
    ss = fit(S["sub"], FB, 27, aw, S["italic"]); y += ss + 13; T(L, y, S["sub"], ss, FB, MUT, it=S["italic"]); return y + 8
def area(y0, y1):
    a = S["asize"]; x0 = L + 70; x1 = Rr - 128; top = y0 + 40; base = y1 - 46; vmax = 800
    X = lambda yr: x0 + (x1 - x0) * (yr - 2007) / 18; Y = lambda v: base - (base - top) * v / vmax
    for t in (200, 400, 600, 800): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"${t}bn", 18, FB, MUT, "end")
    T(x0 - 12, base + 6, "0", 18, FB, MUT, "end")
    for yr in (2007, 2010, 2013, 2016, 2019, 2022, 2025): T(X(yr), base + 34, str(yr), 22, FN, INK, "start" if yr == 2007 else ("end" if yr == 2025 else "middle"))
    pw = [(X(y), Y(Wm[y])) for y in YEARS]; pa = [(X(y), Y(A[y])) for y in YEARS]
    poly([(x0, base)] + pw + [(x1, base)], CW, .12); poly([(x0, base)] + pa + [(x1, base)], CA, .22)
    R(x0, base, x1 - x0, 3, INK); path(pw, CW, S["lw"]); path(pa, CA, S["lw"])
    FR = (FB[0], 400)
    # start values: small, plain, beside each line's first point
    dot(X(2007), Y(A[2007]), 6, CA); dot(X(2007), Y(Wm[2007]), 6, CW)
    T(X(2007) + 14, Y(Wm[2007]) + 32, "$377bn", 20, FR, MUT); T(X(2007) + 14, Y(A[2007]) - 14, "$15bn", 20, FR, MUT)
    # crossing note: one plain line with a thin leader
    cx = X(2025); dot(cx, Y(Wm[2025]), 7, CW); dot(cx, Y(A[2025]), 7, CA)
    # direct labels at the right edge: name in the series colour, value underneath
    lx = x1 + 14
    T(lx, Y(A[2025]) - 26, "Amazon", 22, FN, CA); T(lx, Y(A[2025]) - 2, "$716.9bn", 20, FR, INK)
    T(lx, Y(Wm[2025]) + 30, "Walmart", 22, FN, CW); T(lx, Y(Wm[2025]) + 54, "$713.2bn", 20, FR, INK)
R(0, 0, W, H, BG); ft = footer(H - M); y = header(M); area(y + 10, ft - 26)
open(sys.argv[2], "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "\n".join(out) + "</svg>"); print("ok", sys.argv[2])
