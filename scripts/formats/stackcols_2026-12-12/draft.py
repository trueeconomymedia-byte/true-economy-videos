#!/usr/bin/env python3
"""Parametric builder for the 12 Dec 2026 Championship stacked-columns post (China's share of world CO2, 1990-2025), used for the
A-F looks and the R-Z / J-M drafts.  usage: draft.py SPEC.json OUT.svg
Numbers come from data.json next to this file (Global Carbon Budget 2026 via OWID co2-data); every derived figure is computed here.
Forms: stack (36 yearly stacked columns), five (stacked columns every five years with China's share on top), share (100% columns),
area (stacked area of the real yearly points, straight segments), pair (China vs rest of world side by side every five years),
line (China's share of the world as yearly columns, %).  All columns/areas start at zero on one linear scale."""
import sys, os, json, html, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
D = json.load(open(os.path.join(HERE, "data.json")))
YR = [int(x) for x in D["x"]]; CH = D["layers"][0]["values"]; RE = D["layers"][1]["values"]; TO = [a + b for a, b in zip(CH, RE)]
SH = [100 * a / t for a, t in zip(CH, TO)]
assert YR[0] == 1990 and YR[-1] == 2025 and round(CH[-1], 1) == 12.4 and round(TO[-1], 1) == 39.0 and round(SH[-1]) == 32 and round(SH[0]) == 11
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FAF7F0"), S.get("ink", "#1A1A1A"), S.get("muted", "#5A564F"), S.get("grid", "#DDD8CE")
CM, CR = S.get("c_main", "#D94437"), S.get("c_rest", "#B8B3AA")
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
def L(x1, y1, x2, y2, col, sw=1.5, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def PG(p, fill): o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{fill}"/>')
R(0, 0, W, H, bg)
left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "stack"); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["China now emits almost", "a third of the world's CO2"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "Yearly CO2 from fossil fuels and cement, billion tonnes, 1990-2025")
take = S.get("takeaway", "China's yearly emissions are five times their 1990 level."); take_pos = S.get("take_pos", "chart")
src = S.get("source", "Source: Global Carbon Budget 2026 via Our World in Data")
logo = S.get("logo", "full"); fv = S.get("footer", "logo_underline"); it_sub = S.get("italic_sub", True)
tsz = S.get("tsize", 56); hdr = S.get("header", "plain"); acc = S.get("accent", CM)
# footer: one of the four fixed footers (full logo), or a one-line source with words-only / no logo
if logo == "full" and not S.get("logo_top"):
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 42), size=16, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
    o.append(svg_)
else:
    ss = fit(src, FB, 16, CW - (150 if logo == "text" else 0), it_sub); T(left, H - B - 6, src, FB, ss, muted, it=it_sub); ftop = H - B - 34
    if logo == "text" and not S.get("logo_top"): o.append(te_logo.logo(right, H - B - 46, 46, mark=False)); ftop = H - B - 58
if S.get("logo_top") and logo != "none":
    o.append(te_logo.logo(right, B, 44, mark=(logo == "full")) if logo == "text" else te_logo.lockup(right, B, 44))
def block(y):
    ax = W / 2 if ctr else left; an = "middle" if ctr else "start"
    if hdr == "rule": R(left, y, CW, 5, acc); y += 34
    if hdr == "bar": R(left, y, 90, 9, acc); y += 36
    if S.get("show_title", True):
        if full:
            t = " ".join(title); s = fit(t, FT, S.get("tsize_full", 64), CW - (150 if S.get("logo_top") and not chart_first else 0))
            y += s * 0.80; T(ax, y, t, FT, s, ink, an); y += s * 0.36
        else:
            for ln in title:
                s = fit(ln, FT, tsz, CW - (160 if S.get("logo_top") else 0)); y += s * 0.98; T(ax, y, ln, FT, s, ink, an)
            y += tsz * 0.30
    if S.get("show_sub", True) and sub:
        s = fit(sub, FB, 23, CW, it_sub); y += 30; T(ax, y, sub, FB, s, muted, an, it=it_sub); y += 12
    if take_pos == "title" and take:
        s = fit(take, FN, 24, CW); y += 38; T(ax, y, take, FN, s, ink, an); y += 8
    return y
if chart_first:
    # measure the text block, then put it at the bottom above the footer; chart fills the top
    o_save = len(o); yb = block(0); del o[o_save:]
    ty0 = ftop - 40 - yb; block(ty0); ctop, cbot = B + (60 if S.get("logo_top") else 6), ty0 - 54
else:
    ctop = block(B) + 34; cbot = ftop - 30
    if take_pos == "chart" and take:
        s = fit(take, FN, 24, CW); T(W / 2 if ctr else left, cbot - 4, take, FN, s, ink, "middle" if ctr else "start"); cbot -= 46
# ---------- chart ----------
key = S.get("key", "top"); axis = S.get("axis", True)
def keyrow(y, items):
    x = left + (54 if axis and form not in ("share",) else 0)
    for name, col in items:
        R(x, y - 15, 26, 17, col); T(x + 36, y, name, FB, 20, ink); x += 36 + tw(name, FB, 20) + 30
    return y + 26
if key == "top" and form not in ("line",):
    ctop = keyrow(ctop + 4, [("China", CM), ("Rest of the world", CR)]) + 18
LB = 40 if form == "share" else 22    # space for year labels
def ytick(v, top_v):
    return v
if form in ("stack", "five", "area", "pair", "share", "line"):
    xs = YR if form in ("stack", "area", "share", "line") else [1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025]
    idx = [YR.index(x) for x in xs]
    if form == "share" or form == "line":
        top_v, step, unit = 100 if form == "share" else 40, 25 if form == "share" else 10, "%"
    else:
        top_v, step, unit = (45, 10, "") if form != "pair" else (30, 10, "")
    pl = left + (54 if axis else 0); pr = right - (S.get("end_w", 150) if form in ("stack", "area", "share") else 0)
    pb = cbot - LB; pt = ctop + (30 if form in ("five", "pair") else 8)
    Y = lambda v: pb - v / top_v * (pb - pt)
    if axis:
        v = 0
        while v <= top_v + 1e-9:
            L(pl, Y(v), pr, Y(v), grid if v else ink, 1 if v else 1.6)
            T(pl - 10, Y(v) + 6, f"{v:g}{unit}", FB, 18, muted, "end"); v += step
    else:
        L(pl, Y(0), pr, Y(0), ink, 1.6)
    n = len(xs); cw = (pr - pl) / n
    if form == "area":
        ptsC = [(pl + cw * (i + 0.5), Y(CH[j])) for i, j in enumerate(idx)]; ptsT = [(pl + cw * (i + 0.5), Y(TO[j])) for i, j in enumerate(idx)]
        PG(ptsT + [(x, Y(0)) for x, _ in ptsT[::-1]], CR); PG(ptsC + [(x, Y(0)) for x, _ in ptsC[::-1]], CM)
    else:
        bw = cw * (S.get("bar_w", 0.74) if form != "pair" else 0.36)
        for i, j in enumerate(idx):
            x0 = pl + i * cw + (cw - bw * (2 if form == "pair" else 1)) / 2
            if form == "pair":
                R(x0, Y(CH[j]), bw, Y(0) - Y(CH[j]), CM); R(x0 + bw, Y(RE[j]), bw, Y(0) - Y(RE[j]), CR)
                T(x0 + bw / 2, Y(CH[j]) - 8, f"{CH[j]:.1f}", FN, 17, CM, "middle"); T(x0 + bw * 1.5, Y(RE[j]) - 8, f"{RE[j]:.1f}", FN, 17, muted, "middle")
            elif form == "line":
                R(x0, Y(SH[j]), bw, Y(0) - Y(SH[j]), CM if j in (0, len(YR) - 1) else S.get("c_mid", CM))
            else:
                a, b = (SH[j], 100) if form == "share" else (CH[j], TO[j])
                R(x0, Y(a), bw, Y(0) - Y(a), CM); R(x0, Y(b), bw, Y(a) - Y(b), CR)
                if form == "five":
                    T(x0 + bw / 2, Y(TO[j]) - 34, f"{SH[j]:.0f}%", FN, 22, CM, "middle"); T(x0 + bw / 2, Y(TO[j]) - 10, f"{TO[j]:.1f}bn t", FB, 16, muted, "middle")
        if form == "line":
            T(pl + cw * 0.5, Y(SH[0]) - 10, f"{SH[0]:.0f}%", FN, 22, CM, "middle"); T(pl + cw * (n - 0.5), Y(SH[-1]) - 10, f"{SH[-1]:.0f}%", FN, 26, CM, "middle")
    for i, x in enumerate(xs):
        if form in ("five", "pair") or x % 5 == 0:
            T(pl + cw * (i + 0.5), pb + 24, str(x), FB, 18, muted, "middle")
    if form in ("stack", "area", "share"):
        xe = pr + 14; j = len(YR) - 1
        if form == "share":
            yC, yR, vC, vR = Y(SH[j] / 2), Y((SH[j] + 100) / 2), f"{SH[j]:.0f}%", f"{100 - SH[j]:.0f}%"
        else:
            yC, yR, vC, vR = Y(CH[j] / 2), Y((CH[j] + TO[j]) / 2), f"{CH[j]:.1f}bn t", f"{RE[j]:.1f}bn t"
            T(pl + cw * (n - 0.5), Y(TO[j]) - 12, f"{TO[j]:.1f}bn t", FN, 22, ink, "middle")
        T(xe, yC - 4, "China", FN, 20, CM); T(xe, yC + 20, vC + ("" if form == "share" else f" ({SH[j]:.0f}%)"), FN, 19 if form != "share" else 20, CM)
        T(xe, yR - 4, "Rest of", FN, 20, muted); T(xe, yR + 20, "the world", FN, 20, muted); T(xe, yR + 44, vR, FN, 19, muted)
    if form == "line":
        T(pl + 50, pt - 14, "China's share of the world's CO2 each year", FB, 19, muted)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT, "w").write(svg); print("ok", OUT)
