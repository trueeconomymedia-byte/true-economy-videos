#!/usr/bin/env python3
"""UP-DOWN RUNNING LINE: shared style variant for any series (looks.json shared_style_variants.running_line), approved by the user
7 Dec 2026 (replaces the first, taller 4:5 version the same evening). Reference: videos/running-line-reference-square-2026-12-07.png.
SQUARE 1080x1080 picture: card built at TE_CARD_H=948, headline on ONE line across the full width in smaller type, italic subtitle,
line green where it rises and red where it falls (even weight, small dots), faint green fill under rises, faint red wedge under a dotted
line at the previous peak; axis numbers in full in light grey Inter; each period's change in full as a small figure under its period
name; no floating labels, no end total; small bottom line (22) so the chart is the main focus; source; logo bottom right.
ONLY when the start point means something (start of year, peak/low, policy change, named event) and the subtitle says why; monthly
releases (jobs, CPI, monthly GDP) use 12 months of change columns instead (feedback.md 7 Dec 2026 night).
Edit months / tot / the headline / footer / source for a new topic, then:
  TE_CARD_H=948 TE_BG_RGB=253,252,247 python3 -I make_post_trend_line.py   (copy to /tmp next to te_lib first)
  TE_CARD_H=948 python3 look_options.py fblogo OUT.svg OUT-fbl.svg --seed N; rsvg-convert -w 1000 -b "#FDFCF7" OUT-fbl.svg -o inner.png;
  paste inner.png at (40,40) on a 1080x1080 canvas of (253,252,247) = equal 40 px border. Instagram: ig_fit.py refits it to 4:5."""
import sys; sys.path.insert(0, "/tmp")
from te_lib import *
import te_lib
for k_, w_ in (("lv", "SemiBold"), ("ld", "Medium")): te_lib.fonts[k_] = te_lib._F(te_lib.IF % w_)
VS, DS = 34, 19      # one value size, one description size for every chart label
OUT = "/mnt/user-data/outputs/running-line.svg"
months = ["End of Aug", "September", "October", "November"]
tot = [0, 3, 147, 141]          # running total on latest BLS figures: +3k, +144k, -6k
GF, RF, GD = solid(GREEN, 0.24), solid(RED, 0.32), FAMILIES["green"][2]
c = Card()
_t = "US employers cut 6,000 jobs in November"; _sz = fit("tt", _t, 60, 948); _b1 = math.ceil(_sz * 0.76) + 4
with c.group("title"): c.text(0, _b1, _t, _sz, INK, "tt")
c._ty = _b1
c.subtitle("Running total of US payroll jobs added since the end of August")
T, B = c.top, c.bottom
L, R = 128, 800; top, base = T - 35, B - 80; sc = (base - top) / 160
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
c._fs = 22
with c.group("footer"): c.text(0, H - 40, "September and October were also revised down by 78,000", 22, INK, "b")
c.source("Source: US Bureau of Labor Statistics, 4 Dec 2026 · seasonally adjusted; Nov is a first estimate")
c.save(OUT)
