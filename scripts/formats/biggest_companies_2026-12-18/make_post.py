import sys, os, json, math
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, H0)
from te_lib import *
from data import *
OUT = "/mnt/user-data/outputs/" + os.environ.get("SLUG", "uk-supermarkets") + ".svg"
GRN, RD = "#2E8F6C", "#D94437"; BL = "#3A6FC4"
c = Card(); T1 = "Britain’s biggest supermarkets"; D = 8 + 24
ts = min(72, 948 * .995 / width("tt", T1, 1)); b = D + math.ceil(ts * .76) + 3
with c.group("title"): c.rect(0, 0, 84, 8, INK); c.text(0, b, T1, ts, INK, "tt")
SUB = "Share of grocery sales, 12 weeks to 29 November 2026"
with c.group("title"): c.text(0, b + 46, SUB, 26, GREY, "m")
y0 = b + 46 + 46; y1 = c.bottom - 40; p = (y1 - y0) / len(ROWS); bh = p * .58; BX = 216; CX = 948; MW = CX - BX - 104
with c.group("body"):
    for i, (n, v, o) in enumerate(ROWS):
        yc = y0 + (i + .5) * p; up = v > o
        c.text(0, yc + 10, n.replace("'", "’"), 29, INK, "b"); w = MW * v / 28.0
        c.rect(BX, yc - bh / 2, w, bh, GRN if up else BL); c.text(BX + w + 13, yc + 12, f"{v:.1f}%", 33, INK, "b")
        if up: c.text(BX + w + 13 + width("b", f"{v:.1f}%", 33) + 18, yc + 10, f"up {v-o:.1f} points in a year", 25, GRN, "b")
    c.rect(BX - 3, y0 + 2, 3, y1 - y0 - 4, INK)
c.footer("Of these ten, Lidl and Ocado gained the most share")
c.source("Source: Worldpanel by Numerator, 8 December 2026 · Great Britain · M&S not included")
c.save(OUT, anim={}); print(ts)
