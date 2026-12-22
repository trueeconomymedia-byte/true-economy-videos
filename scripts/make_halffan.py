#!/usr/bin/env python3
"""HALF FAN default look (user, 17 Dec 2026, on "Where the world's gold goes": "that looks good also remember this as default but the color bar at
the top matches the largest color used on the chart"). Reference videos/anim_halffan_money-where-gold-goes-2026-12-17-v4-fb.png.

  python3 make_halffan.py DATA.json OUT      -> OUT.svg, OUT-fb.png (1638x2048, Facebook), OUT-ig.png (1080x1350, Instagram + TikTok photo)

DATA.json (sample: playbook/animated/still_data/halffan-sample-gold.json)
  {"title": "Where the world's gold goes",            one line, about 30 characters or fewer (Times-style bold, full width)
   "sub": "Share of gold demand, July to September 2026",
   "centre": ["1,225 tonnes", "in three months"],     the total + a short grey line
   "columns": ["Tonnes", "On a year earlier"],        0, 1 or 2 right-hand table columns
   "source": "Source: ...",                           ONE line
   "parts": [{"name": "Jewellery", "value": 340.1, "cells": ["340", "-19%"], "col": "#E8B83A", "story": false, "pct": 28}, ...]}
  2-5 parts, in wheel order left to right = table order, normally largest first. "story": true = bold row. "pct" optional (published share);
  otherwise computed from value. "col" from te_palette, chosen by what the part is; neighbours clearly different.
Built in: the dash above the headline takes the colour of the LARGEST part; segments joined (no gaps); ONLY the percentages on the wheel, one
small size; names in the table, matched by colour square; cells starting + are green, starting - are red; every other text in Lora;
cream background, equal 64 px border, fixed footer of the day. Angle = share of 180 degrees (checked)."""
import sys, os, re, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_footer import footer, pick
from PIL import Image, ImageFont
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]; P = d["parts"]; W, H, B = 1080, 1350, 64; INK, MUT, GRID, BG = "#141414", "#5A554B", "#D5CDBD", "#FBF9F0"
GREEN, RED = "#2E8F6C", "#D94437"; BODY, TITLE = "Lora", "Liberation Serif"
assert 2 <= len(P) <= 5, "half fan takes 2-5 parts"
TOT = sum(p["value"] for p in P); pct = [p.get("pct", round(p["value"] / TOT * 100)) for p in P]
for p, q in zip(P, pct): assert abs(p["value"] / TOT * 100 - q) <= 1, f"{p['name']}: printed {q}% does not match its value"
if sum(pct) != 100: print("NOTE: percentages add to", sum(pct), "- say 'percentages rounded' in the source line")
BAR = max(P, key=lambda p: p["value"])["col"]
_c = {}
def tw(s, z, fam=BODY, wt=600):
    if (fam, wt) not in _c:
        f = ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={200 if wt >= 600 else 80}"], capture_output=True, text=True).stdout, 200)
        try: f.set_variation_by_axes([wt])
        except Exception: pass
        _c[fam, wt] = f
    return _c[fam, wt].getlength(s) * z / 200
def fit(s, z, mw, fam=BODY, wt=600):
    while z > 9 and tw(s, z, fam, wt) > mw: z -= .5
    return z
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def T(x, y, s, z, wt=600, c=INK, a="start", fam=BODY):
    s = s.replace("&", "&amp;").replace("<", "&lt;"); o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{z:.1f}" font-weight="{wt}" fill="{c}" text-anchor="{a}">{s}</text>')
def R(x, y, w, h, c): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>')
def on(h):
    r, g, b = [(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    return "#FFFFFF" if 1.05 / (.2126 * r + .7152 * g + .0722 * b + .05) > 3.8 else INK
CW = W - 2 * B; title = d["title"].replace("'", "\u2019")
R(B, B, 96, 4, BAR); ts = fit(title, 90, CW, TITLE, 700)
if ts < 56: print("WARNING: headline too long for one strong line, shorten it")
y = B + 30 + ts * .70; T(B, y, title, ts, 700, fam=TITLE)
ss = fit(d["sub"], 29, CW, wt=500); y += ss + 20; T(B, y, d["sub"], ss, 500, MUT); y0 = y + 34
f, ft = footer(os.environ.get("TE_FOOTER") or pick("halffan"), B, W - B, H - B, d["source"], h=46, size=16.5, ink=INK, muted=MUT, font=BODY, bleed_right=W); o.append(f); y1 = ft - 34
n = len(P); th = 44 + n * 74 if n < 5 else 370; Ro = min(CW / 2, y1 - y0 - th - 40); Ri = Ro * .52; cx = W / 2; slack = y1 - y0 - th - Ro - 40; cy = y0 + Ro + slack * .35
pol = lambda r, a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
c = 0
for i, p in enumerate(P):
    a0 = 180 - 180 * c / TOT; c += p["value"]; a1 = 180 - 180 * c / TOT; print(f"{p['name']}: {a0 - a1:.2f} deg, {(a0 - a1) / p['value'] * TOT / 1.8:.3f}% per 1%")
    a2 = a1 - (.15 if i < n - 1 else 0); k = max(6, int(a0 - a2)); q = [pol(Ro, a0 + (a2 - a0) * j / k) for j in range(k + 1)] + [pol(Ri, a2 + (a0 - a2) * j / k) for j in range(k + 1)]
    o.append('<path d="M' + " L".join(f"{u:.2f},{v:.2f}" for u, v in q) + f' Z" fill="{p["col"]}"/>')
c = 0
for p, q in zip(P, pct):
    x, yy = pol((Ro + Ri) / 2, 180 - 180 * (c + p["value"] / 2) / TOT); c += p["value"]; z = min(46, math.radians(180 * p["value"] / TOT) * (Ro + Ri) / 2 * .72); T(x, yy + z * .35, f"{q}%", z, 600, on(p["col"]), "middle")
z = fit(d["centre"][0], 60, Ri * 1.5, wt=700); T(cx, cy - Ri * .18 - z * .1, d["centre"][0], z, 700, a="middle"); z2 = fit(d["centre"][1], z * .6, Ri * 1.5, wt=500); T(cx, cy - Ri * .18 + z * .69, d["centre"][1], z2, 500, MUT, "middle")
ty = cy + 40 + slack * .2; rh = min((y1 - ty - 44) / n, 74); fs = min(29, rh * .5); cols = d.get("columns", []); xs = [W - B - CW * .27, W - B][-len(cols):] if cols else []
for x, h in zip(xs, cols): T(x, ty + 28, h, fit(h, fs * .72, CW * .25, wt=500), 500, MUT, "end")
for i, p in enumerate(P):
    ya = ty + 44 + i * rh; yc = ya + rh / 2 + fs * .35; b = 700 if p.get("story") else 500; R(B, ya - .75, CW, 1.5, GRID); R(B, ya + rh / 2 - fs * .42, fs * .84, fs * .84, p["col"]); T(B + fs * 1.3, yc, p["name"], fit(p["name"], fs, (xs[0] - B if xs else CW) - fs * 1.3 - (130 if xs else 0)), b)
    for x, s in zip(xs, p.get("cells", [])):
        s = s.replace("-", "\u2212") if re.match(r"-\d", s) else s; up, dn = s.startswith("+"), s.startswith("\u2212"); T(x, yc, s, fs, max(b, 600) if up or dn else b, GREEN if up else RED if dn else INK, "end")
o.append("</svg>"); open(OUT + ".svg", "w").write("\n".join(o))
subprocess.run(["rsvg-convert", "-f", "pdf", OUT + ".svg", "-o", OUT + ".pdf"], check=True)        # PDF first: exact text positions at every size
for tag, w, h in (("-fb", 1638, 2048), ("-ig", 1080, 1350)):
    subprocess.run(["pdftocairo", "-png", "-singlefile", "-scale-to-x", str(w * 2), "-scale-to-y", str(h * 2), OUT + ".pdf", OUT + tag], check=True)
    Image.open(OUT + tag + ".png").convert("RGB").resize((w, h), Image.LANCZOS).save(OUT + tag + ".png")
os.remove(OUT + ".pdf"); print("ok", OUT, "dash", BAR)
