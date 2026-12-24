"""World's biggest toy makers 2025 - table + bars in the biggest_companies 18 Dec v3 look (user-approved: simple footer, hairlines, no shading)."""
import sys, os, math
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from te_lib import *
from data import ROWS
OUT = "/tmp/w/toy-makers-simple.svg"; GRN, RD, BL, HL = "#2E8F6C", "#D94437", "#3A6FC4", "#D5CDBD"
c = Card(); T1 = "The world’s biggest toy makers"; D = 32
ts = min(72, 948 * .995 / width("tt", T1, 1)); b = D + math.ceil(ts * .76) + 3
with c.group("title"):
    c.rect(0, 0, 96, 9, INK); c.text(0, b, T1, ts, INK, "tt"); c.text(0, b + 46, "Sales in 2025, US dollars · companies that mainly make toys and games", 26, GREY, "m")
hy = b + 46 + 74; y0 = hy + 18; y1 = 1216 - 150; p = (y1 - y0) / len(ROWS)
XP, XN, XB, XC = 16, 48, 262, 948; MW = 420
fmt = lambda v: f"${v:.1f}bn"
with c.group("body"):
    c.text(XP, hy, "", 22, GREY, "m")
    c.text(XN, hy, "Company", 22, GREY, "m"); c.text(XB, hy, "Sales", 22, GREY, "m"); c.text(XC, hy, "Change on 2024 (own currency)", 22, GREY, "m", "r")
    c.rect(0, hy + 14, 948, 2, GREY)
    for i, (n, v, ch) in enumerate(ROWS):
        yc = y0 + (i + .5) * p
        c.text(XP, yc + 11, str(i + 1), 28, GREY, "b", "m"); c.text(XN, yc + 12, n, 31, INK, "b")
        w = MW * v / ROWS[0][1]; c.rect(XB, yc - p * .26, w, p * .52, BL); c.text(XB + w + 12, yc + 12, fmt(v), 33, INK, "b")
        k = GRN if ch > 0 else RD; c.text(XC, yc + 12, f"{'+' if ch > 0 else '−'}{abs(ch)}%", 33, k, "b", "r")
        c.rect(0, y0 + (i + 1) * p - 1, 948, 1.5, HL)
    c.text(0, y1 + 62, "Labubu maker Pop Mart nearly tripled its sales and passed Hasbro", 27, INK, "b")
    c.text(0, y1 + 100, "Lego alone sold more than Mattel and Hasbro combined", 27, INK, "b")
c.save(OUT, anim={}, logo=False)
print(ts)
