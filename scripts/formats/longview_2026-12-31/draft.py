#!/usr/bin/env python3
"""Parametric builder for the 31 Dec 2026 League One long view (How Germany makes its electricity, Ember monthly data 2015-Nov 2026),
used for the A-F looks and the R-Z / J-M drafts.   usage: draft.py SPEC.json OUT.svg   (writes OUT.svg and OUT.png)
All numbers come from data_all.json next to this file (monthly shares, and yearly shares 2015-2025 worked out from TWh); nothing typed.
Forms: area (monthly 100% stacked area), cols (yearly 100% columns), lines (yearly share lines from zero), multiples (one small yearly area
per source, one shared scale), slope / paired / change / twobars (2015 vs 2025), heat (wind + solar share, month by year grid)."""
import sys, os, json, html, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo, te_headbar
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
DA = json.load(open(os.path.join(HERE, "data_all.json")))
MX = DA["monthly"]["x"]; M8 = DA["monthly"]["bands8"]; AY = DA["annual"]["x"]; A8 = DA["annual"]["bands8"]
assert AY[0] == 2015 and AY[-1] == 2025 and len(MX) == 143
def grp(src, n):
    g = {"Coal": src["Coal"], "Gas": src["Gas"], "Nuclear": src["Nuclear"], "Wind": src["Wind"], "Solar": src["Solar"],
         "Other": [src["Oil and other"][i] + src["Bioenergy"][i] + src["Hydro"][i] for i in range(n)]}
    return g
MG = grp(M8, len(MX)); AG = grp(A8, len(AY))
for i in range(len(AY)): assert abs(sum(AG[k][i] for k in AG) - 100) < 0.01
assert round(AG["Coal"][0], 1) == 41.4 and round(AG["Coal"][-1], 1) == 19.8 and round(AG["Wind"][-1], 1) == 27.4 and round(AG["Solar"][-1], 1) == 18.8
STACK6 = ["Coal", "Gas", "Nuclear", "Other", "Solar", "Wind"]           # bottom to top
STACK8 = DA["order8"]
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 60)
bg, ink, muted, grid = S.get("bg", "#FFFFFF"), S.get("ink", "#1A1A1A"), S.get("muted", "#5A564F"), S.get("grid", "#DDD8CE")
HOUSE = {"Coal": "#2E2E2E", "Gas": "#DD7F2E", "Oil and other": "#A3978A", "Nuclear": "#9C4A8C", "Bioenergy": "#2E8F6C", "Hydro": "#17458F",
         "Solar": "#E8B83A", "Wind": "#3A6FC4", "Other": "#A3978A"}
if S.get("wind_light"): HOUSE["Wind"] = "#B5CBE6"
C = dict(HOUSE); C.update(S.get("cols", {}))
F = S.get("fonts", {"title": ["PT Serif", 700], "body": ["Libre Franklin", 400], "num": ["Libre Franklin", 600]}); FT, FB, FN = F["title"], F["body"], F["num"]
_fc = {}
def fpath(fam, wt, it=False):
    k = (fam, wt, it)
    if k not in _fc: _fc[k] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(wt, 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
    return _fc[k]
def tw(t, f, size, it=False): return ImageFont.truetype(fpath(f[0], f[1], it), 200).getlength(t) * size / 200
def fit(t, f, size, maxw, it=False): return min(size, size * 0.98 * maxw / max(tw(t, f, size, it), 1))
def rgb(h): h = h.lstrip("#"); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def mix(a, b, t): return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(rgb(a), rgb(b)))
def on(col):
    c = [v / 255 for v in rgb(col)]; c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return "#FFFFFF" if 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2] < 0.22 else "#161616"
o = []
def T(x, y, t, f, size, fill=None, anchor="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{size:.1f}" fill="{fill or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, fill, r=0): o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w, 0):.2f}" height="{max(h, 0):.2f}" fill="{fill}" rx="{r}"/>')
def L(x1, y1, x2, y2, col, sw=1.5, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def PG(p, fill): o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{fill}" stroke="{fill}" stroke-width="0.5"/>')
def PL(p, col, sw): o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
def CIR(x, y, r, fill, stroke=None, sw=0): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else "") + "/>")
def spread(items, gap, lo, hi):
    it = sorted(items, key=lambda a: a[0]); p = [a[0] for a in it]
    for _ in range(300):
        moved = False
        for i in range(1, len(p)):
            if p[i] - p[i - 1] < gap: d = (gap - (p[i] - p[i - 1])) / 2; p[i - 1] -= d; p[i] += d; moved = True
        p = [min(max(v, lo), hi) for v in p]
        if not moved: break
    for i in range(1, len(p)): p[i] = max(p[i], p[i - 1] + gap)
    return [(p[i], it[i][1]) for i in range(len(it))]
pc = lambda v: f"{v:.0f}%"
R(0, 0, W, H, bg)
left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "area"); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["How Germany makes its electricity"]); full = S.get("title_mode", "full") == "full"
sub = S.get("sub", "Share of electricity generation by source, every month, Jan 2015 – Nov 2026")
src = S.get("source", "Source: Ember monthly electricity data · net imports left out")
logo = S.get("logo", "full"); fv = S.get("footer", "logo_underline"); it_sub = S.get("italic_sub", False)
tsz = S.get("tsize", 58); hdr = S.get("header", "plain"); acc = S.get("accent", "#D94437"); bar = S.get("bar")
if S.get("show_footer", True):
    if logo == "full" and not S.get("logo_top"):
        svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 40), size=15, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
        o.append(svg_)
    else:
        ss = fit(src, FB, 15, CW - (150 if logo == "text" and not S.get("logo_top") else 0), it_sub); T(left, H - B - 6, src, FB, ss, muted, it=it_sub); ftop = H - B - 30
        if logo == "text" and not S.get("logo_top"): o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 56
else: ftop = H - B
if S.get("logo_top") and logo != "none":
    o.append(te_logo.logo(right, B, 44, mark=False) if logo == "text" else te_logo.lockup(right, B, 44))
def block(y):
    ax = W / 2 if ctr else left; an = "middle" if ctr else "start"
    if hdr == "redrule": R(left, y, CW, 4, acc); R(left, y, 70, 16, acc); y += 40
    if hdr == "kicker": T(left, y + 18, S.get("kicker", "Energy"), FN, 18, acc); y += 34
    if bar and S.get("show_title", True):
        sp = te_headbar.spec(bar, W)
        if sp["kind"] == "top": o.append(te_headbar.svg(bar, ax - (sp["w"] / 2 if ctr else 0), y, card_w=W, ink=ink)); y += sp["t"] + sp["gap"] - 10
    if S.get("show_title", True):
        lx = ax
        if full:
            t = " ".join(title); s = fit(t, FT, S.get("tsize_full", 62), CW - (170 if S.get("logo_top") and not chart_first else 0))
            y += s * 0.80; T(ax, y, t, FT, s, ink, an); y += s * 0.36
        else:
            y0 = y; x_ = ax
            if bar and te_headbar.spec(bar, W)["kind"] == "left": sp = te_headbar.spec(bar, W); x_ = left + sp["t"] + sp["gap"]
            for ln in title:
                s = fit(ln, FT, tsz, right - x_ - (170 if S.get("logo_top") else 0)); y += s * 1.0; T(x_, y, ln, FT, s, ink, an)
            if bar and te_headbar.spec(bar, W)["kind"] == "left": o.append(te_headbar.svg(bar, left, y0 + tsz * 0.22, y + tsz * 0.22, card_w=W, ink=ink))
            y += tsz * 0.30
    if S.get("show_sub", True) and sub:
        x_ = ax
        if bar and S.get("show_title", True) and not full and te_headbar.spec(bar, W)["kind"] == "left": sp = te_headbar.spec(bar, W); x_ = left + sp["t"] + sp["gap"]
        s = fit(sub, FB, 22, right - x_ - (170 if S.get("logo_top") and not S.get("show_title", True) else 0), it_sub); y += 30; T(x_, y, sub, FB, s, muted, an, it=it_sub); y += 12
    return y
if chart_first:
    o_save = len(o); yb = block(0); del o[o_save:]
    ty0 = ftop - 44 - yb; block(ty0); ctop, cbot = B + (62 if S.get("logo_top") else 6), ty0 - 56
else:
    ctop = block(B) + 30; cbot = ftop - 26
lab = S.get("lab", 18)
def endlabels(xe, items, lo, hi, size=18, anchor="start", gap=None, vals=True):
    for y, (name, val, col) in spread(items, gap or (size * 2.55 if vals else size * 1.4), lo + size, hi - size * 0.4):
        T(xe, y + (-2 if vals else size * 0.35), name, FN, size, ink, anchor)
        if vals: T(xe, y + size * 1.05, val, FB, size * 0.92, muted, anchor)
if form == "area":
    bands = STACK8 if S.get("bands", 8) == 8 else STACK6; V = M8 if bands is STACK8 else MG
    if bands is STACK6: V = MG
    n = len(MX); ew = S.get("end_w", 128); lw = S.get("left_w", 52)
    pl, pr, pt, pb = left + lw, right - ew, ctop + 6, cbot - 30
    X = lambda i: pl + (pr - pl) * (MX[i] - MX[0]) / (MX[-1] - MX[0]); Y = lambda v: pb - v / 100 * (pb - pt)
    cum = [0.0] * n
    for k in bands:
        top = [cum[i] + V[k][i] for i in range(n)]
        PG([(X(i), Y(top[i])) for i in range(n)] + [(X(i), Y(cum[i])) for i in reversed(range(n))], C[k]); cum = top
    for v in (0, 50, 100): T(pl - 8, Y(v) + 6, f"{v}%", FB, 15, muted, "end")
    for yv in range(2015, 2027, S.get("tick_every", 2)):
        xx = pl + (pr - pl) * (yv - MX[0]) / (MX[-1] - MX[0]); T(xx, pb + 24, str(yv), FB, 16, muted, "middle")
    c0 = 0; items = []
    for k in bands:
        a25 = A8[k][-1] if k in A8 else AG[k][-1]
        items.append((Y(c0 + V[k][-1] / 2), (k, f"{a25:.0f}% in 2025", C[k]))); c0 += V[k][-1]
    endlabels(pr + 12, items, pt, pb, size=lab * (0.85 if bands is STACK8 else 1), vals=S.get("end_vals", bands is STACK6))
elif form == "cols":
    n = len(AY); ew = S.get("end_w", 120); pl, pr, pt, pb = left + 8, right - ew, ctop + 6, cbot - 30
    Y = lambda v: pb - v / 100 * (pb - pt); cw = (pr - pl) / n; bw = cw * S.get("bar_w", 0.78); X = lambda i: pl + cw * (i + 0.5)
    for i in range(n):
        c0 = 0
        for k in STACK6:
            R(X(i) - bw / 2, Y(c0 + AG[k][i]), bw, Y(c0) - Y(c0 + AG[k][i]) + 0.4, C[k])
            if Y(c0) - Y(c0 + AG[k][i]) >= 24 and S.get("vals_in", True): T(X(i), Y(c0 + AG[k][i] / 2) + 6, f"{AG[k][i]:.0f}", FN, 15, on(C[k]), "middle")
            c0 += AG[k][i]
        T(X(i), pb + 24, str(AY[i]) if i in (0, n - 1) or AY[i] % 2 else "’" + str(AY[i])[2:], FB, 16, muted, "middle")
    c0 = 0; items = []
    for k in STACK6: items.append((Y(c0 + AG[k][-1] / 2), (k, pc(AG[k][-1]), C[k]))); c0 += AG[k][-1]
    endlabels(X(n - 1) + bw / 2 + 12, items, pt, pb, size=lab, vals=False)
elif form == "lines":
    names = S.get("only", ["Coal", "Wind", "Solar", "Gas", "Nuclear"]); top_v = 45; ew = S.get("end_w", 150); n = len(AY)
    pl, pr, pt, pb = left + 50, right - ew, ctop + 10, cbot - 30
    X = lambda i: pl + (pr - pl) * i / (n - 1); Y = lambda v: pb - v / top_v * (pb - pt)
    for v in range(0, top_v + 1, 10 if pb - pt > 300 else 20):
        L(pl, Y(v), pr, Y(v), grid if v else ink, 1 if v else 1.6); T(pl - 8, Y(v) + 6, f"{v}%", FB, 15, muted, "end")
    for k in names: PL([(X(i), Y(AG[k][i])) for i in range(n)], C[k], S.get("lw", 5)); CIR(X(n - 1), Y(AG[k][-1]), 6, C[k]); CIR(X(0), Y(AG[k][0]), 4.5, C[k])
    for i in range(n):
        if AY[i] % 2 == 1 or i == n - 1: T(X(i), pb + 24, str(AY[i]), FB, 16, muted, "middle")
    endlabels(pr + 14, [(Y(AG[k][-1]), (k, pc(AG[k][-1]), C[k])) for k in names], pt, pb, size=lab)
elif form == "multiples":
    names = S.get("order", ["Coal", "Nuclear", "Gas", "Wind", "Solar", "Other"]); cols_n = S.get("grid_cols", 2); n = len(AY)
    rows_n = -(-len(names) // cols_n); gx, gy = 34, 24; pw = (CW - gx * (cols_n - 1)) / cols_n; ph = (cbot - ctop - gy * (rows_n - 1)) / rows_n; top_v = 45
    for j, k in enumerate(names):
        x0 = left + (j % cols_n) * (pw + gx); y0 = ctop + (j // cols_n) * (ph + gy); pt, pb = y0 + 50, y0 + ph - 20
        X = lambda i: x0 + pw * i / (n - 1); Y = lambda v: pb - v / top_v * (pb - pt)
        T(x0, y0 + 20, k if k != "Other" else "Other (bio, hydro, oil)", FN, 20, ink); T(x0, y0 + 41, f"{pc(AG[k][0])} in 2015 → {pc(AG[k][-1])} in 2025", FB, 15, muted)
        for v in (20, 40): L(x0, Y(v), x0 + pw, Y(v), grid, 1)
        PG([(X(i), Y(AG[k][i])) for i in range(n)] + [(x0 + pw, pb), (x0, pb)], C[k]); L(x0, pb, x0 + pw, pb, ink, 1.4)
        T(x0, pb + 17, "2015", FB, 13.5, muted); T(x0 + pw, pb + 17, "2025", FB, 13.5, muted, "end")
elif form in ("slope", "paired", "change", "dumbbell"):
    a_ = {k: AG[k][0] for k in AG}; b_ = {k: AG[k][-1] for k in AG}
    names = sorted(AG, key=lambda k: -b_[k]) if form != "change" else sorted(AG, key=lambda k: -(b_[k] - a_[k]))
    if form == "slope":
        top_v = 45; pl, pr, pt, pb = left + 170, right - 170, ctop + 44, cbot - 10; Y = lambda v: pb - v / top_v * (pb - pt)
        T(pl, ctop + 20, "2015", FN, 22, ink, "middle"); T(pr, ctop + 20, "2025", FN, 22, ink, "middle")
        L(pl, pt - 6, pl, pb, grid, 1.5); L(pr, pt - 6, pr, pb, grid, 1.5); L(pl - 20, pb, pr + 20, pb, ink, 1.4); T(pl - 26, pb + 5, "0%", FB, 15, muted, "end")
        for k in names: PL([(pl, Y(a_[k])), (pr, Y(b_[k]))], C[k], 5); CIR(pl, Y(a_[k]), 7, C[k]); CIR(pr, Y(b_[k]), 7, C[k])
        for y, (k, val, col) in spread([(Y(a_[k]), (k, pc(a_[k]), C[k])) for k in names], 25, pt, pb): T(pl - 16, y + 6, f"{k}  {val}", FN, 18, ink, "end")
        for y, (k, val, col) in spread([(Y(b_[k]), (k, pc(b_[k]), C[k])) for k in names], 25, pt, pb): T(pr + 16, y + 6, f"{val}  {k}", FN, 18, ink)
    elif form == "change":
        lw_ = max(tw(k, FN, 21) for k in names) + 18; rh = (cbot - ctop - 8) / len(names)
        lo_, hi_ = min(b_[k] - a_[k] for k in names), max(b_[k] - a_[k] for k in names)
        pl, pr = left + lw_ + 80, right - 90; k_ = (pr - pl) / (hi_ - lo_); zero = pl - lo_ * k_
        L(zero, ctop, zero, cbot - 6, ink, 1.6)
        for j, k in enumerate(names):
            yc = ctop + rh * (j + 0.5); d = b_[k] - a_[k]; bh = min(rh * 0.5, 46)
            T(left, yc - 2, k, FN, 21, ink); T(left, yc + 20, f"{pc(a_[k])} → {pc(b_[k])}", FB, 15.5, muted)
            R(zero if d >= 0 else zero + d * k_, yc - bh / 2, abs(d) * k_, bh, C[k])
            T(zero + d * k_ + (10 if d >= 0 else -10), yc + 7, f"{d:+.0f} pts".replace("-", "−"), FN, 20, ink, "start" if d >= 0 else "end")
    else:
        lw_ = max(tw(k, FN, 21) for k in names) + 18; rh = (cbot - ctop - 34) / len(names)
        top_v = 45; pl, pr = left + lw_, right - 70; Xv = lambda v: pl + v / top_v * (pr - pl)
        T(pl, ctop + 14, "Share of generation:", FB, 17, muted); kx = pl + tw("Share of generation:", FB, 17) + 20
        if form == "paired":
            R(kx, ctop + 1, 26, 15, mix(ink, bg, 0.6)); T(kx + 34, ctop + 14, "2015", FB, 17, ink); R(kx + 100, ctop + 1, 26, 15, ink); T(kx + 134, ctop + 14, "2025", FB, 17, ink)
        else:
            CIR(kx + 8, ctop + 8, 7, bg, ink, 2.5); T(kx + 24, ctop + 14, "2015", FB, 17, ink); CIR(kx + 98, ctop + 8, 8, ink); T(kx + 114, ctop + 14, "2025", FB, 17, ink)
        L(pl, ctop + 30, pl, cbot, ink, 1.4)
        for j, k in enumerate(names):
            yc = ctop + 34 + rh * (j + 0.5); a, b = a_[k], b_[k]; T(left, yc + 7, k, FN, 21, ink)
            if form == "paired":
                bh = min(rh * 0.34, 30); R(pl, yc - bh - 1, Xv(a) - pl, bh, mix(C[k], bg, 0.55)); R(pl, yc + 1, Xv(b) - pl, bh, C[k])
                T(Xv(a) + 8, yc - bh / 2 + 5, pc(a), FB, 16.5, muted); T(Xv(b) + 8, yc + bh / 2 + 7, pc(b), FN, 18, ink)
            else:
                L(Xv(a), yc, Xv(b), yc, mix(C[k], bg, 0.35), 7); CIR(Xv(a), yc, 9, bg, C[k], 3.5); CIR(Xv(b), yc, 11, C[k])
                lo2, hi2 = (a, b) if a < b else (b, a)
                if Xv(lo2) - pl > 60: T(Xv(lo2) - 18, yc + 6, pc(lo2), FB, 17, ink if lo2 == b else muted, "end")
                else: T(Xv(lo2), yc - 18, pc(lo2), FB, 17, ink if lo2 == b else muted, "middle")
                T(Xv(hi2) + 18, yc + 6, pc(hi2), FB, 17, ink if hi2 == b else muted)
elif form == "twobars":
    order = S.get("order", ["Coal", "Gas", "Nuclear", "Other", "Solar", "Wind"]); bh = S.get("bar_h", 80)
    pl, pr = left, right; y1 = ctop + 92; y2 = cbot - 92 - bh; k_ = (pr - pl) / 100
    T(pl, y1 - 62, "2015", FN, 24, ink); T(pl, y2 + bh + 80, "2025", FN, 24, ink)
    def seg(i):
        x = pl; out = []
        for k in order: out.append((k, x, AG[k][i] * k_)); x += AG[k][i] * k_
        return out
    s1, s2 = seg(0), seg(len(AY) - 1)
    for (k, xa, wa), (_, xb, wb) in zip(s1, s2):
        PG([(xa, y1 + bh), (xa + wa, y1 + bh), (xb + wb, y2), (xb, y2)], mix(C[k], bg, 0.62)); R(xa, y1, wa, bh, C[k]); R(xb, y2, wb, bh, C[k])
    for segs, yb_, i, up in ((s1, y1, 0, True), (s2, y2, len(AY) - 1, False)):
        its = [(x + w / 2, (k, x + w / 2, w)) for k, x, w in segs if w > 0.5]
        for xc, (k, x0_, w_) in spread(its, S.get("lab_gap", 100), pl + 44, pr - 44):
            ya = yb_ - 34 if up else yb_ + bh + 32
            if abs(xc - x0_) > 6: L(x0_, yb_ - 2 if up else yb_ + bh + 2, xc, yb_ - 12 if up else yb_ + bh + 12, muted, 1.1)
            T(xc, ya, k, FN, 16.5, ink, "middle"); T(xc, ya + 19, pc(AG[k][i]), FB, 15.5, muted, "middle")
    if AG["Nuclear"][-1] < 0.5: T(pr, y2 + bh + 80, "Nuclear: 0% (last reactors closed April 2023)", FB, 15, muted, "end")
elif form == "heat":
    fam = S.get("heat", ["#F5E3B5", "#E8B83A", "#B5D9CB", "#2E8F6C", "#0B6348"])
    yrs = list(range(2015, 2027)); pl = left + 58; pt = ctop + 34; pr = right; pb = cbot - 52
    cw_ = (pr - pl) / 12; chh = (pb - pt) / len(yrs)
    for j, mn in enumerate("JFMAMJJASOND"): T(pl + cw_ * (j + 0.5), pt - 10, mn, FN, 16, muted, "middle")
    cuts = [20, 30, 40, 50]
    def colr(v):
        return fam[sum(v >= c for c in cuts)]
    for i, x in enumerate(MX):
        y = int(round(x)) if abs(x - round(x)) < 1e-6 else int(x); mo = int(round((x - int(x)) * 12))
        y = int(x + 1e-6); mo = int(round((x - y) * 12)); v = M8["Wind"][i] + M8["Solar"][i]
        cx = pl + cw_ * mo; cy = pt + chh * (y - 2015); R(cx + 1.5, cy + 1.5, cw_ - 3, chh - 3, colr(v), 3)
        T(cx + cw_ / 2, cy + chh / 2 + 6, f"{v:.0f}", FN, min(16, chh * 0.42), on(colr(v)), "middle")
    for j, y in enumerate(yrs): T(pl - 10, pt + chh * (j + 0.5) + 6, str(y), FB, 16, muted, "end")
    lx = pl; ly = cbot - 22
    T(lx, ly + 5, "Wind + solar share:", FB, 16, muted); lx += tw("Wind + solar share:", FB, 16) + 14
    for v, lb in ((10, "under 20%"), (25, "20-29%"), (35, "30-39%"), (45, "40-49%"), (55, "50%+")):
        R(lx, ly - 10, 30, 18, colr(v), 3); T(lx + 36, ly + 5, lb, FB, 15, ink); lx += 46 + tw(lb, FB, 15)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT, "w").write(svg); subprocess.run(["rsvg-convert", OUT, "-o", OUT[:-4] + ".png"], check=True); print("ok", OUT)
