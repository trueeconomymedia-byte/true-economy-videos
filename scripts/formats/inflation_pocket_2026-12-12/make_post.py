import sys, json, os
sys.path.insert(0, "/tmp")
from te_lib import *
P = json.load(open("/tmp/work/post.json"))
SLUG = os.environ.get("SLUG", "minimum-wage-buying-power")
OUT = os.environ.get("OUTSVG", f"/mnt/user-data/outputs/{SLUG}.svg")
WAGE = P["wage"]; cpi = P["cpi_u_nsa"]; base = cpi["2009-07"]
pts = []
for k, v in cpi.items():
    y, m = map(int, k.split("-")); t = y + (m - 0.5) / 12
    pts.append((t, WAGE * base / v, k))
real_now = pts[-1][1]; lost = WAGE - real_now; lost_pct = 100 * (1 - base / cpi["2026-11"]); prices_up = 100 * (cpi["2026-11"] / base - 1)
need = WAGE * cpi["2026-11"] / base
nums = {"real_now": round(real_now, 2), "lost": round(lost, 2), "lost_pct": round(lost_pct, 1), "prices_up": round(prices_up, 1), "need_today": round(need, 2),
        "real_by_point": {k: round(v, 2) for _, v, k in pts}}
assert nums["real_now"] == 4.65 and nums["lost"] == 2.60 and round(prices_up) == 56 and round(lost_pct) == 36, nums
json.dump(nums, open("/tmp/work/post_numbers.json", "w"), indent=1)

RED_D, BLUE_D2 = "#9F130E", "#0F4498"
FILL_B, FILL_R = solid(BLUE, 0.30, (251, 249, 240)), solid(RED, 0.30, (251, 249, 240))
c = Card()
if os.environ.get("NOTITLE"): c._ty = 20
else: c.title(os.environ.get("T1", "America's $7.25 minimum wage"), os.environ.get("T2", "buys 36% less than in 2009"))
if os.environ.get("NOSUB"): c.top = c._ty + 60
else: c.subtitle("Buying power of the US federal minimum wage, in July 2009 dollars · July 2009 to November 2026")
AX = not os.environ.get("NOAXIS")
x0 = X0 + (58 if AX else 0); x1 = 948 - 14; y0 = c.top - 50; y1 = c.bottom - 62
T0, T1 = pts[0][0], pts[-1][0]; VMAX = 8.0
X = lambda t: x0 + (x1 - x0) * (t - T0) / (T1 - T0)
Y = lambda v: y1 - (y1 - y0) * v / VMAX
line = [(X(t), Y(v)) for t, v, _ in pts]
with c.group("body"):
    # what it still buys (blue) and what rising prices took (red), both on the one dollar scale from zero
    c.polygon([(x0, y1)] + line + [(x1, y1)], FILL_B)
    c.polygon(line + [(x1, Y(WAGE)), (x0, Y(WAGE))], FILL_R)
    if AX:
        for v in (2, 4, 6): c.line(x0, Y(v), x1, Y(v), solid(INK, 0.22, (200, 205, 215)), 1.6, "2 9")
    c.rect(x0, y1 - 2, x1 - x0, 4, INK)
    c.line(x0, Y(WAGE), x1, Y(WAGE), INK, 3, "3 8")
    c.polyline(line, BLUE, 6)
    for (px, py) in line[1:-1]: c.circle(px, py, 4.2, BLUE)
    c.circle(line[0][0], line[0][1], 8, INK); c.circle(line[-1][0], line[-1][1], 9, BLUE)
with c.group("labels"):
    if AX:
        for v in (0, 2, 4, 6): c.text(x0 - 12, Y(v) + 7, f"${v}", 21, GREY, "sb", "r")
    for yr in (2010, 2014, 2018, 2022, 2026):
        px = X(yr + 6.5 / 12); c.rect(px - 1, y1 + 2, 2, 9, GREY); c.text(px, y1 + 38, str(yr), 22, GREY, "sb", "m")
    c.text(x0 + 4, Y(WAGE) - 16, "The wage on the payslip: $7.25 an hour, unchanged since July 2009", 24, INK, "b")
    # the gap
    gx = x1 - 22; gm = (Y(WAGE) + line[-1][1]) / 2
    c.text(gx, Y(WAGE) + 84, f"${lost:.2f}", 62, RED_D, "b", "r")
    c.text(gx, Y(WAGE) + 118, "an hour lost to rising prices", 24, INK, "b", "r")
    # what it buys now
    by = line[-1][1] + 96
    c.text(gx, by, f"${real_now:.2f}", 84, BLUE_D2, "b", "r")
    c.text(gx, by + 40, "what $7.25 buys now,", 26, INK, "b", "r")
    c.text(gx, by + 72, "in July 2009 dollars", 26, INK, "b", "r")
if not os.environ.get("NOFOOT"): c.footer(f"Prices have risen {prices_up:.0f}% since July 2009. The wage has not moved.")
c.source("Source: US Department of Labor · BLS Consumer Price Index (CPI-U), November 2026")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO"))
print(nums)
