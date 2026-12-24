#!/usr/bin/env python3
"""Rows of figures: UK factory (manufacturing) jobs as a share of all UK jobs, June 1978 vs September 2026 (ONS Workforce Jobs, JOBS02,
series JWR7 manufacturing and DYDC total, seasonally adjusted, released 15 Dec 2026; CEIC and ONS Labour market overview Dec 2026 check).
  python3 make.py SPEC.json OUT.svg
Copy of figures_africa_2026-12-09.py with the data swapped (same spec keys) + header "bar_left"/"dash" (te_headbar shapes).
Pictogram rule (formats.md): one figure = 500,000 jobs, counts rounded to the nearest whole figure, key printed."""
import sys, os, json, math, csv, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", ".."))
import te_logo, te_footer
from PIL import ImageFont
FET = os.path.join(HERE, "..", "..", "..", "data", "fetched", "figures-2026-12-24")
D = [  # label, manufacturing jobs, all jobs (UK workforce jobs, SA)
    ("1978", 6732e3, 26988e3),
    ("2026", 2486e3, 36743e3),
]
WHEN = {"1978": "June", "2026": "September"}
UNIT = 500e3
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "main": "#3A6FC4", "rest": "#D9CFBF",
     "second": "#1F2F63", "grid": "#D5CDBD", "accent": "#E8B83A",
     "fonts": {"title": ["DM Serif Display", 400], "body": ["DM Sans", 500], "num": ["DM Sans", 700]},
     "title": ["Factory jobs as a share of", "all UK jobs, 1978 vs 2026"], "tsize": 70, "title_mode": "lines", "title_align": "left",
     "sub": "One in four UK jobs was in a factory in 1978; today it is about one in 15", "show_title": True, "show_sub": True, "italic_sub": False,
     "takeaway": "Factories lost 4.2 million jobs while the UK added 9.8 million jobs in all", "take_pos": "title",
     "form": "rows", "per_line": 20, "footer": "rule_above", "logo": "full", "layout": "normal", "header": "bar_left", "bar_t": 5, "bar_gap": 44, "highlight": "none",
     "hl": "factory", "src": "Source: ONS Workforce Jobs by industry (JOBS02), seasonally adjusted, Dec 2026", "logo_h": 43, "name_main": "Manufacturing",
     "name_rest": "All other jobs", "radius": 0}
S.update(json.load(open(sys.argv[1]))); W, H, B = S["W"], S["H"], S["B"]
INK, MUT, MAIN, REST, BG = S["ink"], S["muted"], S["main"], S["rest"], S["bg"]
FT, FB, FN = S["fonts"]["title"], S["fonts"]["body"], S["fonts"]["num"]
_fc = {}
def tw(s, fam, wt, size, italic=False):
    k = (fam, wt, italic)
    if k not in _fc:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={200 if wt >= 600 else 80}" + (":slant=100" if italic else "")],
                           capture_output=True, text=True).stdout
        f = ImageFont.truetype(p, 200)
        try: f.set_variation_by_axes([wt])
        except Exception: pass
        _fc[k] = f
    return _fc[k].getlength(s) * size / 200
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, size, f=None, fill=None, anchor="start", italic=False, raw=False):
    f = f or FB
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-size="{size:.1f}" font-weight="{f[1]}" fill="{fill or INK}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + f'>{s if raw else esc(s)}</text>')
def R(x, y, w, h, fill, rx=0): out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"' + (f' rx="{rx}"' if rx else '') + '/>')
def person(x, y, h, fill):
    """simple Isotype figure, top-left x,y, height h, width 0.42h"""
    w = 0.42 * h; cx = x + w / 2; r = 0.115 * h
    out.append(f'<g fill="{fill}"><circle cx="{cx:.2f}" cy="{y + r:.2f}" r="{r:.2f}"/>'
               f'<rect x="{x:.2f}" y="{y + 0.27 * h:.2f}" width="{w:.2f}" height="{0.40 * h:.2f}" rx="{0.09 * h:.2f}"/>'
               f'<rect x="{cx - 0.125 * h:.2f}" y="{y + 0.60 * h:.2f}" width="{0.105 * h:.2f}" height="{0.40 * h:.2f}" rx="{0.03 * h:.2f}"/>'
               f'<rect x="{cx + 0.02 * h:.2f}" y="{y + 0.60 * h:.2f}" width="{0.105 * h:.2f}" height="{0.40 * h:.2f}" rx="{0.03 * h:.2f}"/></g>')
def bn(v): return f"{v / 1e6:.1f}m"
def pct(a, w): return f"{100 * a / w:.1f}%"
def ylab(l): return l
def on(fill):
    c = fill.lstrip("#"); r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4)); return "#FFFFFF" if 0.299 * r + 0.587 * g + 0.114 * b < 150 else INK

# ---------------- footer ----------------
L, Rr = B, W - B
def draw_footer(bottom):
    lh = S["logo_h"]; src = S["src"]
    if S["logo"] == "full":
        svg, top = te_footer.footer(S["footer"], L, Rr, bottom, src, h=lh, size=15, ink=INK, muted=MUT, font=FB[0], italic=S["italic_sub"], bleed_right=W)
        out.append(svg); return top
    if S["logo"] == "text":   # words only (user 8 Dec 13:30): the stacked words alone, rule above
        hh = lh * 1.2; top = bottom - hh; ry = top - 10
        R(L, ry, Rr - L, 2.4, INK); out.append(te_logo.logo(Rr, top - 0.07 * hh, hh, mark=False))
        T(L, bottom - 6, src, 15, FB, MUT, italic=S["italic_sub"]); return ry
    ry = bottom - 34; R(L, ry, Rr - L, 2.4, INK); T(L, bottom - 6, src, 15, FB, MUT, italic=S["italic_sub"]); return ry   # no logo: source stays

# ---------------- header block (title, sub, takeaway) ----------------
def title_block(y, measure=False):
    """draws from top y, returns bottom y"""
    global out
    keep = out
    if measure: out = []
    aw = Rr - L; al = S["title_align"]; ax = L if al == "left" else W / 2; anc = "start" if al == "left" else "middle"
    BARX = None
    if S["header"] == "dash": R(L, y, 96, S.get("bar_t", 9), INK); y += S.get("bar_t", 9) + 26
    if S["header"] == "bar_left" and S["show_title"] and al == "left":
        BARX = L; ax = L + S.get("bar_t", 5) + S.get("bar_gap", 44); aw = Rr - ax; ybar = y
    if S["header"] == "redrule": R(L, y, aw, 3, S["accent"]); R(L, y, 54, 12, S["accent"]); y += 34
    elif S["header"] == "shortbar": R(L, y, 72, 9, MAIN); y += 32
    elif S["header"] == "goldrule": R(L, y, aw, 3, S.get("third", S["accent"])); y += 26
    if S["show_title"]:
        lines = [" ".join(S["title"])] if S["title_mode"] == "full" else S["title"]; ts = S["tsize"] if S["title_mode"] != "full" else 96
        while max(tw(t, FT[0], FT[1], ts) for t in lines) > aw: ts -= 1
        y += ts * 0.80
        for t in lines:
            hl = S["hl"]; s = esc(t)
            if S["highlight"] != "none" and hl in t:
                pre = t[:t.index(hl)]; x0 = (ax if al == "left" else ax - tw(t, FT[0], FT[1], ts) / 2) + tw(pre, FT[0], FT[1], ts); wd = tw(hl, FT[0], FT[1], ts)
                if S["highlight"] == "marker": R(x0 - 5, y - ts * 0.36, wd + 10, ts * 0.46, S["accent"])
                elif S["highlight"] == "color": s = esc(pre) + f'<tspan fill="{MAIN}">{esc(hl)}</tspan>' + esc(t[t.index(hl) + len(hl):])
                elif S["highlight"] == "italic": s = esc(pre) + f'<tspan font-style="italic">{esc(hl)}</tspan>' + esc(t[t.index(hl) + len(hl):])
            T(ax, y, s, ts, FT, INK, anc, raw=True); y += ts * 1.13
        y -= ts * 1.13; y += ts * 0.24
        if BARX is not None: R(BARX, ybar + ts * 0.06, S.get("bar_t", 5), y - ybar - ts * 0.06, INK)
    if S["show_sub"]:
        ss = 26
        while tw(S["sub"], FB[0], FB[1], ss, S["italic_sub"]) > aw: ss -= 1
        y += ss + 12; T(ax, y, S["sub"], ss, FB, MUT, anc, italic=S["italic_sub"]); y += 8
    if S["take_pos"] == "title" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > aw: s2 -= 0.5
        y += s2 + 16; T(ax, y, S["takeaway"], s2, FN, INK, anc); y += 8
    if measure: out = keep
    return y

# ---------------- charts ----------------
N = [(lab, round(a / UNIT), round(w / UNIT), a, w) for lab, a, w in D]
def key_line(x, y, size=21, fig=True, unit="One figure = 500,000 jobs"):
    h = size * 1.7
    if fig: person(x, y - h * 0.82, h, MAIN); x += 0.42 * h + 9
    else: R(x, y - size * 0.78, size * 0.85, size * 0.85, MAIN, S["radius"]); x += size * 0.85 + 9
    T(x, y, S["name_main"], size, FN); x += tw(S["name_main"], FN[0], FN[1], size) + 30
    if fig: person(x, y - h * 0.82, h, REST); x += 0.42 * h + 9
    else: R(x, y - size * 0.78, size * 0.85, size * 0.85, REST, S["radius"]); x += size * 0.85 + 9
    T(x, y, S["name_rest"], size, FN); x += tw(S["name_rest"], FN[0], FN[1], size) + 30
    if unit:
        if x + tw(unit, FB[0], FB[1], size - 1, S["italic_sub"]) <= Rr: T(Rr, y, unit, size - 1, FB, MUT, "end", italic=S["italic_sub"])
        else: T(L, y + size + 12, unit, size - 1, FB, MUT, italic=S["italic_sub"]); return y + size + 12
    return y
def row_label(y, lab, a, w, big=40):
    """year left, jobs in the middle, share right; baseline y"""
    T(L, y, lab, big, FN); x = L + tw(lab, FN[0], FN[1], big) + 16
    mid = f"{bn(a)} factory jobs out of {bn(w)} ({WHEN[lab]})"
    sh = pct(a, w); shw = tw(sh, FN[0], FN[1], big)
    ms = 22
    while x + tw(mid, FB[0], FB[1], ms, S["italic_sub"]) > Rr - shw - 18: ms -= 0.5
    T(x, y, mid, ms, FB, MUT, italic=S["italic_sub"]); T(Rr, y, sh, big, FN, MAIN, "end")

def chart_rows(y0, y1, sym="person"):
    P = S["per_line"]; aw = Rr - L; ky = y0 + 30; ky = key_line(L, ky, 21, sym == "person", "One figure = 500,000 jobs (rounded)" if sym == "person" else "One dot = 500,000 jobs (rounded)") + 26
    lines = [math.ceil(nw / P) for _, na, nw, _, _ in N]; pitch = aw / P
    fh = pitch * 0.80 / 0.42 if sym == "person" else pitch * 0.80; vg = fh * 0.16 if sym == "person" else pitch * 0.2; labh = 58
    def total(fh): return sum(labh + l * (fh + vg) for l in lines)
    avail = y1 - ky - 20
    while total(fh) + 2 * 26 > avail: fh *= 0.985; vg = fh * 0.16 if sym == "person" else fh * 0.25
    fw = fh * 0.42 if sym == "person" else fh
    gap = min(70, (avail - total(fh)) / 2); y = ky + (avail - total(fh) - 2 * gap) / 2
    for (lab, na, nw, a, w), ln in zip(N, lines):
        row_label(y + 42, lab, a, w); y += labh
        for i in range(nw):
            cx = L + (i % P) * pitch + (pitch - fw) / 2 - (pitch - fw) / 2; cy = y + (i // P) * (fh + vg)   # flush left
            fill = MAIN if i < na else REST
            if sym == "person": person(cx, cy, fh, fill)
            else: out.append(f'<circle cx="{cx + fw / 2:.2f}" cy="{cy + fh / 2:.2f}" r="{fw / 2:.2f}" fill="{fill}"/>')
        y += ln * (fh + vg) + gap
    print("figures:", [(lab, na, nw, round(a / UNIT, 2), round(w / UNIT, 2)) for lab, na, nw, a, w in N], "total", sum(n[2] for n in N))

def chart_grid100(y0, y1):
    aw = Rr - L; g = 44; cw = (aw - 2 * g) / 3; ky = key_line(L, y0 + 30, 21, False, "Each square of 100 dots = all UK jobs that year") + 30
    pitch = cw / 10; top = ky + max(0, (y1 - ky - (cw + 150)) / 2)
    for k, (lab, na, nw, a, w) in enumerate(N):
        x = L + k * (cw + g); n = round(100 * a / w)
        T(x, top + 34, lab, 34, FN)
        for i in range(100):
            cx = x + (i % 10) * pitch + pitch / 2; cy = top + 56 + (i // 10) * pitch + pitch / 2
            out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{pitch * 0.38:.2f}" fill="{MAIN if i < n else REST}"/>')
        yb = top + 56 + cw + 46; T(x, yb, pct(a, w), 44, FN, MAIN); T(x, yb + 30, f"{bn(a)} of {bn(w)}", 20, FB, MUT, italic=S["italic_sub"])
        T(x, yb + 56, f"{n} dots in 100", 19, FB, MUT, italic=S["italic_sub"])

def chart_bars(y0, y1):
    aw = Rr - L; ky = key_line(L, y0 + 30, 21, False, "Bars drawn to one scale") + 20; wmax = max(n[4] for n in N); bh = min(170, (y1 - ky - 3 * 62 - 2 * 30) / 3)
    y = ky + max(0, (y1 - ky - 3 * (62 + bh) - 60) / 2)
    for lab, na, nw, a, w in N:
        row_label(y + 44, lab, a, w); y += 62; wa = aw * a / wmax; ww = aw * w / wmax
        R(L, y, ww, bh, REST, S["radius"]); R(L, y, wa, bh, MAIN, S["radius"])
        if wa > 120: T(L + 14, y + bh / 2 + 9, bn(a), 26, FN, on(MAIN))
        T(L + ww - 14, y + bh / 2 + 9, bn(w), 26, FN, on(REST), "end"); y += bh + 30
    print("bar scale px per bn:", round(aw / wmax * 1e9, 3))

def chart_cols(y0, y1):
    aw = Rr - L; ky = key_line(L, y0 + 30, 21, False, "Columns drawn to one scale, from zero") + 20; wmax = max(n[4] for n in N)
    base = y1 - 92; hmax = base - ky - 64; cw = aw / 3 * 0.62; g = (aw - 3 * cw) / 2
    for k, (lab, na, nw, a, w) in enumerate(N):
        x = L + k * (cw + g); hw = hmax * w / wmax; ha = hmax * a / wmax
        R(x, base - hw, cw, hw, REST, S["radius"]); R(x, base - ha, cw, ha, MAIN, S["radius"])
        T(x + cw / 2, base - hw - 14, bn(w), 28, FN, INK, "middle")
        if ha > 44: T(x + cw / 2, base - ha / 2 + 10, bn(a), 26, FN, on(MAIN), "middle")
        else: T(x + cw + 10, base - 10, bn(a), 22, FN, MAIN)
        T(x + cw / 2, base + 40, lab, 34, FN, INK, "middle"); T(x + cw / 2, base + 74, pct(a, w) + " in factories", 23, FN, MAIN, "middle")
    R(L, base, aw, 3, INK)

def _ann(fn):
    r = {}
    for row in csv.reader(open(os.path.join(FET, fn))):
        if len(row) == 2 and row[0].isdigit(): r[int(row[0])] = float(row[1]) * 1e3
    return r
def series():
    m, t = _ann("04-generator"), _ann("01-generator")
    return [(y, m[y], t[y]) for y in sorted(m) if y in t]

def chart_line(y0, y1):
    """manufacturing share of all jobs, every year (June figures) 1978-2025, then Sep 2026"""
    ser = [(y, a, w) for y, a, w in series() if y < 2026] + [(2026.25, D[1][1], D[1][2])]
    aw = Rr - L - 76; base = y1 - 50; top = y0 + 70; vmax = 30.0; y0_, y1_ = 1978, 2026.25
    X = lambda yr: L + 64 + aw * (yr - y0_) / (y1_ - y0_); Y = lambda v: base - (base - top) * v / vmax
    for gv in (10, 20, 30):
        out.append(f'<line x1="{L + 64}" y1="{Y(gv):.1f}" x2="{Rr}" y2="{Y(gv):.1f}" stroke="{S["grid"]}" stroke-width="1.5" stroke-dasharray="2 7"/>'); T(L + 52, Y(gv) + 6, f"{gv}%", 18, FB, MUT, "end")
    pts = " ".join(f"{X(y):.1f},{Y(100 * a / w):.1f}" for y, a, w in ser)
    out.append(f'<polygon points="{X(y0_):.1f},{base} {pts} {X(y1_):.1f},{base}" fill="{S.get("fill", REST)}"/>')
    out.append(f'<polyline points="{pts}" fill="none" stroke="{MAIN}" stroke-width="6" stroke-linejoin="round"/>')
    R(L + 64, base, Rr - L - 64, 3, INK)
    for yr in (1978, 1990, 2000, 2010, 2026): T(X(yr if yr != 2026 else y1_), base + 34, str(yr), 22, FB, MUT, "start" if yr == 1978 else ("end" if yr == 2026 else "middle"))
    for (lab, a, w), xx, anc in ((D[0], X(y0_), "start"), (D[1], X(y1_), "end")):
        v = 100 * a / w; out.append(f'<circle cx="{xx:.1f}" cy="{Y(v):.1f}" r="10" fill="{MAIN}"/>')
        dx = 6 if anc == "start" else -6
        T(xx + dx, Y(v) - 46, pct(a, w), 40, FN, MAIN, anc); T(xx + dx, Y(v) - 20, f"{bn(a)} of {bn(w)} jobs", 19, FB, MUT, anc, italic=S["italic_sub"])
    T(Rr, top - 30, "Factory jobs as a share of all UK jobs, every year", 20, FB, MUT, "end", italic=S["italic_sub"])

def chart_pies(y0, y1):
    aw = Rr - L; ky = key_line(L, y0 + 30, 21, False, "Circle area = all UK jobs") + 10; wmax = max(n[4] for n in N)
    rs = [math.sqrt(w / wmax) for *_, w in N]; g = 30; k = min((aw - 2 * g) / (2 * sum(rs)), (y1 - ky - 150) / 2); cy = ky + (y1 - ky - 120) / 2 + 10; x = L; chk = []
    for (lab, na, nw, a, w), r0 in zip(N, rs):
        r = k * r0; cx = x + r; x += 2 * r + g; sh = a / w; ang = 2 * math.pi * sh
        out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{REST}"/>')
        x1 = cx + r * math.sin(ang); y1_ = cy - r * math.cos(ang)
        out.append(f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy - r:.2f} A{r:.2f},{r:.2f} 0 {1 if sh > 0.5 else 0} 1 {x1:.2f},{y1_:.2f} Z" fill="{MAIN}"/>')
        chk.append(round(math.pi * r * r / w * 1e9, 4)); yb = cy + k + 44
        T(cx, yb, lab, 30, FN, INK, "middle"); T(cx, yb + 40, pct(a, w), 36, FN, MAIN, "middle")
        s3 = 19 if r > 90 else 16; T(cx, yb + 66, f"{bn(a)} of {bn(w)}", s3, FB, MUT, "middle", italic=S["italic_sub"])
    print("pie area per bn people (must match):", chk)

def chart_ratio(y0, y1):
    aw = Rr - L; ky = key_line(L, y0 + 30, 21, True, "") + 10; rat = [(lab, round(w / a), a, w) for lab, a, w in D]; bh = (y1 - ky - 20) / 3
    for k, (lab, n, a, w) in enumerate(rat):
        nmax = max(r[1] for r in rat); pitch = (aw * 0.62) / nmax; fh = min(bh - 74, 150, pitch * 0.84 / 0.42)   # one figure size on every row
        y = ky + k * bh + max(0, (bh - 74 - fh) / 2); T(L, y + 50, lab, 34, FN)
        T(Rr, y + 50, f"about 1 in {n}", 40, FN, MAIN, "end"); fy = y + 66
        for i in range(n): person(L + i * pitch, fy, fh, MAIN if i == 0 else REST)
        T(Rr, fy + fh * 0.45, pct(a, w), 30, FN, INK, "end"); T(Rr, fy + fh * 0.45 + 30, f"{bn(a)} of {bn(w)} jobs", 19, FB, MUT, "end", italic=S["italic_sub"])
    print("ratios all/manufacturing:", [(lab, round(w / a, 2)) for lab, a, w in D])

CH = {"rows": chart_rows, "dots": lambda a, b: chart_rows(a, b, "dot"), "grid100": chart_grid100, "bars": chart_bars, "cols": chart_cols,
      "line": chart_line, "pies": chart_pies, "ratio": chart_ratio}

# ---------------- assemble ----------------
ftop = draw_footer(H - B)
if S["layout"] == "chart first":   # chart on top, one-line headline + subheading in a block above the source (no takeaway)
    S["take_pos"] = "none"; hb = title_block(0, measure=True); ty = ftop - 64 - hb; title_block(ty)
    CH[S["form"]](B - 10, ty - 56)
else:
    y = title_block(B)
    bottom = ftop - 26
    if S["take_pos"] == "chart" and S["takeaway"]:
        s2 = 26
        while tw(S["takeaway"], FN[0], FN[1], s2) > Rr - L: s2 -= 0.5
        T(L, bottom, S["takeaway"], s2, FN); bottom -= s2 + 26
    CH[S["form"]](y + 14, bottom)
out.append("</svg>"); open(sys.argv[2], "w").write("\n".join(out)); print("ok", sys.argv[2])
