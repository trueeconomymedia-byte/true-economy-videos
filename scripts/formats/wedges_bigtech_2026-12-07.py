#!/usr/bin/env python3
"""Layered wedges: Big Tech sales vs profit. python3 wedges.py OUT.svg [look.json]
Area-true from the centre: R = k*sqrt(sales), r = k*sqrt(profit), equal angle 72 degrees."""
import sys, math, json
sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo
from PIL import ImageFont

D = [  # name, sales $m, profit $m, family
    ("Amazon", 716924, 77670, "orange"),
    ("Apple", 478834, 132175, "navy"),
    ("Alphabet", 402836, 132170, "green"),
    ("Microsoft", 331839, 133749, "blue"),
    ("Meta", 200966, 60458, "plum"),
]
FAM = {"blue": ["#B3CDEC", "#3670D0"], "green": ["#B2DCCE", "#249972"], "navy": ["#C2D1F4", "#22387F"],
       "plum": ["#EDC1E4", "#A8479B"], "orange": ["#F0C8A8", "#E58A2E"], "gold": ["#F7E5B6", "#F0C33A"]}
L = {"W": 1080, "H": 1350, "B": 56, "bg": "#FBF9F0", "font": "Lora", "tsize": 64, "title": ["Amazon sells the most", "and keeps the least"],
     "sub": "Sales and profit of five Big Tech firms, latest full financial year", "logo": "bottom right", "logo_h": 64,
     "rmax": 440, "cx": 505, "cy": 794, "mono": None, "takeaway_under_title": False, "ttf": "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf",
     "start": -90.0, "show_sub": True}
if len(sys.argv) > 2: L.update(json.load(open(sys.argv[2])))
W, H, B = L["W"], L["H"], L["B"]; F = L["font"]; INK = "#141414"; GREY = "#5A554B"

def tw(s, size, bold=True):
    try:
        f = ImageFont.truetype(L["ttf"], int(size))
        try: f.set_variation_by_name("Bold" if bold else "Regular")
        except Exception: pass
        return f.getlength(s)
    except Exception: return len(s) * size * 0.56

out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{L["bg"]}"/>']
def T(x, y, s, size, weight=700, fill=INK, anchor="start", italic=False):
    s = s.replace("&", "&amp;")
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + f'>{s}</text>')

# header
ts = L["tsize"]
while max(tw(t, ts) for t in L["title"]) > W - 2 * B - (L["logo_h"] * 2.6 if L["logo"] == "top right" else 0): ts -= 2
y = B + ts * 0.80
for t in L["title"]:
    T(B, y, t, ts); y += ts * 1.14
y -= ts * 1.14
if L["show_sub"]:
    y += 46; T(B, y, L["sub"], 25, 500, GREY, italic=True)
TAKE = "Microsoft keeps 40c of every $1 of sales. Amazon keeps 11c."
if L["takeaway_under_title"]:
    y += 44; T(B, y, TAKE, 27)
# key
y += 46; ky = y
out.append(f'<path d="M{B},{ky+2} L{B+34},{ky+2} A34,34 0 0 0 {B+34*math.cos(math.radians(50)):.1f},{ky+2-34*math.sin(math.radians(50)):.1f} Z" fill="#CFC8B8"/>')
out.append(f'<path d="M{B},{ky+2} L{B+17},{ky+2} A17,17 0 0 0 {B+17*math.cos(math.radians(50)):.1f},{ky+2-17*math.sin(math.radians(50)):.1f} Z" fill="#5A554B"/>')
T(B + 46, ky, "Whole wedge = sales  ·  dark inner wedge = profit  ·  area drawn to scale", 21, 600, INK)

cx, cy, RM = L["cx"], L["cy"], L["rmax"]
k = RM / math.sqrt(max(d[1] for d in D)); TH = 72.0
def pt(r, a): return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
def wedge(r, a0, a1, fill):
    x0, y0 = pt(r, a0); x1, y1 = pt(r, a1)
    out.append(f'<path d="M{cx},{cy} L{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 0 1 {x1:.2f},{y1:.2f} Z" fill="{fill}"/>')
check = []
for i, (name, sales, profit, fam) in enumerate(D):
    if L["mono"]: fam = L["mono"] if i else (L.get("accent") or L["mono"])
    lt, dk = FAM[fam]
    ac = L["start"] + i * TH; a0, a1 = ac - TH / 2, ac + TH / 2
    R = k * math.sqrt(sales); r = k * math.sqrt(profit)
    wedge(R, a0, a1, lt); wedge(r, a0, a1, dk)
    check.append((name, round(math.radians(TH) / 2 * R * R / sales, 6), round(math.radians(TH) / 2 * r * r / profit, 6)))
    D[i] = (name, sales, profit, fam, ac, R, r)
# separators (background hairlines between wedges)
for i in range(5):
    a = L["start"] - TH / 2 + i * TH; x1, y1 = pt(RM + 4, a)
    out.append(f'<line x1="{cx}" y1="{cy}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{L["bg"]}" stroke-width="4"/>')
for name, sales, profit, fam, ac, R, r in D:
    sb = f"${sales/1000:.0f}bn"; pb = f"${profit/1000:.0f}bn"; cents = round(100 * profit / sales)
    c, s = math.cos(math.radians(ac)), math.sin(math.radians(ac))
    # band label (name + sales)
    rb = (r + R) / 2; bx, by = pt(rb, ac); big = R - r > 150
    ns = 30 if big else 23; vs = 23 if big else 19
    narrow = (R - r) < 110
    if narrow:
        T(bx, by - 14, name, ns, 700, INK, "middle"); T(bx, by + vs - 8, sb, vs, 600, INK, "middle"); T(bx, by + vs + 10, "sales", 16, 600, INK, "middle")
    else:
        T(bx, by - 3, name, ns, 700, INK, "middle"); T(bx, by + vs + 3, sb + " sales", vs, 600, INK, "middle")
    # inner label (profit)
    ri = r * 0.63; ix, iy = pt(ri, ac); ps = 24 if r > 150 else 20
    T(ix, iy + 2, pb, ps, 700, "#FFFFFF", "middle"); T(ix, iy + ps * 0.9 + 1, "profit", 15, 600, "#FFFFFF", "middle")
    # callout outside the wedge end
    ex, ey = pt(R + 16, ac)
    if abs(c) < 0.2:
        T(ex, ey - 6 if s < 0 else ey + 30, f"keeps {cents}c of every $1", 24, 700, INK, "middle")
    else:
        anc = "start" if c > 0 else "end"; dy = 0 if s < 0.3 else 14
        T(ex, ey + dy, f"keeps {cents}c", 25, 700, INK, anc); T(ex, ey + dy + 24, "of every $1", 18, 500, GREY, anc, italic=True)

# footer
lh = L["logo_h"]; src_y2 = H - B - 4; src_y1 = src_y2 - 23
if not L["takeaway_under_title"]: T(B, src_y1 - 52, TAKE, 29)
T(B, src_y1, "Source: company results filed with the SEC · net income (GAAP) · financial years:", 16.5, 500, GREY, italic=True)
T(B, src_y2, "Apple to Sep 2026, Microsoft to Jun 2026; Alphabet, Amazon and Meta 2025", 16.5, 500, GREY, italic=True)
if L["logo"] == "bottom right": out.append(logo(W - B, H - B - lh, lh))
elif L["logo"] == "top right": out.append(logo(W - B, B, lh))
out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(out))
ks = [c[1] for c in check] + [c[2] for c in check]
print("area/value k:", check); print("k spread %:", round(100 * (max(ks) - min(ks)) / min(ks), 4))
for d in D: print(d[0], "R", round(d[5], 1), "r", round(d[6], 1), "cents", round(100 * d[2] / d[1], 2))
