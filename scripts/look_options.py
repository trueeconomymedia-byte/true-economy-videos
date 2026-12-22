#!/usr/bin/env python3
"""True Economy look options (user, 5 Dec 2026; cut to THREE, A-C, on 6 Dec 2026): with every queued post, show THREE other looks of the same card as stills, A to F,
so the user can reply with a letter and have that look posted instead. The data, wording and numbers never change.

  look_options.py make CHART.svg OUTPREFIX [--moving] [--lock "#hex,#hex"] [--free-red] [--seed N] [--title "the title words" --sub "the subtitle"] [--title-font F.ttf]
      -> OUTPREFIX-opt-A.svg ... -opt-F.svg (+ .anim.json when the card has one), OUTPREFIX-options.png (the sheet to send),
         OUTPREFIX-options.json (what each letter changes)
  make ... --pick-first: the run's FIRST valid look becomes option P = the look that is POSTED (apply OUTPREFIX P ...); the sheet shows the other six, A to F
  look_options.py merge OUT PRE:A,C:note PRE2:B:note ...   -> one sheet from several make runs (the same card REBUILT with other bar widths / axis styles)
  look_options.py fblogo CARD.svg OUT.svg [--seed N]       -> the Facebook picture's own logo: another free corner and size, or left out
  look_options.py apply OUTPREFIX LETTER DEST.svg [--log LOG --series ID]
      -> copies that option over DEST.svg (+ DEST.anim.json) and prints the env the video step needs (TE_BG_RGB=..., TE_SOLID=...)

Each option is one of the named LOOKS in RECIPES (Poster, Classic, Gallery, Headline, Masthead ...): a considered way of presenting
the card, not a random mix. A look sets: the title (two lines, smaller, or STACKED big in three or four lines when --title is given
and there is room; the main title ALWAYS stays above the chart), where the takeaway line sits, chart size (88-100%) and place, the
logo (a corner of the safe zone, or OUTSIDE the safe zone above or below the card), the background (current cream up to white,
never darker; paper texture only with --moving) and a colour scheme (te_lib.FAMILIES, approved 5 Dec 2026).
Colour rules: red and its tints are never touched and never used as a scheme's family (red = the gap / the problem) unless --free-red;
every hex in --lock keeps its colour (country and thing colours: China red, US blue ...); ink, greys and taupe are never touched.
NEW EVERY TIME (user, 5 Dec 2026): the run DESIGNS its own six looks for the chart in front of it and passes them with --spec looks.json
(a list of looks, see playbook/feedback.md for the fields); this tool checks each one (nothing overlaps, everything fits, colour and
background rules) and says why it rejects one. The built-in RECIPES are examples and the fallback only. --log playbook/league/look_log.jsonl
--series <id> makes sure no look repeats one used in the last 60 posts.
Works on the finished card SVG (groups title / footer / source / logo, everything else = the chart), so it covers every card series.
Not covered here (they live inside each chart template): bar width, axis style, element order."""
import random, sys, os, re, json, subprocess, random, shutil, itertools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
W, H = 948, 1300
FAM = {"blue": ("#B5CBE6", "#3A6FC4", "#17458F"), "red": ("#EFA9A3", "#D94437", "#9F130E"), "green": ("#B5D9CB", "#2E8F6C", "#0B6348"),
       "gold": ("#F5E3B5", "#E8B83A", "#B48A0E"), "navy": ("#C3CFEC", "#1F2F63", "#0D1A45"), "plum": ("#E8C3E0", "#9C4A8C", "#6C2360"),
       "orange": ("#EFC9AB", "#DD7F2E", "#A65A0A")}
OLD = {"#84509F": "plum", "#D4688F": "plum", "#8A9A46": "green"}                 # retired colours still found in older cards
KNOWN = {h.upper(): (f, i) for f, t in FAM.items() for i, h in enumerate(t)}
# 16 Dec 2026: the palette was tuned (te_lib.py). Cards drawn before that still carry the old hexes, so they stay recognised as the same family/strength.
_PRE = {"blue": ("#B3CDEC", "#3670D0", "#0F4498"), "green": ("#B2DCCE", "#249972", "#006A49"), "gold": ("#F7E5B6", "#F0C33A", "#BC9400"),
        "navy": ("#C2D1F4", "#22387F", "#0E1D5C"), "plum": ("#EDC1E4", "#A8479B", "#751D6B"), "orange": ("#F0C8A8", "#E58A2E", "#AE5F00")}
KNOWN.update({h.upper(): (f, i) for f, t in _PRE.items() for i, h in enumerate(t) if h.upper() not in KNOWN})
BGS = {"cream": (251, 249, 240), "light cream": (253, 251, 246), "white": (255, 255, 255)}
def _lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def _gam(c): c = max(0.0, min(1.0, c)); return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
def _oklab(h):
    r, g, b = [_lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)]
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3); m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3); s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)
def _hex(L, a, b):
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3; m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3; s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return "#%02X%02X%02X" % tuple(round(_gam(c) * 255) for c in (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s, -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s))
def _mix(h1, h2, t): a, b = _oklab(h1), _oklab(h2); return _hex(*[a[i] + (b[i] - a[i]) * t for i in range(3)])
def ramp(fam, k):
    """k colours of one family, dark to light (k = 1 -> the main colour; never lighter than the family's light tint)."""
    lt, mn, dk = FAM[fam]
    if k <= 1: return [mn]
    if k == 2: return [mn, lt]
    return [_mix(dk, lt, i / (k - 1)) for i in range(k)]
def with_tints(mp, seen, cols):
    """also move the card's own pre-mixed tints (a pale ribbon of a colour) along with the colour they belong to"""
    import math
    if not mp: return mp
    out = dict(mp); hue = lambda h: math.atan2(_oklab(h)[2], _oklab(h)[1]); chroma = lambda h: math.hypot(_oklab(h)[1], _oklab(h)[2])
    for h in seen:
        if h in OLD or h in out or chroma(h) < 0.012: continue           # palette tints (e.g. #CFDFF2) may move too, but only as real tints (below)
        # only a real TINT of a recolourable colour moves (the colour mixed with white). Fixed 6 Dec 2026: the old hue match also
        # recoloured tints of LOCKED colours (India's #84A7E1 ribbon of locked #3A6FC4) and flag blues (#000080, #0057B7 ...).
        def tint(hx, b):
            c = [int(hx[i:i + 2], 16) for i in (1, 3, 5)]; bb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
            ts = [(c[i] - bb[i]) / max(1, 255 - bb[i]) for i in range(3)]
            return (sum(ts) / 3) if max(ts) - min(ts) < 0.06 and -0.02 <= min(ts) and max(ts) <= 0.97 else None
        best = next((c for c in cols if c in mp and tint(h, c) is not None), None)
        if best is None: continue
        if any(tint(h, k) is not None and abs(tint(h, k)) < abs(tint(h, best)) for k in list(KNOWN) + list(seen) if k not in cols and k != h): continue
        Lh, Lb, (Lt, at, bt) = _oklab(h)[0], _oklab(best)[0], _oklab(mp[best]); r = chroma(h) / max(chroma(best), 1e-6)
        out[h] = _hex(min(0.95, max(0.2, Lh + (Lt - Lb) * 0.6)), at * r, bt * r)
    return out
GROUP = re.compile(r'<g id="(\w+)">(.*?)\n</g>', re.S)
def raster(body, scale=1):
    open("/tmp/_lo.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W * scale}" height="{H * scale}">{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", str(W * scale), "/tmp/_lo.svg", "-o", "/tmp/_lo.png"], check=True)
    return Image.open("/tmp/_lo.png").convert("RGBA")
def bbox(mask):
    ys = np.where(mask.any(1))[0]; xs = np.where(mask.any(0))[0]
    return None if not len(xs) else (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1)
def placed(mask, bb, s, nx, ny):
    """the group's mask after scaling by s about its own box and moving the box's top-left corner to (nx, ny)"""
    out = np.zeros((H, W), bool)
    if bb is None: return out, True
    crop = Image.fromarray((mask[bb[1]:bb[3], bb[0]:bb[2]] * 255).astype(np.uint8))
    w, h = max(1, round(crop.width * s)), max(1, round(crop.height * s))
    c = np.asarray(crop.resize((w, h), Image.BILINEAR)) > 60; x, y = round(nx), round(ny)
    if x < 0 or y < 0 or x + w > W or y + h > H: return out, False
    out[y:y + h, x:x + w] = c; return out, True
def grow(m, px=10):
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * px + 1))) > 0
def recolour(text, mp):
    return re.sub(r"#[0-9A-Fa-f]{6}\b", lambda m: mp.get(m.group(0).upper(), m.group(0)), text) if mp else text
def scheme_map(cols, kind, fam, accent, rot):
    """cols = the chart's re-colourable colours in order of first appearance -> {old: new}"""
    n = len(cols)
    if kind == "keep" or n == 0: return {}
    if kind == "family":                                           # one family dark to light, one accent on the leader
        tgt = ([FAM[accent][1]] + ramp(fam, n - 1)) if n > 1 else [FAM[fam][1]]
    elif kind == "two":                                            # two families: first half / second half
        a = (n + 1) // 2; tgt = ramp(fam, a) + ramp(accent, n - a)
    elif kind == "mono":                                           # one family only, darkest first (user 6 Dec 14:58: more experimental colour)
        tgt = ramp(fam, n)
    elif kind == "deep":                                           # every re-colourable colour in the DARK strength of rotating families
        tgt = [FAM[rot[i % len(rot)]][2] for i in range(n)]
    elif kind == "pair":                                           # two families alternating item by item
        tgt = [FAM[fam if i % 2 == 0 else accent][1 if KNOWN.get(c, (None, 1))[1] == 1 else 0] for i, c in enumerate(cols)]
    else:                                                          # "lead": different clear colours lead, same strength as the original
        order = [f for f in rot]; tgt = []
        for i, c in enumerate(cols):
            f0, st = KNOWN.get(c, (None, 1)); tgt.append(FAM[order[i % len(order)]][st if st in (0, 1, 2) else 1])
    return {c: t for c, t in zip(cols, tgt) if c != t}
def typeset(lines, size, font, fill, x0, y0, pitch):
    """outlined text (same method as te_lib): one path per line, baseline of line i at y0 + i * pitch"""
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = TTFont(font); gs = f.getGlyphSet(); cm = f.getBestCmap(); k = size / f["head"].unitsPerEm; out = []
    for i, ln in enumerate(lines):
        pen = SVGPathPen(gs); cx = x0
        for ch in ln:
            n = cm.get(ord(ch))
            if n: gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y0 + i * pitch))); cx += f["hmtx"][n][0] * k
        out.append(f'<path d="{pen.getCommands()}" fill="{fill}"/>')
    return "".join(out)
def text_w(t, font):
    from fontTools.ttLib import TTFont
    f = _FC.setdefault(font, TTFont(font)); cm = f.getBestCmap(); return sum(f["hmtx"][cm[ord(c)]][0] for c in t if ord(c) in cm) / f["head"].unitsPerEm
_FC = {}
def wrap_words(text, n, font):
    """split into n lines with the most even widths"""
    ws = text.split(); best = None
    if len(ws) < n: return None
    for cuts in itertools.combinations(range(1, len(ws)), n - 1):
        parts = [" ".join(ws[i:j]) for i, j in zip((0,) + cuts, cuts + (len(ws),))]; wd = [text_w(p_, font) for p_ in parts]
        sc = max(wd) + 0.15 * (max(wd) - min(wd))
        if best is None or sc < best[0]: best = (sc, parts)
    return best[1]
# The looks: each one is a considered way of presenting the card, not a random mix (user, 5 Dec 2026: "each of the sheets should be
# finding a potential aesthetic way of presenting the post"). (name, title, takeaway, logo, chart sizes to try, align, vertical, background, texture when moving)
RECIPES = [("Poster", "stacked", "under chart", "out top left", (1.0, 0.94, 0.88), "left", "low", "white", False),
           ("Classic", "two lines", "under title", "bottom right", (1.0, 0.94), "left", "balanced", "cream", True),
           ("Gallery", "smaller", "under chart", "out bottom centre", (0.88,), "centre", "balanced", "white", False),
           ("Headline", "stacked", "under title", "bottom right", (1.0, 0.94, 0.88), "right", "low", "light cream", False),
           ("Masthead", "two lines", "under chart", "out top centre", (1.0, 0.94), "left", "balanced", "light cream", False),
           ("Right rail", "smaller", "under title", "bottom left", (0.94, 0.88), "right", "balanced", "white", True),
           ("Stacked classic", "stacked", "under chart", "bottom right", (1.0, 0.94, 0.88), "left", "balanced", "cream", True),
           ("Corner mark", "smaller", "under chart", "top right", (0.94, 0.88), "centre", "balanced", "light cream", False),
           ("Low and wide", "two lines", "under title", "top right", (1.0, 0.94), "left", "low", "cream", False),
           ("Top mark", "smaller", "under title", "out top left", (1.0, 0.94), "left", "balanced", "white", False),
           ("Footer mark", "two lines", "under title", "out bottom centre", (1.0, 0.94), "left", "balanced", "cream", True),
           ("Tight", "two lines", "under chart", "bottom right", (0.94,), "centre", "balanced", "white", False),
           ("Airy", "smaller", "under chart", "bottom right", (0.88,), "right", "balanced", "light cream", False),
           ("Lifted", "smaller", "under title", "bottom right", (1.0, 0.94), "left", "high", "white", True),
           ("Grounded", "two lines", "under chart", "bottom right", (0.9,), "left", "low", "cream", False)]
OUT_LOGO = {"out top left": lambda lw, lh: (66, 236), "out top centre": lambda lw, lh: ((1080 - lw) / 2, 236), "out bottom centre": lambda lw, lh: ((1080 - lw) / 2, 1650)}   # frame px (1080x1920): OUTSIDE the safe zone, allowed as an option (user 5 Dec)
def as_look(r):
    if isinstance(r, dict): return r
    return {"name": r[0], "title": r[1], "takeaway": r[2], "logo": r[3], "sizes": list(r[4]), "align": r[5], "vertical": r[6], "background": r[7], "texture": r[8]}
def sig(o):
    return "|".join(str(o.get(k)) for k in ("title", "takeaway", "logo", "chart size", "chart place", "colours", "background"))
NOPT = int(os.environ.get("TE_LOOK_OPTIONS", "6"))   # options on the sheet (user 6 Dec 2026 14:41: back, SIX options A-F, shown as FACEBOOK pictures)
FBSHEET = os.environ.get("TE_LOOK_FB", "1") == "1"    # tiles drawn as the 1080x1350 Facebook picture (equal 20-100 px border), not the 9:16 video
def make(svg_path, pre, moving, lock, free_red, seed, title=None, sub=None, tfont=None, spec=None, log=None, series=None, pick=False):
    svg = open(svg_path).read(); groups = dict(GROUP.findall(svg))
    global H; _vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    if _vb: H = int(float(_vb.group(2)))                                  # cards rebuilt at another shape (TE_CARD_H) keep their own height
    FIX = [g for g in ("title", "footer", "source", "logo") if g in groups]; CH = [g for g in groups if g not in FIX]
    if "title" not in groups or not CH: print("no title/chart groups: no options for this card"); return 3
    M = {g: np.asarray(raster(f"<g>{groups[g]}</g>"))[..., 3] > 8 for g in FIX}
    M["chart"] = np.asarray(raster("".join(f"<g>{groups[g]}</g>" for g in CH)))[..., 3] > 8
    B = {k: bbox(v) for k, v in M.items()}
    anim_p = svg_path.replace(".svg", ".anim.json"); anim = json.load(open(anim_p)) if os.path.exists(anim_p) else None
    rib_p = svg_path.replace(".svg", ".ribbons.json")
    if anim is not None and "flow" not in anim and os.path.exists(rib_p): anim["flow"] = json.load(open(rib_p))
    T, F, S, L, C = (B.get(k) for k in ("title", "footer", "source", "logo", "chart"))
    # ---- stacked title (needs the words: --title "line one|line two" [--sub "..."])
    stacked = None
    if title:
        A_ = os.path.join(HERE, "assets"); tf = tfont or os.environ.get("TE_TITLE_FONT") or os.path.join(A_, "fonts", "headline", "PTSerif-Bold.ttf"); itf = os.path.join(A_, "LiberationSerif-Italic.ttf")
        words = title.replace("|", " ")
        for n in (3, 4):
            lines = wrap_words(words, n, tf)
            if not lines: continue
            size = min(86.0, 610 / max(text_w(l_, tf) for l_ in lines))
            if size < 56: continue
            pitch = size * 1.04; y0 = T[1] + size * 0.74; body = typeset(lines, size, tf, "#111111", T[0], y0, pitch); yb = y0 + (n - 1) * pitch
            if sub:
                bw = max(text_w(l_, tf) for l_ in lines) * size; sl = None
                for k in (1, 2, 3):
                    sl = wrap_words(sub, k, itf)
                    if sl and max(text_w(x_, itf) for x_ in sl) * 25 <= max(bw, 420): break
                body += typeset(sl, 25, itf, "#5A554B", T[0], yb + 44, 31)
            mk = np.asarray(raster(f"<g>{body}</g>"))[..., 3] > 8; stacked = (body, mk, bbox(mk), n); break
    # ---- full-width title (user 7 Dec 2026 20:25: "title span the whole width ... works best for square or landscape"; needs --title words)
    wide = None; wide_c = None
    def _tsc(lines, size, font, fill, y0, pitch, span, centre):   # typeset, each line centred in the span when centre
        if not centre: return typeset(lines, size, font, fill, T[0], y0, pitch)
        return "".join(typeset([l_], size, font, fill, T[0] + (span - text_w(l_, font) * size) / 2, y0 + i_ * pitch, pitch) for i_, l_ in enumerate(lines))
    if title:
        A_ = os.path.join(HERE, "assets"); tf = tfont or os.environ.get("TE_TITLE_FONT") or os.path.join(A_, "fonts", "headline", "PTSerif-Bold.ttf"); itf = os.path.join(A_, "LiberationSerif-Italic.ttf")
        words = title.replace("|", " "); span = W - 2 * T[0]
        for n in (1, 2):
            lines = [words] if n == 1 else wrap_words(words, 2, tf)
            if not lines: continue
            size = min(96.0 if n == 1 else 78.0, span / max(text_w(l_, tf) for l_ in lines))
            if size < (44 if n == 1 else 52): continue
            pitch = size * 1.06; y0 = T[1] + size * 0.74; yb = y0 + (n - 1) * pitch; sl = None
            if sub:
                for k in (1, 2):
                    sl = wrap_words(sub, k, itf)
                    if sl and max(text_w(x_, itf) for x_ in sl) * 25 <= span: break
            for ctr in (False, True):                                    # user 7 Dec 20:32: more padding; option to centre the text
                body = _tsc(lines, size, tf, "#111111", y0, pitch, span, ctr)
                if sl: body += _tsc(sl, 25, itf, "#5A554B", yb + 52, 31, span, ctr)
                mk = np.asarray(raster(f"<g>{body}</g>"))[..., 3] > 8
                if ctr: wide_c = (body, mk, bbox(mk), n)
                else: wide = (body, mk, bbox(mk), n)
            break
    # ---- colours the schemes may touch
    chart_txt = "".join(groups[g] for g in CH); seen = []
    for m in re.finditer(r"#[0-9A-Fa-f]{6}\b", chart_txt):
        h = m.group(0).upper()
        if h not in seen: seen.append(h)
    locked = {x.strip().upper() for x in lock}
    def ok(h):
        if h in locked: return False
        f = KNOWN.get(h, (OLD.get(h),))[0]
        return f is not None and (free_red or f != "red")
    cols = [h for h in seen if ok(h)]
    used_locked = {KNOWN[h][0] for h in seen if h in KNOWN and not ok(h)}
    if used_locked & {"blue", "navy"}: used_locked |= {"blue", "navy"}       # navy beside a locked blue (or blue beside navy) reads as the same thing
    fams = [f for f in ("blue", "green", "navy", "plum", "orange") if f not in used_locked]
    accents = [a for a in ("gold", "navy", "plum", "green") if a not in used_locked]
    schemes = []
    if cols and len(cols) <= 2:
        clear = [f for f in ("plum", "green", "navy", "orange", "blue") if f not in used_locked]
        for k in range(len(clear)): schemes.append(("lead", None, None, clear[k:] + clear[:k]))
    elif cols:
        for f, a in zip(fams, accents + accents): 
            if a != f: schemes.append(("family", f, a, None))
        clear = [f for f in ("plum", "green", "orange", "navy", "gold", "blue") if f not in used_locked]
        for k in (0, 2): schemes.append(("lead", None, None, clear[k:] + clear[:k]))
        for f, a in (("blue", "orange"), ("green", "navy")):
            if f in fams and a not in used_locked and len(cols) >= 4: schemes.append(("two", f, a, None))
    def sname(sc):
        k, f, a, r = sc
        return "as now" if k == "keep" else f"{f} dark to light, {a} on the leader" if k == "family" else f"{f} then {a}" if k == "two" else f"all {f}, dark to light" if k == "mono" else f"deep {' / '.join(r[:3])}" if k == "deep" else f"{f} and {a} alternating" if k == "pair" else (f"{r[0]} and {r[1]}" if len(cols) > 1 else f"{r[0]}")
    rng = random.Random(seed); rng.shuffle(schemes)
    # ---- build each look
    def build(rec):
        d_ = as_look(rec); name, tmode, foot, logo = d_.get("name", "Look"), d_.get("title", "two lines"), d_.get("takeaway", "under chart"), d_.get("logo", "bottom right")
        sizes = d_.get("sizes") or [d_.get("chart scale", 1.0)]; extra_ = {k: d_[k] for k in ("size", "font", "angle") if k in d_}; align, vert, bgname, tex = d_.get("align", "left"), d_.get("vertical", "balanced"), d_.get("background", "cream"), bool(d_.get("texture"))
        text_centre = str(d_.get("text align", "left")).lower() in ("centre", "center")
        if text_centre and tmode != "full width": return "centred text needs the full-width title"
        if text_centre: foot = "under title"                                      # a centred takeaway under the chart would hit the bottom-right logo
        if tmode not in ("two lines", "smaller", "stacked", "full width") or foot not in ("under chart", "under title") or align not in ("left", "centre", "right") or vert not in ("high", "balanced", "low"): return "unknown title / takeaway / align / vertical value"
        if any(not (0.8 <= float(z) <= 1.0) for z in sizes): return "chart scale must be between 0.8 and 1.0"
        if d_.get("size"):                                                      # user 7 Dec 2026 20:20: no very wide posts; widest is 4:3 (1080x810),
            pw_, ph_ = (int(v) for v in str(d_["size"]).lower().split("x"))    # tallest 4:5 (1080x1350)
            if not (0.75 <= ph_ / pw_ <= 1.25): return "post size must be between 4:3 landscape (1080x810) and 4:5 portrait (1080x1350)"
        sizes = [float(z) for z in sizes] + [z for z in (0.9, 0.86, 0.82, 0.8) if z < min(float(q) for q in sizes) and tmode not in ("stacked", "full width")]   # if it does not fit as asked, try a little smaller before giving up
        if isinstance(bgname, (list, tuple)):
            if len(bgname) != 3 or any(not (lo_ <= float(v) <= 255) for v, lo_ in zip(bgname, (250, 247, 238))): return "background must be between the current cream and white, never darker"
            BGS[str(list(bgname))] = tuple(int(v) for v in bgname); bgname = str(list(bgname))
        elif bgname not in BGS: return "unknown background"
        if (logo if isinstance(logo, str) else "") not in ("bottom right", "top right", "top left", "auto top"): return "logo spot must be bottom right, top right or (chart first) top left / auto top"
        if logo in ("top left", "auto top") and str(d_.get("layout", "")).lower() != "chart first": return "top left / auto top logo is for chart-first looks (user 7 Dec 2026 20:41)"
        if isinstance(logo, dict):                                                    # the run's own logo spot, in 1080x1920 frame px, OUTSIDE the card
            fx_, fy_ = logo.get("frame", (None, None))
            if fx_ is None or not L: return "logo needs {'frame': [x, y]}"
            lw_, lh_ = L[2] - L[0], L[3] - L[1]
            if not (30 <= fx_ <= 1080 - lw_ - 30 and 120 <= fy_ <= 1920 - lh_ - 120): return "logo is off the frame"
            if not (fy_ + lh_ <= 300 or fy_ >= 1620): return "a custom logo spot must sit above or below the card (use a named corner inside it)"
            OUT_LOGO[f"out at {int(fx_)},{int(fy_)}"] = (lambda a_, b_: (lambda lw, lh: (a_, b_)))(fx_, fy_); logo = f"out at {int(fx_)},{int(fy_)}"
        elif logo not in ("bottom right", "top right", "top left", "auto top", "bottom left") and logo not in OUT_LOGO: return "unknown logo spot"
        if logo.startswith("out") and not moving: return "logo outside the card is for moving posts only (still cards become 4:5 pictures)"
        if tmode == "stacked":
            if not stacked: return "no room or no --title words for a stacked title"
            tcontent, tmask, tb_, _n = stacked; tpos = (1.0, tb_[0], tb_[1]); tbb = tb_
        elif tmode == "full width":
            if not wide: return "no --title words, or the headline is too long to run across the full width"
            if logo == "top right" and str(d_.get("layout", "")).lower() != "chart first": return "full-width title needs the logo bottom right (or chart first)"
            tcontent, tmask, tb_, _n = wide_c if text_centre else wide; tpos = (1.0, tb_[0], tb_[1]); tbb = tb_
        else: tcontent, tmask, tbb = groups["title"], M["title"], T; tpos = (min(1.0, max(0.8, float(d_.get("title scale", 1.0 if tmode == "two lines" else 0.88)))), T[0], T[1])
        chart_first = str(d_.get("layout", "")).lower() == "chart first"     # user 7 Dec 2026 20:10: chart as the hero at the top; headline,
        if chart_first:                                                        # subheading and source together in one block at the bottom
            if logo not in ("top right", "top left", "auto top"): return "chart first needs the logo at the top (right, left or auto)"
            foot = "under title"; vert = "high"
            th_ = (tbb[3] - tbb[1]) * tpos[0]; fh_ = 0                     # user 7 Dec 20:37: chart first = headline + subheading + source only, no bold takeaway
            ybot = (S[1] - 28 - 64) if S else H - 90                   # user 7 Dec 20:41: more white space under the subtitle and under the source
            tpos = (tpos[0], tpos[1], ybot - fh_ - th_)
        masks = {}; pos = {"title": tpos}; m, inside = placed(tmask, tbb, *tpos)
        if not inside: return "title does not fit"
        masks["title"] = m; tbot = tpos[2] + (tbb[3] - tbb[1]) * tpos[0]
        fx_ = (W - (F[2] - F[0])) / 2 if (F and text_centre) else (F[0] if F else 0)
        if F and not chart_first: pos["footer"] = (1.0, fx_, tbot + (34 if tmode == "full width" else 20)) if foot == "under title" else (1.0, fx_, F[1])
        if S: pos["source"] = (1.0, S[0], S[1] - (28 if chart_first else 0))
        logo_out = None
        def attempt(corner):
            pos_ = dict(pos); masks_ = dict(masks); lo_ = None
            if L:
                lw, lh = L[2] - L[0], L[3] - L[1]
                if corner == "bottom right": pos_["logo"] = (1.0, L[0], L[1])
                elif corner == "top right": pos_["logo"] = (1.0, L[0], 14 if chart_first else T[1] + 2)
                elif corner == "top left": pos_["logo"] = (1.0, T[0], 14)
                elif corner == "bottom left":
                    if foot != "under title" or not S: return "logo bottom left needs the takeaway under the title"
                    pos_["logo"] = (1.0, 0, L[1]); pos_["source"] = (1.0, W - (S[2] - S[0]), S[1])
                else: lo_ = OUT_LOGO[corner](lw, lh)
            for k in ("footer", "source", "logo"):
                if k in pos_:
                    masks_[k], inside = placed(M[k], B[k], *pos_[k])
                    if not inside: return f"{k} does not fit"
            for a_, b_ in itertools.combinations(list(masks_), 2):
                if (grow(masks_[a_], 8) & masks_[b_]).any(): return f"{a_} and {b_} would overlap"
            txt = [v for k, v in masks_.items() if k != "logo"]
            block = grow(np.logical_or.reduce(txt), 70 if chart_first else 56 if tmode == "full width" else 18)
            if "logo" in masks_: block = block | grow(masks_["logo"], 24 if chart_first else 18)
            cw, ch = C[2] - C[0], C[3] - C[1]
            for cs in sizes:
                w, h = cw * cs, ch * cs; x = C[0] if align == "left" else (W - w) / 2 if align == "centre" else W - w - (W - C[2])
                x = max(0, min(W - w, x)); good = []
                for y in range(0, H - int(h), 8):
                    m, inside = placed(M["chart"], C, cs, x, y)
                    if inside and not (m & block).any(): good.append(y)
                if not good: continue
                runs = [[good[0]]]
                for y in good[1:]: (runs[-1].append(y) if y - runs[-1][-1] == 8 else runs.append([y]))
                run = max(runs, key=len); y = run[-1] if vert == "low" else run[0] if vert == "high" else run[len(run) // 2]
                return {"name": name, "title": tmode, "takeaway": foot, "logo": corner.replace("out ", "outside the safe zone, ").replace("bottom right", "where it is now"), "chart size": f"{round(cs * 100)}%", "chart place": f"{vert} {align}" + (" · chart first" if chart_first else ""),
                        "_pos": pos_, "_chart": (cs, x, y), "_title": tcontent if tmode in ("stacked", "full width") else None, "_tbb": tbb, "_drop": ["footer"] if chart_first else [], "_logo_out": lo_, "_bg": (bgname, tex and moving), "paper": bool(tex or d_.get("paper")), "_colours": d_.get("colours"), **extra_}
            return "the chart does not fit at that size and place"
        corners = ["top left", "top right"] if logo == "auto top" else [logo]   # auto top: the top corner with more white space (bigger, higher chart)
        res = [r_ for r_ in (attempt(c_) for c_ in corners) if isinstance(r_, dict)]
        if not res: return attempt(corners[0])
        return min(res, key=lambda r_: (-float(r_["chart size"].rstrip("%")), r_["_chart"][2]))
    recent = []; mine = []; owned = {}                              # owned: the layout of a look the USER chose for one series belongs to that series (user 5 Dec:
    lay = lambda sg: "|".join([str(sg).split("|")[i] for i in (0, 1, 2, 4)]) if str(sg).count("|") >= 4 else None   # "make sure it doesn't show as a choice again for other series")
    if log and os.path.exists(log):
        rows_ = [json.loads(l_) for l_ in open(log) if l_.strip()]; recent = [r_.get("sig") for r_ in rows_[-60:]]; mine = [r_.get("name") for r_ in rows_ if r_.get("series") == series][-8:]
        for r_ in rows_:
            if r_.get("chosen_by") == "user" and r_.get("series") and r_.get("series") != series and lay(r_.get("sig")): owned[lay(r_.get("sig"))] = r_["series"]
    def scheme_of(o, i):
        c_ = o.get("_colours")
        if c_ in (None, "auto"): return ("keep", None, None, None) if not schemes else schemes[i % len(schemes)]
        if c_ == "keep" or not cols: return ("keep", None, None, None)
        k_ = c_.get("kind"); bad = [f for f in [c_.get("family"), c_.get("accent")] + list(c_.get("order") or []) if f and (f not in FAM or f in used_locked or (f == "red" and not free_red))]
        if bad or k_ not in ("family", "two", "lead", "mono", "deep", "pair"): return None
        return (k_, c_.get("family"), c_.get("accent"), c_.get("order")) if k_ not in ("lead", "deep") else (k_, None, None, list(c_["order"]))
    picked = []
    def take(o, i):
        sc = scheme_of(o, i)
        if sc is None: return "colours: unknown, locked or red family"
        o["_scheme"] = sc; o["colours"] = sname(sc); o["background"] = (o["_bg"][0] if not o["_bg"][0].startswith("[") else "custom " + o["_bg"][0]) + (", paper texture" if o["_bg"][1] else (", paper" if o.get("paper") and FBSHEET else "")); o["sig"] = sig(o)
        if o["sig"] in recent: return "this exact look was used in a recent post"
        if lay(o["sig"]) in owned: return f"this layout is the signature look the user chose for the series {owned[lay(o['sig'])]}: not offered to other series"
        if any(p_["sig"] == o["sig"] for p_ in picked): return "same as another option on this sheet"
        picked.append(o); return None
    for i, sp in enumerate(spec or []):                                # 1. the looks the run designed today
        if len(picked) >= (7 if pick else 6): break
        o = build(sp); why = o if isinstance(o, str) else take(o, i)
        if why: print(f"look {i + 1} '{as_look(sp).get('name', '')}': rejected - {why}")
    order = RECIPES[seed % len(RECIPES):] + RECIPES[:seed % len(RECIPES)]; order = [r for r in order if r[0] not in mine] + [r for r in order if r[0] in mine]
    for r in order:                                                    # 2. fill up from the built-in looks (the ones this series used least recently first)
        if len(picked) >= (7 if pick else 6): break
        o = build(r)
        if not isinstance(o, str): take(o, len(picked))
    if not picked: print("no layout fits: no options for this card"); return 3
    picked = picked[:(1 if pick else 0) + NOPT]                       # user 6 Dec 2026: the sheet shows THREE options, A-C (was six)
    if not spec and schemes and not any(p_["colours"] == "as now" for p_ in picked):       # keep one option in today's colours
        picked[-1]["_scheme"] = ("keep", None, None, None); picked[-1]["colours"] = "as now"; picked[-1]["sig"] = sig(picked[-1])
    # ---- write each option
    def wrap(content, s, x, y, bb):
        return f'<g transform="translate({x - s * bb[0]:.2f},{y - s * bb[1]:.2f}) scale({s:.4f})">{content}</g>'
    meta = {}; tiles = []; logo_img = raster(f"<g>{groups['logo']}</g>").crop(L) if L else None
    INSET = {str(sp.get("name")): min(1.0, max(0.9, float(sp.get("inset", 1.0)))) for sp in (spec or []) if isinstance(sp, dict)}   # "inset": 0.9-1.0 = the whole design a little smaller inside the safe zone, so it has more border (user 5 Dec)
    LET = "PABCDEF" if pick else "ABCDEF"                              # --pick-first: P = the look the run posts (its first valid look), A-F = the other six on the sheet
    # user 8 Dec 2026: logo variants for the look options - spec "logo style": "full" (circle + words, default) | "text" (the words True / Economy only) | "none"
    LSTYLE = {str(sp.get("name")): str(sp.get("logo style", "full")).lower() for sp in (spec or []) if isinstance(sp, dict)}
    LOGO_FULL = logo_img; LOGO_TEXT = None
    if L:
        _lt = raster("<g>" + re.sub(r"<image[^>]*/>", "", groups["logo"]) + "</g>"); _bb = _lt.getbbox(); LOGO_TEXT = _lt.crop(_bb) if _bb else None
    for letter, o in zip(LET, picked):
        lstyle = LSTYLE.get(o["name"], "full"); logo_img = None if lstyle == "none" else LOGO_TEXT if lstyle == "text" else LOGO_FULL
        if lstyle in ("text", "none") and "logo" in o and not str(o["logo"]).endswith(")"): o["logo"] = str(o["logo"]) + (" (words only)" if lstyle == "text" else " (no logo)")
        mp = with_tints(scheme_map(cols, *o["_scheme"]), seen, cols); out = svg
        cs, cx, cy = o["_chart"]; kin = INSET.get(o["name"], 1.0)
        if kin < 1 and "inset" not in o["chart size"]: o["chart size"] += f", whole card inset to {round(kin * 100)}%"
        for g in groups:
            if g == "title" and o["_title"]: new = wrap(o["_title"], *o["_pos"]["title"], o["_tbb"])     # placed where the look put it (chart first moves it down)
            elif g == "logo" and o["_logo_out"]: new = ""
            elif g in o.get("_drop", []): new = ""
            elif g in FIX:
                if g not in o["_pos"]: continue
                s_, x, y = o["_pos"][g]; new = wrap(groups[g], s_, x, y, B[g])
            else: new = wrap(recolour(groups[g], mp), cs, cx, cy, C)
            if g == "logo" and new and lstyle == "none": new = ""
            if g == "logo" and new and lstyle == "text":
                new = re.sub(r"<image[^>]*/>", "", new)
                if "logo" in o["_pos"] and L:                              # words alone are small: 1.5x, anchored on their right edge and middle
                    _s, _x, _y = o["_pos"]["logo"]; _rx = _x + _s * (L[2] - L[0]); _cy = _y + _s * (L[3] - L[1]) / 2
                    new = f'<g transform="translate({_rx:.2f},{_cy:.2f}) scale(1.5) translate({-_rx:.2f},{-_cy:.2f})">{new}</g>'
            if kin < 1 and new: new = f'<g transform="translate({W * (1 - kin) / 2:.2f},{H * (1 - kin) / 2:.2f}) scale({kin:.4f})">{new}</g>'
            out = out.replace(f'<g id="{g}">{groups[g]}\n</g>', f'<g id="{g}">{new}\n</g>', 1)
        op = f"{pre}-opt-{letter}.svg"; open(op, "w").write(out)
        if anim is not None:
            tx, ty = cx - cs * C[0], cy - cs * C[1]; a2 = json.loads(json.dumps(anim))
            cse = cs * kin; tx, ty = W * (1 - kin) / 2 + kin * tx, H * (1 - kin) / 2 + kin * ty
            fx = lambda v: tx + cse * v; fy = lambda v: ty + cse * v
            a2["flow"] = [[fx(a), fy(b), fy(c), fx(d), fy(e), fy(f), mp.get(str(col).upper(), col)] for a, b, c, d, e, f, col in a2.get("flow", [])]
            a2["vflow"] = [[fy(a), fx(b), fx(c), fy(d), fx(e), fx(f), mp.get(str(col).upper(), col)] for a, b, c, d, e, f, col in a2.get("vflow", [])]
            for k in ("flow", "vflow"):
                if not a2[k]: a2.pop(k)
            other = [k for k in a2 if k not in ("flow", "vflow", "red_behind", "flow_arrows", "ink_clean")]
            if other and (cs != 1.0 or abs(tx) > 0.5 or abs(ty) > 0.5): o["_note"] = f"animation layers {other} are not moved by this tool yet"
            json.dump(a2, open(op.replace(".svg", ".anim.json"), "w"))
        rgb = BGS[o["_bg"][0]]; tex = o["_bg"][1]; env = {"TE_BG_RGB": ",".join(map(str, rgb)), "TE_SOLID": "0" if tex else "1"}
        if o["_logo_out"]:
            lp = os.path.abspath(f"{pre}-opt-{letter}-logo.png"); raster(f"<g>{groups['logo']}</g>", 2).crop(tuple(v * 2 for v in L)).save(lp)
            env["LOGO_OUT"] = f"{o['_logo_out'][0]:.0f},{o['_logo_out'][1]:.0f},{lp}"
        meta[letter] = {k: v for k, v in o.items() if not k.startswith("_")} | {"svg": os.path.basename(op), "env": env, "colour_map": mp} | ({"note": o["_note"]} if "_note" in o else {})
        card = raster("".join(f'<g>{c}</g>' for c in dict(GROUP.findall(out)).values()), 1)
        tile = Image.new("RGB", (1080, 1920), rgb)
        if tex:
            import glob
            pp = sorted(glob.glob(os.path.join(HERE, "..", "assets_public", "*card-paper_1080x1920.png")))
            if pp:
                a = np.asarray(Image.open(pp[0]).convert("RGB"), np.float32); a = a - a.mean((0, 1)) + np.array(rgb, np.float32); tile = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        tile.paste(card, (66, 310), card)
        if o["_logo_out"] and logo_img: tile.paste(logo_img, (round(o["_logo_out"][0]), round(o["_logo_out"][1])), logo_img)
        tile.save(f"{pre}-opt-{letter}.png")
        if FBSHEET:                                                      # the Facebook picture this look would post: flat background, 4:5, equal border
            al = np.asarray(card)[..., 3] > 8; ys_, xs_ = np.where(al)
            roomy = "chart first" in str(o.get("chart place", "")) or o.get("title") == "full width"
            Bd = random.Random(f"{pre}{letter}").randint(64, 100) if roomy else random.Random(f"{pre}{letter}").randint(20, 100)   # user 7 Dec 20:47: more white space around these looks
            PW, PH = (int(v) for v in str(o.get("size", "1080x1350")).lower().split("x"))      # user 6 Dec 14:58: options may use other post sizes
            from equal_border import fit as _eqfit                              # user 6 Dec 15:09: borders ALWAYS equal; gaps squeezed/opened to fit
            corner = {"top left": "tl", "top right": "tr", "where it is now": "br", "bottom right": "br"}.get(str(o.get("logo")).split(" (")[0])
            pinned = False
            if roomy and corner and logo_img is not None:                  # user 7 Dec 20:51: wider border "but not the logo": the logo stays near the corner
                card_nl = raster("".join(f'<g>{c}</g>' for g_, c in GROUP.findall(out) if g_ != "logo"), 1)
                for Bt in [Bd] + [b_ for b_ in (100, 80, 64) if b_ != Bd]:
                    t_, inf_ = _eqfit(card_nl, rgb, PW, PH, Bt)
                    if inf_["ok"]: break
                lg = logo_img.copy(); lg = lg.resize((round(lg.width * 1.05), round(lg.height * 1.05)), Image.LANCZOS); MG = 40
                lx = MG if corner == "tl" else PW - lg.width - MG; ly = MG if corner in ("tl", "tr") else PH - lg.height - MG
                ink = np.abs(np.asarray(t_.convert("RGB"), np.int16) - np.array(rgb, np.int16)).sum(2) > 24
                if inf_["ok"] and not ink[max(0, ly - 12):ly + lg.height + 12, max(0, lx - 12):lx + lg.width + 12].any():
                    t_.paste(lg, (lx, ly), lg); tile = t_; pinned = True
            if not pinned:
                for Bt in [Bd] + [b_ for b_ in ((100, 80, 64) if roomy else (100, 80, 60, 40, 20)) if b_ != Bd]:
                    tile, inf_ = _eqfit(card, rgb, PW, PH, Bt)
                    if inf_["ok"]: break
            if o.get("texture") or o.get("paper"):                                 # paper background option for stills (user 6 Dec 2026 17:24)
                from paperize import paperize as _pap; tile = _pap(tile, rgb, f"{pre}{letter}"); meta[letter]["paper"] = True
            tile.save(f"{pre}-opt-{letter}-fb.png"); meta[letter]["fb_border"] = inf_["border"]; meta[letter]["post size"] = f"{PW}x{PH}"
            if not inf_["ok"]: meta[letter]["note"] = inf_["note"]; print(f"look {letter} '{o['name']}': {inf_['note']}")
        if letter != "P": tiles.append(tile)
    if not tiles:                                                         # no options sheet (user 6 Dec 2026): just the posted look P
        json.dump(meta, open(f"{pre}-options.json", "w"), indent=1); print(f"options 0 (no sheet)  posted look: {picked[0]['name']}"); return 0
    TW, TH = (600, 750) if FBSHEET else (600, 1067); ui = lambda s_: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s_)
    rows = (len(tiles) + 2) // 3; sheet = Image.new("RGB", (3 * TW + 4 * 30, rows * (TH + 150) + 30), (222, 222, 222)); d = ImageDraw.Draw(sheet)
    for i, (letter, t) in enumerate(zip("ABCDEF", tiles)):
        x, y = 30 + (i % 3) * (TW + 30), 30 + (i // 3) * (TH + 150); m = meta[letter]
        t = t.copy(); t.thumbnail((TW, TH), Image.LANCZOS); sheet.paste(t, (x + (TW - t.width) // 2, y + (TH - t.height) // 2))
        d.ellipse((x, y + TH + 12, x + 50, y + TH + 62), fill=(17, 17, 17)); d.text((x + 25, y + TH + 37), letter, font=ui(28), fill=(250, 246, 240), anchor="mm")
        d.text((x + 62, y + TH + 12), (m["name"] + (f"  ·  {m['post size']}" if m.get("post size") else ""))[:44], font=ui(24), fill=(17, 17, 17))
        d.text((x + 62, y + TH + 44), (f"font {m['font']} · " if m.get("font") else "") + f"colours: {m['colours']}"[:58], font=ui(17), fill=(85, 85, 85))
        d.text((x + 62, y + TH + 68), f"{m['title']} title · logo {m['logo']}"[:60], font=ui(17), fill=(85, 85, 85))
        d.text((x + 62, y + TH + 92), f"chart {m['chart size']} · {m['background']}"[:60], font=ui(17), fill=(85, 85, 85))
    sheet.save(f"{pre}-options.png"); json.dump(meta, open(f"{pre}-options.json", "w"), indent=1)
    print(f"options {len(tiles)} {pre}-options.png  looks: {[o['name'] for o in picked]}  recolourable colours: {cols}"); return 0
def draw_sheet(tiles, metas, path):
    TW, TH = (600, 750) if FBSHEET else (600, 1067); ui = lambda s_: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s_)
    rows = (len(tiles) + 2) // 3; sheet = Image.new("RGB", (3 * TW + 4 * 30, rows * (TH + 150) + 30), (222, 222, 222)); d = ImageDraw.Draw(sheet)
    for i, (letter, t, m) in enumerate(zip("ABCDEF", tiles, metas)):
        x, y = 30 + (i % 3) * (TW + 30), 30 + (i // 3) * (TH + 150); t = t.copy(); t.thumbnail((TW, TH), Image.LANCZOS); sheet.paste(t, (x + (TW - t.width) // 2, y + (TH - t.height) // 2))
        d.ellipse((x, y + TH + 12, x + 50, y + TH + 62), fill=(17, 17, 17)); d.text((x + 25, y + TH + 37), letter, font=ui(28), fill=(250, 246, 240), anchor="mm")
        d.text((x + 62, y + TH + 12), (str(m.get("name", "")) + (f"  ·  {m['post size']}" if m.get("post size") else ""))[:44], font=ui(24), fill=(17, 17, 17))
        d.text((x + 62, y + TH + 44), ((f"font {m['font']} · " if m.get("font") else "") + (str(m.get("chart", "")) if str(m.get("chart", "")).replace(" ", "") != str(m.get("font", "")).replace(" ", "") else "") + "  colours: " + str(m.get("colours", "")))[:60].strip(), font=ui(17), fill=(85, 85, 85))
        d.text((x + 62, y + TH + 68), f"{m.get('title', '')} title · logo {m.get('logo', '')}"[:60], font=ui(17), fill=(85, 85, 85))
        d.text((x + 62, y + TH + 92), f"chart {m.get('chart size', '')} · {m.get('background', '')}"[:60], font=ui(17), fill=(85, 85, 85))
    sheet.save(path)
def merge(out, parts):
    """merge OUT PRE:A,C[:note] PRE2:B ...  -> one sheet of up to six options taken from several `make` runs (e.g. the same card rebuilt with
    wider bars or another axis style: bar width, axis style and element order live in the chart script, so the run REBUILDS the chart for those
    and makes options from each build). The note (e.g. "wide bars, no axis") is shown on the sheet."""
    metas = []; tiles = []; res = {}
    for part in parts:
        bits = part.split(":"); pre, letters, note = bits[0], bits[1].split(","), (bits[2] if len(bits) > 2 else "")
        src = json.load(open(f"{pre}-options.json")); d_ = os.path.dirname(pre) or "."
        for l_ in letters:
            if len(tiles) >= NOPT or l_.upper() not in src: continue
            m = dict(src[l_.upper()]); new = "ABCDEF"[len(tiles)]; m["chart"] = note
            for ext in (".svg", ".anim.json", ".png", "-logo.png", "-fb.png"):
                f_ = f"{pre}-opt-{l_.upper()}{ext}"
                if os.path.exists(f_): shutil.copy(f_, f"{out}-opt-{new}{ext}")
            if "LOGO_OUT" in m.get("env", {}): m["env"]["LOGO_OUT"] = ",".join(m["env"]["LOGO_OUT"].split(",")[:2] + [os.path.abspath(f"{out}-opt-{new}-logo.png")])
            m["svg"] = os.path.basename(f"{out}-opt-{new}.svg"); res[new] = m; metas.append(m)
            fbp = f"{out}-opt-{new}-fb.png"; tiles.append(Image.open(fbp if FBSHEET and os.path.exists(fbp) else f"{out}-opt-{new}.png"))
    draw_sheet(tiles, metas, f"{out}-options.png"); json.dump(res, open(f"{out}-options.json", "w"), indent=1); print(f"merged {len(tiles)} {out}-options.png"); return 0
def fblogo(svg_path, out_path, seed):
    """fblogo CARD.svg OUT.svg [--seed N]: the FACEBOOK PICTURE's own logo (user, 5 Dec 2026: "vary logo position and size on the Facebook post, go with
    what looks best, it doesn't need to be on every post"). Moves and resizes the logo to a free corner of the card (80-150%), or leaves it out
    (about one post in four). Nothing else changes. Build the -fb picture from OUT.svg."""
    svg = open(svg_path).read(); groups = dict(GROUP.findall(svg))
    if "logo" not in groups: shutil.copy(svg_path, out_path); print("logo: none on this card"); return 0
    lm = np.asarray(raster(f"<g>{groups['logo']}</g>"))[..., 3] > 8; L = bbox(lm)
    rest = grow(np.asarray(raster("".join(f"<g>{c}</g>" for g, c in groups.items() if g != "logo")))[..., 3] > 8, 14)
    rng = random.Random(seed); lw, lh = L[2] - L[0], L[3] - L[1]; cands = []
    for s_ in (0.8, 1.0, 1.25, 1.5):
        w, h = lw * s_, lh * s_
        for nm, (x, y) in (("top right", (W - w, 0)), ("bottom right", (W - w, H - h))) + ((("where it was", (L[2] - w, L[3] - h)),) if L[0] > W / 2 else ()):   # user 6 Dec 2026: logo only bottom right or top right
            m, inside = placed(lm, L, s_, x, y)
            if inside and not (m & rest).any(): cands.append(("bottom right" if nm == "where it was" and L[1] > H / 2 else "top right" if nm == "where it was" else nm, s_, x, y))
    if not cands or rng.random() < 0.25:
        new = ""; what = "left out"
    else:
        nm, s_, x, y = rng.choice(cands); new = f'<g transform="translate({x - s_ * L[0]:.2f},{y - s_ * L[1]:.2f}) scale({s_:.3f})">{groups["logo"]}</g>'; what = f"{nm} at {round(s_ * 100)}%"
    open(out_path, "w").write(svg.replace(f'<g id="logo">{groups["logo"]}\n</g>', f'<g id="logo">{new}\n</g>', 1))
    a_ = svg_path.replace(".svg", ".anim.json")
    if os.path.exists(a_) and a_ != out_path.replace(".svg", ".anim.json"): shutil.copy(a_, out_path.replace(".svg", ".anim.json"))
    print(f"logo: {what}"); return 0
def apply(pre, letter, dest, log=None, series=None):
    meta = json.load(open(f"{pre}-options.json")); m = meta.get(letter.upper())
    if not m: print(f"no option {letter}; have {list(meta)}"); return 2
    if log:
        import datetime
        open(log, "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": series, "name": m.get("name"), "sig": m.get("sig"), "chosen_by": "run" if letter.upper() == "P" else "user"}) + "\n")
    src = os.path.join(os.path.dirname(pre) or ".", m["svg"]); shutil.copy(src, dest)
    if os.path.exists(src.replace(".svg", ".anim.json")): shutil.copy(src.replace(".svg", ".anim.json"), dest.replace(".svg", ".anim.json"))
    print(" ".join(f"{k}={v}" for k, v in m["env"].items())); return 0
if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "make":
        opt = lambda f, d=None: (a[a.index(f) + 1] if f in a else d)
        sp = json.load(open(opt("--spec"))) if opt("--spec") else None
        sys.exit(make(a[1], a[2], "--moving" in a, (opt("--lock", "") or "").split(","), "--free-red" in a, int(opt("--seed", "7")), opt("--title"), opt("--sub"), opt("--title-font"), sp, opt("--log"), opt("--series"), "--pick-first" in a))
    if len(a) >= 3 and a[0] == "merge": sys.exit(merge(a[1], a[2:]))
    if len(a) >= 3 and a[0] == "fblogo": sys.exit(fblogo(a[1], a[2], int(a[a.index("--seed") + 1]) if "--seed" in a else 7))
    if len(a) >= 4 and a[0] == "apply":
        opt = lambda f, d=None: (a[a.index(f) + 1] if f in a else d)
        sys.exit(apply(a[1], a[2], a[3], opt("--log"), opt("--series")))
    print(__doc__); sys.exit(1)
