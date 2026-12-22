import sys, json, os
sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_lib import *
from data import ROWS, RATIO, EURUSD, EURGBP
K = EURGBP / EURUSD                                             # v3 (user 16 Dec): pounds, ECB rates 7 Dec
ROWS = [(n, l * K, t * K, c) for n, l, t, c in ROWS]
STOPS = [(.30, "#F5E3B5"), (.48, "#E8B83A"), (.66, "#DD7F2E"), (.86, "#D94437"), (1.0, "#9F130E")]   # heat scale by value, dark = dearest
def heat(v):
    for (a, x), (b, y) in zip(STOPS, STOPS[1:]):
        if v <= b + 1e-9:
            f = (v - a) / (b - a); return "#" + "".join("%02X" % round(int(x[i:i+2], 16) * (1 - f) + int(y[i:i+2], 16) * f) for i in (1, 3, 5))
SLUG = os.environ.get("SLUG", "petrol-tank-by-country"); OUT = f"/mnt/user-data/outputs/{SLUG}.svg"
BF = float(os.environ.get("BARFRAC", "0.56")); TAKE = os.environ.get("NOTAKE") is None
SUB = "Price of 50 litres in pounds, tax included, 7 December 2026"
c = Card()
if os.environ.get("NOTITLE"): c.title(" ", " ")
else:
    T1 = "Cost of a tank of petrol by country"; ts = min(66, 948 * .995 / width("tt", T1, 1)); D = 8 + 30; b = D + math.ceil(ts * .76) + 3      # v2 (user 16 Dec): chart-style title, one line
    with c.group("title"): c.rect(0, 0, 84, 8, INK); c.text(0, b, T1, ts, INK, "tt"); c.text(0, b + 50, SUB, 25, GREY, "m")
    c.top = b + 50 + 52 + 48
if os.environ.get("NOTITLE"): c.subtitle(SUB)
y0 = c.top - 52; y1 = c.bottom - (30 if TAKE else 6); pitch = (y1 - y0) / len(ROWS); bh = pitch * BF
BX = 238; MW = 948 - BX - 96; top = ROWS[0][2]
with c.group("body"):
    for i, (n, l, t, code) in enumerate(ROWS):
        yc = y0 + (i + .5) * pitch
        c.flag(21, yc, 20, code); c.text(54, yc - 1, n, 27, INK, "b"); c.text(54, yc + 23, f"£{l:.2f} a litre", 19, GREY, "m")
        col = heat(t / top); print(n, f"{l:.3f} {t:.2f}", col)
        w = MW * t / top; c.rect(BX, yc - bh / 2, w, bh, col); c.text(BX + w + 13, yc + 12, f"£{t:.0f}", 35, INK, "b")
    c.rect(BX - 3, y0 + pitch * (1 - BF) / 2 - 12, 3, y1 - y0 - pitch * (1 - BF) + 24, INK)
if TAKE: c.footer(f"The Dutch pay 2.5 times the US price for the same tank")
assert 2.45 <= RATIO < 2.55
c.source("Sources: European Commission, UK DESNZ, Japan METI, US EIA, ECB · standard grade")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO")); print(OUT)
