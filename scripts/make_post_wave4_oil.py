import sys, json; sys.path.insert(0, "/tmp")
from te_lib import *
OUT = sys.argv[1]
D = {y:{n:v/1000 for n,v in d.items()} for y,d in json.load(open("/tmp/post_oil.json"))["kbd"].items()}
order = ["United States", "Saudi Arabia", "Russia", "Canada", "China", "Iran", "UAE", "Iraq", "Kuwait", "Mexico", "Brazil"]   # US (red) first = drawn behind
lab = {"United States": "US", "United Kingdom": "UK"}
flags = {"United States": "US", "Saudi Arabia": "SA", "Russia": "RU", "Canada": "CA", "China": "CN", "Iran": "IR", "UAE": "AE", "Iraq": "IQ", "Kuwait": "KW", "Mexico": "MX", "Brazil": "BR"}
col = {n: BLUE_L for n in order}; col["United States"] = RED; col["Saudi Arabia"] = BLUE
V0 = {n: D["2014"][n] for n in order if n in D["2014"]}; V1 = {n: D["2024"][n] for n in order if n in D["2024"]}
both = [n for n in order if n in V0 and n in V1]
fmt = lambda v: f"{v:.1f}m"

def flag(c, cx, cy, r, code):
    """real flags for the five codes te_lib lacks; same clip-path construction as Card.flag"""
    if code not in ("ID", "PK", "NG", "BD", "ET", "UA", "IR", "SA", "IQ", "AE", "KW", "MX"): return c.flag(cx, cy, r, code)
    Card._uid += 1; u = f"f{Card._uid}"; x, y, w = cx - r, cy - r, 2 * r
    o = [f'<clipPath id="{u}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}"/></clipPath><g clip-path="url(#{u})">']
    R = lambda xx, yy, ww, hh, f: o.append(f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="{f}"/>')
    if code == "ID": R(x, y, w, w, "#FFFFFF"); R(x, y, w, r, "#CE1126")
    elif code == "NG": R(x, y, w, w, "#FFFFFF"); R(x, y, w / 3, w, "#008751"); R(x + 2 * w / 3, y, w / 3 + 1, w, "#008751")
    elif code == "BD": R(x, y, w, w, "#006A4E"); o.append(f'<circle cx="{cx - r*0.1:.1f}" cy="{cy:.1f}" r="{r*0.48:.1f}" fill="#F42A41"/>')
    elif code == "ET":
        R(x, y, w, w / 3 + 0.5, "#078930"); R(x, y + w / 3, w, w / 3 + 0.5, "#FCDD09"); R(x, y + 2 * w / 3, w, w / 3 + 1, "#DA121A")
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.42:.1f}" fill="#0F47AF"/>')
    elif code == "UA": R(x, y, w, w / 2 + 0.5, "#0057B7"); R(x, y + w / 2, w, w / 2 + 1, "#FFD700")
    elif code == "IR": R(x, y, w, w / 3 + 0.5, "#239F40"); R(x, y + w / 3, w, w / 3 + 0.5, "#FFFFFF"); R(x, y + 2 * w / 3, w, w / 3 + 1, "#DA0000")
    elif code == "SA":
        R(x, y, w, w, "#006C35")
        for i in range(4):   # the white shahada script, drawn as a row of short strokes
            o.append(f'<rect x="{x + w*(0.2 + i*0.155):.1f}" y="{y + w*0.30:.1f}" width="{w*0.11:.1f}" height="{w*0.13:.1f}" rx="{w*0.04:.1f}" fill="#FFFFFF"/>')
        R(x + w * 0.2, y + w * 0.62, w * 0.6, w * 0.05, "#FFFFFF"); R(x + w * 0.7, y + w * 0.56, w * 0.04, w * 0.17, "#FFFFFF")   # sword with hilt
    elif code == "IQ": R(x, y, w, w / 3 + 0.5, "#CE1126"); R(x, y + w / 3, w, w / 3 + 0.5, "#FFFFFF"); R(x, y + 2 * w / 3, w, w / 3 + 1, "#000000"); R(x + w * 0.3, y + w * 0.45, w * 0.4, w * 0.1, "#007A3D")
    elif code == "AE": R(x, y, w, w / 3 + 0.5, "#00732F"); R(x, y + w / 3, w, w / 3 + 0.5, "#FFFFFF"); R(x, y + 2 * w / 3, w, w / 3 + 1, "#000000"); R(x, y, w * 0.3, w, "#FF0000")
    elif code == "KW":
        R(x, y, w, w / 3 + 0.5, "#007A3D"); R(x, y + w / 3, w, w / 3 + 0.5, "#FFFFFF"); R(x, y + 2 * w / 3, w, w / 3 + 1, "#CE1126")
        o.append(f'<path d="M{x:.1f} {y:.1f}L{x + w*0.3:.1f} {y + w/3:.1f}L{x + w*0.3:.1f} {y + 2*w/3:.1f}L{x:.1f} {y + w:.1f}Z" fill="#000000"/>')
    elif code == "MX":
        R(x, y, w / 3 + 0.5, w, "#006847"); R(x + w / 3, y, w / 3 + 0.5, w, "#FFFFFF"); R(x + 2 * w / 3, y, w / 3 + 1, w, "#CE1126")
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.18:.1f}" fill="#8C5A2B"/>')
    elif code == "PK":
        R(x, y, w, w, "#01411C"); R(x, y, w * 0.27, w, "#FFFFFF")
        o.append(f'<circle cx="{cx + r*0.22:.1f}" cy="{cy:.1f}" r="{r*0.46:.1f}" fill="#FFFFFF"/><circle cx="{cx + r*0.36:.1f}" cy="{cy - r*0.1:.1f}" r="{r*0.38:.1f}" fill="#01411C"/>')
    o.append(f'</g><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#00000022" stroke-width="1.5"/>')
    c._o("".join(o))

c = Card()
L1, L2, MK = "Which country pumps the", "most oil?", "most oil"
size = min(76.0, 948 / width("cb", L1, 1)); b1 = math.ceil(size * 0.76) + 3; pitch = size * 0.93
with c.group("title"):
    for ln, by in ((L1, b1), (L2, b1 + pitch)):
        if MK in ln:
            i = ln.index(MK); wp = width("cb", ln[:i], size); wn = width("cb", MK, size)
            c.rect(wp - 6, by - size * 0.25, wn + 12, size * 0.40, YEL, 1, 3)
        c.text(0, by, ln, size, INK, "cb")
    c.text(0, b1 + pitch + 44, "Million barrels of oil a day,", 22, GREY, "m")
    c.text(0, b1 + pitch + 72, "10 biggest producers · 2014 vs 2024", 22, GREY, "m")
print("title size", size, "line1 w", width("cb", L1, size), "line2 w", width("cb", L2, size))
c.top = b1 + 78 - 44          # chart rises beside line 2: its peak is on the right, where line 2 and the subtitle leave the paper empty
NW, GR, PITCH = 16, 5, 22
yt, yb = c.top + 44, c.bottom - 8
k = (yb - yt - GR * 9) / sum(V1.values())
o0 = sorted(V0, key=lambda n: -V0[n]); o1 = sorted(V1, key=lambda n: -V1[n])
# 2014 stack, bottom-aligned: 5px gaps, widened only as far as needed so every label sits level with its own node
h0 = {n: V0[n] * k for n in V0}
gaps = [max(GR, PITCH - (h0[a] + h0[b]) / 2) for a, b in zip(o0, o0[1:])]
G0 = {}; y = yb - (sum(h0.values()) + sum(gaps))
for j, n in enumerate(o0):
    G0[n] = (y, y + h0[n]); y += h0[n] + (gaps[j] if j < len(gaps) else 0)
G1 = {}; y = yt
for n in o1:
    G1[n] = (y, y + V1[n] * k); y += V1[n] * k + GR
# 29 Nov (user): labels all one small size, "Saudi Arabia" stacked on two lines, so the ribbons can stretch wider;
# label edges stay inside the safe zone x=0 / 948 (user 29 Nov: keep within the safe margin)
FN, FV, RF = 16, 15, 9
def nm_lines(n): return ["Saudi", "Arabia"] if n == "Saudi Arabia" else [lab.get(n, n)]
def nm_w(n): return max(width("b", t, FN) for t in nm_lines(n))
LX, RX = 0, 948
XL = math.ceil(LX + max(nm_w(n) + 6 + 2 * RF + 8 for n in V0))   # 29 Nov (user): left values sit inside the ribbon starts, so the label column holds only name + flag
XR = math.floor(RX - max(12 + 2 * RF + 6 + nm_w(n) for n in V1)) - NW
def name(x, cy, n, anchor):
    ls = nm_lines(n)
    for i, t in enumerate(ls):
        c.text(x, cy + FN * 0.36 + (i - (len(ls) - 1) / 2) * FN * 1.1, t, FN, INK, "b", anchor)
with c.group("body"):
    for n in both: c.ribbon(XL + NW, G0[n][0], G0[n][1], XR, G1[n][0], G1[n][1], col[n], 0.6, True)
    for n in V0: c.rect(XL, G0[n][0], NW, h0[n], col[n])
    for n in V1: c.rect(XR, G1[n][0], NW, G1[n][1] - G1[n][0], col[n])
    top0 = G0[o0[0]][0]
    c.text(XL + NW, top0 - 16, "2014", 30, INK, "cb", "r"); c.text(XR + NW, yt - 16, "2024", 30, INK, "cb", "r")
    for n in V0:                         # 2014 labels: name, flag (one size), level with the node; the value is inside the ribbon
        cy = (G0[n][0] + G0[n][1]) / 2
        flag(c, XL - 8 - RF, cy, RF, flags[n]); name(XL - 8 - 2 * RF - 6, cy, n, "r")
    for n in V1:                         # 2024 labels right of the nodes: flag, name
        cy = (G1[n][0] + G1[n][1]) / 2; x = XR + NW + 12
        flag(c, x + RF, cy, RF, flags[n]); name(x + 2 * RF + 6, cy, n, "l")
with c.group("toplabels"):                # values inside the ribbon starts (2014) and ends (2024), ink, same sizes on both sides
    for n in V0:
        cy = (G0[n][0] + G0[n][1]) / 2; big = n in ("United States", "Saudi Arabia"); fv = 26 if big else 17
        c.text(XL + NW + 12, cy + fv * 0.36, fmt(V0[n]), fv, INK, "b")
    for n in V1:
        cy = (G1[n][0] + G1[n][1]) / 2; big = n in ("United States", "Saudi Arabia"); fv = 26 if big else 17
        c.text(XR - 12, cy + fv * 0.36, fmt(V1[n]), fv, INK, "b", "r")
c.anim["red_behind"] = True
c.footer("The US pumps 71% more than in 2014; Saudi Arabia, 6% less"); c.source("Source: Energy Institute Statistical Review of World Energy 2025 · crude, shale, oil sands and gas liquids")
c.save(OUT)
for n in V1:
    assert abs((G1[n][1] - G1[n][0]) / k - V1[n]) < 1e-6
for n in V0:
    assert abs(h0[n] / k - V0[n]) < 1e-6
print("scale ok %.4f px/m, XL %d, left stack top %.0f" % (k, XL, top0))
