#!/usr/bin/env python3
"""True Economy look options (user, 5 Dec 2026): with every queued post, show SIX other looks of the same card as stills, A to F,
so the user can reply with a letter and have that look posted instead. The data, wording and numbers never change.

  look_options.py make CHART.svg OUTPREFIX [--moving] [--lock "#hex,#hex"] [--free-red] [--seed N]
      -> OUTPREFIX-opt-A.svg ... -opt-F.svg (+ .anim.json when the card has one), OUTPREFIX-options.png (the sheet to send),
         OUTPREFIX-options.json (what each letter changes)
  look_options.py apply OUTPREFIX LETTER DEST.svg
      -> copies that option over DEST.svg (+ DEST.anim.json) and prints the env the video step needs (TE_BG_RGB=..., TE_SOLID=...)

What an option may change (each option changes at least three of these, and no two options are alike):
  title size (the main title ALWAYS stays above the chart), where the takeaway line sits (under the chart or under the title),
  chart size (88-100%) and position inside the safe zone, logo corner, background (the current cream up to white, never darker;
  paper texture only with --moving), and the colour scheme (te_lib.FAMILIES, approved 5 Dec 2026).
Colour rules: red and its tints are never touched and never used as a scheme's family (red = the gap / the problem) unless --free-red;
every hex in --lock keeps its colour (country and thing colours: China red, US blue ...); ink, greys and taupe are never touched.
Works on the finished card SVG (groups title / footer / source / logo, everything else = the chart), so it covers every card series.
Not covered here (they live inside each chart template): bar width, axis style, element order."""
import sys, os, re, json, subprocess, random, shutil, itertools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
W, H = 948, 1300
FAM = {"blue": ("#B3CDEC", "#3670D0", "#0F4498"), "red": ("#EFA9A3", "#D94437", "#9F130E"), "green": ("#B2DCCE", "#249972", "#006A49"),
       "gold": ("#F7E5B6", "#F0C33A", "#BC9400"), "navy": ("#C2D1F4", "#22387F", "#0E1D5C"), "plum": ("#EDC1E4", "#A8479B", "#751D6B"),
       "orange": ("#F0C8A8", "#E58A2E", "#AE5F00")}
OLD = {"#84509F": "plum", "#D4688F": "plum", "#8A9A46": "green"}                 # retired colours still found in older cards
KNOWN = {h.upper(): (f, i) for f, t in FAM.items() for i, h in enumerate(t)}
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
        if h in KNOWN or h in OLD or h in out or chroma(h) < 0.035: continue
        best = min(cols, key=lambda c: abs(math.atan2(math.sin(hue(h) - hue(c)), math.cos(hue(h) - hue(c)))), default=None)
        if best is None or best not in mp: continue
        if abs(math.atan2(math.sin(hue(h) - hue(best)), math.cos(hue(h) - hue(best)))) > 0.45: continue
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
    else:                                                          # "lead": different clear colours lead, same strength as the original
        order = [f for f in rot]; tgt = []
        for i, c in enumerate(cols):
            f0, st = KNOWN.get(c, (None, 1)); tgt.append(FAM[order[i % len(order)]][st if st in (0, 1, 2) else 1])
    return {c: t for c, t in zip(cols, tgt) if c != t}
def make(svg_path, pre, moving, lock, free_red, seed):
    svg = open(svg_path).read(); groups = dict(GROUP.findall(svg))
    FIX = [g for g in ("title", "footer", "source", "logo") if g in groups]; CH = [g for g in groups if g not in FIX]
    if "title" not in groups or not CH: print("no title/chart groups: no options for this card"); return 3
    M = {g: np.asarray(raster(f"<g>{groups[g]}</g>"))[..., 3] > 8 for g in FIX}
    M["chart"] = np.asarray(raster("".join(f"<g>{groups[g]}</g>" for g in CH)))[..., 3] > 8
    B = {k: bbox(v) for k, v in M.items()}
    anim_p = svg_path.replace(".svg", ".anim.json"); anim = json.load(open(anim_p)) if os.path.exists(anim_p) else None
    rib_p = svg_path.replace(".svg", ".ribbons.json")
    if anim is not None and "flow" not in anim and os.path.exists(rib_p): anim["flow"] = json.load(open(rib_p))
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
    used_locked = {KNOWN[h][0] for h in seen if h in KNOWN and not ok(h)}             # families already on the card through locked colours
    fams = [f for f in ("blue", "green", "navy", "plum", "orange") if f not in used_locked]
    accents = [a for a in ("gold", "navy", "plum", "green") if a not in used_locked]
    rng = random.Random(seed)
    # ---- every layout that fits
    T, F, S, L, C = (B.get(k) for k in ("title", "footer", "source", "logo", "chart"))
    def fixed_layout(ts, foot, logo):
        pos = {}; masks = {}
        pos["title"] = (ts, T[0], T[1]); tb = T[1] + (T[3] - T[1]) * ts
        if F:
            pos["footer"] = (1.0, F[0], tb + 18) if foot == "under title" else (1.0, F[0], F[1])
        if S: pos["source"] = (1.0, S[0], S[1])
        if L:
            lw, lh = L[2] - L[0], L[3] - L[1]
            if logo == "bottom right": pos["logo"] = (1.0, L[0], L[1])
            elif logo == "top right": pos["logo"] = (1.0, W - lw - (W - L[2]), T[1] + 2)
            else:                                                                      # bottom left: the source line moves to the right edge
                if foot != "under title" or not S: return None
                pos["logo"] = (1.0, 0, H - lh - (H - L[3])); pos["source"] = (1.0, W - (S[2] - S[0]), S[1])
        for k, (s, x, y) in pos.items():
            masks[k], inside = placed(M[k], B[k], s, x, y)
            if not inside: return None
        ks = list(masks)
        for a, b in itertools.combinations(ks, 2):
            if (grow(masks[a], 8) & masks[b]).any(): return None
        return pos, masks
    layouts = []
    for ts in (1.0, 0.88):
        for foot in (["under chart", "under title"] if F else ["under chart"]):
            for logo in (["bottom right", "top right", "bottom left"] if L else ["none"]):
                fl = fixed_layout(ts, foot, logo)
                if not fl: continue
                pos, masks = fl; block = grow(np.logical_or.reduce(list(masks.values())), 12)
                cw, ch = C[2] - C[0], C[3] - C[1]
                for cs in (1.0, 0.94, 0.88):
                    w, h = cw * cs, ch * cs
                    for al, x in (("left", C[0]), ("centre", (W - w) / 2), ("right", W - w - (W - C[2]) * 0)):
                        if cs == 1.0 and al != "left": continue
                        good = []
                        for y in range(0, H - int(h), 14):
                            m, inside = placed(M["chart"], C, cs, x, y)
                            if inside and not (m & block).any(): good.append(y)
                        if cs == 1.0 and ts == 1.0 and foot == "under chart" and logo in ("bottom right", "none") and C[1] not in good: good.append(C[1])   # the original spot always counts
                        if not good: continue
                        for vn, y in (("high", min(good)), ("low", max(good)), ("middle", sorted(good)[len(good) // 2])):
                            layouts.append({"title": "full size" if ts == 1.0 else "smaller", "takeaway": foot, "logo": logo, "chart size": f"{round(cs * 100)}%",
                                            "chart place": f"{vn} {al}", "_pos": pos, "_chart": (cs, x, y)})
    if not layouts: print("no layout fits: no options for this card"); return 3
    schemes = [("keep", None, None, None)]
    if cols and len(cols) <= 2:                                      # one or two colours: a ramp has nothing to work on -> change which clear colours they are
        clear = [f for f in ("plum", "green", "navy", "orange", "blue") if f not in used_locked]
        for k in range(len(clear)): schemes.append(("lead", None, None, clear[k:] + clear[:k]))
    elif cols:
        for f in fams:
            for a in accents:
                if a != f: schemes.append(("family", f, a, None))
        for f, a in (("blue", "orange"), ("navy", "orange"), ("green", "navy"), ("plum", "gold"), ("blue", "plum")):
            if f in fams and a not in used_locked and len(cols) >= 4: schemes.append(("two", f, a, None))
        clear = [f for f in ("plum", "green", "orange", "navy", "gold", "blue") if f not in used_locked]
        for k in range(len(clear)): schemes.append(("lead", None, None, clear[k:] + clear[:k]))
    def sname(sc):
        k, f, a, r = sc
        return "as now" if k == "keep" else f"{f} dark to light, {a} on the leader" if k == "family" else f"{f} then {a}" if k == "two" else (f"{r[0]} and {r[1]}" if len(cols) > 1 else f"{r[0]}")
    bgs = [(n, False) for n in BGS] + ([(n, True) for n in ("cream", "white")] if moving else [])
    DIMS = ("title", "takeaway", "logo", "chart size", "chart place", "colours", "background")
    cur = {"title": "full size", "takeaway": "under chart", "logo": "bottom right" if L else "none", "chart size": "100%", "chart place": "", "colours": "as now", "background": "cream, textured" if moving else "cream"}
    picked = []; tries = 0
    while len(picked) < 6 and tries < 4000:
        tries += 1; lay = rng.choice(layouts); sc = rng.choice(schemes) if rng.random() < 0.8 else schemes[0]; bg = rng.choice(bgs)
        o = {k: v for k, v in lay.items()}; o["colours"] = sname(sc); o["_scheme"] = sc; o["background"] = bg[0] + (", textured" if bg[1] else ""); o["_bg"] = bg
        diff = lambda a, b: sum(1 for d in DIMS if d != "chart place" and a[d] != b[d]) + (1 if a.get("_chart") != b.get("_chart") and a["chart size"] == b["chart size"] else 0)
        need = 3 if tries < 2500 else 2
        if diff(o, cur) < need or any(diff(o, p) < need for p in picked): continue
        if any(p["colours"] == o["colours"] and o["colours"] != "as now" for p in picked): continue
        lead = lambda q: (scheme_map(cols, *q["_scheme"]) or {}).get(cols[0]) if cols else None
        if cols and o["colours"] != "as now" and tries < 3000 and any(lead(p) == lead(o) for p in picked if p["colours"] != "as now"): continue   # each option leads with a different colour
        if sum(1 for p in picked if p["colours"] == "as now") >= (1 if cols else 6) and o["colours"] == "as now": continue
        picked.append(o)
    if not picked: print("could not build distinct options"); return 3
    # ---- write each option
    def wrap(content, s, x, y, bb):
        return f'<g transform="translate({x - s * bb[0]:.2f},{y - s * bb[1]:.2f}) scale({s:.4f})">{content}</g>'
    paper = None
    meta = {}; tiles = []
    for letter, o in zip("ABCDEF", picked):
        mp = with_tints(scheme_map(cols, *o["_scheme"]), seen, cols); out = svg
        cs, cx, cy = o["_chart"]
        for g in groups:
            if g in FIX:
                if g not in o["_pos"]: continue
                s, x, y = o["_pos"][g]; new = wrap(groups[g], s, x, y, B[g])
            else: new = wrap(recolour(groups[g], mp), cs, cx, cy, C)
            out = out.replace(f'<g id="{g}">{groups[g]}\n</g>', f'<g id="{g}">{new}\n</g>', 1)
        op = f"{pre}-opt-{letter}.svg"; open(op, "w").write(out)
        if anim is not None:
            tx, ty = cx - cs * C[0], cy - cs * C[1]; a2 = json.loads(json.dumps(anim))
            fx = lambda v: tx + cs * v; fy = lambda v: ty + cs * v
            a2["flow"] = [[fx(a), fy(b), fy(c), fx(d), fy(e), fy(f), mp.get(str(col).upper(), col)] for a, b, c, d, e, f, col in a2.get("flow", [])]
            a2["vflow"] = [[fy(a), fx(b), fx(c), fy(d), fx(e), fx(f), mp.get(str(col).upper(), col)] for a, b, c, d, e, f, col in a2.get("vflow", [])]
            for k in ("flow", "vflow"):
                if not a2[k]: a2.pop(k)
            other = [k for k in a2 if k not in ("flow", "vflow", "red_behind", "flow_arrows", "ink_clean")]
            if other and (cs != 1.0 or abs(tx) > 0.5 or abs(ty) > 0.5): o["_note"] = f"animation layers {other} are not moved by this tool yet"
            json.dump(a2, open(op.replace(".svg", ".anim.json"), "w"))
        rgb = BGS[o["_bg"][0]]; tex = o["_bg"][1]
        meta[letter] = {k: v for k, v in o.items() if not k.startswith("_")} | {"svg": os.path.basename(op), "env": {"TE_BG_RGB": ",".join(map(str, rgb)), "TE_SOLID": "0" if tex else "1"}, "colour_map": mp} | ({"note": o["_note"]} if "_note" in o else {})
        card = raster("".join(f'<g>{c}</g>' for c in dict(GROUP.findall(out)).values()), 1)
        if tex:
            import glob
            pp = sorted(glob.glob(os.path.join(HERE, "..", "assets_public", "*card-paper_1080x1920.png")))
            if pp:
                a = np.asarray(Image.open(pp[0]).convert("RGB"), np.float32); a = a - a.mean((0, 1)) + np.array(rgb, np.float32); tile = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
            else: tile = Image.new("RGB", (1080, 1920), rgb)
        else: tile = Image.new("RGB", (1080, 1920), rgb)
        tile.paste(card, (66, 310), card); tiles.append(tile)
    TW, TH = 600, 1067; ui = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s)
    rows = (len(tiles) + 2) // 3; sheet = Image.new("RGB", (3 * TW + 4 * 30, rows * (TH + 150) + 30), (222, 222, 222)); d = ImageDraw.Draw(sheet)
    for i, (letter, t) in enumerate(zip("ABCDEF", tiles)):
        x, y = 30 + (i % 3) * (TW + 30), 30 + (i // 3) * (TH + 150); sheet.paste(t.resize((TW, TH), Image.LANCZOS), (x, y)); m = meta[letter]
        d.ellipse((x, y + TH + 12, x + 50, y + TH + 62), fill=(17, 17, 17)); d.text((x + 25, y + TH + 37), letter, font=ui(28), fill=(250, 246, 240), anchor="mm")
        d.text((x + 62, y + TH + 14), f"colours: {m['colours']}"[:52], font=ui(19), fill=(17, 17, 17))
        d.text((x + 62, y + TH + 42), f"chart {m['chart size']} {m['chart place']} · logo {m['logo']}"[:56], font=ui(17), fill=(85, 85, 85))
        d.text((x + 62, y + TH + 66), f"title {m['title']} · takeaway {m['takeaway']} · {m['background']}"[:60], font=ui(17), fill=(85, 85, 85))
    sheet.save(f"{pre}-options.png"); json.dump(meta, open(f"{pre}-options.json", "w"), indent=1)
    print(f"options {len(tiles)} {pre}-options.png  recolourable colours: {cols}  layouts tried: {len(layouts)}"); return 0
def apply(pre, letter, dest):
    meta = json.load(open(f"{pre}-options.json")); m = meta.get(letter.upper())
    if not m: print(f"no option {letter}; have {list(meta)}"); return 2
    src = os.path.join(os.path.dirname(pre) or ".", m["svg"]); shutil.copy(src, dest)
    if os.path.exists(src.replace(".svg", ".anim.json")): shutil.copy(src.replace(".svg", ".anim.json"), dest.replace(".svg", ".anim.json"))
    print(" ".join(f"{k}={v}" for k, v in m["env"].items())); return 0
if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "make":
        opt = lambda f, d=None: (a[a.index(f) + 1] if f in a else d)
        sys.exit(make(a[1], a[2], "--moving" in a, (opt("--lock", "") or "").split(","), "--free-red" in a, int(opt("--seed", "7"))))
    if len(a) == 4 and a[0] == "apply": sys.exit(apply(a[1], a[2], a[3]))
    print(__doc__); sys.exit(1)
