#!/usr/bin/env python3
"""How credit card minimum payments work. usage: [look env] python3 make_post.py OUT.svg"""
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "/tmp/tev/scripts"]
from te_lib import *; from data import *
c = Card(); c.title("How credit card", "minimum payments work", accent="none")
c.subtitle("A £1,000 debt at 21.48%, the UK average rate, with no new spending")
c.anim["vflow"] = []; EB = 14; T, Bm = c.top, c.bottom; h = Bm - T; print("top", T, "bottom", Bm)
def vrib(ys, a0, a1, yd, b0, b1, col, op):
    c.anim["vflow"].append([ys, a0, a1, yd, b0, b1, col]); ym = (ys + yd) / 2
    c._o(f'<path d="M{a0:.1f},{ys:.1f} C{a0:.1f},{ym:.1f} {b0:.1f},{ym:.1f} {b0:.1f},{yd:.1f} L{b1:.1f},{yd:.1f} C{b1:.1f},{ym:.1f} {a1:.1f},{ym:.1f} {a1:.1f},{ys:.1f} Z" fill="{solid(col, op)}"/>')
y1 = T - 26; ybar = y1 + 126; yend = ybar + h * (.34 if H > 1250 else .29); k = 760 / P1; xs = (948 - 760) / 2; wi, wd = I1 * k, D1 * k
y2 = yend + 168; bh = 66; b1 = y2 + 80; b2 = b1 + bh + 76; ks = 948 / TM
with c.group("body"):
    vrib(ybar + EB, xs, xs + wi, yend, 0, wi, RED, .34); vrib(ybar + EB, xs + wi, xs + 760, yend, 948 - wd, 948, BLUE, .34)
    c.rect(xs, ybar, wi, EB, RED); c.rect(xs + wi, ybar, wd, EB, BLUE)
    c.rect(0, yend, wi, EB, RED); c.rect(948 - wd, yend, wd, EB, BLUE)
    for y, i in ((b1, IM), (b2, IF)): c.rect(0, y, 1000 * ks, bh, BLUE); c.rect(1000 * ks, y, i * ks, bh, RED)
with c.group("toplabels"):
    c.text(0, y1 + 14, "1. The first month", 32, INK, "b"); c.text(474, ybar - 47, "£28 minimum payment", 36, INK, "b", "m"); c.text(474, ybar - 17, "the month’s interest plus 1% of the debt", 23, INK, "sb", "m")
    c.text(wi / 2, yend + 62, "£18 is interest", 38, RED, "b", "m"); c.text(wi / 2, yend + 93, "kept by the card company", 23, INK, "sb", "m")
    m = 948 - wd / 2; c.text(m, yend + 62, "£10 off debt", 38, BLUE, "b", "m"); c.text(m, yend + 93, "£990 still to pay", 23, INK, "sb", "m")
    c.text(0, y2 + 6, "2. Paying it all off", 32, INK, "b")
    for y, i, a, t in ((b1, IM, "Minimum only: 19 years", TM), (b2, IF, "£28 every month: under 5 years", TF)):
        c.text(0, y - 14, a, 26, INK, "sb"); c.text(t * ks, y - 14, f"£{t:,.0f} paid", 26, INK, "b", "r") if i == IM else c.text(t * ks + 14, y + bh * .64, f"£{t:,.0f} paid", 26, INK, "b")
        c.text(18, y + bh * .65, "£1,000 debt", 25, "#FFFFFF", "b"); c.text(1000 * ks + 18, y + bh * .65, f"£{i:,.0f} interest", 25, "#FFFFFF", "b")
print("strip end", b2 + bh, "limit", Bm)
c.footer("The minimum shrinks as the debt does, so it takes 19 years to clear")
c.source("Source: Bank of England, Oct 2026; our calculation, £5 lowest payment")
c.save(sys.argv[1])
