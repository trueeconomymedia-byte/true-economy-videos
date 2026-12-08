#!/usr/bin/env python3
"""Sized pie (and its look options / drafts): the world's reserve currencies, Q2 2026 (IMF COFER, 30 Sep 2026).
  python3 sizedpie_reserves_2026-12-08.py OUT.svg [spec.json]
Default spec = the posted house look (1080x1350, cream, Lora). A spec may change size, colours, fonts, header, and the chart
form ("rose" = the sized pie; "bars", "waffle", "treemap", "circles", "stackcol", "rose_table" for the drafts).
Accuracy: every wedge has the same angle and radius = k*sqrt(share), so AREA carries the value (check printed); circles and
treemap blocks are area-true; bars and columns start at zero; the waffle has 200 squares of 0.5% (largest-remainder rounding)."""
import sys, math, json, glob, os, re
sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo
from PIL import ImageFont

D = [("US dollar", 56.70, "usd"), ("Euro", 20.60, "eur"), ("Japanese yen", 4.96, "jpy"), ("Pound sterling", 4.57, "gbp"),
     ("Canadian dollar", 2.47, "cad"), ("Chinese renminbi", 2.11, "cny"), ("All others", 8.58, "oth")]
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B",
     "tfont": "Lora", "tweight": 700, "bfont": "Lora", "bweight": 600, "nweight": 700, "italic_sub": True,
     "col": {"usd": "#3670D0", "eur": "#F0C33A", "jpy": "#A8479B", "gbp": "#22387F", "cad": "#249972", "cny": "#D94437", "oth": "#A3978A"},
     "form": "rose", "header": "two", "align": "left", "tsize": 66,
     "title": ["Most of the world's reserves", "are still in US dollars"],
     "sub": "Currencies in central banks' foreign exchange reserves, share of the $13.2tn total, June 2026",
     "key": "Every wedge has the same angle  ·  its area shows the share",
     "take": "The dollar's share is almost three times the euro's.", "take_pos": "bottom",
     "src": ["Source: IMF, Currency Composition of Official Foreign Exchange Reserves (COFER), Q2 2026, published",
             "30 Sep 2026 · All others includes the Australian dollar, Swiss franc and smaller currencies"],
     "logo": "br", "logo_h": 68, "start": -90.0, "sweep": 360.0, "device": "plain", "hl": None, "hl_mode": "none", "accent": "#141414",
     "rings": False, "inside_min": 200, "kicker": "Reserve currencies", "gap_chart": 30, "sep": 3, "radius": 0, "hero": None, "legend": "right"}
if len(sys.argv) > 2: S.update(json.load(open(sys.argv[2])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']

# ---------- text ----------
_FF = {}
def _file(fam):
    if fam in _FF: return _FF[fam]
    key = re.sub(r"[^a-z0-9]", "", fam.lower()); hit = None
    for p in glob.glob(os.path.expanduser("~/.fonts/kits/*.ttf")) + glob.glob(os.path.expanduser("~/.fonts/fam/*Bold.ttf")) + glob.glob("/usr/share/fonts/truetype/google-fonts/*.ttf") + glob.glob("/tmp/tev/scripts/assets/fonts/*.ttf"):
        b = re.sub(r"[^a-z0-9]", "", os.path.basename(p).lower())
        if b.startswith(key) and "italic" not in b: hit = p; break
    _FF[fam] = hit; return hit
def tw(s, size, fam=None, weight=700):
    fam = fam or S["bfont"]; p = _file(fam)
    if not p: return len(s) * size * 0.57
    try:
        f = ImageFont.truetype(p, 200)
        try:
            ax = f.get_variation_axes(); f.set_variation_by_axes([min(max(weight, a["minimum"]), a["maximum"]) if a["name"] in (b"Weight", "Weight") else a["default"] for a in ax])
            k = 1.0
        except Exception: k = 1.0 if ("Bold" in p or weight < 600) else 1.05
        return f.getlength(s) * size / 200 * k
    except Exception: return len(s) * size * 0.57
def fit(s, size, maxw, fam=None, weight=700, lo=10):
    while size > lo and tw(s, size, fam, weight) > maxw: size -= 1
    return size
def T(x, y, s, size, weight=None, fill=None, anchor="start", italic=False, fam=None):
    s = s.replace("&", "&amp;")
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam or S["bfont"]}" font-size="{size:.1f}" font-weight="{weight or S["bweight"]}" fill="{fill or INK}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + f'>{s}</text>')
def lum(h): r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return 0.2126 * r + 0.7152 * g + 0.0722 * b
def on(h): return "#FFFFFF" if lum(h) < 0.52 else S.get("on_light", "#141414")
def pv(v): return f"{v:.1f}%"
COL = S["col"]
CW = W - 2 * B; AX = {"left": B, "centre": W / 2}[S["align"]]; ANC = {"left": "start", "centre": "middle"}[S["align"]]

# ---------- header / footer ----------
def title_lines(lines, ts, y, maxw):
    ts = min(fit(l, ts, maxw, S["tfont"], S["tweight"]) for l in lines)
    y += ts * 0.76
    for l in lines:
        x0 = AX if ANC == "start" else AX - tw(l, ts, S["tfont"], S["tweight"]) / 2
        if S["hl"] and S["hl"] in l and S["hl_mode"] in ("marker", "color"):
            pre, word = l.split(S["hl"])[0], S["hl"]; xa = x0 + tw(pre, ts, S["tfont"], S["tweight"]); ww = tw(word, ts, S["tfont"], S["tweight"])
            if S["hl_mode"] == "marker":
                out.append(f'<rect x="{xa - 5:.1f}" y="{y - ts * 0.42:.1f}" width="{ww + 10:.1f}" height="{ts * 0.50:.1f}" fill="{S["accent"]}"/>')
                T(x0, y, l, ts, S["tweight"], INK, "start", fam=S["tfont"])
            else:
                post = l.split(S["hl"], 1)[1]
                out.append(f'<text x="{x0:.1f}" y="{y:.1f}" font-family="{S["tfont"]}" font-size="{ts}" font-weight="{S["tweight"]}" fill="{INK}">{pre}<tspan fill="{S["accent"]}">{word}</tspan>{post}</text>')
        else: T(x0, y, l, ts, S["tweight"], INK, "start", fam=S["tfont"])
        y += ts * 1.13
    return y - ts * 1.13, ts

top = B; bot = H - B; lh = S["logo_h"]; logo_w = lh * 2.75
if S["header"] != "chartfirst":
    y = B
    if S["device"] == "shortbar": out.append(f'<rect x="{B}" y="{B}" width="64" height="9" fill="{INK}"/>'); y += 30
    if S["device"] == "redrule": out.append(f'<rect x="{B}" y="{B}" width="{CW}" height="4" fill="{S["accent"]}"/><rect x="{B}" y="{B}" width="56" height="14" fill="{S["accent"]}"/>'); y += 36
    if S["device"] == "kicker": T(AX, y + 20, S["kicker"], 22, 700, S["accent"], ANC); y += 40
    maxw = CW - (logo_w + 24 if S["logo"] == "tr" else 0)
    y, ts = title_lines(S["title"], S["tsize"], y, maxw)
    if S["device"] == "goldrule": y += 22; out.append(f'<rect x="{B}" y="{y}" width="{CW}" height="3" fill="{S["accent"]}"/>'); y += 4
    if S["header"] != "minimal" and S["sub"]:
        ss = fit(S["sub"], 25, CW, S["bfont"], 500); y += ss + 22; T(AX, y, S["sub"], ss, 500, MUT, ANC, italic=S["italic_sub"])
    if S["take"] and S["take_pos"] == "top":
        s2 = fit(S["take"], 28, CW, S["bfont"], 700); y += s2 + 20; T(AX, y, S["take"], s2, 700, INK, ANC)
    if S["key"]:
        ks = fit(S["key"], 21, CW, S["bfont"], 600); y += ks + 22; T(AX, y, S["key"], ks, 600, INK, ANC)
    top = y + S["gap_chart"]
    # footer
    sy = H - B - 4
    for i, l in enumerate(reversed(S["src"])):
        s3 = fit(l, 16.5, CW - (logo_w + 20 if S["logo"] == "br" else 0), S["bfont"], 500); T(B, sy - i * 23, l, s3, 500, MUT, italic=S["italic_sub"])
    bot = sy - (len(S["src"]) - 1) * 23 - 30
    if S["take"] and S["take_pos"] == "bottom":
        s2 = fit(S["take"], 29, CW - (logo_w + 20 if S["logo"] == "br" else 0), S["bfont"], 700)
        tx = B if S["logo"] == "br" or ANC == "start" else AX
        T(tx, bot - 14, S["take"], s2, 700, INK, "start" if tx == B else ANC); bot -= 14 + s2 + 18
    if S["logo"] == "br": out.append(logo(W - B, H - B - lh, lh))
    elif S["logo"] == "tr": out.append(logo(W - B, B, lh))
else:   # chart first: chart on top, one-line headline + italic subheading + source at the bottom, logo pinned 40 px from a top corner
    sy = H - B - 28
    s3 = fit(S["src"][0] + " " + S["src"][1] if len(S["src"]) > 1 and tw(S["src"][0] + " " + S["src"][1], 13, S["bfont"], 500) < CW else S["src"][0], 15, CW, S["bfont"], 500)
    if len(S["src"]) > 1 and tw(S["src"][0] + " " + S["src"][1], 13, S["bfont"], 500) < CW:
        l = S["src"][0] + " " + S["src"][1]; T(B, sy, l, fit(l, 15, CW, S["bfont"], 500), 500, MUT, italic=S["italic_sub"])
    else:
        T(B, sy, S["src"][1], 15, 500, MUT, italic=S["italic_sub"]); sy -= 21; T(B, sy, S["src"][0], 15, 500, MUT, italic=S["italic_sub"])
    ss = fit(S["sub"], 25, CW, S["bfont"], 500); y = sy - 64; T(AX, y, S["sub"], ss, 500, MUT, ANC, italic=S["italic_sub"])
    l = " ".join(S["title"]); ts = fit(l, 96, CW, S["tfont"], S["tweight"]); y -= ss + 22
    x0 = AX if ANC == "start" else AX - tw(l, ts, S["tfont"], S["tweight"]) / 2
    T(x0, y, l, ts, S["tweight"], INK, "start", fam=S["tfont"]); bot = y - ts * 0.76 - 64; top = B
    if S["logo"] == "tr": out.append(logo(W - 40, 40, lh * 1.05))
    elif S["logo"] == "tl": out.append(logo(40 + lh * 1.05 * 2.75, 40, lh * 1.05))

X0, X1, Y0, Y1 = B, W - B, top, bot
if "box" in S: X0, X1, Y0, Y1 = [a + b for a, b in zip((X0, X1, Y0, Y1), S["box"])]

# ---------- chart forms ----------
def rose(x0, y0, x1, y1, parts=D, labels=True):
    n = len(parts); TH = S["sweep"] / n; vmax = max(p[1] for p in parts)
    U = [math.sqrt(p[1] / vmax) for p in parts]; A = [S["start"] + (i + 0.5 if S["sweep"] < 360 else i) * TH for i in range(n)]
    def geom(k):
        boxes = []; pts = [(0.0, 0.0)]; lab = []
        for (name, v, key), u, a in zip(parts, U, A):
            R = u * k
            for t in range(0, 21): aa = math.radians(a - TH / 2 + TH * t / 20); pts.append((R * math.cos(aa), R * math.sin(aa)))
            if not labels: continue
            inside = R >= S["inside_min"]
            if inside: lab.append((name, v, key, a, R, True, None)); continue
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); px, py = (R + 16) * c, (R + 16) * s
            vs, ns = S.get("out_v", 30), S.get("out_n", 21); wv = max(tw(pv(v), vs, None, S["nweight"]), tw(name, ns, None, S["bweight"])); hh = vs + ns + 8
            if c > 0.45: bx = (px, py - hh / 2, px + wv, py + hh / 2); anc = "start"
            elif c < -0.35: bx = (px - wv, py - hh / 2, px, py + hh / 2); anc = "end"
            elif s > 0: bx = (px - wv / 2, py, px + wv / 2, py + hh); anc = "middle"
            else: bx = (px - wv / 2, py - hh, px + wv / 2, py); anc = "middle"
            boxes.append(bx); lab.append((name, v, key, a, R, False, (bx, anc, vs, ns)))
        xs = [p[0] for p in pts] + [b[0] for b in boxes] + [b[2] for b in boxes]; ys = [p[1] for p in pts] + [b[1] for b in boxes] + [b[3] for b in boxes]
        return min(xs), max(xs), min(ys), max(ys), lab
    lo, hi = 20.0, 3000.0
    for _ in range(40):
        k = (lo + hi) / 2; a0, a1, b0, b1, _l = geom(k)
        if a1 - a0 <= x1 - x0 and b1 - b0 <= y1 - y0: lo = k
        else: hi = k
    k = lo * S.get("rose_scale", 1.0); a0, a1, b0, b1, lab = geom(k)
    cx = (x0 + x1) / 2 - (a0 + a1) / 2; cy = (y0 + y1) / 2 - (b0 + b1) / 2
    if S.get("valign") == "top": cy = y0 - b0
    def pt(r, a): return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
    if S["rings"]:
        for ref in S["rings"]:
            rr = k * math.sqrt(ref / vmax); out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="none" stroke="{S.get("grid", "#CFC8B8")}" stroke-width="1.5" stroke-dasharray="3 7"/>')
    chk = []
    for (name, v, key), u, a in zip(parts, U, A):
        R = u * k; p0 = pt(R, a - TH / 2); p1 = pt(R, a + TH / 2)
        out.append(f'<path d="M{cx:.2f},{cy:.2f} L{p0[0]:.2f},{p0[1]:.2f} A{R:.2f},{R:.2f} 0 0 1 {p1[0]:.2f},{p1[1]:.2f} Z" fill="{COL[key]}"/>')
        chk.append(math.radians(TH) / 2 * R * R / v)
    for i in range(n + (1 if S["sweep"] < 360 else 0)):
        a = S["start"] + (i if S["sweep"] < 360 else i - 0.5) * TH; R = k * max(U[min(i, n - 1)], U[i - 1] if i else 0) + 2; p = pt(R, a)
        out.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" stroke="{BG}" stroke-width="{S["sep"]}"/>')
    if S["rings"]:
        for ref in S["rings"]:
            rr = k * math.sqrt(ref / vmax); a = S.get("ring_label_a", S["start"] - TH / 2 - 3); p = pt(rr, a); T(p[0] - 6, p[1] + 5, f"{ref:g}%", 15, 600, MUT, "end")
    if S.get("signs"):   # user 8 Dec 2026: the currency sign inside each segment
        for (name, v, key), u, a in zip(parts, U, A):
            sg = S["signs"].get(key)
            if not sg: continue
            R = u * k; rl = R * 0.64; px, py = pt(rl, a); ch = 2 * rl * math.sin(math.radians(TH / 2))
            sz = min(S.get("sign_max", 120), ch * (0.62 if len(sg) == 1 else 0.40), R * 0.42)
            fam = (S.get("sign_cjk", "Noto Serif CJK SC, Noto Serif CJK TC") if sg == "\u5143" else S.get("sign_font", S["bfont"]))
            T(px, py + sz * 0.35, sg, sz, 700, on(COL[key]), "middle", fam=fam)
    for name, v, key, a, R, inside, ex in lab:
        if inside:
            rl = R * (0.64 if R > 380 else 0.62); px, py = pt(rl, a); ch = 2 * rl * math.sin(math.radians(TH / 2)) * 0.78; fc = on(COL[key])
            vs = fit(pv(v), S.get("in_vmax", 92), ch * 0.86, None, S["nweight"]); ns = fit(name, min(40, max(16, vs * 0.52)), ch * 0.95, None, S["bweight"])
            T(px, py - vs * 0.30, name, ns, S["bweight"], fc, "middle"); T(px, py + vs * 0.62, pv(v), vs, S["nweight"], fc, "middle")
        else:
            bx, anc, vs, ns = ex; x = cx + (bx[0] if anc == "start" else bx[2] if anc == "end" else (bx[0] + bx[2]) / 2); yt = cy + bx[1]
            T(x, yt + vs * 0.80, pv(v), vs, S["nweight"], INK, anc); T(x, yt + vs + ns + 2, name, ns, S["bweight"], INK, anc)
    print("rose k", round(k, 2), "centre", round(cx), round(cy), "area/value spread %:", round(100 * (max(chk) - min(chk)) / min(chk), 5))
    for (name, v, key), u in zip(parts, U): print("  ", name, v, "R", round(u * k, 1))
    return cx, cy, k

def bars(x0, y0, x1, y1):
    n = len(D); rh = (y1 - y0) / n; bh = min(rh * 0.56, S.get("bar_h", 70)); ns = min(26, rh * 0.30); vs = min(34, rh * 0.40)
    lw = max(tw(d[0], ns, None, S["bweight"]) for d in D) + 18 if S.get("bar_labels", "left") == "left" else 0
    vw = tw("56.7%", vs, None, S["nweight"]) + 14; sc = (x1 - x0 - lw - vw) / max(d[1] for d in D)
    out.append(f'<line x1="{x0 + lw:.1f}" y1="{y0:.1f}" x2="{x0 + lw:.1f}" y2="{y1:.1f}" stroke="{INK}" stroke-width="2.5"/>')
    for i, (name, v, key) in enumerate(D):
        yc = y0 + rh * (i + 0.5); w = v * sc
        if lw: T(x0 + lw - 14, yc + ns * 0.35, name, ns, S["bweight"], INK, "end")
        else: T(x0 + 8, yc - bh / 2 - 8, name, ns, S["bweight"], INK)
        out.append(f'<rect x="{x0 + lw:.1f}" y="{yc - bh / 2 + (0 if lw else 6):.1f}" width="{w:.1f}" height="{bh:.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
        T(x0 + lw + w + 12, yc + vs * 0.36 + (0 if lw else 6), pv(v), vs, S["nweight"], INK)
    print("bars px per point", round(sc, 3))

def cells200():
    raw = [d[1] * 2 for d in D]; fl = [int(r) for r in raw]; rem = sorted(range(len(D)), key=lambda i: raw[i] - fl[i], reverse=True)
    for i in rem[:200 - sum(fl)]: fl[i] += 1
    return fl
def legend(x0, y0, x1, y1, counts=None, size=None):
    n = len(D); rh = (y1 - y0) / n; ns = size or min(25, rh * 0.36); sq = ns * 0.95
    for i, (name, v, key) in enumerate(D):
        yc = y0 + rh * (i + 0.5)
        out.append(f'<rect x="{x0:.1f}" y="{yc - sq / 2:.1f}" width="{sq:.1f}" height="{sq:.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
        T(x0 + sq + 12, yc + ns * 0.35, name, ns, S["bweight"], INK); T(x1, yc + ns * 0.38, pv(v), ns * 1.12, S["nweight"], INK, "end")
        if i < n - 1: out.append(f'<line x1="{x0:.1f}" y1="{y0 + rh * (i + 1):.1f}" x2="{x1:.1f}" y2="{y0 + rh * (i + 1):.1f}" stroke="{S.get("grid", "#CFC8B8")}" stroke-width="1.2"/>')
def waffle(x0, y0, x1, y1):
    cnt = cells200(); cols, rows = S.get("wcols", 20), 200 // S.get("wcols", 20)
    if S["legend"] == "right": gx1 = x0 + (x1 - x0) * 0.60; gy1 = y1
    else: gx1 = x1; gy1 = y0 + (y1 - y0) * S.get("wfrac", 0.56)
    cs = min((gx1 - x0) / cols, (gy1 - y0) / rows); g = cs * 0.12; gw = cs * cols; ghh = cs * rows
    ox = x0 if S["legend"] == "right" else x0 + (x1 - x0 - gw) / 2; oy = y0 + ((y1 - y0 - ghh) / 2 if S["legend"] == "right" else 0)
    seq = [d[2] for d, c in zip(D, cnt) for _ in range(c)]
    for i, key in enumerate(seq):   # column-major, so each currency is a solid block read left to right
        c, r = (i // rows, i % rows) if S.get("worder", "col") == "col" else (i % cols, i // cols)
        out.append(f'<rect x="{ox + c * cs + g / 2:.1f}" y="{oy + r * cs + g / 2:.1f}" width="{cs - g:.1f}" height="{cs - g:.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
    if S["legend"] == "right": legend(ox + gw + 34, y0, x1, y1)
    else: legend(x0 + S.get("leg_in", 0), oy + ghh + 26, x1 - S.get("leg_in", 0), y1)
    print("waffle cells", dict(zip([d[0] for d in D], cnt)), "sum", sum(cnt))

def treemap(x0, y0, x1, y1):
    g = 5; w, h = x1 - x0, y1 - y0; v = {d[2]: d[1] for d in D}; tot = sum(v.values()); R = {}
    wd = w * v["usd"] / tot; R["usd"] = (x0, y0, wd, h); rx, rw = x0 + wd, w - wd; rest = tot - v["usd"]
    he = h * v["eur"] / rest; R["eur"] = (rx, y0, rw, he); ry, rh2 = y0 + he, h - he; rest2 = rest - v["eur"]
    r1 = v["oth"] + v["jpy"] + v["gbp"]; h1 = rh2 * r1 / rest2; xx = rx
    for kk in ("oth", "jpy", "gbp"): ww = rw * v[kk] / r1; R[kk] = (xx, ry, ww, h1); xx += ww
    r2 = v["cad"] + v["cny"]; xx = rx
    for kk in ("cad", "cny"): ww = rw * v[kk] / r2; R[kk] = (xx, ry + h1, ww, rh2 - h1); xx += ww
    chk = []
    for name, val, key in D:
        x, y, ww, hh = R[key]; chk.append(ww * hh / val); fc = on(COL[key])
        out.append(f'<rect x="{x + g / 2:.1f}" y="{y + g / 2:.1f}" width="{ww - g:.1f}" height="{hh - g:.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
        if hh > 110:
            vs = fit(pv(val), min(96, hh * 0.3), ww - 36, None, S["nweight"]); nm = name if tw(name, 20, None, S["bweight"]) < ww - 24 else name.split()[-1].capitalize() if key != "oth" else "Others"
            ns = fit(nm, min(34, max(17, vs * 0.5)), ww - 24, None, S["bweight"])
            T(x + 16, y + 20 + ns, nm, ns, S["bweight"], fc); T(x + 16, y + 26 + ns + vs * 0.9, pv(val), vs, S["nweight"], fc)
        else:
            l = f"{name} {pv(val)}"; ns = fit(l, 20, ww - 20, None, S["nweight"]); T(x + 12, y + hh / 2 + ns * 0.36, l, ns, S["nweight"], fc)
    print("treemap area/value spread %:", round(100 * (max(chk) - min(chk)) / min(chk), 5))

def circles(x0, y0, x1, y1):
    sq = {d[2]: math.sqrt(d[1]) for d in D}; g = 16; w, h = x1 - x0, y1 - y0; lab = S.get("clab", 62)
    if w >= h * 1.15:   # landscape: dollar left, two rows on the right
        row1 = ["eur", "oth"]; row2 = ["jpy", "gbp", "cad", "cny"]
        k = min((h - lab) / (2 * sq["usd"]), (w - g * 2 - 30) / (2 * (sq["usd"] + sq["eur"] + sq["oth"])))
        pos = {"usd": (x0 + k * sq["usd"], y0 + k * sq["usd"])}; xx = x0 + 2 * k * sq["usd"] + g + 20
        tw_r = w - (xx - x0); gap1 = (tw_r - 2 * k * (sq["eur"] + sq["oth"])); xa = xx
        for kk in row1: pos[kk] = (xa + k * sq[kk], y0 + k * sq["eur"]); xa += 2 * k * sq[kk] + gap1
        gap2 = (tw_r - 2 * k * sum(sq[kk] for kk in row2)) / 3; xa = xx; yb = y0 + 2 * k * sq["eur"] + 86 + k * sq["jpy"]
        for kk in row2: pos[kk] = (xa + k * sq[kk], yb + (k * sq["jpy"] - k * sq[kk])); xa += 2 * k * sq[kk] + gap2
    else:               # portrait: dollar on top, euro + others, then the four small ones
        k = min((w * 0.74) / (2 * sq["usd"]), (h - 3 * lab - 60) / (2 * (sq["usd"] + sq["eur"] + sq["jpy"])))
        pos = {"usd": (x0 + w / 2, y0 + k * sq["usd"])}; yy = y0 + 2 * k * sq["usd"] + 30 + k * sq["eur"]
        pos["eur"] = (x0 + w * 0.34, yy); pos["oth"] = (x0 + w * 0.74, yy); yb = yy + k * sq["eur"] + lab + 34 + k * sq["jpy"]
        for i, kk in enumerate(["jpy", "gbp", "cad", "cny"]): pos[kk] = (x0 + w * (0.125 + 0.25 * i), yb + (k * sq["jpy"] - k * sq[kk]))
    chk = []
    for name, v, key in D:
        cx, cy = pos[key]; r = k * sq[key]; chk.append(math.pi * r * r / v); fc = on(COL[key])
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{COL[key]}"/>')
        if r > 95:
            vs = fit(pv(v), min(110, r * 0.52), r * 1.5, None, S["nweight"]); ns = fit(name, min(40, vs * 0.5), r * 1.5, None, S["bweight"])
            T(cx, cy - vs * 0.22, name, ns, S["bweight"], fc, "middle"); T(cx, cy + vs * 0.70, pv(v), vs, S["nweight"], fc, "middle")
        else:
            nm = name.split(); T(cx, cy + r + 32, pv(v), 28, S["nweight"], INK, "middle")
            if tw(name, 19, None, S["bweight"]) > S.get("stack_w", 150) and len(nm) == 2: T(cx, cy + r + 54, nm[0], 19, S["bweight"], INK, "middle"); T(cx, cy + r + 75, nm[1], 19, S["bweight"], INK, "middle")
            else: T(cx, cy + r + 55, name, 19, S["bweight"], INK, "middle")
    print("circles k", round(k, 2), "area/value spread %:", round(100 * (max(chk) - min(chk)) / min(chk), 5))

def stackcol(x0, y0, x1, y1):
    cw = S.get("col_w", 270); h = y1 - y0; tot = sum(d[1] for d in D); y = y0; xr = x0 + cw; lab = []
    for name, v, key in D:
        hh = h * v / tot; out.append(f'<rect x="{x0:.1f}" y="{y + 1.5:.1f}" width="{cw}" height="{max(hh - 3, 1):.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
        if hh > 120:
            fc = on(COL[key]); vs = fit(pv(v), 84, cw - 40, None, S["nweight"]); T(x0 + cw / 2, y + hh / 2 - 8, name, 30, S["bweight"], fc, "middle"); T(x0 + cw / 2, y + hh / 2 + vs * 0.8, pv(v), vs, S["nweight"], fc, "middle")
        lab.append([name, v, key, y + hh / 2, hh > 120]); y += hh
    ly = None
    for l in lab:   # labels on the right, pushed apart so none touch
        if l[4] and l[2] == "usd": l.append(l[3]); continue
        t = l[3] if ly is None else max(l[3], ly + 62); l.append(t); ly = t
    over = (ly or 0) - (y1 - 20)
    if over > 0:
        for l in lab:
            if not (l[4] and l[2] == "usd"): l[5] -= over
    for name, v, key, ym, big, ty in lab:
        if big and key == "usd":
            T(xr + 70, ym - 10, "More than every other", 30, S["bweight"], INK); T(xr + 70, ym + 28, "currency put together", 30, S["bweight"], INK); continue
        out.append(f'<path d="M{xr + 6:.1f},{ym:.1f} L{xr + 34:.1f},{ym:.1f} L{xr + 58:.1f},{ty:.1f} L{xr + 70:.1f},{ty:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        T(xr + 80, ty + 11, pv(v), 32, S["nweight"], INK); T(xr + 80 + tw("20.6%", 32, None, S["nweight"]) + 16, ty + 9, name, 25, S["bweight"], INK)
    print("stack px per point", round(h / tot, 3))

f = S["form"]
if S["hero"]:
    hs = S["hero"].get("size", 230); T(X0, Y0 + hs * 0.74, "57%", hs, S["nweight"], COL["usd"], fam=S["tfont"])
    for i, l in enumerate(S["hero"]["lines"]): T(X0 + 6, Y0 + hs * 0.74 + 44 + i * 36, l, 28, S["bweight"], INK)
    X0 += S["hero"].get("dx", 0); Y0 += S["hero"].get("dy", 0)
if f == "rose": rose(X0, Y0, X1, Y1)
elif f == "bars": bars(X0, Y0, X1, Y1)
elif f == "waffle": waffle(X0, Y0, X1, Y1)
elif f == "treemap": treemap(X0, Y0, X1, Y1)
elif f == "circles": circles(X0, Y0, X1, Y1)
elif f == "stackcol": stackcol(X0, Y0, X1, Y1)
elif f == "rose_table":
    if S.get("split", "h") == "h":
        m = X0 + (X1 - X0) * S.get("split_at", 0.56); rose(X0, Y0, m - 20, Y1, labels=False); legend(m + 16, Y0 + 10, X1, Y1 - 10)
    else:
        m = Y0 + (Y1 - Y0) * S.get("split_at", 0.60); rose(X0, Y0, X1, m - 16, labels=False); legend(X0 + S.get("leg_in", 60), m + 10, X1 - S.get("leg_in", 60), Y1)
out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(out))
print("ok", sys.argv[1], f"{W}x{H}", "chart box", [round(a) for a in (X0, Y0, X1, Y1)])
