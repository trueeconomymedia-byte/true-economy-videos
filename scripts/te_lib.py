#!/usr/bin/env python3
"""True Economy card library. Every card post is built on this so branding and the template stay identical.
Canvas 948x1300 = the safe zone (fills edge to edge) of the white card (title included) of the user's Canva card. Pure flat vector: paths only, text outlined, no opacity.

    from te_lib import *
    c = Card()
    c.title("How Nvidia makes", "money?", mark="Nvidia")         # serif title, yellow marker behind `mark`
    c.subtitle("Where each quarter's revenue goes · quarter to 26 July 2026")
    # c.top = first free y under the subtitle (KPI row / chart starts here), c.bottom = last y for the chart (footer sits below)
    with c.group("body"):          # static groups (title/body/anything) are drawn first, never move in the video
        c.rect(x, y, w, h, BLUE); c.text(x, y, "label", 20, INK, "sb"); c.ribbon(...); c.flag(cx, cy, r, "US")
    with c.group("labels"):        # group "labels" (or any name starting "top") is drawn ABOVE the animation layer
        ...
    c.footer("62¢ of every $1 of revenue became profit"); c.source("Source: ...")
    c.save("/mnt/user-data/outputs/<slug>.svg", anim={...})        # writes <slug>.svg (+ .anim.json for the video script)
Rules: keep b1=66 (headline touches the top), source line at H-4, footer at H-40 (Facebook feed crops top and bottom). Groups must be flat (no nested <g>)."""
import json, re, math, os
from fontTools.ttLib import TTFont
from fontTools.t1Lib import T1Font
from fontTools.agl import UV2AGL
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.basePen import NullPen

W, H = 948, int(os.environ.get("TE_CARD_H", "1300"))   # TE_CARD_H (user 6 Dec 2026): rebuild a card at another shape for a square or 1080x1200 post, so the border stays equal
RED, BLUE, YEL = "#D94437", "#3A6FC4", "#E8B83A"           # True Economy red / blue / yellow (gold #E8B83A from the user's reference, 9 Nov)
# TITLE HIGHLIGHT (user, 4 Dec 2026: "it can come across as an ad ... rather than focusing on the chart first", set "as a rule for now"):
# no gold block behind words in any headline. Gold stays for the key number / answer INSIDE the chart. To bring the highlight
# back, set TE_TITLE_MARK=1 in the environment (or change the default here); nothing else needs touching.
TITLE_MARK = os.environ.get("TE_TITLE_MARK", "0") == "1"
GREEN = "#2E8F6C"; GREEN_L = "#B5D9CB"           # teal-green (focal gain, WHITE text on it) + light teal (context, ink text). Stock Market Today keeps its own #6CBF3F
BLUE_D, BLUE_L, BLUE_XL = "#3A6FC4", "#B5CBE6", "#B5CBE6"
# EXPANDED PALETTE (user-approved 29 Nov 2026, for charts with many parts): the base colours above stay the base; these are tuned to sit on the paper.
NAVY, PLUM, ORANGE, ROSE, OLIVE = "#1F2F63", "#9C4A8C", "#DD7F2E", "#D4688F", "#8A9A46"
# PALETTE CHECK (user approved 5 Dec 2026): 8 clear colours = blue, red, green, gold, navy, light blue + MAGENTA PLUM #9C4A8C (replaces the old plum
# #84509F, which was too close to blue) + orange (never next to gold). ROSE and OLIVE are RETIRED (confusable with red/green/orange, worst for
# colour-blind viewers): the names stay defined for old data only, never pick them. Each colour also has a light and a dark strength:
FAMILIES = {"blue": ("#B5CBE6", "#3A6FC4", "#17458F"), "red": ("#EFA9A3", "#D94437", "#9F130E"), "green": ("#B5D9CB", "#2E8F6C", "#0B6348"),
            "gold": ("#F5E3B5", "#E8B83A", "#B48A0E"), "navy": ("#C3CFEC", "#1F2F63", "#0D1A45"), "plum": ("#E8C3E0", "#9C4A8C", "#6C2360"),
            "orange": ("#EFC9AB", "#DD7F2E", "#A65A0A")}      # (light, main, dark); more than 8 parts in one chart -> group the smallest into "Other" (taupe)
# TUNED PALETTE (user approved 16 Dec 2026, "tuned looks good"): the same seven families a touch warmer and softer so they sit cleanly on cream
# or white with a slightly retro feel. Red is UNCHANGED. Old -> new mains: blue #3670D0 -> #3A6FC4, green #249972 -> #2E8F6C, gold #F0C33A ->
# #E8B83A, navy #22387F -> #1F2F63, plum #A8479B -> #9C4A8C, orange #E58A2E -> #DD7F2E, light blue #B3CDEC -> #B5CBE6 (lights and darks moved to
# match). te_palette.py is the single list every Shorts card, A-F variation and no-rules draft picks from (python3 te_palette.py list / check).
MAROON = "#6B2B30"                                       # extra dark (16 Dec 2026): ONLY the darkest step of a heat scale / heat map, never a category colour
LINE = "#D5CDBD"                                         # grid / guide lines (a touch lighter than SAND so a faint line never reads as an "Other" bar)
TAUPE, SAND, RED_L = "#A3978A", "#D9CFBF", "#EFA9A3"      # taupe/sand = "rest of world" / "other" (never a cool grey); RED_L = light red tint
INK, GREY, PALE = "#111111", "#5A554B", "#EEEEEC"      # GREY is a warm dark grey (user 9 Nov); PALE is retired: do not use cool grey fills on the paper cards
X0, CW = 0, 948                                             # left margin, content width (right edge = 948)
IF = "/usr/share/fonts/opentype/inter/Inter-%s.otf"

def _assets():
    import os
    for d in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), "/tmp/tev/scripts/assets", "/tmp/assets"):
        if os.path.isdir(d) and os.path.exists(os.path.join(d, "Lora-Bold.ttf")): return d
    raise FileNotFoundError("assets folder (Lora fonts, te_E.png) not found: clone trueeconomymedia-byte/true-economy-videos to /tmp/tev")
class _F:
    def __init__(s, path, t1=False):
        s.t1 = t1
        if t1:
            f = T1Font(path); f.parse(); s.gs = f.getGlyphSet(); s.upem = 1000
        else:
            f = TTFont(path); s.f = f; s.gs = f.getGlyphSet(); s.cm = f.getBestCmap(); s.upem = f['head'].unitsPerEm
    def name(s, ch): return UV2AGL.get(ord(ch)) if s.t1 else s.cm.get(ord(ch))
    def adv(s, n):
        if n is None or n not in s.gs: return 0
        if s.t1:
            g = s.gs[n]; g.draw(NullPen()); return g.width
        return s.f['hmtx'][n][0]
fonts = {"b": _F(IF % "Bold"), "sb": _F(IF % "SemiBold"), "m": _F(IF % "Medium"), "xb": _F(IF % "ExtraBold"),
         "cb": _F(os.path.join(_assets(), "Lora-%s.ttf") % "Bold"),
         "ci": _F(os.path.join(_assets(), "Lora-%s.ttf") % "Italic")}     # cb = Lora Bold (serif titles, user 9 Nov), ci = Lora Italic regular weight (highlighted numbers)
# ---- TYPE STYLE (test 29 Nov): TE_TYPE="" keeps Inter for labels (current look); "textbook" = Lora serif everywhere
# (old-textbook feel; grey medium captions/sources in Lora italic); "hybrid" = Lora for words, Inter kept for figures.
TE_TYPE = os.environ.get("TE_TYPE", "textbook")   # default since 29 Nov (user approved); TE_TYPE=inter restores the old Inter labels
def _lora(n):
    p = os.path.join(_assets(), n)
    return _F(p) if os.path.exists(p) else fonts["cb"]
fonts.update({"tb": fonts["cb"], "tsb": _lora("Lora-SemiBold.ttf"), "tm": _lora("Lora-Medium.ttf"),
              "tmi": _lora("Lora-MediumItalic.ttf"), "tbi": _lora("Lora-BoldItalic.ttf")})
_TB = {"b": "tb", "xb": "tb", "sb": "tsb", "m": "tmi"}
# ---- CARD LOOK (user, 2 Dec 2026): "news" = Times-style serif everywhere (Liberation Serif, the metric twin of Times New Roman),
# plain two-line statement headline (no bar) with a FULL-height gold highlight on the key word, italic subtitle, extra room under the
# subtitle, and the black True Economy logo (circle + stacked "True / Economy") at the bottom right in line with the footer + source.
# Default for Daily Post (19:30) cards and Markets Daily non-stock cards. NOT used by the 5pm still charts (still_chart.py keeps its
# own look automatically) or Stock Market Today (make_mkts.py does not use te_lib). TE_LOOK=textbook restores the Lora look.
import sys as _sys
_LOOK_DEFAULT = "textbook" if os.path.basename(_sys.argv[0] if _sys.argv else "") in ("still_chart.py",) else "news"
LOOK = os.environ.get("TE_LOOK", _LOOK_DEFAULT)
def _lib(n):
    for d in (_assets(), "/usr/share/fonts/truetype/liberation"):
        if os.path.exists(os.path.join(d, n)): return _F(os.path.join(d, n))
    return None
if LOOK == "news":
    _LB, _LI, _LBI = _lib("LiberationSerif-Bold.ttf"), _lib("LiberationSerif-Italic.ttf"), _lib("LiberationSerif-BoldItalic.ttf")
    if _LB and _LI:
        for _k_ in ("cb", "tb", "tsb"): fonts[_k_] = _LB
        for _k_ in ("ci", "tmi", "tm"): fonts[_k_] = _LI
        if _LBI: fonts["tbi"] = _LBI
    else: LOOK = "textbook"
# ---- SERIES TITLE FONT (user, 5 Dec 2026): each series has its own approved title font (playbook/league/looks.json, scripts/look_check.py).
# TE_TITLE_FONT=<path to a static bold .ttf/.otf> swaps the TITLE face only (key "tt", used by Card.title); every label, number and the logo text keep their fonts.
_TF_ENV = os.environ.get("TE_TITLE_FONT")
fonts["tt"] = _F(_TF_ENV) if _TF_ENV and os.path.exists(_TF_ENV) else fonts["cb"]     # "tt" = the title face, used by Card.title only
# SERIES TEXT FONT (user, 6 Dec 2026: "when I pick a font for a series this is what I mean"): TE_TEXT_FONT_DIR=<scripts/assets/fonts/family/<Font>>
# (printed by look_check.py env) sets EVERY label, number, subtitle, note, footer and source to the series font family. The logo lettering ("cb", "zb") is untouched.
_TXT_DIR = os.environ.get("TE_TEXT_FONT_DIR")
if _TXT_DIR and os.path.exists(os.path.join(_TXT_DIR, "Bold.ttf")):
    _fam = {n: _F(os.path.join(_TXT_DIR, n + ".ttf")) for n in ("Bold", "SemiBold", "Medium", "Italic")}
    for _k_, _n_ in (("b", "Bold"), ("xb", "Bold"), ("tb", "Bold"), ("tbi", "Bold"), ("zbi", "Bold"), ("sb", "SemiBold"), ("tsb", "SemiBold"),
                     ("tm", "Medium"), ("m", "Italic"), ("tmi", "Italic"), ("ci", "Italic"), ("zi", "Italic")):
        fonts[_k_] = _fam[_n_]
LOGO_TIKTOK_R = 872     # right edge of the logo block in the VIDEO (TikTok's button column covers x > ~890 of the card)
_NUM = re.compile(r"[^A-Za-z]*\d[^A-Za-z]*(bn|tn|m|k|x|B|T|M|K|pts?|pp|yrs?|bps|YoY|a year)?[^A-Za-z]*")
def _k(fk, t):
    if TE_TYPE not in ("textbook", "hybrid") or fk not in _TB: return fk
    if TE_TYPE == "hybrid" and _NUM.fullmatch(t.strip() or "x"): return fk
    return _TB[fk]
def width(fk, t, size):
    fk = _k(fk, t); f = fonts[fk]; return sum(f.adv(f.name(c)) for c in t) * size / f.upem
def fit(fk, t, size, maxw):
    """largest size <= size so that t fits in maxw"""
    return min(size, maxw / max(width(fk, t, 1), 1e-6))
def solid(hexc, op, bg=(250, 250, 250)):
    if op == 1: return hexc
    c = [int(hexc[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(op * c[i] + (1 - op) * bg[i]) for i in range(3))
def money(v, cur="$"):
    return f"{cur}{v:,.1f}B" if v >= 1 else f"{cur}{v*1000:,.0f}M"

def _src_family():
    """the family the card's own source line uses, so the fixed footer does not change any text font (user 8 Dec 2026)"""
    d = os.environ.get("TE_TEXT_FONT_DIR")
    if d and os.path.isdir(d):
        try:
            from PIL import ImageFont
            for n in ("Medium.ttf", "Regular.ttf", "Bold.ttf"):
                if os.path.exists(os.path.join(d, n)): return ImageFont.truetype(os.path.join(d, n), 10).getname()[0]
        except Exception: pass
    return "Liberation Serif" if LOOK == "news" else "Lora"

class Card:
    def __init__(s):
        s.groups = {}; s.cur = None; s.top = 0; s.bottom = H - 80; s.anim = {}
        s._fv = os.environ.get("TE_FOOTER")                       # fixed footer (user 8 Dec 2026): reserve its row under the takeaway
        if s._fv: s.bottom = H - 128
    # --- groups
    class _G:
        def __init__(g, c, n): g.c, g.n = c, n
        def __enter__(g): g.prev = g.c.cur; g.c.cur = g.n; g.c.groups.setdefault(g.n, []); return g
        def __exit__(g, *a): g.c.cur = g.prev
    def group(s, name): return Card._G(s, name)
    def _o(s, x):
        assert s.cur, "draw inside `with c.group(name):`"
        s.groups[s.cur].append(x)
    # --- primitives
    def text(s, x, y, t, size, fill=INK, fk="b", anchor="l"):
        w = width(fk, t, size); fk = _k(fk, t); f = fonts[fk]
        if anchor == "r": x -= w
        elif anchor == "m": x -= w / 2
        k = size / f.upem; pen = SVGPathPen(f.gs); cx = x
        for ch in t:
            n = f.name(ch)
            if n in f.gs: f.gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
            cx += f.adv(n) * k
        s._o(f'<path d="{pen.getCommands()}" fill="{fill}"/>')
    def rect(s, x, y, w, h, fill, op=1, r=0):
        if not TITLE_MARK and s.cur == "title" and str(fill).upper() == YEL.upper(): return     # no gold highlight behind title words (user rule 4 Dec 2026)
        fill = solid(fill, op)
        if r:
            s._o(f'<path d="M{x+r:.1f},{y:.1f} H{x+w-r:.1f} Q{x+w:.1f},{y:.1f} {x+w:.1f},{y+r:.1f} V{y+h-r:.1f} Q{x+w:.1f},{y+h:.1f} {x+w-r:.1f},{y+h:.1f} H{x+r:.1f} Q{x:.1f},{y+h:.1f} {x:.1f},{y+h-r:.1f} V{y+r:.1f} Q{x:.1f},{y:.1f} {x+r:.1f},{y:.1f} Z" fill="{fill}"/>')
        else:
            s._o(f'<path d="M{x:.1f},{y:.1f} H{x+w:.1f} V{y+h:.1f} H{x:.1f} Z" fill="{fill}"/>')
    def circle(s, cx, cy, r, fill, stroke=None, sw=0):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s._o(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{st}/>')
    def rule(s, x1, x2, y, sw=1.6, fill=INK):
        """hairline printed rule (textbook table/figure rule)"""
        s.rect(min(x1, x2), y - sw / 2, abs(x2 - x1), sw, fill)
    def line(s, x1, y1, x2, y2, stroke, sw=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s._o(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def polyline(s, pts, stroke, sw=6, fill="none"):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        s._o(f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
    def polygon(s, pts, fill):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts); s._o(f'<polygon points="{p}" fill="{fill}"/>')
    def path(s, d, fill="none", stroke=None, sw=0):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s._o(f'<path d="{d}" fill="{fill}"{st}/>')
    def ribbon(s, xs, ys0, ys1, xd, yd0, yd1, fill, op, animate=True):
        """flow ribbon (Sankey band). animate=True registers it so the video can run money streaks along it."""
        if animate: s.anim.setdefault("flow", []).append([xs, ys0, ys1, xd, yd0, yd1, fill])
        xm = (xs + xd) / 2
        s._o(f'<path d="M{xs:.1f},{ys0:.1f} C{xm:.1f},{ys0:.1f} {xm:.1f},{yd0:.1f} {xd:.1f},{yd0:.1f} L{xd:.1f},{yd1:.1f} '
             f'C{xm:.1f},{yd1:.1f} {xm:.1f},{ys1:.1f} {xs:.1f},{ys1:.1f} Z" fill="{solid(fill, op)}"/>')
    def pulse(s, x, y, w, h, rgb, cycles=None, r=6):
        """register a rectangle that gently flashes in the video (tile flash like Stock Market Today). rgb = (r,g,b)."""
        s.anim.setdefault("pulse", []).append([x, y, w, h, list(rgb), cycles, r])
    def arrows(s, x, y, w, h, rgb=(255, 255, 255), n=28, alpha=0.55, size=13, shape="chevron", direction="up", avoid=None, cycles=None):
        """register a rectangle where n solid rounded UP-ARROWS flow constantly upward (video only; seamless loop). Positions, start heights, speeds (1 or 2 passes per loop)
        and sizes (+-25%) are random but fixed, spread evenly across the width. size = base size in canvas px; shape "chevron" (thin open ^, the preferred style, size ~13) or "arrow" (solid rounded arrow, size ~24). direction "up" for growth (green) or "down" for a fall (red); NEVER sideways. avoid = optional list of (x, y, w, h) text boxes: chevrons fade to ~10% near them so text on the block stays readable (pass the "toplabels" text box). Only use when it shows something that grew/is growing or fell/is falling. Use on the focal block instead of pulse. cycles = fixed passes per loop for every chevron (int); with equal cycles a taller block moves its chevrons faster, so chevron SPEED can encode a rate (country_vs_country duel)."""
        s.anim.setdefault("arrows", []).append([x, y, w, h, list(rgb), n, alpha, size, shape, direction, [list(a_) for a_ in (avoid or [])], cycles])
    _uid = 0
    def rough(s, x, y, w, h, fill, seed=0, level=0.55):
        """Slightly imperfect hand-printed bar / key square (user-approved option "A Subtle", 20 Nov 2026): faint waver on
        every edge, flat top, still pure vector. Use for EVERY bar, column and key square in bar/line chart Shorts."""
        if os.environ.get("TE_ROUGH", "0") != "1":     # 1 Dec 2026 (user): bars and key squares have normal STRAIGHT edges; TE_ROUGH=1 restores the old waver
            s._o(f'<path d="M{x:.2f},{y + h:.2f} L{x:.2f},{y:.2f} L{x + w:.2f},{y:.2f} L{x + w:.2f},{y + h:.2f} Z" fill="{solid(fill, 1)}"/>'); return
        import random as _r
        r = _r.Random(seed); a = min(1.4, max(0.25, min(h, w) * 0.045)) * level
        def edge(p0, p1, n):
            ph = [r.uniform(0, 6.28) for _ in range(3)]; out = []
            for i in range(n + 1):
                t = i / n; nx = p1[1] - p0[1]; ny = -(p1[0] - p0[0]); L = math.hypot(nx, ny) or 1
                d = a * (0.55 * math.sin(t * 6.28 * 1.3 + ph[0]) + 0.3 * math.sin(t * 6.28 * 3.7 + ph[1]) + 0.15 * math.sin(t * 6.28 * 9 + ph[2])) * math.sin(math.pi * t)
                d += r.uniform(-0.18, 0.18) * a
                out.append((p0[0] + (p1[0] - p0[0]) * t + nx / L * d, p0[1] + (p1[1] - p0[1]) * t + ny / L * d))
            return out
        P = [(x, y + h), (x, y), (x + w, y), (x + w, y + h)]
        pts = edge(P[0], P[1], max(8, int(h / 12))) + edge(P[1], P[2], 14)[1:] + edge(P[2], P[3], max(8, int(h / 12)))[1:]
        s._o('<path d="M' + " L".join(f"{px:.2f},{py:.2f}" for px, py in pts) + f' Z" fill="{solid(fill, 1)}"/>')
    def flag(s, cx, cy, r, code):
        """round flag icon. Known: US UK JP KR HK FR DE IT IE NL BE ES PL RU CH CN IN BR CA SE NO DK AU(approx none). Unknown code -> grey disc with the code."""
        Card._uid += 1; u = f"f{Card._uid}"; x0_, y0_, w_ = cx - r, cy - r, 2 * r
        o = [f'<clipPath id="{u}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#{u})">']
        def band(cols, vertical):
            n = len(cols)
            for i, c in enumerate(cols):
                if vertical: o.append(f'<rect x="{x0_ + i*w_/n:.1f}" y="{y0_}" width="{w_/n+0.5:.1f}" height="{w_}" fill="{c}"/>')
                else: o.append(f'<rect x="{x0_}" y="{y0_ + i*w_/n:.1f}" width="{w_}" height="{w_/n+0.5:.1f}" fill="{c}"/>')
        tri = {"FR": (["#1F3C88", "#FFFFFF", "#D22F27"], True), "IT": (["#2E8B57", "#FFFFFF", "#D22F27"], True),
               "IE": (["#169B62", "#FFFFFF", "#FF883E"], True), "BE": (["#111111", "#FAE042", "#D22F27"], True),
               "DE": (["#111111", "#DD0000", "#FFCE00"], False), "NL": (["#AE1C28", "#FFFFFF", "#21468B"], False),
               "RU": (["#FFFFFF", "#1C57A5", "#D52B1E"], False), "PL": (["#FFFFFF", "#DC143C"], False),
               "ES": (["#AA151B", "#F1BF00", "#AA151B"], False), "SE": (["#006AA7"], False), "NO": (["#BA0C2F"], False),
               "DK": (["#C8102E"], False), "CH": (["#D52B1E"], False), "CA": (["#D52B1E", "#FFFFFF", "#D52B1E"], True)}
        if code == "US":
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#FFFFFF"/>')
            for i in range(0, 7, 2): o.append(f'<rect x="{x0_}" y="{y0_+i*w_/7:.1f}" width="{w_}" height="{w_/7:.1f}" fill="#D22F27"/>')
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_*0.55:.1f}" height="{w_*4/7:.1f}" fill="#1F3C88"/>')
        elif code == "JP":
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#FFFFFF"/><circle cx="{cx}" cy="{cy}" r="{r*0.42:.1f}" fill="#D7243A"/>')
        elif code == "KR":
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#FFFFFF"/>'); rr = r * 0.42
            o.append(f'<path d="M{cx-rr:.1f},{cy} A{rr:.1f},{rr:.1f} 0 0 1 {cx+rr:.1f},{cy} A{rr/2:.1f},{rr/2:.1f} 0 0 1 {cx:.1f},{cy} A{rr/2:.1f},{rr/2:.1f} 0 0 0 {cx-rr:.1f},{cy} Z" fill="#D7243A"/>')
            o.append(f'<path d="M{cx+rr:.1f},{cy} A{rr:.1f},{rr:.1f} 0 0 1 {cx-rr:.1f},{cy} A{rr/2:.1f},{rr/2:.1f} 0 0 1 {cx:.1f},{cy} A{rr/2:.1f},{rr/2:.1f} 0 0 0 {cx+rr:.1f},{cy} Z" fill="#1F4E9E"/>')
        elif code == "UK":
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#1F3C88"/>')
            d1 = f"M{x0_},{y0_} L{x0_+w_},{y0_+w_} M{x0_+w_},{y0_} L{x0_},{y0_+w_}"; d2 = f"M{cx},{y0_} V{y0_+w_} M{x0_},{cy} H{x0_+w_}"
            o.append(f'<path d="{d1}" stroke="#FFFFFF" stroke-width="{w_*0.2:.1f}"/><path d="{d1}" stroke="#D22F27" stroke-width="{w_*0.07:.1f}"/>')
            o.append(f'<path d="{d2}" stroke="#FFFFFF" stroke-width="{w_*0.34:.1f}"/><path d="{d2}" stroke="#D22F27" stroke-width="{w_*0.2:.1f}"/>')
        elif code == "HK":
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#DE2910"/>')
            for k in range(5): o.append(f'<ellipse cx="{cx}" cy="{cy-r*0.3:.1f}" rx="{r*0.17:.1f}" ry="{r*0.3:.1f}" fill="#FFFFFF" transform="rotate({k*72} {cx} {cy})"/>')
        elif code == "CN":
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#DE2910"/>')
            pts = []; sx, sy, R = cx - r * 0.45, cy - r * 0.4, r * 0.34
            for i in range(10):
                a = -math.pi / 2 + i * math.pi / 5; rr = R if i % 2 == 0 else R * 0.4
                pts.append(f"{sx+rr*math.cos(a):.1f},{sy+rr*math.sin(a):.1f}")
            o.append(f'<polygon points="{" ".join(pts)}" fill="#FFDE00"/>')
        elif code == "IN":
            band(["#FF9933", "#FFFFFF", "#138808"], False); o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.2:.1f}" fill="none" stroke="#000080" stroke-width="2"/>')
        elif code == "BR":
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#009C3B"/>')
            o.append(f'<polygon points="{cx},{cy-r*0.7:.1f} {cx+r*0.85:.1f},{cy} {cx},{cy+r*0.7:.1f} {cx-r*0.85:.1f},{cy}" fill="#FFDF00"/><circle cx="{cx}" cy="{cy}" r="{r*0.33:.1f}" fill="#002776"/>')
        elif code in tri:
            cols, vert = tri[code]
            if code in ("SE", "NO", "DK", "CH"):   # cross flags
                o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="{cols[0]}"/>')
                cc = {"SE": "#FECC00", "NO": "#FFFFFF", "DK": "#FFFFFF", "CH": "#FFFFFF"}[code]
                o.append(f'<path d="M{cx-r*0.25:.1f},{y0_} V{y0_+w_} M{x0_},{cy} H{x0_+w_}" stroke="{cc}" stroke-width="{w_*0.18:.1f}"/>' if code != "CH" else f'<path d="M{cx},{cy-r*0.55:.1f} V{cy+r*0.55:.1f} M{cx-r*0.55:.1f},{cy} H{cx+r*0.55:.1f}" stroke="#FFFFFF" stroke-width="{w_*0.2:.1f}"/>')
            else: band(cols, vert)
        else:
            o.append(f'<rect x="{x0_}" y="{y0_}" width="{w_}" height="{w_}" fill="#DDDDDD"/>')
        o.append('</g>')
        if code not in ("US","UK","JP","KR","HK","CN","IN","BR") and code not in tri:
            s._o("".join(o)); s.text(cx, cy + r * 0.28, code, r * 0.8, INK, "b", "m")
        else:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#00000022" stroke-width="1.5"/>'); s._o("".join(o))
    def alluvial(s, cols, series, x_left, x_right, y_top, y_bottom, colors, flags=None, node_w=16, gap=4, fmt=None,
                 label_cols=(0, -1), animate=True, op=0.9, small=14):
        """Wave / bump-ribbon chart: ranked stacks at each time column joined by smooth S-curve ribbons whose width = value.
        cols = ["1980","2000","2025"]; series = {"US":[2.9,10.3,30.6], ...} (None = absent in that column); colors = {"US": "#3A6FC4", ...};
        flags = {"US":"US"}; fmt = lambda v: f"${v:.1f}T". Stacks are bottom-aligned, largest on top, same scale for every column.
        Draw inside `with c.group("body")`; labels are drawn in the same group. Returns {name:[(x,y0,y1),...]} node geometry."""
        n = len(cols); xs = [x_left + (x_right - x_left - node_w) * i / (n - 1) for i in range(n)]
        fmt = fmt or (lambda v: f"{v:g}")
        tot = [sum((v[i] or 0) for v in series.values()) for i in range(n)]
        cnt = [sum(1 for v in series.values() if v[i]) for i in range(n)]
        k = min((y_bottom - y_top - gap * (cnt[i] - 1)) / tot[i] for i in range(n) if tot[i])
        geo = {nm: [None] * n for nm in series}
        for i in range(n):
            order = sorted([nm for nm in series if series[nm][i]], key=lambda nm: -series[nm][i])
            y = y_bottom - (sum(series[nm][i] for nm in order) * k + gap * (len(order) - 1))
            for nm in order:
                h = series[nm][i] * k; geo[nm][i] = (xs[i], y, y + h); y += h + gap
        for i in range(n - 1):                      # ribbons first (under the nodes)
            for nm in series:
                a, b = geo[nm][i], geo[nm][i + 1]
                if a and b: s.ribbon(a[0] + node_w, a[1], a[2], b[0], b[1], b[2], colors[nm], op, animate)
        for nm in series:                           # nodes
            for g in geo[nm]:
                if g: s.rect(g[0], g[1], node_w, g[2] - g[1], colors[nm])
        for ci in label_cols:                       # labels at first / last column, fanned upward so they never collide
            i = ci % n; left = (i == 0)
            items = sorted([[(geo[nm][i][1] + geo[nm][i][2]) / 2, nm] for nm in series if geo[nm][i]], key=lambda t: -t[0])
            prev = None
            for it in items:                        # bottom-up: each label sits at least `need` px above the one below
                nm = it[1]; big = (geo[nm][i][2] - geo[nm][i][1]) > 44; need = 46 if big else 24
                cy = it[0] if prev is None else min(it[0], prev - need)
                cy = min(cy, y_bottom - 6) if prev is None else cy
                it.append(cy); it.append(big); prev = cy
            for cy0, nm, cy, big in items:
                v = series[nm][i]; fs = 26 if big else small + 4
                x = xs[i] - 10 if left else xs[i] + node_w + 10; an = "r" if left else "l"
                if flags and nm in flags:
                    s.flag(x + (-14 if left else 14), cy, 14 if big else 10, flags[nm]); x += -34 if left else 34
                if big:
                    s.text(x, cy - 2, nm, fs, INK, "b", an); s.text(x, cy + fs * 0.85, fmt(v), fs * 0.72, GREY, "sb", an)
                else:                                # small node: one line "name  value"
                    vt = fmt(v); wv = width("sb", vt, fs * 0.8)
                    if left: s.text(x, cy + 6, vt, fs * 0.8, GREY, "sb", "r"); s.text(x - wv - 8, cy + 6, nm, fs, INK, "b", "r")
                    else: s.text(x, cy + 6, nm, fs, INK, "b", "l"); s.text(x + width("b", nm, fs) + 8, cy + 6, vt, fs * 0.8, GREY, "sb", "l")
        for i in range(1, n - 1):                   # middle columns: value only, on the node
            for nm in series:
                g = geo[nm][i]
                if g and (g[2] - g[1]) > 22: s.text(g[0] + node_w + 8, (g[1] + g[2]) / 2 + 6, fmt(series[nm][i]), 17, INK, "sb")
        for i, cl in enumerate(cols):               # column headings
            s.text(xs[i] + (node_w if i == 0 else 0) / 2 + (0 if i < n - 1 else node_w), y_top - 14, cl, 34, INK, "cb", "l" if i == 0 else ("r" if i == n - 1 else "m"))
        return geo

    # --- template pieces (fixed positions: do not move)
    def title(s, line1, line2=None, mark=None, accent="short"):
        """Serif title ALWAYS on two lines, with the black bar on its left (new template). `mark` = substring that gets the yellow marker. `accent` = colour of the short bar beside the FIRST line: "blue" (default), "red" (only for a loss/miss/problem story) or "ink" (when the chart is mostly blue) or "none" (no bar, headline flush left, slightly larger).
        If only line1 is given it is split into two balanced lines automatically. Choose wording so both lines are of similar length. b1=66 is fixed.
        LOOK "news" (default since 2 Dec 2026): plain two-line serif statement, max 60 units, no bar (accent ignored), full-height gold highlight on `mark`."""
        if not line2:
            ws = line1.split(); best = None
            for i in range(1, len(ws)):
                a_, b_ = " ".join(ws[:i]), " ".join(ws[i:]); d_ = abs(width("tt", a_, 1) - width("tt", b_, 1))
                if best is None or d_ < best[0]: best = (d_, a_, b_)
            assert best, "title needs at least two words (or give line1 and line2)"
            _, line1, line2 = best
        if LOOK == "news":
            size = min(60.0, 948 / width("tt", line1, 1), 948 / width("tt", line2, 1)); b1 = math.ceil(size * 0.76) + 4; pitch = size * 1.05
            with s.group("title"):
                if mark:
                    for ln, by in ((line1, b1), (line2, b1 + pitch)):
                        if ln and mark in ln:
                            i = ln.index(mark); wp = width("tt", ln[:i], size); wn = width("tt", mark, size)
                            s.rect(X0 + wp - 6, by - size * 0.74, wn + 12, size * 0.96, YEL, 1, 3)    # full-height gold highlight (user 2 Dec)
                            break
                s.text(X0, b1, line1, size, INK, "tt"); s.text(X0, b1 + pitch, line2, size, INK, "tt")
            s._ty = b1 + pitch; return
        num = bool(mark and re.fullmatch(r"[£$€+\-−–]?\d[\d,.]*\s?(%|bn|tn|m|k|x)?", mark.strip()))   # highlighted number -> italic, not bold
        if accent not in ("short", "tall", "none"): accent = "short"     # only 3 options (user 9 Nov): short one-line black bar, tall two-line black bar, none
        TX = 0 if accent == "none" else 38        # "none" = no bar, headline flush left on the chart edge
        size = min(92.0, (948 - TX) / width("tt", line1, 1), (948 - TX) / width("tt", line2, 1))
        asc = 0.84 if "$" in (line1 + line2) else 0.76           # tallest Lora Bold glyph (ascender / $ sign) in em
        b1 = max(66, math.ceil(size * asc) + 3); pitch = size * 0.93   # baseline low enough that nothing is cut off at the top of the canvas (fixed 9 Nov)
        with s.group("title"):
            if accent == "short": s.rect(X0, b1 - size * 0.70, 12, size * 0.70, INK)                 # short black bar beside line 1 only
            elif accent == "tall": s.rect(X0, b1 - size * 0.70, 12, size * 0.70 + pitch, INK)         # black bar spanning both lines
            if mark:
                for ln, by in ((line1, b1), (line2, b1 + pitch)):
                    if ln and mark in ln:
                        i = ln.index(mark); wp = width("tt", ln[:i], size); mk = "ci" if num else "tt"; wn = width(mk, mark, size)
                        s.rect(X0 + TX + wp - 6, by - size * 0.25, wn + 12, size * 0.40, YEL, 1, 3)   # marker band across the lower part of the word (user 9 Nov)
            for ln, by in ((line1, b1), (line2, b1 + pitch)):
                if num and mark and mark in ln:      # highlighted NUMBER: regular-weight italic (user rule, 7 Nov)
                    i = ln.index(mark); wp = width("tt", ln[:i], size); wn = width("ci", mark, size)
                    s.text(X0 + TX, by, ln[:i], size, INK, "tt"); s.text(X0 + TX + wp, by, mark, size, INK, "ci")
                    s.text(X0 + TX + wp + wn, by, ln[i + len(mark):], size, INK, "tt")
                else: s.text(X0 + TX, by, ln, size, INK, "tt")
        s._ty = b1 + pitch
    def subtitle(s, t):
        if LOOK == "news":                # italic subtitle right under the headline; extra room below it (user 2 Dec: key was too close)
            with s.group("title"): s.text(X0, s._ty + 40, t, fit("m", t, 24, CW), GREY, "m")
            s.top = s._ty + 40 + 100; return
        with s.group("title"): s.text(X0, s._ty + 52, t, 24, GREY, "m")
        s.top = s._ty + 52 + 70           # first y below the subtitle for KPI row / chart
    def footer(s, t):
        if getattr(s, "_fv", None):                                      # fixed footer: takeaway full width, above the footer row
            s._fs = fit("b", t, 30, CW)
            with s.group("footer"): s.text(X0, H - 88, t, s._fs, INK, "b")
            return
        s._fs = fit("b", t, 30, CW - (170 if LOOK == "news" else 0))      # news look: leave room for the logo at the bottom right
        with s.group("footer"): s.text(X0, H - 40, t, s._fs, INK, "b")
    def source(s, t):
        s._src = t
        if getattr(s, "_fv", None): return                                 # drawn by the fixed footer in save()
        with s.group("source"): s.text(X0, H - 4, t, fit("m", t, 15, CW), GREY, "m")
    def kpi_row(s, items, y=None, hi=3):
        """4 KPI boxes: items = [(label, value_text, sub_text)...]; box index `hi` is yellow. Returns bottom y."""
        y = s.top if y is None else y; n = len(items); gap = 14; bw = (CW - gap * (n - 1)) / n
        with s.group("kpis"):
            for i, (lab, val, sub) in enumerate(items):
                bx = X0 + i * (bw + gap); col = YEL if i == hi else PALE
                s.text(bx + bw / 2, y, lab, 19, INK, "sb", "m")
                if i == hi: s.rect(bx, y + 14, bw, 92, YEL, 1, 4)        # gold box only on the highlighted figure; the others sit straight on the paper (user 9 Nov)
                s.text(bx + bw / 2, y + 62, val, fit("b", val, 34, bw - 16), INK, "b", "m")
                s.text(bx + bw / 2, y + 90, sub, 16, INK if col == YEL else "#2A62AE", "sb", "m")
        return y + 14 + 92
    def svg(s):
        body = ""
        for n, items in s.groups.items(): body += f'<g id="{n}">' + "\n".join(items) + "\n</g>\n"
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}">\n' + body + "</svg>\n"
    def _logo(s, right):
        """black True Economy logo (circle + stacked True / Economy) spanning the footer cap top to the source baseline"""
        import base64
        try:
            from PIL import Image as _Im; import numpy as _np
            lp = os.path.join(_assets(), "te_logo_circle.png"); A = _np.asarray(_Im.open(lp).convert("RGBA")).astype(float)
            m = (A[..., 3] > 200) & (A[..., :3].mean(2) > 128); ys = _np.where(m.any(1))[0]
            ehf, eyo = (ys[-1] + 1 - ys[0]) / A.shape[0], ((ys[0] + ys[-1] + 1) / 2 - A.shape[0] / 2) / A.shape[0]
        except Exception: return []
        D = 36 + 0.66 * getattr(s, "_fs", 30); gap = 7; ts = D * ehf / (0.655 + 0.98); lh = ts * 0.98
        tw = max(width("cb", w_, ts) for w_ in ("True", "Economy")); x0 = right - (D + gap + tw); cy = H - 4 - D / 2
        y1 = cy + eyo * D - (0.655 * ts + lh) / 2 + 0.655 * ts
        keep = s.cur; s.groups["logo"] = []; s.cur = "logo"
        try:
            import te_logo as _tl                                                # new default logo, TE lockup (user 8 Dec 2026)
            if _tl.LOCKUP: s._o(_tl.lockup(right, cy - D / 2 + 0.07 * D, 0.86 * D)); s.cur = keep; return
        except Exception: pass
        s._o(f'<image x="{x0:.1f}" y="{cy - D / 2:.1f}" width="{D:.1f}" height="{D:.1f}" href="data:image/png;base64,{base64.b64encode(open(lp, "rb").read()).decode()}"/>')
        s.text(x0 + D + gap, y1, "True", ts, INK, "cb"); s.text(x0 + D + gap, y1 + lh, "Economy", ts, INK, "cb"); s.cur = keep
    def save(s, path, anim=None, logo=True):
        """LOOK news: writes <slug>.svg with the logo pulled in to clear TikTok's buttons (used for the VIDEO) and <slug>-feed.svg
        with the logo on the card's right edge (used ONLY for the Instagram/Facebook still pictures)."""
        a = dict(s.anim); a.update(anim or {})
        fv = os.environ.get("TE_FOOTER")
        if fv and logo and getattr(s, "_src", None):   # one of the four fixed footers (user 8 Dec 2026, te_footer.py): source + TE lockup
            import te_footer
            s.groups["source"] = []; keep = s.cur; s.cur = "logo"
            for right, out_path in ((948, path.replace(".svg", "-feed.svg")), (LOGO_TIKTOK_R, path)):
                s.groups["logo"] = []
                svg_, _t = te_footer.footer(fv, X0, right, H - 2, s._src, h=44, size=15, ink=INK, muted=GREY, font=_src_family(),
                                            italic=True, bleed_right=948)
                s._o(svg_); open(out_path, "w").write(s.svg())
            s.cur = keep
            json.dump(a, open(path.replace(".svg", ".anim.json"), "w"))
            if "flow" in a: json.dump(a["flow"], open(path.replace(".svg", ".ribbons.json"), "w"))
            print("wrote", path, "anim:", list(a), "footer:", fv); return
        if LOOK == "news" and logo:
            s._logo(948); open(path.replace(".svg", "-feed.svg"), "w").write(s.svg())
            s._logo(LOGO_TIKTOK_R)
        open(path, "w").write(s.svg())
        json.dump(a, open(path.replace(".svg", ".anim.json"), "w"))
        if "flow" in a: json.dump(a["flow"], open(path.replace(".svg", ".ribbons.json"), "w"))
        print("wrote", path, "anim:", list(a))
