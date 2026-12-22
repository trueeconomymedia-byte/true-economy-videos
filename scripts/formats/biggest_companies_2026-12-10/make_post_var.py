import sys, json, os
sys.path.insert(0, "/tmp")
from te_lib import *

SLUG = os.environ.get("SLUG", "most-valuable-football-clubs")
OUT = os.environ.get("OUTSVG", f"/mnt/user-data/outputs/{SLUG}.svg")
clubs = [("Real Madrid", 9.5, "ES"), ("Barcelona", 7.5, "ES"), ("Manchester United", 7.2, "EN"), ("Liverpool", 6.2, "EN"),
         ("Paris Saint-Germain", 5.8, "FR"), ("Bayern Munich", 5.7, "DE"), ("Manchester City", 5.5, "EN"),
         ("Arsenal", 5.4, "EN"), ("Chelsea", 4.2, "EN"), ("Tottenham Hotspur", 3.0, "EN")]
ENG, OTHER = "#3670D0", "#C4BFB6"
eng_total = round(sum(v for _, v, c in clubs if c == "EN"), 1)
assert eng_total == 31.5, eng_total

c = Card()
if os.environ.get("NOTITLE"): c._ty = 20
else: c.title(os.environ.get("T1","Six of football's 10 most"), os.environ.get("T2","valuable clubs are English"))
c.subtitle("Club value (equity plus net debt), US dollars · Forbes, May 2026")
top = c.top - 30
# key
with c.group("key"):
    kx = X0
    for lab, col in (("English club", ENG), ("Other club", OTHER)):
        c.rect(kx, top - 22, 24, 24, col); c.text(kx + 34, top - 1, lab, 24, INK, "m"); kx += 34 + width("m", lab, 24) + 56
y0 = top + 40; y1 = c.bottom - 60
n = len(clubs); pitch = (y1 - y0) / n; bh = pitch * (0.62 if os.environ.get('INLINE') else 0.44)
LX = X0; BX = X0; BW_MAX = 948 - 120
with c.group("body"):
    for i, (name, v, cc) in enumerate(clubs):
        y = y0 + i * pitch
        col = ENG if cc == "EN" else OTHER
        if os.environ.get("INLINE"):
            BXi = 262; by = y + (pitch - bh) / 2
            c.text(LX, by + bh * 0.5 + 8, f"{i+1}. {name}", fit("sb", f"{i+1}. {name}", 23, 250), INK, "sb")
            w = (948 - BXi - 110) * v / 9.5; c.rect(BXi, by, w, bh, col)
            c.text(BXi + w + 10, by + bh * 0.5 + 9, f"${v:.1f}bn", 26, INK, "b"); continue
        c.text(LX, y + 24, f"{i+1}. {name}", 25, INK, "sb")
        by = y + 36
        w = BW_MAX * v / 9.5
        c.rect(BX, by, w, bh, col)
        c.text(BX + w + 12, by + bh * 0.5 + 10, f"${v:.1f}bn", 28, INK, "b")
if not os.environ.get("NOFOOT"): c.footer(f"Together the six English clubs are worth ${eng_total:g}bn")
c.source("Source: Forbes, The world's most valuable soccer teams 2026 (29 May 2026)")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO"))
json.dump({"clubs": clubs, "eng_total": eng_total}, open("/tmp/post_numbers.json", "w"))
