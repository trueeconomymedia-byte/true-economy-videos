#!/usr/bin/env python3
"""Parametric builder for the 12 Dec 2026 inflation_pocket post (US federal minimum wage buying power), used for the A-F looks and the
R-Z / J-M drafts. usage: draft.py SPEC.json OUT.svg   (numbers come from post.json; every derived figure is computed here)"""
import sys, json, math, subprocess, html
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
P = json.load(open("/tmp/work/post.json")); WAGE = P["wage"]; cpi = P["cpi_u_nsa"]; base = cpi["2009-07"]; last = cpi["2026-11"]
pts = []
for k, v in cpi.items():
    y, m = map(int, k.split("-")); pts.append((y + (m - 0.5) / 12, WAGE * base / v, WAGE * v / base, k))
REAL = WAGE * base / last; LOST = WAGE - REAL; NEED = WAGE * last / base; PCT = 100 * (1 - base / last); UP = 100 * (last / base - 1)
assert f"{REAL:.2f}" == "4.65" and f"{LOST:.2f}" == "2.60" and f"{NEED:.2f}" == "11.31" and round(PCT) == 36 and round(UP) == 56
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FBF9F0"), S.get("ink", "#111111"), S.get("muted", "#5A554B"), S.get("grid", "#CFC8B8")
CK, CL = S.get("c_keep", "#3670D0"), S.get("c_lost", "#D94437")
F = S.get("fonts", {"title": ["PT Serif", 700], "body": ["Liberation Serif", 400], "num": ["Liberation Serif", 700]})
FT, FB, FN = F["title"], F["body"], F["num"]
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; Bb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, Bb))
def lum(h): r, g, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g + 0.114 * b
CKL, CLL = mix(CK, bg, S.get("tint", 0.66)), mix(CL, bg, S.get("tint", 0.66))
CKD = CK if lum(CK) < 110 else mix(CK, ink, 0.35); CLD = CL if lum(CL) < 95 else mix(CL, ink, 0.30)
_fc = {}
def fpath(fam, wt, it=False):
    k = (fam, wt, it)
    if k not in _fc: _fc[k] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(wt, 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
    return _fc[k]
def tw(t, f, size, it=False): return ImageFont.truetype(fpath(f[0], f[1], it), 200).getlength(t) * size / 200
def fit(t, f, size, maxw, it=False): return min(size, size * 0.95 * maxw / max(tw(t, f, size, it), 1))
o = []
def T(x, y, t, f, size, fill=None, anchor="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{size:.1f}" fill="{fill or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, fill, r=0): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" rx="{r}"/>')
def L(x1, y1, x2, y2, col, sw=2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def PG(p, fill): o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{fill}"/>')
def PL(p, col, sw): o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
def C(x, y, r, fill, stroke=None, sw=0): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else "") + "/>")
R(0, 0, W, H, bg)
left, right = B, W - B; CWd = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "area"); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["America's $7.25 minimum wage", "buys 36% less than in 2009"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "Buying power of the US federal minimum wage, in July 2009 dollars · July 2009 to November 2026")
take = S.get("takeaway", f"Prices have risen {UP:.0f}% since July 2009. The wage has not moved."); take_pos = S.get("take_pos", "under")
src = S.get("source", "Source: US Department of Labor · BLS Consumer Price Index (CPI-U), November 2026")
logo = S.get("logo", "full"); fv = S.get("footer", "logo_underline"); it_sub = S.get("italic_sub", True)
# ---- footer (one of the four fixed footers; words-only and no-logo variants keep the one-line source)
if logo == "full" and not S.get("logo_top"):
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 44), size=16, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
    o.append(svg_)
else:
    ss = fit(src, FB, 16, CWd - (150 if logo == "text" else 0), it_sub); T(left, H - B - 6, src, FB, ss, muted, it=it_sub); ftop = H - B - 34
    if logo == "text": o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
def block(y, measure=False):
    """headline + subheading (+ takeaway under the title); returns the y under it"""
    ax = W / 2 if ctr else left; an = "middle" if ctr else "start"
    if S.get("show_title", True):
        hd = S.get("header", "plain")
        if hd == "rule" and not measure: R(left, y, 96, 7, S.get("accent", CL))
        if hd == "bar" and not measure: R(left, y, 64, 9, ink)
        if hd in ("rule", "bar"): y += 30
        lines = [" ".join(title)] if full else title
        ts = min(fit(l, FT, S.get("tsize", 96 if full else 60), CWd) for l in lines)
        if full and ts < 44: lines = title; ts = min(fit(l, FT, 80, CWd) for l in lines)
        for l in lines:
            y += ts * 0.92
            if not measure: T(ax, y, l, FT, ts, ink, an)
            y += ts * S.get("lead", 0.16)
        y += 10
    if sub:
        ssz = fit(sub, FB, S.get("sub_size", 25), CWd, it_sub)
        if ssz < 19:
            ws = sub.split(" · ") if " · " in sub else [sub[:len(sub) // 2], sub[len(sub) // 2:]]; ssz = min(fit(w_, FB, 25, CWd, it_sub) for w_ in ws)
        else: ws = [sub]
        for w_ in ws:
            y += ssz * 1.25
            if not measure: T(ax, y, w_, FB, ssz, muted, an, it_sub)
    if take and take_pos == "title":
        y += 34 + 6; tz = fit(take, FN, 27, CWd)
        if not measure: T(ax, y, take, FN, tz, ink, an)
    return y + 12
if chart_first:
    bh = block(0, True); ty = ftop - 40 - bh; block(ty); cy0 = B; cy1 = ty - 62
    if logo == "full" and S.get("logo_top"): o.append(te_logo.logo(right, B - 6, 50)); cy0 = B + 62
else:
    cy0 = block(B) + 30; cy1 = ftop - 26
    if take and take_pos == "under": tz = fit(take, FN, 28, CWd); T(left, ftop - 22, take, FN, tz, ink); cy1 = ftop - 22 - tz - 26
x0, x1, y0, y1 = left, right, cy0, cy1
money = lambda v: f"${v:.2f}"
def callouts(gx, yw, yr, anchor="end", big=1.0, ser=None):
    cap = "an hour lost to rising prices"; nb = yw + 74 * big; two = False
    if ser:
        xl = gx - tw(cap, FN, 23) - 6; ya = min(y_ for x_, y_ in ser if x_ >= xl - 40)
        two = nb + 32 > ya - 14
    if two:
        nz = min(58 * big, 46); nb = yw + nz * 0.92 + 8
        T(gx, nb, money(LOST), FN, nz, CLD, anchor); T(gx, nb + 26, "an hour lost to", FN, 21, ink, anchor); T(gx, nb + 50, "rising prices", FN, 21, ink, anchor)
    else:
        T(gx, nb, money(LOST), FN, 58 * big, CLD, anchor); T(gx, nb + 32, cap, FN, 23, ink, anchor)
    T(gx, yr + 92 * big, money(REAL), FN, 78 * big, CKD, anchor); T(gx, yr + 92 * big + 36, "what $7.25 buys now,", FN, 24, ink, anchor); T(gx, yr + 92 * big + 66, "in July 2009 dollars", FN, 24, ink, anchor)
if form in ("area", "line", "need"):
    ax = 56; px0 = x0 + ax; px1 = x1 - 12; py0 = y0 + 44; py1 = y1 - 44; T0, T1 = pts[0][0], pts[-1][0]
    VM = 12.0 if form == "need" else 8.0; ticks = (0, 4, 8, 12) if form == "need" else (0, 2, 4, 6)
    X = lambda t: px0 + (px1 - px0) * (t - T0) / (T1 - T0); Y = lambda v: py1 - (py1 - py0) * v / VM
    ser = [(X(t), Y(n if form == "need" else r)) for t, r, n, _ in pts]; yw = Y(WAGE)
    if form == "area": PG([(px0, py1)] + ser + [(px1, py1)], CKL); PG(ser + [(px1, yw), (px0, yw)], CLL)
    if form == "need": PG(ser + [(px1, yw), (px0, yw)], CLL); PG([(px0, py1), (px0, yw), (px1, yw), (px1, py1)], CKL)
    for v in ticks:
        if v: L(px0, Y(v), px1, Y(v), mix(ink, bg, 0.78) if form != "line" else grid, 1.5, "2 8")
        T(px0 - 12, Y(v) + 7, f"${v}", FN, 20, muted, "end")
    R(px0, py1 - 2, px1 - px0, 4, ink); L(px0, yw, px1, yw, ink, 3, "3 8")
    PL(ser, CL if form == "need" else CK, 6)
    for (sx, sy) in ser[1:-1]: C(sx, sy, 4, CL if form == "need" else CK)
    C(ser[0][0], ser[0][1], 8, ink); C(ser[-1][0], ser[-1][1], 9, CL if form == "need" else CK)
    for yr in (2010, 2014, 2018, 2022, 2026):
        tx = X(yr + 6.5 / 12); R(tx - 1, py1 + 2, 2, 9, muted); T(tx, py1 + 36, str(yr), FN, 21, muted, "middle")
    gx = px1 - 20
    if form == "need":
        T(px0 + 4, yw + 36, "The wage: $7.25 an hour, unchanged since July 2009", FN, fit("The wage: $7.25 an hour, unchanged since July 2009", FN, 23, px1 - px0 - 10), ink)
        ye = ser[-1][1]; T(gx, yw + 150, money(NEED), FN, 74, CLD, "end"); T(gx, yw + 186, "an hour: what it would take now", FN, 23, ink, "end"); T(gx, yw + 214, "to buy what $7.25 bought in 2009", FN, 23, ink, "end")
        T(gx, (ye + yw) / 2 + 34, money(NEED - WAGE), FN, 44, CLD, "end"); T(gx, (ye + yw) / 2 + 62, "an hour short", FN, 22, ink, "end")
    else:
        lab = "The wage on the payslip: $7.25 an hour, unchanged since July 2009"; T(px0 + 4, yw - 16, lab, FN, fit(lab, FN, 24, px1 - px0 - 10), ink)
        big = min(1.0, (py1 - py0) / 620); callouts(gx, yw, ser[-1][1], big=big, ser=ser)
elif form == "cols":
    py0 = y0 + 44; py1 = y1 - 44; n = len(pts); xr = x1 - 250; pitch = (xr - x0) / n; bw = pitch * S.get("bar", 0.62); VM = 8.0
    Y = lambda v: py1 - (py1 - py0) * v / VM
    for i, (t, r, nd, k) in enumerate(pts):
        bx = x0 + i * pitch + (pitch - bw) / 2; fin = i == n - 1
        R(bx, Y(r), bw, py1 - Y(r), CK if fin else mix(CK, bg, 0.35)); R(bx, Y(WAGE), bw, Y(r) - Y(WAGE), CL if fin else CLL)
        if i in (0, 5, 9, 13) or fin: T(bx + bw / 2, py1 + 32, "Nov 2026" if fin else k[:4], FN, 19, muted, "middle")
    R(x0, py1 - 2, xr - x0, 4, ink)
    lab = "Every column is the same $7.25 an hour. Blue: what it still buys in July 2009 dollars"; T(x0, Y(WAGE) - 16, lab, FN, fit(lab, FN, 23, CWd), ink)
    gx = xr + 14
    T(gx, Y(WAGE) + 52, money(LOST), FN, 50, CLD); T(gx, Y(WAGE) + 82, "an hour lost to", FN, 22, ink); T(gx, Y(WAGE) + 108, "rising prices", FN, 22, ink)
    T(gx, Y(REAL) + 66, money(REAL), FN, 66, CKD); T(gx, Y(REAL) + 98, "what $7.25 buys now,", FN, 22, ink); T(gx, Y(REAL) + 124, "in July 2009 dollars", FN, 22, ink)
elif form == "bars2":
    py0 = y0 + 50; py1 = y1 - 50; VM = 8.0; Y = lambda v: py1 - (py1 - py0) * v / VM; bw = CWd * 0.27; g = CWd * 0.14; bxa = x0 + (CWd - 2 * bw - g) / 2 - CWd * 0.1; bxb = bxa + bw + g
    R(bxa, Y(WAGE), bw, py1 - Y(WAGE), CK); R(bxb, Y(REAL), bw, py1 - Y(REAL), CK); R(bxb, Y(WAGE), bw, Y(REAL) - Y(WAGE), CLL)
    L(bxa, Y(WAGE), bxb + bw + 20, Y(WAGE), ink, 3, "3 8"); R(x0, py1 - 2, x1 - x0, 4, ink)
    T(bxa + bw / 2, py1 + 36, "July 2009", FN, 26, ink, "middle"); T(bxb + bw / 2, py1 + 36, "November 2026", FN, 26, ink, "middle")
    wt = "#FFFFFF" if lum(CK) < 150 else ink
    T(bxa + bw / 2, Y(WAGE) + 70, "$7.25", FN, 58, wt, "middle"); T(bxa + bw / 2, Y(WAGE) + 104, "wage and what it bought", FN, fit("wage and what it bought", FN, 22, bw - 16), wt, "middle")
    T(bxb + bw / 2, Y(REAL) + 70, money(REAL), FN, 58, wt, "middle"); T(bxb + bw / 2, Y(REAL) + 104, "what $7.25 buys now", FN, fit("what $7.25 buys now", FN, 22, bw - 16), wt, "middle"); T(bxb + bw / 2, Y(REAL) + 132, "in July 2009 dollars", FN, fit("in July 2009 dollars", FN, 22, bw - 16), wt, "middle")
    T(bxb + bw / 2, (Y(WAGE) + Y(REAL)) / 2 + 12, money(LOST), FN, 44, CLD, "middle")
    T(bxb + bw + 26, (Y(WAGE) + Y(REAL)) / 2 - 4, "an hour lost to", FN, 23, ink); T(bxb + bw + 26, (Y(WAGE) + Y(REAL)) / 2 + 24, "rising prices", FN, 23, ink)
    T(bxb + bw + 26, Y(WAGE) + 8, "still $7.25 on the payslip", FN, fit("still $7.25 on the payslip", FN, 22, x1 - bxb - bw - 28), muted)
elif form == "hbars":
    rows = [("2009-07", "July 2009"), ("2014-07", "July 2014"), ("2018-07", "July 2018"), ("2022-07", "July 2022"), ("2026-11", "November 2026")]
    lw = 190; bx = x0 + lw; mw = x1 - bx - 8; py0 = y0 + 50; pitch = (y1 - py0) / len(rows); bh = pitch * 0.56
    if not S.get("no_barlabel"):
        lab = "Each bar is $7.25 an hour: what it buys in July 2009 dollars, and what rising prices took"; T(x0, y0 + 22, lab, FN, fit(lab, FN, 23, CWd), ink)
    else: py0 = y0 + 10
    for i, (k, nm) in enumerate(rows):
        r = WAGE * base / cpi[k]; by = py0 + i * pitch + (pitch - bh) / 2; fin = i == len(rows) - 1; wk = mw * r / WAGE
        T(x0, by + bh / 2 + 8, nm, FN, 23, ink); R(bx, by, wk, bh, CK if fin else mix(CK, bg, 0.35)); R(bx + wk, by, mw - wk, bh, CL if fin else CLL)
        T(bx + wk - 12, by + bh / 2 + 11, money(r), FN, 32, "#FFFFFF" if lum(CK if fin else mix(CK, bg, 0.35)) < 150 else ink, "end")
        if WAGE - r > 1.0: T(bx + mw - 12, by + bh / 2 + 9, "−" + money(WAGE - r), FN, 25, "#FFFFFF" if (fin and lum(CL) < 150) else ink, "end")
elif form == "coins":
    n = 29; cols = S.get("coin_cols", 10); rws = math.ceil(n / cols); py0 = y0 + 96; d = min((x1 - x0) / cols, (y1 - py0 - 60) / rws); r = d * 0.42; keep = REAL / 0.25
    lab = "29 quarters = $7.25, one hour at the US federal minimum wage"; T(x0, y0 + 26, lab, FN, fit(lab, FN, 25, CWd), ink)
    T(x0, y0 + 60, f"Blue: the {keep:.1f} quarters it still buys in July 2009 dollars. Outlined: {n - keep:.1f} lost to rising prices", FB, fit(f"Blue: the {keep:.1f} quarters it still buys in July 2009 dollars. Outlined: {n - keep:.1f} lost to rising prices", FB, 22, CWd), muted)
    ox = x0 + ((x1 - x0) - cols * d) / 2
    for i in range(n):
        cx = ox + (i % cols + 0.5) * d; cy = py0 + (i // cols + 0.5) * d; f = max(0.0, min(1.0, keep - i))
        C(cx, cy, r, CLL, CL, 2.5)
        if f >= 1: C(cx, cy, r, CK)
        elif f > 0:      # area-true partial coin: solve the chord so the filled segment is f of the circle's area
            lo, hi = -1.0, 1.0
            for _ in range(40):
                m = (lo + hi) / 2; a = (math.acos(-m) + m * math.sqrt(1 - m * m)) / math.pi
                lo, hi = (m, hi) if a < f else (lo, m)
            xc = cx + r * (lo + hi) / 2; hgt = math.sqrt(max(r * r - (xc - cx) ** 2, 0))
            o.append(f'<path d="M{xc:.1f},{cy - hgt:.1f} A{r:.1f},{r:.1f} 0 {1 if f > 0.5 else 0},0 {xc:.1f},{cy + hgt:.1f} Z" fill="{CK}"/>')
        T(cx, cy + 6, "25c", FN, r * 0.42, "#FFFFFF" if f >= 1 and lum(CK) < 150 else ink, "middle")
    yb = py0 + rws * d + 44; T(x0, yb, f"{money(REAL)} of buying power left", FN, 34, CKD); T(x1, yb, f"{money(LOST)} lost", FN, 34, CLD, "end")
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
