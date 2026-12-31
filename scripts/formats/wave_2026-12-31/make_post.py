import sys, json, os; sys.path.insert(0, "/tmp")
from te_lib import *
OUT = sys.argv[1]
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "post.json")))
D = P["milex"]
order = ["China", "United States", "Russia", "Germany", "India", "UK", "Saudi Arabia", "Ukraine", "France", "Japan"]   # China (red) first = drawn behind
lab = {"United States": "US"}
flags = {"China": "CN", "United States": "US", "India": "IN", "Japan": "JP", "Germany": "DE", "Russia": "RU", "UK": "UK", "Saudi Arabia": "SA", "Ukraine": "UA", "France": "FR"}
col = {"United States": "#3A6FC4", "China": "#D94437", "Russia": "#C3CFEC", "Germany": "#1F2F63", "India": "#DD7F2E", "UK": "#9C4A8C",
       "Saudi Arabia": "#2E8F6C", "Ukraine": "#E8B83A", "France": "#B5CBE6", "Japan": "#EFA9A3"}   # tuned palette, flag colours; India orange never beside a gold
V0 = {n: D["2000"][n] for n in order}; V1 = {n: D["2025"][n] for n in order}
both = order
def fmt(v): return f"{v:,.0f}" if v >= 10 else f"{v:.1f}"
RIV = ("United States", "China")

def flag(c, cx, cy, r, code):
    if code == "TR":
        Card._uid += 1; u = f"f{Card._uid}"
        st = " ".join(f"{cx + r*0.42 + (r*0.26 if i % 2 == 0 else r*0.105) * math.cos(math.radians(-90 + 36*i)):.2f},{cy + (r*0.26 if i % 2 == 0 else r*0.105) * math.sin(math.radians(-90 + 36*i)):.2f}" for i in range(10))
        c._o(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#E30A17"/><circle cx="{cx - r*0.18:.2f}" cy="{cy:.1f}" r="{r*0.5:.2f}" fill="#FFFFFF"/><circle cx="{cx - r*0.06:.2f}" cy="{cy:.1f}" r="{r*0.4:.2f}" fill="#E30A17"/><polygon points="{st}" fill="#FFFFFF"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#00000022" stroke-width="1.5"/>')
        return
    if code == "UA":
        Card._uid += 1; u = f"f{Card._uid}"
        c._o(f'<clipPath id="{u}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}"/></clipPath><g clip-path="url(#{u})"><rect x="{cx-r:.1f}" y="{cy-r:.1f}" width="{2*r}" height="{r}" fill="#0057B7"/><rect x="{cx-r:.1f}" y="{cy:.1f}" width="{2*r}" height="{r}" fill="#FFD700"/></g><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#00000022" stroke-width="1.5"/>')
        return
    if code == "SA":
        c._o(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#006C35"/><rect x="{cx-r*0.55:.2f}" y="{cy-r*0.32:.2f}" width="{r*1.1:.2f}" height="{r*0.16:.2f}" fill="#FFFFFF"/><rect x="{cx-r*0.45:.2f}" y="{cy-r*0.08:.2f}" width="{r*0.9:.2f}" height="{r*0.1:.2f}" fill="#FFFFFF"/><rect x="{cx-r*0.6:.2f}" y="{cy+r*0.3:.2f}" width="{r*1.2:.2f}" height="{r*0.12:.2f}" fill="#FFFFFF"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#00000022" stroke-width="1.5"/>')
        return
    if code != "MX": return c.flag(cx, cy, r, code)
    Card._uid += 1; u = f"f{Card._uid}"; x, y, w = cx - r, cy - r, 2 * r
    o = [f'<clipPath id="{u}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}"/></clipPath><g clip-path="url(#{u})">']
    for i, f in enumerate(("#006847", "#FFFFFF", "#CE1126")): o.append(f'<rect x="{x + i*w/3:.1f}" y="{y:.1f}" width="{w/3+.3:.1f}" height="{w:.1f}" fill="{f}"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*.2:.1f}" fill="#8A5A2B"/></g><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#00000022" stroke-width="1.5"/>')
    c._o("".join(o))

c = Card()
L1, L2 = "Who spends the most", "on their military?"
size = min(76.0, 948 / width("tt", L1, 1)); b1 = math.ceil(size * 0.76) + 3; pitch = size * 0.93
NOHEAD = os.environ.get("NOHEAD") == "1"
if NOHEAD: b1, pitch = -20, 0
with c.group("title"):
    for ln, by in (() if NOHEAD else ((L1, b1), (L2, b1 + pitch))):
        c.text(0, by, ln, size, INK, "tt")
    if os.environ.get("BARE") != "1":
        c.text(0, b1 + pitch + 44, "Military spending a year, billion US dollars at 2024 prices,", 22, GREY, "m")
    if os.environ.get("BARE") != "1":
        c.text(0, b1 + pitch + 72, "today's 10 biggest spenders", 22, GREY, "m")
l2w = width("tt", L2, size); subw = max(width("m", "Military spending a year, billion US dollars at 2024 prices,", 22), width("m", "today's 10 biggest spenders", 22))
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
CY1 = {n: (G1[n][0] + G1[n][1]) / 2 for n in o1}
for a_, b_ in zip(o1, o1[1:]):
    if CY1[b_] - CY1[a_] < 22: CY1[b_] = CY1[a_] + 22
over = CY1[o1[-1]] - (yb + 2)
if over > 0:
    CY1[o1[-1]] -= over
    for a_, b_ in reversed(list(zip(o1, o1[1:]))):
        if CY1[b_] - CY1[a_] < 22: CY1[a_] = CY1[b_] - 22
with c.group("body"):
    for n in both: c.ribbon(XL + NW, G0[n][0], G0[n][1], XR, G1[n][0], G1[n][1], col[n], 0.5, True)
    for f_ in c.anim["flow"]: f_[6] = f_[6] if f_[6] == "#D94437" else solid(f_[6], 0.78)   # lighter streaks; red keeps its exact hex or the renderer does not hide it behind the other ribbons
    for n in V0: c.rect(XL, G0[n][0], NW, max(h0[n], 0.6), col[n])
    for n in V1: c.rect(XR, G1[n][0], NW, G1[n][1] - G1[n][0], col[n])
    top0 = G0[o0[0]][0]
    c.text(XL + NW, top0 - 16, "2000", 30, INK, "cb", "r"); c.text(XR + NW, yt - 16, "2025", 30, INK, "cb", "r")
    for n in V0:
        cy = (G0[n][0] + G0[n][1]) / 2
        flag(c, XL - 8 - RF, cy, RF, flags[n]); name(XL - 8 - 2 * RF - 6, cy, n, "l" if False else "r")
    for n in V1:
        cy = CY1[n]; x = XR + NW + 12
        flag(c, x + RF, cy, RF, flags[n]); name(x + 2 * RF + 6, cy, n, "l")
with c.group("toplabels"):
    for n in V0:
        cy = (G0[n][0] + G0[n][1]) / 2; fv = 17 if h0[n] > 14 else 14
        c.text(XL + NW + 10, cy + fv * 0.36, fmt(V0[n]), fv, INK, "b")
    for n in V1:
        cy = CY1[n]; fv = 26 if n in RIV else 17 if G1[n][1] - G1[n][0] > 14 else 14
        c.text(XR - 12, cy + fv * 0.36, fmt(V1[n]), fv, INK, "b", "r")
c.anim["red_behind"] = True
if os.environ.get("BARE") != "1": c.footer("After inflation, China spends 8 times as much as in 2000")
if os.environ.get("BARE") != "1": c.source("Source: SIPRI Military Expenditure Database, 2026 · some figures SIPRI estimates")
c.save(OUT, logo=os.environ.get("NOLOGO") != "1")
for n in V1: assert abs((G1[n][1] - G1[n][0]) / k - V1[n]) < 1e-6
for n in V0: assert abs(h0[n] / k - V0[n]) < 1e-6
print("scale ok %.4f px/bn, XL %d XR %d, left stack top %.0f, yt %.0f" % (k, XL, XR, top0, yt))
