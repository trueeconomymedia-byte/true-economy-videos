#!/usr/bin/env python3
"""Layered wedges, 22 Dec 2026: NATO core defence spending % of GDP, 2014 vs 2026e.
python3 make.py data.json OUT(no ext) [look.json]
Five equal 72-degree wedges, largest 2026 first clockwise from the top. Solid wedge = 2026, dashed arc = 2014 level.
Area-true from the centre: radius = k*sqrt(value)."""
import sys, json, math
sys.path.insert(0, "/tmp/tev/scripts")
import te_flags as TF
from te_flags import T, flag, W, H, INK, GREY
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]
L = {"cx": 540, "rmax": 400, "cy": None, "bg": TF.BG, "H": 1350, "notitle": False, "chart_first": False, "logo": "full", "take": True, "colors": {}}
if len(sys.argv) > 3: L.update(json.load(open(sys.argv[3])))
TF.BG = L["bg"]; TF.H = H = L["H"]
for k in ("title", "sub", "bar"):
    if k in L: D[k] = L[k]
for r in D["rows"]:
    if r["code"] in L["colors"]: r["fam"] = L["colors"][r["code"]]
from te_logo import logo as TELOGO, lockup
FAM = {"red": ("#D94437", "#FFFFFF"), "blue": ("#3A6FC4", "#FFFFFF"), "gold": ("#E8B83A", INK), "navy": ("#1F2F63", "#FFFFFF"),
       "bluelight": ("#B5CBE6", INK), "green": ("#2E8F6C", "#FFFFFF"), "plum": ("#9C4A8C", "#FFFFFF"), "orange": ("#DD7F2E", INK)}
M = 60
if L["notitle"] or L["chart_first"]: hsvg, ysub = "", 20
else: hsvg, ysub = TF.head("wedges", D, M)
if L["chart_first"]:
    # bottom block: one-line headline, subheading, source; logo top right
    import te_headline as THL
    from PIL import ImageFont
    hp, hf = THL.pick("wedges"); t1 = " ".join(D["title"]) if isinstance(D["title"], list) else D["title"]
    hs = 60; fnt = ImageFont.truetype(hp, 100)
    while fnt.getlength(t1) * hs / 100 > W - 2 * M: hs -= 1
    yS = H - 72; yB = yS - 64; yH = yB - 46
    fsvg = (T(M, yH, t1, hs, INK, 700 if hf != "DM Serif Display" and hf != "Gloock" else 400, hf) + T(M, yB, D["sub"], 24, GREY)
            + T(M, yS, D["source"], 15, GREY, 500, "DM Sans"))
    if L["logo"] != "none": fsvg += TELOGO(W - M, 40, 62, mark=(L["logo"] == "full"))
    ftop = yH - hs - 20; L["take"] = False
elif L["logo"] == "full": fsvg, ftop = TF.foot("wedges", D, M)
else:
    fsvg = T(M, H - 50, D["source"], 15, GREY, 500, "DM Sans"); ftop = H - 80
    if L["logo"] == "text": fsvg += TELOGO(W - M, H - 92, 60, mark=False)
o = [hsvg, fsvg]
# key line under the subheading
ky = ysub + 48
o.append(f'<path d="M{M},{ky+4} L{M+30},{ky+4} A30,30 0 0 0 {M+30*math.cos(math.radians(55)):.1f},{ky+4-30*math.sin(math.radians(55)):.1f} Z" fill="#5A554B"/>')
o.append(T(M + 42, ky, "Wedge = 2026", 21, INK, 600))
kx = M + 42 + TF.tw("Wedge = 2026", 21, 600) + 34
o.append(f'<path d="M{kx},{ky-8} A40,40 0 0 1 {kx+34},{ky-4}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>')
o.append(T(kx + 44, ky, "Dashed line = 2014", 21, INK, 600))
kx2 = kx + 44 + TF.tw("Dashed line = 2014", 21, 600) + 34
o.append(T(kx2, ky, "· area drawn to scale", 21, GREY, 400))
# takeaway above footer
if L["take"]: o.append(T(M, ftop - 30, D["take"], 25, INK, 700)); cbot = ftop - 80
else: cbot = ftop - 30
rows = D["rows"]; vmax = max(max(r["then"], r["now"]) for r in rows)
RM = L["rmax"]; k = RM / math.sqrt(vmax); TH = 360 / len(rows)
ctop = ky + 40 if not L["chart_first"] else ky + 10
# vertical: top extent = RM + label (~70), bottom extent = max over wedges of R*sin(angle) + label
def rad(v): return k * math.sqrt(v)
ext_dn = 0
for i, r in enumerate(rows):
    a = -90 + i * TH; R = rad(max(r["then"], r["now"]))
    for aa in (a - TH / 2, a, a + TH / 2): ext_dn = max(ext_dn, R * math.sin(math.radians(aa)) + (60 if aa == a else 0))
cy = L["cy"] or (ctop + 78 + RM + (cbot - ctop - 78 - RM - ext_dn) / 2)
cx = L["cx"]
def pt(r, a): return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
def arc(r, a0, a1): x0, y0 = pt(r, a0); x1, y1 = pt(r, a1); return f"M{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 0 1 {x1:.2f},{y1:.2f}"
check = []; info = []
for i, r in enumerate(rows):
    ac = -90 + i * TH; a0, a1 = ac - TH / 2, ac + TH / 2; fill, txt = FAM[r["fam"]]
    Rn, Rt = rad(r["now"]), rad(r["then"])
    x0, y0 = pt(Rn, a0); x1, y1 = pt(Rn, a1)
    o.append(f'<path d="M{cx},{cy} L{x0:.2f},{y0:.2f} A{Rn:.2f},{Rn:.2f} 0 0 1 {x1:.2f},{y1:.2f} Z" fill="{fill}"/>')
    check += [math.radians(TH) / 2 * Rn * Rn / r["now"], math.radians(TH) / 2 * Rt * Rt / r["then"]]
    info.append((r, ac, a0, a1, Rn, Rt, fill, txt))
for i in range(len(rows)):   # hairline gaps between wedges
    a = -90 - TH / 2 + i * TH; x1, y1 = pt(RM + 6, a)
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{TF.BG}" stroke-width="5"/>')
for r, ac, a0, a1, Rn, Rt, fill, txt in info:
    inside = Rt < Rn; col = txt if inside else INK
    o.append(f'<path d="{arc(Rt, a0 + 2.2, a1 - 2.2)}" fill="none" stroke="{col}" stroke-width="3.2" stroke-dasharray="7 6"/>')
    if not inside:   # close the old level back to the wedge with short dashed sides
        for a in (a0 + 2.2, a1 - 2.2):
            xa, ya = pt(Rn, a); xb, yb = pt(Rt, a)
            o.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{INK}" stroke-width="3.2" stroke-dasharray="7 6"/>')
    # 2026 value inside the wedge (between centre and the 2014 arc when that is inside)
    rv = (Rt * 0.52 if inside and Rt > 150 else Rn * 0.62) if inside else Rn * 0.62
    if inside and Rn - Rt > 70: rv = (Rt + Rn) / 2
    vx, vy = pt(rv, ac); vs = 34 if Rn > 260 else 28
    o.append(T(vx, vy + vs * 0.36, f'{r["now"]:.2f}%', vs, txt, 700, anchor="middle"))
    # outside label: flag + name, then 2014 value
    Rout = max(Rn, Rt) + 22; c, s = math.cos(math.radians(ac)), math.sin(math.radians(ac))
    ex, ey = pt(Rout, ac); fw = 34; fh = 25.5
    name = r["name"]; ns = 24; sub = f'2014: {r["then"]:.2f}%'
    nw = fw + 10 + TF.tw(name, ns, 700)
    if abs(c) < 0.3:   # top or bottom
        xL = ex - nw / 2; yN = ey - 40 if s < 0 else ey + 26
        o.append(flag(r["code"], xL, yN - fh + 4, fw, fh)); o.append(T(xL + fw + 10, yN, name, ns, INK, 700))
        o.append(T(ex, yN + 28, sub, 20, GREY, 500, anchor="middle"))
    else:
        right = c > 0; yN = ey + (0 if s < 0 else 16)
        xL = ex if right else ex - nw
        parts = [name]
        if (right and xL + nw > W - M) or (not right and xL < M):
            w1, w2 = name.split(" ", 1); parts = [w1, w2]; nw = fw + 10 + max(TF.tw(p, ns, 700) for p in parts); xL = ex if right else ex - nw
        o.append(flag(r["code"], xL, yN - fh + 4, fw, fh))
        for j, p in enumerate(parts): o.append(T(xL + fw + 10, yN + j * 28, p, ns, INK, 700))
        yS = yN + 28 * len(parts)
        o.append(T(xL + fw + 10 if right else ex, yS, sub, 20, GREY, 500, anchor="start" if right else "end"))
TF.save("".join(o), OUT)
print("k values:", [round(x, 4) for x in check], "spread %", round(100 * (max(check) - min(check)) / min(check), 4))
print("cy", round(cy, 1), "ctop", ctop, "cbot", cbot)
