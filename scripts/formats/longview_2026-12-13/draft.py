#!/usr/bin/env python3
"""Parametric builder for the 13 Dec 2026 League One long view (share of world GDP by economy, yearly 1990-2025, World Bank), used for the
A-F looks and the R-Z / J-M drafts.   usage: draft.py SPEC.json OUT.svg   (writes OUT.svg and a PNG next to it)
Numbers come from data.json next to this file; every derived figure (changes, rest of world) is computed here, nothing is typed.
Forms: area (100% stacked area of the real yearly points), cols (36 yearly 100% columns), cols5 (100% columns every five years),
lines (yearly share lines from zero), multiples (one small area per economy, one shared scale), slope, paired, dumbbell (1990 vs 2025),
change (change in percentage points 1990-2025), twobars (1990 and 2025 as two joined 100% bars). All scales linear from zero."""
import sys, os, json, html, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
D = json.load(open(os.path.join(HERE, "data.json")))
YR = D["x"]; V = {b["name"]: b["values"] for b in D["bands"]}; STACK = [b["name"] for b in D["bands"]]     # bottom to top
n = len(YR)
assert YR[0] == 1990 and YR[-1] == 2025 and n == 36 and all(abs(sum(V[k][i] for k in V) - 100) < 0.01 for i in range(n))
assert round(V["China"][-1], 1) == 16.5 and round(V["Japan"][0], 1) == 14.1 and round(V["United States"][-1], 1) == 26.0
SHORT = {"United States": "US", "Rest of world": "Rest of world"}
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 60)
bg, ink, muted, grid = S.get("bg", "#FAF7F0"), S.get("ink", "#1A1A1A"), S.get("muted", "#5A564F"), S.get("grid", "#DDD8CE")
HOUSE = {"Japan": "#A8479B", "China": "#D94437", "India": "#E58A2E", "Rest of world": "#A3A3A3", "UK": "#22387F", "EU": "#F0C33A", "United States": "#3670D0"}
C = dict(HOUSE); C.update(S.get("cols", {}))
F = S.get("fonts", {"title": ["PT Serif", 700], "body": ["Lora", 400], "num": ["Lora", 700]}); FT, FB, FN = F["title"], F["body"], F["num"]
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
def PG(p, fill, op=1): o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{fill}"' + (f' fill-opacity="{op}"' if op < 1 else "") + "/>")
def PL(p, col, sw): o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
def CIR(x, y, r, fill, stroke=None, sw=0): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else "") + "/>")
def spread(items, gap, lo, hi):
    """items = [(pos, payload)] -> same list with positions pushed apart to at least `gap`, kept inside lo..hi."""
    it = sorted(items, key=lambda a: a[0]); p = [a[0] for a in it]
    for _ in range(200):
        moved = False
        for i in range(1, len(p)):
            if p[i] - p[i - 1] < gap:
                d = (gap - (p[i] - p[i - 1])) / 2; p[i - 1] -= d; p[i] += d; moved = True
        p = [min(max(v, lo), hi) for v in p]
        if not moved: break
    for i in range(1, len(p)): p[i] = max(p[i], p[i - 1] + gap)
    return [(p[i], it[i][1]) for i in range(len(it))]
pc = lambda v: f"{v:.1f}%"
R(0, 0, W, H, bg)
left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "area"); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["China up, Japan down,", "US the same"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "Each economy's share of world GDP in US dollars, every year 1990–2025")
src = S.get("source", "Source: World Bank, GDP in current US$ (Nov 2026) · EU = today's 27 members")
logo = S.get("logo", "full"); fv = S.get("footer", "logo_underline"); it_sub = S.get("italic_sub", True)
tsz = S.get("tsize", 58); hdr = S.get("header", "plain"); acc = S.get("accent", C["China"])
if S.get("show_footer", True):
    if logo == "full" and not S.get("logo_top"):
        svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 42), size=15, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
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
    if hdr == "shortbar": R(left, y, 90, 9, acc); y += 34
    if S.get("show_title", True):
        if full:
            t = " ".join(title); s = fit(t, FT, S.get("tsize_full", 66), CW - (170 if S.get("logo_top") and not chart_first else 0))
            y += s * 0.80; T(ax, y, t, FT, s, ink, an); y += s * 0.36
        else:
            for ln in title:
                s = fit(ln, FT, tsz, CW - (170 if S.get("logo_top") else 0)); y += s * 1.0; T(ax, y, ln, FT, s, ink, an)
            y += tsz * 0.30
    if S.get("show_sub", True) and sub:
        s = fit(sub, FB, 23, CW - (170 if S.get("logo_top") and not S.get("show_title", True) else 0), it_sub); y += 30; T(ax, y, sub, FB, s, muted, an, it=it_sub); y += 12
    return y
if chart_first:
    o_save = len(o); yb = block(0); del o[o_save:]
    ty0 = ftop - 44 - yb; block(ty0); ctop, cbot = B + (62 if S.get("logo_top") else 6), ty0 - 56
else:
    ctop = block(B) + 30; cbot = ftop - 26
# ------------------------------------------------------------------ charts
sel = S.get("only", None)                                   # subset of economies for lines
ax_on = S.get("axis", True)
def yearticks(X, pb, every=5, size=17):
    for i, y in enumerate(YR):
        if y % every == 0: T(X(i), pb + 24, str(y), FB, size, muted, "middle")
def endlabels(xe, items, lo, hi, size=18, anchor="start", gap=None):
    for y, (name, val, col) in spread(items, gap or size * 2.25, lo + size, hi - size * 1.2):
        T(xe, y - 2, SHORT.get(name, name) if S.get("short") else name, FN, size, col if on(bg) == "#161616" and on(col) == "#FFFFFF" else ink, anchor)
        T(xe, y + size * 1.05, val, FB, size * 0.92, muted, anchor)
if form in ("area", "cols", "cols5"):
    ew = S.get("end_w", 150); lw = S.get("left_w", 58)
    pl, pr, pt, pb = left + lw, right - ew, ctop + 6, cbot - 30
    Y = lambda v: pb - v / 100 * (pb - pt)
    idx = list(range(n)) if form != "cols5" else [i for i, y in enumerate(YR) if y % 5 == 0]
    if form == "area":
        X = lambda i: pl + (pr - pl) * i / (n - 1)
        cum = [0.0] * n
        for k in STACK:
            top = [cum[i] + V[k][i] for i in range(n)]
            PG([(X(i), Y(top[i])) for i in range(n)] + [(X(i), Y(cum[i])) for i in reversed(range(n))], C[k]); cum = top
        yearticks(X, pb)
    else:
        m = len(idx); cw = (pr - pl) / m; bw = cw * S.get("bar_w", 0.8); X = lambda i: pl + cw * (idx.index(i) + 0.5)
        for i in idx:
            c0 = 0
            for k in STACK:
                R(X(i) - bw / 2, Y(c0 + V[k][i]), bw, Y(c0) - Y(c0 + V[k][i]) + 0.4, C[k])
                if form == "cols5" and Y(c0) - Y(c0 + V[k][i]) >= 24: T(X(i), Y(c0 + V[k][i] / 2) + 6, f"{V[k][i]:.0f}%", FN, 16, on(C[k]), "middle")
                c0 += V[k][i]
            if form == "cols5" or YR[i] % 5 == 0: T(X(i), pb + 24, str(YR[i]), FB, 17, muted, "middle")
    c0 = 0; items = []; litems = []
    for k in STACK:
        items.append((Y(c0 + V[k][-1] / 2), (k, pc(V[k][-1]), C[k]))); c0 += V[k][-1]
    c0 = 0
    for k in STACK:
        litems.append((Y(c0 + V[k][0] / 2), pc(V[k][0]))); c0 += V[k][0]
    endlabels(pr + 14, items, pt, pb, size=S.get("lab", 18))
    if form != "cols5":
        T(pl - 8, pt - 10, "1990", FB, 15, muted, "end")
        for y, val in spread(litems, 17, pt + 8, pb - 4): T(pl - 8, y + 5, val, FB, 15, muted, "end")
elif form == "lines":
    names = sel or STACK[::-1]; top_v = 35; ew = S.get("end_w", 160)
    pl, pr, pt, pb = left + 50, right - ew, ctop + 10, cbot - 30
    X = lambda i: pl + (pr - pl) * i / (n - 1); Y = lambda v: pb - v / top_v * (pb - pt)
    for v in range(0, top_v + 1, 5 if pb - pt > 420 else 10):
        L(pl, Y(v), pr, Y(v), grid if v else ink, 1 if v else 1.6); T(pl - 8, Y(v) + 6, f"{v}%", FB, 16, muted, "end")
    for k in names: PL([(X(i), Y(V[k][i])) for i in range(n)], C[k], S.get("lw", 4.5)); CIR(X(n - 1), Y(V[k][-1]), 5.5, C[k])
    yearticks(X, pb)
    endlabels(pr + 14, [(Y(V[k][-1]), (k, pc(V[k][-1]), C[k])) for k in names], pt, pb, size=S.get("lab", 18))
elif form == "multiples":
    names = S.get("order", ["United States", "China", "EU", "Japan", "UK", "India", "Rest of world"]); cols_n = S.get("grid_cols", 2)
    rows_n = -(-len(names) // cols_n); gx, gy = 34, 26; pw = (CW - gx * (cols_n - 1)) / cols_n; ph = (cbot - ctop - gy * (rows_n - 1)) / rows_n; top_v = 35
    for j, k in enumerate(names):
        x0 = left + (j % cols_n) * (pw + gx); y0 = ctop + (j // cols_n) * (ph + gy); pt, pb = y0 + 52, y0 + ph - 20
        X = lambda i: x0 + pw * i / (n - 1); Y = lambda v: pb - v / top_v * (pb - pt)
        T(x0, y0 + 20, k, FN, 21, ink); T(x0, y0 + 42, f"{pc(V[k][0])} in 1990 → {pc(V[k][-1])} in 2025", FB, 15.5, muted)
        for v in (10, 20, 30): L(x0, Y(v), x0 + pw, Y(v), grid, 1)
        PG([(X(i), Y(V[k][i])) for i in range(n)] + [(x0 + pw, pb), (x0, pb)], C[k]); L(x0, pb, x0 + pw, pb, ink, 1.4)
        T(x0, pb + 17, "1990", FB, 13.5, muted); T(x0 + pw, pb + 17, "2025", FB, 13.5, muted, "end")
    if len(names) % cols_n:
        x0 = left + (len(names) % cols_n) * (pw + gx); y0 = ctop + (rows_n - 1) * (ph + gy)
        for q, ln in enumerate(S.get("panel_note", ["Every panel uses the same", "scale: 0 to 35% of world GDP.", "Grey lines mark 10, 20 and 30%."])): T(x0 + 6, y0 + 64 + q * 25, ln, FB, 17, muted, it=it_sub)
elif form in ("slope", "dumbbell", "paired", "change"):
    names = sorted(V, key=lambda k: -V[k][-1]) if form != "change" else sorted(V, key=lambda k: -(V[k][-1] - V[k][0]))
    if form == "slope":
        top_v = 30; pl, pr, pt, pb = left + 190, right - 190, ctop + 44, cbot - 10; Y = lambda v: pb - v / top_v * (pb - pt)
        T(pl, ctop + 20, "1990", FN, 22, ink, "middle"); T(pr, ctop + 20, "2025", FN, 22, ink, "middle")
        L(pl, pt - 6, pl, pb, grid, 1.5); L(pr, pt - 6, pr, pb, grid, 1.5); L(pl - 20, pb, pr + 20, pb, ink, 1.4); T(pl - 26, pb + 5, "0%", FB, 15, muted, "end")
        for k in names: PL([(pl, Y(V[k][0])), (pr, Y(V[k][-1]))], C[k], 5); CIR(pl, Y(V[k][0]), 7, C[k]); CIR(pr, Y(V[k][-1]), 7, C[k])
        for y, (k, val, col) in spread([(Y(V[k][0]), (k, pc(V[k][0]), C[k])) for k in names], 25, pt, pb): T(pl - 16, y + 6, f"{k}  {val}", FN, 18, ink, "end")
        for y, (k, val, col) in spread([(Y(V[k][-1]), (k, pc(V[k][-1]), C[k])) for k in names], 25, pt, pb): T(pr + 16, y + 6, f"{val}  {k}", FN, 18, ink)
    else:
        lw_ = max(tw(k, FN, 21) for k in names) + 18; rh = (cbot - ctop - (34 if form != "change" else 8)) / len(names)
        if form == "change":
            mx = 16; pl, pr = left + lw_ + 70, right - 80; zero = pl + (pr - pl) * 11.5 / (11.5 + mx); k_ = (pr - zero) / mx
            L(zero, ctop, zero, cbot - 6, ink, 1.6)
            for j, k in enumerate(names):
                yc = ctop + rh * (j + 0.5); d = V[k][-1] - V[k][0]; bh = min(rh * 0.5, 46)
                T(left, yc - 2, k, FN, 21, ink); T(left, yc + 20, f"{pc(V[k][0])} → {pc(V[k][-1])}", FB, 15.5, muted)
                R(zero if d >= 0 else zero + d * k_, yc - bh / 2, abs(d) * k_, bh, C[k])
                T(zero + d * k_ + (10 if d >= 0 else -10), yc + 7, f"{d:+.1f} pts".replace("-", "−"), FN, 20, ink, "start" if d >= 0 else "end")
        else:
            top_v = 30; pl, pr = left + lw_, right - 84; Xv = lambda v: pl + v / top_v * (pr - pl)
            T(pl, ctop + 14, "Share of world GDP:", FB, 17, muted)
            kx = pl + tw("Share of world GDP:", FB, 17) + 20
            if form == "paired":
                R(kx, ctop + 1, 26, 15, mix(ink, bg, 0.72)); T(kx + 34, ctop + 14, "1990", FB, 17, ink); R(kx + 100, ctop + 1, 26, 15, ink); T(kx + 134, ctop + 14, "2025", FB, 17, ink)
            else:
                CIR(kx + 8, ctop + 8, 7, bg, ink, 2.5); T(kx + 24, ctop + 14, "1990", FB, 17, ink); CIR(kx + 98, ctop + 8, 8, ink); T(kx + 114, ctop + 14, "2025", FB, 17, ink)
            L(pl, ctop + 30, pl, cbot, ink, 1.4)
            for j, k in enumerate(names):
                yc = ctop + 34 + rh * (j + 0.5); a, b = V[k][0], V[k][-1]; T(left, yc + 7, k, FN, 21, ink)
                if form == "paired":
                    bh = min(rh * 0.34, 30); R(pl, yc - bh - 1, Xv(a) - pl, bh, mix(C[k], bg, 0.55)); R(pl, yc + 1, Xv(b) - pl, bh, C[k])
                    T(Xv(a) + 8, yc - bh / 2 + 5, pc(a), FB, 16.5, muted); T(Xv(b) + 8, yc + bh / 2 + 7, pc(b), FN, 18, ink)
                else:
                    L(Xv(a), yc, Xv(b), yc, mix(C[k], bg, 0.35), 7); CIR(Xv(a), yc, 9, bg, C[k], 3.5); CIR(Xv(b), yc, 11, C[k])
                    lo_, hi_ = (a, b) if a < b else (b, a)
                    T(Xv(lo_) - 18, yc + 6, pc(lo_), FN if lo_ == b else FB, 17, ink if lo_ == b else muted, "end") if Xv(lo_) - pl > 70 else T(Xv(lo_) + 0, yc - 18, pc(lo_), FN if lo_ == b else FB, 17, ink if lo_ == b else muted, "middle")
                    T(Xv(hi_) + 18, yc + 6, pc(hi_), FN if hi_ == b else FB, 17, ink if hi_ == b else muted)
elif form == "twobars":
    order = S.get("order", ["United States", "EU", "UK", "Rest of world", "India", "China", "Japan"]); bh = S.get("bar_h", 86)
    pl, pr = left, right; y1 = ctop + 92; y2 = cbot - 92 - bh; k_ = (pr - pl) / 100
    T(pl, y1 - 66, "1990", FN, 24, ink); T(pl, y2 + bh + 82, "2025", FN, 24, ink)
    def seg(i):
        x = pl; out = []
        for k in order: out.append((k, x, V[k][i] * k_)); x += V[k][i] * k_
        return out
    s1, s2 = seg(0), seg(n - 1)
    for (k, xa, wa), (_, xb, wb) in zip(s1, s2):
        PG([(xa, y1 + bh), (xa + wa, y1 + bh), (xb + wb, y2), (xb, y2)], mix(C[k], bg, 0.62)); R(xa, y1, wa, bh, C[k]); R(xb, y2, wb, bh, C[k])
    for segs, yb_, i, up in ((s1, y1, 0, True), (s2, y2, n - 1, False)):
        its = [(x + w / 2, (k, x + w / 2)) for k, x, w in segs]
        for xc, (k, x0_) in spread(its, S.get("lab_gap", 96), pl + 40, pr - 40):
            ya = yb_ - 36 if up else yb_ + bh + 32
            if abs(xc - x0_) > 6: L(x0_, yb_ - 2 if up else yb_ + bh + 2, xc, yb_ - 12 if up else yb_ + bh + 12, muted, 1.1)
            T(xc, ya, SHORT.get(k, k) if k == "United States" else k, FN, 16.5, ink, "middle"); T(xc, ya + 19, pc(V[k][i]), FB, 15.5, muted, "middle")
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT, "w").write(svg); subprocess.run(["rsvg-convert", OUT, "-o", OUT[:-4] + ".png"], check=True); print("ok", OUT)
