#!/usr/bin/env python3
"""Parametric builder for the 12 Dec 2026 Premier trend post (the Fed is raising rates again), used for the A-F looks and the
R-Z / J-M drafts. usage: draft.py SPEC.json OUT.svg   (numbers come from post.json; every derived figure is computed here)"""
import sys, json, math, subprocess, html
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer, te_logo
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
import datetime as dt
P = json.load(open("/tmp/work/post.json"))
def TT(d):
    d = dt.date.fromisoformat(d); return d.year + (d.timetuple().tm_yday - 1) / (366 if d.year % 4 == 0 else 365)
SER = [(TT(d), lo, hi, d) for d, lo, hi in P["series_upper"]]; TEND = TT(P["end"])
CHG = [(b[0], b[2] - a[2], b[3]) for a, b in zip(SER, SER[1:])]
assert len([c for c in CHG if c[2] >= "2024" and c[1] < 0]) == 6 and len([c for c in CHG if c[2] >= "2026"]) == 2 and SER[-1][2] == 4.25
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
title = S.get("title", ["The Fed is raising", "interest rates again"]); full = S.get("title_mode") == "full"
sub = S.get("sub", "US Federal Reserve's target range for its key interest rate · January 2020 to December 2026")
take = S.get("takeaway", "Two rises in 2026 followed six cuts in 2024 and 2025"); take_pos = S.get("take_pos", "under")
src = S.get("source", "Source: Federal Reserve · federal funds target range, latest decision 9 December 2026")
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
            y += ts * 0.16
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
rng = lambda lo, hi: (f"{lo:.2f}" if lo else "0") + "–" + f"{hi:.2f}%"
if form == "step":
    ax = 56; px0 = x0 + ax; px1 = x1 - 8; py0 = y0 + 30; py1 = y1 - 44; VM = 6.0; sc = (py1 - py0) / 620
    X = lambda t: px0 + (px1 - px0) * (t - 2020) / (TEND - 2020); Y = lambda v: py1 - (py1 - py0) * v / VM
    def steps(seg, tend):
        p = []
        for i, (t, lo, hi, _) in enumerate(seg):
            tn = seg[i + 1][0] if i + 1 < len(seg) else tend; p += [(X(t), Y(hi)), (X(tn), Y(hi))]
        return p
    cut = next(i for i, s in enumerate(SER) if s[3] == "2026-09-17"); ph = steps(SER[:cut], SER[cut][0]); pr = steps(SER[cut:], TEND)
    PG([(ph[0][0], py1)] + ph + [(ph[-1][0], py1)], CKL); PG([(pr[0][0], py1)] + pr + [(pr[-1][0], py1)], CLL)
    for v in (0, 2, 4, 6):
        if v: L(px0, Y(v), px1, Y(v), grid, 1.5, "2 8")
        T(px0 - 12, Y(v) + 7, f"{v}%", FN, 20, muted, "end")
    R(px0, py1 - 2, px1 - px0, 4, ink); PL(ph + [pr[0]], CK, 6); PL(pr, CL, 6); C(pr[-1][0], pr[-1][1], 9, CL)
    for yr in range(2020, 2027): tx = X(yr); R(tx - 1, py1 + 2, 2, 9, muted); T(tx, py1 + 34, str(yr), FN, 20, muted, "start" if yr == 2020 else "middle")
    k = min(1.0, max(0.72, sc)); BZ, SZ = 38 * k, 21 * k
    fx = (X(2020.17) + X(2022.21)) / 2; T(fx, Y(0.25) - 70 * k, "0–0.25%", FN, BZ, CKD, "middle"); T(fx, Y(0.25) - 40 * k, "Mar 2020 to Mar 2022", FN, SZ, ink, "middle")
    pxm = (X(2023.57) + X(2024.72)) / 2; T(pxm, Y(5.5) - 44 * k, "5.25–5.50%", FN, BZ, CKD, "middle"); T(pxm, Y(5.5) - 16 * k, "the peak, July 2023", FN, SZ, ink, "middle")
    T(X(2025.9), Y(3.75) + 48 * k, "3.50–3.75%", FN, BZ * 0.85, CKD, "middle"); T(X(2025.9), Y(3.75) + 74 * k, "after six cuts", FN, SZ, ink, "middle")
    aw = px1 - X(2024.99) - 12; nz = min(46 * k, fit("4.00–4.25%", FN, 46 * k, aw)); sz2 = min(SZ, fit("September and December", FN, SZ, aw)); yb = Y(4.5) - 16
    T(px1, yb - sz2 * 2.5 - 8, "4.00–4.25%", FN, nz, CLD, "end"); T(px1, yb - sz2 * 1.25, "now, after rises in", FN, sz2, ink, "end"); T(px1, yb, "September and December", FN, sz2, ink, "end")
elif form == "change":
    ax = 70; px0 = x0 + ax; px1 = x1 - 10; py0 = y0 + 40; py1 = y1 - 40; VMX, VMN = 1.0, -1.0
    X = lambda t: px0 + (px1 - px0) * (t - 2020) / (TEND - 2020); Y = lambda v: py0 + (py1 - py0) * (VMX - v) / (VMX - VMN); y0l = Y(0)
    for v in (-1.0, -0.5, 0.5, 1.0): L(px0, Y(v), px1, Y(v), grid, 1.5, "2 8"); T(px0 - 12, Y(v) + 7, ("+" if v > 0 else "−") + f"{abs(v):.2f}", FN, 19, muted, "end")
    bw = max(8, (px1 - px0) / 70)
    for t, d, ds in CHG:
        col = CL if ds >= "2026" else (CK if d < 0 else mix(CK, bg, 0.45)); bx = X(t) - bw / 2
        R(bx, min(Y(d), y0l), bw, abs(Y(d) - y0l), col)
    R(px0, y0l - 1.5, px1 - px0, 3, ink)
    for yr in range(2020, 2027): T(X(yr + 0.5) if yr < 2026 else X(2026.45), py1 + 34, str(yr), FN, 20, muted, "middle")
    T(px0 + 6, Y(1.0) - 14, "Each bar is one change to the Fed's rate, in percentage points", FN, fit("Each bar is one change to the Fed's rate, in percentage points", FN, 22, px1 - px0), ink)
    T(X(2022.6), Y(0.75) - 14, "+0.75 four times", FN, 24, CKD, "middle"); T(X(2022.6), Y(0.75) - 42, "2022-23: eleven rises", FN, 20, ink, "middle")
    T(X(2020.25) + 14, Y(-1.0) + 8, "−1.00, March 2020", FN, 22, CKD)
    T(X(2025.1), Y(-0.5) + 40, "six cuts, 2024-25", FN, 22, CKD, "middle")
    T(px1, Y(0.25) - 60, "+0.25 twice", FN, 34, CLD, "end"); T(px1, Y(0.25) - 34, "Sep and Dec 2026", FN, 21, ink, "end")
elif form == "moments":
    rows = [("January 2020", 1.50, 1.75, False), ("Mar 2020 to Mar 2022", 0.0, 0.25, False), ("Peak, July 2023", 5.25, 5.50, False), ("December 2025", 3.50, 3.75, False), ("Now, December 2026", 4.00, 4.25, True)]
    lw = 250; bx = x0 + lw; mw = x1 - bx - 150; py0 = y0 + 30; pitch = (y1 - py0) / len(rows); bh = pitch * 0.5
    for i, (nm, lo, hi, fin) in enumerate(rows):
        by = py0 + i * pitch + (pitch - bh) / 2; w = max(4, mw * hi / 5.5)
        T(x0, by + bh / 2 + 8, nm, FN, fit(nm, FN, 24, lw - 14), ink); R(bx, by, w, bh, CL if fin else CKL)
        T(bx + w + 12, by + bh / 2 + 11, rng(lo, hi), FN, 32 if fin else 28, CLD if fin else CKD)
    T(x0, y0 + 6, "The Fed's target range at five moments (bar = top of the range)", FN, fit("The Fed's target range at five moments (bar = top of the range)", FN, 22, CWd), muted)
elif form == "dots":
    ax = 56; px0 = x0 + ax; px1 = x1 - 14; py0 = y0 + 30; py1 = y1 - 44; VM = 6.0
    X = lambda t: px0 + (px1 - px0) * (t - 2020) / (TEND - 2020); Y = lambda v: py1 - (py1 - py0) * v / VM
    for v in (0, 2, 4, 6):
        if v: L(px0, Y(v), px1, Y(v), grid, 1.5, "2 8")
        T(px0 - 12, Y(v) + 7, f"{v}%", FN, 20, muted, "end")
    p = []
    for i, (t, lo, hi, _) in enumerate(SER):
        tn = SER[i + 1][0] if i + 1 < len(SER) else TEND; p += [(X(t), Y(hi)), (X(tn), Y(hi))]
    PL(p, mix(ink, bg, 0.7), 2.5); R(px0, py1 - 2, px1 - px0, 4, ink)
    for (t, d, ds), (_, lo, hi, _) in zip(CHG, SER[1:]):
        col = CL if ds >= "2026" else (CK if d < 0 else mix(CK, bg, 0.0)); r = 7 + 9 * abs(d)
        C(X(t), Y(hi), r, bg if d > 0 else col, col, 3.5 if ds < "2026" else 5)
    for yr in range(2020, 2027): tx = X(yr); R(tx - 1, py1 + 2, 2, 9, muted); T(tx, py1 + 34, str(yr), FN, 20, muted, "start" if yr == 2020 else "middle")
    T(px0 + 4, Y(6) - 16, "Each circle is one Fed decision, at the new top of its range. Bigger circle, bigger move", FN, fit("Each circle is one Fed decision, at the new top of its range. Bigger circle, bigger move", FN, 21, px1 - px0 - 8), muted)
    T(px0 + 30, Y(3.6), "Open circles: rises", FN, 21, CKD); T(px0 + 30, Y(3.6) + 28, "Filled circles: cuts", FN, 21, CKD)
    T(px1, Y(3.75) + 70, "4.00–4.25%", FN, 44, CLD, "end"); T(px1, Y(3.75) + 98, "rises in Sep and Dec 2026", FN, 21, ink, "end")
    T((X(2023.57) + X(2024.72)) / 2, Y(5.5) - 24, "5.25–5.50% peak", FN, 26, CKD, "middle")
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>")
