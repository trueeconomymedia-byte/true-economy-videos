import sys, json, os
sys.path.insert(0, "/tmp")
from te_lib import *
P = json.load(open("/tmp/work/post.json")); G = P["gens"]
SLUG = os.environ.get("SLUG", "wealth-by-generation")
OUT = os.environ.get("OUTSVG", f"/mnt/user-data/outputs/{SLUG}.svg")
TW = sum(g["networth_musd"] for g in G); TH = sum(g["households"] for g in G)
for g in G:
    g["w"] = 100 * g["networth_musd"] / TW; g["h"] = 100 * g["households"] / TH
    assert abs(g["w"] - g["share_pub"]) < 0.06
assert abs(sum(g["w"] for g in G) - 100) < 1e-9 and abs(sum(g["h"] for g in G) - 100) < 1e-9
COL = {"Silent": PLUM, "BabyBoom": BLUE, "GenX": YEL, "Millennial": RED}
TXT = {"Silent": "#FFFFFF", "BabyBoom": "#FFFFFF", "GenX": INK, "Millennial": "#FFFFFF"}
NAMES = {"Silent": ["Silent generation", "and older"], "BabyBoom": ["Baby boomers"], "GenX": ["Generation X"], "Millennial": ["Millennials", "and Gen Z"]}
BG = (251, 249, 240)
c = Card()
c.title(os.environ.get("T1", "Baby boomers own more than half"), os.environ.get("T2", "of America's household wealth"))
c.subtitle("Each generation's share of US households and of household wealth · Q2 2026")
LX = 232                     # right edge of the name labels
A0, A1 = 252, 440            # households column
B0, B1 = 612, 800            # wealth column
y0 = c.top - 6; y1 = c.bottom - 18; HH = y1 - y0
k = HH / 100.0
with c.group("body"):
    ya = yb = y0
    segs = []
    for g in G:
        ha, hb = g["h"] * k, g["w"] * k
        c.ribbon(A1, ya, ya + ha, B0, yb, yb + hb, solid(COL[g["id"]], 0.30, BG), 1, animate=False)
        c.rect(A0, ya, A1 - A0, ha, COL[g["id"]]); c.rect(B0, yb, B1 - B0, hb, COL[g["id"]])
        segs.append((g, ya, ha, yb, hb)); ya += ha; yb += hb
    for g, ya, ha, yb, hb in segs[1:]:            # thin paper-coloured separators between the parts
        c.rect(A0, ya - 1.5, A1 - A0, 3, "#FBF9F0"); c.rect(B0, yb - 1.5, B1 - B0, 3, "#FBF9F0")
with c.group("labels"):
    c.text((A0 + A1) / 2, y0 - 44, "Share of households", 25, INK, "b", "m")
    c.text((A0 + A1) / 2, y0 - 16, f"{TH/1e6:.0f} million households = 100%", 17, GREY, "m", "m")
    c.text((B0 + B1) / 2, y0 - 44, "Share of wealth", 25, INK, "b", "m")
    c.text((B0 + B1) / 2, y0 - 16, f"${TW/1e6:.1f} trillion = 100%", 17, GREY, "m", "m")
    for g, ya, ha, yb, hb in segs:
        i = g["id"]; nm = NAMES[i]; cy = ya + ha / 2
        lines = [(n, 26, INK, "b") for n in nm] + [(g["born"].replace("-", "–"), 18, GREY, "m")]
        th = sum(s_ * 1.18 for _, s_, _, _ in lines); yy = cy - th / 2
        for t, s_, col, fk in lines:
            yy += s_ * 1.18; c.text(LX, yy - s_ * 0.28, t, s_, col, fk, "r")
        fs = 44 if ha > 70 else 34
        c.text((A0 + A1) / 2, cy + fs * 0.34, f"{g['h']:.1f}%", fs, TXT[i], "b", "m")
        cyb = yb + hb / 2; fs = 44 if hb > 70 else 34
        c.text((B0 + B1) / 2, cyb + fs * 0.34, f"{g['w']:.1f}%", fs, TXT[i], "b", "m")
        c.text(B1 + 18, cyb + 4, f"${g['networth_musd']/1e6:.1f}tn", 34, INK, "b")
        c.text(B1 + 18, cyb + 30, "of wealth", 18, GREY, "m")
m = G[3]
c.footer(f"Millennials and Gen Z: {m['h']:.0f}% of households, {m['w']:.0f}% of the wealth")
c.source("Source: Federal Reserve, Distributional Financial Accounts · Q2 2026 · wealth = net worth")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO"))
