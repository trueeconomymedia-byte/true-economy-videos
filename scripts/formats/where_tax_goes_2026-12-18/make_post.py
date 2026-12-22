#!/usr/bin/env python3
"""Where does the tax go: UK, Budget 2026 forecast for 2027-28, pence per GBP1 raised (jellyfish flow, series default).
usage: [look env] python3 make_post.py OUT.svg"""
import sys; sys.path.insert(0, "/tmp"); sys.path.insert(0, "/tmp/tev/scripts")
from te_lib import *
OUT = sys.argv[1]
rec, tme, bor = 1392.02, 1504.01, 111.98           # OBR Oct 2026, aggregates table 6.5 / 6.1
assert abs(rec + bor - tme) < 0.05
# HM Treasury, Budget 2026, Chart C.2 (GBP bn)
SP, PSS, HE, TR, ED, DE, HO, PO, OT, IN, DI = 430, 60, 309, 69, 153, 98, 53, 65, 58, 56, 155
outs = [("Pensions", "and benefits", SP, BLUE, None), ("Health", "", HE, BLUE_L, None), ("Education", "", ED, PLUM, None),
        ("Debt", "interest", DI, YEL, None), ("Defence", "", DE, NAVY, None),
        ("Everything else", "transport, police,", PSS + TR + HO + PO + OT + IN, TAUPE, "housing, social care")]
tot = sum(o[2] for o in outs); assert abs(tot - tme) < 3
p = [round(o[2] / rec * 100) for o in outs]; print(p, sum(p), round(tme/rec*100, 2), round(bor/rec*100, 2)); assert sum(p) == 108
c = Card(); c.title("For every £1 the UK government", "raises, it plans to spend £1.08", accent="none")
c.subtitle("UK public finances, 2027-28 forecast · £1,392bn in, £1,504bn out")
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
    c.text(xt + wt / 2, y0 - 42, "£1.00", 46, GREEN, "b", "m"); c.text(xt + wt / 2, y0 - 14, "raised in tax and other income", 23, INK, "m", "m")
    c.text(xbr + wb / 2, y0 - 42, "+8p", 46, RED, "b", "m"); c.text(xbr + wb / 2, y0 - 14, "borrowed", 23, INK, "m", "m")
    c.text(xs0 - 18, y1 + 12, "£1.08", 42, INK, "b", "r"); c.text(xs0 - 18, y1 + 40, "spent", 23, INK, "m", "r")
    for o, x, w, cc in zip(outs, ox, ow, p):
        m = x + w / 2
        if o[4]: m = 948 - 88
        m = max(m, 62)
        c.text(m, y3 + EB + 46, f"{cc}p", 44, INK, "b", "m"); c.text(m, y3 + EB + 76, o[0], 24, INK, "sb", "m")
        if o[1]: c.text(m, y3 + EB + 102, o[1], 24 if not o[4] else 20, INK if not o[4] else GREY, "sb" if not o[4] else "m", "m")
        if o[4]: c.text(m, y3 + EB + 125, o[4], 20, GREY, "m", "m")
c.footer("The extra 8p on every £1 is borrowed")
c.source("Source: HM Treasury, Budget 2026; OBR · 2027-28 forecast")
c.save(OUT)
