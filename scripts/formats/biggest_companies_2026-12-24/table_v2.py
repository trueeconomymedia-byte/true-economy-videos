"""v2 (user 24 Dec: "less Claude looking and more like an actual table ... different colors for each company"):
real table - dark header row, ruled rows with light banding, right-aligned number columns, a colour per company (swatch + bar), no takeaway lines.
table_v2.py OUT_PREFIX  -> OUT_PREFIX-ig.png (1080x1350) and -fb.png (1638x2048)"""
import sys, os, html, subprocess
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from PIL import ImageFont
import te_footer
from data import ROWS
W, H, B = 1080, 1350, 68; BG, INK, MUT, RULE, BAND = "#FAF8F0", "#111111", "#5A554B", "#D5CDBD", "#F1ECDF"
COL = {"Lego": "#D94437", "Mattel": "#9C4A8C", "Pop Mart": "#E8B83A", "Hasbro": "#3A6FC4", "Spin Master": "#DD7F2E", "Funko": "#1F2F63"}
GRN, RED = "#2E8F6C", "#D94437"
def fp(fam, wt): return subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={wt}"], capture_output=True, text=True).stdout
TF = ImageFont.truetype(fp("DM Serif Display", 80), 200); BF = ImageFont.truetype(fp("Libre Franklin", 200), 200)
tw = lambda f, t, s: f.getlength(t) * s / 200
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def T(x, y, t, s, fill=INK, fam="Libre Franklin", wt=700, a="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{s:.1f}" fill="{fill}" text-anchor="{a}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, c): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>')
L, Rt = B, W - B; CW = Rt - L
# headline: thick dash on top, one line
R(L, B + 4, 96, 9, INK); title = "The world’s biggest toy makers"; ts = min(78, CW * .99 / (TF.getlength(title) / 200))
ty = B + 4 + 9 + 26 + ts * .74; T(L, ty, title, ts, fam="DM Serif Display", wt=400)
T(L, ty + 50, "Sales in 2025, US dollars · companies that mainly make toys and games", 25, MUT, fam="Liberation Serif", wt=400, it=True)
# table
top = ty + 100; hh = 58; foot = H - B - 104; rh = (foot - 24 - top - hh) / len(ROWS)
X_RK, X_SW, X_NM, X_SL, X_BR, X_CH = L + 30, L + 84, L + 136, L + 476, L + 506, Rt - 20
BW = X_CH - 215 - X_BR
R(L, top, CW, hh, INK)
for x, t, a in ((X_RK, "#", "middle"), (X_SW - 24, "Company", "start"), (X_SL, "Sales", "end"), (X_BR, "Share of the six", "start"), (X_CH, "vs 2024", "end")):
    T(x, top + 37, t, 21, "#FFFFFF", wt=600, a=a)
tot = sum(v for _, v, _ in ROWS); y = top + hh
for i, (n, v, c) in enumerate(ROWS):
    if i % 2: R(L, y, CW, rh, BAND)
    yc = y + rh / 2; T(X_RK, yc + 10, str(i + 1), 28, MUT, wt=600, a="middle")
    R(X_SW - 24, yc - 12, 24, 24, COL[n]); T(X_NM - 22, yc + 11, n, 31, wt=700)
    T(X_SL, yc + 11, f"${v:.1f}bn", 31, wt=700, a="end")
    sh = v / tot; w = BW * sh / (ROWS[0][1] / tot); R(X_BR, yc - rh * .2, w, rh * .4, COL[n]); T(X_BR + w + 10, yc + 9, f"{sh*100:.0f}%", 23, MUT, wt=600)
    k = GRN if c > 0 else RED; arrow = "▲" if c > 0 else "▼"; s = f"{'+' if c > 0 else '−'}{abs(c)}%"
    T(X_CH, yc + 11, s, 30, k, wt=700, a="end"); T(X_CH - tw(BF, s, 30) - 10, yc + 9, arrow, 20, k, fam="DejaVu Sans", wt=400, a="end")
    y += rh; R(L, y - 1, CW, 1.5, RULE)
R(L, y - 1.5, CW, 2.5, INK)
T(L, y + 34, "Kroner and yuan converted at 2025 average rates (US Federal Reserve) · change on 2024 in each company’s own currency", 17, MUT, fam="Liberation Serif", wt=400, it=True)
fs, _ = te_footer.footer("logo_underline", L, Rt, H - B, "Source: Lego, Mattel, Pop Mart, Hasbro, Spin Master and Funko annual results for 2025", h=44, size=17, ink=INK, muted=MUT, font="Libre Franklin"); o.append(fs)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>"
open("/tmp/w/table_v2.svg", "w").write(svg); p = sys.argv[1]
subprocess.run(["rsvg-convert", "-w", "1080", "/tmp/w/table_v2.svg", "-o", p + "-ig.png"]); subprocess.run(["rsvg-convert", "-w", "1638", "-h", "2048", "/tmp/w/table_v2.svg", "-o", p + "-fb.png"])
print(round(tot, 2), [round(v / tot * 100, 1) for _, v, _ in ROWS])
