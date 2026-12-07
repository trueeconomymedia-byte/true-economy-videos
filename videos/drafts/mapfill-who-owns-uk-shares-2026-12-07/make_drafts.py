#!/usr/bin/env python3
"""No-rules drafts R-Z and remixes J-M for the 7 Dec 2026 Championship post (Who owns the UK's stock market?)."""
import sys, json, math, subprocess, html, numpy as np
from PIL import Image, ImageFont
sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo

OUT = "/tmp/drafts"
KITS = {k["id"]: k for k in (json.loads(l) for l in open(f"{OUT}/kits.jsonl"))}
ORDER = [l.strip() for l in open(f"{OUT}/kit_order.txt") if l.strip()]
P = [("Overseas investors", 58.8, "about £1.49tn"), ("UK institutions", 29.6, "about £0.75tn"), ("UK individuals", 11.6, "£295bn")]
assert abs(sum(p[1] for p in P) - 100) < 1e-9
TOTAL = 2.54
SRC = "Source: ONS, Ownership of UK quoted shares: 2024 (end of 2024, published 29 Jan 2026)"
E = lambda t: html.escape(str(t), quote=False)

_fc = {}
def ffile(fam, wt):
    key = (fam, wt)
    if key not in _fc:
        _fc[key] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400:80,500:100,600:180,700:200,800:205}.get(wt,80) }"], capture_output=True, text=True).stdout
    return _fc[key]
def tw(text, fam, wt, size):
    try: return ImageFont.truetype(ffile(fam, wt), int(size)).getlength(text)
    except Exception: return len(text) * size * 0.55
def fit(text, fam, wt, size, maxw, minsize=20):
    while size > minsize and tw(text, fam, wt, size) > maxw: size -= 1
    return size
def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)); return 0.2126 * r + 0.7152 * g + 0.0722 * b
def on(fill, k): return "#FFFFFF" if lum(fill) < 0.55 else k["ink"]
def T(x, y, s, txt, fam, wt, col, anchor="start", italic=False):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{s:.1f}" fill="{col}" text-anchor="{anchor}"'
            + (' font-style="italic"' if italic else "") + f'>{E(txt)}</text>')

def frame(k, W, H, title, sub, M=60, tscale=1.0):
    """background, header device, title (2 lines), subtitle; returns (svg parts, y below header)."""
    o = [f'<rect width="{W}" height="{H}" fill="{k["bg"]}"/>']
    tf, twt = k["fonts"]["title"]; bf, bwt = k["fonts"]["body"]
    y = M
    if k["header"] == "redrule":
        o.append(f'<rect x="0" y="0" width="{W}" height="8" fill="{k["accent"]}"/><rect x="{M}" y="8" width="70" height="26" fill="{k["accent"]}"/>'); y += 20
    if k["header"] == "shortbar":
        o.append(f'<rect x="{M}" y="{y}" width="80" height="9" fill="{k["accent"]}"/>'); y += 30
    ts = min(fit(t, tf, twt, k["title_size"] * tscale, W - 2 * M) for t in title)
    for i, t in enumerate(title):
        y += ts * (0.9 if i == 0 else 1.08)
        if k["highlight"] == "marker" and i == 1:
            w = tw(t, tf, twt, ts); o.append(f'<rect x="{M - 6}" y="{y - ts * 0.42:.1f}" width="{w + 12:.1f}" height="{ts * 0.5:.1f}" fill="{k["accent"]}"/>')
        o.append(T(M, y, ts, t, tf, twt, k["main"] if (k["highlight"] == "color" and i == 1) else k["ink"], italic=(k["highlight"] == "italic" and i == 1)))
    if sub:
        ss = fit(sub, bf, bwt, 26, W - 2 * M, 16); y += ss * 1.7; o.append(T(M, y, ss, sub, bf, bwt, k["muted"]))
    return o, y + 20

def foot(k, W, H, M=60, logo_h=50):
    bf, bwt = k["fonts"]["body"]; lw = logo_h * 3.2
    s = fit(SRC, bf, 400, 17, W - 2 * M - lw - 20, 11)
    return [T(M, H - M + 4, s, SRC, bf, 400, k["muted"]), logo(W - M, H - M - logo_h + 12, logo_h, text=True)]

def label(k, x, y, pct, name, extra=None, anchor="start", big=44, col=None):
    nf, nwt = k["fonts"]["num"]; bf, bwt = k["fonts"]["body"]
    o = [T(x, y, big, f"{pct:g}%", nf, nwt, col or k["ink"], anchor), T(x, y + big * 0.62 + 6, big * 0.5, name, bf, bwt, k["ink"], anchor)]
    if extra: o.append(T(x, y + big * 0.62 + 8 + big * 0.55, big * 0.42, extra, bf, 400, k["muted"], anchor))
    return o

def cols(k): return [k["main"], k["second"], k["third"]]

def save(name, W, H, parts):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}">' + "".join(parts) + "</svg>"
    open(f"{OUT}/{name}.svg", "w").write(svg)
    subprocess.run(["rsvg-convert", f"{OUT}/{name}.svg", "-o", f"{OUT}/{name}.png"], check=True)
    print("built", name, W, H)

CHECK = []
# ---------------- R: waffle of 1,000 squares (0.1% each) ----------------
def R(k):
    W, H = 1080, 1150; o, y = frame(k, W, H, ["Who owns the UK’s", "stock market?"], "1,000 squares = all UK quoted shares, end of 2024 (each square 0.1%)")
    C, Rr = 40, 25; gx = 60; cell = (W - 2 * gx) / C; gy = y + 10; n = [588, 296, 116]; assert sum(n) == 1000
    seq = sum(([c] * m for c, m in zip(cols(k), n)), [])
    for i, c in enumerate(seq):
        r, q = divmod(i, C); o.append(f'<rect x="{gx + q * cell + 1:.1f}" y="{gy + r * cell + 1:.1f}" width="{cell - 2:.1f}" height="{cell - 2:.1f}" fill="{c}"/>')
    CHECK.append(("R waffle counts", n, [p[1] * 10 for p in P]))
    ly = gy + Rr * cell + 70
    for i, ((nm, pct, v), c) in enumerate(zip(P, cols(k))):
        x = gx + i * (W - 2 * gx) / 3
        o.append(f'<rect x="{x}" y="{ly - 34}" width="22" height="22" fill="{c}"/>'); o += label(k, x + 32, ly - 12, pct, nm, v, big=46)
    save("R", W, H, o + foot(k, W, H))
# ---------------- S: treemap (one level, area = share) ----------------
def S(k):
    W, H = 1080, 1080; o, y = frame(k, W, H, ["Most of the UK stock market", "is owned from abroad"], "Share of UK quoted shares by owner, end of 2024 (area = share)")
    x0, x1, y0, y1 = 60, W - 60, y + 10, H - 120; w, h = x1 - x0, y1 - y0
    wa = w * 0.588; hb = h * 29.6 / 41.2
    rects = [(x0, y0, wa, h), (x0 + wa + 4, y0, w - wa - 4, hb - 2), (x0 + wa + 4, y0 + hb + 2, w - wa - 4, h - hb - 2)]
    CHECK.append(("S treemap area shares", [round(100 * a / (w * h), 1) for a in (wa * h, (w - wa) * hb, (w - wa) * (h - hb))], [p[1] for p in P]))
    for (rx, ry, rw, rh), (nm, pct, v), c in zip(rects, P, cols(k)):
        o.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="{c}" rx="{k["radius"]}"/>')
        tc = on(c, k); big = 84 if pct > 50 else 56
        o.append(T(rx + 24, ry + big + 16, big, f"{pct:g}%", k["fonts"]["num"][0], 700, tc)); o.append(T(rx + 26, ry + big + 54, 28, nm, k["fonts"]["body"][0], 500, tc))
        o.append(T(rx + 26, ry + big + 88, 22, v, k["fonts"]["body"][0], 400, tc))
    save("S", W, H, o + foot(k, W, H))
# ---------------- T: one split bar, landscape ----------------
def T_(k):
    W, H = 1080, 566; M = 50; o, y = frame(k, W, H, ["Who owns the UK’s stock market?", "Mostly investors abroad"], "Share of UK quoted shares, end of 2024", M=M, tscale=0.62)
    x0, x1 = M, W - M; by = y + 110; bh = 90; x = x0
    for (nm, pct, v), c in zip(P, cols(k)):
        w = (x1 - x0) * pct / 100; o.append(f'<rect x="{x:.1f}" y="{by}" width="{w - 3:.1f}" height="{bh}" fill="{c}" rx="{min(k["radius"], 10)}"/>')
        o.append(T(x + 4, by - 16, 40 if pct > 20 else 32, f"{pct:g}%", k["fonts"]["num"][0], 700, k["ink"]))
        nmz = 22 if pct > 20 else 17
        o.append(T(x + 4, by + bh + 32, nmz, nm, k["fonts"]["body"][0], 500, k["ink"])); x += w
    CHECK.append(("T bar widths %", [p[1] for p in P], [p[1] for p in P]))
    save("T", W, H, o + foot(k, W, H, M=M, logo_h=40))
# ---------------- U: donut with the total in the middle ----------------
def arc(cx, cy, r0, r1, a0, a1, fill):
    p = lambda r, a: (cx + r * math.sin(a), cy - r * math.cos(a)); lg = 1 if a1 - a0 > math.pi else 0
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p(r1, a0), p(r1, a1), p(r0, a1), p(r0, a0)
    return f'<path d="M{x1:.2f},{y1:.2f} A{r1},{r1} 0 {lg} 1 {x2:.2f},{y2:.2f} L{x3:.2f},{y3:.2f} A{r0},{r0} 0 {lg} 0 {x4:.2f},{y4:.2f} Z" fill="{fill}"/>'
def U(k):
    W, H = 1080, 1080; o, y = frame(k, W, H, ["Who owns £2.54tn of", "UK shares?"], "UK quoted shares by owner, end of 2024")
    cx, cy, R1 = 400, y + 330, 300; a = 0
    for (nm, pct, v), c in zip(P, cols(k)):
        b = a + 2 * math.pi * pct / 100; o.append(arc(cx, cy, R1 * 0.58, R1, a + 0.006, b - 0.006, c)); a = b
    o.append(T(cx, cy - 4, 64, "£2.54tn", k["fonts"]["num"][0], 700, k["ink"], "middle")); o.append(T(cx, cy + 40, 24, "all UK quoted shares", k["fonts"]["body"][0], 400, k["muted"], "middle"))
    for i, ((nm, pct, v), c) in enumerate(zip(P, cols(k))):
        ly = y + 150 + i * 200; o.append(f'<rect x="{cx + R1 + 50}" y="{ly - 36}" width="10" height="110" fill="{c}"/>'); o += label(k, cx + R1 + 76, ly, pct, nm, v, big=52)
    CHECK.append(("U donut angles deg", [round(p[1] * 3.6, 2) for p in P], [p[1] for p in P]))
    save("U", W, H, o + foot(k, W, H))
# ---------------- V: proportional circles in pounds (area = value) ----------------
def V(k):
    W, H = 1080, 1350; o, y = frame(k, W, H, ["UK shares worth £2.54tn:", "who holds the money?"], "Value of UK quoted shares by owner, end of 2024 · circle area = value · ~ = share x £2.54tn")
    vals = [TOTAL * p[1] / 100 for p in P]; K = 300 / math.sqrt(vals[0]); rs = [K * math.sqrt(v) for v in vals]
    CHECK.append(("V area/value k", [round(math.pi * r * r / v) for r, v in zip(rs, vals)], "equal"))
    cx0 = 60 + rs[0]; cy0 = y + 40 + rs[0]; pol = lambda d, a: (cx0 + d * math.cos(math.radians(a)), cy0 + d * math.sin(math.radians(a)))
    pos = [(cx0, cy0), pol(rs[0] + rs[1] + 4, 45), pol(rs[0] + rs[2] + 4, 105)]
    for (x, yy), r, c in zip(pos, rs, cols(k)): o.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="{c}"/>')
    for i, ((x, yy), r, (nm, pct, v), c) in enumerate(zip(pos, rs, P, cols(k))):
        tc = on(c, k); nf = k["fonts"]["num"][0]; bf = k["fonts"]["body"][0]
        if i < 2:
            o.append(T(x, yy - 6, 60 if i == 0 else 44, v.replace("about ", "~"), nf, 700, tc, "middle")); o.append(T(x, yy + 34, 26 if i == 0 else 22, nm, bf, 500, tc, "middle"))
            o.append(T(x, yy + 66, 22 if i == 0 else 19, f"{pct:g}%", bf, 400, tc, "middle"))
        else:
            o.append(T(x - r, yy + r + 44, 38, v, nf, 700, k["ink"])); o.append(T(x - r, yy + r + 76, 22, f"{nm} · {pct:g}%", bf, 500, k["ink"]))
    save("V", W, H, o + foot(k, W, H))
# ---------------- W: hero number + thin split bar ----------------
def W_(k):
    W, H = 1080, 1200; o, y = frame(k, W, H, ["Owned from abroad:", "the UK stock market"], "Share of UK quoted shares held by overseas investors, end of 2024")
    nf = k["fonts"]["num"][0]; bf = k["fonts"]["body"][0]
    o.append(T(60, y + 300, 300, "58.8%", nf, 700, k["main"])); o.append(T(64, y + 370, 36, "of UK quoted shares, a record high", bf, 500, k["ink"]))
    o.append(T(64, y + 418, 26, "up from 57.7% at the end of 2022", bf, 400, k["muted"]))
    by = y + 520; x = 60; w0 = W - 120
    for (nm, pct, v), c in zip(P, cols(k)):
        w = w0 * pct / 100; o.append(f'<rect x="{x:.1f}" y="{by}" width="{w - 4:.1f}" height="70" fill="{c}" rx="{k["radius"]}"/>')
        o.append(T(x + 2, by + 116, 34 if pct > 20 else 26, f"{pct:g}%", nf, 700, k["ink"])); o.append(T(x + 2, by + 150, 20 if pct > 20 else 16, nm, bf, 500, k["ink"])); x += w
    o.append(T(60, by + 250, 24, "The whole market was worth about £2.54 trillion.", bf, 400, k["muted"]))
    save("W", W, H, o + foot(k, W, H))
# ---------------- X: 500-seat hemicycle (one seat = 0.2%) ----------------
def X(k):
    W, H = 1080, 920; M = 54; o, y = frame(k, W, H, ["If the UK stock market", "had 500 seats"], "One seat = 0.2% of UK quoted shares, end of 2024", M=M, tscale=0.8)
    cx, cy = W / 2, H - 250; Rmax, Rmin, rows = 420, 190, 11; rs = np.linspace(Rmin, Rmax, rows)
    cnt = np.round(500 * rs / rs.sum()).astype(int); cnt[-1] += 500 - cnt.sum()
    seats = []
    for r, n in zip(rs, cnt):
        for j in range(n): a = math.pi * (j / (n - 1)) if n > 1 else math.pi / 2; seats.append((math.pi - a, r))
    seats.sort(key=lambda s: -s[0]); n = [294, 148, 58]; assert sum(n) == 500 == len(seats)
    seq = sum(([c] * m for c, m in zip(cols(k), n)), []); rad = (Rmax - Rmin) / (rows - 1) * 0.42
    for (a, r), c in zip(seats, seq): o.append(f'<circle cx="{cx + r * math.cos(a):.1f}" cy="{cy - r * math.sin(a):.1f}" r="{rad:.1f}" fill="{c}"/>')
    CHECK.append(("X seats", n, [p[1] * 5 for p in P]))
    xs = [M, cx - 120, W - M - 230]
    for x, (nm, pct, v), c in zip(xs, P, cols(k)):
        o.append(f'<rect x="{x}" y="{cy + 34}" width="18" height="18" fill="{c}"/>'); o.append(T(x + 26, cy + 52, 30, f"{pct:g}%", k["fonts"]["num"][0], 700, k["ink"]))
        o.append(T(x + 26, cy + 78, 18, nm, k["fonts"]["body"][0], 500, k["ink"]))
    save("X", W, H, o + foot(k, W, H, M=M, logo_h=40))
# ---------------- Y: pie from 12 o'clock, direct labels ----------------
def Y(k):
    W, H = 1080, 1350; o, y = frame(k, W, H, ["Six in ten pounds of UK", "shares belong abroad"], "Share of UK quoted shares by owner, end of 2024")
    cx, cy, R1 = W / 2, y + 470, 330; a = 0
    for (nm, pct, v), c in zip(P, cols(k)):
        b = a + 2 * math.pi * pct / 100; o.append(arc(cx, cy, 0.01, R1, a, b - 0.01, c)); am = (a + b) / 2
        tc = on(c, k); rr = R1 * (0.55 if pct > 20 else 1.18); lx, ly = cx + rr * math.sin(am), cy - rr * math.cos(am)
        if pct < 20: tc = k["ink"]
        o.append(T(lx, ly, 56 if pct > 20 else 44, f"{pct:g}%", k["fonts"]["num"][0], 700, tc, "middle")); o.append(T(lx, ly + 34, 24, nm, k["fonts"]["body"][0], 500, tc, "middle")); a = b
    o.append(T(60, cy + R1 + 110, 24, "Six in ten = 58.8%, held by investors based outside the UK.", k["fonts"]["body"][0], 400, k["muted"]))
    CHECK.append(("Y pie angles deg", [round(p[1] * 3.6, 2) for p in P], [p[1] for p in P]))
    save("Y", W, H, o + foot(k, W, H))
# ---------------- Z: nested split bars on one scale ----------------
def Z(k):
    W, H = 1080, 1080; o, y = frame(k, W, H, ["UK owners hold just 41%", "of their own stock market"], "Share of UK quoted shares, end of 2024 (both bars on one scale)")
    x0, w0 = 60, W - 120; nf = k["fonts"]["num"][0]; bf = k["fonts"]["body"][0]; by = y + 120
    wa = w0 * 0.588; o.append(f'<rect x="{x0}" y="{by}" width="{wa - 4:.1f}" height="110" fill="{k["main"]}"/>'); o.append(f'<rect x="{x0 + wa}" y="{by}" width="{w0 - wa:.1f}" height="110" fill="{k["rest"]}"/>')
    o.append(T(x0 + 20, by + 70, 46, "58.8%", nf, 700, on(k["main"], k))); o.append(T(x0, by - 18, 24, "Overseas investors", bf, 500, k["ink"]))
    o.append(T(x0 + wa + 20, by + 70, 46, "41.2%", nf, 700, on(k["rest"], k))); o.append(T(x0 + wa, by - 18, 24, "UK owners", bf, 500, k["ink"]))
    b2 = by + 300; wi = w0 * 0.296
    for xx in (x0 + wa, x0 + w0): o.append(f'<line x1="{xx:.1f}" y1="{by + 112}" x2="{xx:.1f}" y2="{b2 - 4}" stroke="{k["muted"]}" stroke-width="2" stroke-dasharray="4 6"/>')
    o.append(f'<rect x="{x0 + wa:.1f}" y="{b2}" width="{wi - 4:.1f}" height="110" fill="{k["second"]}"/>'); o.append(f'<rect x="{x0 + wa + wi:.1f}" y="{b2}" width="{w0 - wa - wi:.1f}" height="110" fill="{k["third"]}"/>')
    o.append(T(x0 + wa + 14, b2 + 66, 34, "29.6%", nf, 700, on(k["second"], k))); o.append(T(x0 + wa + wi + 8, b2 + 66, 28, "11.6%", nf, 700, on(k["third"], k)))
    o.append(T(x0 + wa, b2 + 150, 22, "UK institutions", bf, 500, k["ink"])); o.append(T(x0 + wa, b2 + 178, 18, "funds, banks, pensions, insurers", bf, 400, k["muted"]))
    o.append(T(x0 + w0, b2 + 150, 22, "UK individuals", bf, 500, k["ink"], "end")); o.append(T(x0 + w0, b2 + 178, 18, "£295bn", bf, 400, k["muted"], "end"))
    o.append(T(x0, b2 + 60, 26, "Of which:", bf, 500, k["muted"]))
    CHECK.append(("Z 29.6 + 11.6", round(29.6 + 11.6, 1), 41.2))
    save("Z", W, H, o + foot(k, W, H))

# ---------------- map helpers (J-M) ----------------
PATH = open("/mnt/user-data/outputs/mapfill-who-owns-uk-shares.path").read(); MW, MH = 620, 1010
mask = np.asarray(Image.open("/mnt/user-data/outputs/mapfill-who-owns-uk-shares-mask.png").convert("RGBA"))[..., 3].astype(float) / 255
def cuts(axis):
    s = mask.sum(1 - axis); cum = np.cumsum(s) / s.sum(); idx = np.where(s > 0)[0]; c = [idx.min() / 2]; acc = 0
    for p in P[:-1]: acc += p[1] / 100; c.append(np.searchsorted(cum, acc) / 2)
    c.append((idx.max() + 1) / 2); return c
def mapbands(k, x, y, s, axis=0, cid="m"):
    c = cuts(axis); o = [f'<defs><clipPath id="{cid}"><path d="{PATH}" transform="translate({x},{y}) scale({s})"/></clipPath></defs><g clip-path="url(#{cid})">']
    for (a, b), col in zip(zip(c[:-1], c[1:]), cols(k)):
        if axis == 0: o.append(f'<rect x="{x}" y="{y + a * s:.2f}" width="{MW * s}" height="{(b - a) * s + 0.6:.2f}" fill="{col}"/>')
        else: o.append(f'<rect x="{x + a * s:.2f}" y="{y}" width="{(b - a) * s + 0.6:.2f}" height="{MH * s}" fill="{col}"/>')
    for v in c[1:-1]:
        o.append(f'<line x1="{x}" y1="{y + v * s:.2f}" x2="{x + MW * s}" y2="{y + v * s:.2f}" stroke="{k["bg"]}" stroke-width="3"/>' if axis == 0 else
                 f'<line x1="{x + v * s:.2f}" y1="{y}" x2="{x + v * s:.2f}" y2="{y + MH * s}" stroke="{k["bg"]}" stroke-width="3"/>')
    o.append("</g>"); s_ = mask.sum(1 - axis); cum = np.cumsum(s_) / s_.sum()
    CHECK.append((f"map bands axis {axis} cumulative area %", [round(float(cum[min(int(v * 2), len(cum) - 1)]) * 100, 1) for v in c[1:-1]], [58.8, 88.4]))
    return o, c
def mid_right(yv):
    r = mask[int(min(max(yv * 2, 0), mask.shape[0] - 1))]; xs = np.where(r > 0.5)[0]; return xs.max() / 2 if len(xs) else MW / 2

def J(k):  # vertical bands, labels under
    W, H = 1080, 1350; o, y = frame(k, W, H, ["Who owns the UK’s", "stock market?"], "Share of UK quoted shares by owner, end of 2024 · each band = its share of the map’s area")
    s = 0.74; x = (W - MW * s) / 2 - 20; mo, c = mapbands(k, x, y + 10, s, axis=1, cid="mj"); o += mo
    ly = y + 10 + MH * s + 90; lx = [70, 440, 780]
    for (a, b), (nm, pct, v), col, X0 in zip(zip(c[:-1], c[1:]), P, cols(k), lx):
        mx = x + (a + b) / 2 * s; o.append(f'<polyline points="{mx:.1f},{ly - 92} {X0 + 10},{ly - 52}" fill="none" stroke="{k["ink"]}" stroke-width="1.5"/>')
        o += label(k, X0, ly, pct, nm, v, big=44, col=col if lum(col) < 0.6 else k["ink"])
    o.append(T(60, ly + 110, 18, "Bands run west to east here; they show shares, not where owners live.", k["fonts"]["body"][0], 400, k["muted"]))
    save("J", W, H, o + foot(k, W, H))

def K_(k):  # dot map
    W, H = 1080, 1350; o, y = frame(k, W, H, ["Who owns the UK’s", "stock market?"], "Share of UK quoted shares by owner, end of 2024 · dots split by share")
    s = 0.95; x = 80; yy = y + 10; step = 12
    pts = [(gx, gy) for gy in np.arange(step / 2, MH, step) for gx in np.arange(step / 2, MW, step) if mask[int(gy * 2), int(gx * 2)] > 0.5]
    N = len(pts); fl = [math.floor(N * p[1] / 100) for p in P]; rem = sorted(range(3), key=lambda i: -(N * P[i][1] / 100 - fl[i]))
    for i in rem[:N - sum(fl)]: fl[i] += 1
    seq = sum(([c] * m for c, m in zip(cols(k), fl)), [])
    for (gx, gy), c in zip(pts, seq): o.append(f'<circle cx="{x + gx * s:.1f}" cy="{yy + gy * s:.1f}" r="{step * s * 0.40:.1f}" fill="{c}"/>')
    CHECK.append((f"K dots per band pct (N={N})", [round(100 * f / N, 2) for f in fl], [p[1] for p in P]))
    starts = np.cumsum([0] + fl); LX = 740
    for i, ((nm, pct, v), col) in enumerate(zip(P, cols(k))):
        a, b = pts[starts[i]][1], pts[starts[i + 1] - 1][1]; my = (a + b) / 2; ty = yy + my * s
        ly = [yy + 380, yy + 760, yy + 900][i]; ex = x + mid_right(my) * s + 10
        o.append(f'<polyline points="{ex:.1f},{ty:.1f} {LX - 60},{ty:.1f} {LX - 14},{ly - 12}" fill="none" stroke="{k["ink"]}" stroke-width="1.4"/>')
        o += label(k, LX, ly, pct, nm, v, big=46)
    o.append(T(60, H - 110, 18, f"{N} dots: {fl[0]} overseas, {fl[1]} UK institutions, {fl[2]} UK individuals", k["fonts"]["body"][0], 400, k["muted"]))
    save("K", W, H, o + foot(k, W, H))

def L(k):  # smaller map + ledger
    W, H = 1080, 1350; o, y = frame(k, W, H, ["Who owns the UK’s", "stock market?"], "Share of UK quoted shares by owner, end of 2024")
    s = 0.78; x = 50; mo, c = mapbands(k, x, y + 30, s, axis=0, cid="ml"); o += mo
    nf = k["fonts"]["num"][0]; bf = k["fonts"]["body"][0]; LX = 600; ry = y + 140
    o.append(T(LX, ry - 60, 20, "OWNER", bf, 500, k["muted"]).replace("OWNER", "Owner")); o.append(T(W - 60, ry - 60, 20, "Share", bf, 500, k["muted"], "end"))
    for i, ((nm, pct, v), col) in enumerate(zip(P, cols(k))):
        yy = ry + i * 250; o.append(f'<line x1="{LX}" y1="{yy - 40}" x2="{W - 60}" y2="{yy - 40}" stroke="{k["grid"]}" stroke-width="2"/>')
        o.append(f'<rect x="{LX}" y="{yy - 14}" width="26" height="26" fill="{col}"/>'); o.append(T(LX + 40, yy + 8, 28, nm, bf, 500, k["ink"]))
        o.append(T(LX, yy + 110, 88, f"{pct:g}%", nf, 700, k["ink"])); o.append(T(LX + 2, yy + 150, 22, v, bf, 400, k["muted"]))
    o.append(T(LX, ry + 3 * 250 - 20, 22, "Total market: about £2.54 trillion", bf, 500, k["ink"]))
    save("L", W, H, o + foot(k, W, H))

def M_(k):  # map + matching 100% column joined by dotted lines
    W, H = 1080, 1350; o, y = frame(k, W, H, ["Who owns the UK’s", "stock market?"], "Share of UK quoted shares by owner, end of 2024")
    s = 0.92; x = 40; top = y + 20; mo, c = mapbands(k, x, top, s, axis=0, cid="mm"); o += mo
    bx, bw = 690, 70; y0, y1 = top + c[0] * s, top + c[-1] * s; hh = y1 - y0; yy = y0
    for i, ((nm, pct, v), col) in enumerate(zip(P, cols(k))):
        h = hh * pct / 100; o.append(f'<rect x="{bx}" y="{yy:.1f}" width="{bw}" height="{h - 3:.1f}" fill="{col}"/>')
        o += label(k, bx + bw + 20, yy + min(h / 2, 60) + 10, pct, nm, None, big=40 if pct > 20 else 34); yy += h
    for v in c[1:-1]:
        o.append(f'<line x1="{x + mid_right(v) * s + 6:.1f}" y1="{top + v * s:.1f}" x2="{bx - 6}" y2="{top + v * s:.1f}" stroke="{k["muted"]}" stroke-width="1.6" stroke-dasharray="3 6"/>')
    CHECK.append(("M column heights %", [p[1] for p in P], "same scale as map bands"))
    o.append(T(60, H - 110, 18, "Map bands and the column split the same 100%; bands show shares, not where owners live.", k["fonts"]["body"][0], 400, k["muted"]))
    save("M", W, H, o + foot(k, W, H))

FUN = {"R": R, "S": S, "T": T_, "U": U, "V": V, "W": W_, "X": X, "Y": Y, "Z": Z, "J": J, "K": K_, "L": L, "M": M_}
for let, kid in zip("RSTUVWXYZJKLM", ORDER):
    FUN[let](KITS[kid])
json.dump([[str(a) for a in c] for c in CHECK], open(f"{OUT}/checks.json", "w"), indent=0)
for c in CHECK: print("CHECK", *c)
