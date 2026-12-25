#!/usr/bin/env python3
"""Ranked-map drafts for 25 Dec 2026 (EU inflation, HICP Nov 2026). python3 draw.py SPEC.json OUT.png
Same verified numbers as /tmp/rm/data.json; ties share a rank. Layouts:
 classic   ranked bars left, map bottom-right (house layout)
 maptop    map across the top, bars in two columns below
 twocol    bars in two columns (1-13, 14-26), small map strip on the right
 mapbig    big map with each country's value on it, compact ranked list on the left
 dots      one dot per country on a single 0-11% axis (dot strip), names beside, map inset
 table     ranked table with a value bar in each row, map top right
 tiles     map with rank circles + bars underneath as a 2-row column chart
Spec keys: size "WxH", bg, ink, muted, land, stops [low..high colours] or kit colours {low, mid, high}, tf (title font), tw, ts,
 bf (body font), title [lines], sub, align (left|centre), logo full|text|none, logopos br|tr, footer variant, notitle (chart only)."""
import sys, json, html, subprocess, os, math
sys.path.insert(0, "/tmp/tev/scripts")
from PIL import ImageFont
import te_footer
from te_logo import logo
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]
D = json.load(open("/tmp/rm/data.json")); rows = sorted(D["rows"], key=lambda r: -r["value"]); n = len(rows)
rank = []; prev = None
for i, r in enumerate(rows): rank.append(i + 1 if r["value"] != prev else rank[-1]); prev = r["value"]
W, H = map(int, S.get("size", "1080x1350").split("x"))
BG = S.get("bg", "#FAF7F0"); INK = S.get("ink", "#141414"); MUT = S.get("muted", "#5A5A5A"); LAND = S.get("land", "#E6E1D8")
TF = S.get("tf", "PT Serif"); TW_ = S.get("tw", 700); BF = S.get("bf", "Inter"); M = S.get("m", 56)
E = lambda t: html.escape(str(t), quote=False)
def fpath(fam, wt=400):
    p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400:80,500:100,600:180,700:200,800:205}.get(wt,80) }"], capture_output=True, text=True).stdout
    return p
_fc = {}
def tw(t, fam, wt, size):
    k = (fam, wt)
    if k not in _fc: _fc[k] = fpath(fam, wt)
    try: return ImageFont.truetype(_fc[k], int(size)).getlength(t)
    except Exception: return len(t) * size * 0.55
def hx(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def mix(a, b, t): a, b = hx(a), hx(b); return "#%02X%02X%02X" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
STOPS = S.get("stops") or ["#2E8F6C", "#B5D9CB", "#F5E3B5", "#E8B83A", "#DD7F2E", "#A65A0A", "#D94437", "#9F130E"]
vmax = rows[0]["value"]; vmin = rows[-1]["value"]
def heat(v):
    t = (v - vmin) / (vmax - vmin)
    if S.get("continuous"):
        k = min(len(STOPS) - 2, int(t * (len(STOPS) - 1))); f = t * (len(STOPS) - 1) - k; return mix(STOPS[k], STOPS[k + 1], f)
    if len(STOPS) == 8: EDG = [0.03, 0.08, 0.22, 0.38, 0.53, 0.68, 0.84]; return STOPS[sum(t > e for e in EDG)]
    return STOPS[min(len(STOPS) - 1, int(t * len(STOPS)))]
def dark(c): r, g, b = hx(c); return 0.299 * r + 0.587 * g + 0.114 * b < 150
def T(x, y, s, size, col=None, wt=500, anchor="start", fam=None, italic=False, halo=None):
    st = f' stroke="{halo}" stroke-width="4" paint-order="stroke"' if halo else ""
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam or BF}" font-weight="{wt}" font-size="{size:.1f}" fill="{col or INK}" text-anchor="{anchor}"{" font-style=\"italic\"" if italic else ""}{st}>{E(s)}</text>')
def lab(r): return r.get("label", r["name"])
def val(v): return f"{v:.1f}%"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>']
# ---- header ----
y = M
CF = S.get("chartfirst")
if CF: S["notitle"] = True
if not S.get("notitle"):
    lines = S.get("title", D["title"]); ts = S.get("ts", 56)
    while max(tw(l, TF, TW_, ts) for l in lines) > W - 2 * M - (190 if S.get("logopos") == "tr" else 0) and ts > 30: ts -= 2
    ax = W / 2 if S.get("align") == "centre" else M; an = "middle" if S.get("align") == "centre" else "start"
    dh = {"thick": 9, "thin": 4}.get(S.get("dash"), 0)
    if dh: o.append(f'<rect x="{ax if an == "start" else W / 2 - 48:.1f}" y="{M:.1f}" width="96" height="{dh}" fill="{INK}"/>')
    y = M + (26 + dh if dh else 0) + ts * 0.85
    for l in lines: T(ax, y, l, ts, INK, TW_, an, TF); y += ts * 1.1
    sub = S.get("sub", D["sub"])
    if sub: T(ax, y + 6, sub, S.get("subsize", 23), MUT, 400, an, BF, S.get("subitalic", False)); y += 30
    y += 8
if S.get("notitle") and S.get("keepsub"):
    T(M, M + 20, D["sub"], 23, MUT, 400); y = M + 46
if S.get("logo", "full") != "none" and S.get("logopos") == "tr":
    o.append(logo(W - M, M - 6, 52, text=True, mark=S.get("logo") != "text", dark=dark(BG)))
# ---- footer ----
fv = S.get("footer", "rule_above")
if S.get("logo", "full") == "full" and S.get("logopos", "br") == "br":
    fsvg, ftop = te_footer.footer(fv, M, W - M, H - 34, D["source"], h=38, size=15, ink=INK, muted=MUT, font=BF, bleed_right=W, dark=dark(BG))
    o.append(fsvg); bot = ftop - 26
else:
    if S.get("logo") == "text" and S.get("logopos", "br") == "br": o.append(logo(W - M, H - 34 - 40, 42, text=True, mark=False, dark=dark(BG)))
    T(M, H - 40, D["source"], 15, MUT, 500, "start", BF); o.append(f'<rect x="{M}" y="{H - 68}" width="{W - 2 * M}" height="1.6" fill="{INK}"/>'); bot = H - 92
top = y + 18
if CF:
    ts = S.get("ts", 46); t1 = " ".join(S.get("title", D["title"]))
    while tw(t1, TF, TW_, ts) > W - 2 * M and ts > 26: ts -= 1
    ax = W / 2 if S.get("align") == "centre" else M; an = "middle" if S.get("align") == "centre" else "start"
    sub = S.get("sub", D["sub"]); T(ax, bot - 4, sub, 21, MUT, 400, an); T(ax, bot - 40, t1, ts, INK, TW_, an, TF)
    bot = bot - 40 - ts - 50; top = M + (70 if S.get("logo", "full") != "none" and S.get("logopos") in ("tr", "tl") else 10)
    if S.get("logopos") == "tl": o.append(logo(M + 190, M - 6, 52, text=True, mark=S.get("logo") != "text", dark=dark(BG)))
AVG = 3.7
LAY = S.get("layout", "classic")
def geo(w, h, region=(-26, 36, 35.2, 71.5)):
    out = f"/tmp/rm/geo-{int(w)}x{int(h)}.json"
    if not os.path.exists(out):
        subprocess.run(["node", "/tmp/geo/geo_region.mjs", str(int(w)), str(int(h)), *map(str, region), out, "/tmp/tev/scripts/assets/geo/countries-10m.json"], check=True, capture_output=True)
    return {g["name"]: g for g in json.load(open(out)) if g["area"] < w * h * 0.5}
def drawmap(X, Y, w, h, labels="rank", circ=11, region=(-26, 36, 35.2, 71.5), shadow=True):
    G = geo(w, h, region); rk = {r["name"]: (rank[i], r) for i, r in enumerate(rows)}
    o.append(f'<g transform="translate({X:.1f},{Y:.1f})">')
    for nm, g in G.items():
        if nm in rk: continue
        o.append(f'<path d="{g["d"]}" fill="{LAND}" stroke="{BG}" stroke-width="0.8"/>')
    for nm, (k, r) in rk.items():
        c = heat(r["value"]); dd = G[nm]["d"]
        if shadow: o.append(f'<path d="{dd}" fill="#000" opacity="0.10" transform="translate(3,4)"/>')
        o.append(f'<path d="{dd}" fill="{c}" stroke="#FFFFFF" stroke-width="1.4"/>')
    for nm, (k, r) in rk.items():
        g = G[nm]; c = heat(r["value"])
        if labels == "rank":
            o.append(f'<circle cx="{g["cx"]:.1f}" cy="{g["cy"]:.1f}" r="{circ}" fill="{c}" stroke="{"#FFFFFF" if dark(c) else INK}" stroke-width="1.3"/>')
            T(g["cx"], g["cy"] + circ * 0.37, str(k), circ * 1.05, "#FFFFFF" if dark(c) else INK, 800, "middle")
        elif labels == "value" and g["area"] > 900:
            T(g["cx"], g["cy"] + 5, f'{r["value"]:.1f}', 14 if g["area"] > 3000 else 11.5, "#FFFFFF" if dark(c) else INK, 800, "middle", halo=None)
    o.append('</g>')
def bars(X0, Y0, Y1, rs, idx0, LMAX, rowh=None, nsize=17, vsize=18, rk_on=True, NW=None):
    rh = rowh or (Y1 - Y0) / len(rs); bh = min(S.get("bar_h", 22), rh * 0.68)
    NW = NW or max(tw(lab(r), BF, 600, nsize) for r in rs)
    for j, r in enumerate(rs):
        i = idx0 + j; cy = Y0 + rh * (j + 0.5); c = heat(r["value"]); L = max(4, LMAX * r["value"] / vmax)
        T(X0 + NW, cy + nsize * 0.35, lab(r), nsize, INK, 600, "end")
        cx = X0 + NW + 16
        if rk_on: T(cx, cy + 4.5, str(rank[i]), 12.5, MUT, 700, "middle")
        bx = cx + 14; rad = S.get("radius", 3)
        o.append(f'<rect x="{bx:.1f}" y="{cy - bh / 2:.1f}" width="{L:.1f}" height="{bh:.1f}" rx="{rad}" fill="{c}"/>')
        T(bx + L + 7, cy + vsize * 0.36, val(r["value"]), vsize, INK, 800, "start", halo=BG)
    if S.get("avg"):
        xa = X0 + NW + 30 + LMAX * AVG / vmax
        o.append(f'<line x1="{xa:.1f}" y1="{Y0 - 6:.1f}" x2="{xa:.1f}" y2="{Y0 + rh * len(rs):.1f}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="3 4"/>')
        T(xa + 4, Y0 - 10, "EU average 3.7%", 13, INK, 700)
    return NW
NWall = max(tw(lab(r), BF, 600, 17) for r in rows)
if LAY == "classic":
    mw, mh = W * 0.55, (bot - top) * 0.62; mx, my = W - M - mw + 10, bot - mh
    drawmap(mx, my, mw, mh)
    bars(M, top, bot, rows, 0, W - 2 * M - NWall - 30 - 70)
elif LAY == "maptop":
    mh = (bot - top) * 0.40; drawmap(M, top, W - 2 * M, mh, circ=10)
    half = (n + 1) // 2; y0 = top + mh + 22; colw = (W - 2 * M - 30) / 2
    NW = max(tw(lab(r), BF, 600, 16) for r in rows)
    bars(M, y0, bot, rows[:half], 0, colw - NW - 30 - 58, nsize=16, vsize=16, NW=NW)
    bars(M + colw + 30, y0, bot, rows[half:], half, colw - NW - 30 - 58, rowh=(bot - y0) / half, nsize=16, vsize=16, NW=NW)
elif LAY == "twocol":
    half = (n + 1) // 2; colw = (W - 2 * M - 40) / 2; NW = max(tw(lab(r), BF, 600, 17) for r in rows)
    bars(M, top, bot, rows[:half], 0, colw - NW - 30 - 62, NW=NW)
    bars(M + colw + 40, top, bot, rows[half:], half, colw - NW - 30 - 62, rowh=(bot - top) / half, NW=NW)
elif LAY == "mapbig":
    lw = 300; rh = (bot - top) / n
    for i, r in enumerate(rows):
        cy = top + rh * (i + 0.5); c = heat(r["value"])
        o.append(f'<rect x="{M}" y="{cy - rh * 0.38:.1f}" width="34" height="{rh * 0.76:.1f}" rx="3" fill="{c}"/>')
        T(M + 17, cy + 5, str(rank[i]), 13, "#FFFFFF" if dark(c) else INK, 800, "middle")
        T(M + 46, cy + 6, lab(r), 16.5, INK, 600); T(M + lw - 20, cy + 6, val(r["value"]), 16.5, INK, 800, "end")
    drawmap(M + lw, top, W - 2 * M - lw + 20, bot - top, labels="value")
elif LAY == "dots":
    ax0, ax1 = M + 130, W - M - 20; scale = lambda v: ax0 + (ax1 - ax0) * v / 7.0
    mh = (bot - top) * 0.36; drawmap(W - M - W * 0.40, top, W * 0.40, mh, circ=9)
    y0 = top + mh + 30; rh = (bot - y0 - 40) / n
    for t in range(0, 8, 1):
        x = scale(t); o.append(f'<line x1="{x:.1f}" y1="{y0 - 8:.1f}" x2="{x:.1f}" y2="{bot - 30:.1f}" stroke="{S.get("grid", "#DDD6C8")}" stroke-width="1"/>')
        T(x, bot - 8, f"{t}%", 14, MUT, 600, "middle")
    for i, r in enumerate(rows):
        cy = y0 + rh * (i + 0.5); c = heat(r["value"]); x = scale(r["value"])
        o.append(f'<line x1="{ax0:.1f}" y1="{cy:.1f}" x2="{x:.1f}" y2="{cy:.1f}" stroke="{c}" stroke-width="2"/>')
        o.append(f'<circle cx="{x:.1f}" cy="{cy:.1f}" r="{min(9, rh * 0.42):.1f}" fill="{c}"/>')
        T(ax0 - 12, cy + 5, f"{rank[i]}  {lab(r)}", 14.5, INK, 600, "end"); T(x + 13, cy + 5, val(r["value"]), 14.5, INK, 800)
    if S.get("avg"):
        xa = scale(AVG); o.append(f'<line x1="{xa:.1f}" y1="{y0 - 14:.1f}" x2="{xa:.1f}" y2="{bot - 30:.1f}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="3 4"/>'); T(xa + 4, y0 - 16, "EU average 3.7%", 13, INK, 700)
    S["note"] = False
elif LAY == "table":
    mw, mh = W * 0.42, (bot - top) * 0.40; drawmap(W - M - mw, top, mw, mh, circ=9)
    rh = (bot - top) / n
    for i, r in enumerate(rows):
        cy = top + rh * (i + 0.5); c = heat(r["value"])
        if i % 2 == 0: o.append(f'<rect x="{M}" y="{cy - rh / 2:.1f}" width="{(W - 2 * M) * 0.52:.1f}" height="{rh:.1f}" fill="{S.get("stripe", "#F0EBE0")}"/>')
        T(M + 14, cy + 5.5, str(rank[i]), 15, MUT, 700); T(M + 52, cy + 5.5, lab(r), 16.5, INK, 600)
        x0 = M + 210; L = 210 * r["value"] / vmax
        o.append(f'<rect x="{x0}" y="{cy - rh * 0.28:.1f}" width="{L:.1f}" height="{rh * 0.56:.1f}" fill="{c}"/>')
        T(x0 + 210 + 50, cy + 5.5, val(r["value"]), 16.5, INK, 800, "end")
elif LAY == "bubbles":
    lw = 290; rh = (bot - top) / n
    for i, r in enumerate(rows):
        cy = top + rh * (i + 0.5); c = heat(r["value"])
        T(M, cy + 5.5, f"{rank[i]}", 14, MUT, 700); T(M + 34, cy + 5.5, lab(r), 16, INK, 600); T(M + lw - 24, cy + 5.5, val(r["value"]), 16, INK, 800, "end")
        o.append(f'<circle cx="{M + lw - 10:.1f}" cy="{cy:.1f}" r="5" fill="{c}"/>')
    mx, my, mw, mh = M + lw + 10, top, W - 2 * M - lw - 10, bot - top; G = geo(mw, mh)
    o.append(f'<g transform="translate({mx:.1f},{my:.1f})">')
    for nm, g in G.items(): o.append(f'<path d="{g["d"]}" fill="{LAND}" stroke="{BG}" stroke-width="0.9"/>')
    for i, r in sorted(enumerate(rows), key=lambda x: -x[1]["value"]):
        g = G[r["name"]]; rr = 26 * math.sqrt(r["value"] / vmax); c = heat(r["value"])
        o.append(f'<circle cx="{g["cx"]:.1f}" cy="{g["cy"]:.1f}" r="{rr:.1f}" fill="{c}" fill-opacity="0.88" stroke="{BG}" stroke-width="1.5"/>')
    o.append('</g>'); T(W - M, bot + 2, "Circle area = inflation rate", 13, MUT, 400, "end", italic=True); S["note"] = False
elif LAY == "split":
    above = [(i, r) for i, r in enumerate(rows) if r["value"] > AVG]; below = [(i, r) for i, r in enumerate(rows) if r["value"] <= AVG]
    colw = (W - 2 * M - 40) / 2; rh = (bot - top - 50) / max(len(above), len(below))
    for k, (grp, head) in enumerate(((above, f"Above the EU average of 3.7%"), (below, "At or below 3.7%"))):
        X = M + k * (colw + 40); T(X, top + 18, head, 18, INK, 800); o.append(f'<rect x="{X}" y="{top + 30}" width="{colw:.1f}" height="2" fill="{INK}"/>')
        for j, (i, r) in enumerate(grp):
            cy = top + 50 + rh * (j + 0.5); c = heat(r["value"]); L = (colw - 200) * r["value"] / vmax
            T(X, cy + 5.5, f"{rank[i]}", 13, MUT, 700); T(X + 28, cy + 5.5, lab(r), 15.5, INK, 600)
            o.append(f'<rect x="{X + 128:.1f}" y="{cy - rh * 0.3:.1f}" width="{L:.1f}" height="{rh * 0.6:.1f}" fill="{c}"/>'); T(X + 134 + L, cy + 5.5, val(r["value"]), 15, INK, 800)
elif LAY == "columns":
    mh = (bot - top) * 0.50; drawmap(M + (W - 2 * M) * 0.10, top, (W - 2 * M) * 0.80, mh, circ=10)
    y0 = top + mh + 20; base = bot - 70; cw = (W - 2 * M) / n
    for i, r in enumerate(rows):
        x = M + cw * i; h = (base - y0 - 26) * r["value"] / vmax; c = heat(r["value"])
        o.append(f'<rect x="{x + 3:.1f}" y="{base - h:.1f}" width="{cw - 6:.1f}" height="{h:.1f}" fill="{c}"/>')
        T(x + cw / 2, base - h - 6, f'{r["value"]:.1f}', 12.5, INK, 800, "middle")
        o.append(f'<text transform="translate({x + cw / 2 + 4:.1f},{base + 10:.1f}) rotate(-60)" font-family="{BF}" font-weight="600" font-size="13" fill="{INK}" text-anchor="end">{E(lab(r))}</text>')
    o.append(f'<rect x="{M}" y="{base:.1f}" width="{W - 2 * M}" height="2" fill="{INK}"/>')
    if S.get("avg"):
        ya = base - (base - y0 - 26) * AVG / vmax
        o.append(f'<line x1="{M}" y1="{ya:.1f}" x2="{W - M}" y2="{ya:.1f}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="3 4"/>'); T(W - M, ya - 6, "EU average 3.7%", 13, INK, 700, "end")
if not D.get("note"): pass
elif S.get("note", True) and LAY in ("classic",):
    T(W - M, top + (bot - top) * 0.36 - 10, D["note"], 16, MUT, 400, "end", italic=True)
elif S.get("note", True):
    T(W - M, bot + 2, D["note"], 13, MUT, 400, "end", italic=True)
o.append("</svg>")
open(OUT.replace(".png", ".svg"), "w").write("\n".join(o))
subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), OUT.replace(".png", ".svg"), "-o", OUT], check=True)
print("ok", OUT, W, H)
