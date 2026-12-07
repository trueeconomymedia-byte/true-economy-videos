#!/usr/bin/env python3
"""UP-DOWN RUNNING LINE: shared style variant for any series (looks.json shared_style_variants.running_line), approved by the user 7 Dec 2026 on the US jobs November post (reference picture:
videos/trend-us-jobs-november-2026-12-07-v12-fb.png). Running-total line: green line + faint green fill under rises, red line + faint red
wedge (under a dotted line at the previous peak) for falls, even line weight, small dots; Inter labels; axis numbers written in full in light
grey; each month's change as a small figure under its month name (green up, red down); no end-total label; serif statement headline,
italic subtitle, one-line footer, source, logo bottom right. Edit months / tot / title / footer / source for a new topic.
Run: TE_BG_RGB=253,252,247 python3 -I scripts/make_post_trend_line.py (copy to /tmp with te_lib first, as recipe_card.md step 0)."""
import sys; sys.path.insert(0, "/tmp")
from te_lib import *
import te_lib
for k_, w_ in (("lv", "SemiBold"), ("ld", "Medium")): te_lib.fonts[k_] = te_lib._F(te_lib.IF % w_)
VS, DS = 34, 19      # one value size, one description size for every chart label
OUT = "/mnt/user-data/outputs/us-jobs-nov-2026-line2.svg"
months = ["End of Aug", "September", "October", "November"]
tot = [0, 3, 147, 141]          # running total on latest BLS figures: +3k, +144k, -6k
GF, RF, GD = solid(GREEN, 0.24), solid(RED, 0.32), FAMILIES["green"][2]
c = Card()
c.title("US employers cut", "6,000 jobs in November")
c.subtitle("Running total of US payroll jobs added since the end of August")
T, B = c.top, c.bottom
L, R = 128, 800; top, base = T - 10, B - 120; sc = (base - top) / 160
xs = [L + i * (R - L) / 3 for i in range(4)]; ys = [base - v * sc for v in tot]
with c.group("body"):
    for v in (40, 80, 120):
        y = base - v * sc; c.line(L, y, 948, y, "#CFC8B8", 2, "2 9")
    for v in (0, 40, 80, 120, 160): c.text(L - 16, base - v * sc + 8, "0" if v == 0 else f"{v},000", 20, "#8A847A", "ld", "r")
    c.polygon([(xs[0], base), (xs[0], ys[0]), (xs[1], ys[1]), (xs[1], base)], GF)
    c.polygon([(xs[1], base), (xs[1], ys[1]), (xs[2], ys[2]), (xs[2], base)], GF)
    c.polygon([(xs[2], ys[2]), (xs[3], ys[2]), (xs[3], ys[3])], RF)
    c.line(xs[2], ys[2], xs[3] + 40, ys[2], RED, 2, "4 6")
    c.polyline([(x, y) for x, y in zip(xs[:3], ys[:3])], GREEN, 5, "none")
    c.polyline([(xs[2], ys[2]), (xs[3], ys[3])], RED, 5, "none")
with c.group("toplabels"):
    c.line(L, base, 948, base, INK, 4)
    for x, m in zip(xs, months): c.text(x, base + 38, m, 21, "#8A847A", "ld", "m")
    for x, v, col in zip(xs[1:], ("+3,000", "+144,000", "−6,000"), (GREEN, GREEN, RED)): c.text(x, base + 72, v, 24, col, "lv", "m")
    for x, y in zip(xs[1:3], ys[1:3]): c.circle(x, y, 7, GREEN)
    c.circle(xs[3], ys[3], 7, RED)
    def lab(x, y, v, d, col, anchor="m"):
        c.text(x, y, v, VS, col, "lv", anchor)
        if d: c.text(x, y + 26, d, DS, col, "ld", anchor)
c.footer("September and October were also revised down by 78,000")
c.source("Source: US Bureau of Labor Statistics, 4 Dec 2026 · seasonally adjusted; Nov is a first estimate")
c.save(OUT)
