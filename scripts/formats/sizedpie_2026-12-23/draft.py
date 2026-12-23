#!/usr/bin/env python3
"""A-F looks, R-Z style experiments and J-M remixes for the 23 Dec 2026 sized pie (Apple net sales by product, FY2026, 10-K).
  python3 draft.py OUT.svg spec.json
Spec keys: W H B bg ink muted grid tfont tweight bfont nfont title (str or [2 lines]) sub take src logo(full|words|none) footer
bar(top_thin|top_thick|left_thin|left_thick|none) bar_gap layout(normal|chartfirst|nohead) form(rose|bars|treemap|waffle|stackbar|circles|columns)
col{iph,svc,mac,wea,ipd} legend(right|below|none) kicker.
Accuracy: rose radius = k*sqrt(v) (area true), treemap/circles area-true (checked), bars/columns from zero, waffle 100 squares by
largest remainder, stackbar widths proportional."""
import sys, math, json, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
from te_footer import footer, VARIANTS
from te_logo import logo
from PIL import ImageFont

D = [("iPhone", 254098, "iph"), ("Services", 123301, "svc"), ("Mac", 37929, "mac"),
     ("Wearables, home, accessories", 35577, "wea"), ("iPad", 27929, "ipd")]
TOTAL = 478834; assert sum(d[1] for d in D) == TOTAL
S = {"W": 1080, "H": 1350, "B": 60, "bg": "#FDFCF8", "ink": "#141414", "muted": "#5A554B", "grid": "#D5CDBD",
     "tfont": "PT Serif", "tweight": 700, "bfont": "Fraunces", "nfont": None, "tsize": 64,
     "title": "More than half of Apple's sales come from the iPhone",
     "sub": "Apple net sales by product, financial year to 26 September 2026",
     "take": "The iPhone alone brought in more than all of Apple's other products and services.",
     "src": "Source: Apple Form 10-K, fiscal 2026 (net sales by category)",
     "logo": "full", "footer": "rule_above", "bar": "none", "layout": "normal", "form": "rose", "legend": "right",
     "col": {"iph": "#3A6FC4", "svc": "#2E8F6C", "mac": "#1F2F63", "wea": "#9C4A8C", "ipd": "#E8B83A"},
     "on_light": "#141414", "dark": False, "sub_italic": True, "icons": True, "split_at": 0.5, "kicker": None, "kicker_col": "#D94437"}
S.update(json.load(open(sys.argv[2])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG, COL = S["ink"], S["muted"], S["bg"], S["col"]
NF = S["nfont"] or S["bfont"]; sc = W / 1080
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']
_F = {}
def _font(fam, weight):
    k = (fam, weight)
    if k not in _F:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {300: 50, 400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(weight, 200) }"], capture_output=True, text=True).stdout
        _F[k] = ImageFont.truetype(p, 200)
        try:
            ax = _F[k].get_variation_axes()
            _F[k].set_variation_by_axes([min(max(weight, a["minimum"]), a["maximum"]) if a["name"] in (b"Weight", "Weight") else a["default"] for a in ax])
        except Exception: pass
    return _F[k]
def tw(s, size, fam, weight=700): return _font(fam, weight).getlength(s) * size / 200
def fit(s, size, maxw, fam, weight=700, lo=9):
    while size > lo and tw(s, size, fam, weight) > maxw: size -= 0.5
    return size
def esc(s): return s.replace("&", "&amp;")
def T(x, y, s, size, weight, fill, anchor="start", italic=False, fam=None):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam or S["bfont"]}" font-size="{size:.1f}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + f'>{esc(s)}</text>')
def lum(h): r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return 0.2126 * r + 0.7152 * g + 0.0722 * b
def on(h): return "#FFFFFF" if lum(h) < 0.52 else S["on_light"]
def bn(v): return f"${v / 1000:.1f}bn"
def pc(v): return f"{100 * v / TOTAL:.0f}%"
CW = W - 2 * B

def header(y):
    lines = S["title"] if isinstance(S["title"], list) else [S["title"]]
    bar = S["bar"]; x0 = B
    if S["kicker"]:
        T(B, y + 22 * sc, S["kicker"], 22 * sc, 700, S["kicker_col"]); y += 44 * sc
    if bar.startswith("top"):
        t = 9 if bar == "top_thick" else 4
        out.append(f'<rect x="{B}" y="{y:.1f}" width="{96 * sc:.1f}" height="{t * sc:.1f}" fill="{INK}"/>'); y += (t + 26) * sc
    if bar.startswith("left") and len(lines) == 2:
        x0 = B + ((12 if bar == "left_thick" else 5) + S.get("bar_gap", 34)) * sc
    maxw = W - B - x0
    ts = min(fit(l, S["tsize"] * sc, maxw, S["tfont"], S["tweight"]) for l in lines); ytop = y
    y += ts * 0.74
    for i, l in enumerate(lines):
        T(x0, y, l, ts, S["tweight"], INK, fam=S["tfont"])
        if i < len(lines) - 1: y += ts * 1.12
    if S["sub"]:
        ss = fit(S["sub"], 24 * sc, maxw, S["bfont"], 500); y += ss + 20 * sc
        T(x0, y, S["sub"], ss, 500, MUT, italic=S["sub_italic"])
    if bar.startswith("left") and len(lines) == 2:
        out.append(f'<rect x="{B}" y="{ytop + ts * 0.02:.1f}" width="{(12 if bar == "left_thick" else 5) * sc:.1f}" height="{y - ytop + 6 * sc:.1f}" fill="{INK}"/>')
    return y

def foot(bottom):
    lg = S["logo"]
    if lg == "full":
        svg, top = footer(S["footer"], B, W - B, bottom, S["src"], h=40 * sc, size=15 * sc, ink=INK, muted=MUT, font=S["bfont"], bleed_right=W, dark=S["dark"])
        out.append(svg); return top
    # words only / no logo: same footer row, source left, the logo's own stacked words (or nothing) right
    h = 40 * sc; top = bottom - h; ry = top - 10 * sc
    out.append(f'<rect x="{B}" y="{ry:.1f}" width="{CW:.1f}" height="{2.4 * sc:.1f}" fill="{INK}"/>')
    T(B, top + h * 0.86, S["src"], fit(S["src"], 15 * sc, CW - 160 * sc, S["bfont"], 500), 500, MUT)
    if lg == "words": out.append(logo(W - B, top - 0.07 * h / 0.86, h / 0.86, mark=False, dark=S["dark"]))
    return ry

# ---------- layout ----------
y = B
if S["layout"] == "normal": y = header(y) + 30 * sc
bot = (H - S.get("Bb", B)) if S.get("key_logo") else foot(H - S.get("Bb", B))
if S["take"]:
    tks = fit(S["take"], 27 * sc, CW, S["bfont"], 700); ty = bot - 24 * sc; T(B, ty, S["take"], tks, 700, INK); bot = ty - tks - 24 * sc
if S["layout"] == "chartfirst":   # one-line headline + subheading at the bottom, chart on top
    lines = S["title"] if isinstance(S["title"], list) else [S["title"]]; l = " ".join(lines); bot -= 46 * sc
    ss = fit(S["sub"], 24 * sc, CW, S["bfont"], 500); T(B, bot, S["sub"], ss, 500, MUT, italic=S["sub_italic"])
    ts = fit(l, S["tsize"] * sc, CW, S["tfont"], S["tweight"]); T(B, bot - ss - 20 * sc, l, ts, S["tweight"], INK, fam=S["tfont"])
    bot = bot - ss - 20 * sc - ts * 0.8 - 50 * sc; y = B + 10 * sc
X0, X1, Y0, Y1 = B, W - B, y, bot

def icon(kind, cx, cy, s, c):
    sw = max(2.2, s * 0.085)
    g = f'<g fill="none" stroke="{c}" stroke-width="{sw:.1f}" stroke-linejoin="round" stroke-linecap="round">'
    if kind == "iph":
        w, h = s * 0.52, s; g += f'<rect x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.2:.1f}"/><line x1="{cx - w*0.16:.1f}" y1="{cy - h/2 + h*0.09:.1f}" x2="{cx + w*0.16:.1f}" y2="{cy - h/2 + h*0.09:.1f}"/>'
    elif kind == "ipd":
        w, h = s * 0.76, s; g += f'<rect x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.1:.1f}"/><circle cx="{cx:.1f}" cy="{cy + h/2 - h*0.08:.1f}" r="{sw*0.55:.1f}" fill="{c}" stroke="none"/>'
    elif kind == "mac":
        w, h = s * 0.84, s * 0.56; y0 = cy - s * 0.36
        g += f'<rect x="{cx - w/2:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{s*0.05:.1f}"/><path d="M{cx - s*0.6:.1f},{y0 + h + s*0.12:.1f} L{cx + s*0.6:.1f},{y0 + h + s*0.12:.1f}"/>'
    elif kind == "wea":
        w, h = s * 0.56, s * 0.66
        g += f'<rect x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.28:.1f}"/>'
        g += f'<path d="M{cx - w*0.3:.1f},{cy - h/2:.1f} L{cx - w*0.24:.1f},{cy - s/2:.1f} L{cx + w*0.24:.1f},{cy - s/2:.1f} L{cx + w*0.3:.1f},{cy - h/2:.1f}"/>'
        g += f'<path d="M{cx - w*0.3:.1f},{cy + h/2:.1f} L{cx - w*0.24:.1f},{cy + s/2:.1f} L{cx + w*0.24:.1f},{cy + s/2:.1f} L{cx + w*0.3:.1f},{cy + h/2:.1f}"/>'
    elif kind == "svc":
        r = s * 0.2; yb = cy + s * 0.22
        g += (f'<path d="M{cx - s*0.42:.1f},{yb:.1f} A{r:.1f},{r:.1f} 0 0 1 {cx - s*0.3:.1f},{yb - s*0.36:.1f} '
              f'A{s*0.26:.1f},{s*0.26:.1f} 0 0 1 {cx + s*0.2:.1f},{yb - s*0.42:.1f} A{s*0.22:.1f},{s*0.22:.1f} 0 0 1 {cx + s*0.42:.1f},{yb:.1f} Z"/>')
    return g + "</g>"

def legend(x0, y0, x1, y1, rows=True):
    n = len(D); rh = (y1 - y0) / n; ns = min(25 * sc, rh * 0.33); vs = min(30 * sc, rh * 0.38)
    for i, (name, v, key) in enumerate(D):
        yc = y0 + rh * (i + 0.5); sq = ns * 0.9
        out.append(f'<rect x="{x0:.1f}" y="{yc - sq - 2:.1f}" width="{sq:.1f}" height="{sq:.1f}" fill="{COL[key]}"/>')
        vw = tw(bn(v), vs, NF, 700); nsz = fit(name, ns, x1 - x0 - sq - 12 - vw - 14, S["bfont"], 600)
        T(x0 + sq + 12, yc - 3, name, nsz, 600, INK); T(x1, yc - 2, bn(v), vs, 700, INK, "end", fam=NF)
        T(x0 + sq + 12, yc + ns * 0.95, f"{pc(v)} of sales", ns * 0.76, 500, MUT)
        if i < n - 1: out.append(f'<line x1="{x0:.1f}" y1="{y0 + rh * (i + 1):.1f}" x2="{x1:.1f}" y2="{y0 + rh * (i + 1):.1f}" stroke="{S["grid"]}" stroke-width="1.2"/>')

def rose(x0, y0, x1, y1):
    n = len(D); TH = 360 / n; vmax = D[0][1]; U = [math.sqrt(d[1] / vmax) for d in D]; A = [-90 + i * TH for i in range(n)]
    def ext(k):
        xs, ys = [0.0], [0.0]
        for u, a in zip(U, A):
            for t in range(21):
                aa = math.radians(a - TH / 2 + TH * t / 20); xs.append(u * k * math.cos(aa)); ys.append(u * k * math.sin(aa))
        return min(xs), max(xs), min(ys), max(ys)
    lo, hi = 10, 3000
    for _ in range(50):
        k = (lo + hi) / 2; a0, a1, b0, b1 = ext(k)
        if a1 - a0 <= x1 - x0 and b1 - b0 <= y1 - y0: lo = k
        else: hi = k
    k = lo; a0, a1, b0, b1 = ext(k); cx = (x0 + x1) / 2 - (a0 + a1) / 2; cy = (y0 + y1) / 2 - (b0 + b1) / 2
    pt = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))); chk = []
    for (name, v, key), u, a in zip(D, U, A):
        R = u * k; p0 = pt(R, a - TH / 2); p1 = pt(R, a + TH / 2); chk.append(R * R / v)
        out.append(f'<path d="M{cx:.2f},{cy:.2f} L{p0[0]:.2f},{p0[1]:.2f} A{R:.2f},{R:.2f} 0 0 1 {p1[0]:.2f},{p1[1]:.2f} Z" fill="{COL[key]}"/>')
    for i in range(n):
        a = -90 + (i - 0.5) * TH; p = pt(k * max(U[i], U[i - 1]) + 2, a)
        out.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" stroke="{BG}" stroke-width="3"/>')
    if S["icons"]:
        for (name, v, key), u, a in zip(D, U, A):
            R = u * k; rl = R * 0.62; px, py = pt(rl, a); s = min(96 * sc, 2 * rl * math.sin(math.radians(TH / 2)) * 0.5, R * 0.36)
            if s >= 16: out.append(icon(key, px, py, s, on(COL[key])))
    if S.get("rose_labels"):
        for (name, v, key), u, a in zip(D, U, A):
            R = u * k; px, py = pt(R + 22 * sc, a); anc = "start" if math.cos(math.radians(a)) > 0.3 else "end" if math.cos(math.radians(a)) < -0.3 else "middle"
            dy = -10 * sc if math.sin(math.radians(a)) < -0.3 else 26 * sc if math.sin(math.radians(a)) > 0.3 else 8 * sc
            T(px, py + dy, f"{name.split(',')[0]} {pc(v)}", 22 * sc, 700, INK, anc)
    print("rose area/value spread %", round(100 * (max(chk) - min(chk)) / min(chk), 6))

def bars(x0, y0, x1, y1):
    n = len(D); rh = (y1 - y0) / n; bh = min(rh * 0.42, 64 * sc); ns = min(26 * sc, rh * 0.26); vs = min(32 * sc, rh * 0.3)
    vw = tw("$254.1bn  53%", vs, NF, 700) + 16; scl = (x1 - x0 - vw) / D[0][1]
    for i, (name, v, key) in enumerate(D):
        yt = y0 + rh * i + rh * 0.12; T(x0 + 12 * sc, yt + ns, name, ns, 600, INK)
        by = yt + ns + 12 * sc; w = v * scl
        out.append(f'<rect x="{x0:.1f}" y="{by:.1f}" width="{w:.1f}" height="{bh:.1f}" rx="{S.get("radius", 0)}" fill="{COL[key]}"/>')
        T(x0 + w + 14, by + bh * 0.5 + vs * 0.36, bn(v), vs, 700, INK, fam=NF)
        T(x0 + w + 14 + tw(bn(v), vs, NF, 700) + 12, by + bh * 0.5 + vs * 0.36, pc(v), vs * 0.72, 500, MUT)
    out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x0:.1f}" y2="{y1:.1f}" stroke="{INK}" stroke-width="2"/>')

def columns(x0, y0, x1, y1):
    n = len(D); cw = (x1 - x0) / n; bw = cw * 0.62; base = y1 - 70 * sc; top = y0 + 60 * sc; scl = (base - top) / D[0][1]
    for i, (name, v, key) in enumerate(D):
        cx = x0 + cw * (i + 0.5); h = v * scl
        out.append(f'<rect x="{cx - bw / 2:.1f}" y="{base - h:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{COL[key]}"/>')
        T(cx, base - h - 14 * sc, bn(v), fit(bn(v), 30 * sc, cw * 0.98, NF), 700, INK, "middle", fam=NF)
        nm = name.split(",")[0]; T(cx, base + 34 * sc, nm, fit(nm, 24 * sc, cw * 0.95, S["bfont"], 600), 600, INK, "middle")
        T(cx, base + 62 * sc, pc(v), 20 * sc, 500, MUT, "middle")
    out.append(f'<line x1="{x0:.1f}" y1="{base:.1f}" x2="{x1:.1f}" y2="{base:.1f}" stroke="{INK}" stroke-width="2"/>')

def treemap(x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0; g = 4 * sc; R = {}
    wi = w * D[0][1] / TOTAL; R["iph"] = (x0, y0, wi, h); rx, rw = x0 + wi, w - wi; rest = TOTAL - D[0][1]
    hs = h * D[1][1] / rest; R["svc"] = (rx, y0, rw, hs); ry, rh = y0 + hs, h - hs; r2 = rest - D[1][1]; xx = rx
    for name, v, key in D[2:]: ww = rw * v / r2; R[key] = (xx, ry, ww, rh); xx += ww
    chk = []
    for name, v, key in D:
        x, yy, ww, hh = R[key]; chk.append(ww * hh / v); fc = on(COL[key])
        out.append(f'<rect x="{x + g / 2:.1f}" y="{yy + g / 2:.1f}" width="{ww - g:.1f}" height="{hh - g:.1f}" rx="{S.get("radius", 0)}" fill="{COL[key]}"/>')
        nm = name.split(",")[0]; vs = fit(pc(v), min(110 * sc, hh * 0.3, ww * 0.42), ww - 28 * sc, NF); ns = fit(nm, min(30 * sc, vs * 0.45), ww - 28 * sc, S["bfont"], 700)
        T(x + 16 * sc, yy + 18 * sc + ns, nm, ns, 700, fc); T(x + 16 * sc, yy + 24 * sc + ns + vs * 0.86, pc(v), vs, 700, fc, fam=NF)
        bs = fit(bn(v), 20 * sc, ww - 28 * sc, S["bfont"], 500); T(x + 16 * sc, yy + 34 * sc + ns + vs * 0.86 + bs, bn(v), bs, 500, fc)
    print("treemap area/value spread %", round(100 * (max(chk) - min(chk)) / min(chk), 6))

def waffle(x0, y0, x1, y1):
    raw = [100 * d[1] / TOTAL for d in D]; fl = [int(r) for r in raw]
    for i in sorted(range(5), key=lambda i: raw[i] - fl[i], reverse=True)[:100 - sum(fl)]: fl[i] += 1
    V = S.get("waffle_v")
    if S.get("waffle_full"):   # user 23 Dec: grid edge to edge of the border, key as two compact lines underneath
        ns = S.get("key_ns", 21) * sc; rh = S.get("key_rh", 36) * sc; keyh = 2 * rh + 22 * sc + S.get("key_pad", 0) * sc + (34 * sc if S.get("key_logo") else 0)
        cs = min((x1 - x0) / 10, (y1 - y0 - keyh) / 10); ch = cs; g = cs * 0.1; ox = x0 + (x1 - x0 - cs * 10) / 2; oy = y0
        if S.get("cell_rect"):   # equal cells (each still exactly 1%), as wide as the border allows, height from the room left
            ch = cs; cs = (x1 - x0) / 10; ox = x0; g = min(cs, ch) * 0.1
        seq = [d[2] for d, c in zip(D, fl) for _ in range(c)]
        for i, key in enumerate(seq):
            r, c = i // 10, i % 10
            out.append(f'<rect x="{ox + c * cs + g / 2:.1f}" y="{oy + r * ch + g / 2:.1f}" width="{cs - g:.1f}" height="{ch - g:.1f}" rx="{min(cs, ch) * 0.12:.1f}" fill="{COL[key]}"/>')
        rows = [D[:3], D[3:]]; ky = oy + ch * 10 + 20 * sc + ns
        for ri, row in enumerate(rows):
            items = []
            for name, v, key in row:
                w = ns * S.get("key_sq", 0.9) + 10 * sc + tw(name, ns, S["bfont"], S.get("key_w", 600)) + 8 * sc + tw(bn(v), ns, NF, 700) + 6 * sc + tw(pc(v), ns, S["bfont"], 500); items.append((name, v, key, w))
            gap = (cs * 10 - sum(i[3] for i in items)) / max(len(items) - 1, 1) if len(items) > 1 else 0
            gap = min(gap, 60 * sc); x = ox; yb = ky + ri * rh
            for name, v, key, w in items:
                sq = ns * S.get("key_sq", 0.9); out.append(f'<rect x="{x:.1f}" y="{yb - ns * 0.78 - (sq - ns * 0.78) / 2:.1f}" width="{sq:.1f}" height="{sq:.1f}" rx="{sq * 0.18 if S.get("key_sq") else 0:.1f}" fill="{COL[key]}"/>'); xx = x + sq + 10 * sc
                T(xx, yb, name, ns, S.get("key_w", 600), INK); xx += tw(name, ns, S["bfont"], S.get("key_w", 600)) + 8 * sc
                T(xx, yb, bn(v), ns, 700, INK, fam=NF); xx += tw(bn(v), ns, NF, 700) + 6 * sc
                T(xx, yb, pc(v), ns, 500, MUT); x += w + gap
        if S.get("key_logo"):   # user 23 Dec: no footer line; logo bottom right beside the key, source under the key, margin only under the logo
            import te_logo as tl
            lh = 46 * sc; out.append(tl.lockup(ox + cs * 10, y1 - lh, lh, S["dark"]))
            T(ox, y1 - 4 * sc, S["src"], fit(S["src"], 15 * sc, cs * 10 - tl.lockup_width(lh) - 40 * sc, S["bfont"], 500), 500, MUT)
        print("waffle full", dict(zip([d[0] for d in D], fl)), sum(fl), "cell", round(cs, 1)); return
    if S.get("waffle_big"):   # chart is the hero (user 23 Dec): biggest grid that leaves room for a compact one-line key
        keyh = 5 * 40 * sc + 24 * sc + 34 * sc; cs = min((x1 - x0) / 10, (y1 - y0 - keyh) / 10); g = cs * 0.12
        ox = x0 + (x1 - x0 - cs * 10) / 2; oy = y0
        seq = [d[2] for d, c in zip(D, fl) for _ in range(c)]
        for i, key in enumerate(seq):
            r, c = i // 10, i % 10
            out.append(f'<rect x="{ox + c * cs + g / 2:.1f}" y="{oy + r * cs + g / 2:.1f}" width="{cs - g:.1f}" height="{cs - g:.1f}" rx="{cs * 0.12:.1f}" fill="{COL[key]}"/>')
        ky = oy + cs * 10 + 24 * sc; rh = 40 * sc; ns = 23 * sc
        for i, (name, v, key) in enumerate(D):
            yb = ky + rh * (i + 0.72); sq = ns * 0.9
            out.append(f'<rect x="{ox:.1f}" y="{yb - sq + 2:.1f}" width="{sq:.1f}" height="{sq:.1f}" fill="{COL[key]}"/>')
            T(ox + sq + 12 * sc, yb, name, ns, 600, INK)
            T(ox + cs * 10 - 90 * sc, yb, bn(v), ns, 700, INK, "end", fam=NF)
            T(ox + cs * 10, yb, pc(v), ns, 500, MUT, "end")
        print("waffle big", dict(zip([d[0] for d in D], fl)), sum(fl), "cell", round(cs, 1)); return
    if V:   # tall post: grid on top across the width, key line, ranked list underneath (user 23 Dec: T taller)
        cs = min((x1 - x0) * 0.78 / 10, (y1 - y0) * 0.56 / 10); g = cs * 0.14; ox = x0 + (x1 - x0 - cs * 10) / 2; oy = y0 + 6 * sc
    else:
        gx1 = x0 + (x1 - x0) * 0.56; cs = min((gx1 - x0) / 10, (y1 - y0) / 10); g = cs * 0.14; ox = x0
        oy = y0 + (y1 - y0 - cs * 10) / 2
    seq = [d[2] for d, c in zip(D, fl) for _ in range(c)]
    for i, key in enumerate(seq):
        r, c = i // 10, i % 10
        out.append(f'<rect x="{ox + c * cs + g / 2:.1f}" y="{oy + r * cs + g / 2:.1f}" width="{cs - g:.1f}" height="{cs - g:.1f}" rx="{cs * 0.12:.1f}" fill="{COL[key]}"/>')
    if V:
        T(ox, oy + cs * 10 + 30 * sc, "Each square = 1% of sales ($4.8bn)", 19 * sc, 500, MUT)
        legend(ox, oy + cs * 10 + 62 * sc, ox + cs * 10, y1)
    else:
        legend(x0 + cs * 10 + 34 * sc, oy, x1, oy + cs * 10)
        T(x0, oy + cs * 10 + 34 * sc, "Each square = 1% of sales ($4.8bn)", 19 * sc, 500, MUT)
    print("waffle", dict(zip([d[0] for d in D], fl)), sum(fl))

def stackbar(x0, y0, x1, y1):
    bh = min(150 * sc, (y1 - y0) * 0.24); by = y0 + 40 * sc; x = x0; pos = []
    for name, v, key in D:
        w = (x1 - x0) * v / TOTAL
        out.append(f'<rect x="{x:.1f}" y="{by:.1f}" width="{max(w - 3, 1):.1f}" height="{bh:.1f}" fill="{COL[key]}"/>')
        if w > 120 * sc: T(x + 14 * sc, by + bh * 0.62, pc(v), fit(pc(v), 56 * sc, w - 24 * sc, NF), 700, on(COL[key]), fam=NF)
        pos.append((x + w / 2, key)); x += w
    legend(x0, by + bh + 60 * sc, x1, y1)
    # small leader ticks from each part down to the list
    print("stackbar ok")

def circles(x0, y0, x1, y1):
    sq = [math.sqrt(d[1]) for d in D]; lab = 70 * sc; gap = 26 * sc
    k = min((y1 - y0 - lab) / (2 * sq[0]), (x1 - x0 - 4 * gap) / (2 * sum(sq)))
    tot_w = 2 * k * sum(sq) + 4 * gap; x = x0 + (x1 - x0 - tot_w) / 2; base = y0 + 2 * k * sq[0] + (y1 - y0 - lab - 2 * k * sq[0]) / 2; chk = []
    for (name, v, key), s in zip(D, sq):
        r = k * s; cx = x + r; out.append(f'<circle cx="{cx:.1f}" cy="{base - r:.1f}" r="{r:.1f}" fill="{COL[key]}"/>'); chk.append(r * r / v)
        if r > 90 * sc: T(cx, base - r + 18 * sc, pc(v), fit(pc(v), r * 0.5, r * 1.4, NF), 700, on(COL[key]), "middle", fam=NF)
        nm = name.split(",")[0]; T(cx, base + 34 * sc, nm, fit(nm, 22 * sc, max(2 * r, 120 * sc), S["bfont"], 600), 600, INK, "middle")
        T(cx, base + 60 * sc, bn(v) if r > 90 * sc else f"{bn(v)} · {pc(v)}", 18 * sc, 500, MUT, "middle"); x += 2 * r + gap
    print("circles area/value spread %", round(100 * (max(chk) - min(chk)) / min(chk), 6))

f = S["form"]; L = S["legend"]
if f == "rose":
    if L == "right":
        m = X0 + (X1 - X0) * S["split_at"]; rose(X0, Y0, m - 20, Y1); legend(m + 16, Y0 + 6, X1, Y1 - 6)
    elif L == "below":
        m = Y0 + (Y1 - Y0) * S.get("v_at", 0.6); rose(X0, Y0, X1, m - 14); legend(X0 + 40 * sc, m + 20 * sc, X1 - 40 * sc, Y1)
    else: rose(X0 + 110 * sc, Y0 + 70 * sc, X1 - 110 * sc, Y1 - 50 * sc)
elif f == "bars": bars(X0, Y0, X1, Y1)
elif f == "columns": columns(X0, Y0, X1, Y1)
elif f == "treemap": treemap(X0, Y0, X1, Y1)
elif f == "waffle": waffle(X0, Y0, X1, Y1)
elif f == "stackbar": stackbar(X0, Y0, X1, Y1)
elif f == "circles": circles(X0, Y0, X1, Y1)
out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(out)); print("ok", sys.argv[1], f"{W}x{H}")
