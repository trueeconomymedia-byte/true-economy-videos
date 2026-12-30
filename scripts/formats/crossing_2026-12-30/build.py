#!/usr/bin/env python3
"""Crossing waves: the world has more mobile subscriptions than people, 2005-2025.  python3 build.py SPEC.json OUT.svg
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. data.json = World Bank WDI world aggregates
(IT.CEL.SETS, IT.MLT.MAIN, SP.POP.TOTL; ITU + UN population), fetched 30 Dec 2026. 2000-2004 have no world total, so the chart starts 2005.
Forms: area lines gap per100 cols dumbbell multiples hero rows circles combo ratio step."""
import sys, os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
import te_logo, te_footer, te_headbar
from PIL import ImageFont
D = json.load(open(os.path.join(HERE, "data.json"))); YEARS = list(range(2005, 2026))
MO = {y: D["mobile"][str(y)] / 1e9 for y in YEARS}; PE = {y: D["people"][str(y)] / 1e9 for y in YEARS}; FX = {y: D["landline"][str(y)] / 1e9 for y in YEARS}
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#D5CDBD", "cm": "#3A6FC4", "cp": "#1F2F63", "cf": "#A3978A",
     "fonts": {"title": ["Liberation Serif", 700], "body": ["Lora", 500], "num": ["Lora", 700]}, "title": ["The world has more mobile", "subscriptions than people"],
     "tsize": 74, "one_line": False, "align": "left", "sub": "Mobile phone subscriptions, landlines and people, world, 2005-2025", "show_title": True, "italic": True, "take": "",
     "form": "area", "footer": "rule_above", "logo": "full", "layout": "normal", "bar": None, "bar_col": None, "lw": 6, "fm": .22, "fp": .07, "annot": True,
     "src": "Source: World Bank (ITU, UN population data), world totals, 2005-2025", "logo_h": 43, "asize": 22}
S.update(json.load(open(sys.argv[1])))
W, H, M = S["W"], S["H"], S["B"]; INK, MUT, BG, CM, CP, CF = S["ink"], S["muted"], S["bg"], S["cm"], S["cp"], S["cf"]; FT, FB, FN = (S["fonts"][k] for k in ("title", "body", "num"))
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
def R(x, y, w, h, c, o=None): out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{max(h, 0):.2f}" fill="{c}"' + (f' fill-opacity="{o}"' if o else "") + "/>")
def ln(x1, y1, x2, y2, c, w=1.5, dash=None): out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def dot(x, y, r, c, hollow=False): out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BG if hollow else c}" stroke="{c if hollow else BG}" stroke-width="{4 if hollow else 2}"/>')
def path(pts, c, w, dash=None): out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def poly(pts, c, o): out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" fill-opacity="{o}"/>')
fit = lambda s, f, size, w, it=False: min(size, size * w / max(tw(s, f, size, it), 1))
bn = lambda v: f"{v:.1f}bn" if v >= 1 else f"{v * 1000:.0f}m"

def footer(bottom):
    if S["logo"] == "none":
        ry = bottom - 34; R(L, ry, Rr - L, 2.4, INK); T(L, bottom - 6, S["src"], fit(S["src"], FB, 16, Rr - L, S["italic"]), FB, MUT, it=S["italic"]); return ry
    if S["logo"] == "text":
        h = S["logo_h"] * 1.15; top = bottom - h; R(L, top - 12, Rr - L, 2.4, INK); out.append(te_logo.logo(Rr, top, h, mark=False)); T(L, bottom - 8, S["src"], fit(S["src"], FB, 16, Rr - L - 190, S["italic"]), FB, MUT, it=S["italic"]); return top - 12
    s, top = te_footer.footer(S["footer"], L, Rr, bottom, S["src"], h=S["logo_h"], size=16, ink=INK, muted=MUT, font=FB[0], italic=S["italic"], bleed_right=W); out.append(s); return top

def header(y, measure=False):
    global out
    keep = out; out = [] if measure else out; x = L; aw = Rr - L; c = S["align"] == "centre"
    if S["show_title"]:
        tt = [" ".join(S["title"])] if S["one_line"] else S["title"]; bar = S["bar"]; sp = te_headbar.SHAPES.get(bar) if bar else None
        if sp and sp["kind"] == "left": x += sp["t"] + sp["gap"]; aw -= sp["t"] + sp["gap"]
        ts = S["tsize"]
        while max(tw(t, FT, ts) for t in tt) > aw: ts -= .5
        if S.get("rule"): R(L, y, Rr - L, 3, S["rule"]); y += 28
        if sp and sp["kind"] == "top": R(W / 2 - sp["w"] / 2 if c else L, y, sp["w"], sp["t"], S["bar_col"] or INK); y += sp["t"] + sp["gap"]
        y0 = y; y += ts * .74
        for i, t in enumerate(tt): T(W / 2 if c else x, y, t, ts, FT, INK, "middle" if c else "start"); y += ts * 1.12
        y -= ts * 1.12
        if sp and sp["kind"] == "left": R(L, y0, sp["t"], y - y0 + ts * .04, INK)
        y += ts * .2
    ss = fit(S["sub"], FB, 27, aw, S["italic"]); y += ss + 13; T(W / 2 if c else x, y, S["sub"], ss, FB, MUT, "middle" if c else "start", it=S["italic"]); y += 8
    if measure: out = keep
    return y

def axes(x0, x1, top, base, vmax=10, size=18, ticks=(2, 4, 6, 8, 10), yrs=(2005, 2010, 2015, 2020, 2025)):
    X = lambda yr: x0 + (x1 - x0) * (yr - 2005) / 20; Y = lambda v: base - (base - top) * v / vmax
    for t in ticks:
        ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"{t}bn", size, FB, MUT, "end")
    T(x0 - 12, base + 6, "0", size, FB, MUT, "end")
    for yr in yrs: T(X(yr), base + 34, str(yr), size + 4, FN, INK, "start" if yr == 2005 else ("end" if yr == 2025 else "middle"))
    return X, Y

def endlab(x, Y, size=24):
    ym, yp, yf = Y(MO[2025]), Y(PE[2025]), Y(FX[2025])
    ym = min(ym, yp - size * 2.3)
    T(x, ym - 4, "Mobile", size, FN, CM); T(x, ym + size * 1.0, "subs", size, FN, CM); T(x, ym + size * 2.05, "9.3bn", size * 1.05, FN, INK)
    yp2 = max(yp + size * 1.9, ym + size * 3.6)
    T(x, yp2 - size * .95, "People", size, FN, CP); T(x, yp2 + size * .12, "8.2bn", size * 1.05, FN, INK)
    T(x, yf - size * .5, "Land-", size * .9, FN, CF); T(x, yf + size * .45, "lines", size * .9, FN, CF); T(x, yf + size * 1.5, "0.8bn", size * .95, FN, INK)

def crosspt():
    """where the mobile line meets the people line (between 2016 and 2017, linear between the two real points)"""
    g0, g1 = MO[2016] - PE[2016], MO[2017] - PE[2017]; t = g0 / (g0 - g1); return 2016 + t, PE[2016] + (PE[2017] - PE[2016]) * t

def area(y0, y1, mode="area"):
    a = S["asize"]; x0 = L + 70; x1 = Rr - 104; top = y0 + 40; base = y1 - 46; X, Y = axes(x0, x1, top, base)
    pm = [(X(y), Y(MO[y])) for y in YEARS]; pp = [(X(y), Y(PE[y])) for y in YEARS]; pf = [(X(y), Y(FX[y])) for y in YEARS]
    if mode == "step":
        st = lambda p: [q for i, (x, y) in enumerate(p) for q in (([(x, p[i - 1][1])] if i else []) + [(x, y)])]; pm, pp, pf = st(pm), st(pp), st(pf)
    if mode in ("area", "step"):
        poly([(x0, base)] + pp + [(x1, base)], CP, S["fp"]); poly([(x0, base)] + pm + [(x1, base)], CM, S["fm"]); poly([(x0, base)] + pf + [(x1, base)], CF, .30)
    R(x0, base, x1 - x0, 3, INK); path(pf, CF, S["lw"] * .8); path(pp, CP, S["lw"]); path(pm, CM, S["lw"])
    if S["annot"]:
        cx, cy = crosspt(); px, py = X(cx), Y(cy); dot(px, py, 9, INK, True); ln(px, py + 12, px, Y(3.9), INK, 2, "3 6")
        T(px, Y(3.9) + a + 6, "2017: more mobile", a, FN, INK, "middle"); T(px, Y(3.9) + a * 2.15 + 6, "subscriptions", a, FN, INK, "middle"); T(px, Y(3.9) + a * 3.3 + 6, "than people", a, FN, INK, "middle")
        qx, qy = X(2006), Y(FX[2006]); dot(qx, qy, 8, CF, True); T(qx + 16, qy - 20, "2006: landlines peak at 1.26bn", a * .9, FN, MUT, "start", halo=True)
        dot(X(2005), Y(MO[2005]), 7, CM); T(X(2005) + 26, Y(MO[2005]) + 8, "2005: 2.2bn", a * .9, FN, CM, "start", halo=True)
    dot(x1, Y(MO[2025]), 8.5, CM); dot(x1, Y(PE[2025]), 8.5, CP); dot(x1, Y(FX[2025]), 7, CF); endlab(x1 + 16, Y, min(24, a * 1.05))

def key(x, y, size=23, items=None):
    for n, c in items or (("Mobile subscriptions", CM), ("People", CP), ("Landlines", CF)): R(x, y - size * .8, size * .85, size * .85, c); x += size * .85 + 9; T(x, y, n, size, FN); x += tw(n, FN, size) + 28

def gap(y0, y1):
    """mobile subscriptions minus people, one column a year"""
    a = S["asize"]; key(L, y0 + 30, items=(("More subscriptions than people", CM), ("Fewer", "#D94437"))); x0 = L + 84; x1 = Rr; top = y0 + 74; base0 = y1 - 46
    vmin, vmax = -4.5, 1.25; Y = lambda v: top + (base0 - top) * (vmax - v) / (vmax - vmin); bw = (x1 - x0) / 21
    for t in (-4, -3, -2, -1, 1): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"{t:+d}bn", 18, FB, MUT, "end")
    T(x0 - 12, Y(0) + 6, "0", 18, FB, MUT, "end")
    for i, y in enumerate(YEARS):
        v = MO[y] - PE[y]
        if v >= 0: R(x0 + i * bw + 3, Y(v), bw - 6, Y(0) - Y(v), CM)
        else: R(x0 + i * bw + 3, Y(0), bw - 6, Y(v) - Y(0), "#D94437")
    ln(x0, Y(0), x1, Y(0), INK, 2.5)
    for yr in (2005, 2010, 2015, 2020, 2025):
        i = yr - 2005; T(x0 + i * bw + bw / 2, Y(0) - 12 if yr < 2017 else Y(0) + 30, str(yr), 20, FN, INK, "middle")
    T(x0 + 2, Y(-4.37) + 30, "2005: 4.4bn fewer subscriptions than people", a, FN, "#D94437")
    T(x1, Y(1.08) - 12, "2025: 1.1bn more", a, FN, CM, "end")

def per100(y0, y1):
    """subscriptions per 100 people"""
    a = S["asize"]; x0 = L + 60; x1 = Rr - 104; top = y0 + 40; base = y1 - 46; X = lambda yr: x0 + (x1 - x0) * (yr - 2005) / 20; Y = lambda q: base - (base - top) * q / 120
    for t in (20, 40, 60, 80, 120): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7")
    for t in (0, 20, 40, 60, 80, 100, 120): T(x0 - 12, Y(t) + 6, str(t), 18, FB, MUT, "end")
    m = {y: 100 * MO[y] / PE[y] for y in YEARS}; f = {y: 100 * FX[y] / PE[y] for y in YEARS}
    poly([(x0, base)] + [(X(y), Y(m[y])) for y in YEARS] + [(x1, base)], CM, S["fm"]); poly([(x0, base)] + [(X(y), Y(f[y])) for y in YEARS] + [(x1, base)], CF, .3)
    ln(x0, Y(100), x1, Y(100), CP, 3, "10 6"); T(x0 + 8, Y(100) - 14, "100 = one for every person", a, FN, CP)
    path([(X(y), Y(f[y])) for y in YEARS], CF, S["lw"] * .8); path([(X(y), Y(m[y])) for y in YEARS], CM, S["lw"]); R(x0, base, x1 - x0, 3, INK)
    cx, _ = crosspt(); dot(X(2017), Y(m[2017]), 9, INK, True); T(X(2017), Y(m[2017]) + 44, f"2017: {m[2017]:.0f}", a, FN, INK, "middle", halo=True)
    T(X(2006), Y(f[2006]) - 18, f"Landlines: {f[2006]:.0f} in 2006", a * .9, FN, MUT, "start", halo=True)
    dot(x1, Y(m[2025]), 9, CM); dot(x1, Y(f[2025]), 7, CF); T(x1 + 16, Y(m[2025]) + 2, "Mobile", a, FN, CM); T(x1 + 16, Y(m[2025]) + a * 1.15, f"{m[2025]:.0f}", a * 1.2, FN, INK)
    T(x1 + 16, Y(f[2025]) - a * .3, "Land-", a * .9, FN, CF); T(x1 + 16, Y(f[2025]) + a * .7, "lines", a * .9, FN, CF); T(x1 + 16, Y(f[2025]) + a * 1.8, f"{f[2025]:.0f}", a * 1.05, FN, INK)
    for yr in (2005, 2010, 2015, 2020, 2025): T(X(yr), base + 34, str(yr), 22, FN, INK, "start" if yr == 2005 else ("end" if yr == 2025 else "middle"))

KY = (2005, 2010, 2015, 2020, 2025)
def cols(y0, y1):
    key(L, y0 + 30, size=21); top = y0 + 96; base = y1 - 48; sc = (base - top) / 10; gw = (Rr - L) / 5; bw = gw * .27
    for i, y in enumerate(KY):
        gx = L + i * gw + gw * .06
        for j, (v, c) in enumerate(((MO[y], CM), (PE[y], CP), (FX[y], CF))):
            R(gx + j * (bw + 3), base - v * sc, bw, v * sc, c); T(gx + j * (bw + 3) + bw / 2, base - v * sc - 9, f"{v:.1f}", fit("10.0", FN, 21, bw + 4), FN, INK, "middle")
        T(gx + bw * 1.5 + 3, base + 36, str(y), 25, FN, INK, "middle")
    R(L, base, Rr - L, 3, INK); T(L, top - 10, "Billions", 18, FB, MUT)

def dumbbell(y0, y1):
    key(L, y0 + 30, size=21, items=(("Mobile subscriptions", CM), ("People", CP))); ys = (2005, 2007, 2009, 2011, 2013, 2015, 2017, 2019, 2021, 2023, 2025); x0 = L + 92; x1 = Rr - 120; top = y0 + 96; base = y1 - 44
    X = lambda v: x0 + (x1 - x0) * (v - 2) / 8; rh = (base - top) / len(ys)
    for t in (2, 4, 6, 8, 10): ln(X(t), top - 14, X(t), base, S["grid"], 1.5, "2 7"); T(X(t), base + 30, f"{t}bn", 17, FB, MUT, "middle")
    for i, y in enumerate(ys):
        cy = top + rh * (i + .5); T(L, cy + 9, str(y), 25, FN); p, q = X(PE[y]), X(MO[y]); out.append(f'<line x1="{p:.1f}" y1="{cy:.1f}" x2="{q:.1f}" y2="{cy:.1f}" stroke="{CM}" stroke-opacity=".30" stroke-width="12"/>')
        dot(p, cy, 12, CP); dot(q, cy, 12, CM); g = MO[y] - PE[y]; T(max(p, q) + 22, cy + 8, f"{g:+.1f}bn", 21, FN, CM if g > 0 else MUT)

def multiples(y0, y1):
    g = 26; ph = (y1 - y0 - 2 * g) / 3; x0 = L + 84; x1 = Rr - 10
    for j, (n, v, c, vmax) in enumerate((("Mobile subscriptions", MO, CM, 10), ("People", PE, CP, 10), ("Landlines", FX, CF, 10))):
        top = y0 + j * (ph + g) + 40; base = y0 + j * (ph + g) + ph - 30; X = lambda yr: x0 + (x1 - x0) * (yr - 2005) / 20; Y = lambda q: base - (base - top) * q / vmax
        for t in (5, 10): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"{t}bn", 17, FB, MUT, "end")
        pts = [(X(y), Y(v[y])) for y in YEARS]; poly([(x0, base)] + pts + [(x1, base)], c, .22); path(pts, c, S["lw"] * .8); R(x0, base, x1 - x0, 2.5, INK); dot(x1, Y(v[2025]), 8, c)
        T(x0, top - 12, n, 28, FN, c); T(x1, top - 12, f"2005: {bn(v[2005])}   2025: {bn(v[2025])}", 22, FN, INK, "end")
        if j == 2:
            for yr in (2005, 2015, 2025): T(X(yr), base + 26, str(yr), 19, FN, INK, "start" if yr == 2005 else ("end" if yr == 2025 else "middle"))

def ratio(y0, y1):
    """mobile subscriptions per person"""
    a = S["asize"]; x0 = L + 66; x1 = Rr - 110; top = y0 + 46; base = y1 - 46; r = {y: MO[y] / PE[y] for y in YEARS}; X = lambda yr: x0 + (x1 - x0) * (yr - 2005) / 20; Y = lambda q: base - (base - top) * q / 1.25
    for t in (.25, .5, .75, 1.25): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7")
    for t in (0, .25, .5, .75, 1, 1.25): T(x0 - 12, Y(t) + 6, f"{t:g}", 19, FB, MUT, "end")
    poly([(x0, base)] + [(X(y), Y(r[y])) for y in YEARS] + [(x1, base)], CM, .2); path([(X(y), Y(r[y])) for y in YEARS], CM, S["lw"])
    ln(x0, Y(1), x1, Y(1), INK, 3); T(x0 + 8, Y(1) - 14, "1 = one subscription for every person", a, FN, INK); R(x0, base, x1 - x0, 2, MUT)
    dot(X(2017), Y(r[2017]), 9, INK, True); T(X(2017) + 14, Y(r[2017]) + 34, f"2017: {r[2017]:.2f}", a, FN, INK)
    dot(X(2005), Y(r[2005]), 8, CM, True); T(X(2005) + 16, Y(r[2005]) + 6, f"2005: {r[2005]:.2f}", a, FN, CM)
    dot(x1, Y(r[2025]), 10, CM); T(x1 + 16, Y(r[2025]) - 6, "2025", 22, FN, MUT); T(x1 + 16, Y(r[2025]) + 26, f"{r[2025]:.2f}", 32, FN, CM)
    for yr in (2005, 2010, 2015, 2020, 2025): T(X(yr), base + 34, str(yr), 22, FN, INK, "start" if yr == 2005 else ("end" if yr == 2025 else "middle"))

def rows(y0, y1):
    """squares per 100 people: mobile subscriptions vs landlines in three years"""
    ys = (2005, 2015, 2025); a = S["asize"]; rh = (y1 - y0) / 3; c = (Rr - L) / 40; q = c * .80
    for i, y in enumerate(ys):
        m = round(100 * MO[y] / PE[y]); f = round(100 * FX[y] / PE[y]); t = y0 + i * rh + 8; T(L, t + 30, str(y), 36, FN)
        T(L + 110, t + 28, f"{m} mobile subscriptions", a * 1.1, FN, CM); w = tw(f"{m} mobile subscriptions", FN, a * 1.1); T(L + 110 + w + 10, t + 28, f"and {f} landlines per 100 people", a * .95, FB, MUT)
        for j in range(m): R(L + (j // 3) * c, t + 48 + (j % 3) * c, q, q, CM)
        for j in range(f): R(L + (j // 3) * c, t + 48 + 3.5 * c + (j % 3) * c, q, q, CF)

def circles(y0, y1):
    ys = (2005, 2025); a = S["asize"]; cw = (Rr - L) / 2; rmax = min(cw * .40, (y1 - y0 - 200) * .30); kk = rmax / (max(MO[2025], PE[2025]) ** .5)
    for i, y in enumerate(ys):
        cx = L + cw * (i + .5); T(cx, y0 + 48, str(y), 46, FN, INK, "middle"); yy = y0 + 80
        items = ((MO[y], CM, "mobile subs"), (PE[y], CP, "people"), (FX[y], CF, "landlines")); base = yy + 2 * rmax
        rm, rp, rf = (kk * v ** .5 for v, _, _ in items)
        for (v, c, n), r, ox in zip(items, (rm, rp, rf), (-rp - 4, rm + 4, rp + rm + 8 + rf if False else 0)):
            pass
        # mobile and people side by side, landlines underneath
        out.append(f'<circle cx="{cx - rp - 3:.1f}" cy="{base - rm:.1f}" r="{rm:.1f}" fill="{CM}"/>'); out.append(f'<circle cx="{cx + rm + 3:.1f}" cy="{base - rp:.1f}" r="{rp:.1f}" fill="{CP}"/>')
        for x, r, v, n in ((cx - rp - 3, rm, MO[y], "mobile"), (cx + rm + 3, rp, PE[y], "people")):
            s = fit("9.3bn", FN, 30, 2 * r * .8); T(x, base - r + s * .2, bn(v), s, FN, "#FFFFFF", "middle"); T(x, base - r + s * 1.2, n, s * .72, FN, "#FFFFFF", "middle")
        fy = base + 30 + rf; out.append(f'<circle cx="{cx:.1f}" cy="{fy:.1f}" r="{rf:.1f}" fill="{CF}"/>'); T(cx + rf + 12, fy + 8, f"{bn(FX[y])} landlines", a, FN, INK)
    T(L, y1 - 6, "Circle area shows the number", 18, FB, MUT, it=S["italic"])

def hero(y0, y1):
    hh = 128; cw = (Rr - L) / 2
    for i, (y, u, v) in enumerate(((2005, "2.2bn", "6.6bn"), (2025, "9.3bn", "8.2bn"))):
        x = L + i * cw + (14 if i else 0); T(x, y0 + 34, str(y), 27, FN, MUT)
        for j, (n, t, c) in enumerate((("mobile subscriptions", u, CM), ("people", v, CP))): T(x, y0 + 80 + j * 44, t, 42, FN, c); T(x + tw(t, FN, 42) + 12, y0 + 80 + j * 44, n, 24, FN, INK)
    ln(L + cw - 4, y0 + 14, L + cw - 4, y0 + 128, S["grid"], 2); area(y0 + hh + 10, y1)

def combo(y0, y1):
    h = (y1 - y0) * .62; area(y0, y0 + h); t0 = y0 + h + 30; T(L, t0 + 8, "Mobile subscriptions minus people", 25, FN); x0 = L + 70; x1 = Rr - 104; top = t0 + 30; base = y1 - 8
    sc = (base - top) / 5.7; zero = top + 1.2 * sc; w = (x1 - x0) / 20
    for t in (-4, -2): ln(x0, zero - t * sc, x1, zero - t * sc, S["grid"], 1.5, "2 7"); T(x0 - 12, zero - t * sc + 6, f"{t}bn", 17, FB, MUT, "end")
    for i, y in enumerate(YEARS):
        g = MO[y] - PE[y]; x = x0 + (i - .4) * w
        R(x, zero - g * sc, w * .8, g * sc, CM) if g >= 0 else R(x, zero, w * .8, -g * sc, "#D94437")
    ln(x0, zero, x1, zero, INK, 2.5); T(x1 + 16, zero - 8, "2025:", 20, FN, MUT); T(x1 + 16, zero + 18, "+1.1bn", 22, FN, CM)

CH = {"area": area, "step": lambda p, q: area(p, q, "step"), "lines": lambda p, q: area(p, q, "lines"), "gap": gap, "per100": per100, "cols": cols, "dumbbell": dumbbell,
      "multiples": multiples, "ratio": ratio, "rows": rows, "circles": circles, "hero": hero, "combo": combo}
R(0, 0, W, H, BG); ft = footer(H - M)
if S["layout"] == "chart first":
    ty = ft - 50 - header(0, True); header(ty); CH[S["form"]](M - 24, ty - 46)
else:
    y = header(M); bot = ft - 26
    if S["take"]: s2 = fit(S["take"], FN, 27, Rr - L); T(L, bot - 4, S["take"], s2, FN); bot -= s2 + 28
    CH[S["form"]](y + 10, bot)
open(sys.argv[2], "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "\n".join(out) + "</svg>"); print("ok", sys.argv[2])
