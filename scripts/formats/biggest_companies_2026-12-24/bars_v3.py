"""v3 (user 24 Dec: "Not good chart should be more of the bars just make it more simple"): simple ranked bars as the hero -
name above each bar, full-width bars in each company's colour, value at the bar end; no table, shares or change column.
bars_v3.py OUT_PREFIX -> -ig.png (1080x1350), -fb.png (1638x2048)"""
import sys, os, html, subprocess
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from PIL import ImageFont
import te_footer
from data import ROWS
W, H, B = 1080, 1350, 68; BG, INK, MUT = "#FAF8F0", "#111111", "#5A554B"
COL = {"Lego": "#D94437", "Mattel": "#9C4A8C", "Pop Mart": "#E8B83A", "Hasbro": "#3A6FC4", "Spin Master": "#DD7F2E", "Funko": "#1F2F63"}
def fp(fam, wt): return subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={wt}"], capture_output=True, text=True).stdout
TF = ImageFont.truetype(fp("DM Serif Display", 80), 200); BF = ImageFont.truetype(fp("Libre Franklin", 200), 200)
tw = lambda f, t, s: f.getlength(t) * s / 200
o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def T(x, y, t, s, fill=INK, fam="Libre Franklin", wt=700, a="start", it=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{s:.1f}" fill="{fill}" text-anchor="{a}"{" font-style=\"italic\"" if it else ""}>{html.escape(t)}</text>')
def R(x, y, w, h, c): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>')
L, Rt = B, W - B; CW = Rt - L
R(L, B + 4, 96, 9, INK); title = "The world’s biggest toy makers"; ts = min(78, CW * .99 / (TF.getlength(title) / 200))
ty = B + 4 + 9 + 26 + ts * .74; T(L, ty, title, ts, fam="DM Serif Display", wt=400)
T(L, ty + 50, "Sales in 2025, US dollars", 26, MUT, fam="Liberation Serif", wt=400, it=True)
top = ty + 104; bot = H - B - 90; p = (bot - top) / len(ROWS); VS = 34; bh = p * .5
MW = CW - tw(BF, "$12.6bn", VS) - 16
for i, (n, v, c) in enumerate(ROWS):
    y = top + i * p; T(L, y + 30, n, 28, INK, wt=600)
    w = MW * v / ROWS[0][1]; by = y + 44; R(L, by, w, bh, COL[n]); T(L + w + 14, by + bh / 2 + 12, f"${v:.1f}bn", VS, wt=700)
fs, _ = te_footer.footer("logo_underline", L, Rt, H - B, "Source: company annual results for 2025 · kroner and yuan converted at 2025 average rates (US Federal Reserve)", h=44, size=17, ink=INK, muted=MUT, font="Libre Franklin"); o.append(fs)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "\n".join(o) + "</svg>"
open("/tmp/w/bars_v3.svg", "w").write(svg); pr = sys.argv[1]
subprocess.run(["rsvg-convert", "-w", "1080", "/tmp/w/bars_v3.svg", "-o", pr + "-ig.png"]); subprocess.run(["rsvg-convert", "-w", "1638", "-h", "2048", "/tmp/w/bars_v3.svg", "-o", pr + "-fb.png"])
