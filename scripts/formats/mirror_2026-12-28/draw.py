#!/usr/bin/env python3
"""Builder for the 28 Dec 2026 mirror post (US goods bought from vs sold to China, running totals Jan 2025 - Oct 2026).
python3 draw.py SPEC.json OUT.png   (writes OUT.svg too)
Data: US Census Bureau, Trade in Goods with China (c5700), millions of US$, not seasonally adjusted.
Spec keys: size [W,H], bg, ink, muted, grid, cin (bought), cout (sold), tfont, tw, tsize, bfont, bar (te_headbar shape or none),
form (mirror|monthly|lines|overlay), title, sub, logo (full|text|none), logo_pos (br|tr), footer (te_footer variant), layout (top|chart_first),
notitle, margin, lpad, rpad, toppad, botpad, barw, note (true/false), takeaway (text or omitted)."""
import sys, json, html, subprocess, textwrap
sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo
import te_footer, te_headbar
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
e = lambda t: html.escape(str(t), quote=False)
# Census c5700 (fetched 28 Dec 2026): Jan 2025 .. Oct 2026, $m
EXP = [9875.2,10429.6,11509.5,8090.6,6477.8,9466.5,9299.1,8267.4,8365.0,8924.3,6959.4,8313.5,
       8329.1,7946.6,11103.0,9395.1,9117.4,9571.2,9710.1,8730.7,9613.6,12213.1]
IMP = [41770.4,31654.6,29510.8,25332.4,20424.5,18898.7,26383.6,25371.0,23521.3,24036.2,20641.4,21106.8,
       21057.9,18955.6,20859.0,19789.2,23507.8,25150.0,27070.7,27133.8,31484.6,32782.2]
EXP = [v / 1000 for v in EXP]; IMP = [v / 1000 for v in IMP]        # $bn
def cum(a):
    s = 0; c = []
    for v in a: s += v; c.append(s)
    return c
CI, CE = cum(IMP), cum(EXP); n = len(IMP)
MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"] * 2
YR = [2025] * 12 + [2026] * 10
assert abs(CI[-1] - 556.44) < 0.05 and abs(CE[-1] - 201.71) < 0.05
W, H = S.get("size", [1080, 1350]); bg = S.get("bg", "#FAF7F0"); ink = S.get("ink", "#111111"); mut = S.get("muted", "#5A554B")
grid = S.get("grid", "#D5CDBD"); cin = S.get("cin", "#D94437"); cout = S.get("cout", "#3A6FC4")
TF, TW, BF = S.get("tfont", "Gloock"), S.get("tw", 400), S.get("bfont", "Libre Franklin")
M = S.get("margin", 64)
from te_palette import FAMILIES
LIGHT = "#EFA9A3"
for _f in FAMILIES.values():
    _v = list(_f.values()) if isinstance(_f, dict) else list(_f)
    if cin.upper() in [x.upper() for x in _v]: LIGHT = _v[0]
o = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
def T(x, y, s, size, col=None, wt=500, anchor="start", font=None, italic=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font or BF}" font-size="{size}" font-weight="{wt}" fill="{col or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if italic else ""}>{e(s)}</text>')
def rect(x, y, w, h, c): o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w,0):.2f}" height="{max(h,0):.2f}" fill="{c}"/>')
def line(x1, y1, x2, y2, c, w=1.2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>')
bn = lambda v: f"${v:,.0f}bn"
b1 = lambda v: f"${v:,.1f}bn"
title = S.get("title", "US trade with China since 2025")
sub = S.get("sub", "Goods bought from and sold to China, each month added to the running total, January 2025 to October 2026")
tsize = S.get("tsize", 60)
_bw = 0 if S.get("bar", "x").startswith(("top", "none")) else 46
chars = S.get("tchars", int((W - 2 * M - _bw) / (tsize * 0.53))); subsz = S.get("subsz", 23)
tl = textwrap.wrap(title, chars); sl = textwrap.wrap(sub, S.get("subchars", 72))
y = M
bar = S.get("bar", "top_thick" if len(tl) == 1 else "left_thin_34")
tx = M
if not S.get("notitle") and S.get("layout", "top") == "top":
    hd = S.get("header", "plain")
    if hd == "redrule": rect(0, 0, W, 8, S.get("accent", cin)); y += 14
    if hd == "goldrule": rect(M, y - 6, W - 2 * M, 3, S.get("accent", "#E8B83A")); y += 10
    if hd == "kicker": T(M, y + 20, S.get("kicker", "US-China trade"), 22, S.get("accent", cin), 700); y += 30
    if bar != "none":
        sp = te_headbar.spec(bar, W)
        if sp["kind"] == "top": o.append(te_headbar.svg(bar, M, y, card_w=W, ink=ink)); y += sp["t"] + sp["gap"] - tsize * 0.25
        else: tx = M + sp["t"] + sp["gap"]; bar_top = y + tsize * 0.15
    for ln in tl: y += tsize * 1.05; T(tx, y, ln, tsize, ink, TW, font=TF)
    if bar != "none" and te_headbar.spec(bar, W)["kind"] == "left": o.append(te_headbar.svg(bar, M, bar_top, y + tsize * 0.12, card_w=W, ink=ink))
    y += 10
    for ln in sl: y += subsz * 1.42; T(tx, y, ln, subsz, mut, 400, italic=S.get("subitalic", False))
    y += 34
if S.get("notitle"):
    for ln in sl: y += subsz * 1.42; T(M, y, ln, subsz, mut, 400)
    y += 34
top_y = y + S.get("toppad", 0)
# footer
logo_style = S.get("logo", "full"); fv = S.get("footer", "rule_above")
src = S.get("source", "Source: US Census Bureau, Trade in Goods with China (Dec 2026) · goods, not seasonally adjusted")
bottom = H - M * 0.7
if logo_style == "full" and S.get("logo_pos", "br") == "br":
    f, ctop = te_footer.footer(fv, M, W - M, bottom, src, h=40, size=15, ink=ink, muted=mut, font=BF); o.append(f); chart_bottom = ctop - 26
else:
    T(M, bottom - 6, src, 15, mut, 500); chart_bottom = bottom - 50
    if logo_style == "text": o.append(logo(W - M, bottom - 40, 40, mark=False))
    if logo_style == "full": o.append(logo(W - M, M - 10, 46))
if S.get("takeaway"):
    T(M, chart_bottom - 8, S["takeaway"], S.get("tksz", 22), ink, 700); chart_bottom -= 50
if S.get("layout") == "chart_first" and not S.get("notitle"):
    yy = chart_bottom - 10
    for ln in reversed(sl): T(M, yy, ln, subsz, mut, 400); yy -= subsz * 1.42
    yy -= 12
    for ln in reversed(tl): T(M, yy, ln, tsize, ink, TW, font=TF); yy -= tsize * 1.05
    chart_bottom = yy - 44
chart_bottom -= S.get("botpad", 0)
L, Rr = M + S.get("lpad", 66), W - M - S.get("rpad", 150)
form = S.get("form", "mirror")
def endlab(x, y, big, small, col=None):
    T(x, y, big, S.get("endsz", 30), col or ink, 700); T(x, y + 24, small, 17, mut, 500)
if form in ("mirror", "monthly"):
    A, B = (IMP, EXP) if form == "monthly" else (CI, CE)
    ct = top_y; gap = 44
    T(L - 4, ct + 6, S.get("lab_in", "Bought from China (US imports)"), 21, cin if S.get("colnum") else ink, 700); ct += 26
    T(L - 4, chart_bottom - 2, S.get("lab_out", "Sold to China (US exports)"), 21, cout if S.get("colnum") else ink, 700); cb = chart_bottom - 32
    mt, mb = max(A), max(B); upx = (cb - ct - gap) / (mt + mb) * 0.98; ax1 = ct + mt * upx + 4; ax2 = ax1 + gap
    cw = (Rr - L) / n; bw = cw * S.get("barw", 0.80)
    step = 5 if form == "monthly" else 100
    for k in range(1, 20):
        t = k * step
        if t < mt * 1.0: yy = ax1 - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, bn(t), 15, mut, 400, "end")
        if t < mb * 1.0: yy = ax2 + t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, bn(t), 15, mut, 400, "end")
    for i in range(n):
        x = L + i * cw + (cw - bw) / 2
        rect(x, ax1 - A[i] * upx, bw, A[i] * upx, cin); rect(x, ax2, bw, B[i] * upx, cout)
    line(L - 4, ax1, Rr + 4, ax1, ink, 2); line(L - 4, ax2, Rr + 4, ax2, ink, 2)
    for i in range(n):
        if MON[i] == "Jan" or i == n - 1:
            T(L + i * cw + (cw - bw) / 2, ax1 + gap / 2 + 6, f"{MON[i]} {YR[i]}", 15, ink, 600)
    if form == "mirror":
        endlab(Rr + 12, ax1 - CI[-1] * upx + 26, bn(CI[-1]), S.get("end_in", "bought"), cin if S.get("colnum") else None)
        endlab(Rr + 12, ax2 + CE[-1] * upx - 30, bn(CE[-1]), S.get("end_out", "sold"), cout if S.get("colnum") else None)
        if S.get("gaplab", False):
            T(Rr + 12, ax1 - CI[-1] * upx + 76, f"{bn(CI[-1] - CE[-1])} more", 17, mut, 700); T(Rr + 12, ax1 - CI[-1] * upx + 96, "than sold", 16, mut, 500)
        if S.get("note", True):
            nx = L + 8; ny = ax1 - CI[-1] * upx + S.get("note_dy", 40)
            rect(nx - 6, ny - 8, S.get("note_dx", 250) + 270, 92, bg)
            T(nx, ny + 64, f"${CI[-1] / CE[-1]:.2f}", 76, cin, 700, font=S.get("numfont", BF))
            T(nx + S.get("note_dx", 250), ny + 24, S.get("note1", "bought from China for"), 22, ink, 600)
            T(nx + S.get("note_dx", 250), ny + 52, S.get("note2", "every $1 sold to China"), 22, ink, 600)
    else:
        T(Rr + 12, ax1 - IMP[-1] * upx + 26, b1(IMP[-1]), 26, ink, 700); T(Rr + 12, ax1 - IMP[-1] * upx + 48, "bought, Oct 2026", 15, mut)
        T(Rr + 12, ax2 + EXP[-1] * upx - 10, b1(EXP[-1]), 26, ink, 700); T(Rr + 12, ax2 + EXP[-1] * upx + 12, "sold, Oct 2026", 15, mut)
elif form in ("lines", "overlay"):
    ct = top_y + 20; cb = chart_bottom - 40; mx = CI[-1] * 1.04; upx = (cb - ct) / mx; cw = (Rr - L) / n; bw = cw * S.get("barw", 0.80)
    for k in range(1, 6):
        t = k * 100; yy = cb - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, bn(t), 15, mut, 400, "end")
    if form == "overlay":
        for i in range(n):
            x = L + i * cw + (cw - bw) / 2; rect(x, cb - CI[i] * upx, bw, (CI[i] - CE[i]) * upx, cin); rect(x, cb - CE[i] * upx, bw, CE[i] * upx, cout)
        kx = L + 10; ky = ct + 6; rect(kx, ky, 18, 18, cin); T(kx + 26, ky + 15, "Bought beyond what was sold", 18, ink, 600)
        rect(kx, ky + 30, 18, 18, cout); T(kx + 26, ky + 45, "Sold to China (matched by the same amount bought)", 18, ink, 600)
    else:
        dx = (Rr - L) / (n - 1); pi = [(L + i * dx, cb - CI[i] * upx) for i in range(n)]; pe = [(L + i * dx, cb - CE[i] * upx) for i in range(n)]
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pi + pe[::-1]); o.append(f'<polygon points="{poly}" fill="{S.get("gapfill", "#EFA9A3")}"/>')
        for P, c in ((pi, cin), (pe, cout)):
            o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>')
            o.append(f'<circle cx="{P[-1][0]:.1f}" cy="{P[-1][1]:.1f}" r="7" fill="{c}"/>')
        T(L + 15 * dx, (pi[15][1] + pe[15][1]) / 2 + 8, f"gap {bn(CI[-1] - CE[-1])}", 22, ink, 700, "middle")
    line(L - 4, cb, Rr + 4, cb, ink, 2)
    for i in range(n):
        if MON[i] == "Jan" or i == n - 1: T(L + i * cw + 2, cb + 24, f"{MON[i]} {YR[i]}", 15, ink, 600)
    endlab(Rr + 12, cb - CI[-1] * upx + 16, bn(CI[-1]), "bought", cin if S.get("colnum") else None)
    endlab(Rr + 12, cb - CE[-1] * upx + 16, bn(CE[-1]), "sold", cout if S.get("colnum") else None)
elif form == "gap":
    G = [a - b for a, b in zip(IMP, EXP)]
    ct = top_y + 30; cb = chart_bottom - 40; mx = max(G) * 1.10; upx = (cb - ct) / mx; cw = (Rr - L) / n; bw = cw * S.get("barw", 0.72)
    for t in (10, 20, 30): yy = cb - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, bn(t), 15, mut, 400, "end")
    for i in range(n):
        x = L + i * cw + (cw - bw) / 2; rect(x, cb - G[i] * upx, bw, G[i] * upx, cin if i in (0, n - 1) else S.get("cin_l", LIGHT))
    line(L - 4, cb, Rr + 4, cb, ink, 2)
    for i in range(n):
        if MON[i] == "Jan" or i == n - 1: T(L + i * cw + 1, cb + 24, f"{MON[i]} {YR[i]}", 15, ink, 600, "end" if i == n - 1 else "start", ) if i != n - 1 else T(L + (i + 1) * cw, cb + 24, f"{MON[i]} {YR[i]}", 15, ink, 600, "end")
    T(L + cw * 0.5, cb - G[0] * upx - 10, f"{b1(G[0])}", 18, cin, 700); T(L + (n - 0.5) * cw, cb - G[-1] * upx - 10, f"{b1(G[-1])}", 18, cin, 700, "middle")
    jl = 5; T(L + jl * cw + cw / 2, cb - G[jl] * upx - 10, b1(G[jl]), 16, mut, 700, "middle")
    T(L + 9 * cw, ct + 4, S.get("gap_note1", "Gap each month: bought minus sold"), 18, ink, 700)
    T(L + 9 * cw, ct + 28, S.get("gap_note2", f"22-month total {bn(CI[-1] - CE[-1])}"), 17, mut, 500)
elif form == "dual":
    ct = top_y + 30; cb = chart_bottom - 40; mx = 45; upx = (cb - ct) / mx; dx = (Rr - L) / (n - 1)
    for t in (10, 20, 30, 40): yy = cb - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, bn(t), 15, mut, 400, "end")
    pi = [(L + i * dx, cb - IMP[i] * upx) for i in range(n)]; pe = [(L + i * dx, cb - EXP[i] * upx) for i in range(n)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pi + pe[::-1]); o.append(f'<polygon points="{poly}" fill="{S.get("gapfill", "#EFA9A3")}"/>')
    for P, c in ((pi, cin), (pe, cout)):
        o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{P[-1][0]:.1f}" cy="{P[-1][1]:.1f}" r="7" fill="{c}"/>')
    line(L - 4, cb, Rr + 4, cb, ink, 2)
    for i in range(n):
        if MON[i] == "Jan" or i == n - 1: T(L + i * dx, cb + 24, f"{MON[i]} {YR[i]}", 15, ink, 600, "middle")
    endlab(Rr + 12, pi[-1][1] + 10, b1(IMP[-1]), "bought, Oct", cin if S.get("colnum") else None)
    endlab(Rr + 12, pe[-1][1] + 10, b1(EXP[-1]), "sold, Oct", cout if S.get("colnum") else None)
    T(pi[5][0], pi[5][1] + 30, f"low: {b1(IMP[5])} (Jun 2025)", 16, mut, 600, "middle")
    T(L + 4, ct + 4, f"Each month. 22-month totals: {bn(CI[-1])} bought, {bn(CE[-1])} sold", 18, ink, 700)
elif form == "hbars":
    ct = top_y + 36; cb = chart_bottom - 30; rh = (cb - ct) / n; mid = (L + Rr) / 2 + S.get("midshift", 40); g2 = 46
    upx = (min(mid - g2 - L, Rr - mid - g2)) / CI[-1] * 0.78
    T(mid - g2, ct - 12, "Sold to China", 19, cout, 700, "end"); T(mid + g2, ct - 12, "Bought from China", 19, cin, 700)
    for i in range(n):
        yy = ct + i * rh; h = rh * 0.74
        rect(mid - g2 - CE[i] * upx, yy, CE[i] * upx, h, cout); rect(mid + g2, yy, CI[i] * upx, h, cin)
        if MON[i] in ("Jan", "Jul") or i == n - 1: T(mid, yy + h * 0.85, f"{MON[i]} {str(YR[i])[2:]}", 14, mut, 600, "middle")
    T(mid - g2 - CE[-1] * upx - 10, cb - rh * 0.2, bn(CE[-1]), 24, ink, 700, "end"); T(mid + g2 + CI[-1] * upx + 10, cb - rh * 0.2, bn(CI[-1]), 24, ink, 700)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT[:-4] + ".svg", "w").write(svg)
lng = S.get("long")
cmd = ["rsvg-convert", OUT[:-4] + ".svg", "-o", OUT] if not lng else ["rsvg-convert", ("-h" if H >= W else "-w"), str(lng), OUT[:-4] + ".svg", "-o", OUT]
subprocess.run(cmd, check=True); print("ok", OUT, f"bought {CI[-1]:.2f} sold {CE[-1]:.2f} gap {CI[-1]-CE[-1]:.2f} ratio {CI[-1]/CE[-1]:.3f}")
