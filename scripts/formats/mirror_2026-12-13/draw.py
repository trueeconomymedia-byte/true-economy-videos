#!/usr/bin/env python3
"""Draft builder for the 13 Dec mirror post (US money in vs money out). python3 draw.py SPEC.json OUT.png
Spec: size [W,H], kit colours (bg, ink, muted, grid, main, second, third, rest, accent), tfont, tw, bfont,
form (mirror|mirror_area|monthly|split|overlay|lines|hbars|fy|gap|ratio), title, sub, logo (full|text|none),
logo_pos (br|tr), footer (rule_above|divider|logo_underline|logo_underline_bleed), header (plain|redrule|shortbar|kicker), kicker,
layout (top|chart_first), notitle (true -> chart only, for band/article looks)."""
import sys, json, html, math, subprocess, os
sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo
import te_footer
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
e = lambda t: html.escape(str(t), quote=False)
R = [326770,301754,454415,513294,296424,367645,850169,371229,526445,338492,344315,543663,
     404371,336002,484384,560052,313122,384863,837343,335512,495761,334010,360033,557875,368940,357099]
O = [584220,668517,541146,641935,603441,528174,591769,686881,499436,629635,689107,345725,
     688704,509279,629136,654667,620623,548963,622319,628160,616067,766296,526812,584775,773004,539677]
R = [v / 1000 for v in R]; O = [v / 1000 for v in O]          # $bn
def cum(a):
    s = 0; c = []
    for v in a: s += v; c.append(s)
    return c
CR, CO = cum(R), cum(O); G = [o - r for o, r in zip(CO, CR)]
MON = ["Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep"] * 2 + ["Oct", "Nov"]
YR = [2024]*3 + [2025]*12 + [2026]*11
n = 26
W, H = S.get("size", [1080, 1350]); bg = S["bg"]; ink = S["ink"]; mut = S["muted"]; grid = S["grid"]
cin, cout = S.get("cin", S["third"]), S.get("cout", S["main"])
TF, TW, BF = S.get("tfont", "PT Serif"), S.get("tw", 700), S.get("bfont", "Inter")
M = S.get("margin", 64)
o = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
def T(x, y, s, size, col=None, wt=500, anchor="start", font=None, italic=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font or BF}" font-size="{size}" font-weight="{wt}" fill="{col or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if italic else ""}>{e(s)}</text>')
def rect(x, y, w, h, c): o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w,0):.2f}" height="{max(h,0):.2f}" fill="{c}"/>')
def line(x1, y1, x2, y2, c, w=1.2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>')
def wrap(t, maxc):
    import textwrap; return textwrap.wrap(t, maxc)
def fmt(v): return f"${v:,.0f}bn"
def tn(v): return f"${v/1000:.2f}tn"
# ---------- header ----------
y = M
title = S.get("title", "Washington spent $4.4tn more than it collected in 26 months")
sub = S.get("sub", "Running totals of US federal money in and money out, October 2024 to November 2026")
tsize = S.get("tsize", 52); chars = S.get("tchars", int((W - 2 * M) / (tsize * 0.50)))
if not S.get("notitle") and S.get("layout", "top") == "top":
    hd = S.get("header", "plain")
    if hd == "redrule": rect(0, 0, W, 8, S["accent"]); rect(M, 8, 60, 22, S["accent"]); y += 20
    if hd == "shortbar": rect(M, y - 8, 70, 7, ink); y += 14
    if hd == "kicker": T(M, y + 18, S.get("kicker", "US budget"), 22, S["accent"], 700); y += 34
    if hd == "goldrule": rect(M, y - 6, W - 2 * M, 3, S["accent"]); y += 14
    for ln in wrap(title, chars): y += tsize * 1.08; T(M, y, ln, tsize, ink, TW, font=TF)
    y += 12
    for ln in wrap(sub, int((W - 2 * M) / 11.5)): y += 32; T(M, y, ln, 22, mut, 400)
    y += 40
if S.get("notitle"):
    for ln in wrap(sub, int((W - 2 * M) / 11.5)): y += 32; T(M, y, ln, 22, mut, 400)
    y += 40
top_y = y + S.get('toppad', 0)
# ---------- footer ----------
logo_style = S.get("logo", "full"); fv = S.get("footer", "rule_above"); src = S.get("source", "Source: US Treasury, Monthly Treasury Statement · checked against CBO")
bottom = H - M * 0.7
if logo_style == "full" and S.get("logo_pos", "br") == "br":
    f, ctop = te_footer.footer(fv, M, W - M, bottom, src, h=40, size=15, ink=ink, muted=mut, font=BF); o.append(f); chart_bottom = ctop - 30
else:
    T(M, bottom - 6, src, 15, mut, 500); line(M, bottom - 30, W - M - (170 if logo_style == "text" else 0), bottom - 30, ink, 2) if fv in ("rule_above",) else None
    chart_bottom = bottom - 54
    if logo_style == "text": o.append(logo(W - M, bottom - 40, 40, mark=False))
    if logo_style == "full": o.append(logo(W - M, M - 14, 46))       # top right
if S.get("layout") == "chart_first" and not S.get("notitle"):
    yy = chart_bottom - 10; ls = wrap(sub, int((W - 2 * M) / 11.5))
    for ln in reversed(ls): T(M, yy, ln, 22, mut, 400); yy -= 32
    yy -= 14
    for ln in reversed(wrap(title, chars)): T(M, yy, ln, tsize, ink, TW, font=TF); yy -= tsize * 1.08
    chart_bottom = yy - 40
chart_bottom -= S.get("botpad", 0)
L, Rr = M + S.get("lpad", 92), W - M - S.get("rpad", 120)
form = S["form"]
def ticks(maxv, step=None):
    step = step or (5000 if maxv > 12000 else 2500 if maxv > 5000 else 1000 if maxv > 2000 else 500)
    return [k * step for k in range(1, int(maxv // step) + 1)]
def endlab(x, y, big, small, col=None, anchor="start"):
    T(x, y, big, 24, col or ink, 700); T(x, y + 22, small, 16, mut, 500, anchor)
# ---------- forms ----------
if form in ("mirror", "mirror_area", "monthly", "split", "ratio"):
    A, B = (R, O) if form == "monthly" else (CR, CO)
    ct = top_y + (S.get("ratio_h", 0)); gap = 40
    if form == "ratio":
        T(M, top_y + 110, "$1.38", 128, cout, 800, font=S.get("numfont", BF)); T(M + 400, top_y + 52, "spent for every", 26, ink, 600); T(M + 400, top_y + 86, "$1 the US government", 26, ink, 600); T(M + 400, top_y + 120, "took in, Oct 2024-Nov 2026", 26, ink, 600)
        ct = top_y + 170
    T(L - 4, ct + 4, S.get("lab_in", "Money in") if form != "monthly" else "Money in each month", 20, ink, 700); ct += 22
    T(L - 4, chart_bottom - 2, S.get("lab_out", "Money out") if form != "monthly" else "Money out each month", 20, ink, 700); cb = chart_bottom - 30
    mt, mb = max(A), max(B); upx = (cb - ct - gap) / (mt + mb) * 0.97; ax1 = ct + mt * upx * 1.0 + 6; ax2 = ax1 + gap
    cw = (Rr - L) / n; bw = cw * S.get("barw", 0.82)
    for t in ticks(max(mt, mb)):
        if t < mt: yy = ax1 - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, fmt(t) if t < 1000 or form == "monthly" else f"${t/1000:g}tn", 15, mut, 400, "end")
        if t < mb: yy = ax2 + t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, fmt(t) if t < 1000 or form == "monthly" else f"${t/1000:g}tn", 15, mut, 400, "end")
    if form == "mirror_area":
        pts = " ".join(f"{L + i*cw:.1f},{ax1 - A[i]*upx:.1f} {L+(i+1)*cw:.1f},{ax1 - A[i]*upx:.1f}" for i in range(n))
        o.append(f'<polygon points="{L},{ax1} {pts} {Rr},{ax1}" fill="{cin}"/>')
        pts = " ".join(f"{L + i*cw:.1f},{ax2 + B[i]*upx:.1f} {L+(i+1)*cw:.1f},{ax2 + B[i]*upx:.1f}" for i in range(n))
        o.append(f'<polygon points="{L},{ax2} {pts} {Rr},{ax2}" fill="{cout}"/>')
    else:
        for i in range(n):
            x = L + i * cw + (cw - bw) / 2
            rect(x, ax1 - A[i] * upx, bw, A[i] * upx, cin)
            if form == "split":
                rect(x, ax2, bw, CR[i] * upx, S.get("crest", S["rest"])); rect(x, ax2 + CR[i] * upx, bw, G[i] * upx, cout)
            else: rect(x, ax2, bw, B[i] * upx, cout)
    line(L - 4, ax1, Rr + 4, ax1, ink, 2); line(L - 4, ax2, Rr + 4, ax2, ink, 2)
    for i in range(n):
        if MON[i] in ("Oct",) or i == 0: T(L + i * cw + 2, ax1 + gap / 2 + 6, f"{MON[i]} {YR[i]}", 14, ink, 600)
    if form == "monthly":
        T(Rr + 10, ax1 - R[18] * upx + 8, "April:", 15, mut); T(Rr + 10, ax1 - R[18] * upx + 26, "tax bills", 15, mut)
        endlab(Rr + 10, ax1 - 120, tn(CR[-1]), "in, in total"); endlab(Rr + 10, ax2 + 100, tn(CO[-1]), "out, in total")
    else:
        endlab(Rr + 10, ax1 - CR[-1] * upx + 16, tn(CR[-1]), S.get("end_in", "taken in"), cin if S.get("colnum") else None)
        endlab(Rr + 10, ax2 + CO[-1] * upx - 30, tn(CO[-1]), "spent", cout if S.get("colnum") else None)
        if form == "split":
            ym = min(ax2 + CR[-1] * upx + 30, ax2 + CO[-1] * upx - 80); T(Rr + 10, ym - 6, "$4.35tn", 20, cout, 700); T(Rr + 10, ym + 14, "borrowed", 15, mut)
            ym = ax2 + CR[-1] / 2 * upx; T(Rr + 10, ym, S.get("cov1", "covered by"), 15, mut); T(Rr + 10, ym + 18, S.get("cov2", "money in"), 15, mut)
elif form == "overlay":
    ct = top_y + 20; cb = chart_bottom - 40; mx = CO[-1] * 1.04; upx = (cb - ct) / mx; cw = (Rr - L) / n; bw = cw * 0.84
    for t in ticks(mx): yy = cb - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, f"${t/1000:g}tn", 15, mut, 400, "end")
    for i in range(n):
        x = L + i * cw + (cw - bw) / 2; rect(x, cb - CO[i] * upx, bw, (CO[i] - CR[i]) * upx, cout); rect(x, cb - CR[i] * upx, bw, CR[i] * upx, cin)
    line(L - 4, cb, Rr + 4, cb, ink, 2)
    for i in range(n):
        if MON[i] == "Oct" or i == 0: T(L + i * cw + 2, cb + 22, f"{MON[i]} {YR[i]}", 14, ink, 600)
    endlab(Rr + 10, cb - CO[-1] * upx + 16, tn(CO[-1]), "spent"); endlab(Rr + 10, cb - CR[-1] * upx + 40, tn(CR[-1]), "taken in")
    ym = cb - (CR[-1] + G[-1] / 2) * upx; T(Rr + 10, ym + 70, "gap:", 15, mut); T(Rr + 10, ym + 92, "$4.35tn", 20, cout, 700)
    # key
    kx = L + 10; ky = ct + 10; rect(kx, ky, 18, 18, cin); T(kx + 26, ky + 15, "Money in (running total)", 17, ink, 600)
    rect(kx, ky + 30, 18, 18, cout); T(kx + 26, ky + 45, "Spending beyond money in", 17, ink, 600)
elif form == "lines":
    ct = top_y + 20; cb = chart_bottom - 40; mx = CO[-1] * 1.05; upx = (cb - ct) / mx; dx = (Rr - L) / (n - 1)
    for t in ticks(mx): yy = cb - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, f"${t/1000:g}tn", 15, mut, 400, "end")
    pr = [(L + i * dx, cb - CR[i] * upx) for i in range(n)]; po = [(L + i * dx, cb - CO[i] * upx) for i in range(n)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in po + pr[::-1]); o.append(f'<polygon points="{poly}" fill="{S.get("gapfill", S["rest"])}"/>')
    for P, c in ((pr, cin), (po, cout)):
        o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{P[-1][0]:.1f}" cy="{P[-1][1]:.1f}" r="7" fill="{c}"/>')
    line(L - 4, cb, Rr + 4, cb, ink, 2)
    for i in range(n):
        if MON[i] == "Oct" or i == 0: T(L + i * dx - 4, cb + 22, f"{MON[i]} {YR[i]}", 14, ink, 600)
    endlab(Rr + 14, po[-1][1] + 6, tn(CO[-1]), "spent", cout); endlab(Rr + 14, pr[-1][1] + 6, tn(CR[-1]), "taken in", cin)
    mx_ = L + 20 * dx; T(mx_, (po[20][1] + pr[20][1]) / 2 + 8, "gap $4.35tn", 20, ink, 700, "middle")
elif form == "hbars":
    ct = top_y + 30; cb = chart_bottom - 20; rh = (cb - ct) / n; mid = (L + Rr) / 2 + S.get("midshift", 0); g2 = 34
    upx = (min(mid - g2 - L, Rr - mid - g2)) / CO[-1] * 0.80
    T(mid - g2, ct - 8, "◀ Money out", 18, cout, 700, "end"); T(mid + g2, ct - 8, "Money in ▶", 18, cin, 700)
    for i in range(n):
        yy = ct + i * rh; h = rh * 0.78
        rect(mid - g2 - CO[i] * upx, yy, CO[i] * upx, h, cout); rect(mid + g2, yy, CR[i] * upx, h, cin)
        if MON[i] in ("Oct", "Apr") or i == 0 or i == n - 1: T(mid, yy + h * 0.8, f"{MON[i]} {str(YR[i])[2:]}", 14, mut, 600, "middle")
    T(mid - g2 - CO[-1] * upx - 8, cb - 6, tn(CO[-1]), 20, ink, 700, "end"); T(mid + g2 + CR[-1] * upx + 8, cb - 6, tn(CR[-1]), 20, ink, 700)
elif form == "fy":
    groups = [("Fiscal 2025", sum(R[:12]), sum(O[:12])), ("Fiscal 2026", sum(R[12:24]), sum(O[12:24])), ("Oct-Nov 2026", sum(R[24:]), sum(O[24:]))]
    ct = top_y + 40; cb = chart_bottom - 60; mx = 8000; upx = (cb - ct) / mx; gw = (Rr - L) / 3; bw = gw * 0.30
    for t in (2000, 4000, 6000): yy = cb - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, f"${t/1000:g}tn", 15, mut, 400, "end")
    for k, (nm, r, ou) in enumerate(groups):
        x0 = L + k * gw + gw * 0.16; rect(x0, cb - r * upx, bw, r * upx, cin); rect(x0 + bw + 8, cb - ou * upx, bw, ou * upx, cout)
        T(x0 + bw / 2, cb - r * upx - 10, tn(r), 17, ink, 700, "middle"); T(x0 + bw * 1.5 + 8, cb - ou * upx - 10, tn(ou), 17, ink, 700, "middle")
        T(x0 + bw + 4, cb + 28, nm, 18, ink, 700, "middle"); T(x0 + bw + 4, cb + 50, f"gap {tn(ou - r)}", 16, cout, 700, "middle")
    line(L - 4, cb, Rr + 4, cb, ink, 2)
    kx = L + 10; ky = ct - 10; rect(kx, ky, 16, 16, cin); T(kx + 24, ky + 14, "Money in", 16, ink, 600); rect(kx + 140, ky, 16, 16, cout); T(kx + 164, ky + 14, "Money out", 16, ink, 600)
elif form == "gap":
    ct = top_y + 40; cb = chart_bottom - 40; mx = max(G) * 1.08; upx = (cb - ct) / mx; cw = (Rr - L) / n; bw = cw * 0.8
    for t in (1000, 2000, 3000, 4000): yy = cb - t * upx; line(L, yy, Rr, yy, grid); T(L - 8, yy + 5, f"${t/1000:g}tn", 15, mut, 400, "end")
    for i in range(n): x = L + i * cw + (cw - bw) / 2; rect(x, cb - G[i] * upx, bw, G[i] * upx, cout if MON[i] != "Apr" else S.get("cdip", S["second"]))
    line(L - 4, cb, Rr + 4, cb, ink, 2)
    for i in range(n):
        if MON[i] == "Oct" or i == 0: T(L + i * cw + 2, cb + 22, f"{MON[i]} {YR[i]}", 14, ink, 600)
    T(Rr + 10, cb - G[-1] * upx + 8, tn(G[-1]), 24, cout, 700); T(Rr + 10, cb - G[-1] * upx + 30, "borrowed", 16, mut)
    T(L + 6 * cw + cw / 2, cb - max(G[4:9]) * upx - 14, "April tax bills", 15, mut, 600, "middle")
    T(L + 10, ct + 10, f"Money in {tn(CR[-1])}  ·  money out {tn(CO[-1])}", 18, ink, 600)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT[:-4] + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert", OUT[:-4] + ".svg", "-o", OUT], check=True); print("ok", OUT)
