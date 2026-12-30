#!/usr/bin/env python3
"""US vs UK health (Premier 30 Dec 2026): main post, A-F looks, R-Z and J-M drafts. draft.py SPEC.json OUT.svg
forms: axis (central-axis diverging bars, the us_vs_uk standard), paired (two panels of paired columns), dots (dot pairs on a scale),
big (big numbers with slim bars), scatter (spending across, life expectancy up, OECD average as the reference point)."""
import sys, json, subprocess, html, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, HERE)
from PIL import ImageFont
import te_footer, te_logo, te_headbar
from te_flags import flag
from data import SPEND, LIFE, SPEND_GAP, LIFE_GAP, AVOID, WHO23
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]; g = S.get
W, H, B = g("W", 1080), g("H", 1350), g("B", 64)
bg, ink, muted, grid = g("bg", "#FAF8F0"), g("ink", "#111111"), g("muted", "#5A554B"), g("grid", "#D5CDBD")
US, UK = g("us", "#3A6FC4"), g("uk", "#D94437"); USL, UKL = g("us_l", "#B5CBE6"), g("uk_l", "#EFA9A3")
F = g("fonts", {}); FT = F.get("title", ["Gloock", 400]); FB = F.get("body", ["Libre Franklin", 500]); FN = F.get("num", ["Libre Franklin", 700])
WT = {300: 50, 400: 80, 500: 100, 600: 180, 700: 200, 800: 205}
_c = {}
def fnt(f, it=False):
    k = (f[0], f[1], it)
    if k not in _c:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{f[0]}:weight={WT.get(f[1], 200)}" + (":italic" if it else "")], capture_output=True, text=True).stdout
        x = ImageFont.truetype(p, 200)
        try: x.set_variation_by_axes([f[1]] if len(x.get_variation_axes()) == 1 else [a["default"] if b"eight" not in a["name"] else f[1] for a in x.get_variation_axes()])
        except Exception: pass
        _c[k] = x
    return _c[k]
def tw(t, f, s, it=False): return fnt(f, it).getlength(t) * s / 200
def fit(t, f, s, mw, it=False): return min(s, s * .985 * mw / max(tw(t, f, s, it), 1))
o = []
def T(x, y, t, f, s, fill=None, a="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-weight="{f[1]}" font-size="{s:.1f}" fill="{fill or ink}" text-anchor="{a}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, c, r=0): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{c}" rx="{r}"/>')
def L(a, b, c, d, col, sw=2, dash=None): o.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
def C(x, y, r, c, st=None): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}"' + (f' stroke="{st}" stroke-width="3"' if st else "") + "/>")
def lum(h): r, g_, b = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return .299*r + .587*g_ + .114*b
on = lambda c: "#FFFFFF" if lum(c) < 150 else ink
R(0, 0, W, H, bg); left, right = B, W - B; cw = right - left; ctr = g("text_align") == "centre"; rad = g("radius", 0)
title = g("title", ["The US spends more on health,", "but Britons live longer"]); sub = g("sub", "Health spending as a share of the economy, 2024 · life expectancy at birth, 2023")
take = g("takeaway", "The US spends more of its economy on health, yet its people live shorter lives")
src = g("source", "Source: OECD Health at a Glance 2025 · checked against ONS, CDC and KFF")
logo = g("logo", "full"); chart_first = g("layout") == "chart first"; it = g("italic_sub", True); bar = g("headbar")
# ---- footer
if logo == "full" and not chart_first:
    s_, ft = te_footer.footer(g("footer", "logo_underline"), left, right, H - B, src, h=44, size=16, ink=ink, muted=muted, font=FB[0], bleed_right=W); o.append(s_)
else:
    lw = 120 if logo == "text" else 0
    T(left, H - B - 4, src, FB, fit(src, FB, 16, cw - lw), muted); ft = H - B - 30
    if logo == "text": o.append(te_logo.logo(right, H - B - 44, 44, mark=False)); ft = H - B - 54
if logo == "full" and chart_first: o.append(te_logo.logo(right, B - 20, 46))
def block(y, draw=True):
    x = W / 2 if ctr else left; an = "middle" if ctr else "start"; mw = cw - (150 if chart_first and logo == "full" and not ctr else 0)
    if bar and bar.startswith("top"):
        if draw: o.append(te_headbar.svg(bar, W / 2 - 48 if ctr else left, y, card_w=1080, ink=ink))
        sp = te_headbar.spec(bar); y += sp["t"] + sp["gap"]
    lines = []
    ts = min([fit(l, FT, g("tsize", 66), mw - (te_headbar.spec(bar)["t"] + te_headbar.spec(bar)["gap"] if bar and bar.startswith("left") else 0)) for l in title] or [40])
    if bar and bar.startswith("left"): sp = te_headbar.spec(bar); x = left + sp["t"] + sp["gap"]; mw = right - x
    yt = y
    for i, l in enumerate(title):
        y += ts * (.80 if i == 0 else 1.12)
        if draw: T(x, y, l, FT, ts, ink, an)
    if bar and bar.startswith("left") and draw and title: o.append(te_headbar.svg(bar, left, yt + ts * .06, y + ts * .2, card_w=1080, ink=ink))
    if sub:
        ss = fit(sub, FB, g("sub_size", 23), mw, it); y += ts * .28 + ss * 1.2
        if draw: T(x, y, sub, FB, ss, muted, an, it)
    return y + 8
if chart_first:
    bh = block(0, False); ty = ft - 30 - bh; block(ty); y0 = B + 40; y1 = ty - 60
else:
    y0 = block(B) + g("gap_top", 40); y1 = ft - 30
    if take: T(W / 2 if ctr else left, ft - 26, take, FN, fit(take, FN, g("take_size", 25), cw), g("notecol", ink), "middle" if ctr else "start"); y1 = ft - 80
form = g("form", "axis"); fl = g("flags", True)
ROWS = [("Health spending", "share of the economy (GDP), 2024", SPEND, "%", 1, f"The US spends {SPEND_GAP} points more of its economy on health", False),
        ("Life expectancy at birth", "years, 2023 · higher is better", LIFE, " yrs", 1, f"People in the UK can expect to live {LIFE_GAP} years longer", True)]
def val(v, u): return f"{v:.1f}{u}" if u == "%" else f"{v:.1f}"
def countries(y, xl, xr, s=30):
    fw = s * 1.3
    if fl: o.append(flag("us", xl, y - fw * .62, fw, key="u")); o.append(flag("gb", xr - fw, y - fw * .62, fw, key="g"))
    T(xl + (fw + 12 if fl else 0), y, "United States", FN, s, US if lum(US) < 200 else ink)
    T(xr - (fw + 12 if fl else 0), y, "United Kingdom", FN, s, UK if lum(UK) < 200 else ink, "end")
if form == "axis" and g("official"):
    # same central-axis chart, statistical-release finish: rules, plain labels, no in-chart sentences, no reference lines
    AX = W / 2; nsz = g("cname", 30); hy = y0 + 30
    if g("sides"):
        fw = 46
        for nm, code, c, cx in (("United States", "us", US, (left + AX) / 2), ("United Kingdom", "gb", UK, (AX + right) / 2)):
            wd = fw + 14 + tw(nm, FN, nsz); x0 = cx - wd / 2
            o.append(flag(code, x0, hy - fw * .62, fw, key="h" + code)); T(x0 + fw + 14, hy, nm, FN, nsz, c)
        R(left, hy + 20, AX - left - 10, 6, US); R(AX + 10, hy + 20, right - AX - 10, 6, UK)
    else:
        T(left, y0 + 24, "United States", FN, nsz, ink); T(right, y0 + 24, "United Kingdom", FN, nsz, ink, "end")
        R(left, y0 + 36, 70, 6, US); R(right - 70, y0 + 36, 70, 6, UK)
    OR = [(("Who pays for healthcare", "Share of GDP, 2023 · private = insurance and out of pocket", {k: WHO23[k]["tot"] for k in WHO23}, "%", "split") if g("split") else ("Total health spending", "Public and private, share of GDP, 2024", SPEND, "%", None)),
          ("Life expectancy at birth", "Years, 2023 · higher is better", LIFE, "", "high"),
          ("Avoidable deaths", "Per 100,000 people · US 2022, UK 2021 · lower is better", AVOID, "", "low")]
    y0 += 70; vs = g("val_size", 38); half = cw / 2 - tw("17.2%", FN, vs) - 22; pitch = (y1 - y0) / len(OR); BH = g("bh", min(104, pitch - 110))
    for i, (hd, sb, D, u, better) in enumerate(OR):
        y = y0 + i * pitch + 8
        T(AX, y + 30, hd, FN, 30, ink, "middle"); T(AX, y + 60, sb, FB, fit(sb, FB, 21, cw), muted, "middle")
        by = y + 60 + (pitch - 60 - BH) / 2; top = max(D["US"], D["UK"]); uw, kw = half * D["US"] / top, half * D["UK"] / top
        fmt = lambda v: f"{v:.1f}{u}" if isinstance(v, float) else f"{v:,}"
        if better == "split":
            gu, gk = half * WHO23["US"]["gov"] / top, half * WHO23["UK"]["gov"] / top
            R(AX - gu, by, gu, BH, US, rad); R(AX - uw, by, uw - gu, BH, USL, rad); R(AX, by, gk, BH, UK, rad); R(AX + gk, by, kw - gk, BH, UKL, rad)
            L(AX, by - 12, AX, by + BH + 12, ink, 3)
            T(AX - gu / 2, by + BH / 2 - 4, "Government", FB, 21, "#FFFFFF", "middle"); T(AX - gu / 2, by + BH / 2 + 24, fmt(WHO23["US"]["gov"]), FN, 24, "#FFFFFF", "middle")
            T(AX - gu - (uw - gu) / 2, by + BH / 2 - 4, "Private", FB, 21, ink, "middle"); T(AX - gu - (uw - gu) / 2, by + BH / 2 + 24, fmt(WHO23["US"]["priv"]), FN, 24, ink, "middle")
            T(AX + gk / 2, by + BH / 2 - 4, "Government", FB, 21, "#FFFFFF", "middle"); T(AX + gk / 2, by + BH / 2 + 24, fmt(WHO23["UK"]["gov"]), FN, 24, "#FFFFFF", "middle")
            px_ = AX + gk + (kw - gk) / 2; L(px_, by - 4, px_, by - 18, ink, 1.5)
            T(px_ + 8, by - 26, f"Private {fmt(WHO23['UK']['priv'])}", FB, 21, ink, "middle")
            T(AX - uw - 14, by + BH / 2 + vs * .36, fmt(D["US"]), FN, vs, ink, "end"); T(AX + kw + 14, by + BH / 2 + vs * .36, fmt(D["UK"]), FN, vs, ink)
            continue
        win = None if not better else (max if better == "high" else min)(("US", "UK"), key=lambda k: D[k])
        cu = USL if win == "UK" and not g("sides") else US; ck = UKL if win == "US" and not g("sides") else UK
        R(AX - uw, by, uw, BH, cu, rad); R(AX, by, kw, BH, ck, rad); L(AX, by - 12, AX, by + BH + 12, ink, 3)
        T(AX - 14, by + BH / 2 + 10, "US", FN, 27, on(cu), "end"); T(AX + 14, by + BH / 2 + 10, "UK", FN, 27, on(ck))
        T(AX - uw - 14, by + BH / 2 + vs * .36, fmt(D["US"]), FN, vs, ink, "end"); T(AX + kw + 14, by + BH / 2 + vs * .36, fmt(D["UK"]), FN, vs, ink)
elif form == "axis":
    AX = W / 2; countries(y0 + 26, left, right); y0 += 70
    vs = g("val_size", 46); half = cw / 2 - tw("17.2%", FN, vs) - 26; pitch = (y1 - y0) / 2; BH = g("bh", 140)
    for i, (hd, sb, D, u, dp, verd, hib) in enumerate(ROWS):
        y = y0 + i * pitch + (pitch - (96 + BH + 100)) / 2
        T(AX, y + 34, hd, FN, 36, ink, "middle"); T(AX, y + 66, sb, FB, 22, muted, "middle", True)
        by = y + 92; top = max(D["US"], D["UK"]); uw, kw = half * D["US"] / top, half * D["UK"] / top
        cu = USL if hib and D["US"] < D["UK"] else US; ck = UKL if hib and D["UK"] < D["US"] else UK
        R(AX - uw, by, uw, BH, cu, rad); R(AX, by, kw, BH, ck, rad)
        if g("avg", True) and i == 0:
            aw = half * D["OECD"] / top
            for x in (AX - aw, AX + aw): L(x, by - 12, x, by + BH + 12, ink, 2.5, "3 6")
        L(AX, by - 14, AX, by + BH + 14, ink, 4)
        T(AX - 16, by + BH / 2 + 11, "US", FN, 30, on(cu), "end"); T(AX + 16, by + BH / 2 + 11, "UK", FN, 30, on(ck))
        T(AX - uw - 14, by + BH / 2 + vs * .36, val(D["US"], u), FN, vs, ink, "end"); T(AX + kw + 14, by + BH / 2 + vs * .36, val(D["UK"], u), FN, vs, ink)
        T(AX, by + BH + 52, verd, FN, fit(verd, FN, 27, cw), ink, "middle")
        if g("avg", True) and i == 0: T(AX, by + BH + 88, f"Dotted lines: the OECD average, {SPEND['OECD']}% of GDP", FB, 20, muted, "middle", True)
elif form == "paired":
    countries(y0 + 26, left, right, 28); y0 += 76; gap = 60; pw = (cw - gap) / 2; vs = g("val_size", 44)
    for i, (hd, sb, D, u, dp, verd, hib) in enumerate(ROWS):
        px = left + i * (pw + gap); T(px, y0 + 30, hd, FN, fit(hd, FN, 30, pw), ink); T(px, y0 + 58, sb.split(" · ")[0] + (f" · dotted line = OECD average {SPEND['OECD']}%" if i == 0 and g("avg", True) else ""), FB, fit(sb.split(" · ")[0] + " · dotted line = OECD average 9.3%", FB, 19, pw, True), muted, it=True)
        base = y1 - 60; topy = y0 + 150; top = max(D["US"], D["UK"]); bw = pw * .34
        L(px, base, px + pw, base, ink, 3)
        for j, k in enumerate(("US", "UK")):
            h = (base - topy) * D[k] / top; bx = px + pw * (.12 + j * .46); c = (US if k == "US" else UK)
            if hib and D[k] < max(D["US"], D["UK"]): c = USL if k == "US" else UKL
            R(bx, base - h, bw, h, c, rad); T(bx + bw / 2, base - h - 14, val(D[k], u), FN, vs, ink, "middle"); T(bx + bw / 2, base + 34, k, FN, 26, ink, "middle")
        if g("avg", True) and i == 0:
            ay = base - (base - topy) * D["OECD"] / top; L(px, ay, px + pw, ay, ink, 2.5, "3 6")
        T(px, base + 76, verd.replace("The US spends", "US spends"), FN, fit(verd.replace("The US spends", "US spends"), FN, 21, pw), ink)
elif form == "dots":
    countries(y0 + 26, left, right, 28); y0 += 70; pitch = (y1 - y0) / 2
    for i, (hd, sb, D, u, dp, verd, hib) in enumerate(ROWS):
        y = y0 + i * pitch; T(left, y + 34, hd, FN, 32, ink); T(left, y + 64, sb, FB, 21, muted, it=True)
        lo, hi = (0, 20) if u == "%" else (70, 85); ly = y + pitch * .52; sx = lambda v: left + 20 + (cw - 40) * (v - lo) / (hi - lo)
        L(left, ly, right, ly, grid, 3)
        for t in (range(0, 21, 5) if u == "%" else range(70, 86, 5)):
            L(sx(t), ly - 8, sx(t), ly + 8, muted, 2); T(sx(t), ly + 34, f"{t}{'%' if u == '%' else ''}", FB, 19, muted, "middle")
        L(sx(D["US"]), ly, sx(D["UK"]), ly, ink, 5); ax = sx(D["OECD"]); L(ax, ly - 30, ax, ly + 14, muted, 2.5, "3 5"); T(ax, ly - 38, "OECD avg", FB, 17, muted, "middle", True)
        for k, c in (("US", US), ("UK", UK)):
            C(sx(D[k]), ly, 17, c, bg); T(sx(D[k]), ly - (54 if k == ("UK" if u == "%" else "US") else -66), f"{k} {val(D[k], u)}", FN, 32, c if lum(c) < 200 else ink, "middle")
        T(left, y + pitch - 30, verd, FN, fit(verd, FN, 25, cw), ink)
    if u != "%": pass
    T(left, y1 + 4, "Life expectancy scale starts at 70 years", FB, 16, muted, it=True)
elif form == "big":
    countries(y0 + 26, left, right, 28); y0 += 64; pitch = (y1 - y0) / 2; mid = W / 2
    for i, (hd, sb, D, u, dp, verd, hib) in enumerate(ROWS):
        y = y0 + i * pitch; T(mid, y + 34, hd, FN, 30, ink, "middle"); T(mid, y + 62, sb, FB, 20, muted, "middle", True)
        ns = min(g("num_size", 120), (pitch - 150) / 1.25)
        for k, c, xx, an in (("US", US, left, "start"), ("UK", UK, right, "end")):
            cc = c if not (hib and D[k] < max(D["US"], D["UK"])) else (USL if k == "US" else UKL)
            T(xx, y + 76 + ns * .82, val(D[k], u), FT, ns, c, an)
            bw = (cw / 2 - 30) * D[k] / max(D["US"], D["UK"]); bx = xx if an == "start" else xx - bw; R(bx, y + 96 + ns * .82, bw, 20, cc, rad)
        T(mid, y + 150 + ns * .82, verd, FN, fit(verd, FN, 25, cw), ink, "middle")
elif form == "scatter":
    px0, px1 = left + 70, right - 30; py0, py1 = y0 + 30, y1 - 70
    xs = lambda v: px0 + (px1 - px0) * v / 20; ys = lambda v: py1 - (py1 - py0) * (v - 76) / (84 - 76)
    for t in range(0, 21, 5): L(xs(t), py0, xs(t), py1, grid, 1.5, "2 7"); T(xs(t), py1 + 32, f"{t}%", FB, 19, muted, "middle")
    for t in range(76, 85, 2): L(px0, ys(t), px1, ys(t), grid, 1.5, "2 7"); T(px0 - 12, ys(t) + 7, str(t), FB, 19, muted, "end")
    L(px0, py1, px1, py1, ink, 3); L(px0, py0, px0, py1, ink, 2)
    T((px0 + px1) / 2, py1 + 66, "Health spending, share of GDP, 2024 →", FB, 21, muted, "middle", True)
    o.append(f'<text x="{left - 4:.1f}" y="{(py0+py1)/2:.1f}" transform="rotate(-90 {left - 4:.1f} {(py0+py1)/2:.1f})" font-family="{FB[0]}" font-weight="{FB[1]}" font-size="21" fill="{muted}" text-anchor="middle" font-style="italic">Life expectancy at birth, 2023 (years) →</text>')
    L(xs(SPEND["UK"]), ys(LIFE["UK"]), xs(SPEND["US"]), ys(LIFE["US"]), muted, 2.5, "4 6")
    for k, c, D in (("OECD average", "#A3978A", None), ("UK", UK, None), ("US", US, None)):
        kk = "OECD" if k.startswith("OECD") else k; x, y = xs(SPEND[kk]), ys(LIFE[kk]); C(x, y, 22 if kk != "OECD" else 14, c, bg)
        lab = f"{k}: {SPEND[kk]}% · {LIFE[kk]} yrs"; s = 27 if kk != "OECD" else 21
        an = "start" if kk == "UK" else "end"; dx = 32 if kk == "UK" else -28; dy = {"UK": -30, "US": 54, "OECD": -26}[kk]
        T(x + dx, y + dy, lab, FN if kk != "OECD" else FB, s, c if lum(c) < 200 else ink, an)
    T(xs(SPEND["US"]) - 20, ys(LIFE["US"]) + 96, "More spending, shorter lives", FN, 24, ink, "end")
elif form == "official":
    # clean statistical-release look: small multiples of horizontal bars, OECD average as its own grey bar, no in-chart sentences
    side = g("side", False); names = [("United States", "US"), ("United Kingdom", "UK"), ("OECD average", "OECD")]
    cols = {"US": US, "UK": UK, "OECD": g("avgcol", "#A3978A")}
    P = [("Health spending", "Share of GDP, 2024", SPEND, "%"), ("Life expectancy at birth", "Years, 2023", LIFE, "")]
    ns_, vs_ = g("name_size", 25), g("val_size", 28)
    lw = max(tw(n, FB, ns_) for n, _ in names) + 22
    panels = [(left, y0, cw, (y1 - y0 - 50) / 2), (left, y0 + (y1 - y0 + 50) / 2, cw, (y1 - y0 - 50) / 2)]
    if side: pw = (cw - 64) / 2; panels = [(left, y0, pw, y1 - y0), (left + pw + 64, y0, pw, y1 - y0)]
    for (px, py, pw, ph), (hd, unit, D, u) in zip(panels, P):
        T(px, py + 30, hd, FN, g("panel_size", 30), ink); T(px, py + 62, unit, FB, 21, muted, it=it)
        L(px, py + 84, px + pw, py + 84, ink, 1.5)
        top = max(D.values()); bx = px + (0 if side else lw); bwmax = pw - (0 if side else lw) - tw("17.2%", FN, vs_) - 18
        rows_h = ph - 110; rp = rows_h / 3; bh = min(g("bh", 46), rp * (.42 if side else .55))
        for j, (nm, k) in enumerate(names):
            ry = py + 104 + j * rp
            if side:
                T(px, ry + ns_ * .9, nm, FB if k == "OECD" else FN, ns_, muted if k == "OECD" else ink); by = ry + ns_ * 1.35
            else:
                by = ry + (rp - bh) / 2 - 6; T(px, by + bh / 2 + ns_ * .35, nm, FB if k == "OECD" else FN, ns_, muted if k == "OECD" else ink)
            w = bwmax * D[k] / top; R(bx, by, w, bh, cols[k], rad)
            T(bx + w + 12, by + bh / 2 + vs_ * .36, f"{D[k]:.1f}{u}", FN if k != "OECD" else FB, vs_, ink if k != "OECD" else muted)
        if not side: L(bx, py + 96, bx, py + 104 + 3 * rp - 18, ink, 2)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>"
open(OUT, "w").write(svg)
