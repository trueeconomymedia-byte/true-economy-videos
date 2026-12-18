"""v2 (user 18 Dec: "like a league table with up in green down in red with an arrow next to each")"""
import sys, os, math
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from te_lib import *
from data import *
OUT = "/mnt/user-data/outputs/uk-supermarkets.svg"; GRN, RD, BAND = "#2E8F6C", "#D94437", "#F1ECDF"
c = Card(); T1 = "Britain’s biggest supermarkets"; D = 32
ts = min(72, 948 * .995 / width("tt", T1, 1)); b = D + math.ceil(ts * .76) + 3
with c.group("title"):
    c.rect(0, 0, 84, 8, INK); c.text(0, b, T1, ts, INK, "tt"); c.text(0, b + 46, "Share of grocery sales, 12 weeks to 29 November 2026", 26, GREY, "m")
hy = b + 46 + 74; y0 = hy + 18; y1 = c.bottom - 30; p = (y1 - y0) / len(ROWS)
XP, XN, XS, XA, XC = 44, 104, 640, 800, 930
with c.group("body"):
    c.text(XP, hy, "Pos", 22, GREY, "m", "m"); c.text(XN, hy, "Supermarket", 22, GREY, "m"); c.text(XS, hy, "Share", 22, GREY, "m", "r"); c.text(XC, hy, "Change on a year", 22, GREY, "m", "r")
    for i, (n, v, o) in enumerate(ROWS):
        yc = y0 + (i + .5) * p; d = CH[n]; k = GRN if d > 0 else RD if d < 0 else GREY
        if i % 2 == 0: c.rect(0, yc - p / 2, 948, p, BAND)
        c.text(XP, yc + 12, str(i + 1), 34, INK, "b", "m"); c.text(XN, yc + 12, n.replace("'", "’"), 36, INK, "b"); c.text(XS, yc + 13, f"{v:.1f}%", 38, INK, "b", "r")
        if d: s = -1 if d > 0 else 1; c.polygon([(XA - 17, yc - s * 14), (XA + 17, yc - s * 14), (XA, yc + s * 15)], k)
        else: c.rect(XA - 15, yc - 3, 30, 6, k)
        c.text(XC, yc + 12, chg(n), 34, k, "b", "r")
    c.rect(0, y0 - 1.5, 948, 3, INK)
c.footer("Lidl gained the most share: up 0.4 percentage points")
c.source("Source: Worldpanel by Numerator, 8 December 2026 · Great Britain · M&S not included")
c.save(OUT, anim={})
