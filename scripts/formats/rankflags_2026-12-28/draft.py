"""A-F looks, R-Z experiments and J-M remixes for the 28 Dec 2026 Ranked flags post (hours worked per worker, OECD 2025).
python3 draft.py [letters]. Reuses the 18 Dec rankflags draft helpers (class C, hbars, cols, tiles, inside, two)."""
import sys, os, json
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0 + "/../rankflags_2026-12-18")
import draft as D0
import te_palette as P
D0.OUT = "/tmp/w28"; os.makedirs(D0.OUT, exist_ok=True)
P24 = {"mx": 2214.9, "cl": 1919.0, "gr": 1900.36, "il": 1877.0, "ro": 1828.921, "kr": 1865.0, "cz": 1805.26, "us": 1795.906, "pl": 1786.059, "pt": 1772.016, "it": 1715.3, "ca": 1697.0, "hu": 1671.287, "bg": 1625.277, "ie": 1644.516, "au": 1627.0, "es": 1643.5, "sk": 1629.98, "jp": 1617.381, "be": 1583.0, "gb": 1537.716, "ch": 1519.483, "fr": 1509.269, "fi": 1502.472, "at": 1435.009, "nl": 1451.98, "se": 1433.469, "no": 1388.239, "dk": 1371.53, "de": 1334.4}
rows = json.load(open(H0 + "/data.json"))["rows"]; R = []; k = 0
for i, r in enumerate(rows):
    if not i or r["value"] != rows[i - 1]["value"]: k = i + 1
    R.append(dict(v=r["value"], n=r["name"], c=r["code"], rk=k, uk=False, p=round(P24[r["code"]])))
D0.R[:] = R
D0.val = lambda r: f'{r["v"]:,}'
D0.TL = TL = "Who works the longest hours?"
D0.SS = SS = "Average hours a worker actually worked in 2025, full- and part-time jobs"
D0.SRC = SRC = "Source: OECD, average annual hours actually worked per worker, 2025 · 30 largest countries with data"
C, hx, mix, SHORT = D0.C, D0.hx, D0.mix, dict(D0.SHORT, **{"Netherlands": "Neth.", "Switzerland": "Switz."})
OECD = 1736
def lab(r, z=18): return SHORT.get(r["n"], r["n"])
def f_diff(s, y0, y1):   # each country against the OECD average (1,736 hours)
    rh = (y1 - y0 - 40) / 30; yt = y0 + 40; mxp, mxn = 469, 404; X1 = s.L + 210; XM = s.Rr - 70; un = (XM - X1) / (mxp + mxn); x0 = X1 + mxn * un
    s.t(x0 - 12, y0 + 18, "Fewer hours than average", 18, s.q["lo"], 700, "end"); s.t(x0 + 12, y0 + 18, "More hours than average", 18, s.hi, 700)
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; d = r["v"] - OECD; s.fl(r["c"], s.L, cy - rh * .4, rh * 1.06, rh * .8); s.t(s.L + 42, cy + 6.5, r["n"], 18, wt=500)
        w = abs(d) * un; s.r(x0 if d > 0 else x0 - w, cy - rh * .36, w, rh * .72, s.hi if d > 0 else s.q["lo"]); s.t(x0 + w + 8 if d > 0 else x0 - w - 8, cy + 6.5, ("+" if d > 0 else "−") + f"{abs(d):,}", 17, wt=700, a="start" if d > 0 else "end")
    s.l(x0, yt, x0, y1, s.ink, 2); s.t(x0, y1 + 0, "", 1)
def f_days(s, y0, y1):   # hours shown as 8-hour working days (hours / 8), one square per 10 days
    rh = (y1 - y0 - 34) / 30; yt = y0 + 34; X = s.L + 236; sq = min(rh * .78, (s.Rr - X - 90) / 15.2); s.t(X, y0 + 18, "Each square = 20 eight-hour days of work (hours ÷ 8)", 17, s.mu, 600)
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; d = r["v"] / 8; s.fl(r["c"], s.L, cy - rh * .4, rh * 1.06, rh * .8); s.t(s.L + 42, cy + 6.5, r["n"], 18, wt=500); full = int(d // 20); part = d / 20 - full; c = s.col(r)
        for j in range(full): s.r(X + j * sq * 1.08, cy - sq / 2, sq, sq, c, 2)
        if part > .02: s.r(X + full * sq * 1.08, cy - sq / 2, sq * part, sq, c, 1)
        s.t(X + (full + 1) * sq * 1.08 + 6, cy + 6, f"{d:.0f} days", 16.5, wt=700)
def f_dumb(s, y0, y1):   # 2024 -> 2025 change
    a0, a1 = 1300, 2250; X = s.L + 210; XM = s.Rr - 80; sx = lambda a: X + (a - a0) / (a1 - a0) * (XM - X); yt = y0 + 60; rh = (y1 - yt) / 30; c4, c5 = mix(s.mu, s.bg, .45), s.hi
    s.ci(X + 8, y0 + 13, 8, c4); s.t(X + 24, y0 + 19, "2024", 18, wt=600); s.ci(X + 98, y0 + 13, 8, c5); s.t(X + 114, y0 + 19, "2025", 18, wt=600); s.t(s.Rr, y0 + 19, "2025", 18, wt=700, a="end")
    for a in range(1400, 2201, 200): s.l(sx(a), yt - 4, sx(a), y1, s.q["grid"], 1.2); s.t(sx(a), yt - 12, f"{a:,}", 15, s.mu, 600, "middle")
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; s.fl(r["c"], s.L, cy - rh * .4, rh * 1.06, rh * .8); s.t(s.L + 42, cy + 6.5, r["n"], 18, wt=500); s.l(sx(r["p"]), cy, sx(r["v"]), cy, c4, 5); s.ci(sx(r["p"]), cy, 6.5, c4); s.ci(sx(r["v"]), cy, 7.5, c5); s.t(s.Rr, cy + 6.5, f'{r["v"]:,}', 18, wt=700, a="end")
def f_strip(s, y0, y1):  # flags placed on one hours scale, stacked where they crowd
    a0, a1 = 1300, 2250; fw, fh = 52, 35; sx = lambda v: s.L + 30 + (v - a0) / (a1 - a0) * (s.Rr - s.L - 60); base = y1 - 46; lv = []
    for r in sorted(R, key=lambda r: r["v"]):
        x = sx(r["v"]); n = lab(r) + " " + f'{r["v"]:,}'; hw = max(fw, s.w(n, 13, 600)) / 2 + 3
        for L in range(30):
            while len(lv) <= L: lv.append([])
            if all(x - hw >= b or x + hw <= a for a, b in lv[L]): break
        lv[L].append((x - hw, x + hw)); r["lv"] = L
    ch = min((base - y0 - 10) / len(lv), 80)
    for a in range(1400, 2201, 200): s.l(sx(a), y0, sx(a), base, s.q["grid"], 1.2); s.t(sx(a), base + 30, f"{a:,}", 18, wt=700, a="middle")
    s.t(s.Rr, base + 30, "hours", 16, s.mu, 600, "end")
    for r in R:
        x = sx(r["v"]); y = base - (r["lv"] + 1) * ch + ch - 20 - fh; s.fl(r["c"], x - fw / 2, y, fw, fh); s.t(x, y + fh + 15, lab(r) + " " + f'{r["v"]:,}', 13, None, 600, "middle")
    s.l(s.L, base, s.Rr, base, s.ink, 2)
def f_table(s, y0, y1):
    yt = y0 + 40; rh = (y1 - yt) / 30; cx = [s.Rr - 330, s.Rr - 175, s.Rr - 50]; s.t(s.L, y0 + 22, "Rank", 17, s.mu, 600); s.t(s.L + 112, y0 + 22, "Country", 17, s.mu, 600)
    for n, x in zip(["Hours 2025", "8-hour days", "vs 2024"], cx): s.t(x, y0 + 22, n, 17, s.ink if n == "Hours 2025" else s.mu, 700, "middle")
    s.l(s.L, yt - 5, s.Rr, yt - 5, s.ink, 2)
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; d = r["v"] - r["p"]
        if i % 2: s.r(s.L, cy - rh / 2, s.Rr - s.L, rh, mix(s.bg, "#D9CFBF", .28))
        c = s.col(r); s.r(cx[0] - 62, cy - rh * .42, 124, rh * .84, c); lum = sum(hx(c)) / 3; s.t(s.L + 30, cy + 6.5, str(r["rk"]), 18, s.mu, 600, "end"); s.fl(r["c"], s.L + 52, cy - rh * .38, rh * 1.0, rh * .76); s.t(s.L + 112, cy + 6.5, r["n"], 18.5, wt=500)
        s.t(cx[0], cy + 6.5, f'{r["v"]:,}', 18.5, "#FFFFFF" if lum < 138 else s.ink, 700, "middle"); s.t(cx[1], cy + 6.5, f'{r["v"] / 8:.0f}', 18.5, a="middle"); s.t(cx[2], cy + 6.5, ("+" if d > 0 else "−" if d < 0 else "") + f"{abs(d)}", 17, s.mu, 600, "middle")
def f_tiles(s, y0, y1):   # 6 x 5 when the post is wide, 5 x 6 otherwise; flag kept clear of the number
    wide = (s.Rr - s.L) > (y1 - y0) * 1.25; nc, nr = (6, 5) if wide else (5, 6); g = 10; cw = (s.Rr - s.L - g * (nc - 1)) / nc; ch = (y1 - y0 - g * (nr - 1)) / nr
    for i, r in enumerate(R):
        x = s.L + (i % nc) * (cw + g); y = y0 + (i // nc) * (ch + g); c = s.col(r); tc = "#FFFFFF" if sum(hx(c)) / 3 < 138 else s.ink; s.r(x, y, cw, ch, c, s.q.get("radius", 0))
        fw = min(52, ch * .28, cw * .3); vz = min(40, ch * .27, (cw - 24) / s.w("2,205", 1, 700)); s.fl(r["c"], x + 12, y + 12, fw); s.t(x + cw - 12, y + 12 + fw * .6, str(r["rk"]), min(20, fw * .55), tc, 600, "end")
        s.t(x + 12, y + ch - 14 - min(18, ch * .15) - 8, f'{r["v"]:,}', vz, tc, 700); z = min(18, ch * .15, (cw - 24) / s.w(r["n"], 1, 600)); s.t(x + 12, y + ch - 13, r["n"], z, tc, 600)
def f_cols(s, y0, y1):   # columns, values written upright above each column so they never touch
    n = 30; cw = (s.Rr - s.L) / n; fh = cw * .66; base = y1 - 104 - fh; top = y0 + 62
    for i, r in enumerate(R):
        x = s.L + i * cw; h = (base - top) * r["v"] / R[0]["v"]; s.r(x + cw * .12, base - h, cw * .76, h, s.col(r)); xx = x + cw / 2 + 5; yy = base - h - 6
        s.o.append(f'<text transform="translate({xx:.1f},{yy:.1f}) rotate(-90)" font-family="{s.bf}" font-size="15" font-weight="700" fill="{s.ink}">{r["v"]:,}</text>')
        s.fl(r["c"], x + cw * .08, base + 6, cw * .84); nm = r["n"]; z = 15; xx, yy = x + cw / 2 + 5, base + fh + 14
        s.o.append(f'<text transform="translate({xx:.1f},{yy:.1f}) rotate(-90)" font-family="{s.bf}" font-size="{z if s.w(nm, z, 500) < 96 else z * 96 / s.w(nm, z, 500):.1f}" font-weight="500" fill="{s.ink}" text-anchor="end">{nm}</text>')
    s.l(s.L, base, s.Rr, base, s.ink, 2)
def f_avgline(s, y0, y1):   # ranked bars with the OECD average marked as a dotted line
    rh = (y1 - y0 - 30) / 30; yt = y0 + 30; fs = min(19, rh * .62); fw = min(32, rh * .95); X = s.L + fs * 1.6 + fw + 22 + max(s.w(r["n"], fs, 500) for r in R) + 14; XM = s.Rr - s.w("2,205", fs, 700) - 12; sx = lambda v: X + (XM - X) * v / R[0]["v"]
    for i, r in enumerate(R):
        cy = yt + (i + .5) * rh; c = s.hi if r["v"] > OECD else s.q["lo"]; s.t(s.L + fs * 1.35, cy + fs * .35, str(r["rk"]), fs * .92, s.mu, 600, "end"); s.fl(r["c"], s.L + fs * 1.6 + 6, cy - fw * .375, fw); s.t(s.L + fs * 1.6 + fw + 18, cy + fs * .35, r["n"], fs, wt=500)
        s.r(X, cy - rh * .33, sx(r["v"]) - X, rh * .66, c); s.t(sx(r["v"]) + 8, cy + fs * .36, f'{r["v"]:,}', fs, wt=700)
    xa = sx(OECD); s.l(xa, yt - 6, xa, y1, s.ink, 2, "2 6"); s.t(xa, y0 + 16, "OECD average 1,736", 17, wt=700, a="middle")
import inspect
_src = inspect.getsource(D0.hbars).replace('"24.3"', '"2,205"')
exec(_src, D0.__dict__)
for n, f in list(globals().items()):
    if n.startswith("f_"): D0.F[n[2:]] = f
K, A = D0.K, D0.A
T2 = ["Mexico works 2,205 hours a year,", "Germany 1,332"]
SP = {
 "A": A("tiles", 1080, 1200, 64, ["DM Serif Display", 400], lo="#DD7F2E", cf=150, bg="#FFFFFF"),
 "B": A("hbars", 1080, 1350, 66, ["Gloock", 400], "DM Sans", lo="#1F2F63", centre=True, footer="rule_above", bar="top_thin", bg="#FFFFFF", frac=.62),
 "C": A("two", 1080, 800, 46, ["PT Serif", 700], "Libre Franklin", lo="#2E8F6C", title=[], sub=SS, footer="divider", fs=17, z=2),
 "D": A("diff", 1080, 900, 44, ["Frank Ruhl Libre", 700], "Libre Franklin", lo="#3A6FC4", hi="#DD7F2E", title=[], sub="Hours a worker actually worked in 2025, compared with the OECD average of 1,736", logo="none", z=2),
 "E": A("cols", 1080, 864, 48, ["Libre Caslon Text", 700], "DM Sans", lo="#9C4A8C", title=[], sub=SS, logo="none", z=2),
 "F": A("hbars", 1080, 1350, 64, ["Liberation Serif", 700], "Libre Franklin", lo="#E8B83A", title=T2, bar="left_thick_44", logo="none", frac=.5, ts=56),
 "R": K(0, "days", 1080, 1350, 60, title=["How many working days is that?"], sub="Average hours actually worked per worker in 2025, shown as eight-hour days", footer="rule_above"),
 "S": K(1, "strip", 1080, 1080, 54, logo="text", sub="Each flag sits at its average hours actually worked per worker, 2025", bar="top_thin", gap=16),
 "T": K(2, "tiles", 1080, 864, 52, logo="none", ts=60),
 "U": K(3, "dumb", 1080, 1350, 60, grid="#C3CFEC", title=["Hours worked, 2024 to 2025"], sub="Average hours actually worked per worker, 30 largest countries with OECD data", footer="divider", bar="top_thick"),
 "V": K(4, "lolli", 1080, 1350, 60, logo="text", ts=66, gap=14),
 "W": K(5, "diff", 1080, 1350, 60, title=["Who works more than the", "OECD average?"], sub="Hours a worker actually worked in 2025, compared with the OECD average of 1,736", logo="none", bar="left_thick_34", ts=58, ss=22.5),
 "X": K(6, "cols", 1080, 864, 50, footer="logo_underline", ts=62),
 "Y": K(7, "two", 1080, 1080, 58, logo="text", bar="top_thick", fs=17),
 "Z": K(8, "inside", 1080, 1350, 64, logo="none", cf=150),
 "J": K(9, "table", 1080, 1350, 62, ink="#0D1A45", footer="rule_above"),
 "K": K(10, "avgline", 1080, 1350, 60, logo="text", bar="top_thin"),
 "L": K(11, "cols", 1080, 1350, 60, logo="none", title=T2, bar="left_thick_44", ts=56),
 "M": K(12, "hbars", 1080, 1350, 62, title=T2, footer="logo_underline_bleed", bar="left_thin_44", ts=54),
}
if __name__ == "__main__":
    for L in (sys.argv[1:] or SP): D0.build(L, SP[L])
