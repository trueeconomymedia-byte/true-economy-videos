#!/usr/bin/env python3
"""Joined bubbles: official gold reserves of the G7 (World Gold Council / IMF, 2026). Adapted from bubbles_brics_2026-12-22.py.
Old doc: GDP of the BRICS in 2025 (World Bank WDI NY.GDP.MKTP.CD, updated 16 Dec 2026; checked against IMF WEO Oct 2026).
  python3 bubbles_brics_2026-12-22.py SPEC.json OUT.svg   (copy of bubbles_g7milex_2026-12-11.py with new data, outside labels for small circles, left headline bar)
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. Spec keys (all optional): W H B bg ink muted grid c_us c_rest
c_sum accent fonts{title,body,num:[family,weight]} title[lines] tsize title_mode(lines|full) title_align(left|centre) sub show_title show_sub
italic_sub takeaway take_pos(chart|title|none) form(bubbles|row|hbars|cols|strip|squares) ghost(bool: dotted circle = the other six combined)
footer(variant|source|none) logo(full|text|none) layout(normal|chart first) header(plain|rule|bar) radius panel.
ACCURACY: circles and squares are AREA-true: radius (or side) = k * sqrt(value), one k for the whole chart (checked below, within 1%).
Bars and columns start at zero on one linear scale."""
import sys, os, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import te_logo, te_footer
from PIL import ImageFont
# Official gold reserves, tonnes (World Gold Council, "World official gold holdings", IMF IFS, latest data as of Nov 2026),
# as tabled by worldstats.io (WGC ranking, Q3/Oct 2026) and checked against mappr.co (IMF International Liquidity / IRFCL, retrieved 23 Dec 2026):
# US 8,133 / 8,134; Germany 3,349 / 3,349; Italy 2,452 / 2,452; France 2,437 / 2,437; Japan 846 / 846; UK 310 (worldstats) = ~310 (Bank of England via
# bullionbypost) = 310.29 (Wikipedia, Gold reserves of the UK). Canada: none (Global News 2016: 77 ounces left; CTV/BNN Bloomberg 17 Oct 2025: holds none).
DATA = [("United States", "US", 8133), ("Germany", "Germany", 3349), ("Italy", "Italy", 2452), ("France", "France", 2437),
        ("Japan", "Japan", 846), ("United Kingdom", "UK", 310)]
REST = round(sum(v for _, _, v in DATA[1:]), 2)
assert REST == 9394 and round(DATA[0][2] / DATA[-1][2], 1) == 26.2 and DATA[0][2] / DATA[-1][2] > 20
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#CFC8B8",
     "c_us": "#E8B83A", "c_rest": "#F5E3B5", "c_sum": "#B48A0E", "c_hi": "#D94437", "accent": "#111111",
     "fonts": {"title": ["PT Serif", 700], "body": ["Libre Franklin", 400], "num": ["Libre Franklin", 600]},
     "title": ["The US holds 26 times", "as much gold as the UK"], "tsize": 74, "title_mode": "lines", "title_align": "left",
     "sub": "Official gold reserves of the G7 countries, tonnes, 2026", "show_title": True, "show_sub": True,
     "italic_sub": False, "takeaway": "Germany, Italy and France together hold about as much as the US.", "take_pos": "chart",
     "form": "bubbles", "ghost": False, "footer": "logo_underline_bleed", "logo": "full", "layout": "normal", "header": "bar",
     "src": "Source: World Gold Council, IMF data to Nov 2026 · tonnes", "logo_h": 43, "radius": 0, "panel": None}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]): S.update(json.load(open(sys.argv[1])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]
FT, FB, FN = S["fonts"]["title"], S["fonts"]["body"], S["fonts"]["num"]
def colr(i): return S["c_us"] if i == 0 else (S["c_hi"] if DATA[i][1] == "UK" else S["c_rest"])
def _rgb(h): return [int(h[i:i + 2], 16) for i in (1, 3, 5)]
def on(c):
    r, g, b = _rgb(c); return "#FFFFFF" if 0.299 * r + 0.587 * g + 0.114 * b < 165 else S["ink"]
def mix(a, b, t): return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(_rgb(a), _rgb(b)))
def money(v): return f"{v:,.0f}t"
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
def C(x, y, r, fill, stroke=None, sw=0, dash=None):
    out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def LN(x1, y1, x2, y2, col=None, w=1.6, dash=None):
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col or INK}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
L, Rr = B, W - B
IT = S["italic_sub"]

def draw_footer(bottom):
    lh = S["logo_h"]; src = S["src"]
    if S["footer"] == "none": return bottom
    if S["footer"] == "source":
        z = 15
        while tw(src, FB[0], FB[1], z, IT) > Rr - L: z -= 0.25
        T(L, bottom - 4, src, z, FB, MUT, italic=IT); return bottom - 30
    if S["logo"] == "full":
        svg, top = te_footer.footer(S["footer"], L, Rr, bottom, src, h=lh, size=15, ink=INK, muted=MUT, font=FB[0], italic=IT, bleed_right=W)
        out.append(svg); return top
    z = 14.5; mw = Rr - L - (te_logo.lockup_width(lh * 1.2) + 30 if S["logo"] == "text" else 0)
    while tw(src, FB[0], FB[1], z, IT) > mw: z -= 0.25
    if S["logo"] == "text":
        hh = lh * 1.2; top = bottom - hh; ry = top - 10
        R(L, ry, Rr - L, 2.4, INK); out.append(te_logo.logo(Rr, top - 0.07 * hh, hh, mark=False))
        T(L, bottom - 6, src, z, FB, MUT, italic=IT); return ry
    ry = bottom - 34; R(L, ry, Rr - L, 2.4, INK); T(L, bottom - 6, src, z, FB, MUT, italic=IT); return ry

def title_block(y, measure=False):
    global out
    keep = out
    if measure: out = []
    aw = Rr - L; al = S["title_align"]; ax = L if al == "left" else W / 2; anc = "start" if al == "left" else "middle"
    if S["header"] == "rule": R(L, y, aw, 3, S["accent"]); y += 26
    elif S["header"] == "bar": R(L, y, 96, 9, S["accent"]); y += 9 + 26
    elif S["header"] == "thin": R(L, y, 96, 4, S["accent"]); y += 4 + 26
    vb = S["header"] == "vbar" and S["show_title"] and al == "left"
    if vb: ax = L + 39; aw = Rr - ax
    if S["show_title"]:
        y_t0 = y
        lines = [" ".join(S["title"])] if S["title_mode"] == "full" else S["title"]; ts = S["tsize"] if S["title_mode"] != "full" else 96
        while max(tw(t, FT[0], FT[1], ts) for t in lines) > aw: ts -= 1
        y += ts * 0.80
        for t in lines: T(ax, y, t, ts, FT, INK, anc); y += ts * 1.13
        y -= ts * 1.13
        if vb: R(L, y_t0 + 2, 5, y - y_t0 + ts * 0.22, INK)
        y += ts * 0.24
    if vb: ax = L; aw = Rr - L
    if S["show_sub"]:
        ss = 24
        while tw(S["sub"], FB[0], FB[1], ss, IT) > aw: ss -= 0.5
        y += ss + 12; T(ax, y, S["sub"], ss, FB, MUT, anc, italic=IT); y += 8
    if S["take_pos"] == "title" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > aw: s2 -= 0.5
        y += s2 + 16; T(ax, y, S["takeaway"], s2, FN, INK, anc); y += 8
    if measure: out = keep
    return y

OUTSIDE = []
def label_in(x, y, r, i, big=False, cx0=None, cy0=None):
    name, short, v = DATA[i]; c = colr(i); nm = name if i == 0 else short
    if r < 62 and cx0 is not None:      # too small to hold its label: write it just outside, away from the big circle
        a = math.atan2(y - cy0, x - cx0); lx = x + (r + 14) * math.cos(a); ly = y + (r + 14) * math.sin(a)
        anc = "start" if math.cos(a) > 0.35 else ("end" if math.cos(a) < -0.35 else "middle")
        dy = 0 if abs(math.sin(a)) < 0.6 else (22 if math.sin(a) > 0 else -24)
        T(lx, ly + dy - 2, money(v), 22, FN, INK, anc); T(lx, ly + dy + 20, short, 18, FB, MUT, anc, italic=IT); return
    z = min(r * 0.36, 70 if i == 0 else 34); zn = max(16, min(z * 0.6, 34 if i == 0 else 21))
    while tw(money(v), FN[0], FN[1], z) > 1.7 * r: z -= 0.5
    while tw(nm, FN[0], FN[1], zn) > 1.75 * r: zn -= 0.5
    T(x, y - z * 0.05, money(v), z, FN, on(c), "middle"); T(x, y + zn + 8 - z * 0.05, nm, zn, FN, on(c), "middle")

def pack():
    """US circle, then the six others in order, each touching the US circle and the one before it (clockwise from the top right)."""
    r = [math.sqrt(v) for _, _, v in DATA]; pos = [(0.0, 0.0)]
    a = -math.pi * S.get("start", 0.75); d = r[0] + r[1]; pos.append((d * math.cos(a), d * math.sin(a)))
    for i in range(2, len(r)):
        (px, py) = pos[i - 1]; d0 = r[0] + r[i]; d1 = r[i - 1] + r[i]; dd = math.hypot(px, py)
        # angle at the US centre between previous centre and the new one (law of cosines), turn clockwise
        cosg = (d0 * d0 + dd * dd - d1 * d1) / (2 * d0 * dd); g = math.acos(max(-1, min(1, cosg)))
        ap = math.atan2(py, px) + g + 0.012; pos.append((d0 * math.cos(ap), d0 * math.sin(ap)))
    return r, pos

def chart_bubbles(y0, y1):
    r, pos = pack()
    xs = [p[0] - q for p, q in zip(pos, r)] + [p[0] + q for p, q in zip(pos, r)]; ys = [p[1] - q for p, q in zip(pos, r)] + [p[1] + q for p, q in zip(pos, r)]
    bw, bh = max(xs) - min(xs), max(ys) - min(ys); avail_h = y1 - y0 - 46
    lr = S.get("label_room", 125); k = min((Rr - L - 8 - lr) / bw, avail_h / bh); ox = L + (Rr - L - lr - bw * k) / 2 - min(xs) * k; oy = y0 + 6 + (avail_h - bh * k) / 2 - min(ys) * k
    chk = []
    if S["ghost"]:      # dotted circle the size of the other six combined, drawn behind, centred on the US circle
        rg = k * math.sqrt(REST); C(ox, oy, rg, "none", S["c_sum"], 3, "3 7")
    for i in range(len(DATA)):
        x, y = ox + pos[i][0] * k, oy + pos[i][1] * k; rr = r[i] * k; C(x, y, rr, colr(i), S["panel"] or BG, 4)
        chk.append(math.pi * rr * rr / DATA[i][2]); label_in(x, y, rr, i, cx0=ox, cy0=oy)
    if S["ghost"]:
        T(ox, oy - k * math.sqrt(REST) * 0.5, "", 1)
    T((L + Rr) / 2, y1 - 6, "Circle area = tonnes of gold · one scale for every circle · Canada holds none", 16, FB, MUT, "middle", italic=IT)
    assert max(chk) / min(chk) < 1.01, chk
    print("area check k:", [round(c, 4) for c in chk])

def chart_row(y0, y1):
    """the seven circles in a row on one baseline, biggest first, labels under the small ones"""
    r = [math.sqrt(v) for _, _, v in DATA]; gap = 10
    k = min((Rr - L - gap * (len(DATA) - 1)) / (2 * sum(r)), (y1 - y0 - 140) / (2 * r[0])); base = y0 + 20 + 2 * r[0] * k + (y1 - y0 - 140 - 2 * r[0] * k) / 2
    x = L + (Rr - L - (2 * sum(r) * k + gap * (len(DATA) - 1))) / 2; chk = []
    for i, (name, short, v) in enumerate(DATA):
        rr = r[i] * k; cx = x + rr; C(cx, base - rr, rr, colr(i)); chk.append(math.pi * rr * rr / v)
        if i == 0: label_in(cx, base - rr, rr, 0)
        else:
            if i % 2: T(cx, base - 2 * rr - 40, money(v), 21, FN, INK, "middle"); T(cx, base - 2 * rr - 16, short, 17, FB, MUT, "middle", italic=IT)
            else: T(cx, base + 30, money(v), 21, FN, INK, "middle"); T(cx, base + 54, short, 17, FB, MUT, "middle", italic=IT)
        x += 2 * rr + gap
    LN(L, base, Rr, base, INK, 2)
    T((L + Rr) / 2, y1 - 6, "Circle area = tonnes of gold · Canada holds none", 16, FB, MUT, "middle", italic=IT)
    assert max(chk) / min(chk) < 1.01

def chart_hbars(y0, y1):
    n = len(DATA); rh = (y1 - y0 - 10) / n; bh = min(rh * 0.5, 56); lw = max(tw(s, FN[0], FN[1], 24) for _, s, _ in DATA) + 18
    x0 = L + lw; x1 = Rr - 120; k = (x1 - x0) / DATA[0][2]
    for i, (name, short, v) in enumerate(DATA):
        y = y0 + i * rh + (rh - bh) / 2; R(x0, y, v * k, bh, colr(i), S["radius"]); T(x0 - 14, y + bh / 2 + 8, short, 24, FN, INK, "end")
        T(x0 + v * k + 12, y + bh / 2 + 9, money(v), 26, FN, INK)
    LN(x0, y0, x0, y1 - 10, INK, 2.4)

def chart_cols(y0, y1):
    n = len(DATA); base = y1 - 70; top = y0 + 50; sw = (Rr - L) / n; cw = sw * 0.66; k = (base - top) / DATA[0][2]
    for i, (name, short, v) in enumerate(DATA):
        x = L + i * sw + (sw - cw) / 2; h = v * k; R(x, base - h, cw, h, colr(i), S["radius"])
        T(x + cw / 2, base - h - 12, money(v), 24 if i else 34, FN, INK, "middle"); T(x + cw / 2, base + 32, short, 20, FN, INK, "middle")
    R(L, base, Rr - L, 2.6, INK)

def chart_strip(y0, y1):
    """two bars on one scale: the US, and the other six stacked end to end"""
    x0 = L; x1 = Rr; k = (x1 - x0 - 200) / max(DATA[0][2], REST); bh = min(210, (y1 - y0 - 250) / 2); ya = y0 + max(60, ((y1 - y0) - (2 * bh + 190)) / 2); yb = ya + bh + 130
    T(x0, ya - 16, "United States", 26, FN, INK); R(x0, ya, DATA[0][2] * k, bh, S["c_us"], S["radius"]); T(x0 + 22, ya + bh / 2 + 22, money(DATA[0][2]), 60, FN, on(S["c_us"]))
    T(x0, yb - 16, "The other five G7 countries together", 26, FN, INK); x = x0
    small = []
    shades = [mix(S["c_rest"], S["c_sum"], t) for t in (0.6, 0.45, 0.3, 0.15, 0.0)]
    for j, (name, short, v) in enumerate(DATA[1:]):
        w = v * k; R(x, yb, w, bh, shades[j], 0); R(x + w - 1.5, yb, 3, bh, S["panel"] or BG)
        if w >= 78: T(x + w / 2, yb + bh / 2 + 4, short, 17, FN, on(shades[j]), "middle"); T(x + w / 2, yb + bh / 2 + 28, money(v), 16, FB, on(shades[j]), "middle")
        else: small.append(f"{short} {money(v)}")
        x += w
    T(x + 16, yb + bh / 2 + 18, money(REST), 50, FN, INK)
    LN(x, yb - 10, x, yb + bh + 10, INK, 2, "4 5"); LN(x0 + DATA[0][2] * k, ya + bh + 4, x0 + DATA[0][2] * k, yb - 10, INK, 1.4, "2 6")
    T(x0, yb + bh + 40, ("Also in the lower bar: " + ", ".join(small) + " · " if small else "") + "both bars on one scale", 16, FB, MUT, italic=IT)

def chart_squares(y0, y1):
    """area-true squares standing on one baseline, biggest first"""
    s = [math.sqrt(v) for _, _, v in DATA]; gap = 12
    k = min((Rr - L - gap * (len(DATA) - 1)) / sum(s), (y1 - y0 - 120) / s[0]); base = min(y1 - 80, y0 + (y1 - y0 + s[0] * k) / 2 + 10); x = L + (Rr - L - (sum(s) * k + gap * (len(DATA) - 1))) / 2; chk = []
    for i, (name, short, v) in enumerate(DATA):
        a = s[i] * k; R(x, base - a, a, a, colr(i), S["radius"]); chk.append(a * a / v)
        if i == 0: label_in(x + a / 2, base - a / 2, a / 2, 0)
        else: T(x + a / 2, base - a - 12, money(v), 21, FN, INK, "middle"); T(x + a / 2, base + 28, short, 18, FB, MUT, "middle", italic=IT)
        x += a + gap
    LN(L, base, Rr, base, INK, 2); T((L + Rr) / 2, y1 - 6, S.get("note_sq", "Square area = tonnes of gold · Canada holds none"), 16, FB, MUT, "middle", italic=IT)
    assert max(chk) / min(chk) < 1.01

def chart_tiles(y0, y1):
    TINY = []
    """treemap: the G7 total as one rectangle, the US block on the left, the other six stacked on the right; AREA-true"""
    tot = DATA[0][2] + REST; x0 = L; x1 = Rr; ya = y0 + 8; yb = y1 - 40; Wd = x1 - x0; Hd = yb - ya; gap = 4
    wu = Wd * DATA[0][2] / tot; R(x0, ya, wu - gap / 2, Hd, S["c_us"], S["radius"]); label_in(x0 + wu / 2, ya + Hd / 2, min(wu, Hd) / 2, 0)
    T(x0 + wu / 2, ya + Hd / 2 + 110, f"{DATA[0][2] / tot * 100:.0f}% of all G7 gold", 22, FB, on(S["c_us"]), "middle", italic=IT)
    y = ya; chk = [(wu * Hd) / DATA[0][2]]; xr = x0 + wu + gap / 2; wr = x1 - xr
    for i, (name, short, v) in enumerate(DATA[1:], 1):
        h = Hd * v / REST; R(xr, y, wr, h - gap, colr(i), S["radius"]); chk.append(((wr + gap / 2) * h) / v)
        z = min(26, h * 0.42)
        if z >= 14: T(xr + 16, y + h / 2 + z * 0.35 - gap / 2, short, z, FN, on(colr(i))); T(x1 - 16, y + h / 2 + z * 0.35 - gap / 2, money(v), z, FN, on(colr(i)), "end")
        else: TINY.append(f"{short} {money(v)} (thinnest strip)")
        y += h
    T(x0, y1 - 8, (" · ".join(TINY) + " · " if TINY else "") + f"Box area = tonnes · the whole box = all G7 gold ({money(DATA[0][2] + REST)})", 16, FB, MUT, italic=IT)
    assert max(chk) / min(chk) < 1.01, chk

CH = {"bubbles": chart_bubbles, "row": chart_row, "hbars": chart_hbars, "cols": chart_cols, "strip": chart_strip, "squares": chart_squares, "tiles": chart_tiles}

if S["layout"] == "chart first":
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
print("ok", sys.argv[2], "| rest", REST)
