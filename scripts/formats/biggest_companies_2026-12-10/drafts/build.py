"""Draft builder for the 10 Dec 2026 Premier post (most valuable football clubs). One kit per draft, layout per idea."""
import sys, json, math, subprocess, os, html
sys.path.insert(0, "/tmp/tev/scripts")
import te_logo
from PIL import ImageFont
KITS = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
SUB = {"Young Serif": "DM Serif Display", "Spectral": "Newsreader", "IBM Plex Serif": "Domine"}
CLUBS = [("Real Madrid", 9.5, "ES"), ("Barcelona", 7.5, "ES"), ("Manchester United", 7.2, "EN"), ("Liverpool", 6.2, "EN"),
         ("Paris Saint-Germain", 5.8, "FR"), ("Bayern Munich", 5.7, "DE"), ("Manchester City", 5.5, "EN"),
         ("Arsenal", 5.4, "EN"), ("Chelsea", 4.2, "EN"), ("Tottenham Hotspur", 3.0, "EN")]
SRC = "Source: Forbes, The world's most valuable soccer teams 2026 (29 May 2026) · value = equity plus net debt"
_fc = {}
def ffile(fam, wt):
    key = (fam, wt)
    if key not in _fc:
        _fc[key] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={min(210, int(wt / 4.5))}"], capture_output=True, text=True).stdout
    return _fc[key]
def tw(t, fam, wt, size):
    f = ImageFont.truetype(ffile(fam, wt), 100)
    try: f.set_variation_by_axes([wt]) if "[" in ffile(fam, wt) and "wght" in ffile(fam, wt) and "opsz" not in ffile(fam, wt) else None
    except Exception: pass
    return f.getlength(t) * size / 100

class D:
    def __init__(s, kit, W, H):
        s.k = KITS[kit]; s.W, s.H = W, H; s.o = []
        f = s.k["fonts"]; s.tf = (SUB.get(f["title"][0], f["title"][0]), f["title"][1]); s.bf = (f["body"][0], f["body"][1]); s.nf = (f["num"][0], f["num"][1])
        s.o.append(f'<rect width="{W}" height="{H}" fill="{s.k["bg"]}"/>')
    def t(s, x, y, txt, size, fam, fill=None, anchor="start", italic=False):
        fill = fill or s.k["ink"]; st = ' font-style="italic"' if italic else ""
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam[0]}" font-weight="{fam[1]}" font-size="{size:.1f}" fill="{fill}" text-anchor="{anchor}"{st}>{html.escape(txt)}</text>')
    def r(s, x, y, w, h, fill, rad=None):
        rad = s.k.get("radius", 0) if rad is None else rad; rad = min(rad, h / 2, w / 2)
        s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{h:.1f}" rx="{rad:.1f}" fill="{fill}"/>')
    def circ(s, cx, cy, r, fill): s.o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"/>')
    def line(s, x1, y1, x2, y2, col, w=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{d}/>')
    def header(s, l1, l2=None, sub=None, M=64, size=None):
        k = s.k; size = size or k["title_size"] * s.W / 1080 * 0.82
        while max(tw(l, *s.tf, size) for l in [l1] + ([l2] if l2 else [])) > s.W - 2 * M: size -= 1
        y = M
        if k["header"] == "redrule":
            s.r(0, 0, s.W, 8, k["accent"], 0); s.r(M, 8, 70, 22, k["accent"], 0); y += 24
        elif k["header"] == "shortbar": s.r(M, y - 6, 64, 8, k["ink"], 0); y += 14
        elif k["header"] == "kicker":
            s.t(M, y + 14, "Football business", 24, s.bf, k["main"]); y += 34
        y += size * 0.8; s.t(M, y, l1, size, s.tf)
        if l2: y += size * 1.08; s.t(M, y, l2, size, s.tf)
        if sub: y += 44; s.t(M, y, sub, 23, s.bf, k["muted"], italic=False)
        return y + 30
    def key(s, x, y, size=22):
        for lab, col in (("English club", s.k["main"]), ("Other club", s.k["rest"])):
            s.r(x, y - size * 0.8, size, size, col, 2); s.t(x + size + 10, y, lab, size, s.bf, s.k["muted"]); x += size + 10 + tw(lab, *s.bf, size) + 40
    def footer(s, logo="full", M=64, h=40):
        k = s.k; bottom = s.H - M * 0.7; top = bottom - h; ry = top - 12
        s.r(M, ry, s.W - 2 * M, 2.2, k["ink"], 0)
        maxw = s.W - 2 * M - (te_logo.lockup_width(h) + 30 if logo != "none" else 0); sz = 15.5
        while tw(SRC, *s.bf, sz) > maxw and sz > 9: sz -= 0.5
        s.t(M, top + h * 0.72, SRC, sz, s.bf, k["muted"])
        if logo == "full": s.o.append(te_logo.lockup(s.W - M, top, h))
        elif logo == "words": s.o.append(te_logo.logo(s.W - M, top - 4, h * 1.15, mark=False))
        return ry
    def save(s, name):
        p = f"/tmp/drafts/{name}.svg"; open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}" width="{s.W}" height="{s.H}">' + "".join(s.o) + "</svg>")
        subprocess.run(["rsvg-convert", "-w", str(s.W), p, "-o", f"/tmp/drafts/{name}.png"], check=True)
def col(d, cc): return d.k["main"] if cc == "EN" else d.k["rest"]
def money(v): return f"${v:.1f}bn"

def hbars(d, y0, y1, M=64, labw=270, inside=False, bracket=False, thin=False):
    n = len(CLUBS); pitch = (y1 - y0) / n; bh = pitch * (0.36 if thin else 0.62); X = M + labw; Wmax = d.W - M - X - 100
    for i, (nm, v, cc) in enumerate(CLUBS):
        y = y0 + i * pitch + (pitch - bh) / 2; w = Wmax * v / 9.5
        fs = min(24, pitch * 0.42); lab = f"{i+1}. {nm}"
        while tw(lab, *d.bf, fs) > labw - 14: fs -= 0.5
        d.t(M, y + bh / 2 + fs * 0.35, lab, fs, d.bf); d.r(X, y, w, bh, col(d, cc))
        d.t(X + w + 10, y + bh / 2 + fs * 0.38, money(v), fs * 1.05, d.nf)
    if bracket:   # bracket listing the English rows
        xs = d.W - M - 8; ys = [y0 + i * pitch + pitch / 2 for i, c in enumerate(CLUBS) if c[2] == "EN"]
        d.line(xs, ys[0], xs, ys[-1], d.k["main"], 3)
        for yy in ys: d.line(xs - 14, yy, xs, yy, d.k["main"], 3)
    return pitch

def cols(d, x0, x1, y0, y1, fs=20):
    n = len(CLUBS); pitch = (x1 - x0) / n; bw = pitch * 0.62; H = y1 - y0 - 80
    for i, (nm, v, cc) in enumerate(CLUBS):
        h = H * v / 9.5; x = x0 + i * pitch + (pitch - bw) / 2; y = y1 - 70 - h
        d.r(x, y, bw, h, col(d, cc)); d.t(x + bw / 2, y - 10, money(v), fs, d.nf, anchor="middle")
        words = nm.replace("Paris Saint-Germain", "PSG").replace("Tottenham Hotspur", "Tottenham").replace("Manchester ", "Man ").split()
        for j, w_ in enumerate(words[:2]): d.t(x + bw / 2, y1 - 44 + j * (fs + 2), w_, fs * 0.86, d.bf, anchor="middle")
    d.line(x0, y1 - 70, x1, y1 - 70, d.k["ink"], 2)

def circles(d, x0, x1, y0, y1, ncol=5):
    rows = math.ceil(len(CLUBS) / ncol); cw = (x1 - x0) / ncol; rh = (y1 - y0) / rows; R = min(cw, rh - 70) / 2 * 0.95
    for i, (nm, v, cc) in enumerate(CLUBS):
        cx = x0 + (i % ncol + 0.5) * cw; cy = y0 + (i // ncol) * rh + R + 6; r = R * math.sqrt(v / 9.5)
        d.circ(cx, cy + (R - r), r, col(d, cc)); d.t(cx, cy + (R - r) + 8, money(v), max(15, min(24, r * 0.55)), d.nf, "#FFFFFF" if cc == "EN" else d.k["ink"], "middle")
        short = nm.replace("Paris Saint-Germain", "PSG").replace("Tottenham Hotspur", "Tottenham").replace("Manchester", "Man")
        d.t(cx, cy + R + 34, short, 20, d.bf, anchor="middle")

def squares(d, x0, x1, ybase, maxside):
    rs = sum(math.sqrt(v / 9.5) for _, v, _ in CLUBS); maxside = min(maxside, (x1 - x0 - 9 * 14) / rs)
    tot = maxside * rs; gap = (x1 - x0 - tot) / 9; x = x0
    for i, (nm, v, cc) in enumerate(CLUBS):
        sd = maxside * math.sqrt(v / 9.5); d.r(x, ybase - sd, sd, sd, col(d, cc), 0)
        d.t(x + sd / 2, ybase - sd - 10, money(v), 17, d.nf, anchor="middle")
        short = nm.replace("Paris Saint-Germain", "PSG").replace("Tottenham Hotspur", "Spurs").replace("Manchester United", "Man Utd").replace("Manchester City", "Man City").replace("Bayern Munich", "Bayern").replace("Real Madrid", "Real Madrid")
        d.t(x + sd / 2, ybase + 26, short, 16, d.bf, anchor="middle"); x += sd + gap

def dots(d, y0, y1, M=64, labw=260):
    n = len(CLUBS); pitch = (y1 - y0) / n; X = M + labw; Wd = d.W - M - X - 30; sc = lambda v: X + Wd * v / 10
    for t in (0, 2, 4, 6, 8, 10):
        d.line(sc(t), y0 - 10, sc(t), y1, d.k["grid"], 1.5); d.t(sc(t), y0 - 18, f"${t}bn", 17, d.bf, d.k["muted"], "middle")
    for i, (nm, v, cc) in enumerate(CLUBS):
        y = y0 + i * pitch + pitch / 2; d.t(M, y + 7, nm, 21, d.bf)
        d.line(X, y, sc(v), y, d.k["grid"], 2); d.circ(sc(v), y, 11, col(d, cc)); d.t(sc(v) + 18, y + 7, money(v), 19, d.nf)

def bycountry(d, y0, y1, M=64):
    groups = [("England", [c for c in CLUBS if c[2] == "EN"]), ("Spain", [c for c in CLUBS if c[2] == "ES"]), ("France", [c for c in CLUBS if c[2] == "FR"]), ("Germany", [c for c in CLUBS if c[2] == "DE"])]
    nrows = sum(len(g) for _, g in groups) + len(groups); pitch = (y1 - y0) / nrows; X = M + 250; Wmax = d.W - M - X - 90; y = y0
    for gname, items in groups:
        tot = round(sum(v for _, v, _ in items), 1)
        d.t(M, y + pitch * 0.7, f"{gname} · {len(items)} club{'s' if len(items) > 1 else ''}, ${tot:g}bn", 22, d.nf, d.k["main"] if gname == "England" else d.k["ink"]); y += pitch
        for nm, v, cc in items:
            bh = pitch * 0.6; d.t(M + 18, y + bh * 0.75, nm, 19, d.bf); d.r(X, y, Wmax * v / 9.5, bh, col(d, cc))
            d.t(X + Wmax * v / 9.5 + 8, y + bh * 0.75, money(v), 19, d.nf); y += pitch

def stacked_total(d, y0, M=64):
    tot = round(sum(v for _, v, _ in CLUBS), 1); x = M; Wt = d.W - 2 * M; h = 120
    cc_cols = {"EN": d.k["main"], "ES": d.k["second"], "FR": d.k["third"], "DE": d.k["rest"]}
    for i, (nm, v, cc) in enumerate(CLUBS[2:3] + CLUBS[3:4] + CLUBS[6:] + CLUBS[0:2] + CLUBS[4:6]):
        w = Wt * v / tot; d.r(x, y0, w - 2, h, cc_cols[cc], 0); x += w
    x = M
    for lab, cc, val in (("England", "EN", 31.5), ("Spain", "ES", 17.0), ("France", "FR", 5.8), ("Germany", "DE", 5.7)):
        w = Wt * val / tot; d.t(x + 4, y0 + h + 34, lab, 20, d.nf, anchor="start") if w > 80 else None
        d.t(x + 4, y0 + h + 60, f"${val:g}bn", 19, d.bf, d.k["muted"]) if w > 80 else None; x += w
    return tot
