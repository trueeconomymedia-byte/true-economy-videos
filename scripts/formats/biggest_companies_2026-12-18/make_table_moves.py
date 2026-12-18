"""v4 = bars and arrows coloured by places moved in a year (user 18 Dec); v3 = league table + share bars (user 18 Dec: "also as a bar chart like before showing the share"); v2 (user 18 Dec: "like a league table with up in green down in red with an arrow next to each")"""
import sys, os, math
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from te_lib import *
from data import *
OUT = "/mnt/user-data/outputs/uk-supermarkets.svg"; GRN, RD, BAND = "#2E8F6C", "#D94437", "#F1ECDF"
PREV = {n: i for i, (n, v, o) in enumerate(sorted(ROWS, key=lambda r: -r[2]))}; MOVE = {n: PREV[n] - i for i, (n, v, o) in enumerate(ROWS)}
assert len({o for _, _, o in ROWS}) == 10 and {n: m for n, m in MOVE.items() if m} == {"Lidl": 1, "Morrisons": -1, "Ocado": 1, "Iceland": -1}; print(MOVE)
c = Card(); T1 = "Britain’s biggest supermarkets"; D = 32
ts = min(72, 948 * .995 / width("tt", T1, 1)); b = D + math.ceil(ts * .76) + 3
with c.group("title"):
    c.rect(0, 0, 84, 8, INK); c.text(0, b, T1, ts, INK, "tt"); c.text(0, b + 46, "Share of grocery sales, 12 weeks to 29 November 2026", 26, GREY, "m")
hy = b + 46 + 74; y0 = hy + 18; y1 = c.bottom - 30; p = (y1 - y0) / len(ROWS)
XP, XN, XB, XA, XC = 30, 68, 252, 826, 932; MW = 410; BL = "#3A6FC4"
with c.group("body"):
    c.text(XP, hy, "Pos", 22, GREY, "m", "m"); c.text(XN, hy, "Supermarket", 22, GREY, "m"); c.text(XB, hy, "Share of sales", 22, GREY, "m"); c.text(XC, hy, "Places moved in a year", 22, GREY, "m", "r")
    for i, (n, v, o) in enumerate(ROWS):
        yc = y0 + (i + .5) * p; d = MOVE[n]; k = GRN if d > 0 else RD if d < 0 else GREY
        if i % 2 == 0: c.rect(0, yc - p / 2, 948, p, BAND)
        c.text(XP, yc + 11, str(i + 1), 30, INK, "b", "m"); c.text(XN, yc + 12, n.replace("'", "’"), 31, INK, "b"); w = MW * v / 28.0; c.rect(XB, yc - p * .28, w, p * .56, k if d else BL); c.text(XB + w + 12, yc + 12, f"{v:.1f}%", 33, INK, "b")
        if d: s = -1 if d > 0 else 1; c.polygon([(XA - 14, yc - s * 12), (XA + 14, yc - s * 12), (XA, yc + s * 13)], k)
        else: c.rect(XA - 13, yc - 3, 26, 6, k)
        c.text(XC, yc + 12, f"{'up' if d > 0 else 'down'} {abs(d)}" if d else "same", 28, k, "b", "r")
    c.rect(0, y0 - 1.5, 948, 3, INK)
c.footer("Lidl has overtaken Morrisons, and Ocado has passed Iceland")
c.source("Source: Worldpanel by Numerator, 8 December 2026 · Great Britain · M&S not included")
c.save(OUT, anim={})
