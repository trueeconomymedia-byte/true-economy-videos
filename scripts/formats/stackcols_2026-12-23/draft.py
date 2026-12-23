#!/usr/bin/env python3
"""Parametric builder for the 23 Dec 2026 Championship stacked-columns post (solar's share of world electricity, monthly Sep 2023 - Sep 2026),
used for the A-F looks and the R-Z / J-M drafts. usage: draft.py SPEC.json OUT.svg   (adapted from stackcols_2026-12-12/draft.py)
Numbers come from data.json next to this file (Ember monthly electricity data, world, net imports excluded); derived figures computed here.
Forms: stack (37 monthly stacked columns, TWh), share (solar's share of each month, % columns), sept (each September 2023-2026, stacked, share on top),
area (stacked area of the real monthly points, straight segments), solar (solar TWh alone, monthly columns), share100 (100% columns).
All columns/areas start at zero on one linear scale."""
import sys, os, json, html, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
D = json.load(open(os.path.join(HERE, "data.json")))
MS = D["x"]; SO = D["layers"][0]["values"]; RE = D["layers"][1]["values"]; TO = [a + b for a, b in zip(SO, RE)]
SH = [100 * a / t for a, t in zip(SO, TO)]
assert MS[0] == "2023-09" and MS[-1] == "2026-09" and round(SO[-1]) == 310 and round(TO[-1]) == 2698 and round(SH[-1]) == 12 and round(SH[0]) == 6
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FAF7F0"), S.get("ink", "#1A1A1A"), S.get("muted", "#5A564F"), S.get("grid", "#DDD8CE")
CM, CR = S.get("c_main", "#E8B83A"), S.get("c_rest", "#B8B3AA")
CL = S.get("c_lab", {"#E8B83A": "#B48A0E", "#F5E3B5": "#B48A0E", "#B5CBE6": "#17458F", "#EFC9AB": "#A65A0A"}.get(CM.upper() if False else CM, CM))
F = S.get("fonts", {"title": ["PT Serif", 700], "body": ["Lora", 400], "num": ["Lora", 700]}); FT, FB, FN = F["title"], F["body"], F["num"]
_fc = {}
def fpath(fam, wt, it=False):
    k = (fam, wt, it)
    if k not in _fc: _fc[k] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(wt, 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
    return _fc[k]
def tw(t, f, size, it=False): return ImageFont.truetype(fpath(f[0], f[1], it), 200).getlength(t) * size / 200
def fit(t, f, size, maxw, it=False): return min(size, size * 0.97 * maxw / max(tw(t, f, size, it), 1))
o = []
def T(x, y, t, f, size, fill=None, anchor="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{size:.1f}" fill="{fill or ink}" text-anchor="{anchor}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, fill, r=0): o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w, 0):.2f}" height="{max(h, 0):.2f}" fill="{fill}" rx="{r}"/>')
def L(x1, y1, x2, y2, col, sw=1.5): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"/>')
def PG(p, fill): o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{fill}"/>')
R(0, 0, W, H, bg)
left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "stack"); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["Solar's share of the world's", "power has nearly doubled"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "World electricity generation each month, TWh, Sep. 2023 to Sep. 2026")
take = S.get("takeaway", "Solar made 6% of the world's electricity in Sep. 2023 and 12% in Sep. 2026."); take_pos = S.get("take_pos", "chart")
src = S.get("source", "Source: Ember monthly electricity data · net imports excluded")
logo = S.get("logo", "full"); fv = S.get("footer", "logo_underline"); it_sub = S.get("italic_sub", True)
tsz = S.get("tsize", 56); hdr = S.get("header", "plain"); acc = S.get("accent", CM); hb = S.get("headbar")
if logo == "full" and not S.get("logo_top"):
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 42), size=16, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
    o.append(svg_)
else:
    ss = fit(src, FB, 16, CW - (150 if logo == "text" else 0), it_sub); T(left, H - B - 6, src, FB, ss, muted, it=it_sub); ftop = H - B - 34
    if logo == "text" and not S.get("logo_top"): o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 58
if S.get("logo_top") and logo != "none":
    o.append(te_logo.logo(right, B, 44, mark=False) if logo == "text" else te_logo.lockup(right, B, 44))
def block(y):
    ax = W / 2 if ctr else left; an = "middle" if ctr else "start"
    if hdr == "rule": R(left, y, CW, 5, acc); y += 34
    if hdr == "bar": R(left, y, 90, 9, acc); y += 36
    lines = [" ".join(title)] if full else title
    if hb and hb.startswith("top") and S.get("show_title", True):
        R(ax - (48 if ctr else 0), y, 96, 9 if hb == "top_thick" else 4, ink); y += 26 + 9
    tx = ax; y_start = y
    if hb and hb.startswith("left") and not ctr: tx = left + (12 if "thick" in hb else 5) + 34
    if S.get("show_title", True):
        for ln in lines:
            s = fit(ln, FT, S.get("tsize_full", 64) if full else tsz, (right - tx) - (160 if S.get("logo_top") and not chart_first else 0)); y += s * (0.80 if full else 0.98); T(tx, y, ln, FT, s, ink, an)
        if hb and hb.startswith("left") and not ctr: R(left, y_start + 6, 12 if "thick" in hb else 5, y - y_start + 4, ink)
        y += (s * 0.36) if full else tsz * 0.30
    if S.get("show_sub", True) and sub:
        s = fit(sub, FB, 23, right - tx, it_sub); y += 30; T(tx, y, sub, FB, s, muted, an, it=it_sub); y += 12
    if take_pos == "title" and take:
        s = fit(take, FN, 24, right - tx); y += 38; T(tx, y, take, FN, s, ink, an); y += 8
    return y
if chart_first:
    o_save = len(o); yb = block(0); del o[o_save:]
    ty0 = ftop - 40 - yb; block(ty0); ctop, cbot = B + (60 if S.get("logo_top") else 6), ty0 - 54
else:
    ctop = block(B) + 34; cbot = ftop - 30
    if take_pos == "chart" and take:
        s = fit(take, FN, 24, CW); T(W / 2 if ctr else left, cbot - 4, take, FN, s, ink, "middle" if ctr else "start"); cbot -= 46
key = S.get("key", "top"); axis = S.get("axis", True)
def keyrow(y, items):
    x = left + (60 if axis else 0)
    for name, col in items:
        R(x, y - 15, 26, 17, col); T(x + 36, y, name, FB, 20, ink); x += 36 + tw(name, FB, 20) + 30
    return y + 26
if key == "top" and form not in ("share", "solar"):
    ctop = keyrow(ctop + 4, [("Solar", CM), ("All other sources", CR)]) + 18
LB = 48
idx = [MS.index(m) for m in (["2023-09", "2024-09", "2025-09", "2026-09"] if form == "sept" else MS)]
if form in ("share",): top_v, step, unit = 14, 2, "%"
elif form == "share100": top_v, step, unit = 100, 25, "%"
elif form == "solar": top_v, step, unit = 400, 100, ""
else: top_v, step, unit = 3000, 500, ""
pl = left + (62 if axis else 0); pr = right - (S.get("end_w", 160) if form in ("stack", "area", "share100") else 0)
pb = cbot - LB; pt = ctop + (44 if form == "sept" else 8)
Y = lambda v: pb - v / top_v * (pb - pt)
if axis:
    v = 0
    while v <= top_v + 1e-9:
        L(pl, Y(v), pr, Y(v), grid if v else ink, 1 if v else 1.6)
        T(pl - 10, Y(v) + 6, f"{v:,g}{unit}", FB, 18, muted, "end"); v += step
else:
    L(pl, Y(0), pr, Y(0), ink, 1.6)
n = len(idx); cw = (pr - pl) / n
MON = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sep.", "Oct.", "Nov.", "Dec."]
if form == "area":
    pS = [(pl + cw * (i + 0.5), Y(SO[j])) for i, j in enumerate(idx)]; pT = [(pl + cw * (i + 0.5), Y(TO[j])) for i, j in enumerate(idx)]
    PG(pT + [(x, Y(0)) for x, _ in pT[::-1]], CR); PG(pS + [(x, Y(0)) for x, _ in pS[::-1]], CM)
else:
    bw = cw * (S.get("bar_w", 0.74) if form != "sept" else 0.5)
    for i, j in enumerate(idx):
        x0 = pl + i * cw + (cw - bw) / 2
        if form == "share": R(x0, Y(SH[j]), bw, Y(0) - Y(SH[j]), CM)
        elif form == "solar": R(x0, Y(SO[j]), bw, Y(0) - Y(SO[j]), CM)
        else:
            a, b = (SH[j], 100) if form == "share100" else (SO[j], TO[j])
            R(x0, Y(a), bw, Y(0) - Y(a), CM); R(x0, Y(b), bw, Y(a) - Y(b), CR)
            if form == "sept":
                T(x0 + bw / 2, Y(TO[j]) - 36, f"{SH[j]:.1f}% solar", FN, 24, CL, "middle"); T(x0 + bw / 2, Y(TO[j]) - 10, f"{SO[j]:,.0f} of {TO[j]:,.0f} TWh", FB, 17, muted, "middle")
    if form == "share":
        T(pl + cw * 0.5, Y(SH[0]) - 10, f"{SH[0]:.0f}%", FN, 22, CL, "middle"); T(pl + cw * (n - 0.5), Y(SH[-1]) - 10, f"{SH[-1]:.1f}%", FN, 24, CL, "middle")
        k = SH.index(max(SH)); T(pl + cw * (k + 0.5), Y(SH[k]) - 10, f"{SH[k]:.1f}%", FN, 20, CL, "middle")
    if form == "solar":
        T(pl + cw * 0.5, Y(SO[0]) - 10, f"{SO[0]:.0f}", FN, 22, CL, "middle"); T(pl + cw * (n - 0.5), Y(max(SO[-4:])) - 34, f"{SO[-1]:.0f} TWh", FN, 22, CL, "end"); L(pl + cw * (n - 0.5), Y(max(SO[-4:])) - 28, pl + cw * (n - 0.5), Y(SO[-1]) - 4, CL, 1.4)
for i, j in enumerate(idx):
    m = MS[j]; xm = pl + cw * (i + 0.5)
    if form == "sept":
        T(xm, pb + 26, f"Sep. {m[:4]}", FB, 20, muted, "middle")
    elif m[5:7] in ("01", "07"):
        T(xm, pb + 22, MON[int(m[5:7]) - 1], FB, 16, muted, "middle"); T(xm, pb + 41, m[:4], FB, 16, muted, "middle")
if form in ("stack", "area", "share100"):
    xe = pr + 14; j = len(MS) - 1
    if form == "share100": yS, yR, vS, vR = Y(SH[j] / 2), Y((SH[j] + 100) / 2), f"{SH[j]:.1f}%", f"{100 - SH[j]:.1f}%"
    else:
        yS, yR, vS, vR = Y(SO[j] / 2), Y((SO[j] + TO[j]) / 2), f"{SO[j]:,.0f} TWh ({SH[j]:.0f}%)", f"{RE[j]:,.0f} TWh"
        T(xe, Y(TO[j]) - 4, "Total:", FN, 20, ink); T(xe, Y(TO[j]) + 20, f"{TO[j]:,.0f} TWh", FN, 20, ink)
    yS = min(yS, Y(0) - 34)
    T(xe, yS - 4, "Solar", FN, 20, CL); T(xe, yS + 20, vS, FN, 18, CL)
    T(xe, yR - 4, "All other", FN, 20, muted); T(xe, yR + 20, "sources", FN, 20, muted); T(xe, yR + 44, vR, FN, 18, muted)
if form == "share" and "share" not in (sub or "").lower(): T(pl + 10, pt - 14, "Solar's share of world electricity each month", FB, 19, muted)
if form == "solar" and "solar" not in (sub or "").lower(): T(pl + 10, pt - 14, "Solar generation each month, terawatt-hours", FB, 19, muted)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT, "w").write(svg); print("ok", OUT)
