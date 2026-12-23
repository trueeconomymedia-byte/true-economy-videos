#!/usr/bin/env python3
"""Sized pie, 23 Dec 2026: where Apple's sales came from, FY2026 (Apple Form 10-K, year to 26 Sep 2026).
Per-post builder following the sizedpie main style (looks.json, 8 Dec 2026): one-line headline + italic subheading, sized pie
left (equal angles, radius = k*sqrt(value) so AREA carries the value, no labels on the wedges, a simple symbol inside each
segment), ranked list right (colour square, name, value, share), takeaway, then one of the four fixed footers (te_footer).
  python3 make.py OUT.svg [spec.json]
"""
import sys, math, json, os
sys.path.insert(0, "/tmp/tev/scripts")
from te_footer import footer
from PIL import ImageFont
import subprocess

# $m, Apple 10-K FY2026 "Net sales by category"; total 478,834
D = [("iPhone", 254098, "iph"), ("Services", 123301, "svc"), ("Mac", 37929, "mac"),
     ("Wearables, Home and Accessories", 35577, "wea"), ("iPad", 27929, "ipd")]
TOTAL = 478834
assert sum(d[1] for d in D) == TOTAL
S = {"W": 1080, "H": 864, "B": 56, "bg": "#FDFCF8", "ink": "#141414", "muted": "#5A554B", "grid": "#D5CDBD",
     "tfont": "Gloock", "tweight": 400, "bfont": "Fraunces", "tsize": 60,
     "title": "More than half of Apple's sales come from the iPhone",
     "sub": "Apple net sales by product, financial year to 26 September 2026 \u00b7 area shows the share",
     "take": "The iPhone alone brought in more than all of Apple's other products and services.",
     "src": "Source: Apple Form 10-K, fiscal 2026 (net sales by category) \u00b7 shares of $478.8bn",
     "footer": "rule_above", "bar": "top_thin",
     "col": {"iph": "#3A6FC4", "svc": "#2E8F6C", "mac": "#1F2F63", "wea": "#9C4A8C", "ipd": "#E8B83A"},
     "split_at": 0.47, "icons": True, "sep": 3, "start": -90.0, "list_names": {"wea": "Wearables, home, accessories"},
     "on_light": "#141414", "logo_dark": False, "sub_italic": True}
if len(sys.argv) > 2: S.update(json.load(open(sys.argv[2])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]; COL = S["col"]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']
_F = {}
def _font(fam, weight):
    k = (fam, weight)
    if k not in _F:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200}.get(weight, 200) }"], capture_output=True, text=True).stdout
        _F[k] = ImageFont.truetype(p, 200)
        try:
            ax = _F[k].get_variation_axes()
            _F[k].set_variation_by_axes([min(max(weight, a["minimum"]), a["maximum"]) if a["name"] in (b"Weight", "Weight") else a["default"] for a in ax])
        except Exception: pass
    return _F[k]
def tw(s, size, fam, weight=700): return _font(fam, weight).getlength(s) * size / 200
def fit(s, size, maxw, fam, weight=700, lo=10):
    while size > lo and tw(s, size, fam, weight) > maxw: size -= 0.5
    return size
def T(x, y, s, size, weight, fill, anchor="start", italic=False, fam=None):
    s = s.replace("&", "&amp;")
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam or S["bfont"]}" font-size="{size:.1f}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + f'>{s}</text>')
def lum(h): r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return 0.2126 * r + 0.7152 * g + 0.0722 * b
def on(h): return "#FFFFFF" if lum(h) < 0.52 else S["on_light"]
CW = W - 2 * B

# ---------- header ----------
y = B
bars = {"top_thin": (96, 4), "top_thick": (96, 9)}
if S["bar"] in bars:
    bw, bt = bars[S["bar"]]; sc = W / 1080
    out.append(f'<rect x="{B}" y="{y}" width="{bw * sc:.1f}" height="{bt * sc:.1f}" fill="{INK}"/>'); y += bt * sc + 26 * sc
ts = fit(S["title"], S["tsize"], CW, S["tfont"], S["tweight"]); y += ts * 0.74
T(B, y, S["title"], ts, S["tweight"], INK, fam=S["tfont"])
ss = fit(S["sub"], 24, CW, S["bfont"], 500); y += ss + 20
T(B, y, S["sub"], ss, 500, MUT, italic=S["sub_italic"])
top = y + 28
# ---------- footer ----------
fsvg, ftop = footer(S["footer"], B, W - B, H - B, S["src"], h=40, size=15, ink=INK, muted=MUT, font=S["bfont"], bleed_right=W, dark=S["logo_dark"])
out.append(fsvg)
tks = fit(S["take"], 27, CW, S["bfont"], 700); ty = ftop - 24
T(B, ty, S["take"], tks, 700, INK)
bot = ty - tks - 22

# ---------- icons (simple outline symbols, drawn in the segment's text colour) ----------
def icon(kind, cx, cy, s, c):
    sw = max(2.2, s * 0.085)
    g = f'<g fill="none" stroke="{c}" stroke-width="{sw:.1f}" stroke-linejoin="round" stroke-linecap="round">'
    if kind == "iph":
        w, h = s * 0.52, s; g += f'<rect x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.2:.1f}"/>'
        g += f'<line x1="{cx - w*0.16:.1f}" y1="{cy - h/2 + h*0.09:.1f}" x2="{cx + w*0.16:.1f}" y2="{cy - h/2 + h*0.09:.1f}"/>'
    elif kind == "ipd":
        w, h = s * 0.76, s; g += f'<rect x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.1:.1f}"/>'
        g += f'<circle cx="{cx:.1f}" cy="{cy + h/2 - h*0.08:.1f}" r="{sw*0.55:.1f}" fill="{c}" stroke="none"/>'
    elif kind == "mac":
        w, h = s * 0.84, s * 0.56; y0 = cy - s * 0.36
        g += f'<rect x="{cx - w/2:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{s*0.05:.1f}"/>'
        g += f'<path d="M{cx - s*0.6:.1f},{y0 + h + s*0.12:.1f} L{cx + s*0.6:.1f},{y0 + h + s*0.12:.1f}"/>'
    elif kind == "wea":
        w, h = s * 0.56, s * 0.66
        g += f'<rect x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.28:.1f}"/>'
        g += f'<path d="M{cx - w*0.3:.1f},{cy - h/2:.1f} L{cx - w*0.24:.1f},{cy - s/2:.1f} L{cx + w*0.24:.1f},{cy - s/2:.1f} L{cx + w*0.3:.1f},{cy - h/2:.1f}"/>'
        g += f'<path d="M{cx - w*0.3:.1f},{cy + h/2:.1f} L{cx - w*0.24:.1f},{cy + s/2:.1f} L{cx + w*0.24:.1f},{cy + s/2:.1f} L{cx + w*0.3:.1f},{cy + h/2:.1f}"/>'
    elif kind == "svc":   # a cloud
        r = s * 0.2; yb = cy + s * 0.22
        g += (f'<path d="M{cx - s*0.42:.1f},{yb:.1f} A{r:.1f},{r:.1f} 0 0 1 {cx - s*0.3:.1f},{yb - s*0.36:.1f} '
              f'A{s*0.26:.1f},{s*0.26:.1f} 0 0 1 {cx + s*0.2:.1f},{yb - s*0.42:.1f} A{s*0.22:.1f},{s*0.22:.1f} 0 0 1 {cx + s*0.42:.1f},{yb:.1f} Z"/>')
    return g + "</g>"

# ---------- sized pie ----------
X0, X1, Y0, Y1 = B, W - B, top, bot
V = S.get("split") == "v"
m = X0 + (X1 - X0) * S["split_at"]
PX0, PX1, PY0, PY1 = (X0, m - 20, Y0, Y1) if not V else (X0, X1, Y0, Y0 + (Y1 - Y0) * S.get("v_at", 0.58) - 14)
n = len(D); TH = 360.0 / n; vmax = max(d[1] for d in D); U = [math.sqrt(d[1] / vmax) for d in D]
A = [S["start"] + i * TH for i in range(n)]
def extent(k):
    xs, ys = [0.0], [0.0]
    for u, a in zip(U, A):
        for t in range(21):
            aa = math.radians(a - TH / 2 + TH * t / 20); xs.append(u * k * math.cos(aa)); ys.append(u * k * math.sin(aa))
    return min(xs), max(xs), min(ys), max(ys)
lo, hi = 10.0, 3000.0
for _ in range(50):
    k = (lo + hi) / 2; a0, a1, b0, b1 = extent(k)
    if a1 - a0 <= PX1 - PX0 and b1 - b0 <= PY1 - PY0: lo = k
    else: hi = k
k = lo; a0, a1, b0, b1 = extent(k)
cx = (PX0 + PX1) / 2 - (a0 + a1) / 2; cy = (PY0 + PY1) / 2 - (b0 + b1) / 2
def pt(r, a): return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
chk = []
for (name, v, key), u, a in zip(D, U, A):
    R = u * k; p0 = pt(R, a - TH / 2); p1 = pt(R, a + TH / 2)
    out.append(f'<path d="M{cx:.2f},{cy:.2f} L{p0[0]:.2f},{p0[1]:.2f} A{R:.2f},{R:.2f} 0 0 1 {p1[0]:.2f},{p1[1]:.2f} Z" fill="{COL[key]}"/>')
    chk.append(math.radians(TH) / 2 * R * R / v)
for i in range(n):
    a = S["start"] + (i - 0.5) * TH; R = k * max(U[i], U[i - 1]) + 2; p = pt(R, a)
    out.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" stroke="{BG}" stroke-width="{S["sep"]}"/>')
if S["icons"]:
    for (name, v, key), u, a in zip(D, U, A):
        R = u * k; rl = R * 0.62; px, py = pt(rl, a); ch = 2 * rl * math.sin(math.radians(TH / 2))
        s = min(96, ch * 0.5, R * 0.36)
        if s >= 16: out.append(icon(key, px, py, s, on(COL[key])))
spread = 100 * (max(chk) - min(chk)) / min(chk)
print("rose k", round(k, 3), "area/value spread %", round(spread, 6))
for (name, v, key), u in zip(D, U): print("  ", name, v, "R", round(u * k, 1))
assert spread < 1.0

# ---------- ranked list ----------
lx0, lx1 = m + 16, X1; ly0, ly1 = Y0 + 6, Y1 - 6
if V: lx0, lx1, ly0, ly1 = X0 + S.get("leg_in", 40), X1 - S.get("leg_in", 40), PY1 + 24, Y1; rh = (ly1 - ly0) / n
for i, (name, v, key) in enumerate(D):
    yc = ly0 + rh * (i + 0.5); nm = S["list_names"].get(key, name)
    sq = 22; out.append(f'<rect x="{lx0:.1f}" y="{yc - 22:.1f}" width="{sq}" height="{sq}" fill="{COL[key]}"/>')
    val = f"${v / 1000:.1f}bn"; sh = f"{100 * v / TOTAL:.0f}%"
    vs = 30; vw = tw(val, vs, S["bfont"], 700)
    ns = fit(nm, 25, lx1 - lx0 - sq - 12 - vw - 16, S["bfont"], 600)
    T(lx0 + sq + 12, yc - 3, nm, ns, 600, INK)
    T(lx1, yc - 2, val, vs, 700, INK, "end")
    T(lx0 + sq + 12, yc + 25, f"{sh} of sales", 19, 500, MUT)
    if i < n - 1: out.append(f'<line x1="{lx0:.1f}" y1="{ly0 + rh * (i + 1):.1f}" x2="{lx1:.1f}" y2="{ly0 + rh * (i + 1):.1f}" stroke="{S["grid"]}" stroke-width="1.2"/>')
out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(out))
print("ok", sys.argv[1], f"{W}x{H}")
