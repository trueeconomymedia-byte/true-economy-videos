# FLAG BARS variation for country_vs_country (user 5 Dec 2026): horizontal bars drawn as each country flag, two sections (size, growth), one-line title, no key, no subtitle. Reference build of the Italy vs Spain card; reads /tmp/post.json. Add a flagbar() pattern per new country. usage: TE_TITLE_FONT=<series font> python3 make_post_flagbars.py OUT.svg
import sys, json; sys.path.insert(0, "/tmp"); sys.path.insert(0, "/tmp/tev/scripts")
from te_lib import *
P = json.load(open("/tmp/post.json"))["numbers"]
IT, ES = P["gdp_2026_usd_bn"]["Italy"] / 1000, P["gdp_2026_usd_bn"]["Spain"] / 1000
gI, gE = P["real_gdp_growth_2026_pct"]["Italy"], P["real_gdp_growth_2026_pct"]["Spain"]
c = Card()
with c.group("title"): c.text(0, 50, "Italy vs Spain", 56, INK, "tt")
def flagbar(x, y, w, h, code):
    if code == "IT":                                   # green | white | red, in thirds of the bar's length
        for i, col in enumerate(("#2E8B57", "#FFFFFF", "#D22F27")): c.rect(x + i * w / 3, y, w / 3 + (0.5 if i < 2 else 0), h, col)
    else:                                              # red / yellow / red bands along the bar (1:2:1)
        c.rect(x, y, w, h, "#AA151B"); c.rect(x, y + h / 4, w, h / 2, "#F1BF00")
    for a in ((x, y, x + w, y), (x + w, y, x + w, y + h), (x, y + h, x + w, y + h)): c.line(*a, INK, 2)
T = 150; X0, X1 = 0, 760; BH = 150; GAPB = 30
secH = 62 + 2 * BH + GAPB + 64; y = T
for head, fmt, tick, rows in (
    ("Size of the economy", lambda v: f"${v:.2f}tn", lambda v: "$0" if v == 0 else f"${v}tn", (("IT", IT), ("ES", ES))),
    ("Growth in 2026", lambda v: f"+{v:.1f}%", lambda v: f"{v}%", (("IT", gI), ("ES", gE)))):
    sc = (X1 - X0) / 3.0
    with c.group("toplabels"): c.text(0, y + 30, head, 34, INK, "b")
    by = y + 62; bot = by + 2 * BH + GAPB + 12
    with c.group("body"):
        for v in range(4):
            c.line(X0 + v * sc, bot, X0 + v * sc, bot + 10, GREY, 2)
            c.text(X0 + v * sc, bot + 38, tick(v), 24, GREY, "b", "l" if v == 0 else "m")
    for i, (code, val) in enumerate(rows):
        yy = by + i * (BH + GAPB)
        with c.group("body"): flagbar(X0, yy, val * sc, BH, code)
        with c.group("toplabels"): c.text(X0 + val * sc + 16, yy + BH / 2 + 14, fmt(val), 40, INK, "b")
    with c.group("toplabels"): c.line(X0, by - 8, X0, bot, INK, 4); c.line(X0, bot, X1 + 6, bot, GREY, 2)
    y += secH + 120
c.source("Source: IMF World Economic Outlook, Oct 2026 · forecasts for 2026 · current US$ · each chart has its own scale")
c.save(sys.argv[1])
