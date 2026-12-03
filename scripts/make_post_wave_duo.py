import sys, math; sys.path.insert(0, "/tmp")
from te_lib import *
END_B, END_S = 1000 * (1 + 6099294 / 100), 1000 * (1 + 46061 / 100)     # Berkshire 2025 Annual Report, overall gain 1964-2025
c = Card()
L1, L2, MK = "Warren Buffett's Berkshire Hathaway", "vs the S&P 500", "Warren Buffett's"
size = min(60.0, 948 / width("cb", L1, 1)); b1 = math.ceil(size * 0.76) + 4; pitch = size * 1.05
with c.group("title"):
    i = L1.index(MK); wp = width("cb", L1[:i], size); wn = width("cb", MK, size)
    c.rect(wp - 6, b1 - size * 0.74, wn + 12, size * 0.96, YEL, 1, 3)        # full-height gold highlight (news look)
    c.text(0, b1, L1, size, INK, "cb"); c.text(0, b1 + pitch, L2, size, INK, "cb")
    c.text(0, b1 + pitch + 40, "$1,000 put into each at the end of 1964", 22, GREY, "m")
    c.text(0, b1 + pitch + 68, "and what it was worth in 2025 · width = money", 22, GREY, "m")
L2w = width("cb", L2, size)
NW, GR = 16, 6
yb = 1150                                   # bottom of both stacks (bottom-aligned)
yt = b1 + pitch + 22                        # top of the 2025 stack: beside headline line 2 (right of it)
k = (yb - GR - yt) / (END_B + END_S)        # ONE scale for both columns
hB, hS = END_B * k, END_S * k
# user 3 Dec: chart stretched so the labels touch the safe-zone edges (x 0 and 948)
XL = math.ceil(max(width("b", t, 20) for t in ("Berkshire", "S&P 500")) + 10)
import os
RIGHT = int(os.environ.get("RIGHT", "948"))      # 872 for the TikTok copy: everything stays left of the TikTok button column
XR = math.floor(RIGHT - max(max(width("b", t, 22) for t in ("Berkshire", "Hathaway", "S&P 500")), max(width("m", t, 18) for t in ("19.7% a year", "10.5% a year"))) - 12 - NW)
print("XL", XL, "XR", XR)
assert XR > L2w + 40, (XR, L2w)
# 2025 stack: Berkshire on top, S&P 500 below, bottom-aligned
R_B = (yt, yt + hB); R_S = (yb - hS, yb)
# 1964 stack: $1,000 each = far below 1 px at this scale; drawn as 3 px marks so the start is visible, spaced for labels
h0 = 3
L_B = (yb - 40 - h0, yb - 40); L_S = (yb - h0, yb)
BR, SB = RED, BLUE
with c.group("body"):
    c.ribbon(XL + NW, L_B[0], L_B[1], XR, R_B[0], R_B[1], BR, 0.6, True)      # Berkshire (focal, red, drawn first = behind)
    c.ribbon(XL + NW, L_S[0], L_S[1], XR, R_S[0], R_S[1], SB, 0.6, True)
    c.rect(XL, L_B[0], NW, h0, BR); c.rect(XL, L_S[0], NW, h0, SB)
    c.rect(XR, R_B[0], NW, hB, BR); c.rect(XR, R_S[0], NW, hS, SB)
    c.text(XL + NW, L_B[0] - 30, "1964", 30, INK, "cb", "r")
    c.text(XR + NW, yt - 14, "2025", 30, INK, "cb", "r")
    # names: left of the 1964 nodes, right of the 2025 nodes
    c.text(XL - 10, (L_B[0] + L_B[1]) / 2 + 7, "Berkshire", 20, INK, "b", "r")
    c.text(XL - 10, (L_S[0] + L_S[1]) / 2 + 7, "S&P 500", 20, INK, "b", "r")
    cy = (R_B[0] + R_B[1]) / 2
    c.text(XR + NW + 12, cy - 4, "Berkshire", 22, INK, "b")
    c.text(XR + NW + 12, cy + 22, "Hathaway", 22, INK, "b")
    c.text(XR + NW + 12, cy + 50, "19.7% a year", 18, GREY, "m")
    c.text(XR + NW + 12, yb + 6, "S&P 500", 22, INK, "b")
    c.text(XR + NW + 12, yb + 30, "10.5% a year", 18, GREY, "m")
with c.group("toplabels"):
    c.text(XL + NW + 12, (L_B[0] + L_B[1]) / 2 - 10, "$1,000", 22, INK, "b")
    c.text(XL + NW + 12, (L_S[0] + L_S[1]) / 2 - 10, "$1,000", 22, INK, "b")
    c.text(XR - 14, cy + 14, "$61.0m", 44, INK, "b", "r")
    c.text(XR - 14, yb + 32, "$462k", 30, INK, "b", "r")        # under the blue ribbon (user 3 Dec), clear of the chart
c.top = yt
c.anim["red_behind"] = True
c.footer("Berkshire ended with 132 times as much as the S&P 500")
c.source("Source: Berkshire Hathaway 2025 Annual Report (overall gain 1964-2025) · Moneycontrol · Dec 2026")
assert abs(hB / k - END_B) < 1e-3 and abs(hS / k - END_S) < 1e-3
print("k px per $m", k * 1e6, "hB", hB, "hS", hS, "title size", size)
c.save("/mnt/user-data/outputs/buffett-berkshire-wave%s.svg" % ("-tt" if RIGHT < 948 else ""))
