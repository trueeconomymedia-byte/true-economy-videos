#!/usr/bin/env python3
"""Half fan 29 Dec 2026: Premier League clubs' revenue by stream, 2024/25 vs 2023/24 (Deloitte Annual Review of Football Finance 2026, Chart 7, £m).
  python3 build.py OUT.svg SPEC.json     forms: fan donut waffle treemap bubbles stack2 bars change slope bar100"""
import sys, math, json, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo
from te_footer import footer
import te_headbar
from PIL import ImageFont
# key, name, £m 2024/25, £m 2023/24
D = [("tv", "TV and media rights", 3364, 3285), ("com", "Commercial", 2399, 2122), ("match", "Matchday", 1042, 909)]
TOT, TOT0 = sum(d[2] for d in D), sum(d[3] for d in D)
assert TOT == 6805 and TOT0 == 6316   # Deloitte prints 6,315: stream rounding
PC = {d[0]: round(d[2] / TOT * 100) for d in D}; PC0 = {d[0]: round(d[3] / TOT0 * 100) for d in D}; CH = {d[0]: round((d[2] / d[3] - 1) * 100) for d in D}
assert PC == {"tv": 49, "com": 35, "match": 15} and PC0 == {"tv": 52, "com": 34, "match": 14} and CH == {"tv": 2, "com": 13, "match": 15}
S = dict(W=1080, H=1350, B=64, bg="#FBF9F0", ink="#141414", muted="#5A554B", grid="#D5CDBD", tfont="Liberation Serif", tw=700, body="DM Sans",
         title=["Premier League clubs’ income"], tsize=90, sub="Share of the 20 clubs’ revenue, 2024/25 season", align="left", bar="top_thin", form="fan", table=True,
         order=["tv", "com", "match"], col=dict(tv="#3A6FC4", com="#9C4A8C", match="#E8B83A"),
         src="Source: Deloitte Annual Review of Football Finance 2026 · percentages rounded", foot="logo_underline", logo="full", layout="top", hole=.46,
         centre=["£6.8bn", "in one season"], radius=0, take=None, kicker=None, bare=False, gap=34)
if len(sys.argv) > 2: S.update(json.load(open(sys.argv[2])))
W, H, B, INK, MUT, BG, COL = S["W"], S["H"], S["B"], S["ink"], S["muted"], S["bg"], S["col"]
BY = {d[0]: d for d in D}; O = [BY[k] for k in S["order"]]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', f'<rect width="{W}" height="{H}" fill="{BG}"/>']
_c = {}
def tw(s, size, fam=None, wt=600):
    fam = fam or S["body"]; k = (fam, wt)
    if k not in _c:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={200 if wt >= 600 else 80}"], capture_output=True, text=True).stdout
        f = ImageFont.truetype(p, 200)
        try: f.set_variation_by_axes([min(max(wt, a["minimum"]), a["maximum"]) if b"eight" in (a["name"] if isinstance(a["name"], bytes) else a["name"].encode()) else a["default"] for a in f.get_variation_axes()])
        except Exception: pass
        _c[k] = f
    return _c[k].getlength(s) * size / 200
def fit(s, size, mw, fam=None, wt=600):
    while size > 9 and tw(s, size, fam, wt) > mw: size -= .5
    return size
def T(x, y, s, size, wt=600, fill=None, a="start", fam=None, it=False):
    s = s.replace("&", "&amp;")
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam or S["body"]}" font-size="{size:.1f}" font-weight="{wt}" fill="{fill or INK}" text-anchor="{a}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{s}</text>')
def R(x, y, w, h, c, r=None): out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{S["radius"] if r is None else r}" fill="{c}"/>')
def L(x0, y0, x1, y1, c=None, w=1.6, dash=None): out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{c or INK}" stroke-width="{w}"{f" stroke-dasharray=%s{dash}%s" % (chr(34), chr(34)) if dash else ""}/>')
def on(h):
    r, g, b = [(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    return "#FFFFFF" if 1.05 / (.2126 * r + .7152 * g + .0722 * b + .05) > 3.8 else "#141414"
sg = lambda v: f"+{v}%" if v > 0 else f"−{abs(v)}%"
CW = W - 2 * B; CX = W / 2; ax, an = (B, "start") if S["align"] == "left" else (CX, "middle")
tl, tf = S["title"], S["tfont"]
# ---- header
y = B
if S["layout"] == "chartfirst":
    sy = H - B; T(B, sy - 4, S["src"], fit(S["src"], 16, CW, None, 500), 500, MUT)
    ss = fit(S["sub"], 27, CW, None, 500); yb = sy - 62; T(ax, yb, S["sub"], ss, 500, MUT, an)
    ts = fit(tl[0], 96, CW, tf, S["tw"]); yt = yb - ss - 22; T(ax, yt, tl[0], ts, S["tw"], None, an, tf)
    Y0, Y1 = B, yt - ts * .78 - 58
    if S["logo"] != "none": out.append(logo(W - 40 if S.get("lside", "r") == "r" else 40 + 165, 40, 58, mark=S["logo"] == "full"))
else:
    tx = B
    if not S["bare"]:
        left = S["bar"] and S["bar"].startswith("left")
        if S["kicker"]: T(ax, y + 20, S["kicker"], 24, 700, S.get("accent", "#D94437"), an); y += 42
        if S["bar"] and not left:
            sp = te_headbar.spec(S["bar"], W); out.append(te_headbar.svg(S["bar"], B if an == "start" else CX - 48, y, card_w=W, ink=S.get("barcol", INK))); y += sp["t"] + sp["gap"]
        if left: sp = te_headbar.spec(S["bar"], W); tx = B + sp["t"] + sp["gap"]
        ts = min(fit(l, S["tsize"], W - B - tx, tf, S["tw"]) for l in tl); ytop = y; y += ts * .70
        for i, l in enumerate(tl): T(tx if an == "start" else CX, y + i * ts * 1.12, l, ts, S["tw"], None, an, tf)
        y += (len(tl) - 1) * ts * 1.12
        if left: out.append(te_headbar.svg(S["bar"], B, ytop, y + 4, card_w=W, ink=INK))
    if S["sub"]:
        ss = fit(S["sub"], S.get("ssize", 29), W - B - tx, None, 500); y += ss + (20 if not S["bare"] else -4); T(tx if an == "start" else CX, y, S["sub"], ss, 500, MUT, an)
    Y0 = y + S["gap"]
    if S["logo"] == "full": f_, ft = footer(S["foot"], B, W - B, H - B, S["src"], h=S.get("lh", 46), size=16.5, ink=INK, muted=MUT, font=S["body"], bleed_right=W); out.append(f_)
    else:
        lw = 0
        if S["logo"] == "text": out.append(logo(W - B, H - B - 60, 62, mark=False)); lw = 185
        sz = fit(S["src"], 16.5, CW - lw, None, 500); T(B, H - B - 5, S["src"], sz, 500, MUT); ft = H - B - (60 if lw else 24)
        if S["foot"] == "rule_above": L(B, ft - 10, W - B, ft - 10, INK, 2.2); ft -= 12
    Y1 = ft - S.get("gapb", 34)
    if S["take"]: sz = fit(S["take"], 27, CW, None, 700); T(ax, Y1, S["take"], sz, 700, None, an); Y1 -= sz + 26
X0, X1 = B, W - B
def short(n): return {"TV and media rights": ["TV and", "media rights"]}.get(n, [n])
STORY = S.get("story", "tv")
# ---- pieces
def table(x0, y0, x1, y1, dense=False):
    n = len(O); hh = 44; rh = min((y1 - y0 - hh) / n, 74); fs = min(S.get("tfs", 30), rh * .50); hs = fs * .72
    c2, c3 = x1 - (x1 - x0) * .27, x1
    T(c2, y0 + hh - 16, "£m", hs, 500, MUT, "end"); T(c3, y0 + hh - 16, "On a year earlier", fit("On a year earlier", hs, (x1 - x0) * .25), 500, MUT, "end")
    for i, (k, nm, v, v0) in enumerate(O):
        ya = y0 + hh + i * rh; yc = ya + rh / 2 + fs * .35; f = k == STORY; L(x0, ya, x1, ya, S["grid"], 1.5)
        R(x0, ya + rh / 2 - fs * .42, fs * .84, fs * .84, COL[k], 0); T(x0 + fs * 1.3, yc, nm, fit(nm, fs, (x1 - x0) * .5), 700 if f else 500)
        T(c2, yc, f"{v:,.0f}", fs, 700 if f else 500, None, "end"); T(c3, yc, sg(CH[k]), fs, 700 if f else (600 if S.get("updown") else 500), (("#2E8F6C" if CH[k] > 0 else "#D94437") if S.get("updown") else S.get("hot") if f else None), "end")
    return y0 + hh + n * rh
def pol(cx, cy, r, a): return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))
def ring(cx, cy, Ro, Ri, a0, a1, c):
    n = max(6, int(abs(a0 - a1))); p = [pol(cx, cy, Ro, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [pol(cx, cy, Ri, a1 + (a0 - a1) * i / n) for i in range(n + 1)]
    out.append('<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in p) + f' Z" fill="{c}"/>')
def arcs(cx, cy, Ro, Ri, start, sweep, ps):
    c = 0
    for i, (k, nm, v, v0) in enumerate(O): a0 = start - sweep * c / TOT; c += v; ring(cx, cy, Ro, Ri, a0, start - sweep * c / TOT - (.15 if not S.get("seams", True) and i < len(O) - 1 else 0), COL[k])
    c = 0
    for i, (k, nm, v, v0) in enumerate(O):
        a0 = start - sweep * c / TOT; c += v
        if S.get("seams", True) and (i or sweep == 360): p, q = pol(cx, cy, Ri - 2, a0), pol(cx, cy, Ro + 2, a0); L(*p, *q, BG, 5)
    c = 0
    for k, nm, v, v0 in O:
        am = start - sweep * (c + v / 2) / TOT; c += v; x, yy = pol(cx, cy, (Ro + Ri) / 2, am); fc = on(COL[k]); ls = short(nm); bw = Ro - Ri
        print(f"   {k}: {sweep * v / TOT:.2f} deg / {v} t = {sweep / TOT:.5f}")
        if S.get("pct_only"): z = S["pct_only"]; T(x, yy + z * .35, f"{PC[k]}%", z, S.get("pw", 600), fc, "middle"); continue
        if PC[k] < 10:
            if sweep == 180: s = f"{nm} {PC[k]}%"; z = fit(s, ps * .5, bw * .76, None, 700); T(x + 3, yy + z * .50, s, z, 700, fc, "middle")
            else: T(x, yy + ps * .2, f"{PC[k]}%", ps * .55, 700, fc, "middle")
        else:
            ns = min(ps * .46, min(fit(l, 99, bw * .80) for l in ls)); hh = ps * .74 + len(ls) * ns * 1.12 + 6; yt = yy - hh / 2 + ps * .74
            T(x, yt, f"{PC[k]}%", ps * S.get("pk", 1), S.get("pw", 700), fc, "middle")
            for j, l in enumerate(ls): T(x, yt + 6 + (j + 1) * ns * 1.08, l, ns, S.get("nw", 600), fc, "middle")
def fan(x0, y0, x1, y1):
    th = 0
    if S["table"]: th = S.get("th", 370)
    Ro = min((x1 - x0) / 2, y1 - y0 - th - (40 if th else 4)); cx = (x0 + x1) / 2; slack = y1 - y0 - th - Ro - (40 if th else 4); cy = y0 + Ro + slack * (.35 if th else .5)
    arcs(cx, cy, Ro, Ro * S["hole"], 180, 180, Ro * .135)
    r = Ro * S["hole"]; z = fit(S["centre"][0], 60, r * 1.5, None, 700); T(cx, cy - r * .18 - z * .1, S["centre"][0], z, 700, None, "middle"); z2 = z * .6; T(cx, cy - r * .18 + z2 * 1.15, S["centre"][1], z2, 500, MUT, "middle")
    if th: table(x0, cy + 40 + slack * .2, x1, y1)
    print("fan R", Ro)
def donut(x0, y0, x1, y1):
    side = S.get("side")
    if side: Ro = min((y1 - y0) / 2, (x1 - x0) * .29); cx, cy = x0 + Ro, (y0 + y1) / 2
    else: th = S.get("th", 360) if S["table"] else 0; Ro = min((x1 - x0) / 2, (y1 - y0 - th - (36 if th else 0)) / 2); cx, cy = (x0 + x1) / 2, y0 + Ro
    arcs(cx, cy, Ro, Ro * S["hole"], 90, 360, Ro * .16); r = Ro * S["hole"]
    z = fit(S["centre"][0], 60, r * 1.6, None, 700); T(cx, cy + z * .12, S["centre"][0], z, 700, None, "middle"); T(cx, cy + z * .95, S["centre"][1], z * .58, 500, MUT, "middle")
    if side:
        xl = x0 + 2 * Ro + 44; rh = 78; ya = cy - rh * 2.5
        for i, (k, nm, v, v0) in enumerate(O):
            yy = ya + i * rh; L(xl, yy, x1, yy, S["grid"], 1.5) if i else None; R(xl, yy + rh / 2 - 12, 24, 24, COL[k], 0); T(xl + 36, yy + rh / 2 + 9, nm, fit(nm, 27, x1 - xl - 36 - 135), 700 if k == STORY else 500); T(x1, yy + rh / 2 + 9, f"£{v:,.0f}m", 27, 700, None, "end")
    elif S["table"]: table(x0, cy + Ro + 36, x1, y1)
def legend(x0, y0, x1, y1, years=False):
    n = len(O); rh = (y1 - y0) / n; fs = min(34, rh * .40)
    for i, (k, nm, v, v0) in enumerate(O):
        yc = y0 + rh * (i + .5); R(x0, yc - fs * .45, fs * .9, fs * .9, COL[k], 0); z = fit(nm, fs, x1 - x0 - fs * 1.4 - tw("28%", fs * 1.2, None, 700) - 16)
        T(x0 + fs * 1.4, yc + fs * .34, nm, z, 700 if k == STORY else 500); T(x1, yc + fs * .4, f"{PC[k]}%", fs * 1.2, 700, None, "end")
def waffle(x0, y0, x1, y1):      # 100 gold-bar shapes, one per 1% of demand
    cols, rows = S.get("wc", [10, 10]); side = S.get("side"); gw = (x1 - x0) * (.60 if side else 1); gh = (y1 - y0) if side else (y1 - y0) * S.get("wf", .66)
    cw, ch = gw / cols, gh / rows; seq = [k for k, *_ in O for _ in range(PC[k])]; assert len(seq) == cols * rows
    for i, k in enumerate(seq):
        c, r = (i // rows, i % rows) if S.get("bycol") else (i % cols, i // cols); x, yy = x0 + c * cw, y0 + r * ch; w, h = cw * .88, ch * .78; s = w * .13
        out.append(f'<path d="M{x + s:.1f},{yy:.1f} H{x + w - s:.1f} L{x + w:.1f},{yy + h:.1f} H{x:.1f} Z" fill="{COL[k]}"/>')
    if side: legend(x0 + gw + 34, y0, x1, y1 - ch * .2)
    else: legend(x0, y0 + gh + 14, x1, y1)
def treemap(x0, y0, x1, y1):
    A = (x1 - x0) * (y1 - y0) / TOT; g = 3
    def cell(x, yy, w, h, k):
        d = BY[k]; R(x + g, yy + g, w - 2 * g, h - 2 * g, COL[k]); print(f"   {k} area/m {w * h / d[2]:.2f}"); fc = on(COL[k]); p = min(h * .36, w * .26, 96)
        T(x + 24, yy + 22 + p * .74, f"{PC[k]}%", p, 700, fc); z = min(32, fit(d[1], 60, w - 44)); T(x + 24, yy + 22 + p * .74 + z * 1.25, d[1], z, 600, fc)
        if h > 190: T(x + 24, yy + 22 + p * .74 + z * 2.4, f"£{d[2]:,.0f}m", z * .86, 500, fc)
    w1 = BY["tv"][2] * A / (y1 - y0); cell(x0, y0, w1, y1 - y0, "tv"); w2 = x1 - x0 - w1; hc = BY["com"][2] * A / w2
    cell(x0 + w1, y0, w2, hc, "com"); cell(x0 + w1, y0 + hc, w2, y1 - y0 - hc, "match")
def bubbles(x0, y0, x1, y1):    # three area-true circles touching in a row
    w, h = x1 - x0, y1 - y0; rr = {d[0]: math.sqrt(d[2]) for d in D}; g = 3; ks = [d[0] for d in D]
    k = min(h / (2 * rr["tv"]), (w - 2 * g) / sum(2 * rr[q] for q in ks)); x = x0 + (w - k * sum(2 * rr[q] for q in ks) - 2 * g) / 2; base = y0 + h / 2 + k * rr["tv"]
    for q in ks:
        r = rr[q] * k; X, Y = x + r, base - r; out.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r:.1f}" fill="{COL[q]}"/>'); fc = on(COL[q]); p = r * .40; nm = short(BY[q][1]); ns = min(r * .2, min(fit(l, 60, r * 1.5) for l in nm))
        T(X, Y - r * .02, f"£{BY[q][2] / 1000:.1f}bn" if BY[q][2] >= 1000 else f"£{BY[q][2]:,.0f}m", p, 700, fc, "middle")
        for j, l in enumerate(nm): T(X, Y - r * .02 + ns * 1.3 + j * ns * 1.1, l, ns, 600, fc, "middle")
        print(f"   {q} area/m {math.pi * r * r / BY[q][2]:.3f}"); x += 2 * r + g
def stack2(x0, y0, x1, y1):      # two 100% columns, a year apart, bands joined
    hd = 46; yt = y0 + hd; h = y1 - yt; cwid = (x1 - x0) * S.get("cw", .23); lab = S.get("lab", 0); xa = x0 + lab; xb = x1 - cwid - S.get("labr", 250)
    T(xa + cwid / 2, y0 + 26, "2023/24" if 0 else "2023/24", 25, 600, MUT, "middle"); T(xb + cwid / 2, y0 + 26, "2024/25", 25, 700, None, "middle"); a = b = yt
    order = S.get("sorder", ["tv", "com", "match"])
    for q in order:
        k, nm, v, v0 = BY[q]; ha, hb = v0 / TOT0 * h, v / TOT * h; c = COL[k]; rgb = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; bg = [int(BG[i:i + 2], 16) for i in (1, 3, 5)]; from_ = None
        import te_palette as tp; fam = next((t for t in tp.FAMILIES.values() if c in t), None); tint = fam[0] if fam and q == STORY else "#EFEAE0"; out.append(f'<path d="M{xa + cwid:.1f},{a:.1f} L{xb:.1f},{b:.1f} V{b + hb:.1f} L{xa + cwid:.1f},{a + ha:.1f} Z" fill="{tint}"/>')
        R(xa, a + 1.5, cwid, ha - 3, c, 0); R(xb, b + 1.5, cwid, hb - 3, c, 0); fs = 40 if q == STORY else 32
        T(xa + cwid / 2, a + ha / 2 + fs * .35, f"{PC0[k]}%", fs, 700, on(c), "middle"); T(xb + cwid / 2, b + hb / 2 + fs * .35, f"{PC[k]}%", fs, 700, on(c), "middle")
        z = fit(nm, 30, x1 - xb - cwid - 20, None, 700); T(xb + cwid + 18, b + hb / 2 + z * .35, nm, z, 700 if q == STORY else 500); a += ha; b += hb
def bars(x0, y0, x1, y1):
    n = len(D); rh = (y1 - y0) / n; ds = sorted(D, key=lambda d: -d[2]); mark = S.get("ghost"); mx = 3364; sc = (x1 - x0 - (110 if not mark else 130)) / mx; bh = min(rh * .46, 74); L(x0, y0, x0, y1, INK, 2.5)
    for i, (k, nm, v, v0) in enumerate(ds):
        yc = y0 + rh * i + rh * .66; z = min(30, rh * .22); T(x0 + 12, yc - bh / 2 - 12, nm, z, 700 if k == STORY else 600)
        if mark: T(x0 + 12 + tw(nm, z, None, 700) + 16, yc - bh / 2 - 12, f"{sg(CH[k])} on a year earlier", z * .82, 500, MUT)
        R(x0, yc - bh / 2, v * sc, bh, COL[k]); xe = v * sc
        if mark: xm = x0 + v0 * sc; 0 and L(xm, yc - bh / 2 - 5, xm, yc + bh / 2 + 5, INK, 4); xe = max(xe, v0 * sc)
        T(x0 + xe + 14, yc + 12, f"£{v / 1000:.1f}bn" if S.get("ton") else f"{PC[k]}%", 34, 700)
def change(x0, y0, x1, y1):
    ds = sorted(D, key=lambda d: -(d[2] - d[3])); n = 5; rh = (y1 - y0) / n; xz = x0 + (x1 - x0) * .50; sc = min((x1 - xz - 135) / 94.9, (xz - x0 - 125) / 79.9); bh = min(rh * .56, 78); L(xz, y0, xz, y1, INK, 2.5)
    for i, (k, nm, v, v0) in enumerate(ds):
        dlt = v - v0; yc = y0 + rh * (i + .5); w = abs(dlt) * sc; c = S["upc"] if dlt > 0 else S["dnc"]; R(xz if dlt > 0 else xz - w, yc - bh / 2, w, bh, c); lab = f"+{dlt:.0f}t" if dlt > 0 else f"−{abs(dlt):.0f}t"
        if dlt > 0: T(xz + w + 14, yc + 12, lab, 34, 700); T(xz - 18, yc + 10, nm, fit(nm, 29, xz - x0 - 20), 600, None, "end")
        else: T(xz - w - 14, yc + 12, lab, 34, 700, None, "end"); T(xz + 18, yc + 10, nm, fit(nm, 29, x1 - xz - 20), 600)
def slope(x0, y0, x1, y1):
    xa, xb = x0 + 150, x1 - S.get("labr", 420); lo, hi = 0, 3600; Y = lambda v: y1 - 50 - (v - lo) / (hi - lo) * (y1 - 50 - y0 - 46); T(xa, y0 + 24, "2023/24", 25, 600, MUT, "middle"); T(xb, y0 + 24, "2024/25", 25, 700, None, "middle")
    for x in (xa, xb): L(x, y0 + 44, x, Y(0), S["grid"], 2)
    L(xa - 20, Y(0), xb + 20, Y(0), INK, 2.5); T(xa - 34, Y(0) + 8, "0", 22, 500, MUT, "end")
    la = {"jew": 0, "cb": 13, "bar": 0, "etf": 13, "tech": 0}; la = {"jew": 0, "cb": -9, "bar": 0, "etf": 13, "tech": 0}
    for k, nm, v, v0 in sorted(D, key=lambda d: d[0] == STORY):
        f = k == STORY; L(xa, Y(v0), xb, Y(v), COL[k], 11 if f else 6); out.append(f'<circle cx="{xa}" cy="{Y(v0):.1f}" r="{12 if f else 8}" fill="{COL[k]}"/><circle cx="{xb}" cy="{Y(v):.1f}" r="{12 if f else 8}" fill="{COL[k]}"/>')
        z = 30; T(xa - 22, Y(v0) + 10, f"£{v0:,.0f}m", z - 2, 700 if f else 600, None, "end"); s = f"£{v:,.0f}m"; dy = 10; T(xb + 24, Y(v) + dy, s, z, 700); T(xb + 24 + tw(s, z, None, 700) + 12, Y(v) + dy, nm, fit(nm, 27, x1 - xb - 36 - tw(s, z, None, 700)), 700 if f else 500)
def bar100(x0, y0, x1, y1):
    rows = [("2023/24", 3, TOT0, PC0), ("2024/25", 2, TOT, PC)]; lg = 60; h = (y1 - y0 - lg) / 2; bh = min(h * .62, 190); x = x0; gap = 34; tot = sum(tw(d[1], 24, None, 600) + 34 for d in O) + gap * 4; fs = 24 * min(1, (x1 - x0) / tot)
    for k, nm, *_ in O: R(x, y0 + 4, fs, fs, COL[k], 0); T(x + fs + 8, y0 + 4 + fs * .84, nm, fs, 600); x += tw(nm, fs, None, 600) + fs + 8 + gap * fs / 24
    for i, (lab, j, tt, pc) in enumerate(rows):
        yy = y0 + lg + i * h + (h - bh - 44) / 2; T(x0, yy + 26, f"{lab}", 27, 700); T(x1, yy + 26, f"£{tt / 1000:.1f}bn", 25, 500, MUT, "end"); yy += 44; x = x0
        for d in O: w = d[j] / tt * (x1 - x0); R(x + 1.5, yy, w - 3, bh, COL[d[0]], 0); s = f"{pc[d[0]]}%"; z = fit(s, 54, w - 12, None, 700); T(x + w / 2, yy + bh / 2 + z * .35, s, z, 700, on(COL[d[0]]), "middle"); x += w
globals()[S["form"]](X0, Y0, X1, Y1)
out.append("</svg>"); open(sys.argv[1], "w").write("\n".join(out)); print("ok", sys.argv[1], f"{W}x{H}", "box", [round(v) for v in (X0, Y0, X1, Y1)], PC, PC0, CH)
