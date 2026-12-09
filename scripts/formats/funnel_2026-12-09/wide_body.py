#!/usr/bin/env python3
"""Facebook picture of the Dollar General funnel, stretched to the full picture width (user 9 Dec 2026: 'stretch this one out for the
Facebook version'). Same funnel, colours, labels and numbers as the renderer's finished frame; only the geometry is wider."""
import sys, random, subprocess, math, os
NOT = os.environ.get('NOTITLE') == '1'; FOOT = os.environ.get('FOOT', 'divider'); OUT = os.environ.get('OUT', '/tmp/drafts/body')
sys.path.insert(0, "/tmp/tev/scripts")
from te_footer import footer
C = dict(blue='#3670D0', lblue='#B3CDEC', red='#D94437', lred='#F2C4BC', gold='#F0C33A', lgold='#FBE3A0', dgold='#E0A800', ink='#161616')
BG = "#FAF8F0"; W, H = 1080, int(os.environ.get("HH", 1350))
REV, COGS, GP, SGA, PBT, TAX, NI, INT = 11.132533, 7.731489, 3.401044, 2.924508, 0.434335, 0.106384, 0.327951, 0.042201
SEG = [("$9.2B", "Consumables", 9.246374), ("$1.9B", "Other", 1.886159)]
SRC = "Source: Dollar General Q3 2026 results (13 weeks to 30 Oct 2026), GAAP"
rnd = random.Random(20261209); o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def T(x, y, s, size, fill, anchor="start", w=800, fam="Inter"):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{s.replace("&", "&amp;")}</text>')
def sm(t): return t * t * (3 - 2 * t)
def ribbon(a0, a1, y0, b0, b1, y1, fill, dash, n):
    m = (y0 + y1) / 2
    o.append(f'<path d="M{a0:.1f},{y0} C{a0:.1f},{m} {b0:.1f},{m} {b0:.1f},{y1} L{b1:.1f},{y1} C{b1:.1f},{m} {a1:.1f},{m} {a1:.1f},{y0} Z" fill="{fill}"/>')
    for _ in range(n):            # static flow dashes, as in the video's finished frame
        t = 0.06 + 0.86 * rnd.random(); u = 0.12 + 0.76 * rnd.random(); L = 0.035 + 0.03 * rnd.random()
        def pt(t):
            s = sm(t); xa = a0 + (b0 - a0) * s; xb = a1 + (b1 - a1) * s
            return xa + (xb - xa) * u, y0 + (y1 - y0) * t
        (x1, yy1), (x2, yy2) = pt(t), pt(min(0.97, t + L))
        if any(bx0 - 8 < xx < bx1 + 8 and by0 - 8 < yy < by1 + 8 for (bx0, by0, bx1, by1) in AVOID for xx, yy in ((x1, yy1), (x2, yy2))): continue
        o.append(f'<line x1="{x1:.1f}" y1="{yy1:.1f}" x2="{x2:.1f}" y2="{yy2:.1f}" stroke="{dash}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
def bar(x0, x1, y, f): o.append(f'<rect x="{x0:.1f}" y="{y}" width="{max(x1-x0,2):.1f}" height="14" fill="{f}"/>')

# headline (renderer title font + wording), centred
for i, l in ([] if NOT else enumerate(["Dollar General kept 3¢", "of every $1 it made"])):
    T(W / 2, 128 + i * 92, l, 84, C['ink'], "middle", 700, "Liberation Serif")
MX0, MX1, YT, Y0 = 60, 1020, 268, int(os.environ.get('Y0', 500))
AVOID = [(80, 290, 270, 372), (900, 290, 1012, 352)]
L, WMAX = 290, 540; k = WMAX / REV; RX = 640; DY = int(os.environ.get('DY', 205)); BAR = 14
# mouth
xt, xb = MX0, L
for i, (v, nm, val) in enumerate(SEG):
    wt = (MX1 - MX0) * val / REV; wb = WMAX * val / REV; g1 = 3 if i else 0; g2 = 3 if i < len(SEG) - 1 else 0
    ribbon(xt + g1, xt + wt - g2, YT + BAR, xb + g1 / 2, xb + wb - g2 / 2, Y0, C['lblue'], C['blue'], 70 if i == 0 else 16)
    bar(xt + g1, xt + wt - g2, YT, C['blue'])
    if i == 0: T(xt + 34, YT + 66, v, 50, C['blue']); T(xt + 34, YT + 98, nm, 26, C['ink'], w=600)
    else: T(xt + wt - 16, YT + 56, v, 32, C['blue'], "end"); T(xt + wt - 16, YT + 80, nm, 20, C['ink'], "end", 600)
    xt += wt; xb += wb
bar(L, L + WMAX, Y0, C['blue'])
def stage(y, big, a, b=None, c=None):
    T(L - 16, y + 20, big, 46, C['blue'], "end"); T(L - 16, y + 52, a, 23, C['ink'], "end", 600)
    if b: T(L - 16, y + 80, b, 21, C['ink'], "end", 500)
    if c: T(L - 16, y + 104, c, 17, C['blue'], "end", 600)
stage(Y0, "$11.1B", "Revenue")
steps = [(COGS, GP, "Cost of goods sold", "Gross profit", "31¢ per $1", None, "$3.4B"),
         (GP - PBT, PBT, "Stores, staff & admin", "Profit before tax", "4¢ per $1", "−$42M interest", "$434M"),
         (TAX, NI, "Tax", None, None, None, None)]
amts = ["−$7.7B", "−$2.9B", "−$106M"]
cur1 = L + WMAX; y0 = Y0
for j, (w_amt, val, name, st, share, note, big) in enumerate(steps):
    y1 = y0 + DY; final = j == len(steps) - 1; w = w_amt * k; nxt = cur1 - w
    ribbon(L, nxt, y0 + BAR, L, L + val * k, y1, C['lgold'] if final else C['lblue'], '#C89B12' if final else C['blue'], max(2, int((nxt - L) / 12)))
    red_amt = SGA if j == 1 else w_amt                       # the red bar is the cost itself (interest shown as a note)
    E0, E1, ey = RX, RX + red_amt * k, y0 + int(DY * 0.8)
    ribbon(nxt, cur1, y0 + BAR, E0, E1, ey, C['lred'], C['red'], max(1, int(w / 10)))
    bar(E0, E1, ey, C['red']); T(RX, ey + 56, amts[j], 46, C['red']); T(RX, ey + 84, name, 22, C['ink'], w=600)
    if not final: bar(L, L + val * k, y1, C['blue']); stage(y1, big, st, share, note)
    else: bar(L, L + val * k, y1, C['dgold'])
    cur1 = L + val * k; y0 = y1
# the kept amount, labelled like the other stages, in gold (user 9 Dec 2026)
T(L - 16, y0 + 20, "$328M", 46, C['dgold'], "end"); T(L - 16, y0 + 52, "Profit kept", 23, C['ink'], "end", 600)
T(L - 16, y0 + 80, "3¢ per $1", 21, C['ink'], "end", 500)
if FOOT == "src": T(60, H - 40, SRC, 16, "#5A554B", w=400)
elif FOOT != "none": svg, _ = footer(FOOT, 60, W - 60, H - 34, SRC, h=40, size=16, bleed_right=W); o.append(svg)
OFF = 236 if NOT else 0
p = OUT + ".svg"
open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H-OFF}"><rect width="{W}" height="{H-OFF}" fill="{BG}"/><g transform="translate(0,{-OFF})">' + "".join(o[1:]) + "</g></svg>")
subprocess.run(["rsvg-convert", "-w", "2160", p, "-o", OUT + ".png"], check=True)
print("ok", OUT)
