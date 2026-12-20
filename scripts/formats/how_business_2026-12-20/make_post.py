#!/usr/bin/env python3
"""20 Dec 2026 how_business: the BBC's money in vs money out, year to March 2026 (whole BBC Group). make_post.py OUT.svg
BBC Annual Report 2025/26: income note B1 (licence fee 3,879; PSB other income 381; Commercial 2,155 less eliminations 453 = 1,702); public service spending p.62 (4,515, includes 46 reported outside
operating costs, e.g. lease interest); commercial operating costs 2,015 less eliminations 438 = 1,577."""
import sys; sys.path.insert(0, "/tmp"); sys.path.insert(0, "/tmp/tev/scripts")
from te_lib import *
OUT = sys.argv[1]
LF, OTH, COM = 3879, 381, 2155 - 453; INC = LF + OTH + COM; assert INC == 5962
CC = 2015 - 438; PSB = 4515; SPEND = PSB + CC; assert CC == 1577 and PSB - 46 + CC == 6046 and SPEND == 6092
GAP_ = SPEND - INC; assert GAP_ == 130
ins = [("TV licence fee", LF, BLUE), ("BBC Studios", COM, PLUM), ("Grants and other", OTH, GREEN), ("Shortfall", GAP_, RED)]
SAND_ = "#D9CFBF"
outs = [("TV programmes", 1829, NAVY), ("Commercial arm costs", CC, PLUM), ("Broadcasting and delivery", 608, BLUE_L), ("Radio and audio", 553, GREEN), ("Overheads and support", 501, TAUPE),
        ("World Service", 178 + 137, ORANGE), ("Earning other income", 226, GREEN_L), ("Collecting the licence fee", 190, BLUE), ("Websites and apps", 168, YEL), ("S4C and everything else", 98 + 9 + 18, SAND_)]
assert sum(o[1] for o in outs) == SPEND
assert round(LF / INC * 100) == 65
c = Card(); c.title("The TV licence brings in", "65% of the BBC's money", accent="none"); c.subtitle("Money in and money out, whole BBC, year to March 2026, £ million")
T, Bm = c.top - 8, c.bottom - 6; GR = 21.5; k = (Bm - T - 34 - GR * 9) / SPEND; c.anim["flow"] = c.anim.get("flow", []); EB = 14
xm, xr = 372, 604; mid = (T + 34 + Bm) / 2; mt = mid - SPEND * k / 2
gl = (Bm - T - 34 - SPEND * k - 34) / 3
op = {NAVY: .25, BLUE_L: .62, TAUPE: .4, PLUM: .32, YEL: .42, GREEN_L: .7, RED: .38, ORANGE: .4, SAND_: .8}
with c.group("body"):
    y = T + 34; yy = mt; L_ = []
    for n, v, col in ins: c.ribbon(EB, y, y + v * k, xm, yy, yy + v * k, col, op.get(col, .34)); c.rect(0, y, EB, v * k, col); L_.append(y + v * k / 2); y += v * k + gl; yy += v * k
    y = T + 34; yy = mt; R_ = []
    for n, v, col in outs: c.ribbon(xm + EB, yy, yy + v * k, xr, y, y + v * k, col, op.get(col, .34)); c.rect(xr, y, EB, v * k, col); R_.append(y + v * k / 2); y += v * k + GR; yy += v * k
    c.rect(xm, mt, EB, SPEND * k, INK)
with c.group("toplabels"):
    c.text(0, T + 14, f"In: £{INC:,}m", 29, INK, "b"); c.text(948, T + 14, f"Out: £{SPEND:,}m", 29, INK, "b", "r")
    m = L_[0]; c.text(34, m - 8, "65%", 84, INK, "b"); c.text(34, m + 34, "TV licence fee", 31, INK, "b"); c.text(34, m + 68, f"£{LF:,}m", 28, INK, "m")
    m = L_[1]; c.text(34, m - 2, "29%", 50, INK, "b"); c.text(34, m + 30, "Commercial arm", 26, INK, "b"); c.text(34, m + 58, f"mostly BBC Studios, £{COM:,}m", 22, INK, "m")
    m = L_[2]; c.text(34, m + 6, f"6% grants and other, £{OTH}m", 20.5, INK, "b")
    m = L_[3]; c.text(0, m + GAP_ * k / 2 + 25, f"£{GAP_}m shortfall", 24, RED, "b")
    for (n, v, col), y in zip(outs, R_):
        x = xr + EB + 14
        if v * k > 60: z = 42 if v > 1000 else 31; c.text(x, y - 1, f"£{v:,}m", z, INK, "b"); c.text(x, y + 29, n, fit("sb", n, 26, 948 - x), INK, "sb")
        else: t = f"£{v}m"; c.text(x, y + 8, t, 24, INK, "b"); c.text(x + 80, y + 8, n, fit("sb", n, 22, 948 - x - 80), INK, "sb")
c.footer("It spent £130m more than it brought in")
c.source("Source: BBC Annual Report and Accounts 2025/26")
c.save(OUT); print("k", k, "gaps", gl, "T/B", T, Bm)
