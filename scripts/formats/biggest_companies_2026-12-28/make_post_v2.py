"""v2 (user 28 Dec): top 25 brands as an area-true treemap, each brand in its own company colour (outside the house palette, user-allowed),
the other 75 of the top 100 as one taupe block underneath. make_post_v2.py OUT_PREFIX [BORDER]"""
import sys, os, html, subprocess
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from PIL import ImageFont
import te_footer, te_headbar
from data import ROWS25, TOTAL, OTHER75, TOP25
W, H = 1080, 1350; B = int(sys.argv[2]) if len(sys.argv) > 2 else 62
BG, INK, MUT, REST = "#FAF8F0", "#111111", "#5A554B", "#D9CFBF"
COL = {"Apple": "#1D1D1F", "Microsoft": "#737373", "Google": "#4285F4", "Amazon": "#FF9900", "Samsung": "#1428A0", "Nvidia": "#76B900",
       "Instagram": "#C13584", "Coca-Cola": "#F40009", "Toyota": "#9E0B0F", "YouTube": "#FF4E45", "Cisco": "#049FD9", "McDonald’s": "#FFC72C",
       "Oracle": "#C74634", "Facebook": "#1877F2", "Hermès": "#F37021", "Louis Vuitton": "#5C3D2E", "SAP": "#0070F2", "IBM": "#0F62FE",
       "Adobe": "#FA0F00", "Mercedes-Benz": "#A4AAAE", "Disney": "#113CCF", "BMW": "#1C69D4", "Netflix": "#B20710", "Chanel": "#000000", "J.P. Morgan": "#936846"}
def fp(fam, wt): return subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={wt}"], capture_output=True, text=True).stdout
TF = ImageFont.truetype(os.environ.get("TE_TITLE_FONT") or fp("DM Serif Display", 80), 200)
BF = ImageFont.truetype(fp("Libre Franklin", 200), 200)
try: BF.set_variation_by_axes([700])
except Exception: pass
TFAM = os.environ.get("TE_TITLE_FAMILY", "DM Serif Display")
tw = lambda f, t, s: f.getlength(t) * s / 200
fit = lambda f, t, s, mw: min(s, s * .97 * mw / max(tw(f, t, s), 1))
def lum(h): r, g, b = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return .299*r + .587*g + .114*b
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def T(x, y, t, s, fill=INK, fam="Libre Franklin", wt=700, a="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{s:.1f}" fill="{fill}" text-anchor="{a}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, c, r=3): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" rx="{r}"/>')
L, Rt = B, W - B; CW = Rt - L
o.append(te_headbar.svg("top_thick", L, B, card_w=1080, ink=INK)); sp = te_headbar.spec("top_thick")
title = "The world’s most valuable brands"; ts = min(80, fit(TF, title, 80, CW))
ty = B + sp["t"] + sp["gap"] + ts * .74; T(L, ty, title, ts, fam=TFAM, wt=400)
T(L, ty + 50, "Brand value in 2026, US dollars · box size = value · each brand in its own colour", fit(BF, "Brand value in 2026, US dollars · box size = value · each brand in its own colour", 25, CW), MUT, wt=400, it=True)
fs, ft = te_footer.footer("logo_underline", L, Rt, H - B, "Source: Interbrand Best Global Brands 2026 (October 2026) · top 100 brands worth $3.87tn in all", h=44, size=17, ink=INK, muted=MUT, font="Libre Franklin"); o.append(fs)
take = f"The top 25 brands hold {round(TOP25 / TOTAL * 100)}% of the value of the world’s top 100"
tky = ft - 24; T(L, tky, take, fit(BF, take, 29, CW), INK)
y0 = ty + 50 + 38; y1 = tky - 50; ch = y1 - y0; G = 4
h25 = ch * TOP25 / TOTAL; area = {}
def worst(row, side, tot, A):   # squarified treemap
    s = sum(row) * A / tot; return max(max(s**2 / (side**2 * (v*A/tot) / 1), (side**2 * (v*A/tot)) / s**2) for v in row)
def squarify(items, x, y, w, h):
    tot = sum(v for _, v in items); A = w * h; out = []
    while items:
        side = min(w, h); row = [items[0]]; i = 1
        while i < len(items) and worst([v for _, v in row + [items[i]]], side, tot, A) <= worst([v for _, v in row], side, tot, A): row.append(items[i]); i += 1
        items = items[i:]; rs = sum(v for _, v in row); frac = rs / tot
        if w >= h:
            rw = w * frac; yy = y
            for n, v in row: hh = h * v / rs; out.append((n, v, x, yy, rw, hh)); yy += hh
            x += rw; w -= rw
        else:
            rh = h * frac; xx = x
            for n, v in row: ww = w * v / rs; out.append((n, v, xx, y, ww, rh)); xx += ww
            y += rh; h -= rh
        tot -= rs; A = w * h
    return out
boxes = squarify(list(ROWS25), L, y0, CW, h25) + [("The other 75 brands in the top 100", OTHER75, L, y0 + h25, CW, ch - h25)]
for n, v, x, y, w, h in boxes:
    c = COL.get(n, REST); k = "#FFFFFF" if lum(c) < 165 else INK; area[n] = w * h
    bx, by, bw, bh = x + G/2, y + G/2, w - G, h - G; R(bx, by, bw, bh, c)
    val = f"${v:,.1f}bn" if v < 1000 else f"${v/1000:.2f}tn"
    pad = 14 if bw > 160 else 8
    s1 = fit(BF, n, 36 if v > 300 else 22 if v > 50 else 17, bw - 2 * pad); s2 = fit(BF, val, 40 if v > 300 else 22 if v > 50 else 17, bw - 2 * pad)
    if n.startswith("The other"): s1, s2 = 32, 48
    if s1 * 1.05 + s2 * 1.15 + 10 > bh:   # too short: one line
        t = f"{n} {val}"; s = fit(BF, t, 16, bw - 2 * pad); T(bx + pad, by + bh / 2 + s * .35, t, s, k); continue
    if s1 < 15 and not n.startswith("The other"):
        a_, b_ = (n.split("-", 1)[0] + "-", n.split("-", 1)[1]) if "-" in n else n.rsplit(" ", 1)
        s1 = min(17, fit(BF, a_, 17, bw - 2 * pad), fit(BF, b_, 17, bw - 2 * pad)); T(bx + pad, by + pad + s1 * .8, a_, s1, k); T(bx + pad, by + pad + s1 * 1.95, b_, s1, k)
        T(bx + pad, by + pad + s1 * 1.95 + 6 + s2 * .95, val, s2, k, wt=500); continue
    T(bx + pad, by + pad + s1 * .8, n, s1, k); T(bx + pad, by + pad + s1 * .8 + 6 + s2 * .95, val, s2, k, wt=500 if v < 300 else 700)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>"
pr = sys.argv[1]; open(pr + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert", "-w", "1080", pr + ".svg", "-o", pr + "-ig.png"]); subprocess.run(["rsvg-convert", "-w", "1638", "-h", "2048", pr + ".svg", "-o", pr + "-fb.png"])
tot = sum(area.values()); bad = [n for n, v in ROWS25 + [("The other 75 brands in the top 100", OTHER75)] if abs(area[n] / tot - v / TOTAL) > .0005]
print("area check max diff ok" if not bad else f"AREA MISMATCH {bad}")
