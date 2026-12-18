"""A-F looks, R-Z experiments and J-M remixes for the 18 Dec 2026 Ranked flags post. python3 draft.py [letters]"""
import sys, os, json, subprocess
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts")
import te_footer, te_logo, te_headbar, te_palette as P
from te_flags import flag, tw as _tw, font
from PIL import ImageFont
import html
OUT = "/tmp/w"; os.makedirs(OUT, exist_ok=True)
NM = {"Slovak Republic": "Slovakia", "Korea": "South Korea"}
R = [dict(v=r[0], n=NM.get(r[1], r[1]), c=r[2], m=r[3], w=r[4], xm=r[5], xw=r[6]) for r in json.load(open(H0 + "/rows.json")) if r[7]]
k = 0
for i, r in enumerate(R):
    if not i or r["v"] != R[i - 1]["v"]: k = i + 1
    r["rk"] = k; r["uk"] = r["c"] == "gb"; r["ex"] = (r["xm"] + r["xw"]) / 2; r["raw"] = (r["m"] + r["w"]) / 2
SHORT = {"United Kingdom": "UK", "United States": "US", "South Korea": "S. Korea"}
KITS = [json.loads(l) for l in open("/tmp/kits.json") if l.startswith("{")]
def hx(c): return [int(c[i:i + 2], 16) for i in (1, 3, 5)]
def mix(a, b, t): a, b = hx(a), hx(b); return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(a, b))
FAM = {P.FAMILIES[f][1]: P.FAMILIES[f] for f in P.FAMILIES}
for f in P.FAMILIES:
    for c in P.FAMILIES[f]: FAM.setdefault(c, P.FAMILIES[f])
TL = "Who gets the longest retirement?"; SS = "Average years of life after leaving work, 30 largest OECD countries, 2024"
SRC = "Source: OECD Pensions at a Glance 2025 (estimates) · average of men's and women's figures"
class C:
    def __init__(s, q):
        s.q = q; s.o = []; s.W, s.H, s.B = q["W"], q["H"], q["B"]; s.bg, s.ink, s.mu = q["bg"], q["ink"], q["muted"]; s.bf = q["bf"]; s.L, s.Rr = s.B, s.W - s.B
        s.hi = q["hi"]; s.fam = FAM.get(q["lo"], (mix(q["lo"], "#FFFFFF", .6), q["lo"], q["lo"]))
    def w(s, t, z, wt=500): return _tw(t, z, wt) if s.bf == "Inter" else font(wt, 100, s.bf).getlength(t) * z / 100
    def t(s, x, y, t, z, fill=None, wt=500, a="start", f=None, it=False):
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f or s.bf}" font-size="{z:.1f}" font-weight="{wt}" fill="{fill or s.ink}" text-anchor="{a}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{html.escape(t, quote=False)}</text>')
    def r(s, x, y, w, h, c, rx=0): s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" rx="{rx}"/>')
    def l(s, x1, y1, x2, y2, c, w=1.5, d=None): s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
    def ci(s, x, y, r, c, st=None): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"' + (f' stroke="{st}" stroke-width="2"' if st else "") + "/>")
    def fl(s, c, x, y, w, h=None): s.o.append(flag(c, x, y, w, h))
    def col(s, r):
        if r["uk"]: return s.hi
        u = (r["v"] - R[-1]["v"]) / (R[0]["v"] - R[-1]["v"]); a, b, c = s.fam; return mix(a, b, u * 2) if u < .5 else mix(b, c, u * 2 - 1)
    def title(s, y, tl):
        q = s.q; fam, wt = q["tf"]; x = s.L; cen = q.get("centre"); bar = q.get("bar"); mw = s.Rr - s.L
        if bar:
            sp = te_headbar.spec(bar, s.W)
            if sp["kind"] == "top":
                s.o.append(te_headbar.svg(bar, s.W / 2 - 48 if cen else x, y, None, s.W, s.ink)); y += sp["t"] + sp["gap"]
            else: x += sp["t"] + sp["gap"]; mw = s.Rr - x
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={200 if wt > 400 else 80}"], capture_output=True, text=True).stdout
        f = ImageFont.truetype(p, 100); z = min(q.get("ts", 92), min(mw * 100 / f.getlength(a) for a in tl) * .985); lh = z * 1.12; y0 = y
        for i, a in enumerate(tl): s.t(s.W / 2 if cen else x, y + z * .78 + i * lh, a, z, wt=wt, f=fam, a="middle" if cen else "start")
        yb = y + z * .78 + (len(tl) - 1) * lh + z * .22
        if bar and bar.startswith("left"): s.o.append(te_headbar.svg(bar, s.L, y0 + z * .05, yb - z * .1, s.W, s.ink))
        sub = q.get("sub", SS); zz = min(q.get("ss", 25), mw / s.w(sub, 1, 400) * .99); s.t(s.W / 2 if cen else x, yb + zz * 1.15, sub, zz, s.mu, 400, a="middle" if cen else "start"); return yb + zz * 1.5
    def foot(s):
        q = s.q; lg = q.get("logo", "full"); bt = s.H - q.get("fb", s.B * .72); src = q.get("src", SRC)
        if lg == "full" and not q.get("logotop"):
            v, top = te_footer.footer(q.get("footer", "divider"), s.L, s.Rr, bt, src, ink=s.ink, muted=s.mu, font=s.bf, bleed_right=s.W); s.o.append(v); return top
        z = 15; av = s.Rr - s.L - (110 if lg == "text" else 0); z = min(z, av / s.w(src, 1, 400) * .98); s.t(s.L, bt - 8, src, z, s.mu, 400)
        if lg == "text": s.o.append(te_logo.logo(s.Rr, bt - 46, 46, mark=False)); return bt - 54
        return bt - 34
def val(r): return f'{r["v"]:.1f}'
def hbars(s, x0, y0, x1, y1, rows=None, vmax=None, frac=.72, fs=None, mode="bar"):
    rows = rows or R; vmax = vmax or R[0]["v"]; rh = (y1 - y0) / len(rows); fs = fs or min(21, rh * .66); fw = min(34, rh * .98); bh = rh * frac
    X = x0 + fs * 1.6 + fw + 22 + max(s.w(r["n"], fs, 700 if r["uk"] else 500) for r in rows) + 14; XM = x1 - s.w("24.3", fs, 700) - 10
    for i, r in enumerate(rows):
        cy = y0 + (i + .5) * rh; s.t(x0 + fs * 1.35, cy + fs * .35, str(r["rk"]), fs * .92, s.mu, 600, "end"); s.fl(r["c"], x0 + fs * 1.6 + 6, cy - fw * .375, fw); s.t(x0 + fs * 1.6 + fw + 18, cy + fs * .35, r["n"], fs, wt=700 if r["uk"] else 500)
        wd = (XM - X) * r["v"] / vmax
        if mode == "lolli": s.l(X, cy, X + wd, cy, s.col(r), 3); s.ci(X + wd, cy, rh * .3, s.col(r)); wd += rh * .3
        else: s.r(X, cy - bh / 2, wd, bh, s.col(r), min(s.q.get("radius", 0), bh / 3))
        s.t(X + wd + 8, cy + fs * .36, val(r), fs, s.hi if r["uk"] else None, 700)
def f_hbars(s, y0, y1): hbars(s, s.L, y0, s.Rr, y1, frac=s.q.get("frac", .72))
def f_lolli(s, y0, y1): hbars(s, s.L, y0, s.Rr, y1, mode="lolli")
def f_two(s, y0, y1):
    g = 44; m = (s.L + s.Rr) / 2; hbars(s, s.L, y0, m - g / 2, y1, R[:15], frac=s.q.get("frac", .6), fs=s.q.get("fs", 19)); hbars(s, m + g / 2, y0, s.Rr, y1, R[15:], frac=s.q.get("frac", .6), fs=s.q.get("fs", 19)); s.l(m, y0 + 8, m, y1 - 8, s.q["grid"], 1.5)
def f_cols(s, y0, y1):
    n = 30; cw = (s.Rr - s.L) / n; fh = cw * .66; nb = y1 - 8; base = nb - 96 - fh; top = y0 + 30
    for i, r in enumerate(R):
        x = s.L + i * cw; h = (base - top) * r["v"] / R[0]["v"]; s.r(x + cw * .12, base - h, cw * .76, h, s.col(r)); s.t(x + cw / 2, base - h - 7, val(r), 12.2, s.hi if r["uk"] else None, 700, "middle")
        s.fl(r["c"], x + cw * .08, base + 6, cw * .84); nm = r["n"]; z = 15; xx, yy = x + cw / 2 + 5, base + fh + 16
        s.o.append(f'<text transform="translate({xx:.1f},{yy:.1f}) rotate(-90)" font-family="{s.bf}" font-size="{z if s.w(nm, z, 700) < 92 else z * 92 / s.w(nm, z, 700):.1f}" font-weight="{700 if r["uk"] else 500}" fill="{s.ink}" text-anchor="end">{nm}</text>')
    s.l(s.L, base, s.Rr, base, s.ink, 2)
def f_ages(s, y0, y1):
    fs = 18.5; a0, a1 = 60, 90; rh = (y1 - y0 - 58) / 30; X = s.L + 34 + 190; XM = s.Rr; sx = lambda a: X + (a - a0) / (a1 - a0) * (XM - X); yt = y0 + 58
    s.t(sx(60), y0 + 18, "Left side of the bar: average age leaving work", 17, s.mu, 600); s.t(XM, y0 + 18, "Right side: expected age at death", 17, s.mu, 600, "end")
    for a in range(60, 91, 5): s.l(sx(a), yt - 6, sx(a), y1, s.q["grid"], 1.2); s.t(sx(a), yt - 13, str(a), 16, s.mu, 600, "middle" if a < 90 else "end")
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; s.fl(r["c"], s.L, cy - 12, 32, 24 if rh > 26 else rh * .85); s.t(s.L + 42, cy + 6.5, r["n"], fs, wt=700 if r["uk"] else 500); xa, xb = sx(r["ex"]), sx(r["ex"] + r["raw"]); s.r(xa, cy - rh * .38, xb - xa, rh * .76, s.col(r)); c = s.col(r); lum = sum(hx(c)) / 3
        s.t((xa + xb) / 2, cy + 6.5, val(r) + " years", 17.5, "#FFFFFF" if lum < 138 else s.ink, 700, "middle"); s.t(xa - 7, cy + 5.5, f'{r["ex"]:.0f}', 15, s.mu, 500, "end"); s.t(xb + 7, cy + 5.5, f'{r["ex"] + r["raw"]:.0f}', 15, s.mu, 500)
def f_hist(s, y0, y1):
    bins = {}
    for r in R: bins.setdefault(int(r["v"]), []).append(r)
    ks = list(range(16, 25)); cw = (s.Rr - s.L) / len(ks); fw = cw * .84; base = y1 - 52; mx = max(map(len, bins.values())); ch = min((base - y0) / mx, fw * .62 + 26); fh = ch - 31
    for i, b in enumerate(ks):
        x = s.L + i * cw
        for j, r in enumerate(sorted(bins.get(b, []), key=lambda r: r["raw"])):
            y = base - (j + 1) * ch; s.fl(r["c"], x + (cw - fw) / 2, y + 2, fw, fh); n = SHORT.get(r["n"], r["n"]); lab = f"{n} {val(r)}"; z = min(15.5, (cw - 4) / s.w(lab, 1, 700)); s.t(x + cw / 2, y + fh + 20, lab, z, s.hi if r["uk"] else None, 700 if r["uk"] else 500, "middle")
            if r["uk"]: s.o.append(f'<rect x="{x + (cw - fw) / 2 - 2:.1f}" y="{y:.1f}" width="{fw + 4:.1f}" height="{fh + 4:.1f}" fill="none" stroke="{s.hi}" stroke-width="4"/>')
        s.t(x + cw / 2, base + 30, f"{b} years", 18, wt=700, a="middle")
    s.l(s.L, base + 3, s.Rr, base + 3, s.ink, 2)
def f_tiles(s, y0, y1):
    nc = 5; nr = 6; g = 10; cw = (s.Rr - s.L - g * (nc - 1)) / nc; ch = (y1 - y0 - g * (nr - 1)) / nr
    for i, r in enumerate(R):
        x = s.L + (i % nc) * (cw + g); y = y0 + (i // nc) * (ch + g); c = s.col(r); lum = sum(hx(c)) / 3; tc = "#FFFFFF" if lum < 138 else s.ink; s.r(x, y, cw, ch, c, s.q.get("radius", 0)); fw = min(56, ch * .42)
        s.fl(r["c"], x + 14, y + 14, fw); s.t(x + cw - 14, y + 14 + fw * .5, str(r["rk"]), 20, tc, 600, "end"); s.t(x + 14, y + ch - 42, val(r), min(44, ch * .3), tc, 700); z = min(19, (cw - 24) / s.w(r["n"], 1, 600)); s.t(x + 14, y + ch - 15, r["n"], z, tc, 600)
def f_dumb(s, y0, y1):
    a0, a1 = 14, 28; X = s.L + 34 + 195; XM = s.Rr - 62; sx = lambda a: X + (a - a0) / (a1 - a0) * (XM - X); yt = y0 + 66; rh = (y1 - yt) / 30; cm, cw = P.FAMILIES["blue"][1], P.FAMILIES["red"][1]
    s.ci(X + 8, y0 + 13, 8, cm); s.t(X + 24, y0 + 19, "Men", 19, wt=600); s.ci(X + 108, y0 + 13, 8, cw); s.t(X + 124, y0 + 19, "Women", 19, wt=600); s.t(s.Rr, y0 + 19, "Average", 19, wt=700, a="end")
    for a in range(14, 29, 2): s.l(sx(a), yt - 4, sx(a), y1, s.q["grid"], 1.2); s.t(sx(a), yt - 12, str(a), 15, s.mu, 600, "middle")
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh
        if r["uk"]: s.r(s.L - 8, cy - rh / 2, s.Rr - s.L + 16, rh, "#F5E3B5")
        s.fl(r["c"], s.L, cy - rh * .42, rh * 1.12, rh * .84); s.t(s.L + 42, cy + 6.5, r["n"], 18.5, wt=700 if r["uk"] else 500); s.l(sx(r["m"]), cy, sx(r["w"]), cy, "#D9CFBF", 6); s.ci(sx(r["m"]), cy, 7.5, cm); s.ci(sx(r["w"]), cy, 7.5, cw); s.t(sx(r["m"]) - 13, cy + 5, f'{r["m"]:.1f}', 14.5, s.mu, 500, "end"); s.t(sx(r["w"]) + 13, cy + 5, f'{r["w"]:.1f}', 14.5, s.mu, 500); s.t(s.Rr, cy + 6.5, val(r), 19, wt=700, a="end")
def f_line(s, y0, y1):
    a0, a1 = 16, 25; fw = 62; fh = 41; sx = lambda v: s.L + 34 + (v - a0) / (a1 - a0) * (s.Rr - s.L - 68); base = y1 - 46; rows = []; ch = fh + 26
    for r in sorted(R, key=lambda r: r["raw"]):
        x = sx(r["raw"]); n = SHORT.get(r["n"], r["n"]); hw = max(fw, s.w(n + " " + val(r), 13.5, 600)) / 2 + 4
        for lv in range(20):
            while len(rows) <= lv: rows.append([])
            if all(x - hw >= b or x + hw <= a for a, b in rows[lv]): break
        rows[lv].append((x - hw, x + hw)); r["lv"] = lv
    ch = min((base - y0 - 10) / len(rows), 96)
    for a in range(16, 26): s.l(sx(a), y0, sx(a), base, s.q["grid"], 1.2); s.t(sx(a), base + 30, str(a) + (" years" if a in (16,) else ""), 18, wt=700, a="middle")
    for r in R:
        x = sx(r["raw"]); y = base - 8 - (r["lv"] + 1) * ch + ch - 22 - fh; s.fl(r["c"], x - fw / 2, y, fw, fh); s.t(x, y + fh + 16, SHORT.get(r["n"], r["n"]) + " " + val(r), 13.5, s.hi if r["uk"] else None, 700 if r["uk"] else 600, "middle")
        if r["uk"]: s.o.append(f'<rect x="{x - fw / 2 - 2:.1f}" y="{y - 2:.1f}" width="{fw + 4}" height="{fh + 4}" fill="none" stroke="{s.hi}" stroke-width="4"/>')
    s.l(s.L, base, s.Rr, base, s.ink, 2)
def f_diff(s, y0, y1):
    uk = 21.4; rh = (y1 - y0 - 34) / 30; yt = y0 + 34; X = s.L + 34 + 200; mxp, mxn = 2.9, 4.9; XM = s.Rr - 60; X1 = X + 58; un = (XM - X1) / (mxp + mxn); x0 = X1 + mxn * un; s.t(x0 - 12, y0 + 16, "Shorter than the UK", 18, s.hi, 700, "end"); s.t(x0 + 12, y0 + 16, "Longer than the UK", 18, s.q["lo"], 700)
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; d = round(r["v"] - uk, 1); s.fl(r["c"], s.L, cy - rh * .42, rh * 1.12, rh * .84); s.t(s.L + 42, cy + 6.5, r["n"], 18.5, wt=700 if r["uk"] else 500)
        if r["uk"]: s.t(x0 + 12, cy + 6.5, "21.4 years", 18.5, wt=700); continue
        w = abs(d) * un; s.r(x0 if d > 0 else x0 - w, cy - rh * .36, w, rh * .72, s.q["lo"] if d > 0 else s.hi); s.t(x0 + w + 8 if d > 0 else x0 - w - 8, cy + 6.5, ("+" if d > 0 else "−") + f"{abs(d):.1f}", 18, wt=700, a="start" if d > 0 else "end")
    s.l(x0, yt, x0, y1, s.ink, 2)
def f_table(s, y0, y1):
    cols = [("Men", "m"), ("Women", "w"), ("Average", "v")]; yt = y0 + 40; rh = (y1 - yt) / 30; cx = [s.Rr - 400, s.Rr - 240, s.Rr - 70]; s.t(s.L, y0 + 22, "Rank", 18, s.mu, 600); s.t(s.L + 112, y0 + 22, "Country", 18, s.mu, 600)
    for (n, _), x in zip(cols, cx): s.t(x, y0 + 22, n, 18, s.mu if n != "Average" else s.ink, 700, "middle")
    s.l(s.L, yt - 5, s.Rr, yt - 5, s.ink, 2)
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh
        if i % 2 and not r["uk"]: s.r(s.L, cy - rh / 2, s.Rr - s.L, rh, mix(s.bg, "#D9CFBF", .28))
        if r["uk"]: s.r(s.L, cy - rh / 2, s.Rr - s.L, rh, P.FAMILIES["gold"][0])
        s.r(cx[2] - 60, cy - rh * .44, 130, rh * .88, s.col(r)); lum = sum(hx(s.col(r))) / 3; s.t(s.L + 30, cy + 6.5, str(r["rk"]), 18, s.mu, 600, "end"); s.fl(r["c"], s.L + 58, cy - rh * .4, rh * 1.06, rh * .8); s.t(s.L + 112, cy + 6.5, r["n"], 19, wt=700 if r["uk"] else 500)
        s.t(cx[0], cy + 6.5, f'{r["m"]:.1f}', 19, a="middle"); s.t(cx[1], cy + 6.5, f'{r["w"]:.1f}', 19, a="middle"); s.t(cx[2] + 5, cy + 6.5, val(r), 19, "#FFFFFF" if lum < 138 else s.ink, 700, "middle")
def f_butter(s, y0, y1):
    yt = y0 + 36; rh = (y1 - yt) / 30; mid = s.W / 2 + 6; hw = 122; mx = 27; un = (mid - hw - s.L - 48) / mx; cm, cw = P.FAMILIES["blue"][1], P.FAMILIES["red"][1]; s.t(mid - hw, y0 + 20, "Men", 22, cm, 700, "end"); s.t(mid + hw, y0 + 20, "Women", 22, cw, 700)
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; n = r["n"] + " " + val(r); z = 17; w = s.w(n, z, 700 if r["uk"] else 500) + 32
        if r["uk"]: s.r(mid - hw + 2, cy - rh / 2, 2 * hw - 4, rh, P.FAMILIES["gold"][0])
        s.fl(r["c"], mid - w / 2, cy - 9.5, 25, 19); s.t(mid - w / 2 + 32, cy + 6, n, z, wt=700 if r["uk"] else 500)
        a, b = r["m"] * un, r["w"] * un; s.r(mid - hw - a, cy - rh * .38, a, rh * .76, cm if r["uk"] or 1 else cm); s.r(mid + hw, cy - rh * .38, b, rh * .76, cw); s.t(mid - hw - a - 7, cy + 6, f'{r["m"]:.1f}', 17, wt=700, a="end"); s.t(mid + hw + b + 7, cy + 6, f'{r["w"]:.1f}', 17, wt=700)
def f_inside(s, y0, y1):
    rh = (y1 - y0) / 30; fs = min(19.5, rh * .62); XM = s.Rr - 62; X = s.L + 34; fw = rh * 1.1
    for i, r in enumerate(R):
        cy = y0 + (i + .5) * rh; c = s.col(r); tc = "#FFFFFF" if sum(hx(c)) / 3 < 138 else s.ink; wd = (XM - X) * r["v"] / R[0]["v"]; s.t(X - 10, cy + fs * .35, str(r["rk"]), fs * .9, s.mu, 600, "end"); s.r(X, cy - rh * .44, wd, rh * .88, c, s.q.get("radius", 0)); s.t(X + 14, cy + fs * .36, r["n"], fs, tc, 700 if r["uk"] else 600); s.fl(r["c"], X + wd - fw - 8, cy - rh * .34, rh * .9, rh * .68); s.t(X + wd + 8, cy + fs * .37, val(r), fs + 1, s.hi if r["uk"] else None, 700)
F = {n[2:]: f for n, f in globals().items() if n.startswith("f_")}
def build(L, q):
    s = C(q); s.r(0, 0, s.W, s.H, s.bg)
    if q.get("cf"):   # chart first: headline, subheading and source at the bottom, logo in a top corner
        th = q["cf"]; yt = s.H - s.B - th; s.title(yt, q["title"]); src = q.get("src", SRC); s.t(s.L, s.H - s.B * .72, src, min(15, (s.Rr - s.L) / s.w(src, 1, 400) * .98), s.mu, 400); y0 = s.B * .7 + (52 if q.get("logo", "full") == "full" else 0)
        if q.get("logo", "full") == "full": s.o.append(te_logo.logo(s.W - 40, 34, 50))
        F[q["form"]](s, y0, yt - 30)
    else:
        y = s.B * .85; y = s.title(y, q["title"]) + q.get("gap", 24) if q["title"] else (s.sub_only(y) if 0 else y)
        if not q["title"] and q.get("sub"): s.t(s.L, y + 22, q["sub"], 24, s.mu, 500); y += 44
        F[q["form"]](s, y, s.foot() - 16)
    open(f"{OUT}/{L}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}">' + "".join(s.o) + "</svg>")
    subprocess.run(["rsvg-convert", "-w", str(s.W * q.get("z", 1)), f"{OUT}/{L}.svg", "-o", f"{OUT}/{L}.png"], check=True)
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{OUT}/{L}.svg"], capture_output=True, text=True).returncode
    print(L, q["form"], q.get("kit", "house"), "caps", c, subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{OUT}/{L}.svg"], capture_output=True, text=True).stdout.strip()[-160:])
def K(i, form, W, H, B, **kw):
    k = dict(KITS[i]); k["ink"], k["muted"] = {"#0F1E2B": "#0D1A45", "#1E1633": "#0D1A45", "#0B1736": "#0D1A45", "#051C2C": "#0D1A45"}.get(k["ink"], k["ink"]), {"#655C7A": "#5A554B", "#566080": "#5A554B"}.get(k["muted"], k["muted"]); b = k["fonts"]["body"][0]; q = dict(W=W, H=H, B=B, form=form, bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], bf=b, tf=k["fonts"]["title"], hi=k["main"], lo=k["second"], radius=min(k.get("radius", 0), 8), kit=k["name"], title=[TL]); q.update(kw); return q
def A(form, W, H, B, tf, bf="Inter", lo="#2E8F6C", **kw):
    q = dict(W=W, H=H, B=B, form=form, bg="#FAF8F0", ink="#111111", muted="#5A554B", grid="#D5CDBD", bf=bf, tf=tf, hi="#D94437", lo=lo, title=[TL]); q.update(kw); return q
T2 = ["France gets 24 years of retirement,", "the UK 21 and the US just 18"]
SP = {
 "A": A("two", 1080, 1080, 70, ["DM Serif Display", 400], lo="#3A6FC4", cf=150, bg="#FFFFFF"),
 "B": A("hbars", 1080, 1350, 68, ["Gloock", 400], "DM Sans", lo="#1F2F63", logo="text", centre=True, bar="top_thin", bg="#FFFFFF"),
 "C": A("two", 1080, 800, 44, ["PT Serif", 700], "Libre Franklin", lo="#2E8F6C", title=[], sub=SS, footer="divider", z=2),
 "D": A("two", 1080, 800, 50, ["PT Serif", 700], "Libre Franklin", lo="#9C4A8C", title=[], sub=SS, logo="none", z=2),
 "E": A("cols", 1080, 864, 54, ["Libre Caslon Text", 700], "DM Sans", lo="#3A6FC4", title=T2, bar="left_thin_34", logo="none", ts=50),
 "F": A("hbars", 1080, 1350, 66, ["Liberation Serif", 700], "Libre Franklin", lo="#E8B83A", title=T2, bar="left_thick_44", footer="rule_above", frac=.5, ts=56, hi="#1F2F63"),
 "R": K(0, "ages", 1080, 1350, 60, title=["When work stops, and how long is left"], sub="Average years of life after leaving work, 30 largest OECD countries, 2024", footer="rule_above", src="Source: OECD Pensions at a Glance 2025 (estimates) · averages of men's and women's figures"),
 "S": K(1, "hist", 1080, 1080, 54, logo="text", sub="Each flag sits above its years of life after leaving work, 30 largest OECD countries, 2024", bar="top_thin", gap=16),
 "T": K(2, "tiles", 1080, 1200, 58, logo="none"),
 "U": K(3, "dumb", 1080, 1350, 60, title=["Women get the longer retirement everywhere"], sub="Years of life after leaving work, 30 largest OECD countries, 2024", footer="divider", bar="top_thick"),
 "V": K(4, "line", 1080, 864, 50, logo="text", title=[TL], ts=66, gap=14),
 "W": K(5, "diff", 1080, 1350, 60, title=["Whose retirement is longer", "than the UK's?"], sub="Years of life after leaving work compared with the UK's 21.4, OECD's 30 largest, 2024", logo="none", bar="left_thick_34", ts=60, ss=22.5),
 "X": K(6, "cols", 1080, 864, 50, footer="logo_underline", ts=66),
 "Y": K(7, "two", 1080, 1080, 60, logo="text", bar="top_thick"),
 "Z": K(8, "inside", 1080, 1350, 64, logo="none", cf=150),
 "J": K(9, "table", 1080, 1350, 62, sub="Years of life after leaving work, 30 largest OECD countries, 2024", footer="rule_above", src="Source: OECD Pensions at a Glance 2025 (estimates) · average = men's and women's figures"),
 "K": K(10, "butter", 1080, 1350, 60, title=["How long is retirement for men and women?"], sub="Years of life after leaving work, 2024, 30 largest OECD countries, average in the middle", logo="text", src="Source: OECD Pensions at a Glance 2025 (estimates)"),
 "L": K(11, "tiles", 1080, 1350, 60, logo="none", bar="top_thin"),
 "M": K(12, "lolli", 1080, 1350, 62, title=T2, footer="logo_underline_bleed", bar="left_thin_44", hi="#D94437", ts=56),
}
if __name__ == "__main__":
    for L in (sys.argv[1:] or SP): build(L, SP[L])
