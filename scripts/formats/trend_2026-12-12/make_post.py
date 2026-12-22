import sys, json, os, datetime as dt
sys.path.insert(0, "/tmp")
from te_lib import *
P = json.load(open("/tmp/work/post.json"))
SLUG = os.environ.get("SLUG", "fed-raising-rates-again")
OUT = os.environ.get("OUTSVG", f"/mnt/user-data/outputs/{SLUG}.svg")
def T(d):
    d = dt.date.fromisoformat(d); return d.year + (d.timetuple().tm_yday - 1) / (366 if d.year % 4 == 0 else 365)
S = [(T(d), lo, hi, d) for d, lo, hi in P["series_upper"]]; TEND = T(P["end"])
RED_D, BLUE_D = "#9F130E", "#0F4498"
FB = solid(BLUE, 0.55, (251, 249, 240))
c = Card()
if os.environ.get("NOTITLE"): c._ty = 20
else: c.title(os.environ.get("T1", "The Fed is raising"), os.environ.get("T2", "interest rates again"))
if os.environ.get("NOSUB"): c.top = c._ty + 60
else: c.subtitle("US Federal Reserve's target range for its key interest rate · January 2020 to December 2026")
x0 = X0 + 62; x1 = 948 - 8; y0 = c.top + 10; y1 = c.bottom - 62
T0, VMAX = 2020.0, 6.0
X = lambda t: x0 + (x1 - x0) * (t - T0) / (TEND - T0)
Y = lambda v: y1 - (y1 - y0) * v / VMAX
def steps(seg, tend):
    pts = []
    for i, (t, lo, hi, _) in enumerate(seg):
        tn = seg[i + 1][0] if i + 1 < len(seg) else tend
        pts += [(X(t), Y(hi)), (X(tn), Y(hi))]
    return pts
cut = next(i for i, s in enumerate(S) if s[3] == "2026-09-17")
hist, hikes = S[:cut], S[cut:]
LH, LR = solid(BLUE, 0.22, (251, 249, 240)), solid(RED, 0.28, (251, 249, 240))
ph = steps(hist, hikes[0][0]); pr = steps(hikes, TEND)
with c.group("body"):
    for v in (2, 4, 6): c.line(x0, Y(v), x1, Y(v), solid(INK, 0.22, (200, 205, 215)), 1.6, "2 9")
    c.polygon([(ph[0][0], y1)] + ph + [(ph[-1][0], y1)], LH)
    c.polygon([(pr[0][0], y1)] + pr + [(pr[-1][0], y1)], LR)
    c.rect(x0, y1 - 2, x1 - x0, 4, INK)
    c.polyline(ph + [pr[0]], BLUE, 6)
    c.polyline(pr, RED, 6)
    c.circle(pr[-1][0], pr[-1][1], 9, RED)
with c.group("labels"):
    for v in (0, 2, 4, 6): c.text(x0 - 12, Y(v) + 7, f"{v}%", 21, GREY, "sb", "r")
    for yr in range(2020, 2027):
        px = X(yr); c.rect(px - 1, y1 + 2, 2, 9, GREY); c.text(px, y1 + 38, str(yr), 22, GREY, "sb", "l" if yr == 2020 else "m")
    # floor
    fx = (X(2020.17) + X(2022.21)) / 2
    c.text(fx, Y(0.25) - 82, "0–0.25%", 40, BLUE_D, "b", "m")
    c.text(fx, Y(0.25) - 50, "Mar 2020 to Mar 2022", 22, INK, "sb", "m")
    # peak
    px = (X(2023.57) + X(2024.72)) / 2
    c.text(px, Y(5.5) - 50, "5.25–5.50%", 40, BLUE_D, "b", "m")
    c.text(px, Y(5.5) - 18, "the peak, from July 2023", 22, INK, "sb", "m")
    # after the cuts
    lx = X(2025.9)
    c.text(lx, Y(3.75) + 50, "3.50–3.75%", 34, BLUE_D, "b", "m")
    c.text(lx, Y(3.75) + 78, "after six cuts", 22, INK, "sb", "m")
    # now
    c.text(x1, Y(4.25) - 118, "4.00–4.25%", 46, RED_D, "b", "r")
    c.text(x1, Y(4.25) - 88, "now, after rises in", 22, INK, "sb", "r")
    c.text(x1, Y(4.25) - 60, "September and December", 22, INK, "sb", "r")
if not os.environ.get("NOFOOT"): c.footer(os.environ.get("FOOT", "Two rises in 2026 followed six cuts in 2024 and 2025"))
c.source("Source: Federal Reserve · federal funds target range, latest decision 9 December 2026")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO"))
