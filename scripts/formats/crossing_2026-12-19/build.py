#!/usr/bin/env python3
"""Crossing waves: UK births vs deaths, 1950-2025 (calendar years).  python3 build.py SPEC.json OUT.svg
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. data.json: ONS Vital statistics in the UK (to 2021) + ONS / NRS /
NISRA national totals added up (2022-2025); extract.py made it. Forms: area lines gap net mirror cols dumbbell multiples ratio step."""
import sys, os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
import te_logo, te_footer, te_headbar
from PIL import ImageFont
D = json.load(open(os.path.join(HERE, "data.json"))); YEARS = list(range(1950, 2026))
B = [D["births"][str(y)] for y in YEARS]; X_ = [D["deaths"][str(y)] for y in YEARS]; b = dict(zip(YEARS, B)); d = dict(zip(YEARS, X_))
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#D5CDBD", "cb": "#3A6FC4", "cd": "#D94437",
     "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Lora", 500], "num": ["Lora", 700]}, "title": ["The UK had 650,000 births", "and 650,000 deaths in 2025"],
     "tsize": 74, "one_line": False, "align": "left", "sub": "Live births and deaths each year, UK, 1950-2025", "show_title": True, "italic": True, "take": "",
     "form": "area", "footer": "divider", "logo": "full", "layout": "normal", "bar": None, "bar_col": None, "lw": 6, "fb": .20, "fd": .20, "annot": True, "inset": 0,
     "src": "Source: ONS, National Records of Scotland, NISRA, births and deaths by calendar year", "logo_h": 43, "asize": 22}
S.update(json.load(open(sys.argv[1])))
W, H, M = S["W"], S["H"], S["B"]; INK, MUT, BG, CB, CD = S["ink"], S["muted"], S["bg"], S["cb"], S["cd"]; FT, FB, FN = (S["fonts"][k] for k in ("title", "body", "num"))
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
def path(pts, c, w): out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
def poly(pts, c, o): out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" fill-opacity="{o}"/>')
fit = lambda s, f, size, w, it=False: min(size, size * w / max(tw(s, f, size, it), 1))
def k(v): return f"{round(v / 1000) * 1000:,.0f}"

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
        if sp and sp["kind"] == "top": R(L, y, sp["w"], sp["t"], S["bar_col"] or INK); y += sp["t"] + sp["gap"]
        y0 = y; y += ts * .74
        for i, t in enumerate(tt): T(W / 2 if c else x, y, t, ts, FT, INK, "middle" if c else "start"); y += ts * 1.12
        y -= ts * 1.12
        if sp and sp["kind"] == "left": R(L, y0, sp["t"], y - y0 + ts * .04, INK)
        y += ts * .2
    ss = fit(S["sub"], FB, 27, aw, S["italic"]); y += ss + 13; T(W / 2 if c else x, y, S["sub"], ss, FB, MUT, "middle" if c else "start", it=S["italic"]); y += 8
    if measure: out = keep
    return y

def axes(x0, x1, top, base, vmax=1.05e6, size=18, ticks=(200000, 400000, 600000, 800000, 1000000), yrs=(1950, 1965, 1980, 1995, 2010, 2025)):
    X = lambda yr: x0 + (x1 - x0) * (yr - 1950) / 75; Y = lambda v: base - (base - top) * v / vmax
    for t in ticks:
        ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"{t:,}", size, FB, MUT, "end")
    T(x0 - 12, base + 6, "0", size, FB, MUT, "end")
    for yr in yrs: T(X(yr), base + 34, str(yr), size + 4, FN, INK, "start" if yr == 1950 else ("end" if yr == 2025 else "middle"))
    return X, Y

def endlab(x, y, size=27):
    T(x, y - size * .95, "Births", size, FN, CB); T(x, y - size * .95 + size * 1.0, "650,000", size * .93, FN, INK)
    T(x, y + size * 1.4, "Deaths", size, FN, CD); T(x, y + size * 2.35, "650,000", size * .93, FN, INK)

def area(y0, y1, mode="area"):
    a = S["asize"]; x0 = L + 104; x1 = Rr - 132; top = y0 + 34; base = y1 - 46; X, Y = axes(x0, x1, top, base)
    pb = [(X(y), Y(b[y])) for y in YEARS]; pd = [(X(y), Y(d[y])) for y in YEARS]
    if mode == "step":
        st = lambda p: [q for i, (x, y) in enumerate(p) for q in (([(x, p[i - 1][1])] if i else []) + [(x, y)])]; pb, pd = st(pb), st(pd)
    if mode in ("area", "step"):
        poly([(x0, base)] + pb + [(x1, base)], CB, S["fb"]); poly([(x0, base)] + pd + [(x1, base)], CD, S["fd"])
    if mode == "gap":
        for i in range(75):
            g0, g1 = B[i] - X_[i], B[i + 1] - X_[i + 1]; xa, xb = X(YEARS[i]), X(YEARS[i + 1]); t = g0 / (g0 - g1) if g0 * g1 < 0 else None
            for t0, t1 in ([(0, t), (t, 1)] if t else [(0, 1)]):
                P = lambda v, q: v[i] + (v[i + 1] - v[i]) * q; m = (t0 + t1) / 2; col = CB if g0 + (g1 - g0) * m > 0 else CD
                poly([(xa + (xb - xa) * t0, Y(P(B, t0))), (xa + (xb - xa) * t1, Y(P(B, t1))), (xa + (xb - xa) * t1, Y(P(X_, t1))), (xa + (xb - xa) * t0, Y(P(X_, t0)))], col, .30)
    R(x0, base, x1 - x0, 3, INK); path(pd, CD, S["lw"]); path(pb, CB, S["lw"])
    if S["annot"]:
        px, py = X(1964), Y(b[1964]); ln(px, Y(b[1964]) + 12, px, Y(d[1964]) - 9, INK, 2, "3 6"); dot(px, py, 8.5, CB, True)
        T(px + 18, py - 4, "1964: 1,015,000 births", a, FN, CB, halo=False)
        h = min(a * .88, 19, (Y(662000) - Y(786000)) / 2.75); gy = Y(786000) + h * .8
        for n, t in enumerate(("404,000", "more births", "than deaths")[:3 if Y(662000) - Y(786000) > 56 else 2]): T(px - 11, gy + n * h * 1.18, t, h, FN, INK, "end")
        qx, qy = X(1976), Y(d[1976]); dot(qx, qy, 8, INK, True); ln(qx, qy + 10, qx, qy + 74, INK, 2, "3 6")
        T(qx, qy + 74 + a, "1976: deaths edge past", a * .95, FN, INK, "middle"); T(qx, qy + 74 + a * 2.1, "births, by 5,000", a * .95, FN, INK, "middle")
        T(X(2012) - 4, Y(b[2012]) - 16, "2012: 813,000", a * .95, FN, CB, "middle")
    dot(x1, Y(650000), 8.5, INK); endlab(x1 + 18, Y(650000))

def net(y0, y1):
    """births minus deaths, one column a year"""
    a = S["asize"]; x0 = L + 104; x1 = Rr; top = y0 + 44; base = y1 - 92; vmax = 420000; X = lambda i: x0 + (x1 - x0) * i / 76; Y = lambda v: base - (base - top) * v / vmax; bw = (x1 - x0) / 76
    for t in (100000, 200000, 300000, 400000): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"+{t:,}", 18, FB, MUT, "end")
    T(x0 - 12, base + 6, "0", 18, FB, MUT, "end")
    for i, y in enumerate(YEARS):
        v = B[i] - X_[i]
        if v >= 0: R(X(i) + 1.2, Y(v), bw - 2.4, base - Y(v), CB)
        else: R(X(i) + 1.2, base, bw - 2.4, Y(v) - base, CD)
    ln(x0, base, x1, base, INK, 2.5)
    for yr in (1950, 1965, 1980, 1995, 2010, 2025): T(X(yr - 1950) + bw / 2, base + 72, str(yr), 22, FN, INK, "start" if yr == 1950 else ("end" if yr == 2025 else "middle"))
    T(X(15) + 22, Y(404000) + 14, "1964: 404,000 more", a, FN, CB); T(X(15) + 22, Y(404000) + 14 + a * 1.2, "births than deaths", a, FN, CB)
    T(X(62), Y(b[2011] - d[2011]) - 16, "2011: +256,000", a, FN, CB, "middle")
    T(x1, base + 38, "Below the line: more deaths than births (1976, 2020, 2023, 2025)", 18, FN, CD, "end")

def mirror(y0, y1):
    a = S["asize"]; x0 = L + 104; x1 = Rr; mid = (y0 + y1) / 2 + 10; hh = (y1 - y0) / 2 - 34; n = 76; bw = (x1 - x0) / n; sc = hh / 1.03e6
    for t in (500000, 1000000):
        for s in (-1, 1): ln(x0, mid + s * (t * sc + 14), x1, mid + s * (t * sc + 14), S["grid"], 1.5, "2 7"); T(x0 - 12, mid + s * (t * sc + 14) + 6, f"{t:,}", 18, FB, MUT, "end")
    for i in range(n): R(x0 + i * bw + 1, mid - 14 - B[i] * sc, bw - 2, B[i] * sc, CB); R(x0 + i * bw + 1, mid + 14, bw - 2, X_[i] * sc, CD)
    for yr in (1950, 1965, 1980, 1995, 2010, 2025): T(x0 + (yr - 1950 + .5) * bw, mid + 7, str(yr), 19, FN, INK, "start" if yr == 1950 else ("end" if yr == 2025 else "middle"))
    T(x0 + 24 * bw, mid - 14 - 860000 * sc, "Births", a * 1.5, FN, CB); T(x0 + 24 * bw, mid + 14 + 860000 * sc, "Deaths", a * 1.5, FN, CD)
    T(x1, mid - 14 - 860000 * sc, "2025: 650,000", a, FN, INK, "end"); T(x1, mid + 14 + 860000 * sc, "2025: 650,000", a, FN, INK, "end")

KY = (1955, 1964, 1976, 1995, 2012, 2025)
def key(x, y, size=24):
    for n, c in (("Births", CB), ("Deaths", CD)): R(x, y - size * .8, size * .85, size * .85, c); x += size * .85 + 10; T(x, y, n, size, FN); x += tw(n, FN, size) + 34
def cols(y0, y1):
    key(L, y0 + 30); top = y0 + 84; base = y1 - 48; sc = (base - top) / 1.02e6; gw = (Rr - L) / 6; bw = gw * .40
    for i, y in enumerate(KY):
        gx = L + i * gw + gw * .08
        for j, (v, c) in enumerate(((b[y], CB), (d[y], CD))):
            R(gx + j * (bw + 4), base - v * sc, bw, v * sc, c); T(gx + j * (bw + 4) + bw / 2, base - v * sc - 9, f"{round(v / 1000):,}k", fit("1,015k", FN, 21, bw + 2), FN, INK, "middle")
        T(gx + bw + 2, base + 36, str(y), 25, FN, INK, "middle")
    R(L, base, Rr - L, 3, INK)
def dumbbell(y0, y1):
    key(L, y0 + 30); ys = (1955, 1964, 1970, 1976, 1985, 1995, 2005, 2012, 2020, 2025); x0 = L + 92; x1 = Rr - 96; top = y0 + 92; base = y1 - 44; X = lambda v: x0 + (x1 - x0) * (v - 5e5) / 5.4e5; rh = (base - top) / len(ys)
    for t in (500000, 600000, 700000, 800000, 900000, 1000000): ln(X(t), top - 14, X(t), base, S["grid"], 1.5, "2 7"); T(X(t), base + 30, f"{t:,}", 17, FB, MUT, "middle")
    for i, y in enumerate(ys):
        cy = top + rh * (i + .5); T(L, cy + 9, str(y), 26, FN); p, q = X(b[y]), X(d[y]); out.append(f'<line x1="{p:.1f}" y1="{cy:.1f}" x2="{q:.1f}" y2="{cy:.1f}" stroke="{CB if b[y] > d[y] else CD}" stroke-opacity=".35" stroke-width="13"/>')
        dot(q, cy, 13, CD); dot(p, cy, 13, CB) if abs(p - q) > 6 else out.append(f'<path d="M{p:.1f} {cy - 13:.1f} A13 13 0 0 0 {p:.1f} {cy + 13:.1f} Z" fill="{CB}"/>')
        lo, hi = sorted((p, q)); T(hi + 24, cy + 8, f"{'+' if b[y] >= d[y] else '-'}{k(abs(b[y] - d[y]))}" if abs(b[y] - d[y]) >= 1000 else "level", 21, FN, MUT)
def multiples(y0, y1):
    g = 34; ph = (y1 - y0 - g) / 2; x0 = L + 104; x1 = Rr - 10
    for j, (n, v, o, c) in enumerate((("Births", B, X_, CB), ("Deaths", X_, B, CD))):
        top = y0 + j * (ph + g) + 46; base = y0 + j * (ph + g) + ph - 34; X = lambda yr: x0 + (x1 - x0) * (yr - 1950) / 75; Y = lambda q: base - (base - top) * q / 1.05e6
        for t in (500000, 1000000): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"{t:,}", 18, FB, MUT, "end")
        poly([(x0, base)] + [(X(y), Y(q)) for y, q in zip(YEARS, v)] + [(x1, base)], c, .22); path([(X(y), Y(q)) for y, q in zip(YEARS, o)], "#A3978A", 2.5); path([(X(y), Y(q)) for y, q in zip(YEARS, v)], c, S["lw"]); R(x0, base, x1 - x0, 2.5, INK); dot(x1, Y(v[-1]), 9, c)
        T(x0, top - 14, n, 32, FN, c); T(x1, top - 14, "2025: 650,000", 25, FN, INK, "end")
        if j == 0: dot(X(1964), Y(b[1964]), 7, c, True); T(X(1964) + 16, Y(b[1964]) + 4, "1964: 1,015,000", 20, FN, c)
        for yr in (1950, 1975, 2000, 2025): T(X(yr), base + 28, str(yr), 20, FN, INK, "start" if yr == 1950 else ("end" if yr == 2025 else "middle"))
def ratio(y0, y1):
    """births for every 100 deaths"""
    a = S["asize"]; x0 = L + 66; x1 = Rr - 120; top = y0 + 46; base = y1 - 46; r = {y: 100 * b[y] / d[y] for y in YEARS}; X = lambda yr: x0 + (x1 - x0) * (yr - 1950) / 75; Y = lambda q: base - (base - top) * q / 172
    for t in (50, 150): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7")
    for t in (0, 50, 100, 150): T(x0 - 12, Y(t) + 6, str(t), 19, FB, MUT, "end")
    poly([(x0, Y(100))] + [(X(y), Y(max(r[y], 100))) for y in YEARS] + [(x1, Y(100))], CB, .22); path([(X(y), Y(r[y])) for y in YEARS], CB, S["lw"])
    ln(x0, Y(100), x1, Y(100), INK, 3); T(x0 + 8, Y(100) + a + 12, "100 = one birth for every death", a, FN, INK); R(x0, base, x1 - x0, 2, MUT)
    dot(X(1964), Y(r[1964]), 8, CB, True); T(X(1964) + 18, Y(r[1964]) + 2, f"1964: {r[1964]:.0f} births for every 100 deaths", a, FN, CB)
    T(X(2011), Y(r[2011]) - 16, f"2011: {r[2011]:.0f}", a, FN, CB, "middle"); dot(x1, Y(r[2025]), 10, CD); T(x1 + 18, Y(100) - 8, "2025", 24, FN, MUT); T(x1 + 18, Y(100) + 24, f"{r[2025]:.0f}", 34, FN, CD)
    for yr in (1950, 1965, 1980, 1995, 2010, 2025): T(X(yr), base + 34, str(yr), 22, FN, INK, "start" if yr == 1950 else ("end" if yr == 2025 else "middle"))
def scatter(y0, y1):
    """births across, deaths up, one dot a year joined in time order; the diagonal = level"""
    a = S["asize"]; side = min(Rr - L - 110, y1 - y0 - 136); x0 = L + 104; base = y1 - 84; top = base - side; x1 = Rr - 10; lo, hx, hy = 5e5, 1.05e6, 7.5e5
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hx - lo); Y = lambda v: base - (base - top) * (v - lo) / (hy - lo)
    for t in (500000, 600000, 700000): ln(x0, Y(t), x1, Y(t), S["grid"], 1.5, "2 7"); T(x0 - 12, Y(t) + 6, f"{t:,}", 18, FB, MUT, "end")
    for t in (500000, 600000, 700000, 800000, 900000, 1000000): T(X(t), base + 30, f"{t:,}", 18, FB, MUT, "start" if t == 500000 else "middle")
    T(x0, top - 16, "Deaths a year", a, FN, CD); T(x1, base + 64, "Births a year", a, FN, CB, "end"); ln(x0, base, x1, base, INK, 2)
    poly([(X(lo), Y(lo)), (X(hy), Y(hy)), (X(lo), Y(hy))], CD, .16); ln(X(lo), Y(lo), X(hy), Y(hy), INK, 2.5, "3 6")
    T(x0 + 14, Y(7.2e5), "More deaths", a, FN, CD); T(x0 + 14, Y(7.2e5) + a * 1.15, "than births", a, FN, CD)
    pts = [(X(b[y]), Y(d[y])) for y in YEARS]; path(pts, CB, 4)
    for y, (x, q) in zip(YEARS, pts): dot(x, q, 5, CB)
    for y, dx, dy, an in ((1950, 14, 24, "start"), (1964, 0, 34, "middle"), (1976, 14, -14, "start"), (2012, 0, 34, "middle"), (2025, -16, 24, "end")):
        x, q = X(b[y]), Y(d[y]); dot(x, q, 10, CD if y in (1976, 2025) else CB); T(x + dx, q + dy, str(y), a * 1.1, FN, INK, an, halo=True)
def rows(y0, y1):
    """pairs of rows: deaths fixed at 100 squares, births as many as there were for them"""
    ys = (1964, 1990, 2012, 2025); a = S["asize"]; rh = (y1 - y0) / 4; c = (Rr - L) / 56; q = c * .80
    for i, y in enumerate(ys):
        v = round(100 * b[y] / d[y]); t = y0 + i * rh + 12; T(L, t + 28, str(y), 38, FN); T(L + 104, t + 26, f"{v} births", a * 1.15, FN, CB); w = tw(f"{v} births", FN, a * 1.15); T(L + 104 + w + 8, t + 26, "for every 100 deaths", a, FB, MUT)
        for j in range(v): R(L + (j // 3) * c, t + 46 + (j % 3) * c, q, q, CB)
        for j in range(100): R(L + (j // 3) * c, t + 46 + 3.6 * c + (j % 3) * c, q, q, CD)
def stripes(y0, y1):
    a = S["asize"]; top = y0 + 46; base = y1 - 44; w = (Rr - L) / 76; mix = lambda c, t: "#" + "".join(f"{round(int(c[i:i+2],16)*t+255*(1-t)):02X}" for i in (1, 3, 5))
    fam = S.get("steps", ["#B5CBE6", "#7C9FD6", "#3A6FC4", "#17458F"])
    for i, y in enumerate(YEARS):
        g = B[i] - X_[i]; c = CD if g < 0 else fam[0 if g < 5e4 else 1 if g < 1.25e5 else 2 if g < 2.5e5 else 3]; R(L + i * w, top, w + .4, base - top, c)
    for y, t in ((1964, "1964: 404,000 more births"), (2011, "2011: 256,000 more")): x = L + (y - 1950 + .5) * w; ln(x, top - 12, x, top, INK, 2.5); T(x, top - 18, t, a, FN, INK, "middle")
    for yr in (1950, 1965, 1980, 1995, 2010, 2025): T(L + (yr - 1950 + .5) * w, base + 34, str(yr), 23, FN, INK, "start" if yr == 1950 else ("end" if yr == 2025 else "middle"))
def stripekey(y0, y1):
    fam = S.get("steps", ["#B5CBE6", "#7C9FD6", "#3A6FC4", "#17458F"]); kx = L; sz = 21
    for c, t in ((CD, "More deaths"), (fam[0], "Under 50,000 more births"), (fam[1], "50,000-125,000"), (fam[2], "125,000-250,000"), (fam[3], "Over 250,000")): R(kx, y1 - 22, sz, sz, c); T(kx + sz + 7, y1 - 4, t, 18, FN, INK); kx += sz + 7 + tw(t, FN, 18) + 16
    stripes(y0, y1 - 52)
def decades(y0, y1):
    g = [(f"{s}s" if s < 2020 else "2020-25", sum(b[y] - d[y] for y in range(s, min(s + 10, 2026))) / (10 if s < 2020 else 6)) for s in range(1950, 2030, 10)]; top = y0 + 26; rh = (y1 - top) / 8; x0 = L + 150; sc = (Rr - x0 - 130) / max(v for _, v in g)
    for i, (n, v) in enumerate(g):
        cy = top + rh * (i + .5); T(L, cy + 10, n, 28, FN); R(x0, cy - rh * .31, v * sc, rh * .62, CD if i == 7 else CB); T(x0 + v * sc + 14, cy + 10, f"{round(v / 1000) * 1000:,}", 28, FN, CD if i == 7 else INK)
    ln(x0, top, x0, y1, INK, 2.5)
def circles(y0, y1):
    ys = (1964, 2025); a = S["asize"]; cw = (Rr - L) / 2; r0 = min(cw * .235, (y1 - y0 - 170) * .44); kk = r0 / (1014672 ** .5); cy = y0 + 96 + r0
    for i, y in enumerate(ys):
        cx = L + cw * (i + .5); rb, rd = kk * b[y] ** .5, kk * d[y] ** .5; T(cx, y0 + 50, str(y), 46, FN, INK, "middle"); gap = 6; x1_ = cx - (rb + rd + gap) / 2 + 0
        for x, r, c, n, v in ((cx - rd - gap / 2 - (rb - rd) / 2 + 0, rb, CB, "births", b[y]), (cx + rb + gap / 2 - (rb - rd) / 2, rd, CD, "deaths", d[y])):
            yy = cy + r0 - r; out.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="{c}"/>'); T(x, yy + 2, k(v), fit("1,015,000", FN, 30, 2 * r * .82), FN, "#FFFFFF", "middle"); T(x, yy + 30, n, 23, FN, "#FFFFFF", "middle")
        T(cx, cy + r0 + 52, "404,000 more births" if y == 1964 else "Level, within 1,000", a * 1.15, FN, CB if y == 1964 else CD, "middle")
def hero(y0, y1):
    hh = 132; cw = (Rr - L) / 2
    for i, (y, u, v) in enumerate(((1964, "1,015,000", "611,000"), (2025, "650,000", "650,000"))):
        x = L + i * cw + (14 if i else 0); T(x, y0 + 36, str(y), 27, FN, MUT)
        for j, (n, t, c) in enumerate((("births", u, CB), ("deaths", v, CD))): T(x, y0 + 80 + j * 46, t, 44, FN, c); T(x + tw(t, FN, 44) + 12, y0 + 80 + j * 46, n, 25, FN, INK)
    ln(L + cw - 4, y0 + 14, L + cw - 4, y0 + 130, S["grid"], 2); area(y0 + hh + 10, y1)
def combo(y0, y1):
    """lines on top, births minus deaths underneath, same years"""
    h = (y1 - y0) * .60; area(y0, y0 + h, S.get("top", "area")); t0 = y0 + h + 34; T(L, t0 + 8, "Births minus deaths", 27, FN); x0 = L + 104; x1 = Rr - 132; top = t0 + 34; base = y1 - 24; sc = (base - top) / 4.2e5; w = (x1 - x0) / 75
    for t in (200000, 400000): ln(x0, base - t * sc, x1, base - t * sc, S["grid"], 1.5, "2 7"); T(x0 - 12, base - t * sc + 6, f"+{t:,}", 18, FB, MUT, "end")
    for i in range(76):
        g = B[i] - X_[i]; x = x0 + (i - .4) * w
        R(x, base - g * sc, w * .8, g * sc, CB) if g >= 0 else R(x, base, w * .8, max(-g * sc, 3), CD)
    ln(x0, base, x1, base, INK, 2.5); T(x1 + 18, base - 20, "2025:", 22, FN, MUT); T(x1 + 18, base + 6, "level", 24, FN, CD)
def rng(y0, y1):
    """one floating bar a year, from deaths up to births"""
    a = S["asize"]; x0 = L + 104; x1 = Rr - 132; top = y0 + 34; base = y1 - 46; X, Y = axes(x0, x1, top, base); w = (x1 - x0) / 75
    R(x0, base, x1 - x0, 3, INK)
    for i, y in enumerate(YEARS):
        u, v = Y(B[i]), Y(X_[i]); x = X(y) - w * .36; R(x, min(u, v), w * .72, max(abs(u - v), 4), CB if B[i] >= X_[i] else CD)
        if B[i] >= X_[i]: R(x, v - 2, w * .72, 5, CD)
    T(X(1970), Y(b[1964]) + 2, "Top of bar: births", a, FN, CB); T(X(1970), Y(b[1964]) + 2 + a * 1.2, "1,015,000 in 1964", a, FN, CB); T(X(1985), Y(545000), "Bottom of bar: deaths", a, FN, CD, "middle"); T(X(2012), Y(b[2012]) - 14, "813,000", a, FN, CB, "middle"); T(X(1985), Y(545000) + a * 1.25, "Purple dashes: more deaths than births", a * .9, FB, MUT, "middle")
    endlab(x1 + 18, Y(650000))
CH = {"scatter": scatter, "rows": rows, "stripes": stripekey, "decades": decades, "circles": circles, "hero": hero, "combo": combo, "range": rng, "area": area, "step": lambda p, q: area(p, q, "step"), "lines": lambda p, q: area(p, q, "lines"), "gap": lambda p, q: area(p, q, "gap"), "net": net, "mirror": mirror, "cols": cols, "dumbbell": dumbbell, "multiples": multiples, "ratio": ratio}
R(0, 0, W, H, BG); ft = footer(H - M)
if S["layout"] == "chart first":
    ty = ft - 50 - header(0, True); header(ty); CH[S["form"]](M - 24, ty - 46)
else:
    y = header(M); bot = ft - 26
    if S["take"]: s2 = fit(S["take"], FN, 27, Rr - L); T(L, bot - 4, S["take"], s2, FN); bot -= s2 + 28
    CH[S["form"]](y + 10, bot)
open(sys.argv[2], "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "\n".join(out) + "</svg>"); print("ok", sys.argv[2])
