#!/usr/bin/env python3
"""Parametric builder for the 30 Dec 2026 inflation_pocket post (what GBP100 of 2000 shopping costs now, ONS CPI D7BT).
Used for the A-F looks, R-Z style experiments and J-M remixes.  usage: draft.py SPEC.json OUT.svg
Every number comes from /tmp/work/post.json; derived figures are computed here."""
import sys, json, subprocess, html
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo, te_headbar
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
P = json.load(open("/tmp/work/post.json")); cost = P["cost_of_2000_100"]; keys = list(cost)
NOW = cost["2026-11"]; BUYS = P["today_buys_2000_pounds"]
assert f"{NOW:.2f}" == "198.76" and f"{BUYS:.2f}" == "50.31"
W, H, B = S.get("W", 1080), S.get("H", 1350), S.get("B", 64)
bg, ink, muted, grid = S.get("bg", "#FBF9F0"), S.get("ink", "#111111"), S.get("muted", "#5A554B"), S.get("grid", "#D5CDBD")
CK, CL = S.get("c_keep", "#3A6FC4"), S.get("c_lost", "#D94437")
F = S.get("fonts", {"title": ["PT Serif", 700], "body": ["Liberation Serif", 400], "num": ["Liberation Serif", 700]})
FT, FB, FN = F["title"], F["body"], F["num"]
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; Bb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, Bb))
def lum(h): r, g, b = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return 0.299 * r + 0.587 * g + 0.114 * b
DARK = {"#D94437": "#9F130E", "#3A6FC4": "#17458F", "#2E8F6C": "#0B6348", "#E8B83A": "#B48A0E", "#1F2F63": "#0D1A45", "#9C4A8C": "#6C2360", "#DD7F2E": "#A65A0A"}
LIGHT = {"#D94437": "#EFA9A3", "#3A6FC4": "#B5CBE6", "#2E8F6C": "#B5D9CB", "#E8B83A": "#F5E3B5", "#1F2F63": "#C3CFEC", "#9C4A8C": "#E8C3E0", "#DD7F2E": "#EFC9AB",
         "#9F130E": "#EFA9A3", "#17458F": "#B5CBE6", "#0B6348": "#B5D9CB", "#B48A0E": "#F5E3B5", "#0D1A45": "#C3CFEC", "#6C2360": "#E8C3E0", "#A65A0A": "#EFC9AB"}
CLD = DARK.get(CL.upper(), CL); CKD = DARK.get(CK.upper(), CK)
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
def R(x, y, w, h, fill, r=0): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{fill}" rx="{r}"/>')
def L(x1, y1, x2, y2, col, sw=2, dash=None): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def PG(p, fill): o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{fill}"/>')
def PL(p, col, sw): o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
def C(x, y, r, fill): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"/>')
R(0, 0, W, H, bg)
left, right = B, W - B; CW = right - left; ctr = S.get("text_align") == "centre"
form = S.get("form", "cols"); chart_first = S.get("layout") == "chart first"
title = S.get("title", ["£100 of shopping in 2000", "now costs £199"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "What the same shopping costs each year by the UK consumer price index · Nov for 2026")
take = S.get("takeaway", "About half of the rise came after 2020: £150 then, £199 now"); take_pos = S.get("take_pos", "under")
src = S.get("source", "Source: ONS consumer price index (CPI, D7BT), released 16 Dec 2026")
logo = S.get("logo", "full"); fv = S.get("footer", "rule_above"); it_sub = S.get("italic_sub", True)
if chart_first: take_pos = "none"
# ---- footer
if logo == "full" and not S.get("logo_top"):
    svg_, ftop = te_footer.footer(fv, left, right, H - B, src, h=S.get("logo_h", 42), size=16, ink=ink, muted=muted, font=FB[0], italic=it_sub, bleed_right=W)
    o.append(svg_)
else:
    ss = fit(src, FB, 16, CW - (150 if logo == "text" and not S.get("logo_top") else 0), it_sub); T(left, H - B - 4, src, FB, ss, muted, it=it_sub); ftop = H - B - 30
    if logo == "text" and not S.get("logo_top"): o.append(te_logo.logo(right, H - B - 44, 44, mark=False)); ftop = H - B - 54
if S.get("logo_top"):
    o.append(te_logo.logo(right, B - 6, 46, mark=(logo != "text")))
def header(y):
    """headline (+ headbar) + subheading; returns the y under it"""
    hb = S.get("headbar"); tx = left
    lines = [" ".join(title)] if full else title
    if not S.get("show_title", True):
        lines = []; hb = None
    if hb:
        sp = te_headbar.spec(hb, W)
        if sp["kind"] == "top": o.append(te_headbar.svg(hb, left, y, card_w=W, ink=ink)); y += sp["t"] + 26
        else: tx = left + sp["t"] + sp["gap"]
    maxw = (right - tx) - (190 if S.get("logo_top") and not chart_first else 0)
    size = min([S.get("tsize", 62)] + [fit(l, FT, S.get("tsize", 62), maxw) for l in lines])
    if full and lines: size = min(S.get("tsize", 96), fit(lines[0], FT, 96, maxw))
    ax = W / 2 if ctr else tx; an = "middle" if ctr else "start"
    y0 = y + size * 0.78
    for i, l in enumerate(lines): T(ax, y0 + i * size * 1.08, l, FT, size, ink, an)
    yb = y0 + (len(lines) - 1) * size * 1.08 if lines else y - 10
    if hb and te_headbar.spec(hb, W)["kind"] == "left": o.append(te_headbar.svg(hb, left, y0 - size * 0.74, yb + size * 0.1, card_w=W, ink=ink))
    y = yb + 14
    if sub:
        ss = fit(sub, FB, S.get("ssize", 23), right - tx, it_sub); T(ax, y + ss + 8, sub, FB, ss, muted, an, it_sub); y += ss + 18
    if take_pos == "title":
        ts = fit(take, FN, 26, right - tx); T(ax, y + ts + 12, take, FN, ts, ink, an); y += ts + 22
    return y
if chart_first:
    # bottom block: one-line headline, subheading (source is in the footer row)
    ts = min(S.get("tsize", 64), fit(" ".join(title), FT, 64, CW)); ss = fit(sub, FB, 22, CW, it_sub)
    yb = ftop - 40; ax = W / 2 if ctr else left; an = "middle" if ctr else "start"
    T(ax, yb, sub, FB, ss, muted, an, it_sub); T(ax, yb - ss - 18, " ".join(title), FT, ts, ink, an)
    cy0 = B + (70 if S.get("logo_top") else 8); cy1 = yb - ss - 18 - ts - 60
else:
    cy0 = header(B + 6) + 34
    cy1 = ftop - 30
    if take_pos == "under":
        ts = fit(take, FN, 27, CW); T(left, ftop - 26, take, FN, ts, ink); cy1 = ftop - 26 - ts - 34
# ---- chart
key = S.get("key", form in ("cols", "line", "step"))
if key and form in ("cols", "step", "line"):
    ks = 22; kx = left
    for col, lab in ((CK, "the £100 it cost in 2000"), (CL, "extra it costs now")):
        R(kx, cy0, 22, 22, col, S.get("radius", 0) / 4); T(kx + 32, cy0 + 19, lab, FN, ks, ink); kx += 32 + tw(lab, FN, ks) + 40
    cy0 += 56
x0, x1, y0, y1 = left + 66, right, cy0 + 40, cy1 - 40
def axis(vmax, step, fmt=lambda v: f"£{v}"):
    Y = lambda v: y1 - (y1 - y0) * v / vmax
    if S.get("axis", True):
        for v in range(step, vmax + 1, step): L(x0, Y(v), x1, Y(v), grid, 1.6, "2 8")
        for v in range(0, vmax + 1, step): T(x0 - 12, Y(v) + 7, fmt(v), FB, 20, muted, "end")
    return Y
r = S.get("radius", 0)
if form == "cols":
    Y = axis(200, 50); n = len(keys); slot = (x1 - x0) / n; bw = slot * S.get("bar", 0.62)
    for i, k in enumerate(keys):
        bx = x0 + i * slot + (slot - bw) / 2
        R(bx, Y(100), bw, y1 - Y(100), CK); R(bx, Y(cost[k]), bw, Y(100) - Y(cost[k]), CL)
    L(x0, y1, x1, y1, ink, 3); L(x0, Y(100), x1, Y(100), ink, 2.2, "3 6")
    cx = lambda k: x0 + keys.index(k) * slot + slot / 2
    for k in ("2000", "2005", "2010", "2015", "2020"): T(cx(k), y1 + 30, k, FB, 20, muted, "middle")
    T(x1, y1 + 30, "Nov 2026", FN, 20, ink, "end")
    for k, lab in (("2010", "£123"), ("2020", "£150")): T(cx(k) + bw / 2, Y(cost[k]) - 12, lab, FN, 28, ink, "end")
    T(cx("2000"), Y(100) - 12, "£100", FN, 28, CKD, "middle"); T(x1, Y(NOW) - 14, "£198.76", FN, 38, CLD, "end")
elif form == "line":
    Y = axis(200, 50); t0, t1 = 2000, 2026 + 10.5 / 12
    X = lambda k: x0 + (x1 - x0 - 10) * (((2026 + 10.5 / 12) if k == "2026-11" else int(k) + 0.5) - t0) / (t1 - t0)
    pts = [(X(k), Y(cost[k])) for k in keys]
    PG([(x0, Y(100))] + pts + [(pts[-1][0], Y(100))], LIGHT.get(CL.upper(), CL)); PG([(x0, y1), (x0, Y(100)), (pts[-1][0], Y(100)), (pts[-1][0], y1)], LIGHT.get(CK.upper(), CK))
    PL(pts, CL, 6); L(x0, y1, x1, y1, ink, 3); L(x0, Y(100), x1, Y(100), ink, 2.2, "3 6")
    for (px, py), k in zip(pts, keys):
        if k in ("2000", "2010", "2020", "2026-11"): C(px, py, 8, CLD if k != "2000" else CKD)
    for k in ("2000", "2005", "2010", "2015", "2020"): T(X(k), y1 + 30, k, FB, 20, muted, "middle")
    T(x1, y1 + 30, "Nov 2026", FN, 20, ink, "end")
    T(X("2010"), Y(cost["2010"]) - 22, "£123", FN, 28, ink, "middle"); T(X("2020"), Y(cost["2020"]) - 22, "£150", FN, 28, ink, "middle")
    T(X("2000") + 4, Y(100) - 20, "£100", FN, 28, CKD); T(x1, Y(NOW) - 22, "£198.76", FN, 38, CLD, "end")
    T(x0 + 14, (Y(100) + y1) / 2, "the £100 it cost in 2000", FN, 24, ink); T(X("2014"), Y(118), "extra it costs now", FN, 24, CLD)
elif form in ("milestones", "step"):
    ms = ["2000", "2005", "2010", "2015", "2020", "2026-11"] if form == "milestones" else ["2000", "2010", "2020", "2026-11"]
    lab = lambda k: "Nov 2026" if k == "2026-11" else k
    if form == "milestones":       # horizontal bars from zero, one per milestone year
        lx = left + 118; vx1 = right - 120; n = len(ms); pitch = (y1 - y0 + 40) / n; bh = min(pitch * 0.58, 60)
        Xv = lambda v: lx + (vx1 - lx) * v / 200
        for i, k in enumerate(ms):
            yy = y0 - 20 + i * pitch + (pitch - bh) / 2
            T(left, yy + bh / 2 + 9, lab(k), FN, 26 if k != "2026-11" else 24, ink)
            R(lx, yy, Xv(100) - lx, bh, CK, r); R(Xv(100), yy, Xv(cost[k]) - Xv(100), bh, CL, r) if cost[k] > 100.01 else None
            T(Xv(cost[k]) + 12, yy + bh / 2 + 11, f"£{cost[k]:.2f}" if k == "2026-11" else f"£{cost[k]:.0f}", FN, 34 if k == "2026-11" else 28, CLD if k == "2026-11" else ink)
        L(lx, y0 - 30, lx, y0 - 20 + n * pitch, ink, 3); L(Xv(100), y0 - 30, Xv(100), y0 - 20 + n * pitch, ink, 2, "3 6")
        T(Xv(100), y0 - 40, "£100", FB, 20, muted, "middle")
    else:                          # four big columns, one per decade + now
        Y = axis(200, 50); n = len(ms); slot = (x1 - x0) / n; bw = slot * S.get("bar", 0.55)
        for i, k in enumerate(ms):
            bx = x0 + i * slot + (slot - bw) / 2
            R(bx, Y(100), bw, y1 - Y(100), CK, 0); R(bx, Y(cost[k]), bw, Y(100) - Y(cost[k]) + (0.01 if cost[k] > 100.01 else 0), CL, 0)
            T(bx + bw / 2, Y(cost[k]) - 14, f"£{cost[k]:.2f}" if k == "2026-11" else f"£{cost[k]:.0f}", FN, 34, CLD if k == "2026-11" else ink, "middle")
            T(bx + bw / 2, y1 + 34, lab(k), FN, 24, ink, "middle")
        L(x0, y1, x1, y1, ink, 3); L(x0, Y(100), x1, Y(100), ink, 2.2, "3 6")
elif form == "halves":             # 100 squares = GBP100 in 2000; today's GBP100 buys 50 of them
    gw = min(CW, (y1 - y0 - 70) * 1.0); cols = 10; gap = gw * 0.018; cs = (gw - gap * (cols - 1)) / cols
    gx = left + (CW - gw) / 2 if S.get("grid_centre", True) else left; gy = y0 - 10
    full_n = round(BUYS)
    for i in range(100):
        rr, cc = divmod(i, cols); x = gx + cc * (cs + gap); y = gy + rr * (cs + gap)
        R(x, y, cs, cs, CK if i < full_n else LIGHT.get(CL.upper(), CL), r / 3)
    ly = gy + 10 * (cs + gap) + 14
    R(gx, ly, 22, 22, CK, r / 3); T(gx + 32, ly + 19, "what £100 buys today (50 of the 100 squares)", FN, 23, ink)
    R(gx, ly + 34, 22, 22, LIGHT.get(CL.upper(), CL), r / 3); T(gx + 32, ly + 53, "the half lost to rising prices since 2000", FN, 23, ink)
o.append("</svg>")
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o)
open(OUT, "w").write(svg)
