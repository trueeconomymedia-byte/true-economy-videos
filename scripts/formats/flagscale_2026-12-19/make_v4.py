#!/usr/bin/env python3
"""FLAGS TO SCALE (series flagscale, user 17 Dec 2026 "the flag visual bit all slightly touching ... a key underneath with the
figures"): 10-25 countries as ONE block of touching flags, each flag's AREA = its share of the total, a rank number on every flag,
and a three-column key underneath (rank, country, figure, optional short fact). For TOTALS that add up (exports, GDP, debt,
population, output) - never for rates or averages (area would mean nothing).
  python3 make_flagscale.py DATA.json OUT_PREFIX     (DATA: see te_flags.py; extra: "fact_head": "TOP EXPORT" (label over the
  fact column; each row's "fact" is then 1-2 words))"""
import sys; sys.path.insert(0,"/tmp/tev/scripts")
from te_flags import *
D = load(sys.argv[1]); rows = D["rows"]; M = 56; S = "flagscale"; KC = 3
hd, yb = head(S, D, M); ft, y1 = foot(S, D, M); o = [hd]
kr = math.ceil(len(rows) / KC); KH = kr * 36; X, Y, WW = M, yb + 30, W - 2 * M; y1 -= 10; HH = y1 - KH - 26 - Y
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
ky = y1 - KH; kw = WW / KC   # v4 key (user 19 Dec 2026): bold country name, lighter % right next to it, then small grey bags
nx = 31; GP = 10; fx = nx + max(tw(r["name"], 23, 800) + GP + tw(r["label"], 23, 500) for r in rows) + 14
for i, r in enumerate(rows):
    x = M + (i // kr) * kw; cy = ky + (i % kr) * 36 + 18
    o.append(dot(x + 11, cy, 11, i + 1)); o.append(T(x + nx, cy + 8.5, r["name"], 23, INK, 800)); o.append(T(x + nx + tw(r["name"], 23, 800) + GP, cy + 8.5, r["label"], 23, INK, 500)); o.append(T(x + fx, cy + 8, r["fact"], 13.5, GREY))
print("key right edge", fx + max(tw(r["fact"], 13.5, 400) for r in rows), "of", kw)
o.append(ft); save("".join(o), sys.argv[2])
