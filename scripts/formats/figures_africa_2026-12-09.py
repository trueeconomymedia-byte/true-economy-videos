#!/usr/bin/env python3
"""Rows of figures: Africa's share of the world's people, 1950 / 2026 / 2050 (UN World Population Prospects 2024, medium variant).
  python3 figures_africa_2026-12-09.py SPEC.json OUT.svg
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. spec keys (all optional): W H B bg ink muted main rest second
grid fonts{title,body,num:[family,weight]} title[lines] tsize title_mode(lines|full) title_align sub show_title show_sub takeaway
take_pos(chart|title|none) form per_line footer(variant) logo(full|text|none) layout(normal|chart first) header highlight hl accent
italic_sub. Forms: rows, dots, grid100, bars, cols, area, line, pies, ratio.
Pictogram rule (formats.md): one figure = 250 million people, counts rounded to the nearest whole figure, key printed."""
import sys, os, json, math, csv, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import te_logo, te_footer
from PIL import ImageFont

# ---- verified data (UN WPP 2024 via OWID csv; INED / Worldometer second source) ----
D = [  # label, Africa, World (people)
    ("1950", 227776420, 2493092852),
    ("2026", 1584985258, 8300678396),
    ("2050", 2466647620, 9664378585),
]
UNIT = 250e6
S = {"W": 1080, "H": 1350, "B": 56, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "main": "#3670D0", "rest": "#C4BFB6",
     "second": "#22387F", "grid": "#CFC8B8", "accent": "#F0C33A",
     "fonts": {"title": ["Liberation Serif", 700], "body": ["Lora", 500], "num": ["Lora", 700]},
     "title": ["By 2050, one in four", "people will be African"], "tsize": 76, "title_mode": "lines", "title_align": "left",
     "sub": "The world's people in 1950, today and 2050", "show_title": True, "show_sub": True, "italic_sub": True,
     "takeaway": "From now to 2050, Africa adds about 880 million people; everywhere else, about 480 million.", "take_pos": "chart",
     "form": "rows", "per_line": 20, "footer": "divider", "logo": "full", "layout": "normal", "header": "plain", "highlight": "none",
     "hl": "one in four", "src": "Source: UN World Population Prospects 2024, medium projection", "logo_h": 43, "name_main": "Africa",
     "name_rest": "Rest of the world", "radius": 0, "csv": os.path.join(HERE, "..", "..", "data", "fetched", "figures-2026-12-09", "01-population-regions-with-projections.csv")}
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
def bn(v): return (f"{v / 1e9:.2f}bn" if v >= 1e9 else f"{v / 1e6:.0f}m")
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
def key_line(x, y, size=21, fig=True, unit="One figure = 250 million people"):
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
    """year left, people in the middle, share right; baseline y"""
    yr = lab + (" (projected)" if lab == "2050" else "")
    T(L, y, lab, big, FN); x = L + tw(lab, FN[0], FN[1], big) + 16
    mid = f"Africa: {bn(a)} of the world's {bn(w)} people" + (" (projected)" if lab == "2050" else "")
    sh = pct(a, w); shw = tw(sh, FN[0], FN[1], big)
    ms = 22
    while x + tw(mid, FB[0], FB[1], ms, S["italic_sub"]) > Rr - shw - 18: ms -= 0.5
    T(x, y, mid, ms, FB, MUT, italic=S["italic_sub"]); T(Rr, y, sh, big, FN, MAIN, "end")

def chart_rows(y0, y1, sym="person"):
    P = S["per_line"]; aw = Rr - L; ky = y0 + 30; ky = key_line(L, ky, 21, sym == "person", "One figure = 250 million people (rounded)" if sym == "person" else "One dot = 250 million people (rounded)") + 26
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
    aw = Rr - L; g = 44; cw = (aw - 2 * g) / 3; ky = key_line(L, y0 + 30, 21, False, "Each square of 100 dots = everyone alive that year") + 30
    pitch = cw / 10; top = ky + max(0, (y1 - ky - (cw + 150)) / 2)
    for k, (lab, na, nw, a, w) in enumerate(N):
        x = L + k * (cw + g); n = round(100 * a / w)
        T(x, top + 34, lab + (" (projected)" if lab == "2050" else ""), 34 if lab != "2050" else 30, FN)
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
        T(x + cw / 2, base + 40, lab, 34, FN, INK, "middle"); T(x + cw / 2, base + 74, pct(a, w) + " in Africa", 23, FN, MAIN, "middle")
    R(L, base, aw, 3, INK)

def series():
    rows = {}
    for r in csv.DictReader(open(S["csv"])):
        if r["entity"] in ("Africa (UN)", "World") and 1950 <= int(r["year"]) <= 2050: rows.setdefault(int(r["year"]), {})[r["entity"]] = float(r["population"])
    return [(y, rows[y]["Africa (UN)"], rows[y]["World"]) for y in sorted(rows)]

def chart_area(y0, y1):
    ser = series(); OX = 62; aw = Rr - L - OX; ky = key_line(L, y0 + 30, 21, False, "UN yearly estimates; projection after 2026") + 24; base = y1 - 50; top = ky + 40; wmax = 10e9
    X = lambda yr: L + OX + aw * (yr - 1950) / 100; Y = lambda v: base - (base - top) * v / wmax
    for gv in (2.5e9, 5e9, 7.5e9, 10e9):
        out.append(f'<line x1="{L + OX}" y1="{Y(gv):.1f}" x2="{L + OX + aw:.1f}" y2="{Y(gv):.1f}" stroke="{S["grid"]}" stroke-width="1.5" stroke-dasharray="2 7"/>')
        T(L + OX - 10, Y(gv) + 6, f"{gv / 1e9:g}bn", 17, FB, MUT, "end")
    pw = " ".join(f"{X(y):.1f},{Y(w):.1f}" for y, a, w in ser); pa = " ".join(f"{X(y):.1f},{Y(a):.1f}" for y, a, w in ser)
    out.append(f'<polygon points="{X(1950):.1f},{base} {pw} {X(2050):.1f},{base}" fill="{REST}"/>')
    out.append(f'<polygon points="{X(1950):.1f},{base} {pa} {X(2050):.1f},{base}" fill="{MAIN}"/>')
    out.append(f'<line x1="{X(2026):.1f}" y1="{top - 10:.1f}" x2="{X(2026):.1f}" y2="{base}" stroke="{INK}" stroke-width="2" stroke-dasharray="3 6"/>')
    T(X(2026) + 8, top + 6, "projected", 18, FB, INK, italic=True)
    R(L + OX, base, aw, 3, INK)
    for lab, na, nw, a, w in N:
        yr = int(lab); x = X(yr); anc = "start" if yr == 1950 else ("end" if yr == 2050 else "middle")
        T(x, base + 34, lab, 26, FN, INK, anc)
    for lab, na, nw, a, w in N:
        yr = int(lab); x = X(yr); anc = "start" if yr == 1950 else "end"; dx = 10 if yr == 1950 else -10
        if yr == 1950: T(x + 10, Y(w) - 16, f"{bn(w)} people, {pct(a, w)} in Africa", 21, FN, INK)
        else:
            T(x + dx, Y(w) + 34, bn(w), 26, FN, on(REST), anc)
            T(x + dx, Y(a) + 32 if Y(a) + 40 < base else Y(a) - 10, f"{bn(a)} · {pct(a, w)}", 24, FN, on(MAIN) if Y(a) + 40 < base else INK, anc)

def chart_line(y0, y1):
    ser = series(); aw = Rr - L - 76; base = y1 - 50; top = y0 + 50; vmax = 30.0
    X = lambda yr: L + 64 + aw * (yr - 1950) / 100; Y = lambda v: base - (base - top) * v / vmax
    for gv in (10, 20, 30):
        out.append(f'<line x1="{L + 64}" y1="{Y(gv):.1f}" x2="{Rr}" y2="{Y(gv):.1f}" stroke="{S["grid"]}" stroke-width="1.5" stroke-dasharray="2 7"/>'); T(L + 52, Y(gv) + 6, f"{gv}%", 18, FB, MUT, "end")
    past = " ".join(f"{X(y):.1f},{Y(100 * a / w):.1f}" for y, a, w in ser if y <= 2026); fut = " ".join(f"{X(y):.1f},{Y(100 * a / w):.1f}" for y, a, w in ser if y >= 2026)
    out.append(f'<polygon points="{X(1950):.1f},{base} {" ".join(f"{X(y):.1f},{Y(100 * a / w):.1f}" for y, a, w in ser)} {X(2050):.1f},{base}" fill="{MAIN}" fill-opacity="0.14"/>')
    out.append(f'<polyline points="{past}" fill="none" stroke="{MAIN}" stroke-width="7" stroke-linejoin="round"/>')
    out.append(f'<polyline points="{fut}" fill="none" stroke="{MAIN}" stroke-width="7" stroke-dasharray="3 9" stroke-linecap="round"/>')
    R(L + 64, base, Rr - L - 64, 3, INK); T((X(2026) + X(2050)) / 2 + 10, Y(22.3) + 40, "projected", 19, FB, MUT, "start", italic=True)
    for lab, na, nw, a, w in N:
        yr = int(lab); x = X(yr); v = 100 * a / w; anc = "start" if yr == 1950 else ("end" if yr == 2050 else "middle")
        out.append(f'<circle cx="{x:.1f}" cy="{Y(v):.1f}" r="11" fill="{MAIN}"/>')
        T(x, base + 36, lab, 25, FN, INK, anc)
        T(x if yr != 2026 else x - 16, Y(v) - 52, pct(a, w), 40, FN, MAIN, anc if yr != 2026 else "end")
        T(x if yr != 2026 else x - 16, Y(v) - 24, f"{bn(a)} of {bn(w)}", 19, FB, MUT, anc if yr != 2026 else "end", italic=S["italic_sub"])
    T(Rr, top - 16, "Share of the world's people living in Africa", 20, FB, MUT, "end", italic=S["italic_sub"])

def chart_pies(y0, y1):
    aw = Rr - L; ky = key_line(L, y0 + 30, 21, False, "Circle area = world population") + 10; wmax = max(n[4] for n in N)
    rs = [math.sqrt(w / wmax) for *_, w in N]; g = 30; k = min((aw - 2 * g) / (2 * sum(rs)), (y1 - ky - 150) / 2); cy = ky + (y1 - ky - 120) / 2 + 10; x = L; chk = []
    for (lab, na, nw, a, w), r0 in zip(N, rs):
        r = k * r0; cx = x + r; x += 2 * r + g; sh = a / w; ang = 2 * math.pi * sh
        out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{REST}"/>')
        x1 = cx + r * math.sin(ang); y1_ = cy - r * math.cos(ang)
        out.append(f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy - r:.2f} A{r:.2f},{r:.2f} 0 {1 if sh > 0.5 else 0} 1 {x1:.2f},{y1_:.2f} Z" fill="{MAIN}"/>')
        chk.append(round(math.pi * r * r / w * 1e9, 4)); yb = cy + k + 44
        T(cx, yb, lab + (" (proj.)" if lab == "2050" else ""), 30, FN, INK, "middle"); T(cx, yb + 40, pct(a, w), 36, FN, MAIN, "middle")
        s3 = 19 if r > 90 else 16; T(cx, yb + 66, f"{bn(a)} of {bn(w)}", s3, FB, MUT, "middle", italic=S["italic_sub"])
    print("pie area per bn people (must match):", chk)

def chart_ratio(y0, y1):
    aw = Rr - L; ky = key_line(L, y0 + 30, 21, True, "") + 10; rat = [(lab, round(w / a), a, w) for lab, a, w in D]; bh = (y1 - ky - 20) / 3
    for k, (lab, n, a, w) in enumerate(rat):
        nmax = max(r[1] for r in rat); pitch = (aw * 0.62) / nmax; fh = min(bh - 74, 150, pitch * 0.84 / 0.42)   # one figure size on every row
        y = ky + k * bh + max(0, (bh - 74 - fh) / 2); T(L, y + 50, lab + (" (projected)" if lab == "2050" else ""), 34, FN)
        T(Rr, y + 50, f"about 1 in {n}", 40, FN, MAIN, "end"); fy = y + 66
        for i in range(n): person(L + i * pitch, fy, fh, MAIN if i == 0 else REST)
        T(Rr, fy + fh * 0.45, pct(a, w), 30, FN, INK, "end"); T(Rr, fy + fh * 0.45 + 30, f"{bn(a)} of {bn(w)} people", 19, FB, MUT, "end", italic=S["italic_sub"])
    print("ratios world/Africa:", [(lab, round(w / a, 2)) for lab, a, w in D])

CH = {"rows": chart_rows, "dots": lambda a, b: chart_rows(a, b, "dot"), "grid100": chart_grid100, "bars": chart_bars, "cols": chart_cols,
      "area": chart_area, "line": chart_line, "pies": chart_pies, "ratio": chart_ratio}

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
