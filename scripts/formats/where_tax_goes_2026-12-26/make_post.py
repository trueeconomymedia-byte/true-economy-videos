#!/usr/bin/env python3
"""Where does the tax go: Canada, federal government 2025-26 actual, cents per C$1 raised (jellyfish flow, series default).
usage: [look env] python3 make_post.py OUT.svg"""
import sys; sys.path.insert(0, "/tmp"); sys.path.insert(0, "/tmp/tev/scripts")
from te_lib import *
OUT = sys.argv[1]
sys.path.insert(0, "/tmp/tev/scripts/formats/where_tax_goes_2026-12-26")
from data import REC as rec, TME as tme, BOR as bor, OUT6, P
cols = [BLUE, NAVY, YEL, BLUE_L, PLUM, TAUPE]
L2 = {"Payments to people": ("Payments", "to people"), "Running government": ("Running", "government"), "Transfers to provinces": ("Transfers to", "provinces"),
      "Other grants and transfers": ("Other grants", "and transfers"), "Debt interest": ("Debt", "interest"), "Everything else": ("Other", "costs")}
outs = [(L2[n][0], L2[n][1], v, col, n == "Everything else") for (n, v), col in zip(OUT6, cols)]
tot = sum(o[2] for o in outs); assert abs(tot - tme) < .2
p = [P(o[2]) for o in outs]; print(p, sum(p)); assert sum(p) == 107
c = Card(); c.title("For every $1 Canada\u2019s government", "raised, it spent $1.07", accent="none")
c.subtitle("Canada\u2019s federal finances, 2025-26 · C$526bn in, C$566bn out")
k = 4.3; EB = 14; c.anim["vflow"] = []
def vrib(ys, a0, a1, yd, b0, b1, col):
    op = {NAVY: 0.22, BLUE_L: 0.62, TAUPE: 0.38, PLUM: 0.30, YEL: 0.40}.get(col, 0.30)
    c.anim["vflow"].append([ys, a0, a1, yd, b0, b1, col]); ym = (ys + yd) / 2
    c._o(f'<path d="M{a0:.1f},{ys:.1f} C{a0:.1f},{ym:.1f} {b0:.1f},{ym:.1f} {b0:.1f},{yd:.1f} L{b1:.1f},{yd:.1f} C{b1:.1f},{ym:.1f} {a1:.1f},{ym:.1f} {a1:.1f},{ys:.1f} Z" fill="{solid(col, op)}"/>')
T = c.top; y0 = T + 44; y1 = y0 + 220; y3 = c.bottom - 146
wt, wb = 100 * k, bor / rec * 100 * k; sg = 46
ws = wt + wb; xs0 = (948 - ws) / 2
xt = xs0 - sg / 2; xbr = xt + wt + sg
scale = ws / tot                                    # rounding in the Treasury chart (1,506 vs 1,504) absorbed so the ribbons fill the bar exactly
ow = [o[2] * scale for o in outs]; GAP = (946 - sum(ow) - 14) / (len(outs) - 1); x = 1; ox = []
for i, w in enumerate(ow): ox.append(x); x += w + GAP + (14 if i == 4 else 0)
with c.group("body"):
    vrib(y0 + EB, xt, xt + wt, y1, xs0, xs0 + wt, GREEN); vrib(y0 + EB, xbr, xbr + wb, y1, xs0 + wt, xs0 + ws, RED)
    cx = xs0
    for o, x, w in zip(outs, ox, ow): vrib(y1 + EB, cx, cx + w, y3, x, x + w, o[3]); cx += w
    c.rect(xt, y0, wt, EB, GREEN); c.rect(xbr, y0, wb, EB, RED)
    c.rect(xs0, y1, wt, EB, GREEN); c.rect(xs0 + wt, y1, wb, EB, RED)
    for o, x, w in zip(outs, ox, ow): c.rect(x, y3, w, EB, o[3])
with c.group("toplabels"):
    c.text(xt + wt / 2, y0 - 42, "$1.00", 46, GREEN, "b", "m"); c.text(xt + wt / 2, y0 - 14, "raised in tax and other income", 23, INK, "m", "m")
    c.text(xbr + wb / 2, y0 - 42, "+7¢", 46, RED, "b", "m"); c.text(xbr + wb / 2, y0 - 14, "borrowed", 23, INK, "m", "m")
    c.text(xs0 - 18, y1 + 12, "$1.07", 42, INK, "b", "r"); c.text(xs0 - 18, y1 + 40, "spent", 23, INK, "m", "r")
    for o, x, w, cc in zip(outs, ox, ow, p):
        m = x + w / 2
        if o[4]: m = 948 - 50
        m = max(m, 62)
        c.text(m, y3 + EB + 46, f"{cc}¢", 44, INK, "b", "m"); c.text(m, y3 + EB + 76, o[0], 24, INK, "sb", "m")
        c.text(m, y3 + EB + 102, o[1], 24, INK, "sb", "m")
c.footer("The extra 7¢ on every $1 was borrowed")
c.source("Source: Government of Canada, Annual Financial Report 2025-26 · actual")
c.save(OUT)
