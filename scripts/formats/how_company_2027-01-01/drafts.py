#!/usr/bin/env python3
"""R-Z style experiments + J-M remixes for the 1 Jan 2027 League One post (How Micron makes money, Q1 FY2027).
Every number comes from D below (Micron Q1 FY2027 earnings release, 17 Dec 2026, GAAP, $bn). Usage: python3 drafts.py OUTDIR"""
import sys, os, json, subprocess, math
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo, te_headbar

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = dict(rev=63.613, cogs=8.448, rd=1.855, sga=0.547, other=2.486, tax=8.038, ni=47.211, gp=55.165, op=52.763, pbt=55.249,
         seg=[("Cloud memory", 20.909, 5.284), ("Core data centre", 20.892, 2.379), ("Mobile and PC", 13.485, 4.255), ("Cars and devices", 8.323, 1.720)],
         prev=dict(rev=13.643, cogs=5.997, gp=7.646, rd=1.171, sga=0.339, op=6.136, tax=0.829, ni=5.240, other=-0.067))
SRC = "Source: Micron Q1 FY2027 earnings release, 17 Dec 2026 · quarter to 3 Dec 2026 · GAAP"
KITS = {k["id"]: k for k in (json.loads(l) for l in open(os.path.join(OUT, "kits.jsonl")))}
REDS = {"#D94437", "#9F130E", "#EFA9A3", "#6B2B30"}
for _k in KITS.values():   # profit is the story colour here: never red (red = cost / problem); red moves to 'third' (costs, tax)
    if _k["main"].upper() in REDS:
        for alt in ("second", "third"):
            if _k[alt].upper() not in REDS: _k["main"], _k[alt] = _k[alt], _k["main"]; break
    if _k["second"].upper() in REDS: _k["second"], _k["third"] = _k["third"], _k["second"]
_fc = {}
def tw(t, fam, wt, size):
    key = (fam, wt)
    if key not in _fc:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400:80,500:100,600:180,700:200}.get(wt,80) }"], capture_output=True, text=True).stdout
        _fc[key] = ImageFont.truetype(p, 100)
    return _fc[key].getlength(t) * size / 100
def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, t, size, fill, fam, wt=400, anchor="start", italic=False):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{size:.1f}" fill="{fill}" text-anchor="{anchor}"{st}>{esc(t)}</text>'
def R(x, y, w, h, fill, r=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" rx="{r}" fill="{fill}"/>'
def mix(c, op, bg):
    a = [int(c[i:i+2], 16) for i in (1, 3, 5)]; b = [int(bg[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(op * a[i] + (1 - op) * b[i]) for i in range(3))
def money(v): return f"${v:,.1f}bn" if v >= 1 else f"${v*1000:,.0f}m"

class Card:
    def __init__(s, kit, W, H, title, sub, bar=None, logo_style="full", footer="rule_above", M=64):
        s.k = KITS[kit]; s.W, s.H, s.M = W, H, M; s.o = [R(0, 0, W, H, s.k["bg"])]
        k = s.k; tf, twt = k["fonts"]["title"]; s.bf = k["fonts"]["body"][0]; s.nf = k["fonts"]["num"][0]
        lines = title if isinstance(title, list) else [title]; size = min(k.get("title_size", 60), 64)
        while max(tw(l, tf, twt, size) for l in lines) > W - 2 * M and size > 30: size -= 1
        x = M; y = M + 8
        if bar and bar.startswith("top"):
            sp = te_headbar.spec(bar); s.o.append(te_headbar.svg(bar, M, y, ink=k["ink"])); y += sp["t"] + sp["gap"]
        if k.get("header") == "redrule" and not bar:
            s.o.append(R(0, 0, W, 6, k["main"] if k["main"] != k["bg"] else "#D94437")); s.o.append(R(M, 6, 70, 14, k["main"]))
            y += 18
        top_line = y
        if bar and bar.startswith("left"):
            sp = te_headbar.spec(bar); x = M + sp["t"] + sp["gap"]
            while max(tw(l, tf, twt, size) for l in lines) > W - M - x and size > 30: size -= 1
        for i, l in enumerate(lines):
            s.o.append(T(x, y + size * 0.78 + i * size * 1.08, l, size, k["ink"], tf, twt))
        y = y + size * 0.78 + (len(lines) - 1) * size * 1.08
        if bar and bar.startswith("left"): s.o.append(te_headbar.svg(bar, M, top_line + size * 0.05, y + size * 0.2, ink=k["ink"]))
        if sub: s.o.append(T(x, y + 40, sub, 22, k["muted"], s.bf, 400)); y += 40
        s.top = y + 40
        # footer
        fv = footer
        if logo_style == "full":
            g, ctop = te_footer.footer(fv, M, W - M, H - M * 0.6, SRC, h=40, size=15, ink=k["ink"], muted=k["muted"], font=s.bf,
                                       bleed_right=W + 10)
            s.o.append(g)
        else:
            sz = te_footer._fit(SRC, 15, W - 2 * M - (170 if logo_style == "text" else 0), s.bf)
            s.o.append(R(M, H - M * 0.6 - 52, W - 2 * M, 2.4, k["ink"]))
            s.o.append(T(M, H - M * 0.6 - 14, SRC, sz, k["muted"], s.bf, 500))
            if logo_style == "text": s.o.append(te_logo.logo(W - M, H - M * 0.6 - 46, 46, mark=False))
            ctop = H - M * 0.6 - 52
        s.bot = ctop - 34
    def add(s, *a): s.o.extend(a)
    def save(s, name):
        p = os.path.join(OUT, name + ".svg")
        open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}">' + "".join(s.o) + "</svg>")
        subprocess.run(["rsvg-convert", p, "-o", p[:-4] + ".png"], check=True); return p

def bars_h(c, rows, x0, x1, y0, y1, scale_max, col_fn, lab_w=250, fmt=money, bh=None):
    k = c.k; n = len(rows); pitch = (y1 - y0) / n; bh = bh or min(44, pitch * 0.55)
    for i, (lab, v) in enumerate(rows):
        y = y0 + i * pitch + (pitch - bh) / 2; w = (x1 - x0 - lab_w - 110) * v / scale_max
        c.add(T(x0, y + bh * 0.68, lab, 22, k["ink"], c.bf, 500), R(x0 + lab_w, y, w, bh, col_fn(i), k.get("radius", 0)),
              T(x0 + lab_w + w + 12, y + bh * 0.68, fmt(v), 22, k["ink"], c.nf, 700))

def sankey(c, x0, x1, y0, y1, vertical=False):
    """revenue (segments) -> costs / tax / profit; scale = one px per $ throughout"""
    k = c.k; total = D["rev"] + D["other"]; gap = 14
    outs = [("Kept as profit", D["ni"], k["main"]), ("Tax", D["tax"], k["third"]), ("Cost of goods", D["cogs"], k["second"]),
            ("R&D", D["rd"], k["second"]), ("Sales, admin", D["sga"], k["second"])]
    L = (y1 - y0 - gap * (len(outs) - 1) - 40) / total
    xa, xb = x0 + 180, x1 - 230; nw = 14
    # left: segments + other income
    ins = [(n, v, k["second"]) for n, v, _ in D["seg"]] + [("Interest and other", D["other"], k["rest"])]
    ya = y0; yb = y0 + 20; yo = y0
    src = []; yy = y0
    for n, v, col in ins:
        h = v * L; src.append((yy, h, n, v, col)); yy += h + 8
    # middle node = total
    ym = y0 + 20; Ht = total * L
    o = []
    for (sy, h, n, v, col), my in zip(src, _acc([v for _, v, _ in ins], ym, L)):
        o.append(_rib(xa + nw, sy, sy + h, (xa + xb) / 2 - nw / 2, my, my + h, mix(col, 0.35, k["bg"])))
        o.append(R(xa, sy, nw, h, col)); o.append(T(xa - 12, sy + h / 2 + 7, f"{n} {money(v)}" if h > 0 else n, 17, k["ink"], c.bf, 500, "end"))
    xm = (xa + xb) / 2 - nw / 2; o.append(R(xm, ym, nw, Ht, k["ink"]))
    o.append(T(xm + 7, ym - 10, f"{money(total)} in", 19, k["ink"], c.nf, 700, "middle"))
    dy = y0
    for (n, v, col), my in zip(outs, _acc([v for _, v, _ in outs], ym, L)):
        h = v * L
        o.append(_rib(xm + nw, my, my + h, xb, dy, dy + h, mix(col, 0.35, k["bg"]))); o.append(R(xb, dy, nw, h, col))
        o.append(T(xb + 24, dy + max(h / 2, 0) + 7, f"{money(v)}", 20, k["ink"], c.nf, 700)); o.append(T(xb + 24 + tw(money(v), c.nf, 700, 20) + 8, dy + max(h / 2, 0) + 7, n, 17, k["muted"], c.bf, 500))
        dy += h + gap
    c.add(*o)
def _acc(vals, y, L):
    r = []
    for v in vals: r.append(y); y += v * L
    return r
def _rib(xs, ys0, ys1, xd, yd0, yd1, fill):
    xm = (xs + xd) / 2
    return f'<path d="M{xs:.1f},{ys0:.1f} C{xm:.1f},{ys0:.1f} {xm:.1f},{yd0:.1f} {xd:.1f},{yd0:.1f} L{xd:.1f},{yd1:.1f} C{xm:.1f},{yd1:.1f} {xm:.1f},{ys1:.1f} {xs:.1f},{ys1:.1f} Z" fill="{fill}"/>'

made = []
def done(letter, c, name, idea): made.append((letter, c.save(name)[:-4] + ".png", idea))

KL = list(KITS)   # kit order from kit_pick: first 9 -> R-Z, next 4 -> J-M
# R: margin ladder (share of revenue kept at each step) 5:4
c = Card(KL[0], 1080, 864, "Micron keeps 74¢ of every dollar", "Share of Q1 FY2027 revenue left at each step", bar="top_thick", logo_style="full", footer="rule_above")
k = c.k; rows = [("Revenue", 100.0), ("Gross profit", D["gp"] / D["rev"] * 100), ("Operating profit", D["op"] / D["rev"] * 100), ("Net profit", D["ni"] / D["rev"] * 100)]
bars_h(c, rows, c.M, c.W - c.M, c.top + 20, c.bot, 100, lambda i: k["rest"] if i == 0 else (k["main"] if i == 3 else k["second"]), fmt=lambda v: f"{v:.0f}%", lab_w=230)
done("R", c, "R", f"margin ladder: share of revenue left at each step, as on ChartRow income-flow nodes · 5:4 · kit: {k['name']}")
# S: then vs now, two stacked columns to one scale 5:4
c = Card(KL[1], 1080, 864, "A year ago vs now: Micron's quarter", "Revenue split into costs, tax and profit, $bn, one scale", bar="top_thin", logo_style="text")
k = c.k; P = D["prev"]; base = c.bot - 10; sc = (base - c.top - 30) / D["rev"]
cols = [("Q1 FY2026", [("Costs", P["cogs"] + P["rd"] + P["sga"] + max(-P["other"], 0)), ("Tax", P["tax"]), ("Profit", P["ni"])], P["rev"]),
        ("Q1 FY2027", [("Costs", D["cogs"] + D["rd"] + D["sga"]), ("Tax", D["tax"]), ("Profit", D["ni"])], D["rev"])]
colr = {"Costs": k["rest"], "Tax": k["second"], "Profit": k["main"]}
for j, (lab, parts, tot) in enumerate(cols):
    x = c.M + 120 + j * 380; y = base
    for n, v in parts:
        h = v * sc; y -= h; c.add(R(x, y, 190, h, colr[n]))
        if h > 26: c.add(T(x + 95, y + h / 2 + 7, f"{n} {money(v)}", 18, "#FFFFFF" if n != "Costs" else k["ink"], c.nf, 700, "middle"))
    c.add(T(x + 95, base + 30, lab, 20, k["ink"], c.bf, 500, "middle"), T(x + 95, y - 12, f"Revenue {money(tot)}" + (f" + {money(D['other'])} other income" if j else ""), 20, k["ink"], c.nf, 700, "middle"))
c.add(R(c.M + 80, base, 700, 2, k["ink"]))
c.add(T(c.W - c.M, c.top + 90, "Profit 9x bigger", 30, k["main"], c.nf, 700, "end"), T(c.W - c.M, c.top + 124, "$5.2bn to $47.2bn", 20, k["muted"], c.bf, 500, "end"))
done("S", c, "S", f"then vs now stacked columns on one scale (year-on-year P&L comparisons, Junk Charts structured data) · 5:4 · kit: {k['name']}")
# T: revenue mix donut square
c = Card(KL[2], 1080, 1080, "Where Micron's $63.6bn came from", "Revenue by business unit, Q1 FY2027", bar=None, logo_style="none")
k = c.k; cx, cy, r0, r1 = 360, (c.top + c.bot) / 2, 150, 250; a = -math.pi / 2; cl = [k["main"], k["second"], k["third"], k["rest"]]
for i, (n, v, _) in enumerate(D["seg"]):
    a1 = a + 2 * math.pi * v / D["rev"]; lg = 1 if a1 - a > math.pi else 0
    p = (f'M{cx+r1*math.cos(a):.1f},{cy+r1*math.sin(a):.1f} A{r1},{r1} 0 {lg} 1 {cx+r1*math.cos(a1):.1f},{cy+r1*math.sin(a1):.1f} '
         f'L{cx+r0*math.cos(a1):.1f},{cy+r0*math.sin(a1):.1f} A{r0},{r0} 0 {lg} 0 {cx+r0*math.cos(a):.1f},{cy+r0*math.sin(a):.1f} Z')
    c.add(f'<path d="{p}" fill="{cl[i]}" stroke="{k["bg"]}" stroke-width="3"/>')
    ly = cy - 150 + i * 100
    c.add(R(680, ly - 22, 26, 26, cl[i]), T(720, ly, n, 24, k["ink"], c.bf, 600), T(720, ly + 32, f"{money(v)} · {v / D['rev'] * 100:.0f}%", 22, k["muted"], c.nf, 500))
    a = a1
c.add(T(cx, cy - 4, "$63.6bn", 44, k["ink"], c.nf, 700, "middle"), T(cx, cy + 32, "revenue", 20, k["muted"], c.bf, 400, "middle"))
done("T", c, "T", f"second form: revenue mix as a donut with the total in the middle · square · no logo · kit: {k['name']}")
# U: slope chart year ago vs now 5:4
c = Card(KL[3], 1080, 864, "Every line of Micron's profit jumped", "$bn, quarter to late Nov 2025 vs quarter to 3 Dec 2026", bar="top_thick", logo_style="full", footer="divider")
k = c.k; x0s, x1s = c.M + 260, c.W - c.M - 260; yb = c.bot - 10; yt = c.top + 30; sc = (yb - yt) / 65
lines = [("Revenue", P["rev"], D["rev"], k["rest"]), ("Gross profit", P["gp"], D["gp"], k["second"]), ("Operating profit", P["op"], D["op"], k["third"]), ("Net profit", P["ni"], D["ni"], k["main"])]
c.add(T(x0s, yt - 14, "Q1 FY2026", 18, k["muted"], c.bf, 600, "middle"), T(x1s, yt - 14, "Q1 FY2027", 18, k["muted"], c.bf, 600, "middle"))
ly0 = {}; ly1 = {}
for n, a0, a1, col in lines:
    y0 = yb - a0 * sc; y1 = yb - a1 * sc
    c.add(f'<line x1="{x0s}" y1="{y0:.1f}" x2="{x1s}" y2="{y1:.1f}" stroke="{col}" stroke-width="6"/>', f'<circle cx="{x0s}" cy="{y0:.1f}" r="8" fill="{col}"/>', f'<circle cx="{x1s}" cy="{y1:.1f}" r="8" fill="{col}"/>')
    ly1[n] = y1; ly0[n] = y0
off = {"Revenue": -14, "Gross profit": 6, "Operating profit": 18, "Net profit": 18}
for n, a0, a1, col in lines:
    c.add(T(x1s + 18, ly1[n] + 7 + (off[n] if n in ("Gross profit", "Operating profit") else 0) - (8 if n == "Gross profit" else 0), f"{n} {money(a1)}", 20, k["ink"], c.nf, 700))
# left labels stacked (values are close together) as a small list
for i, (n, a0, a1, col) in enumerate(lines):
    c.add(T(x0s - 18, yb - 100 + i * 26, f"{n} {money(a0)}", 17, col if col != k["rest"] else k["muted"], c.nf, 700, "end"))
done("U", c, "U", f"slope chart, a year ago vs now, four P&L lines on one scale (FT Visual Vocabulary 'change' family) · 5:4 · kit: {k['name']}")
# V: the $1 ruler 4:3
c = Card(KL[4], 1080, 810, "Micron's dollar, cent by cent", "What happened to each $1 of revenue, Q1 FY2027", bar="top_thin", logo_style="text")
k = c.k; x0r, x1r = c.M, c.W - c.M; y = c.top + 90; Wd = x1r - x0r; tot = D["rev"] + D["other"]
parts = [("Cost of goods", D["cogs"], k["rest"]), ("R&D", D["rd"], k["second"]), ("Sales, admin", D["sga"], k["second"]), ("Tax", D["tax"], k["third"]), ("Kept", D["ni"], k["main"])]
x = x0r
for i in range(0, 105, 5):
    xx = x0r + Wd * i / 104; c.add(R(xx, y - (22 if i % 10 == 0 else 12), 2, 22 if i % 10 == 0 else 12, k["ink"]))
    if i % 20 == 0 and i <= 100: c.add(T(xx, y - 30, f"{i}¢", 16, k["muted"], c.nf, 500, "middle"))
for j, (n, v, col) in enumerate(parts):
    w = Wd * v / D["rev"] * 100 / 104; c.add(R(x, y + 6, w, 90, col)); x += w
    cents = v / D["rev"] * 100; lx = x0r + (j % 3) * 330; ly = y + 150 + (j // 3) * 46
    c.add(R(lx, ly - 20, 24, 24, col), T(lx + 34, ly, (f"Kept as profit {cents:.0f}¢" if n == "Kept" else f"{n} {cents:.0f}¢"), 21, k["ink"], c.nf, 700))
c.add(T(x0r, y + 290, "Costs and tax add up to 30¢; 4¢ of interest and other income brings what is kept to 74¢", 18, k["muted"], c.bf, 500))
done("V", c, "V", f"the dollar as a ruler: cents marked along one bar (ruler / scale metaphor from explainer graphics) · 4:3 · kit: {k['name']}")
# W: segment growth small multiples square
c = Card(KL[5], 1080, 1080, "All four Micron units grew", "Revenue by business unit, $bn, a year ago vs now", bar="left_thin_34", logo_style="none")
k = c.k; gx = [c.M, c.W / 2 + 10]; gy = [c.top + 10, (c.top + c.bot) / 2 + 20]; cw = c.W / 2 - c.M - 30; chh = (c.bot - c.top) / 2 - 60
for i, (n, v, pv) in enumerate(D["seg"]):
    x = gx[i % 2]; y = gy[i // 2]; base = y + chh; sc = (chh - 60) / 21
    c.add(T(x, y + 24, n, 24, k["ink"], c.bf, 600), T(x, y + 52, f"{v / pv:.1f}x", 20, k["main"], c.nf, 700))
    for j, (lab, val, col) in enumerate([("a year ago", pv, k["rest"]), ("now", v, k["main"])]):
        bx = x + 30 + j * 170; h = val * sc; c.add(R(bx, base - h, 110, h, col), T(bx + 55, base - h - 10, money(val), 20, k["ink"], c.nf, 700, "middle"), T(bx + 55, base + 24, lab, 17, k["muted"], c.bf, 500, "middle"))
    c.add(R(x, base, cw, 2, k["ink"]))
done("W", c, "W", f"small multiples: each business unit a year ago vs now, same scale in every panel (Datawrapper small-multiple columns) · square · no logo · kit: {k['name']}")
# X: income statement table with inline bars 9:10
c = Card(KL[6], 1080, 1200, "Micron's quarter, line by line", "Q1 FY2027, $bn and cents per $1 of revenue", bar="top_thick", logo_style="full", footer="logo_underline")
k = c.k; rowsx = [("Revenue", D["rev"], "in"), ("Cost of goods sold", -D["cogs"], "out"), ("Gross profit", D["gp"], "sub"), ("Research and development", -D["rd"], "out"),
                  ("Sales, admin and other", -D["sga"], "out"), ("Operating profit", D["op"], "sub"), ("Interest and other income", D["other"], "in"), ("Pre-tax profit", D["pbt"], "sub"), ("Tax", -D["tax"], "out"), ("Net profit", D["ni"], "total")]
y = c.top + 10; pitch = (c.bot - y) / (len(rowsx) + 0.5); bx = c.M + 420; bw = c.W - c.M - bx - 200
c.add(T(c.W - c.M, y + 10, "per $1", 17, k["muted"], c.bf, 600, "end"), T(c.W - c.M - 100, y + 10, "$bn", 17, k["muted"], c.bf, 600, "end"))
y += 30
for n, v, kind in rowsx:
    wt = 700 if kind in ("sub", "total") else 500; col = k["main"] if kind == "total" else (k["second"] if kind in ("in", "sub") else k["third"])
    c.add(T(c.M, y + pitch * 0.55, n, 21, k["ink"], c.bf, wt), R(bx, y + pitch * 0.2, bw * abs(v) / D["rev"], pitch * 0.5, col),
          T(c.W - c.M - 100, y + pitch * 0.55, ("−" if v < 0 else "") + f"{abs(v):.1f}", 21, k["ink"], c.nf, wt, "end"),
          T(c.W - c.M, y + pitch * 0.55, f"{abs(v) / D['rev'] * 100:.0f}¢", 21, k["ink"], c.nf, wt, "end"))
    if kind in ("sub", "total"): c.add(R(c.M, y + 2, c.W - 2 * c.M, 1.5, k["grid"]))
    y += pitch
done("X", c, "X", f"income statement as a table with inline bars and a cents column (FT / newsroom financial tables) · 9:10 · kit: {k['name']}")
# Y: simplified Sankey: money in -> costs, tax, profit 4:5
c = Card(KL[7], 1080, 1350, "Micron: $66.1bn in, $47.2bn kept", "Revenue plus other income, and where it went, Q1 FY2027", bar="top_thin", logo_style="text")
sankey(c, c.M, c.W - c.M, c.top + 40, c.bot)
done("Y", c, "Y", f"three-column Sankey: business units -> all money in -> costs, tax, profit (SankeyMATIC-style quarterly diagrams) · 4:5 · kit: {c.k['name']}")
# Z: grouped bars revenue vs profit, then vs now 5:4
c = Card(KL[8], 1080, 864, "Micron's profit grew faster than sales", "$bn, Q1 FY2026 vs Q1 FY2027", bar=None, logo_style="full", footer="logo_underline_bleed")
k = c.k; base = c.bot - 30; sc = (base - c.top - 50) / D["rev"]
for j, (lab, rv, nv) in enumerate([("Q1 FY2026", P["rev"], P["ni"]), ("Q1 FY2027", D["rev"], D["ni"])]):
    x = c.M + 140 + j * 420
    for m, (nm, val, col) in enumerate([("Revenue", rv, k["second"]), ("Profit", nv, k["main"])]):
        h = val * sc; c.add(R(x + m * 130, base - h, 110, h, col), T(x + m * 130 + 55, base - h - 10, money(val), 20, k["ink"], c.nf, 700, "middle"))
    c.add(T(x + 120, base + 30, lab, 20, k["ink"], c.bf, 600, "middle"))
c.add(R(c.M + 100, base, 860, 2, k["ink"]), R(c.W - c.M - 250, c.top + 10, 22, 22, k["second"]), T(c.W - c.M - 220, c.top + 29, "Revenue +366%", 19, k["ink"], c.bf, 500),
      R(c.W - c.M - 250, c.top + 44, 22, 22, k["main"]), T(c.W - c.M - 220, c.top + 63, "Profit 9.0x", 19, k["ink"], c.bf, 500))
done("Z", c, "Z", f"grouped columns, revenue and profit side by side, then vs now (Datawrapper column chart) · 5:4 · kit: {k['name']}")

# ---- J-M remixes (1080x1350, at least the default post's information)
# J: vertical waterfall with subtotals
c = Card(KL[9], 1080, 1350, ["How Micron makes money:", "$63.6bn in, $47.2bn kept"], "Q1 FY2027 · revenue split by business unit, then every cost", bar="top_thick", logo_style="full", footer="rule_above")
k = c.k; steps = [(n, v, "seg") for n, v, _ in D["seg"]] + [("Cost of goods", -D["cogs"], "out"), ("= Gross profit 87¢", None, "sub"), ("R&D", -D["rd"], "out"), ("Sales, admin", -D["sga"], "out"),
        ("= Operating profit 83¢", None, "sub"), ("Other income", D["other"], "seg"), ("Tax", -D["tax"], "out"), ("= Kept 74¢", None, "tot")]
x0w = c.M + 250; x1w = c.W - c.M - 110; sc = (x1w - x0w) / (D["rev"] + D["other"]); y = c.top + 10; pitch = (c.bot - y) / len(steps); run = 0
for n, v, kind in steps:
    if kind == "seg": a, b = run, run + v; run += v; col = k["second"]
    elif kind == "out": a, b = run + v, run; run += v; col = k["third"]
    else: a, b = 0, run; col = k["main"] if kind == "tot" else k["rest"]
    c.add(T(c.M, y + pitch * 0.62, n, 20, k["ink"], c.bf, 700 if kind in ("sub", "tot") else 500), R(x0w + a * sc, y + pitch * 0.18, (b - a) * sc, pitch * 0.64, col))
    val = money(abs(v)) if v is not None else money(run)
    c.add(T(x0w + b * sc + 10 if kind != "out" else x0w + a * sc - 10, y + pitch * 0.62, ("−" if (v or 0) < 0 else "") + val, 18, k["ink"], c.nf, 700, "start" if kind != "out" else "end"))
    y += pitch
c.add(T(c.M, c.bot + 22, "Revenue +366% and profit 9.0x on a year earlier", 18, k["muted"], c.bf, 500))
done("J", c, "J", f"line-by-line waterfall with subtotals and cents per $1 (income-statement waterfall galleries, Zhenmao waterfall vs Sankey) · kit: {k['name']}")
# K: top-to-bottom flow
c = Card(KL[10], 1080, 1350, "How Micron makes money", "Q1 FY2027 · money flows top to bottom, $bn", bar="top_thin", logo_style="text")
k = c.k; L = (c.W - 2 * c.M - 60) / (D["rev"] + D["other"]); xs = c.M; y0 = c.top + 60; y1 = y0 + 300; y2 = c.bot - 170
x = xs; c.add(T(c.M, y0 - 14, "Money in", 18, k["muted"], c.bf, 600))
ins = [(n, v, k["second"]) for n, v, _ in D["seg"]] + [("Other income", D["other"], k["rest"])]
for i, (n, v, col) in enumerate(ins):
    w = v * L; c.add(R(x, y0, w, 14, col))
    c.add(T(x + 4, y0 + 40 + (i % 2) * 44 if w < 150 else y0 + 40, money(v), 19, k["ink"], c.nf, 700), T(x + 4, y0 + 62 + (i % 2) * 44 if w < 150 else y0 + 62, n, 15, k["muted"], c.bf, 500))
    x += w
outs = [("Kept as profit", D["ni"], k["main"]), ("Tax", D["tax"], k["third"]), ("Cost of goods", D["cogs"], k["second"]), ("R&D", D["rd"], k["second"]), ("Sales, admin", D["sga"], k["second"])]
xo = xs; xi = xs; gapo = 15
for j, (n, v, col) in enumerate(outs):
    w = v * L
    p = f'M{xi:.1f},{y1:.1f} C{xi:.1f},{(y1+y2)/2:.1f} {xo:.1f},{(y1+y2)/2:.1f} {xo:.1f},{y2:.1f} L{xo+w:.1f},{y2:.1f} C{xo+w:.1f},{(y1+y2)/2:.1f} {xi+w:.1f},{(y1+y2)/2:.1f} {xi+w:.1f},{y1:.1f} Z'
    c.add(f'<path d="{p}" fill="{mix(col, 0.35, k["bg"])}"/>', R(xo, y2, w, 14, col))
    if w > 90: c.add(T(xo + 4, y2 + 44, money(v), 19, k["ink"], c.nf, 700))
    else: c.add(T(c.W - c.M, y2 + 104 + (j - 3) * 28, f"{n} {money(v)}", 18, k["ink"], c.nf, 700, "end"))
    if w > 90: c.add(T(xo + 4, y2 + 66, n + (f" · {v / D['rev'] * 100:.0f}¢ per $1" if n == "Kept as profit" else ""), 15, k["muted"], c.bf, 500))
    xi += w; xo += w + gapo
c.add(R(xs, y1 - 8, (D["rev"] + D["other"]) * L, 8, k["ink"]), T(xs, y1 - 20, f"All money in: {money(D['rev'] + D['other'])} (revenue {money(D['rev'])}, +366%)", 18, k["ink"], c.nf, 700))
done("K", c, "K", f"top-to-bottom flow, money in along the top, costs and profit along the bottom (vertical earnings Sankeys) · kit: {k['name']}")
# L: stacked columns from zero
c = Card(KL[11], 1080, 1350, ["Where Micron's money came", "from, and where it went"], "Q1 FY2027, $bn, both columns on one scale", bar="left_thick_44", logo_style="none")
k = c.k; base = c.bot - 40; sc = (base - c.top - 40) / (D["rev"] + D["other"]); cwid = 220
left = [(n, v, k["second"] if i % 2 == 0 else mix(k["second"], 0.6, k["bg"])) for i, (n, v, _) in enumerate(D["seg"])] + [("Other income", D["other"], k["rest"])]
right = [("Kept as profit", D["ni"], k["main"]), ("Tax", D["tax"], k["third"]), ("Cost of goods", D["cogs"], mix(k["third"], 0.55, k["bg"])), ("R&D + sales, admin", D["rd"] + D["sga"], k["rest"])]
for j, (parts, lab) in enumerate([(left, "Money in"), (right, "Money out")]):
    x = c.M + 170 + j * 420; y = base
    for n, v, col in parts:
        h = v * sc; y -= h; c.add(R(x, y, cwid, h, col, 0))
        tx = x - 14 if j == 0 else x + cwid + 14; an = "end" if j == 0 else "start"
        c.add(T(tx, y + h / 2 - 2, money(v), 20, k["ink"], c.nf, 700, an), T(tx, y + h / 2 + 20, n, 15, k["muted"], c.bf, 500, an))
    c.add(T(x + cwid / 2, base + 30, lab, 20, k["ink"], c.bf, 700, "middle"))
c.add(R(c.M + 140, base, c.W - 2 * c.M - 280, 2, k["ink"]), T(c.W - c.M, c.top + 20, "74¢ of every $1 kept", 24, k["main"], c.nf, 700, "end"))
done("L", c, "L", f"two stacked columns from zero, money in vs money out (stacked-columns-from-zero P&L charts) · no logo · kit: {k['name']}")
# M: KPI strip + Sankey remix (house information, kit look)
c = Card(KL[12], 1080, 1350, "How Micron makes money", "Q1 FY2027 · revenue $63.6bn (+366%) · net profit $47.2bn (9.0x)", bar="top_thick", logo_style="full", footer="divider")
k = c.k; kp = [("Revenue", D["rev"]), ("Gross profit", D["gp"]), ("Operating profit", D["op"]), ("Kept", D["ni"])]
for i, (n, v) in enumerate(kp):
    x = c.M + i * (c.W - 2 * c.M) / 4
    c.add(T(x, c.top + 10, n, 17, k["muted"], c.bf, 600), T(x, c.top + 50, money(v), 32, k["main"] if n == "Kept" else k["ink"], c.nf, 700), T(x, c.top + 76, f"{v / D['rev'] * 100:.0f}¢ per $1", 16, k["muted"], c.bf, 500))
sankey(c, c.M, c.W - c.M, c.top + 150, c.bot)
done("M", c, "M", f"KPI strip over a three-column Sankey, cents per $1 under each figure (earnings Sankeys from finance accounts) · kit: {k['name']}")
json.dump(made, open(os.path.join(OUT, "made.json"), "w"), indent=1)
print("ok", len(made))
