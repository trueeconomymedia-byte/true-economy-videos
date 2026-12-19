#!/usr/bin/env python3
"""FLAGS TO SCALE (series flagscale, user 17 Dec 2026 "the flag visual bit all slightly touching ... a key underneath with the
figures"): 10-25 countries as ONE block of touching flags, each flag's AREA = its share of the total, a rank number on every flag,
and a three-column key underneath (rank, country, figure, optional short fact). For TOTALS that add up (exports, GDP, debt,
population, output) - never for rates or averages (area would mean nothing).
  python3 make_flagscale.py DATA.json OUT_PREFIX     (DATA: see te_flags.py; extra: "fact_head": "TOP EXPORT" (label over the
  fact column; each row's "fact" is then 1-2 words))
DEFAULT KEY (user 19 Dec 2026, "Nice save this"): give "world": <the world total, same unit as value> and the key reads
  (1) bold country name, lighter % of the world total right beside it, small grey amount (row "label" + "amount_unit", e.g. " bags").
Type shrinks by itself for long names / 20-25 countries. Without "world" the old key (name, bold figure, fact) is drawn: use it only
when no verified world total exists. Reference: still_data/flagscale-coffee-2026-12-19.json."""
from te_flags import *
D = load(sys.argv[1]); rows = D["rows"]; M = 56; S = "flagscale"; KC = 3
hd, yb = head(S, D, M); ft, y1 = foot(S, D, M); o = [hd]
kr = math.ceil(len(rows) / KC); kw = (W - 2 * M) / KC; WORLD = D.get("world")
if WORLD:
    if WORLD < sum(r["value"] for r in rows) - 1e-9: print("world total is smaller than the rows added up: check the data"); sys.exit(4)
    for r in rows: p = r["value"] / WORLD * 100; r["pct"] = f"{p:.0f}%" if p >= .95 else f"{p:.1f}%"; r["amt"] = r["label"] + D.get("amount_unit", "")
    Z = 23 if kr <= 5 else 20 if kr <= 7 else 18   # name and % size; shrinks until the widest row fits its column
    def edge(z): return z * 1.35 + max(tw(r["name"], z, 800) + z * .43 + tw(r["pct"], z, 500) for r in rows) + z * .6
    while Z > 13 and edge(Z) + max(tw(r["amt"], max(13, Z * .587), 400) for r in rows) > kw - 14: Z -= .5
RH = round(Z * 1.565) if WORLD else 27
KH = kr * RH; X, Y, WW = M, yb + 30, W - 2 * M; y1 -= 10; HH = y1 - KH - 26 - Y
tot = sum(r["value"] for r in rows)
def worst(row, side): s = sum(row); return max(max(side * side * a / (s * s), s * s / (side * side * a)) for a in row)
def squarify(ar, x, y, w, h, out):
    if not ar: return
    side = min(w, h); row = [ar[0]]; i = 1
    while i < len(ar) and worst(row + [ar[i]], side) <= worst(row, side): row.append(ar[i]); i += 1
    s = sum(row)
    if w >= h:
        cw = s / h; yy = y
        for a in row: out.append((x, yy, cw, a / cw)); yy += a / cw
        squarify(ar[i:], x + cw, y, w - cw, h, out)
    else:
        rh = s / w; xx = x
        for a in row: out.append((xx, y, a / rh, rh)); xx += a / rh
        squarify(ar[i:], x, y + rh, w, h - rh, out)
best = None   # lay out in a space squeezed sideways, trying several squeezes; keep the one whose worst flag is cropped least (flags are 4:3)
for q in [x / 100 for x in range(55, 101, 3)]:
    t = []; squarify([r["value"] / tot * WW * HH * q for r in rows], 0, 0, WW * q, HH, t); t = [(x / q, y, w / q, h) for x, y, w, h in t]
    crop = [max(w / h / (4 / 3), (4 / 3) / (w / h)) for x, y, w, h in t]; sc = max(crop) + sum(crop) / len(crop)
    if best is None or sc < best[0]: best = (sc, t)
tiles = best[1]; G = 1.25
LEFT = {"cn", "us", "au", "sg", "nz", "my", "tw", "gr", "cl", "tr", "pk", "dz", "lr", "cu", "pr", "uy", "tg"}   # detail sits at the hoist: crop from the right
for i, (r, (x, y, w, h)) in enumerate(zip(rows, tiles)):
    x = X + x + G; y = Y + y + G; w -= 2 * G; h -= 2 * G
    o.append(flag(r["code"], x, y, w, h, "t", "xMinYMin" if r["code"] in LEFT else "xMidYMid", 0))
    rr = max(11, min(19, math.sqrt(w * h) * .075)); o.append(dot(x + rr + 7, y + rr + 7, rr, i + 1, True))
ky = y1 - KH
if WORLD:
    for i, r in enumerate(rows):
        x = M + (i // kr) * kw; cy = ky + (i % kr) * RH + RH / 2; nx = x + Z * 1.35; b = cy + Z * .37
        o.append(dot(x + 11, cy, min(11, Z * .48), i + 1)); o.append(T(nx, b, r["name"], Z, INK, 800)); o.append(T(nx + tw(r["name"], Z, 800) + Z * .43, b, r["pct"], Z, INK, 500)); o.append(T(x + edge(Z), b, r["amt"], round(max(13, Z * .587), 1), GREY))
    o.append(ft); save("".join(o), sys.argv[2]); sys.exit()
facts = any(r.get("fact") for r in rows)
nx = 30; vx = nx + max(tw(r["name"], 16) for r in rows) + 10 + max(tw(r["label"], 16.5, 800) for r in rows)
for i, r in enumerate(rows):
    x = M + (i // kr) * kw; cy = ky + (i % kr) * 27 + 13
    o.append(dot(x + 11, cy, 11, i + 1)); o.append(T(x + nx, cy + 6, r["name"], 16, INK, 600)); o.append(T(x + vx, cy + 6, r["label"], 16.5, INK, 800, anchor="end"))
    if r.get("fact"): o.append(T(x + vx + 7, cy + 6, r["fact"], 13, GREY))
if facts and D.get("fact_head"): o.append(T(M + vx + 7, ky - 8, D["fact_head"].upper(), 10.5, GREY, 700))
o.append(ft); save("".join(o), sys.argv[2])
