import sys, json, os; sys.path.insert(0, "/tmp")
from te_lib import *
OUT = sys.argv[1]
P = json.load(open("/tmp/post.json"))
D = P["twh"]
order = ["China", "United States", "India", "Japan", "Germany", "Brazil", "Spain", "Australia", "Italy", "South Korea"]   # China (red) first = drawn behind
lab = {"United States": "US"}
flags = {"China": "CN", "United States": "US", "India": "IN", "Japan": "JP", "Germany": "DE", "Brazil": "BR", "Spain": "ES", "Australia": "AU", "Italy": "IT", "South Korea": "KR"}
col = {"China": "#D94437", "United States": "#3670D0", "India": "#E58A2E", "Japan": "#EFA9A3", "Germany": "#F0C33A",
       "Brazil": "#249972", "Spain": "#9F130E", "Australia": "#22387F", "Italy": "#B2DCCE", "South Korea": "#B3CDEC"}   # country colours (user 11 Dec)
V0 = {n: D["2015"][n] for n in order}; V1 = {n: D["2025"][n] for n in order}
both = order
def fmt(v): return f"{v:.1f}" if v < 10 else f"{v:,.0f}"
RIV = ("China", "United States")

def flag(c, cx, cy, r, code):
    if code != "AU": return c.flag(cx, cy, r, code)
    Card._uid += 1; u = f"f{Card._uid}"; x, y, w = cx - r, cy - r, 2 * r
    o = [f'<clipPath id="{u}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}"/></clipPath><g clip-path="url(#{u})">']
    R = lambda xx, yy, ww, hh, f: o.append(f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="{f}"/>')
    R(x, y, w, w, "#012169")
    # Union Jack canton (top-left quarter): white cross with red cross
    R(x, y + w * 0.20, w * 0.5, w * 0.10, "#FFFFFF"); R(x + w * 0.20, y, w * 0.10, w * 0.5, "#FFFFFF")
    R(x, y + w * 0.225, w * 0.5, w * 0.05, "#C8102E"); R(x + w * 0.225, y, w * 0.05, w * 0.5, "#C8102E")
    for sx, sy, sr in ((0.25, 0.75, 0.09), (0.75, 0.30, 0.05), (0.62, 0.55, 0.05), (0.85, 0.52, 0.05), (0.75, 0.82, 0.055)):
        o.append(f'<circle cx="{x + w*sx:.1f}" cy="{y + w*sy:.1f}" r="{w*sr:.1f}" fill="#FFFFFF"/>')
    o.append(f'</g><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#00000022" stroke-width="1.5"/>')
    c._o("".join(o))

c = Card()
L1, L2 = "Which country makes the", "most solar power?"
size = min(76.0, 948 / width("tt", L1, 1)); b1 = math.ceil(size * 0.76) + 3; pitch = size * 0.93
NOHEAD = os.environ.get("NOHEAD") == "1"
if NOHEAD: b1, pitch = -20, 0
with c.group("title"):
    for ln, by in (() if NOHEAD else ((L1, b1), (L2, b1 + pitch))):
        c.text(0, by, ln, size, INK, "tt")
    if os.environ.get("BARE") != "1":
        c.text(0, b1 + pitch + 44, "Solar electricity, terawatt-hours a year,", 22, GREY, "m")
    if os.environ.get("BARE") != "1":
        c.text(0, b1 + pitch + 72, "10 biggest producers · 2015 vs 2025", 22, GREY, "m")
l2w = width("tt", L2, size); subw = max(width("m", "Solar electricity, terawatt-hours a year,", 22), width("m", "10 biggest producers · 2015 vs 2025", 22))
print("title size", size, "line1 w", width("tt", L1, size), "line2 w", l2w, "sub w", subw)
c.top = 16 if NOHEAD else b1 + 78 - 44
NW, GR, PITCH = 16, 5, 22
yt, yb = c.top + 44, c.bottom - 8
k = (yb - yt - GR * 9) / sum(V1.values())
o0 = sorted(V0, key=lambda n: -V0[n]); o1 = sorted(V1, key=lambda n: -V1[n])
h0 = {n: V0[n] * k for n in V0}
gaps = [max(GR, PITCH - (h0[a] + h0[b]) / 2) for a, b in zip(o0, o0[1:])]
G0 = {}; y = yb - (sum(h0.values()) + sum(gaps))
for j, n in enumerate(o0):
    G0[n] = (y, y + h0[n]); y += h0[n] + (gaps[j] if j < len(gaps) else 0)
G1 = {}; y = yt
for n in o1:
    G1[n] = (y, y + V1[n] * k); y += V1[n] * k + GR
FN, RF = 16, 9
def nm_lines(n): return [lab.get(n, n)]
def nm_w(n): return max(width("b", t, FN) for t in nm_lines(n))
LX, RX = 0, 948
XL = math.ceil(LX + max(nm_w(n) + 6 + 2 * RF + 8 for n in V0))
XR = math.floor(RX - max(12 + 2 * RF + 6 + nm_w(n) for n in V1)) - NW
def name(x, cy, n, anchor):
    ls = nm_lines(n)
    for i, t in enumerate(ls):
        c.text(x, cy + FN * 0.36 + (i - (len(ls) - 1) / 2) * FN * 1.1, t, FN, INK, "b", anchor)
with c.group("body"):
    for n in both: c.ribbon(XL + NW, G0[n][0], G0[n][1], XR, G1[n][0], G1[n][1], col[n], 0.5, True)
    for f_ in c.anim["flow"]: f_[6] = solid(f_[6], 0.78)      # flow streaks slightly lighter than the country colour (user 11 Dec)
    for n in V0: c.rect(XL, G0[n][0], NW, max(h0[n], 0.6), col[n])
    for n in V1: c.rect(XR, G1[n][0], NW, G1[n][1] - G1[n][0], col[n])
    top0 = G0[o0[0]][0]
    c.text(XL + NW, top0 - 16, "2015", 30, INK, "cb", "r"); c.text(XR + NW, yt - 16, "2025", 30, INK, "cb", "r")
    for n in V0:
        cy = (G0[n][0] + G0[n][1]) / 2
        flag(c, XL - 8 - RF, cy, RF, flags[n]); name(XL - 8 - 2 * RF - 6, cy, n, "l" if False else "r")
    for n in V1:
        cy = (G1[n][0] + G1[n][1]) / 2; x = XR + NW + 12
        flag(c, x + RF, cy, RF, flags[n]); name(x + 2 * RF + 6, cy, n, "l")
with c.group("toplabels"):
    for n in V0:
        cy = (G0[n][0] + G0[n][1]) / 2; fv = 17
        c.text(XL + NW + 10, cy + fv * 0.36, fmt(V0[n]), fv, INK, "b")
    for n in V1:
        cy = (G1[n][0] + G1[n][1]) / 2; fv = 26 if n in RIV else 17
        c.text(XR - 12, cy + fv * 0.36, fmt(V1[n]), fv, INK, "b", "r")
c.anim["red_behind"] = True
if os.environ.get("BARE") != "1": c.footer("China makes 30 times as much as in 2015; the US, 10 times")
if os.environ.get("BARE") != "1": c.source("Source: Our World in Data (Ember, Energy Institute) · checked with China NEA and US EIA")
c.save(OUT, logo=os.environ.get("NOLOGO") != "1")
for n in V1: assert abs((G1[n][1] - G1[n][0]) / k - V1[n]) < 1e-6
for n in V0: assert abs(h0[n] / k - V0[n]) < 1e-6
print("scale ok %.4f px/TWh, XL %d XR %d, left stack top %.0f, yt %.0f" % (k, XL, XR, top0, yt))
