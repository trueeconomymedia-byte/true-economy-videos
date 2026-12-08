#!/usr/bin/env python3
"""TRUE ECONOMY STILL CHART CARDS for the 5pm Daily Post (user-approved looks, 29 Nov 2026). Original True Economy designs
on the card template (te_lib): Lora headline with the gold marker, the paper, round flags, the expanded palette.
usage: python3 -I still_chart.py data.json out.svg        exit 4 = data problem (message says what)
Then: video_card.py out.svg raw.mp4 <bg> with LOOP_LEN 10-12 (rules: playbook/animated/stills.md).

data.json (all types): {"type", "title": [line1, line2, words to mark gold], "subtitle", "footer", "source" (one line shown on
the card), "sources": [2+ page URLs], "period": "what years / release"} plus:

type "one_vs_rest"  (series onevsrest: one country or company against everyone else, over time; two layers)
  "years": [..], "focus": {"name", "code" (flag, optional), "colour" (optional)}, "focus_values": [..],
  "rest": {"name": "Rest of world"}, "rest_values": [..], "unit": "m" (suffix after the end values), "decimals": 0,
  "ticks": [500, 1000, ...] (optional round axis values)
type "bars100"      (series bycountry: the same breakdown for 6-10 countries; every bar adds to 100%)
  "categories": [{"name", "colour" (optional)}, ...] (3-7), "rows": [{"name", "code", "values": [..]}, ...] in the order shown
type "shares"       (series worldshares and longview: how a world total splits between the big players over time)
  "years": [..], "series": [{"name", "code" (optional), "colour" (optional), "values": [..]}, ...] bottom layer first (2-8),
  "events": [{"year", "label"}] (optional, at most 4, label at most 24 characters: thin marker lines with a short label; the longview series needs 2+),
  "notes": [{"year", "share" (0-100 height), "text", "colour": "white"|"ink"}] (optional, at most 2 short notes inside a layer)
  "partial": true  = NO "rest of world" layer (the longview default, user 29 Nov 2026): only the named players are drawn, each at its true
  share of the world total, so the layers add to less than 100 and the jagged top edge is their combined share. The subtitle must
  say "share of world ..." so that is clear. Without "partial" the layers must add to 100.
Values are drawn EXACTLY as given (never smoothed). Unless "partial" is set, shares must add to 100 (+-1.5) in every year / row; they are then scaled to 100.
Colours: give "colour" as a palette name (blue red gold teal navy plum orange rose olive taupe sand lightblue lightred lightteal)
or, better, leave it out: the builder colours each part by MEANING (US blue, China red, Saudi Arabia teal, coal navy, hydro blue,
wind & solar teal ... see MEANING) and gives the rest the main True Economy colours in order. At most 40% of a card's colours may come
from outside the main family (blue, red, teal, gold, navy, light blue); "Rest of world" / "Other" is taupe. Neighbouring layers never share a hue."""
import sys, json, os, math, re
sys.path.insert(0, "/tmp"); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_lib import *
import te_lib
PAL = {"blue": BLUE, "red": RED, "gold": YEL, "teal": GREEN, "navy": te_lib.NAVY, "plum": te_lib.PLUM, "orange": te_lib.ORANGE, "rose": te_lib.ROSE,
       "olive": te_lib.OLIVE, "taupe": te_lib.TAUPE, "sand": te_lib.SAND, "lightblue": BLUE_L, "lightred": te_lib.RED_L, "lightteal": GREEN_L}
ORDER = ["blue", "red", "teal", "gold", "navy", "lightblue", "plum", "orange", "lightred", "lightteal"]   # rose and olive retired 5 Dec 2026 (palette check); the two light tints only after the 8 clear colours;   # the True Economy colours FIRST (user, 30 Nov 2026); the extra colours only once those four are used
CORE = ["blue", "red", "teal", "gold"]; NEUTRAL = {"taupe", "sand"}
LIGHT = {YEL, te_lib.SAND, BLUE_L, te_lib.RED_L, GREEN_L}
GRID = "#CFC8B8"
RESTS = {"rest", "rest of world", "rest of the world", "other", "others", "everyone else", "all others"}
# Title type for the still chart cards = the long-form video chart title font (user, 1 Dec 2026): Times-style bold serif
# (Liberation Serif Bold, the free metric twin of Times New Roman) with the italic for the subtitle. Smaller than the Daily Post
# headline so the CHART dominates the card.
def _tf(n):
    for d_ in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), "/tmp/assets", "/tmp/tev/scripts/assets", "/usr/share/fonts/truetype/liberation"):
        if os.path.exists(os.path.join(d_, n)): return te_lib._F(os.path.join(d_, n))
    fail(f"font {n} not found (scripts/assets)")
TITLE_MAX = 60; LOGO = 66; LOGO_IN = 44      # logo sits LOGO_IN px inside the right edge (well inside the safe zone)
# LOGO STYLE (env TE_LOGO_STYLE): "circle" = original (circle logo top right, 1 Dec 2026); "circle_text" = circle logo centred on the
# two-line title with a small stacked "True / Economy" to its right; "e_text" = the black E (no circle) + the stacked text;
# "circle_mid" = circle logo only, centred on the title. TE_LOGO_TS = text size (default 20).
LOGO_STYLE = os.environ.get("TE_LOGO_STYLE", "circle_text")    # DEFAULT since 1 Dec 2026 (user approved): circle + stacked "True / Economy"
def _e_box():
    """height of the white E inside te_logo_circle.png as a fraction of the circle, and its centre offset from the circle centre"""
    try:
        from PIL import Image; import numpy as _np
        A = _np.asarray(Image.open(_asset("te_logo_circle.png")).convert("RGBA")).astype(float)
        m = (A[..., 3] > 200) & (A[..., :3].mean(2) > 128); ys = _np.where(m.any(1))[0]; H_ = A.shape[0]
        return (ys[-1] + 1 - ys[0]) / H_, ((ys[0] + ys[-1] + 1) / 2 - H_ / 2) / H_
    except Exception: return 0.39, 0.0
def _asset(n):
    for d_ in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), "/tmp/assets", "/tmp/tev/scripts/assets"):
        if os.path.exists(os.path.join(d_, n)): return os.path.join(d_, n)
def _png_b64(path, black_e=False):
    import base64, io
    from PIL import Image
    if black_e:
        src = Image.open(path).convert("RGBA"); import numpy as _np                      # the E cut out of the circle logo, printed in ink
        A = _np.asarray(src).astype(float); L = A[..., :3].mean(2)
        a = _np.clip((L - 60) / (230 - 60), 0, 1) * (A[..., 3] / 255)
        al = Image.fromarray((a * 255).astype("uint8")); im = Image.new("RGBA", src.size, (17, 17, 17, 255)); im.putalpha(al)
        im = im.crop(Image.fromarray(((a > 0.5) * 255).astype("uint8")).getbbox()); buf = io.BytesIO(); im.save(buf, "PNG"); return base64.b64encode(buf.getvalue()).decode(), im.size
    return base64.b64encode(open(path, "rb").read()).decode(), (1, 1)
def _ltext(c, x, y, t, size, fk, track, fill=INK):
    """text with optional letter spacing (track px between letters)"""
    if not track: c.text(x, y, t, size, fill, fk); return width(fk, t, size)
    cx = x
    for ch in t: c.text(cx, y, ch, size, fill, fk); cx += width(fk, ch, size) + track
    return cx - x - track
def _lwidth(t, size, fk, track): return width(fk, t, size) + (track * (len(t) - 1) if track else 0)
def chart_title(c, l1, l2, mark, sub):
    """Logo options via env (default = original circle top right): TE_LOGO_STYLE circle|circle_mid|circle_text|e_text;
    TE_LOGO_D circle size (66), TE_LOGO_TS text size (20), TE_LOGO_FK text font key (zb = title serif bold, tsb = Lora SemiBold,
    zi = italic), TE_LOGO_UPPER=1 capitals, TE_LOGO_TRACK letter spacing px, TE_LOGO_DIV=1 thin rule between mark and text,
    TE_LOGO_FIT=1 sizes the two text lines to span the mark's height, TE_LOGO_GAP gap px (12), TE_LOGO_COL text colour."""
    te_lib.fonts.setdefault("zb", _tf("LiberationSerif-Bold.ttf")); te_lib.fonts.setdefault("zi", _tf("LiberationSerif-Italic.ttf"))
    for k_, n_ in (("zbi", "LiberationSerif-BoldItalic.ttf"), ("lmi", "Lora-MediumItalic.ttf"), ("lbi", "Lora-BoldItalic.ttf")):
        try: te_lib.fonts.setdefault(k_, _tf(n_))
        except SystemExit: pass
    EH_FRAC, EY_OFF = _e_box()
    E = os.environ.get; D = float(E("TE_LOGO_D", LOGO)); ts = float(E("TE_LOGO_TS", 20)); fk = E("TE_LOGO_FK", "zb")
    up = E("TE_LOGO_UPPER") == "1"; track = float(E("TE_LOGO_TRACK", 0)); div = E("TE_LOGO_DIV") == "1"
    gap = float(E("TE_LOGO_GAP", 7)); col = E("TE_LOGO_COL", INK)
    words = ("TRUE", "ECONOMY") if up else ("True", "Economy")
    eb64 = esz = None
    if LOGO_STYLE == "e_text":
        eb64, esz = _png_b64(_asset("te_logo_circle.png"), black_e=True); lw = float(E("TE_LOGO_EW", 46)); mh = lw * esz[1] / esz[0]
    else: lw = mh = D
    text_on = LOGO_STYLE in ("circle_text", "e_text")
    LHF = float(E("TE_LOGO_LH", 0.98)); lh = None
    if text_on and E("TE_LOGO_FIT") == "1":                                  # cap top of line 1 to baseline of line 2 = mark height
        ts = mh / (0.66 + LHF)
    if text_on and E("TE_LOGO_FIT", "e") == "e" and LOGO_STYLE == "circle_text":   # text block exactly as tall as the white E inside the circle (user 1 Dec 2026)
        ts = D * EH_FRAC / (0.655 + LHF)
    lh = ts * LHF                                                             # line pitch (TE_LOGO_LH x text size)
    tw = max(_lwidth(w_, ts, fk, track) for w_ in words) if text_on else 0
    gw = lw + ((gap * 2 + 2 if div else gap) + tw if tw else 0)
    try:
        import te_logo as _tl                                                    # new default logo, TE lockup (user 8 Dec 2026)
        _LOCK = _tl.LOCKUP and LOGO_STYLE == "circle_text"
    except Exception: _LOCK = False
    if _LOCK: gw = _tl.lockup_width(0.86 * D)
    _NOLOGO = bool(os.environ.get("TE_FOOTER"))                                 # the logo moves to the fixed footer (user 8 Dec 2026)
    if _NOLOGO: gw = -28
    right = 948 - (LOGO_IN if LOGO_STYLE == "circle" else 0)
    room = 948 - (right - gw) + 28
    _tfe = os.environ.get("TE_TITLE_FONT")                                   # series title font (user 5 Dec 2026, scripts/look_check.py); logo text keeps "zb"
    te_lib.fonts["zt"] = te_lib._F(_tfe) if _tfe and os.path.exists(_tfe) else te_lib.fonts["zb"]
    size = min(TITLE_MAX, (948 - room) / width("zt", l1, 1), (948 - room) / width("zt", l2, 1)); b1 = math.ceil(size * 0.72) + 2; pitch = size * 1.02
    with c.group("title"):
        for ln, by in ((l1, b1), (l2, b1 + pitch)): c.text(0, by, ln, size, INK, "zt")
        c.text(0, b1 + pitch + 40, sub, fit("zi", sub, 26, 948), "#3A3A3A", "zi")
    c.top = b1 + pitch + 40 + 46
    cy = ((b1 - size * 0.66) + (b1 + pitch)) / 2                                 # vertical centre of the two title lines
    x0 = right - gw
    if LOGO_STYLE == "circle":
        lp = _asset("te_logo_circle.png")
        if lp:
            with c.group("logo"): c._o(f'<image x="{948 - LOGO - LOGO_IN}" y="2" width="{LOGO}" height="{LOGO}" href="data:image/png;base64,{_png_b64(lp)[0]}"/>')
        return
    if _NOLOGO: return
    if _LOCK:
        with c.group("logo"): c._o(_tl.lockup(right, cy - 0.43 * D, 0.86 * D))
        return
    with c.group("logo"):
        if eb64: c._o(f'<image x="{x0:.1f}" y="{cy - mh / 2:.1f}" width="{lw:.1f}" height="{mh:.1f}" href="data:image/png;base64,{eb64}"/>')
        else: c._o(f'<image x="{x0:.1f}" y="{cy - D / 2:.1f}" width="{D:.1f}" height="{D:.1f}" href="data:image/png;base64,{_png_b64(_asset("te_logo_circle.png"))[0]}"/>')
        if tw:
            tx = x0 + lw + gap
            if div: c.rect(tx, cy - mh * 0.42, 2, mh * 0.84, INK); tx += gap + 2
            blk = 0.655 * ts + lh                                                 # cap top of line 1 to baseline of line 2
            y1 = cy + EY_OFF * (D if LOGO_STYLE == "circle_text" else 0) - blk / 2 + 0.655 * ts
            _ltext(c, tx, y1, words[0], ts, fk, track, col); _ltext(c, tx, y1 + lh, words[1], ts, fk, track, col)
def fail(m): print("CHECK:", m, file=sys.stderr); sys.exit(4)
# Colour by MEANING (user, 1 Dec 2026: "colours should best match their countries or what they are trying to show"), always from the
# True Economy palette. Each name lists its colours in order of preference; when two parts want the same colour the stronger claim
# (earlier in this table) keeps it and the other takes its next choice. Names not listed get the default order (main colours first).
MEANING = [
    ("china", ["red", "orange"]), ("us usa united states america", ["blue", "navy"]), ("saudi arabia", ["teal", "gold"]),
    ("russia ussr soviet union", ["red", "navy"]), ("europe eu european union euro area", ["navy", "blue", "lightblue"]),
    ("middle east opec gulf states", ["gold", "teal"]), ("japan", ["red", "lightblue", "rose"]), ("india", ["orange", "gold", "teal"]),
    ("germany", ["gold", "navy", "red"]), ("uk britain united kingdom", ["navy", "blue", "red"]), ("france", ["blue", "navy", "red"]),
    ("brazil", ["teal", "gold"]), ("canada", ["red", "lightblue"]), ("s. korea south korea korea", ["lightblue", "blue", "navy"]),
    ("venezuela", ["gold", "red", "navy"]), ("iran", ["teal", "olive"]), ("iraq", ["olive", "red"]), ("mexico", ["teal", "olive"]),
    ("australia", ["gold", "navy"]), ("italy", ["teal", "red"]), ("spain", ["gold", "red"]), ("africa", ["gold", "olive"]),
    ("asia", ["red", "orange"]), ("north america americas", ["blue", "navy"]), ("latin america south america", ["teal", "gold"]),
    ("coal", ["navy"]), ("oil", ["navy", "red"]), ("gas natural gas", ["lightblue", "gold", "orange"]), ("nuclear", ["gold", "lightblue", "plum"]),
    ("hydro water", ["blue", "lightblue"]), ("wind & solar wind and solar renewables wind", ["teal", "gold"]), ("solar", ["gold", "orange"]),
    ("dollar us dollar", ["teal", "blue"]), ("euro", ["blue", "navy"]), ("gold", ["gold"]), ("yen", ["red", "rose"]), ("pound sterling", ["navy", "plum"]),
    ("renminbi yuan", ["red", "orange"]), ("housing homes property", ["navy", "plum"]), ("food", ["teal", "olive"]), ("health", ["red", "rose"]),
    ("defence defense military", ["olive", "navy"]), ("education", ["teal", "blue"]), ("pensions social protection social security", ["blue", "lightblue"]),
    ("debt interest", ["red", "rose"]), ("shares stocks equities", ["blue", "navy"]), ("cash", ["teal", "olive"]),
]
def _meaning(name):
    n = re.sub(r"\s*\(.*?\)", "", name.lower()).strip()                 # "Middle East (other)" -> "middle east"
    n = re.sub(r"^(other|rest of( the)?) ", "", n)
    for rank, (keys, prefs) in enumerate(MEANING):
        if n in _keyset(keys): return rank, prefs
    return None
def _keyset(keys):
    # keys is a space-separated list where multi-word names are kept whole when they appear in KNOWN_MULTI
    out = set(); rest = keys
    for m in KNOWN_MULTI:
        if m in rest: out.add(m); rest = rest.replace(m, " ")
    return out | set(rest.split())
KNOWN_MULTI = ["united states", "saudi arabia", "soviet union", "european union", "euro area", "middle east", "gulf states", "united kingdom", "s. korea",
               "south korea", "north america", "latin america", "south america", "natural gas", "wind & solar", "wind and solar", "us dollar",
               "pound sterling", "social protection", "social security", "debt interest"]
FAMILY = {"blue", "red", "teal", "gold", "navy", "lightblue"}      # the True Economy colours and their own shades
def colours(items):
    n = len(items); pick = [None] * n; taken = set()
    for j, i in enumerate(items):                                   # 1. a colour given in the data, and the neutral for "rest / other"
        k = (i.get("colour") or "").lower()
        if not k and i["name"].lower() in RESTS: k = "taupe"
        if k:
            if k not in PAL: fail(f"unknown colour '{k}' for {i['name']}")
            pick[j] = k; taken.add(k)
    # 2. The card's colours are the SAME SET as always: the main True Economy colours in order (blue, red, teal, gold, then navy,
    #    light blue ...), one per part. What is chosen here is only WHICH part gets which of them (user, 1 Dec 2026: keep those
    #    colours, but place them where they best match the country or thing and look best side by side).
    todo = [j for j in range(n) if pick[j] is None]
    mean0 = sorted([m for m in (_meaning(items[j]["name"]) for j in todo) if m])
    want = []                                                       # a part's FIRST-choice colour always gets into the set when it is a True Economy colour
    for _, prefs in mean0:                                          # (China alone is red, not "the first colour in the list"); fixed 1 Dec 2026 after China came out blue
        fam = next((c_ for c_ in prefs if c_ in FAMILY and c_ not in taken and c_ not in want), None)   # the CLOSEST True Economy colour to what the part is (user, 1 Dec 2026: "choose the closest color in my palette that best represents what it's covering")
        if fam: want.append(fam)
    want = want[:len(todo)]
    pool = want + [c for c in ORDER if c not in taken and c not in want][:len(todo) - len(want)]
    if len(pool) < len(todo): fail("too many parts for the palette")
    CLASH = {frozenset(("blue", "navy")): 6.0, frozenset(("blue", "lightblue")): 2.0, frozenset(("gold", "lightblue")): 1.5, frozenset(("gold", "orange")): 4.0,
             frozenset(("red", "orange")): 4.0, frozenset(("red", "rose")): 5.0, frozenset(("red", "lightred")): 2.0, frozenset(("teal", "lightteal")): 2.0, frozenset(("plum", "navy")): 3.0, frozenset(("teal", "olive")): 4.0}
    mean = {j: _meaning(items[j]["name"]) for j in todo}
    def score(perm):
        full = pick[:]; sc = 0.0
        for j, c_ in zip(todo, perm):
            full[j] = c_; m = mean[j]
            if m and c_ in m[1]: sc += (3.0 - m[1].index(c_)) * (3.0 if m[0] < 3 else 2.0 if m[0] < 12 else 1.0)   # first choice 3, second 2, third 1; the best-known pairings (China red, US blue, Saudi green) count most
            sc -= 0.02 * abs(pool.index(c_) - todo.index(j))                                       # tie-break: keep the usual order
        for x, y in zip(full, full[1:]): sc -= CLASH.get(frozenset((x, y)), 0.0)                   # neighbours must stay easy to tell apart
        return sc
    import itertools
    best = max(itertools.permutations(pool), key=score) if todo else ()
    for j, c_ in zip(todo, best): pick[j] = c_; taken.add(c_)
    col = [k for k in pick if k not in NEUTRAL]; off = [k for k in col if k not in FAMILY]
    if len(col) >= 3 and len(off) > 0.4 * len(col): fail(f"too many colours from outside the main True Economy family ({off}): keep blue, red, teal, gold and their shades in the majority")
    out = [PAL[k] for k in pick]
    for a, b, i in zip(out, out[1:], items[1:]):
        if a == b: fail(f"two neighbouring parts share a colour at '{i['name']}'")
    return out
def on(col): return INK if col in LIGHT else "#FFFFFF"
def base_checks(d):
    for k in ("type", "title", "subtitle", "footer", "source", "sources", "period"):
        if not d.get(k): fail(f"missing '{k}'")
    if len(d["sources"]) < 2: fail("need 2 or more source pages in 'sources'")
    t = d["title"]
    if len(t) != 3 or (t[2] not in t[0] and t[2] not in t[1]): fail("title must be [line1, line2, marked words] and the marked words must be in a line")
    if max(len(t[0]), len(t[1])) > 30: fail("a title line is over 30 characters")
def real_series(years, series, d):
    """Time series must be the source's own figure for EVERY year, drawn point to point (user, 1 Dec 2026: "not smoothed ... accurate").
    Refuses gaps in the years and runs of values that look filled in by a straight line between two known points."""
    step = int(d.get("source_step", 1))                       # only when the source itself publishes every N years (say so in the subtitle)
    if any(b - a != step for a, b in zip(years, years[1:])): fail(f"years must run every {step} year(s) with no gaps: use every year the source publishes")
    if d.get("sample"): return
    for nm, v in series:
        dif = [round(b - a, 6) for a, b in zip(v, v[1:])]; run = 1
        for a, b in zip(dif, dif[1:]):
            run = run + 1 if (a == b and a != 0) else 1
            if run >= 5: fail(f"{nm}: 6 or more years rise by exactly the same amount, which looks interpolated. Use the published figure for each year")
def xlabels(c, years, X, base, n=4):
    y0, y1 = years[0], years[-1]; span = y1 - y0
    step = next(s for s in (5, 10, 20, 25, 50, 100) if span / s <= n + 1.5)
    step = next(s for s in (5, 10, 20, 25, 50, 100) if span / s <= 7)    # EQUAL SPACING (user, 2 Dec 2026: "the bottom axis could do with some years in an equal spacing"):
    ticks = list(range(-(-y0 // step) * step, y1 + 1, step))              # round years (1970, 1980 ...) at equal steps, each centred under its own point
    for y in ticks: c.line(X(y), base, X(y), base + 8, INK, 2)
    for y in ticks: c.text(X(y), base + 36, str(y), 20, GREY, "m", "m")
    return
    for y in ticks: c.text(X(y), base + 34, str(y), 20, GREY, "m", "l" if y == y0 else ("r" if y == y1 else "m"))

def one_vs_rest(d, c):
    yrs = d["years"]; f = d["focus_values"]; r = d["rest_values"]
    if not (len(yrs) == len(f) == len(r)) or len(yrs) < 8: fail("years, focus_values and rest_values must have the same length (8+ years)")
    T, B = c.top, c.bottom; AX, R = 110, 948; top, base = T + 20, B - 70
    real_series(yrs, [(d["focus"]["name"], f), (d["rest"]["name"], r)], d)
    tot = [a + b for a, b in zip(f, r)]; mx = max(tot)
    ticks = d.get("ticks")
    if not ticks:
        mag = 10 ** math.floor(math.log10(mx)); stepv = next(s * mag for s in (0.25, 0.5, 1, 2.5, 5) if mx / (s * mag) <= 4.6)
        ticks = [stepv * i for i in range(1, int(mx / stepv) + 1)]
    tl = [f"{v:,.{0 if v == int(v) else 1}f}" for v in ticks]
    AX = math.ceil(max(width("m", t_, 20) for t_ in tl)) + 14          # axis numbers start at the card's left edge (x 0, in line with the title) so the chart is centred, no empty margin (user, 1 Dec 2026)
    sc = (base - top) / max(mx, ticks[-1]); X = lambda y: AX + (y - yrs[0]) / (yrs[-1] - yrs[0]) * (R - AX)
    fc = colours([d["focus"]])[0]; rc = PAL["taupe"]; u = d.get("unit", ""); dp = d.get("decimals", 0)
    with c.group("body"):
        for v, t_ in zip(ticks, tl):
            c.line(AX + 6, base - v * sc, R, base - v * sc, GRID, 3, "2 9"); c.text(AX - 14, base - v * sc + 9, t_, 20, GREY, "m", "r")
        c.polygon([(X(y), base - v * sc) for y, v in zip(yrs, r)] + [(R, base), (AX, base)], rc)
        c.polygon([(X(y), base - t * sc) for y, t in zip(yrs, tot)] + [(X(y), base - v * sc) for y, v in zip(yrs[::-1], r[::-1])], fc)
        c.line(AX, base, R, base, INK, 3); xlabels(c, yrs, X, base)
    with c.group("labels"):
        ft = f"{d['focus']['name']}  {f[-1]:,.{dp}f}{u}"; fy = base - (r[-1] + f[-1] * 0.5) * sc
        if f[-1] * sc < 44: fy = base - tot[-1] * sc - 16                     # thin layer: label sits just above it, in ink
        col = on(fc) if f[-1] * sc >= 44 else INK
        c.text(R - 22, fy + 8, ft, 24, col, "sb", "r")
        pass   # no flags (user, 1 Dec 2026): the chart is the hero
        c.text(R - 22, base - r[-1] * 0.5 * sc + 8, f"{d['rest']['name']}  {r[-1]:,.{dp}f}{u}", 24, on(rc), "sb", "r")

def bars100(d, c):
    cats, rows = d["categories"], d["rows"]
    if not 3 <= len(cats) <= 7: fail("3 to 7 categories")
    if not 6 <= len(rows) <= 10: fail("6 to 10 rows")
    for r_ in rows:
        if len(r_["values"]) != len(cats): fail(f"{r_['name']}: one value per category")
        if abs(sum(r_["values"]) - 100) > 1.5: fail(f"{r_['name']}: values add to {sum(r_['values']):.1f}, not 100")
    cols = colours(cats); T, B = c.top, c.bottom
    # paper margin either side of the bars (user, 1 Dec 2026) so the like / comment buttons on the right do not sit on the chart:
    # the bars end 58 px inside the canvas edge (x 954 of 1080 on screen, left of the button column) and start 30 px further in on the left.
    LX = max(width("m", r_["name"], 21) for r_ in rows) + 14 + 30; RX = 948 - 58
    # KEY (user, 1 Dec 2026): one line sitting exactly over the bars, first swatch on the bars' left edge and the last word ending on
    # their right edge, so it reads as part of the chart. Only if the words cannot fit does it shrink, then break into two lines.
    SW, SG = 30, 9                                                  # swatch = a short bar of the colour, then a small gap before the word
    def klay(names, fs): return [SW + SG + width("sb", nm, fs) for nm in names]
    names = [ct["name"] for ct in cats]; fs = 21; lines = [list(range(len(cats)))]
    while fs > 17 and sum(klay(names, fs)) + 22 * (len(names) - 1) > RX - LX: fs -= 1
    if sum(klay(names, fs)) + 22 * (len(names) - 1) > RX - LX:
        fs = 21; h_ = -(-len(cats) // 2); lines = [list(range(h_)), list(range(h_, len(cats)))]
        while fs > 16 and max(sum(klay([names[j] for j in ln], fs)) + 22 * (len(ln) - 1) for ln in lines) > RX - LX: fs -= 1
    nk = len(lines); top = T + 14 + 32 * nk; n_ = len(rows); bh = (B - 30 - top) / (n_ + 0.42 * (n_ - 1)); gap = 0.42 * bh    # clear space between the bars (user, 1 Dec 2026)
    with c.group("key"):
        for li, ln in enumerate(lines):
            ws = klay([names[j] for j in ln], fs); g_ = min((RX - LX - sum(ws)) / max(len(ln) - 1, 1), 64); kx = LX; ky = T + 6 + 32 * li
            for q, (j, w_) in enumerate(zip(ln, ws)):
                if nk > 1: kx = LX + q * (RX - LX) / len(lines[0])          # two lines: the words line up in columns across the bars
                c.rect(kx, ky - 1, SW, 13, cols[j]); c.text(kx + SW + SG, ky + 12, names[j], fit("sb", names[j], fs, (RX - LX) / len(lines[0]) - SW - SG - 8) if nk > 1 else fs, INK, "sb"); kx += w_ + g_
    with c.group("body"):
        for i, r_ in enumerate(rows):
            y = top + i * (bh + gap); x = LX; tot = sum(r_["values"])
            c.text(LX - 14, y + bh / 2 + 7, r_["name"], fit("m", r_["name"], 21, LX - 16), INK, "m", "r")     # small name, no flag (user, 1 Dec 2026)
            for col, v in zip(cols, r_["values"]):
                w = v / tot * (RX - LX)
                if w > 0: c.rect(x, y, w + 0.6, bh, col)                           # the colours touch: no paper line between the parts (user, 1 Dec 2026)
                if w >= 40: c.text(x + w / 2, y + bh / 2 + 7, f"{v:.0f}%", 20, on(col), "sb", "m")
                x += w

def shares(d, c):
    yrs, S = d["years"], d["series"]
    if not 2 <= len(S) <= 8: fail("2 to 8 series")
    if len(yrs) < 8 or any(len(s["values"]) != len(yrs) for s in S): fail("every series needs one value per year (8+ years)")
    real_series(yrs, [(x["name"], x["values"]) for x in S], d)
    n = len(yrs); partial = bool(d.get("partial"))
    for k in range(n):
        t = sum(s["values"][k] for s in S)
        if partial and t > 100.5: fail(f"{yrs[k]}: shares add to {t:.1f}, over 100")
        if not partial and abs(t - 100) > 1.5: fail(f"{yrs[k]}: shares add to {t:.1f}, not 100")
    if partial:                                      # named players only, no "rest" layer: each value is its true share of the world total, drawn as given;
        M = [list(map(float, s["values"])) for s in S]   # the top edge is the players' combined share and the paper above it is everyone else
        if any(s["name"].lower() in RESTS for s in S): fail("partial charts have no 'rest' layer")
    else:
        M = [[s["values"][k] / sum(x["values"][k] for x in S) * 100 for k in range(n)] for s in S]
    import math
    peak = max(sum(M[i][k] for i in range(len(S))) for k in range(n)); full = 100   # partial charts also run to 100% so the dotted world-total line and the Rest gap are true to scale (user, 2 Dec 2026)
    ev = d.get("events") or []; notes = d.get("notes") or []
    if len(ev) > 4 or len(notes) > 2: fail("at most 4 events and 2 notes")
    cols = colours(S); T, B = c.top, c.bottom
    # CHART STRETCHED TO THE TITLE/LOGO MARGINS (user, 2 Dec 2026: "the chart needs stretching out to match the margin of the title and logo"):
    # the left share labels start at x 0 (in line with the title) and the right-hand labels end at x 948 (the logo's right edge); the plot fills the rest.
    lw_ = max([width("sb", f"{M[i][0]:.0f}%", 21) for i in range(len(S)) if M[i][0] >= 2.0] + ([width("m", "Rest", 18), width("sb", "00%", 21)] if partial else []) or [0])
    rw_ = max([max(width("sb", f"{M[i][-1]:.0f}%", 21), *[width("m", ln, 18) for ln in (S[i].get("short") or S[i]["name"]).split("\n")]) for i in range(len(S)) if M[i][-1] >= 2.0] or [0] + ([width("m", "Rest", 18)] if partial else []))   # names may wrap with "\n" in "short" so the chart can be wider (user, 3 Dec 2026)
    if partial:                                      # long view (user, 2 Dec 2026): EVERY player gets a right label, smaller type, names may wrap ("USSR/\nRussia")
        rw_ = max([max(width("sb", f"{M[i][-1]:.0f}%", 19), *[width("m", ln, 16) for ln in (S[i].get("short") or S[i]["name"]).split("\n")]) for i in range(len(S))] + [width("m", "Rest", 16), width("sb", "00%", 19)])
    AX = (math.ceil(lw_) + 14) if lw_ else 0; R = 948 - ((math.ceil(rw_) + (26 if partial else 14)) if rw_ else 0); top, base = T + (12 + 48 * min(len(ev), 3) + (26 if partial else 0) if ev else 10), B - 70
    X = lambda y: AX + (y - yrs[0]) / (yrs[-1] - yrs[0]) * (R - AX); sc = (base - top) / full; cum = [0.0] * n; ends = []; BND = []
    with c.group("body"):
        for i, s in enumerate(S):
            lo = cum[:]; hi = [a + b for a, b in zip(cum, M[i])]
            c.polygon([(X(y), base - h * sc) for y, h in zip(yrs, hi)] + [(X(y), base - l * sc) for y, l in zip(yrs[::-1], lo[::-1])], cols[i])
            ends.append((i, base - (lo[0] + hi[0]) / 2 * sc, base - (lo[-1] + hi[-1]) / 2 * sc)); BND.append((lo, hi)); cum = hi
        c.line(AX, base, R, base, INK, 3); xlabels(c, yrs, X, base)
        if partial: c.line(AX, top, R, top, GREY, 3, "2 9")              # DOTTED 100% LINE (user, 2 Dec 2026): the world total; the gap under it is the Rest
        rows_ = [[], [], []]
        for e in sorted(ev, key=lambda q: q["year"]):                     # event markers: thin ink line with a short label above the chart
            if not yrs[0] <= e["year"] <= yrs[-1]: fail(f"event year {e['year']} is outside the chart")
            if len(e["label"]) > 24: fail(f"event label over 24 characters: {e['label']}")
            ex = X(e["year"]); hw = max(width("m", e["label"], 18), width("sb", str(e["year"]), 18)) / 2 + 8
            cx = min(max(ex, AX + hw), 948 - hw)                           # label CENTRED over its own line (user, 1 Dec 2026), kept inside the card
            row = next(r_ for r_ in range(3) if all(abs(cx - ox) >= hw + ow for ox, ow in rows_[r_])); rows_[row].append((cx, hw)); up = 48 * row
            lift = 26 if partial else 0                                    # partial charts: labels sit clear of the dotted 100% line (user, 2 Dec 2026: "the time line labels should go a bit higher")
            c.line(ex, top - 6 - up - lift, ex, base, INK, 1.6)
            c.text(cx, top - 33 - up - lift, str(e["year"]), 18, INK, "sb", "m"); c.text(cx, top - 13 - up - lift, e["label"], 18, INK, "m", "m")
    def spread(ys, gap=31):                                              # keep side labels from colliding: a crowded group is spread EVENLY around its layers' centre
        o = sorted(range(len(ys)), key=lambda k: ys[k]); bl = []          # (user, 3 Dec 2026: labels were pushed down onto the layer below, "shift these up so it's clear")
        for k in o:
            bl.append([k])
            while len(bl) > 1:
                a_, b_ = bl[-2], bl[-1]
                pa = sum(ys[q] for q in a_) / len(a_) - (len(a_) - 1) * gap / 2; pb = sum(ys[q] for q in b_) / len(b_) - (len(b_) - 1) * gap / 2
                if pb - (pa + (len(a_) - 1) * gap) < gap: bl[-2:] = [a_ + b_]
                else: break
        out = ys[:]
        for b_ in bl:
            p0 = sum(ys[q] for q in b_) / len(b_) - (len(b_) - 1) * gap / 2
            for j, q in enumerate(b_): out[q] = p0 + j * gap
        over = max(0, max(out) - (base - 6))
        return [y - over for y in out]
    with c.group("labels"):
        for side, anc, xx in ((0, "r", AX - 14), (-1, "l", R + 14)):
            vis = [(i, e[1 + (side == -1)]) for i, e in zip(range(len(S)), ends) if M[i][side] >= 2.0]
            rest_ = 100 - cum[side]
            if partial and rest_ >= 2.0:                                   # both sides (user, 2 Dec 2026: "and also on the left axis")                    # REST LABEL (user, 2 Dec 2026: "something that says Rest so the chart isn't misleading"):
                vis.append((-1, (top + base - cum[side] * sc) / 2))         # the long view has no rest layer, so the empty paper above the layers is labelled
            if partial and side == -1:                                     # LONG VIEW RIGHT AXIS (user, 2 Dec 2026): every player labelled, thin ones (under 2%) with a small
                lab = []                                                   # leader line pointing at their layer; smaller type; wrapped names
                for i in range(len(S)):
                    nm = (S[i].get("short") or S[i]["name"]).split("\n"); lo, hi = BND[i]
                    ty = next((k for k in range(n - 1, -1, -1) if M[i][k] >= 0.5), n - 1) if M[i][-1] < 2.0 else n - 1
                    v_ = M[i][-1]; vt = f"{v_:.1f}%" if 0.05 <= v_ < 2.0 else f"{v_:.0f}%"   # under 2%: one decimal so a small share reads as given (user, 2 Dec 2026: Britain 1.4%, not 1%)
                    lab.append([base - (lo[ty] + hi[ty]) / 2 * sc, 22 + 18 * len(nm), vt, nm, INK, (X(yrs[ty]), base - (lo[ty] + hi[ty]) / 2 * sc), M[i][-1] < 2.0, (hi[-1] - lo[-1]) * sc / 2])
                if rest_ >= 2.0: lab.append([(top + base - cum[-1] * sc) / 2, 40, f"{rest_:.0f}%", ["Rest"], GREY, None, False, 0])
                lab.sort(key=lambda q: q[0]); out = [q[0] for q in lab]
                for a in range(1, len(lab)):
                    need = (lab[a - 1][1] + lab[a][1]) / 2 + 8
                    if out[a] - out[a - 1] < need: out[a] = out[a - 1] + need
                over = max(0, out[-1] + lab[-1][1] / 2 - (base + 4)); out = [y - over for y in out]
                for q, ym in zip(lab, out):
                    y0_ = ym - q[1] / 2
                    c.text(xx, y0_ + 17, q[2], 19, q[4], "sb")
                    for j, ln in enumerate(q[3]): c.text(xx, y0_ + 36 + 18 * j, ln, 16, q[4], "m")
                    if q[5] and (q[6] or abs((y0_ + 11) - q[5][1]) > max(q[7], 6)):   # leader line for thin layers AND any label pushed off its own layer (user, 2 Dec 2026: "Japan needs an arrow")
                        c.line(q[5][0] + 2, q[5][1], xx - 5, y0_ + 11, INK, 1.4)
                continue
            xl = max([len((S[i].get("short") or S[i]["name"]).split("\n")) - 1 for i, _ in vis if i >= 0] or [0]) if side == -1 else 0
            ys = spread([y for _, y in vis], 31 if side == 0 else 46 + 20 * xl)      # right side: stacked two-line labels (user, 1 Dec 2026), so the chart can be wider; wrapped names (3 Dec 2026) get one more line each
            for (i, _), ym in zip(vis, ys):
                if i == -1:
                    if side == 0: c.text(xx, ym - 2, f"{rest_:.0f}%", 21, GREY, "sb", anc); c.text(xx, ym + 18, "Rest", 18, GREY, "m", anc)
                    else: c.text(xx, ym - 2, f"{rest_:.0f}%", 21, GREY, "sb"); c.text(xx, ym + 18, "Rest", 18, GREY, "m")
                    continue
                txt = f"{M[i][side]:.0f}%"
                if side == 0: c.text(xx, ym + 7, txt, 21, INK, "sb", anc)
                else:                                                      # share on top, name under it
                    nl = (S[i].get("short") or S[i]["name"]).split("\n"); y0 = ym - 20 * (len(nl) - 1)
                    c.text(xx, y0 - 2, txt, 21, INK, "sb")
                    for j, nm in enumerate(nl): c.text(xx, y0 + 18 + 20 * j, nm, fit("m", nm, 18, 948 - xx), INK, "m")
        if not ev:
            c.text(AX - 14, top - 14, str(yrs[0]), 20, GREY, "m", "r"); c.text(R + 14, top - 14, str(yrs[-1]), 20, GREY, "m", "l")
        for nt in notes:
            lines = nt["text"].split("\n"); col = "#FFFFFF" if nt.get("colour", "white") == "white" else INK
            for j, ln in enumerate(lines[:3]): c.text(X(nt["year"]), base - nt["share"] * sc + j * 25, ln, 20, col, "m")

def main():
    d = json.load(open(sys.argv[1])); base_checks(d)
    c = Card(); chart_title(c, d["title"][0], d["title"][1], d["title"][2], d["subtitle"])
    {"one_vs_rest": one_vs_rest, "bars100": bars100, "shares": shares}.get(d["type"], lambda *_: fail(f"unknown type {d['type']}"))(d, c)
    c.footer(d["footer"]); c.source(d["source"]); c.save(sys.argv[2])
    aj = sys.argv[2].replace(".svg", ".anim.json")           # still cards use the CLEAN print finish (user, 29 Nov 2026: option C, almost flat colour that still sits on the paper)
    a = json.load(open(aj)) if os.path.exists(aj) else {}
    a["ink_clean"] = float(d.get("ink_clean", 1.0)); json.dump(a, open(aj, "w")); print("wrote", sys.argv[2], "print finish: clean", a["ink_clean"])
if __name__ == "__main__": main()
