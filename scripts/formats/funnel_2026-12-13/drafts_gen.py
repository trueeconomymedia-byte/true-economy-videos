#!/usr/bin/env python3
"""Broadcom Q4 FY2026 drafts: R-Z style experiments + J-M remixes, each in one approved kit (kits.json)."""
import sys, json, math, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
import te_logo as tl
from te_footer import footer
from PIL import ImageFont

KITS = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
SUB_FONT = {"Young Serif": "Frank Ruhl Libre", "Spectral": "Newsreader", "IBM Plex Serif": "Domine"}
SRC = "Source: Broadcom Q4 FY2026 results, 9 Dec 2026 (quarter to 1 Nov 2026) · GAAP"
# verified figures, $bn
REV, CHIPS, SOFT, COSTS, INTOTH, TAX = 35.442, 26.534, 8.908, 16.006, 0.781, 2.936
OP, PBT, NI = 19.436, 18.655, 15.719
REV0, NI0 = 18.015, 8.518
c = lambda v: v / REV * 100   # cents per $1
assert abs(REV - COSTS - OP) < 1e-6 and abs(OP - INTOTH - PBT) < 1e-6 and abs(PBT - TAX - NI) < 1e-6 and abs(CHIPS + SOFT - REV) < 1e-6
_fc = {}
def fontfile(fam, wt):
    k = (fam, wt)
    if k not in _fc: _fc[k] = ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={wt}"], capture_output=True, text=True).stdout, 100)
    return _fc[k]
def tw(t, fam, size, wt=700): return fontfile(fam, wt).getlength(t) * size / 100
def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;")

class D:
    def __init__(s, kit, W, H, B=64):
        s.k = KITS[kit]; s.W, s.H, s.B = W, H, B; s.o = []
        f = s.k["fonts"]; s.tf = SUB_FONT.get(f["title"][0], f["title"][0]); s.tw_ = f["title"][1]
        s.bf, s.bw = f["body"]; s.nf, s.nw = f["num"]; s.subbed = f["title"][0] in SUB_FONT
        s.o.append(f'<rect width="{W}" height="{H}" fill="{s.k["bg"]}"/>')
    def t(s, x, y, txt, size, fill=None, fam=None, wt=None, anc="start", italic=False):
        fam = fam or s.bf; wt = wt or s.bw; fill = fill or s.k["ink"]
        st = ' font-style="italic"' if italic else ""
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{fill}" text-anchor="{anc}"{st}>{esc(txt)}</text>')
    def n(s, x, y, txt, size, fill=None, anc="start"): s.t(x, y, txt, size, fill, s.nf, s.nw, anc)
    def r(s, x, y, w, h, fill, rx=None, extra=""):
        rx = s.k.get("radius", 0) if rx is None else rx
        s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" rx="{rx}" fill="{fill}"{extra}/>')
    def raw(s, x): s.o.append(x)
    def header(s, title, sub, size=None):
        k = s.k; size = size or k.get("title_size", 60); B = s.B; maxw = s.W - 2 * B
        while tw(title, s.tf, size, s.tw_) > maxw * 0.86 and size > 34: size -= 1
        y = B + 10
        if k.get("header") in ("shortbar", "redrule", "goldrule"):
            col = {"shortbar": k["ink"], "redrule": k["accent"], "goldrule": k["accent"]}[k["header"]]
            s.r(B, B - 6, 70 if k["header"] == "shortbar" else maxw, 6, col, 0); y += 14
        if k.get("header") == "kicker": s.t(B, y + 12, "Broadcom earnings", 22, k["accent"], s.bf, 700); y += 34
        s.t(B, y + size * 0.82, title, size, k["ink"], s.tf, s.tw_); y += size * 0.82
        if sub: s.t(B, y + 40, sub, 23, k["muted"], s.bf, 400); y += 40
        s.top = y + 40; return s.top
    def foot(s, style):
        B = s.B
        if style == "full":
            svg, top = footer("rule_above" if s.W > 1000 else "divider", B, s.W - B, s.H - B + 20, SRC, h=40, size=15, ink=s.k["ink"], muted=s.k["muted"], font=s.bf)
            s.o.append(svg); s.bot = top - 24
        elif style == "words":
            s.t(B, s.H - B + 12, SRC, 15, s.k["muted"], s.bf, 400); s.o.append(tl.logo(s.W - B, s.H - B + 12 - 36, 40, mark=False)); s.bot = s.H - B - 50
        else:
            s.t(B, s.H - B + 12, SRC, 15, s.k["muted"], s.bf, 400); s.bot = s.H - B - 26
        return s.bot
    def save(s, name):
        open(f"{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.W}" height="{s.H}">' + "".join(s.o) + "</svg>")
        subprocess.run(["rsvg-convert", "-w", str(s.W), f"{name}.svg", "-o", f"{name}.png"], check=True)

def money(v): return f"${v*1000:,.0f}m" if v < 1 else f"${v:.1f}bn"
def arc(cx, cy, r0, r1, a0, a1):   # annular sector, angles in degrees (0 = right, clockwise positive in SVG)
    p = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    lg = 1 if (a1 - a0) > 180 else 0
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p(r1, a0), p(r1, a1), p(r0, a1), p(r0, a0)
    if r0 <= 0: return f'M{cx},{cy} L{x0:.1f},{y0:.1f} A{r1},{r1} 0 {lg} 1 {x1:.1f},{y1:.1f} Z'
    return f'M{x0:.1f},{y0:.1f} A{r1},{r1} 0 {lg} 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r0},{r0} 0 {lg} 0 {x3:.1f},{y3:.1f} Z'

PARTS = [("Cost of sales, R&D, admin", COSTS), ("Interest & other", INTOTH), ("Tax", TAX), ("Profit kept", NI)]
def cols(k): return [k["rest"], k["third"], k["second"], k["main"]]   # costs, interest, tax, profit (main = the story)
CENTS = ["45¢", "2¢", "8¢", "44¢"]   # rounded cents per $1 (add to 99 because of rounding)

# ---------------- R: dollar bill split by where each cent went (pictorial)
def R():
    d = D("stat-sheet", 1080, 864); d.header("Where Broadcom's dollar went", "Each $1 of sales, quarter to 1 Nov 2026"); bot = d.foot("full")
    k = d.k; x0, w = d.B, d.W - 2 * d.B; h = w / 2.35; y0 = d.top + 30
    d.r(x0 - 8, y0 - 8, w + 16, h + 16, k["ink"], 6)
    x = x0
    for (nm, v), col, ct in zip(PARTS, cols(k), CENTS):
        ww = w * v / REV; d.r(x, y0, ww, h, col, 0); x += ww
    d.raw(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h:.0f}" fill="none" stroke="{k["bg"]}" stroke-width="10" rx="2"/>')
    d.n(x0 + 40, y0 + h / 2 + 30, "$1", 110, k["bg"])
    x = x0; ly = y0 + h + 52
    pos = []
    for (nm, v), col, ct in zip(PARTS, cols(k), CENTS):
        ww = w * v / REV; pos.append((x + ww / 2, nm, ct, col)); x += ww
    # labels: costs left, profit right, interest + tax in the middle stacked
    d.n(pos[0][0], ly, CENTS[0], 46, k["ink"], "middle"); d.t(pos[0][0], ly + 30, "costs: sales, R&D, admin", 21, k["muted"], anc="middle")
    d.n(pos[3][0], ly, CENTS[3], 46, k["main"], "middle"); d.t(pos[3][0], ly + 30, "profit kept", 21, k["muted"], anc="middle")
    mx = (pos[1][0] + pos[2][0]) / 2
    d.t(mx, ly - 4, "2¢ interest · 8¢ tax", 21, k["ink"], anc="middle", wt=700)
    d.save("R"); return "R: the $1 split as a banknote, width = cents (Visual Capitalist pictorial part-to-whole) · 5:4 · kit: Stat sheet"

# ---------------- S: coin stacks, $1bn a coin
def S():
    d = D("consultant-blue", 1080, 1080); d.header("Broadcom's $35.4bn, in $1bn coins", "Sales vs profit kept, quarter to 1 Nov 2026"); bot = d.foot("words")
    k = d.k; cw, chh, step = 110, 34, 15
    base = bot - 70
    def stack(x, n, col):
        full = int(n); frac = n - full; y = base
        for i in range(full):
            d.raw(f'<ellipse cx="{x}" cy="{y - i*step + chh/2:.1f}" rx="{cw/2}" ry="{chh/2}" fill="{col}" stroke="{k["bg"]}" stroke-width="2"/>')
        if frac > 0.05:
            d.raw(f'<ellipse cx="{x}" cy="{y - full*step + chh/2:.1f}" rx="{cw/2*frac:.1f}" ry="{chh/2*frac:.1f}" fill="{col}" opacity="0.55"/>')
        return y - full * step
    gx = d.B + 70; xs = []
    # revenue: 3 stacks of 10 + 5.442 ; profit: 15.719 -> 10 + 5.719
    tops = []
    for i, n in enumerate([10, 10, 10, REV - 30]): xs.append(gx + i * (cw + 14)); tops.append(stack(xs[-1], n, k["second"]))
    px = d.W - d.B - 70 - (cw + 14)
    pt = [stack(px, 10, k["main"]), stack(px + cw + 14, NI - 10, k["main"])]
    d.n(gx - cw / 2, min(tops) - 70, "$35.4bn of sales", 44, k["second"]); d.t(gx - cw / 2, min(tops) - 36, "chips $26.5bn + software $8.9bn", 21, k["muted"])
    d.n(d.W - d.B, min(pt) - 70, "$15.7bn kept", 44, k["main"], "end"); d.t(d.W - d.B, min(pt) - 36, "44¢ of every $1", 21, k["muted"], anc="end")
    d.t(d.W / 2, base + 70, "1 coin = $1bn · costs $16.0bn, interest and other $781m, tax $2.9bn", 20, k["muted"], anc="middle")
    d.save("S"); return "S: coin-stack pictogram, 1 coin = $1bn, sales vs profit (Visual Capitalist money stacks) · square · kit: Consultant blue · words-only logo"

# ---------------- T: area-true squares side by side
def T():
    d = D("salmon-ledger", 1080, 864); d.header("Sales vs profit at Broadcom, by area", "Square area = dollars, quarter to 1 Nov 2026"); bot = d.foot("none")
    k = d.k; items = [("Sales", REV, k["rest"]), ("Operating profit", OP, k["second"]), ("Profit kept", NI, k["main"])]
    avail_h = bot - d.top - 90; s0 = avail_h; tot = sum(s0 * math.sqrt(v / REV) for _, v, _ in items) + 60
    sc = min(1, (d.W - 2 * d.B) / tot); x = d.B; base = bot - 60
    for nm, v, col in items:
        side = s0 * sc * math.sqrt(v / REV); d.r(x, base - side, side, side, col, 0)
        d.n(x, base - side - 46, money(v), 38, col if col != k["rest"] else k["ink"]); d.t(x, base - side - 16, f"{nm} · {c(v):.0f}¢ per $1", 20, k["muted"])
        x += side + 30
    d.t(d.B, base + 40, "Areas drawn to scale (side = square root of the value)", 18, k["muted"], italic=True)
    d.save("T"); return "T: area-true squares, sales vs operating profit vs profit (FT Visual Vocabulary 'proportional symbol') · 5:4 · kit: Salmon ledger · no logo"

# ---------------- U: half-ring gauge of $1
def U():
    d = D("slab-cream", 1080, 1080); d.header("How Broadcom split each $1", "Quarter to 1 Nov 2026, cents per $1 of sales"); bot = d.foot("full")
    k = d.k; cx = d.W / 2; R1 = 400; R0 = 250; cy = d.top + 40 + R1
    a = 180
    for (nm, v), col in zip(PARTS, cols(k)):
        sw = 180 * v / REV; d.raw(f'<path d="{arc(cx, cy, R0, R1, a, a + sw)}" fill="{col}" stroke="{k["bg"]}" stroke-width="3"/>'); a += sw
    d.n(cx, cy - 60, "44¢", 120, k["main"], "middle"); d.t(cx, cy - 18, "of every $1 kept as profit", 24, k["ink"], anc="middle")
    ly = cy + 60; xs = [d.B, d.B + 300, d.B + 520, d.B + 690]
    for (nm, v), col, ct, x in zip(PARTS, cols(k), CENTS, xs):
        d.r(x, ly - 18, 22, 22, col, 3); d.n(x + 32, ly + 2, ct, 26, k["ink"]); d.t(x + 32, ly + 30, nm.replace("Cost of sales, R&D, admin", "Costs"), 19, k["muted"])
    d.t(d.B, ly + 70, "Costs = cost of sales, R&D and admin ($16.0bn). Rounded, so the cents add to 99.", 19, k["muted"])
    d.save("U"); return "U: half-ring gauge of $1 (Datawrapper semi-donut 'parliament' style) · square · kit: Slab and cream"

# ---------------- V: pie of $1
def V():
    d = D("apricot-page", 1080, 1080); d.header("Broadcom's $1: where it went", "Quarter to 1 Nov 2026, of $35.4bn in sales"); bot = d.foot("words")
    k = d.k; R1 = 300; cx = d.B + R1 + 10; cy = (d.top + bot) / 2 + 10; a = -90
    for (nm, v), col in zip(PARTS, cols(k)):
        sw = 360 * v / REV; d.raw(f'<path d="{arc(cx, cy, 0, R1, a, a + sw)}" fill="{col}" stroke="{k["bg"]}" stroke-width="3"/>'); a += sw
    lx = cx + R1 + 60; ly = cy - 150
    for (nm, v), col, ct in zip(reversed(PARTS), reversed(cols(k)), reversed(CENTS)):
        d.r(lx, ly - 30, 26, 26, col, 0); d.n(lx + 40, ly - 4, ct, 40, k["ink"]); d.t(lx + 40, ly + 26, {"Cost of sales, R&D, admin": "Costs"}.get(nm, nm) + " · " + money(dict(PARTS)[nm]), 19, k["muted"]); ly += 96
    d.save("V"); return "V: four-slice pie of $1 (Semafor/Axios plain pies, max 5 slices) · square · kit: Apricot page (Young Serif not installed: Frank Ruhl Libre title) · words-only logo"

# ---------------- W: icicle / partition
def W_():
    d = D("puce-teal", 1080, 1350); d.header("How Broadcom's sales became profit", "Each row splits the one above, quarter to 1 Nov 2026"); bot = d.foot("none")
    k = d.k; x0, w = d.B, d.W - 2 * d.B; sc = w / REV; rows = 4; gap = 26; rh = (bot - d.top - 20 - gap * (rows - 1)) / rows; y = d.top + 10
    def cell(x, v, col, nm, ink="#FFFFFF"):
        ww = v * sc; d.r(x, y, ww - 3, rh, col, 0)
        if ww > 150: d.n(x + 16, y + 48, money(v), 36, ink); d.t(x + 16, y + 78, nm, 20, ink, wt=600); d.t(x + 16, y + 104, f"{c(v):.0f}¢ per $1", 18, ink)
        return ww
    xx = x0; xx += cell(xx, CHIPS, k["second"], "Chips"); cell(xx, SOFT, k["second"], "Software"); y += rh + gap
    cell(x0, COSTS, k["rest"], "Cost of sales, R&D, admin", k["ink"]); cell(x0 + COSTS * sc, OP, k["third"], "Operating profit", k["ink"]); y += rh + gap
    cell(x0 + COSTS * sc + INTOTH * sc, PBT, k["third"], "Profit before tax", k["ink"])
    d.r(x0 + COSTS * sc, y, INTOTH * sc - 3, rh, k["rest"], 0); d.t(x0 + COSTS * sc - 10, y + rh / 2 + 8, "Interest & other $781m →", 19, k["ink"], anc="end", wt=600); y += rh + gap
    tx = x0 + (COSTS + INTOTH) * sc; d.r(tx, y, TAX * sc - 3, rh, k["rest"], 0); d.t(tx - 10, y + rh / 2 + 8, "Tax $2.9bn →", 19, k["ink"], anc="end", wt=600)
    cell(tx + TAX * sc, NI, k["main"], "Profit kept")
    d.save("W"); return "W: icicle / partition chart, each row splits the one above (Flourish hierarchy gallery) · 4:5 · kit: Puce and teal (Spectral not installed: Newsreader title) · no logo"

# ---------------- X: radial bars, out of 100 cents
def X():
    d = D("vivid-brief", 1080, 1080); d.header("Broadcom: from $1 of sales to 44¢", "Cents per $1 at each stage, quarter to 1 Nov 2026"); bot = d.foot("full")
    k = d.k; cx = d.W / 2 + 150; cy = (d.top + bot) / 2 + 20; st = [("Sales", REV, k["rest"]), ("Operating profit", OP, k["second"]), ("Profit before tax", PBT, k["third"]), ("Profit kept", NI, k["main"])]
    R = 330; bw = 52
    for i, (nm, v, col) in enumerate(st):
        r1 = R - i * (bw + 16); r0 = r1 - bw; sw = 270 * v / REV
        d.raw(f'<path d="{arc(cx, cy, r0, r1, -90, 180)}" fill="{k["grid"]}"/>')
        d.raw(f'<path d="{arc(cx, cy, r0, r1, -90, -90 + sw)}" fill="{col}"/>')
        d.t(cx - 14, cy - r1 + bw * 0.62, f"{nm}  {c(v):.0f}¢", 22, k["ink"], anc="end", wt=700)
    d.t(cx, cy + 14, "full ring", 18, k["muted"], anc="middle"); d.t(cx, cy + 38, "= 100¢", 18, k["muted"], anc="middle")
    d.save("X"); return "X: radial bars, each stage's cents out of a 270° ring (r/dataisbeautiful radial bar posts) · square · kit: Vivid brief"

# ---------------- Y: year ago vs now, paired columns
def Y():
    d = D("open-data", 1080, 864); d.header("Broadcom's sales and profit nearly doubled", "Quarter to early November, 2025 vs 2026, $bn"); bot = d.foot("words")
    k = d.k; base = bot - 60; top = d.top + 60; sc = (base - top) / REV; bw = 150
    groups = [("Sales", REV0, REV, "+97%"), ("Profit kept", NI0, NI, "+85%")]; gx = [d.B + 80, d.B + 520]
    for (nm, a, b, ch), x in zip(groups, gx):
        for j, (v, col, lab) in enumerate([(a, k["rest"], "2025"), (b, k["main"] if nm != "Sales" else k["second"], "2026")]):
            xx = x + j * (bw + 24); h = v * sc; d.r(xx, base - h, bw, h, col)
            d.n(xx + bw / 2, base - h - 14, money(v), 32, k["ink"], "middle"); d.t(xx + bw / 2, base + 30, lab, 20, k["muted"], anc="middle")
        d.t(x + bw + 12, base + 62, nm, 24, k["ink"], anc="middle", wt=700); d.n(x + bw * 2 + 40, base - b * sc + 30, ch, 30, k["accent"])
    d.raw(f'<line x1="{d.B}" y1="{base}" x2="{d.W-d.B}" y2="{base}" stroke="{k["ink"]}" stroke-width="2"/>')
    d.save("Y"); return "Y: year-ago vs now paired columns, one scale (OWID before/after bars) · 5:4 · kit: Open data · words-only logo"

# ---------------- Z: arrow drops on one dollar scale
def Z():
    d = D("mint-ledger", 1080, 810); d.header("What Broadcom lost on the way to $15.7bn", "Quarter to 1 Nov 2026, one $bn scale"); bot = d.foot("none")
    k = d.k; x0, x1 = d.B + 10, d.W - d.B - 10; sc = (x1 - x0) / 36; y = d.top + 70
    st = [("Sales", REV), ("Operating profit", OP), ("Profit before tax", PBT), ("Profit kept", NI)]
    drops = ["−$16.0bn costs", "−$781m interest & other", "−$2.9bn tax"]
    d.raw(f'<line x1="{x0}" y1="{bot-40}" x2="{x1}" y2="{bot-40}" stroke="{k["muted"]}" stroke-width="2"/>')
    for t in range(0, 37, 6): d.t(x0 + t * sc, bot - 12, f"${t}bn", 17, k["muted"], anc="middle")
    rh = (bot - 80 - y) / 4
    for i, (nm, v) in enumerate(st):
        yy = y + i * rh; xx = x0 + v * sc; col = k["main"] if i == 3 else k["third"]
        d.raw(f'<line x1="{x0}" y1="{yy}" x2="{xx}" y2="{yy}" stroke="{k["grid"]}" stroke-width="3"/>')
        d.raw(f'<circle cx="{xx:.1f}" cy="{yy}" r="13" fill="{col}"/>')
        d.t(x0, yy - 16, nm, 20, k["ink"], wt=600); d.n(xx + 22 if i else xx - 22, yy + 9, money(v), 26, col, "start" if i else "end")
        if i:
            px = x0 + st[i - 1][1] * sc
            d.raw(f'<path d="M{px:.1f},{yy - rh + 16} C{px:.1f},{yy - rh/2} {xx+30:.1f},{yy-20} {xx+12:.1f},{yy-14}" fill="none" stroke="{k["accent"]}" stroke-width="2.5" stroke-dasharray="5 5"/>')
            d.t(px if px > d.W - 300 else px + 18, yy + 34 if px > d.W - 300 else yy - rh / 2 + 6, drops[i - 1], 18, k["accent"], anc="end" if px > d.W - 300 else "start", wt=700)
    d.save("Z"); return "Z: dots on one $bn scale with dashed drops between stages (Reuters Graphics dot-and-arrow change charts) · 4:3 · kit: Mint ledger · no logo"

# ---------------- J-M remixes, 1080x1350
def J():
    d = D("sky-paper", 1080, 1350); d.header("Broadcom kept $15.7bn of $35.4bn", "Each bar from zero; the dashed part is what that step took"); bot = d.foot("full")
    k = d.k; x0 = d.B; w = d.W - 2 * d.B; sc = w / REV; rows = [("Sales", REV, None, None), ("Operating profit", OP, COSTS, "cost of sales, R&D, admin"), ("Profit before tax", PBT, INTOTH, "interest & other"), ("Profit kept", NI, TAX, "tax")]
    rh = (bot - d.top - 40) / 4; bh = 70
    for i, (nm, v, gone, gl) in enumerate(rows):
        y = d.top + 40 + i * rh
        d.t(x0, y, nm, 24, k["ink"], wt=700); d.n(d.W - d.B, y, f"{money(v)} · {c(v):.0f}¢ per $1", 24, k["main"] if i == 3 else k["ink"], "end")
        if i == 0:
            d.r(x0, y + 18, CHIPS * sc, bh, k["second"]); d.r(x0 + CHIPS * sc + 3, y + 18, SOFT * sc - 3, bh, k["third"])
            d.t(x0 + 16, y + 18 + bh / 2 + 9, "Chips $26.5bn", 22, "#FFFFFF", wt=700); d.t(x0 + CHIPS * sc + 16, y + 18 + bh / 2 + 9, "Software $8.9bn", 20, k["ink"], wt=700)
        else:
            d.r(x0, y + 18, v * sc, bh, k["main"] if i == 3 else k["second"])
            gx = x0 + v * sc; gw = gone * sc
            d.raw(f'<rect x="{gx:.1f}" y="{y+18}" width="{max(gw,3):.1f}" height="{bh}" fill="none" stroke="{k["accent"]}" stroke-width="2.5" stroke-dasharray="7 6"/>')
            d.t(gx + max(gw, 3) + 12 if gw < 200 else gx + 14, y + 18 + bh / 2 + 8, f"−{money(gone)} {gl}", 19, k["accent"], wt=700)
    d.save("J"); return "J: bars from zero with each step's cost as a dashed ghost (FT 'what was lost' bars) · kit: Sky paper (IBM Plex Serif not installed: Domine title)"

def K():
    d = D("lavender-note", 1080, 1350); d.header("Broadcom's profit inside its sales", "Circle area = dollars, quarter to 1 Nov 2026"); bot = d.foot("words")
    k = d.k; R0 = (d.W - 2 * d.B) / 2 - 40; cx = d.W / 2; base = bot - 90
    st = [("Sales", REV, k["rest"]), ("Operating profit", OP, k["third"]), ("Profit before tax", PBT, k["second"]), ("Profit kept", NI, k["main"])]
    for nm, v, col in st:
        r = R0 * math.sqrt(v / REV); d.raw(f'<circle cx="{cx}" cy="{base - r:.1f}" r="{r:.1f}" fill="{col}" stroke="{k["bg"]}" stroke-width="3"/>')
    d.t(cx, base - 2 * R0 + 70, f"Sales {money(REV)} (chips $26.5bn, software $8.9bn)", 22, k["ink"], anc="middle", wt=700)
    d.t(cx, base - 2 * R0 * math.sqrt(NI / REV) + 70, f"Profit kept {money(NI)}", 24, "#FFFFFF", anc="middle", wt=700)
    d.n(cx, base - R0 * math.sqrt(NI / REV) + 40, "44¢", 90, "#FFFFFF", "middle")
    d.r(d.B, base + 22, 18, 18, k["third"], 3); d.t(d.B + 28, base + 38, "Operating profit $19.4bn (55¢), after $16.0bn cost of sales, R&D, admin", 19, k["ink"])
    d.r(d.B, base + 52, 18, 18, k["second"], 3); d.t(d.B + 28, base + 68, "Profit before tax $18.7bn (53¢), after $781m interest & other; tax $2.9bn", 19, k["ink"])
    d.save("K"); return "K: nested area-true circles, profit inside sales (Instagram data-art roundups: 'circle packing' explainers) · kit: Lavender note · words-only logo"

def L():
    d = D("terracotta-sage", 1080, 1350); d.header("Broadcom's quarter in seven numbers", "Quarter to 1 Nov 2026, with cents per $1 of sales"); bot = d.foot("none")
    k = d.k; tiles = [("Sales", REV, k["ink"]), ("Chips", CHIPS, k["second"]), ("Software", SOFT, k["second"]), ("Cost of sales, R&D, admin", COSTS, k["main"]), ("Interest & other", INTOTH, k["main"]), ("Tax", TAX, k["main"]), ("Profit kept", NI, k["third"])]
    gw = (d.W - 2 * d.B - 24) / 2; th = (bot - d.top - 3 * 24) / 4; i = 0
    for idx, (nm, v, col) in enumerate(tiles):
        if idx == 0: x, y, w = d.B, d.top, d.W - 2 * d.B
        else: j = idx - 1; x = d.B + (j % 2) * (gw + 24); y = d.top + (j // 2 + 1) * (th + 24); w = gw
        d.r(x, y, w, th, "#FFFFFF" if k["bg"] != "#FFFFFF" else k["grid"], 14)
        d.t(x + 24, y + 42, nm, 22, k["muted"], wt=600); d.n(x + 24, y + 104, money(v), 54, col)
        bwid = (w - 48) * v / REV; d.r(x + 24, y + th - 40, w - 48, 14, k["grid"], 7); d.r(x + 24, y + th - 40, max(bwid, 6), 14, col, 7)
        d.t(x + w - 24, y + 104, f"{c(v):.0f}¢" if v < REV else "$1", 30, col, anc="end", wt=700)
    d.save("L"); return "L: stat tiles with a cents bar each (Instagram carousel-style stat cards, via DesignRush/Venngage roundups) · kit: Terracotta and pine · no logo"

def M():
    d = D("quiet-broadsheet", 1080, 1350); d.header("From $1 of Broadcom sales to 44¢", "Cents per $1 at each step, quarter to 1 Nov 2026"); bot = d.foot("full")
    k = d.k; x = d.B + 160; y0 = d.top + 30; y1 = bot - 30; sc = (y1 - y0) / 100
    d.raw(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{k["ink"]}" stroke-width="2"/>')
    for t in range(0, 101, 20): d.t(x - 14, y1 - t * sc + 6, f"{t}¢", 18, k["muted"], anc="end"); d.raw(f'<line x1="{x}" y1="{y1-t*sc:.1f}" x2="{d.W-d.B}" y2="{y1-t*sc:.1f}" stroke="{k["grid"]}" stroke-width="1"/>')
    st = [("Sales $35.4bn: chips 75¢, software 25¢", 100, k["second"]), ("Operating profit $19.4bn", c(OP), k["third"]), ("Profit before tax $18.7bn", c(PBT), k["third"]), ("Profit kept $15.7bn", c(NI), k["main"])]
    bx = x + 40; bw = 120
    d.r(bx, y1 - 100 * sc, bw, (100 - 74.9) * sc, k["third"], 0); d.r(bx, y1 - 74.9 * sc, bw, 74.9 * sc, k["second"], 0)
    d.t(bx + bw / 2, y1 - 88 * sc, "Software", 18, "#FFFFFF", anc="middle", wt=600); d.t(bx + bw / 2, y1 - 40 * sc, "Chips", 18, "#FFFFFF", anc="middle", wt=600)
    labs = [(100, f"Sales $35.4bn = $1", k["ink"]), (c(OP), "Operating profit $19.4bn · 55¢", k["third"]), (c(PBT), "Profit before tax $18.7bn · 53¢", k["third"]), (c(NI), "Profit kept $15.7bn · 44¢", k["main"])]
    lx = bx + bw + 40; prev = None
    for i, (v, t, col) in enumerate(labs):
        yy = y1 - v * sc; d.raw(f'<line x1="{bx+bw}" y1="{yy:.1f}" x2="{lx-8}" y2="{yy:.1f}" stroke="{col}" stroke-width="2"/>')
        off = {1: -8, 2: 26}.get(i, 8); d.t(lx, yy + off, t, 22, col, wt=700)
    d.t(lx, y1 - (100 + c(OP)) / 2 * sc, "−45¢ cost of sales, R&D, admin ($16.0bn)", 20, k["accent"], wt=600)
    d.t(lx, y1 - c(NI) * sc + 70, "On the way: −2¢ interest & other ($781m),", 20, k["accent"], wt=600)
    d.t(lx, y1 - c(NI) * sc + 98, "−8¢ tax ($2.9bn)", 20, k["accent"], wt=600)
    d.r(lx, y1 - c(NI) * sc + 20, 380, 8, k["main"], 0)
    d.save("M"); return "M: a 0-100¢ ladder with each step marked and the drops named (NYT annotated scale charts) · kit: Quiet broadsheet"

if __name__ == "__main__":
    out = {}
    for f in (R, S, T, U, V, W_, X, Y, Z, J, K, L, M): out[f.__name__.rstrip("_")] = f()
    json.dump(out, open("notes.json", "w"), indent=1); print("ok")
