import sys, json, os
sys.path.insert(0, "/tmp")
from te_lib import *
import te_headbar
P = json.load(open("/tmp/work/post.json"))
SLUG = os.environ.get("SLUG", "100-pounds-2000-vs-today")
OUT = os.environ.get("OUTSVG", f"/mnt/user-data/outputs/{SLUG}.svg")
cost = P["cost_of_2000_100"]; keys = list(cost)
now = cost["2026-11"]
assert f"{now:.2f}" == "198.76" and f"{cost['2020']:.2f}" == "149.52" and f"{cost['2010']:.2f}" == "122.97"
half = (now - cost["2020"]) / (now - 100); assert 0.49 < half < 0.51

L1 = os.environ.get("T1", "£100 of shopping in 2000"); L2 = os.environ.get("T2", "now costs £199")
SUB = "What the same shopping costs each year by the UK consumer price index · yearly average, Nov for 2026"
c = Card()
# ---- headline with the approved headline bar (left thin bar, 34 px gap at 1080 -> scaled to the 948 card)
shape = os.environ.get("HEADBAR", "left_thin_34"); sp = te_headbar.spec(shape, 948)
TX = sp["t"] + sp["gap"] if sp["kind"] == "left" else 0
size = min(60.0, (948 - TX) / width("tt", L1, 1), (948 - TX) / width("tt", L2, 1))
b1 = math.ceil(size * 0.76) + 10 + (0 if sp["kind"] == "left" else sp["t"] + 26); pitch = size * 1.05
with c.group("title"):
    if sp["kind"] == "left": c._o(te_headbar.svg(shape, X0, b1 - size * 0.72, b1 + pitch + size * 0.08, 948))
    else: c._o(te_headbar.svg(shape, X0, b1 - size * 0.76 - 26 * 948 / 1080 - sp["t"], card_w=948))
    c.text(X0 + TX, b1, L1, size, INK, "tt"); c.text(X0 + TX, b1 + pitch, L2, size, INK, "tt")
    c.text(X0 + TX, b1 + pitch + 40, SUB, fit("m", SUB, 24, CW - TX), GREY, "m")
top = b1 + pitch + 40 + 74
BL, RD = BLUE, RED
RED_D, BLUE_D = "#9F130E", "#17458F"
with c.group("key"):
    kx = X0 + TX; ky = top
    c.rect(kx, ky - 20, 24, 24, BL); c.text(kx + 34, ky, "the £100 it cost in 2000", 24, INK, "sb")
    kx2 = kx + 34 + width("sb", "the £100 it cost in 2000", 24) + 46
    c.rect(kx2, ky - 20, 24, 24, RD); c.text(kx2 + 34, ky, "extra it costs now as prices rose", 24, INK, "sb")
x0 = X0 + 64; x1 = 948; y0 = top + 80; y1 = c.bottom - 60; VMAX = 200.0
Y = lambda v: y1 - (y1 - y0) * v / VMAX
n = len(keys); slot = (x1 - x0) / n; bw = slot * 0.62
with c.group("grid"):
    for v in (50, 100, 150, 200): c.line(x0, Y(v), x1, Y(v), "#D5CDBD", 1.6, "2 9")
with c.group("body"):
    for i, k in enumerate(keys):
        bx = x0 + i * slot + (slot - bw) / 2; v = cost[k]
        c.rect(bx, Y(100), bw, y1 - Y(100), BL)
        if v > 100.0001: c.rect(bx, Y(v), bw, Y(100) - Y(v), RD)
    c.rect(x0, y1 - 2, x1 - x0, 4, INK)
    c.line(x0, Y(100), x1, Y(100), INK, 2.5, "3 7")
with c.group("labels"):
    for v in (0, 50, 100, 150, 200): c.text(x0 - 12, Y(v) + 8, f"£{v}", 22, GREY, "sb", "r")
    def cx(k): return x0 + keys.index(k) * slot + slot / 2
    for k in ("2000", "2005", "2010", "2015", "2020"):
        c.rect(cx(k) - 1, y1 + 2, 2, 9, GREY); c.text(cx(k), y1 + 38, k, 22, GREY, "sb", "m")
    c.rect(cx("2026-11") - 1, y1 + 2, 2, 9, GREY); c.text(x1, y1 + 38, "Nov 2026", 22, INK, "b", "r")
    for k, lab, col in (("2000", "£100", BLUE_D), ("2010", "£123", INK), ("2020", "£150", INK)):
        c.text(cx(k) + (bw / 2 if k != "2000" else 0), Y(cost[k]) - 14, lab, 30, col, "b", "r" if k != "2000" else "m")
    c.text(x1, Y(now) - 16, "£198.76", 40, RED_D, "b", "r")
c.footer("About half of the rise came after 2020: £150 then, £199 now")
c.source("Source: ONS consumer price index (CPI, series D7BT), released 16 Dec 2026")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO"))
print({"now": now, "y2020": cost["2020"], "half_since_2020": round(half * 100, 1)})
