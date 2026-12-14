import sys, json, os
sys.path.insert(0, "/tmp")
from te_lib import *

SLUG = os.environ.get("SLUG", "biggest-companies-by-revenue")
OUT = f"/mnt/user-data/outputs/{SLUG}.svg"
# Fortune Global 500 2026 (28 Jul 2026), revenue in the latest financial year (mostly 2025), US$bn
cos = [("Amazon", 716.9, "US"), ("Walmart", 713.2, "US"), ("State Grid", 555.4, "CN"),
       ("UnitedHealth", 447.6, "US"), ("Saudi Aramco", 445.5, "SA"), ("Apple", 416.2, "US"),
       ("McKesson", 403.4, "US"), ("Alphabet", 402.8, "US"), ("CVS Health", 402.1, "US"),
       ("China National|Petroleum", 401.9, "CN")]
COL = {"US": "#3670D0", "CN": "#D94437", "SA": "#249972"}
LAB = {"US": "US", "CN": "China", "SA": "Saudi Arabia"}
gap = round(cos[0][1] - cos[1][1], 1)
assert gap == 3.7, gap

c = Card()
c.title(" ", " ") if os.environ.get("NOTITLE") else c.title("Amazon is now the world's", "biggest company by revenue")
c.subtitle("Revenue in each company's latest financial year, US dollars")
top = c.top - 30
with c.group("key"):
    kx = X0
    for k in ("US", "CN", "SA"):
        c.rect(kx, top - 22, 24, 24, COL[k]); c.text(kx + 34, top - 1, LAB[k], 24, INK, "m")
        kx += 34 + width("m", LAB[k], 24) + 52
y0 = top + 46; y1 = c.bottom - 40
n = len(cos); pitch = (y1 - y0) / n; bh = pitch * 0.58
LX = X0; BX = X0 + 232; VALW = 118; BW_MAX = 948 - BX - VALW
with c.group("body"):
    for i, (name, v, cc) in enumerate(cos):
        yc = y0 + i * pitch + pitch / 2
        parts = name.split("|")
        if len(parts) == 1:
            c.text(LX, yc + 9, f"{i+1}. {parts[0]}", 25, INK, "sb")
        else:
            c.text(LX, yc - 4, f"{i+1}. {parts[0]}", 23, INK, "sb")
            c.text(LX + width("sb", f"{i+1}. ", 23), yc + 22, parts[1], 23, INK, "sb")
        w = BW_MAX * v / cos[0][1]
        c.rect(BX, yc - bh / 2, w, bh, COL[cc])
        c.text(BX + w + 12, yc + 10, f"${v:.1f}bn", 27, INK, "b")
c.footer(f"Amazon finished just ${gap}bn ahead of Walmart")
c.source("Source: Fortune Global 500, 28 July 2026 · company annual results")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO"))
json.dump({"companies": cos, "gap": gap}, open("/tmp/post_numbers.json", "w"))
print("ok", OUT)
