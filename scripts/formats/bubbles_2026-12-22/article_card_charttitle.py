#!/usr/bin/env python3
# Copy of scripts/article_card.py for the 22 Dec bubbles post only: headline size from env HS (user: "more of a chart title").
"""ARTICLE CARD variant (user 9 Dec 2026, from an Economist post): chart on top in a panel, then a bigger black section that reads
like the top of an article - a short coloured kicker, a serif headline, an italic standfirst of one or two lines that explains the chart,
and the logo on the right. For charts that need more explaining.

  python3 article_card.py CHART.png OUT.png --kicker "..." --title "..." --stand "..." [--kicker-col #E8553F] [--corners auto|round|square]

CHART.png = the chart rendered with its subheading and source but WITHOUT its headline (the chart's own TE logo can stay)."""
import sys, os, io, base64, subprocess, html, argparse, random, zlib
import numpy as np
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_logo import te_only
ap = argparse.ArgumentParser(); ap.add_argument("chart"); ap.add_argument("out")
ap.add_argument("--kicker", default=""); ap.add_argument("--title", required=True); ap.add_argument("--stand", default="")
ap.add_argument("--kicker-col", default="#E8553F"); ap.add_argument("--corners", default="auto"); ap.add_argument("--long", type=int, default=0)
ap.add_argument("--theme", default="dark"); ap.add_argument("--pos", default="bottom")   # 9 Dec 02:01: light theme (Economist cream/white text section), top or bottom
ap.add_argument("--logo-style", default="sep_v"); ap.add_argument("--tab-col", default=None); ap.add_argument("--tab-ink", default="#FFFFFF"); ap.add_argument("--fontset", default="auto")   # user 9 Dec 00:29: A Newsreader, B Instrument Serif, C Playfair Display - all three used (auto = picked per post)   # --logo-style corner (default) | rule | rule_all | kicker | kicker_right | tag (9 Dec samples)
ap.add_argument("--hfont", default=None); ap.add_argument("--hwt", type=int, default=None); ap.add_argument("--sfont", default=None)   # 9 Dec: fancier fonts
a = ap.parse_args(); W = 1080; BG = "#111111"
SETS = {"A": ("Newsreader", 500, "Newsreader"), "B": ("Instrument Serif", 400, "Instrument Serif"), "C": ("Playfair Display", 600, "Playfair Display")}
_pool = "AC" if a.theme == "light" else "ABC"        # user 9 Dec 02:06: Instrument Serif looked weird on the light card
fs_key = a.fontset if a.fontset in SETS else _pool[random.Random(zlib.crc32(("f" + os.path.basename(a.out)).encode())).randrange(len(_pool))]
hf, hw, sf = SETS[fs_key]
if not a.hfont:   # user 9 Dec 12:59: headline in one of the FIVE approved headline fonts (te_headline.py), picked at random; standfirst keeps the set's italic
    import random, zlib
    HL = [("PT Serif", 700), ("Liberation Serif", 700), ("DM Serif Display", 400), ("Gloock", 400), ("Frank Ruhl Libre", 700), ("Libre Caslon Text", 700)]
    hf, hw = random.Random(zlib.crc32((a.title + str(__import__("datetime").date.today())).encode())).choice(HL); a.hwt = a.hwt or hw
a.hfont = a.hfont or hf; a.hwt = a.hwt or hw; a.sfont = a.sfont or sf; print("fonts:", fs_key, a.hfont)
def font(fam, wt=400, italic=False):
    m = lambda q: subprocess.run(["fc-match", "-f", "%{file}", q], capture_output=True, text=True).stdout
    p = m(f"{fam}:slant=100") if italic else ""
    if not p or "italic" not in p.lower():          # no italic file: measure with the regular/variable one (the renderer slants it)
        import glob
        kit = [g for g in glob.glob(os.path.expanduser("~/.fonts/kits/*")) if os.path.basename(g).lower().startswith(fam.replace(" ", "").lower()) and "italic" not in g.lower()]
        p = kit[0] if kit else m(f"{fam}:style=Regular")
    f = ImageFont.truetype(p, 100)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
def wrap(s, f, sz, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) * sz / 100 <= maxw or not cur: cur = t
        else: out.append(cur); cur = w
    out = out + [cur] if cur else out
    return balance(s, f, sz, len(out))
def balance(s, f, sz, n):                            # same number of lines, but evened out (no one-word last line)
    import itertools
    ws = s.split()
    if n <= 1 or n > len(ws): return [s] if n <= 1 else ws
    best = None
    for cuts in itertools.combinations(range(1, len(ws)), n - 1):
        ls = [" ".join(ws[i:j]) for i, j in zip((0,) + cuts, cuts + (len(ws),))]
        m = max(f.getlength(l) for l in ls)
        if best is None or m < best[0]: best = (m, ls)
    return best[1]
# chart panel: trim the chart to its content, give it an even inner border, put it on a cream panel inset from the black edge
ch = Image.open(a.chart).convert("RGB"); arr = np.asarray(ch).astype(int); bgc = arr[2:10, 2:10].reshape(-1, 3).mean(0)
ys, xs = np.where(np.abs(arr - bgc).sum(2) > 40); ch = ch.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
OM, IM = 26, 50; pw = W - 2 * OM; cw = pw - 2 * IM; ch = ch.resize((cw, round(ch.size[1] * cw / ch.size[0])), Image.LANCZOS)
ph = ch.size[1] + 2 * IM; PANEL = "#%02X%02X%02X" % tuple(int(v) for v in bgc)
buf = io.BytesIO(); ch.save(buf, "PNG"); b64 = base64.b64encode(buf.getvalue()).decode()
rounded = a.corners == "round" or (a.corners == "auto" and random.Random(zlib.crc32(os.path.basename(a.out).encode())).random() < 0.5)
RAD = 22 if rounded else 0
# article section, left-aligned with generous margins
L = 96; LOGO = 90; CI = 40   # user 9 Dec 02:13: logo in the section's CORNER - header: top right, footer: bottom right (CI = inset from both edges)
FOOTER = a.theme != "light" or a.pos == "bottom"
tw_max = W - 2 * L; sw_max = W - 2 * L - ((LOGO + 40) if FOOTER else 0)   # footer: last standfirst lines keep clear of the logo
RULE = a.logo_style.startswith("rule")   # user 9 Dec 02:25: logo top LEFT, then a thin red vertical line beside the headline, text to its right
_K = float(os.environ.get("LOGO_K", "1.6" if a.theme == "light" else "1.2"))
if RULE:
    LH0 = 62 * 0.70 * _K; LW0 = LH0 * 1.09; RX = L + LW0 + 26; RW = 5; XT = RX + RW + 30
    tw_max = sw_max = W - XT - L
else:
    XT = L
    if a.logo_style in ("corner", "sep_v") and not FOOTER: tw_max = W - 2 * L - 90 - 60 - (30 if a.logo_style == "sep_v" else 0)   # header: headline keeps clear of the logo
KX = XT; KLH = 34   # logo styles 9 Dec 02:26 samples: kicker = TE before the kicker; kicker_right = TE level with the kicker, right margin; tag = red bookmark tab
if a.logo_style == "kicker": KX = L + KLH * 1.09 + 22
fk, fh, fs = font("Libre Franklin", 650), font(a.hfont, a.hwt), font(a.sfont, 400, True)
ks, hs, ss = 30, int(os.environ.get("HS", "62")), int(os.environ.get("SS", "36"))   # 22 Dec copy: HS env = chart-title size (this post only)
hl = wrap(a.title, fh, hs, tw_max)
while len(hl) > 3: hs -= 2; hl = wrap(a.title, fh, hs, tw_max)
sl = wrap(a.stand, fs, ss, sw_max) if a.stand else []
LIGHT = a.theme == "light"
if LIGHT:   # text section in the OTHER light colour: chart on cream -> white section; chart on white -> cream section
    SEC = "#F6F2EA" if bgc.min() > 247 else "#FFFFFF"; INKH, INKS, LOGOC = "#141414", "#4A4640", "#141414"
else:
    SEC, INKH, INKS, LOGOC = BG, "#FFFFFF", "#E6E2DA", "#FFFFFF"
TOPPAD = 84 if LIGHT else 78
y = TOPPAD; o = []
e = lambda t: html.escape(t, quote=False)
if os.environ.get("DASH"):   # 22 Dec copy: short True Economy red dash instead of the kicker words (user)
    o.append(f'<rect x="{KX:.1f}" y="{y:.1f}" width="96" height="9" fill="{a.kicker_col}"/>'); y += 9 + 34
elif a.kicker:
    o.append(f'<text x="{KX:.1f}" y="{y + ks * 0.72:.1f}" font-family="Libre Franklin" font-weight="650" font-size="{ks}" fill="{a.kicker_col}">{e(a.kicker)}</text>')
    y += ks * 0.72 + 34
for i, ln in enumerate(hl):
    y += hs * (0.72 if i == 0 else 1.14)
    if i == 0: FIRST_BASE = y
    o.append(f'<text x="{XT:.1f}" y="{y:.1f}" font-family="{a.hfont}" font-weight="{a.hwt}" font-size="{hs}" fill="{INKH}">{e(ln)}</text>')
HEAD_END = y; sy0 = y + 40
for i, ln in enumerate(sl):
    y += ss * (1.6 if i == 0 else 1.42) + (8 if i == 0 else 0)
    o.append(f'<text x="{XT:.1f}" y="{y:.1f}" font-family="{a.sfont}" font-style="italic" font-size="{ss}" fill="{INKS}">{e(ln)}</text>')
TH = round(y + (88 if LIGHT else 96))                # text section height
if a.logo_style == "sep_rule":   # 9 Dec 02:32 samples: kicker ---- hairline ---- TE on the kicker line
    kb = TOPPAD + ks * 0.72; SH = 40; SW = SH * 1.09; HC = "#CFC9BF" if LIGHT else "#4A4640"
    o.append(te_only(W - L, kb - SH * 0.93, SH, colour=LOGOC))
    x0 = KX + fk.getlength(a.kicker) * ks / 100 + 26; x1 = W - L - SW - 22; yl = kb - ks * 0.30
    o.append(f'<rect x="{x0:.1f}" y="{yl:.1f}" width="{x1 - x0:.1f}" height="2" fill="{HC}"/>')
elif a.logo_style in ("kicker", "kicker_right", "tag"):
    kb = TOPPAD + ks * 0.72
    if a.logo_style == "kicker": o.append(te_only(L + KLH * 1.09, kb - KLH * 0.93, KLH, colour=LOGOC))
    elif a.logo_style == "kicker_right": o.append(te_only(W - L, kb - KLH * 0.93, KLH, colour=LOGOC))
    else:
        TW_, TH_ = 74, 96
        o.append(f'<rect x="{W - L - TW_}" y="0" width="{TW_}" height="{TH_}" fill="{a.tab_col or a.kicker_col}"/>')
        o.append(te_only(W - L - TW_ / 2 + 36 * 1.09 / 2, TH_ - 22 - 36, 36, colour=a.tab_ink))
elif RULE:
    o.append(te_only(L + LW0, FIRST_BASE - hs * 0.70, LH0, colour=LOGOC))
    r0 = (TOPPAD if a.logo_style == "rule_all" else FIRST_BASE - hs * 0.70)
    r1 = (y + ss * 0.22) if a.logo_style == "rule_all" else (HEAD_END + hs * 0.2)
    o.append(f'<rect x="{RX:.1f}" y="{r0:.1f}" width="{RW}" height="{r1 - r0:.1f}" fill="{a.kicker_col}"/>')
else:
    LH_ = hs * 0.70 * float(os.environ.get("LOGO_K", "1.3" if LIGHT else "1.0"))   # 02:18: smaller on the dark card   # logo ALWAYS in the section (chart has none); 9 Dec 02:12 bigger
    BP = TH - y   # user 9 Dec 02:15: logo on the TEXT margins - right edge on the text margin L, header: top level with the top text margin, footer: bottom level with the bottom text margin
    o.append(te_only(W - L, (TH - BP - LH_) if FOOTER else FIRST_BASE - hs * 0.70,   # 02:17: header logo top = top of the MAIN headline capitals
                       LH_, colour=LOGOC))
    if a.logo_style == "sep_v":   # thin vertical separator just left of the corner logo
        ly = (TH - BP - LH_) if FOOTER else FIRST_BASE - hs * 0.70; HC = "#CFC9BF" if LIGHT else "#6A655E"
        SWD = float(os.environ.get("SEP_W", "5")); SHF = float(os.environ.get("SEP_H", "1.0")); SG = float(os.environ.get("SEP_GAP", "26" if LIGHT else "22"))
        HC = os.environ.get("SEP_C", HC); sh = LH_ * SHF
        o.append(f'<rect x="{W - L - LH_ * 1.09 - SG - SWD:.1f}" y="{ly + (LH_ - sh) / 2:.1f}" width="{SWD}" height="{sh:.1f}" fill="{HC}"/>')
if LIGHT:                                            # chart full width on its own background, text section above or below it
    CH = ch.size[1] + 2 * IM
    H = TH + CH; ty = 0 if a.pos == "top" else CH; cy0 = TH if a.pos == "top" else 0
    body = (f'<rect width="{W}" height="{H}" fill="{PANEL}"/><rect x="0" y="{ty}" width="{W}" height="{TH}" fill="{SEC}"/>'
            f'<image x="{(W - cw) / 2}" y="{cy0 + IM}" width="{cw}" height="{ch.size[1]}" href="data:image/png;base64,{b64}"/>'
            f'<g transform="translate(0,{ty})">' + "".join(o) + "</g>")
else:
    H = ph + OM + TH
    body = (f'<rect width="{W}" height="{H}" fill="{BG}"/><rect x="{OM}" y="{OM}" width="{pw}" height="{ph}" rx="{RAD}" fill="{PANEL}"/>'
            f'<image x="{OM + IM}" y="{OM + IM}" width="{cw}" height="{ch.size[1]}" href="data:image/png;base64,{b64}"/>'
            f'<g transform="translate(0,{ph + OM})">' + "".join(o) + "</g>")
if H > 1.25 * W: print(f"note: {W}x{H} is taller than 4:5 - shorten the standfirst or the chart")
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + body + "</svg>"
open(a.out[:-4] + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert"] + (["-h", str(a.long)] if a.long else []) + [a.out[:-4] + ".svg", "-o", a.out], check=True)
print("ok", a.out, f"{W}x{H}")
