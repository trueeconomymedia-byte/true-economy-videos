import sys, json, math, subprocess, os
sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, "/tmp")
import te_logo, te_footer
from PIL import ImageFont
P = json.load(open("/tmp/post.json")); A = P["twh"]["2015"]; B = P["twh"]["2025"]
ORDER = sorted(B, key=lambda n: -B[n]); NM = {"United States": "US"}
nm = lambda n: NM.get(n, n)
KITS = [json.loads(l) for l in open("/tmp/dr/kits.jsonl")]
SRC = "Source: Our World in Data (Ember, Energy Institute) · terawatt-hours"
FF = {}
def fontfile(fam, wt):
    key = (fam, wt)
    if key not in FF:
        out = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400:80,500:100,600:180,700:200,800:205}.get(wt,80) }"], capture_output=True, text=True).stdout
        FF[key] = out
    return FF[key]
def tw(t, fam, wt, size):
    try: return ImageFont.truetype(fontfile(fam, wt), 100).getlength(t) * size / 100
    except Exception: return len(t) * size * 0.55
def esc(t): return t.replace("&", "&amp;")
class D:
    def __init__(s, k, W, H):
        s.k, s.W, s.H, s.o = k, W, H, []
        s.o.append(f'<rect width="{W}" height="{H}" fill="{k["bg"]}"/>')
    def t(s, x, y, txt, size, role="body", fill=None, anchor="start", wt=None, italic=False):
        fam, w0 = s.k["fonts"][role]; w = wt or w0
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{w}" font-size="{size:.1f}" fill="{fill or s.k["ink"]}" text-anchor="{anchor}"{" font-style=\"italic\"" if italic else ""}>{esc(txt)}</text>')
    def r(s, x, y, w, h, fill, rx=0): s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{fill}" rx="{rx}"/>')
    def line(s, x1, y1, x2, y2, col, w=2, dash=None): s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>')
    def c(s, x, y, r, fill, stroke=None, sw=2): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"{f" stroke=\"{stroke}\" stroke-width=\"{sw}\"" if stroke else ""}/>')
    def raw(s, x): s.o.append(x)
    def fit(s, txt, size, role, maxw):
        fam, w = s.k["fonts"][role]
        while tw(txt, fam, w, size) * (1.0 + 0.0004 * max(w - 400, 0)) > maxw * 0.97 and size > 10: size -= 1
        return size
    def header(s, title, sub, M=56):
        k = s.k; y = M
        if k.get("header") == "redrule": s.r(0, 0, s.W, 8, k["accent"]); s.r(M, 8, 60, 14, k["accent"]); y += 14
        if k.get("header") == "shortbar": s.r(M, y - 10, 70, 8, k["ink"]); y += 10
        if k.get("header") == "kicker": s.t(M, y + 14, "Solar power", 22, "body", k["accent"], wt=700); y += 30
        size = s.fit(title, k.get("title_size", 60) * 0.9, "title", s.W - 2 * M)
        s.t(M, y + size * 0.85, title, size, "title"); y += size * 1.15
        s.t(M, y + 22, sub, 24, "body", k["muted"]); return y + 52
    def foot(s, style, M=56):
        k = s.k; dark = False
        if style == "full":
            v = te_footer.pick("wave"); svg, top = te_footer.footer(v, M, s.W - M, s.H - M + 10, SRC, h=40, size=16, ink=k["ink"], muted=k["muted"], font=k["fonts"]["body"][0], bleed_right=s.W)
            s.raw(svg); return top - 16
        y = s.H - M
        s.r(M, y - 52, s.W - 2 * M, 2.4, k["ink"])
        s.t(M, y - 14, SRC, s.fit(SRC, 16, "body", s.W - 2 * M - 160), "body", k["muted"])
        if style == "words": s.raw(te_logo.logo(s.W - M, y - 44, 46, mark=False))
        return y - 70
    def save(s, path):
        open(path + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}">' + "".join(s.o) + "</svg>")
        subprocess.run(["rsvg-convert", path + ".svg", "-o", path + ".png"], check=True)
def colour(k, n): return k["main"] if n == "China" else k["second"] if n == "United States" else k["rest"]
def onfill(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5)); return "#FFFFFF" if (0.299 * r + 0.587 * g + 0.114 * b) < 150 else "#141414"
def fmt(v): return f"{v:.1f}" if v < 10 else f"{v:,.0f}"

# ---------- chart forms ----------
def hbars_pair(d, x0, y0, x1, y1, ghost=True):
    k = d.k; n = len(ORDER); rowh = (y1 - y0) / n; lw = 150; vx = x1 - 70; mx = 1200; sc = (vx - 20 - (x0 + lw)) / mx
    for i, c in enumerate(ORDER):
        y = y0 + i * rowh; bh = min(k.get("bar_h", 28), rowh * 0.42)
        d.t(x0 + lw - 14, y + rowh * 0.5 + 8, nm(c), 22, "body", anchor="end")
        d.r(x0 + lw, y + rowh * 0.5 - bh, B[c] * sc, bh, colour(k, c), k.get("radius", 0) and 2)
        d.r(x0 + lw, y + rowh * 0.5 + 3, max(A[c] * sc, 1.5), bh * 0.55, k["grid"] if c not in ("China", "United States") else colour(k, c) + "66")
        d.t(x0 + lw + B[c] * sc + 10, y + rowh * 0.5 - bh * 0.25, fmt(B[c]), 20, "num")
        d.t(x0 + lw + max(A[c] * sc, 2) + 8, y + rowh * 0.5 + 3 + bh * 0.5, fmt(A[c]) + (" in 2015" if i == 0 else ""), 15, "body", k["muted"])
def dumbbell(d, x0, y0, x1, y1):
    k = d.k; n = len(ORDER); rowh = (y1 - y0 - 40) / n; lw = 150; mx = 1200; ax0 = x0 + lw; ax1 = x1 - 80; sc = (ax1 - ax0) / mx
    for v in (0, 400, 800, 1200):
        X = ax0 + v * sc; d.line(X, y0 + 30, X, y1 - 10, k["grid"], 1.5, "3 5"); d.t(X, y0 + 18, f"{v:,}", 16, "body", k["muted"], "middle")
    for i, c in enumerate(ORDER):
        y = y0 + 40 + i * rowh + rowh / 2; col = colour(k, c) if c in ("China", "United States") else k["third"]
        d.t(ax0 - 16, y + 7, nm(c), 21, "body", anchor="end")
        d.line(ax0 + A[c] * sc, y, ax0 + B[c] * sc, y, col, 5)
        d.c(ax0 + A[c] * sc, y, 7, k["bg"], col, 3); d.c(ax0 + B[c] * sc, y, 9, col)
        d.t(ax0 + B[c] * sc + 16, y + 7, fmt(B[c]), 19, "num")
    d.c(ax0 + 6, y1 + 18, 7, k["bg"], k["ink"], 3); d.t(ax0 + 20, y1 + 24, "2015", 17, "body", k["muted"])
    d.c(ax0 + 100, y1 + 18, 9, k["ink"]); d.t(ax0 + 116, y1 + 24, "2025", 17, "body", k["muted"])
def slope(d, x0, y0, x1, y1):
    k = d.k; mx = 1200; lx, rx = x0 + 150, x1 - 230; sc = (y1 - y0 - 40) / mx; Y = lambda v: y1 - v * sc
    d.t(lx, y0 + 10, "2015", 24, "num", anchor="middle"); d.t(rx - 8, y0 + 10, "2025", 24, "num", anchor="end")
    d.line(lx, y0 + 30, lx, y1, k["grid"], 2); d.line(rx, y0 + 30, rx, y1, k["grid"], 2)
    for c in reversed(ORDER):
        col = colour(k, c); w = 5 if c in ("China", "United States") else 2.5
        d.line(lx, Y(A[c]), rx, Y(B[c]), col, w); d.c(lx, Y(A[c]), 5, col); d.c(rx, Y(B[c]), 6, col)
    ys = []; last = -1e9
    for c in ORDER[::-1]:
        pass
    pos = {c: Y(B[c]) for c in ORDER}; srt = sorted(ORDER, key=lambda c: pos[c]); adj = {}; prev = -1e9
    for c in srt: adj[c] = max(pos[c], prev + 22, y0 + 44); prev = adj[c]
    over = adj[srt[-1]] - (y1 + 6)
    if over > 0:
        for c in srt: adj[c] -= over
        prev = 1e9
        for c in reversed(srt): adj[c] = min(adj[c], prev - 22); prev = adj[c]
    for c in ORDER:
        d.line(rx + 8, pos[c], rx + 22, adj[c], k["muted"], 1)
        d.t(rx + 28, adj[c] + 7, f"{nm(c)} {fmt(B[c])}", 19, "num" if c in ("China", "United States") else "body")
    d.t(lx - 14, Y(39) + 7, "China, US, Germany", 17, "body", anchor="end"); d.t(lx - 14, Y(39) + 27, "all about 38-39", 17, "body", k["muted"], anchor="end")
def columns(d, x0, y0, x1, y1):
    k = d.k; n = len(ORDER); gw = (x1 - x0) / n; mx = 1200; sc = (y1 - y0 - 90) / mx; base = y1 - 50
    d.line(x0, base, x1, base, k["ink"], 2.5)
    for i, c in enumerate(ORDER):
        gx = x0 + i * gw; bw = gw * 0.34; col = colour(k, c)
        d.r(gx + gw * 0.12, base - max(A[c] * sc, 1.5), bw, max(A[c] * sc, 1.5), k["grid"] if col == k["rest"] else col + "77")
        d.r(gx + gw * 0.12 + bw + 4, base - B[c] * sc, bw, B[c] * sc, col)
        d.t(gx + gw * 0.12 + bw * 1.5 + 4, base - B[c] * sc - 8, fmt(B[c]), 17, "num", anchor="middle")
        d.t(gx + gw / 2, base + 26, nm(c).replace("South Korea", "S. Korea"), 16, "body", anchor="middle")
    d.r(x0, y0, 18, 18, k["grid"]); d.t(x0 + 26, y0 + 15, "2015", 17, "body", k["muted"]); d.r(x0 + 100, y0, 18, 18, k["rest"]); d.t(x0 + 126, y0 + 15, "2025 (China and US in colour)", 17, "body", k["muted"])
def squarify(vals, x, y, w, h):
    out = []; vals = list(vals); tot = sum(v for _, v in vals)
    def worst(row, side, scale):
        s = sum(v for _, v in row) * scale; return max(max(side * side * v * scale / s / s, s * s / (side * side * v * scale)) for _, v in row)
    scale = w * h / tot
    while vals:
        side = min(w, h); row = [vals.pop(0)]
        while vals and worst(row + [vals[0]], side, scale) <= worst(row, side, scale): row.append(vals.pop(0))
        s = sum(v for _, v in row) * scale; t = s / side; o = 0
        for n, v in row:
            l = v * scale / t
            out.append((n, (x, y + o, t, l) if w >= h else (x + o, y, l, t))); o += l
        if w >= h: x += t; w -= t
        else: y += t; h -= t
    return out
def treemap(d, x0, y0, x1, y1):
    k = d.k; cols = [k["main"], k["second"], k["third"]] + [k["rest"]] * 7
    for (c, (x, y, w, h)), i in zip(squarify([(c, B[c]) for c in ORDER], x0, y0, x1 - x0, y1 - y0), range(10)):
        col = colour(k, c) if c in ("China", "United States") else (k["third"] if c == "India" else k["rest"])
        d.r(x + 2, y + 2, w - 4, h - 4, col, k.get("radius", 0) // 2); ink = onfill(col)
        if w > 70 and h > 50:
            s = 34 if w > 300 else 18
            d.t(x + 14, y + s + 10, nm(c), s, "num", ink); d.t(x + 14, y + 2 * s + 18, fmt(B[c]), s * 0.9, "body", ink)
            if w > 200 and h > 160: d.t(x + 14, y + 3 * s + 26, f"2015: {fmt(A[c])}", s * 0.6, "body", ink)
        else:
            d.t(x + w / 2, y + h / 2 + 5, nm(c)[:2].upper() if len(nm(c)) > 2 else nm(c), 13, "num", ink, "middle")
def circles(d, x0, y0, x1, y1):
    k = d.k; mx = B["China"]; R = min((x1 - x0) * 0.20, (y1 - y0) * 0.26); rf = lambda v: R * math.sqrt(v / mx)
    def one(c, px, py, col, big=False):
        d.c(px, py, rf(B[c]), col); d.c(px, py + rf(B[c]) - rf(A[c]), max(rf(A[c]), 1.2), k["bg"])
        if big:
            ink = onfill(col); d.t(px, py - 8, nm(c), 30, "num", ink, "middle"); d.t(px, py + 28, fmt(B[c]), 28, "body", ink, "middle")
        else:
            d.t(px, py + rf(B[c]) + 22, nm(c), 15, "num", anchor="middle"); d.t(px, py + rf(B[c]) + 40, fmt(B[c]), 15, "body", anchor="middle")
    cy = y0 + R + 10
    one("China", x0 + R + 10, cy, k["main"], True)
    one("United States", x0 + 2 * R + 60 + rf(B["United States"]), y0 + rf(B["United States"]) + 30, k["second"], True)
    rest = ORDER[2:]; widths = [2 * rf(B[c]) for c in rest]; gap = ((x1 - x0) - sum(widths)) / (len(rest) - 1)
    x = x0; by = y0 + 2 * R + 90 + rf(B["India"])
    for c, w in zip(rest, widths):
        one(c, x + w / 2, by + rf(B["India"]) - rf(B[c]), k["third"]); x += w + gap
    d.t(x0, by + rf(B["India"]) + 80, "Circle area = solar power made in 2025; the small light circle inside = 2015", 16, "body", k["muted"])
def waffle(d, x0, y0, x1, y1):
    k = d.k; unit = 10; cols = 25
    n15 = {c: round(A[c] / unit) for c in ORDER}; n25 = {c: round(B[c] / unit) for c in ORDER}
    sz = min((x1 - x0) / cols, 34); g = 3
    def grid(ny0, counts, label):
        i = 0
        d.t(x0, ny0 - 12, label, 22, "num")
        for c in ORDER:
            for _ in range(counts[c]):
                r_, q = divmod(i, cols); d.r(x0 + q * sz, ny0 + r_ * sz, sz - g, sz - g, colour(k, c) if c in ("China", "United States") else k["rest"], 2); i += 1
        return ny0 + (i // cols + 1) * sz
    yb = grid(y0 + 30, n15, f"2015: {sum(A.values()):,.0f} TWh"); grid(yb + 60, n25, f"2025: {sum(B.values()):,.0f} TWh")
    lx = x1 - 300
    for j, (lab, col) in enumerate((("China", k["main"]), ("US", k["second"]), ("Other eight", k["rest"]))):
        d.r(lx, y0 + 8 + j * 30, 20, 20, col); d.t(lx + 30, y0 + 25 + j * 30, lab, 19, "body")
    d.t(x0, y1, "Each square = 10 terawatt-hours (rounded) · top 10 producers of 2025", 16, "body", k["muted"])
def sharebars(d, x0, y0, x1, y1):
    k = d.k; t15, t25 = sum(A.values()), sum(B.values()); bh = 90
    for j, (yr, V, T) in enumerate((("2015", A, t15), ("2025", B, t25))):
        y = y0 + 60 + j * (bh + 120); x = x0
        d.t(x0, y - 14, f"{yr} · {T:,.0f} TWh across the ten", 22, "num")
        others = T - V["China"] - V["United States"]
        for lab, v, col in (("China", V["China"], k["main"]), ("US", V["United States"], k["second"]), ("Other eight", others, k["rest"])):
            w = (x1 - x0) * v / T; d.r(x, y, w - 3, bh, col); ink = onfill(col)
            if w > 110: d.t(x + 12, y + 38, lab, 22, "num", ink); d.t(x + 12, y + 70, f"{100*v/T:.0f}%", 24, "body", ink)
            x += w
    d.t(x0, y1, "Share of the solar power made by today's top 10 producers", 17, "body", k["muted"])
def bignum(d, x0, y0, x1, y1):
    k = d.k; d.t(x0, y0 + 150, "3x", 170, "title", k["main"]); d.t(x0 + 260, y0 + 90, "China made 1,175 TWh of solar power", 26, "num")
    d.t(x0 + 260, y0 + 126, "in 2025, three times the US's 389.", 26, "body"); d.t(x0 + 260, y0 + 162, "In 2015 both made about 39.", 22, "body", k["muted"])
    hbars_pair(d, x0, y0 + 230, x1, y1)
def table(d, x0, y0, x1, y1):
    k = d.k; n = len(ORDER); rowh = (y1 - y0 - 50) / n; c1, c2, c3 = x0 + 40, x0 + 300, x0 + 440
    d.t(c1, y0 + 20, "Country", 18, "body", k["muted"]); d.t(c2, y0 + 20, "2015", 18, "body", k["muted"], "end"); d.t(c3 - 10, y0 + 20, "2025", 18, "body", k["muted"], "end")
    d.t(x1, y0 + 20, "Growth", 18, "body", k["muted"], "end")
    sc = (x1 - 110 - c3) / 1200
    for i, c in enumerate(ORDER):
        y = y0 + 50 + i * rowh; d.line(x0, y, x1, y, k["grid"], 1.5)
        d.t(x0, y + rowh * 0.62, str(i + 1), 18, "body", k["muted"]); d.t(c1, y + rowh * 0.62, nm(c), 22, "num")
        d.t(c2, y + rowh * 0.62, fmt(A[c]), 20, "body", anchor="end")
        d.r(c3, y + rowh * 0.3, B[c] * sc, rowh * 0.4, colour(k, c) if c in ("China", "United States") else k["third"])
        d.t(c3 + B[c] * sc + 8, y + rowh * 0.62, fmt(B[c]), 18, "num")
        g = B[c] / A[c]; d.t(x1, y + rowh * 0.62, (f"x{g:,.0f}" if g < 100 else "from 0.1"), 20, "body", anchor="end")
def ribbon(d, x0, y0, x1, y1):
    k = d.k; o0 = sorted(A, key=lambda n: -A[n]); o1 = ORDER; mx = sum(B.values()); sc = (y1 - y0 - 9 * 4) / mx
    G1 = {}; y = y0
    for c in o1: G1[c] = (y, y + B[c] * sc); y += B[c] * sc + 4
    h0 = {c: A[c] * sc for c in A}; G0 = {}; y = y1 - sum(max(h0[c], 0) + max(4, 24 - h0[c]) for c in o0)
    for c in o0: G0[c] = (y, y + h0[c]); y += h0[c] + max(4, 24 - h0[c])
    L, R = x0 + 150, x1 - 160
    for c in reversed(o1) if False else ["China"] + [c for c in o1 if c != "China"]:
        a0, a1 = G0[c]; b0, b1 = G1[c]; m = (L + R) / 2; col = colour(k, c)
        d.raw(f'<path d="M{L},{a0} C{m},{a0} {m},{b0} {R},{b0} L{R},{b1} C{m},{b1} {m},{a1} {L},{max(a1,a0+0.8)} Z" fill="{col}" fill-opacity="0.55"/>')
    for c in o1:
        col = colour(k, c); d.r(L - 10, G0[c][0], 10, max(h0[c], 1), col); d.r(R, G1[c][0], 10, G1[c][1] - G1[c][0], col)
        d.t(L - 18, (G0[c][0] + G0[c][1]) / 2 + 6, f"{nm(c)} {fmt(A[c])}", 16, "body", anchor="end")
        d.t(R + 18, (G1[c][0] + G1[c][1]) / 2 + 7, f"{nm(c)} {fmt(B[c])}", 18 if c in ("China", "United States") else 16, "num" if c in ("China", "United States") else "body")
    d.t(L - 10, G0[o0[0]][0] - 14, "2015", 24, "num"); d.t(R + 10, y0 - 12, "2025", 24, "num", anchor="end")
def stackcols(d, x0, y0, x1, y1):
    k = d.k; sc = (y1 - y0 - 40) / sum(B.values()); base = y1; cw = 220
    for j, (yr, V) in enumerate((("2015", A), ("2025", B))):
        x = x0 + 120 + j * 420; y = base
        d.t(x + cw / 2, base + 30, yr, 24, "num", anchor="middle")
        for c in ORDER:
            h = V[c] * sc; col = colour(k, c) if c in ("China", "United States") else k["rest"]; y -= h
            d.r(x, y, cw, max(h - (1 if h > 3 else 0), 0.5), col)
            if j == 1 and h > 22: d.t(x + cw + 12, y + h / 2 + 6, f"{nm(c)} {fmt(V[c])}", 17, "body")
        d.t(x + cw / 2, y - 12, f"{sum(V.values()):,.0f}", 22, "num", anchor="middle")
    small = [c for c in ORDER if B[c] * sc <= 22]
    d.t(x0 + 540 + cw + 12, base - 6, ", ".join(f"{nm(c)} {fmt(B[c])}" for c in small), 14, "body", k["muted"])
    d.t(x0 + 120 + cw + 16, base - 40, "2015: China 39, US 39,", 16, "body", k["muted"]); d.t(x0 + 120 + cw + 16, base - 20, "Germany 38, Japan 35 ...", 16, "body", k["muted"])

DRAFTS = [  # letter, kit index, size, form, title, logo style
 ("R", 0, (1080, 1080), treemap, "China makes over half the top ten's solar power", "full"),
 ("S", 1, (1080, 1080), circles, "China's solar power grew 30 times in ten years", "words"),
 ("T", 2, (1080, 864), waffle, "Ten countries, almost 11 times the solar power", "none"),
 ("U", 3, (1080, 864), sharebars, "China's share of top-10 solar jumped to 52%", "full"),
 ("V", 4, (1080, 1350), bignum, "China now makes three times the US's solar power", "words"),
 ("W", 5, (1080, 810), columns, "Solar power by country, 2015 and 2025", "none"),
 ("X", 6, (1080, 1200), dumbbell, "From level to three times bigger", "full"),
 ("Y", 7, (1080, 1350), slope, "China and the US started level in 2015", "words"),
 ("Z", 8, (1080, 1200), table, "The top ten in solar power, then and now", "none"),
 ("J", 9, (1080, 1350), ribbon, "Which country makes the most solar power?", "full"),
 ("K", 10, (1080, 1350), stackcols, "The top ten's solar power, stacked by country", "words"),
 ("L", 11, (1080, 1350), hbars_pair, "Solar power, 2015 vs 2025: China pulls away", "none"),
 ("M", 12, (1080, 1350), dumbbell, "China added the most solar power by far", "full"),
]
SUB = "Solar electricity, terawatt-hours a year · 10 biggest producers · 2015 vs 2025"
only = sys.argv[1:] 
for L, ki, (W, H), form, title, ls in DRAFTS:
    if only and L not in only: continue
    k = KITS[ki]; d = D(k, W, H); top = d.header(title, SUB); bot = d.foot(ls)
    form(d, 56, top + 20, W - 56, bot - 20); d.save(f"/tmp/dr/{L}")
    print(L, k["name"], W, H, form.__name__, ls)
