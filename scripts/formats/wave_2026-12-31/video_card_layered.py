#!/usr/bin/env python3
"""True Economy Shorts card video, FLAT style (user-approved 22 Nov 2026, new default for Daily Post and Markets Daily non-stock cards).
Same background as the Animated Shorts: the card paper (assets_public/True-Economy_card-paper_*.png) full frame, unchanged; NO black banner/tab,
NO cut-paper edge, NO shadow; the chart canvas (948x1300 at 2x, origin 132,620) is printed onto it with the printed-ink finish (scripts/anim_shared/ink.py).
Animations (ribbon streaks, pulses, chevrons, sweep) work exactly as in video_card_legacy.py. Also "vflow" (26 Nov 2026): VERTICAL top-to-bottom ribbons [ys, xs0, xs1, yd, xd0, xd1, colour] with streaks running down (jellyfish flow, see make_post_jelly.py). usage: python3 video_card_flat.py chart.svg out.mp4 [ignored background arg]
env: LOOP_LEN, AUDIO, SEED as before. The previous look (banner + torn paper + topic background) is scripts/video_card_legacy.py."""
import sys, re, subprocess, math, random, os, json
import numpy as np
from PIL import ImageChops, Image, ImageDraw, ImageFilter
SVG, OUT = sys.argv[1], sys.argv[2]
W, H, FPS = 2160, 3840, 30
DUR = round(float(os.environ.get("LOOP_LEN", 10)) * FPS) / FPS
AUDIO = os.environ.get("AUDIO")
CH_X, CH_Y = 132, 620
rng = np.random.default_rng(7)
random.seed(int(os.environ.get("SEED", 7)))
_here = os.path.dirname(os.path.abspath(__file__))
for _d in (os.path.join(_here, "anim_shared"), "/tmp/tev/scripts/anim_shared"):
    if os.path.exists(os.path.join(_d, "ink.py")): sys.path.insert(0, _d); break
from ink import Inker, solid_for
INK = Inker(W, H)
import json
svg = open(SVG).read()
groups = dict(re.findall(r'<g id="(\w+)">(.*?)\n</g>', svg, re.S))   # group closes on its own line, so flags may nest <g>
def render(ids, name):
    body = "".join(f'<g id="{i}">{groups[i]}</g>' for i in ids)
    open(f"/tmp/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 948 1300" width="1896" height="2600">{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", "1896", f"/tmp/{name}.svg", "-o", f"/tmp/{name}.png"], check=True)
    return Image.open(f"/tmp/{name}.png").convert("RGBA")        # flat RGBA; the printed-ink finish is applied to the whole frame (anim_shared/ink.py)
TOPG = [g for g in groups if g == "labels" or g.startswith("top")]       # drawn above the animation
STATICG = [g for g in groups if g not in TOPG]                           # title, body, footer, source ... never move
chart_static = Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)); chart_static.alpha_composite(render(STATICG, "ly_static"))
L_top = render(TOPG, "ly_top") if TOPG else None
AJ = SVG.replace(".svg", ".anim.json")
anim = json.load(open(AJ)) if os.path.exists(AJ) else {}
if "flow" not in anim and os.path.exists(SVG.replace(".svg", ".ribbons.json")):
    anim["flow"] = json.load(open(SVG.replace(".svg", ".ribbons.json")))
if "ink_clean" in anim: INK = Inker(W, H, clean=anim.pop("ink_clean"))     # cleaner print finish, set by still_chart.py for the four still chart series only
if not anim and os.environ.get("SWEEP") == "1": anim["sweep"] = {"rgb": [54, 112, 208], "alpha": 0.10}     # default sweep REMOVED (user, 7 Nov): static cards get no animation unless SWEEP=1
_MOVING = any(v for k, v in anim.items() if k not in ("red_behind", "flow_arrows"))      # anything that moves (flow, pulse, arrows, sweep ...)
if _MOVING and not solid_for(True) and getattr(INK, "solid", True):        # user 4 Dec 2026: moving videos keep the textured paper + printed ink
    INK = Inker(W, H, solid=False)
print("animation layers:", list(anim), flush=True)

PCOL = {"#3A6FC4": (54, 112, 208), "#B5CBE6": (54, 112, 208),
        "#D94437": (217, 68, 55), "#2E8F6C": (36, 153, 114), "#3B3A38": (70, 68, 64), "#C4BFB6": (140, 134, 124), "#FFF205": (217, 205, 0), "#EDE22E": (208, 199, 30), "#E8B83A": (232, 178, 36)}
class _PC(dict):                                   # streak colour for ANY ribbon colour (look options recolour ribbons): the ribbon's own hex, a little deeper
    def get(s, col, default=None):
        if col in s: return s[col]
        try: return tuple(int(int(str(col)[i:i + 2], 16) * 0.9) for i in (1, 3, 5))
        except Exception: return default
PCOL = _PC(PCOL)
_LO = os.environ.get("LOGO_OUT"); _LO_IM = None    # look options: logo OUTSIDE the card, "x,y,logo.png" (x,y = top-left in 1080x1920 frame px; the png is at 2x)
if _LO:
    _lx, _ly, _lp = _LO.split(",", 2); _LO_IM = (int(round(float(_lx) * 2)), int(round(float(_ly) * 2)), np.asarray(Image.open(_lp).convert("RGBA")))
parts = []
for (xs, ys0, ys1, xd, yd0, yd1, col) in anim.get("flow", []):
    hgt = ((ys1 - ys0) + (yd1 - yd0)) / 2; ln = abs(xd - xs) + abs((yd0 - ys0)) * 0.3
    n = int(max(3, round(hgt * ln / 27 ** 2)))
    cyc = int(min(8, max(1, round(62 * DUR / max(ln, 1)))))
    for i in range(n):
        parts.append((xs, ys0, ys1, xd, yd0, yd1, (i + rng.random() * 0.8) / n, rng.random(), cyc, PCOL.get(col, (54, 112, 208))))
for (ys, xs0, xs1, yd, xd0, xd1, col) in anim.get("vflow", []):          # VERTICAL ribbons (top-to-bottom flow): stored transposed, streaks run downward
    wid = ((xs1 - xs0) + (xd1 - xd0)) / 2; ln = abs(yd - ys) + abs(xd0 - xs0) * 0.3
    n = int(max(3, round(wid * ln / 27 ** 2)))
    cyc = int(min(8, max(1, round(62 * DUR / max(ln, 1)))))
    for i in range(n):
        parts.append((ys, xs0, xs1, yd, xd0, xd1, (i + rng.random() * 0.8) / n, rng.random(), cyc, PCOL.get(col, (54, 112, 208)), True))
FLOW_ARROWS = bool(anim.get("flow_arrows")) or os.environ.get("FLOW_ARROWS") == "1"; AH_L, AH_W = 17, 11     # opt-in (anim key "flow_arrows": true): arrow head on every flow streak, kept inside the ribbon (user 4 Dec 2026)
BEHIND = bool(anim.get("red_behind"))     # red ribbon sits BEHIND the other ribbons: its flow bits are hidden wherever a non-red ribbon covers it (user 13 Nov)
FRONT_MASK = None
# RIBBON CLIP (user, 3 Dec 2026: "make sure none of the little flow things go outside the charts"): every streak is clipped to the
# union of the ribbon shapes, so no streak can spill past a ribbon edge (thin ribbons, steep curves, the 8 px line width).
RIB_MASK = None
if anim.get("flow") or anim.get("vflow"):
    RIB_MASK = Image.new("L", (1896, 2600), 0); _rm = ImageDraw.Draw(RIB_MASK)
    for _key in ("flow", "vflow"):
        for (xs, ys0, ys1, xd, yd0, yd1, col) in anim.get(_key, []):
            xm = (xs + xd) / 2; qs = [i / 120 for i in range(121)]
            top = [((xs*(1-q)**3 + 3*xm*(1-q)**2*q + 3*xm*(1-q)*q*q + xd*q**3) * 2, (ys0*((1-q)**3 + 3*(1-q)**2*q) + yd0*(3*(1-q)*q*q + q**3)) * 2) for q in qs]
            bot = [((xs*(1-q)**3 + 3*xm*(1-q)**2*q + 3*xm*(1-q)*q*q + xd*q**3) * 2, (ys1*((1-q)**3 + 3*(1-q)**2*q) + yd1*(3*(1-q)*q*q + q**3)) * 2) for q in qs]
            poly = top + bot[::-1]
            if _key == "vflow": poly = [(y_, x_) for (x_, y_) in poly]
            _rm.polygon(poly, fill=255)
    RIB_MASK = RIB_MASK.filter(ImageFilter.MinFilter(3))       # 1 px inside the edge, so the final soft blur stays inside too
if BEHIND:
    FRONT_MASK = Image.new("L", (1896, 2600), 0); _md = ImageDraw.Draw(FRONT_MASK)
    for (xs, ys0, ys1, xd, yd0, yd1, col) in anim.get("flow", []):
        if PCOL.get(col) == (217, 68, 55): continue
        xm = (xs + xd) / 2; qs = [i / 80 for i in range(81)]
        top = [((xs*(1-q)**3 + 3*xm*(1-q)**2*q + 3*xm*(1-q)*q*q + xd*q**3) * 2, (ys0*((1-q)**3 + 3*(1-q)**2*q) + yd0*(3*(1-q)*q*q + q**3)) * 2) for q in qs]
        bot = [((xs*(1-q)**3 + 3*xm*(1-q)**2*q + 3*xm*(1-q)*q*q + xd*q**3) * 2, (ys1*((1-q)**3 + 3*(1-q)**2*q) + yd1*(3*(1-q)*q*q + q**3)) * 2) for q in qs]
        _md.polygon(top + bot[::-1], fill=255)
# LAYERED BITS (user 19 Dec 2026: flow bits must not run over ribbons that sit in front): flows are listed in drawing order, back to front;
# each ribbon's streaks are clipped to its own shape minus every ribbon drawn after it.
def _shape(f_):
    xs, ys0, ys1, xd, yd0, yd1 = f_[:6]; xm = (xs + xd) / 2; qs = [i / 160 for i in range(161)]; im = Image.new("L", (1896, 2600), 0)
    e = lambda a_, b_: [((xs*(1-q)**3 + 3*xm*(1-q)**2*q + 3*xm*(1-q)*q*q + xd*q**3) * 2, (a_*((1-q)**3 + 3*(1-q)**2*q) + b_*(3*(1-q)*q*q + q**3)) * 2) for q in qs]
    ImageDraw.Draw(im).polygon(e(ys0, yd0) + e(ys1, yd1)[::-1], fill=255); return im
BEHIND = False; _fl = anim.get("flow", []); _sh = [_shape(f_) for f_ in _fl]; LAYM = []; _front = Image.new("L", (1896, 2600), 0)
for _m in reversed(_sh):
    _own = ImageChops.subtract(_m.filter(ImageFilter.MinFilter(3)), _front.filter(ImageFilter.MaxFilter(3))); LAYM.insert(0, (_own, _own.getbbox())); _front = ImageChops.lighter(_front, _m)
_key = {tuple(f_[:6]): i for i, f_ in enumerate(_fl)}
def bez(p0, p1, p2, p3, t):
    u = 1 - t; return u*u*u*p0 + 3*u*u*t*p1 + 3*u*t*t*p2 + t*t*t*p3
def chart_state(t):
    img = chart_static.copy()
    lay = Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    lay_red = Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)) if BEHIND else None; d_red = ImageDraw.Draw(lay_red) if BEHIND else None
    lay_s = Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)); fls = [Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)) for _ in _fl]; fds = [ImageDraw.Draw(l_) for l_ in fls]
    for (xs, ys0, ys1, xd, yd0, yd1, ph, u, cyc, rgb, *vv) in parts:            # money streaks along ribbons (vv = vertical flag)
        d_s = fds[_key[(xs, ys0, ys1, xd, yd0, yd1)]]
        tt = (ph + cyc * t / DUR) % 1.0
        xm = (xs + xd) / 2
        def pos(q):
            x = bez(xs, xm, xm, xd, q); yt = bez(ys0, ys0, yd0, yd0, q); yb = bez(ys1, ys1, yd1, yd1, q)
            uu = u
            if FLOW_ARROWS:                       # keep the whole arrow head inside its ribbon (user 4 Dec 2026)
                th = abs(yb - yt) * 2; pad = AH_W + 4
                uu = (pad + u * (th - 2 * pad)) / th if th > 2 * pad + 2 else 0.5
            p = (x * 2, (yt * (1 - uu) + yb * uu) * 2)
            return (p[1], p[0]) if vv else p
        q0 = tt; q1 = max(0.0, tt - 26 / max(abs(xd - xs) * 2, 1))
        edge = min(1.0, tt / 0.1, (1 - tt) / 0.1)
        al = int(255 * 0.5 * max(edge, 0))
        if al > 2: (d_red if (BEHIND and tuple(rgb) == (217, 68, 55)) else d_s).line([pos(q1), pos(q0)], fill=tuple(rgb) + (al,), width=8)
        if al > 2 and FLOW_ARROWS:                # little arrow head on the front of each streak, pointing the way it travels
            (hx, hy), (bx, by) = pos(q0), pos(max(0.0, q0 - 0.004)); dx, dy = hx - bx, hy - by; dn = (dx * dx + dy * dy) ** 0.5
            if dn > 1e-6:
                dx, dy = dx / dn, dy / dn
                (d_red if (BEHIND and tuple(rgb) == (217, 68, 55)) else d_s).polygon([(hx + dx * AH_L, hy + dy * AH_L), (hx - dy * AH_W, hy + dx * AH_W), (hx + dy * AH_W, hy - dx * AH_W)], fill=tuple(rgb) + (al,))
    for l_, (m_, bb_) in zip(fls, LAYM):
        if bb_:
            c_ = l_.crop(bb_); c_.putalpha(ImageChops.multiply(c_.getchannel("A"), m_.crop(bb_))); lay_s.alpha_composite(c_, bb_[:2])
    if RIB_MASK is not None:                                                         # clip every streak to the ribbons (user 3 Dec)
        lay_s.putalpha(ImageChops.multiply(lay_s.getchannel("A"), RIB_MASK))
        if BEHIND: lay_red.putalpha(ImageChops.multiply(lay_red.getchannel("A"), RIB_MASK))
    lay = Image.alpha_composite(lay, lay_s)
    d = ImageDraw.Draw(lay)      # FIX 3 Dec: alpha_composite returns a NEW image; without this the arrows/pulse/dots below drew into the discarded layer
    for (dx_, dy_, dr_, drgb, dph, damp) in anim.get("dots", []):                   # twinkling dots: a soft white ripple travels across the dot grid, one pass per loop (periodic, so first frame = last frame)
        kk = 0.5 - 0.5 * math.cos(2 * math.pi * 8 * ((t / DUR + dph) % 1.0)); kk = kk ** 1.2
        if kk > 0.01: d.ellipse([(dx_ - dr_) * 2, (dy_ - dr_) * 2, (dx_ + dr_) * 2, (dy_ + dr_) * 2], fill=tuple(drgb) + (int(255 * damp * kk),))
    for (px, py, pw, ph_, rgb, cyc, rad) in anim.get("pulse", []):                # flashing rectangles (tile flash)
        k = 0.5 + 0.5 * math.sin((t / DUR) * 2 * math.pi * (cyc or max(1, round(DUR))) - math.pi / 2)
        d.rounded_rectangle([px * 2, py * 2, (px + pw) * 2, (py + ph_) * 2], radius=rad * 2, fill=tuple(rgb) + (int(255 * 0.45 * k),))
    for (ax, ay, aw, ah, argb, an, aalpha, asize, *_shp) in anim.get("arrows", []):
        ashape = _shp[0] if _shp else "arrow"; adir = _shp[1] if len(_shp) > 1 else "up"; avoid = _shp[2] if len(_shp) > 2 else []; fixcyc = _shp[3] if len(_shp) > 3 else None      # direction: "up" (growth) or "down" (fall); never sideways        # constant upward flow of solid rounded arrows inside a rectangle (focal gain block)
        rr = random.Random(int(ax * 7 + ay * 13 + aw))                             # fixed positions/phases/speeds/sizes -> identical every loop
        xs_ = [(i + rr.random()) / an for i in range(an)]; rr.shuffle(xs_)          # random look, but spread evenly across the width
        for i in range(an):
            cx = ax + aw * (0.06 + 0.88 * xs_[i]); ph = rr.random(); cyc = rr.choice([1, 1, 2]); cyc = fixcyc or cyc; sz = asize * (0.75 + 0.5 * rr.random())
            q = (ph + cyc * t / DUR) % 1.0                                           # 0 = bottom edge, 1 = top edge; integer cycles per loop = seamless
            cy = ay + ah * ((1 - q) if adir == "up" else q); edge = min(1.0, q / 0.16, (1 - q) / 0.16)
            al = int(255 * aalpha * max(edge, 0))
            for (rx, ry, rw_, rh_) in avoid:                                         # fade chevrons near text boxes so the text stays readable
                dd = math.hypot(max(rx - cx, 0, cx - rx - rw_), max(ry - cy, 0, cy - ry - rh_))
                al = int(al * (0.1 + 0.9 * min(1.0, dd / 30.0)))
            if al > 3:
                    if ashape == "chevron":                                         # thin open chevron "^" (first style)
                        a_, b_ = sz * 0.9, sz * 0.55
                        cpts = [(cx - a_, cy + b_), (cx, cy - b_), (cx + a_, cy + b_)] if adir == "up" else [(cx - a_, cy - b_), (cx, cy + b_), (cx + a_, cy - b_)]
                        d.line([(x_ * 2, y_ * 2) for x_, y_ in cpts], fill=tuple(argb) + (al,), width=max(2, int(sz * 0.42 * 2)), joint="curve")
                    else:                                                           # solid rounded up-arrow sprite
                        u = sz; H_ = u * 1.08
                        spr = (ARROW_MASK if adir == "up" else ARROW_MASK.transpose(Image.FLIP_TOP_BOTTOM)).resize((max(2, int(u * 2)), max(2, int(H_ * 2))), Image.LANCZOS).point(lambda v: v * al // 255)
                        lay.paste(tuple(argb) + (255,), (int((cx - u / 2) * 2), int((cy - H_ / 2) * 2)), spr)
    if "sweep" in anim:                                                              # soft diagonal light band, offscreen at t=0 and t=DUR
        sw = anim["sweep"]; u = t / DUR; cx = -300 + (1896 + 600) * u
        band = Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
        a = int(255 * sw.get("alpha", 0.1))
        bd.polygon([(cx - 120, 0), (cx + 120, 0), (cx + 120 - 700, 2600), (cx - 120 - 700, 2600)], fill=tuple(sw.get("rgb", [54, 112, 208])) + (a,))
        lay = Image.alpha_composite(lay, band.filter(ImageFilter.GaussianBlur(40)))
    if BEHIND:                                                                       # red bits behind the blue ribbons: cut them out under the blue ribbons, then blue bits go on top
        ra = lay_red.getchannel("A"); ra = Image.composite(Image.new("L", ra.size, 0), ra, FRONT_MASK.filter(ImageFilter.GaussianBlur(0.8)))
        lay_red.putalpha(ra); lay = Image.alpha_composite(lay_red, lay)
    lay = lay.filter(ImageFilter.GaussianBlur(0.9)) if parts else lay
    img.alpha_composite(lay)
    if L_top is not None: img.alpha_composite(L_top)
    return np.asarray(img)   # RGBA uint8


def _make_arrow_mask():
    """rounded up-arrow mask (like the reference): polygon -> blur -> threshold -> soft edge"""
    S = 256; im = Image.new("L", (S, int(S * 1.08)), 0); dd = ImageDraw.Draw(im)
    P = [(0.50, 0.00), (1.00, 0.50), (0.93, 0.57), (0.64, 0.45), (0.64, 1.08), (0.36, 1.08), (0.36, 0.45), (0.07, 0.57), (0.00, 0.50)]
    pad = 14; dd.polygon([(pad + x * (S - 2 * pad), pad + y * (S - 2 * pad)) for x, y in P], fill=255)
    im = im.filter(ImageFilter.GaussianBlur(9)).point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.GaussianBlur(1.6))
    return im
ARROW_MASK = _make_arrow_mask()


# ---------------- encode: transparent RGBA chart placed on the full-frame paper, printed-ink finish ----------------
STATIC_ONLY = not parts and not any(k in anim for k in ("dots", "pulse", "arrows", "sweep"))
# ---------------- TIKTOK COPY (user rule, 4 Dec 2026): env TT_RIGHT=<card x, normally 840> ----------------
# TikTok's like / comment / share column sits over the right edge of the picture. For the TikTok copy ONLY, the focal part of the
# card (everything except the headline, logo, footer line and source) is made a little smaller, anchored on its own left edge and
# vertical centre, so that it ends at card x TT_RIGHT and leaves clear paper under the buttons. Proportions, numbers, animation and
# text are untouched (one uniform scale); headline, logo, footer and source stay exactly where they are. If the focal part already
# ends at or left of TT_RIGHT nothing needs changing: the script says so and exits with code 7 (no TikTok copy needed).
TT = os.environ.get("TT_RIGHT"); TT_S = None
if TT:
    KEEPG = [g for g in groups if g in ("title", "logo", "footer", "source")]
    keep_img = render(KEEPG, "ly_keep") if KEEPG else Image.new("RGBA", (1896, 2600), (0, 0, 0, 0))
    band_groups = [g for g in groups if g not in KEEPG]
    if not band_groups: print("tt: nothing to move", flush=True); sys.exit(7)
    _al = np.asarray(render(band_groups, "ly_band"))[..., 3] > 8; _xs = np.where(_al.any(0))[0]; _ys = np.where(_al.any(1))[0]
    bx0, bx1, by0, by1 = int(_xs[0]), int(_xs[-1]), int(_ys[0]), int(_ys[-1]); Rpx = int(round(float(TT) * 2))
    if bx1 <= Rpx + 4:
        print(f"tt: the chart already ends at card x {bx1 / 2:.0f} (limit {float(TT):.0f}) - no TikTok copy needed, use the main video", flush=True); sys.exit(7)
    TT_S = (Rpx - bx0) / (bx1 - bx0)
    TT_OFF = (int(round(bx0 * (1 - TT_S))), int(round((by0 + by1) / 2 * (1 - TT_S))))
    chart_static = Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)); _sb = [g for g in STATICG if g not in KEEPG]
    if _sb: chart_static.alpha_composite(render(_sb, "ly_static_band"))
    # safety: the smaller chart must not land on the headline, logo, footer or source
    _k = np.asarray(keep_img)[..., 3] > 40; _b0 = np.asarray(render(band_groups, "ly_band"))
    _bs = Image.new("RGBA", (1896, 2600), (0, 0, 0, 0)); _bs.alpha_composite(Image.fromarray(_b0).resize((int(round(1896 * TT_S)), int(round(2600 * TT_S))), Image.LANCZOS), TT_OFF)
    _before = int((_k & (_b0[..., 3] > 40)).sum()); _after = int((_k & (np.asarray(_bs)[..., 3] > 40)).sum())
    if _after > _before + 400:
        print(f"tt: STOP - the smaller chart would overlap the headline/footer ({_after - _before} px). Rebuild the card with its own narrower layout (env RIGHT={float(TT):.0f} in the card script) or use the main video", flush=True); sys.exit(8)
    print(f"tt: focal part scaled to {TT_S * 100:.0f}% (right edge card x {bx1 / 2:.0f} -> {float(TT):.0f})", flush=True)
def frame(t):
    c = chart_state(t)
    if TT_S:
        cb = (c if isinstance(c, Image.Image) else Image.fromarray(np.asarray(c))).convert("RGBA")
        cb = cb.resize((int(round(1896 * TT_S)), int(round(2600 * TT_S))), Image.LANCZOS)
        out = keep_img.copy(); out.alpha_composite(cb, TT_OFF); c = np.asarray(out)
    full = np.zeros((H, W, 4), np.uint8); full[CH_Y:CH_Y + 2600, CH_X:CH_X + 1896] = c
    if _LO_IM:
        x_, y_, li = _LO_IM; full[y_:y_ + li.shape[0], x_:x_ + li.shape[1]] = li
    return INK.compose(full)
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       *(["-i", AUDIO] if AUDIO else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]), "-t", f"{DUR:.4f}", "-c:v", "libx264", "-preset", "slow", "-crf", "10",
                       "-vf", "scale=-2:" + os.environ.get("OUT_H", "3840") + ":flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k" if AUDIO else "64k", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
n = int(DUR * FPS); cached = None
for f in range(n):
    if STATIC_ONLY and cached is not None: b = cached
    else:
        b = np.ascontiguousarray(frame(f / FPS)).tobytes()
        if STATIC_ONLY: cached = b
    ff.stdin.write(b)
    if f % 30 == 0: print("frame", f, flush=True)
ff.stdin.close(); ff.wait()
print("done", OUT)
