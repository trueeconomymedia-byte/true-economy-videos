"""Main post: world's most valuable brands 2026 as an area-true block chart (treemap by tier rows).
make_post.py OUT_PREFIX [BORDER] -> OUT_PREFIX.svg, -ig.png (1080x1350), -fb.png (1638x2048)"""
import sys, os, html, subprocess
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from PIL import ImageFont
import te_footer, te_headbar
from data import ROWS, TOTAL, OTHER
W, H = 1080, 1350; B = int(sys.argv[2]) if len(sys.argv) > 2 else 64
BG, INK, MUT, BLUE, SAND = "#FAF8F0", "#111111", "#5A554B", "#3A6FC4", "#D9CFBF"
def fp(fam, wt): return subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={wt}"], capture_output=True, text=True).stdout
TF = ImageFont.truetype(os.environ.get("TE_TITLE_FONT") or fp("DM Serif Display", 80), 200); BF = ImageFont.truetype(fp("Libre Franklin", 200), 200); MF = ImageFont.truetype(fp("Libre Franklin", 100), 200)
TFAM = os.environ.get("TE_TITLE_FAMILY", "DM Serif Display")
tw = lambda f, t, s: f.getlength(t) * s / 200
fit = lambda f, t, s, mw: min(s, s * .985 * mw / max(tw(f, t, s), 1))
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def T(x, y, t, s, fill=INK, fam="Libre Franklin", wt=700, a="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{s:.1f}" fill="{fill}" text-anchor="{a}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, c, r=4): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" rx="{r}"/>')
L, Rt = B, W - B; CW = Rt - L
o.append(te_headbar.svg("top_thick", L, B, card_w=1080, ink=INK)); sp = te_headbar.spec("top_thick")
title = "The world’s most valuable brands"; ts = min(80, fit(TF, title, 80, CW))
ty = B + sp["t"] + sp["gap"] + ts * .74; T(L, ty, title, ts, fam=TFAM, wt=400)
sub = "Brand value in 2026, US dollars · box size = value"; T(L, ty + 50, sub, 26, MUT, fam="Libre Franklin", wt=400, it=True)
fs, ft = te_footer.footer("logo_underline", L, Rt, H - B, "Source: Interbrand Best Global Brands 2026 (October 2026) · top 100 brands worth $3.87tn in all", h=44, size=17, ink=INK, muted=MUT, font="Libre Franklin"); o.append(fs)
take = "The top 10 brands are worth more than the other 90 combined"
tky = ft - 24; T(L, tky, take, fit(BF, take, 30, CW), INK)
y0 = ty + 50 + 40; y1 = tky - 52; ch = y1 - y0; G = 6
tiers = [ROWS[:4], ROWS[4:], [("The other 90 brands in the top 100", OTHER)]]
y = y0; area = {}
for tier in tiers:
    tt = sum(v for _, v in tier); hh = ch * tt / TOTAL; x = L
    for n, v in tier:
        ww = CW * v / tt; c = SAND if n.startswith("The other") else BLUE; k = INK if c == SAND else "#FFFFFF"
        R(x + G / 2, y + G / 2, ww - G, hh - G, c); area[n] = ww * hh
        bx, bw = x + G / 2, ww - G
        val = f"${v:,.1f}bn" if v < 1000 else f"${v/1000:.2f}tn"
        if hh > 200:
            rk = ROWS.index((n, v)) + 1 if (n, v) in ROWS else None
            s1 = min(fit(BF, a, 34, CW * b / 1699.4 - G - 40) for a, b in ROWS[:4]) if rk else 38; T(bx + 18, y + G/2 + 18 + s1 * .8, n, s1, k)
            s2 = min(fit(BF, f"${b:,.1f}bn", 44, CW * b / 1699.4 - G - 66) for a, b in ROWS[:4]) if rk else 60; T(bx + 18, y + G/2 + 26 + s1 * .8 + s2 * .95, val, s2, k)
            if rk: T(bx + 18, y + hh - G/2 - 18, f"#{rk}", 26, k, wt=500)
        else:
            s1 = fit(BF, n, 22, bw - 20); T(bx + 10, y + G/2 + 14 + s1 * .8, n, s1, k)
            s2 = fit(MF, val, 22, bw - 20); T(bx + 10, y + G/2 + 20 + s1 * .8 + s2 * .95, val, s2, k, wt=500)
        x += ww
    y += hh
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>"
pr = sys.argv[1]; open(pr + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert", "-w", "1080", pr + ".svg", "-o", pr + "-ig.png"]); subprocess.run(["rsvg-convert", "-w", "1638", "-h", "2048", pr + ".svg", "-o", pr + "-fb.png"])
tot = sum(area.values()); print("border", B, "area check:", {n: round(a / tot * 100, 2) for n, a in area.items()}, "true:", {n: round(v / TOTAL * 100, 2) for n, v in ROWS + [("other", OTHER)]})
