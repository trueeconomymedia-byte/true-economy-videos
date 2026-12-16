#!/usr/bin/env python3
"""True Economy COLOUR PALETTE - the single list (user, 16 Dec 2026).

Every Shorts card, every A-F variation and every no-rules draft (R-Z experiments, J-M remixes) takes its DATA colours from this
list and nothing else. No-rules drafts also take their HEADLINE font from the approved headline fonts (te_headline.py).
NOT covered, and left exactly as they were: backgrounds (each look keeps its own background rules; slightly different creams are
fine), headers and footers and their fonts, the logo, Stock Market Today's own green.

  python3 te_palette.py list                    print the palette
  python3 te_palette.py check FILE.svg [...]    list any data colour in the file that is not in the palette (--strict: exit 1 if any)
  from te_palette import house_kit              a style kit with its data colours and headline font moved onto the house rules

Keep FAMILIES identical to te_lib.FAMILIES (python3 te_palette.py selftest checks it)."""
import os, re, sys, json, math

FAMILIES = {"blue": ("#B5CBE6", "#3A6FC4", "#17458F"), "red": ("#EFA9A3", "#D94437", "#9F130E"), "green": ("#B5D9CB", "#2E8F6C", "#0B6348"),
            "gold": ("#F5E3B5", "#E8B83A", "#B48A0E"), "navy": ("#C3CFEC", "#1F2F63", "#0D1A45"), "plum": ("#E8C3E0", "#9C4A8C", "#6C2360"),
            "orange": ("#EFC9AB", "#DD7F2E", "#A65A0A")}                      # (light, main, dark)
MAROON = "#6B2B30"                                                              # darkest step of a heat scale only
INK, GREY, TAUPE, SAND, LINE = "#111111", "#5A554B", "#A3978A", "#D9CFBF", "#D5CDBD"
NEUTRALS = [INK, GREY, TAUPE, SAND, LINE]
HEAT = ["#8E2620", "#E2622F", "#F6DE8E", "#8FC79A"]                             # extra steps of the approved Ranked map colour bands (10 Dec 2026)
RULES = ["orange never sits next to gold", "more than 8 parts in one chart: group the smallest into Other (taupe)",
         "maroon is only the darkest step of a heat scale, never a category colour", "red means the problem / loss / the highlighted item"]


def _lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def oklab(h):
    h = h.lstrip("#"); r, g, b = [_lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)]
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3); m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)
def dist(a, b): A, B = oklab(a), oklab(b); return math.dist(A, B)
def chroma(h): L, a, b = oklab(h); return math.hypot(a, b)
def allowed(): return [h for t in FAMILIES.values() for h in t] + [MAROON] + NEUTRALS + HEAT


def _seg(p, a, b):
    ab = [b[i] - a[i] for i in range(3)]; t = max(0.0, min(1.0, sum((p[i] - a[i]) * ab[i] for i in range(3)) / (sum(x * x for x in ab) or 1)))
    return math.dist(p, [a[i] + ab[i] * t for i in range(3)])
def on_palette(h, tol=0.022):
    """True for a palette colour, a tint on a family's dark-main-light ramp (look_options mixes those), or a neutral (grey, cream, black, white)."""
    h = "#" + h.lstrip("#").upper()
    if chroma(h) < 0.03 or min(dist(h, x) for x in allowed()) < tol: return True
    p = oklab(h)
    return any(min(_seg(p, oklab(lt), oklab(mn)), _seg(p, oklab(mn), oklab(dk))) < tol for lt, mn, dk in FAMILIES.values())


def house_kit(kit, series=""):
    """One no-rules style kit moved onto the house rules: main / second / third / accent become the nearest palette colours (each from a
    different family, so the kit keeps its mood), 'rest' becomes taupe or sand, and the headline font becomes an approved headline font.
    Background, ink, muted, grid, header style and the body / number fonts are NOT touched."""
    k = json.loads(json.dumps(kit)); dark = bool(k.get("dark")); used = []; before = {}
    pool = {f: ([t[1], t[0]] if dark else [t[1], t[2]]) for f, t in FAMILIES.items()}       # on a dark kit use main or light; on a light kit main or dark
    def take(h):
        best = min(((dist(h, c), f, c) for f, cs in pool.items() if f not in used for c in cs), default=None)
        if not best: return h
        used.append(best[1]); return best[2]
    for key in ("main", "second", "third"):
        if k.get(key): before[key] = k[key]; k[key] = take(k[key])
    if k.get("accent"):
        before["accent"] = k["accent"]
        k["accent"] = k["main"] if kit.get("accent", "").upper() == kit.get("main", "").upper() else take(k["accent"])
    if k.get("rest") and not dark: before["rest"] = k["rest"]; k["rest"] = min((TAUPE, SAND), key=lambda c: dist(kit["rest"], c))
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from te_headline import pick
        fam = pick(series or k.get("id", "kit"))[1]
        if k.get("fonts", {}).get("title"):
            before["title_font"] = k["fonts"]["title"]; k["fonts"]["title"] = [fam, 400 if fam in ("DM Serif Display", "Gloock") else 700]
    except Exception as e: k["house_font_error"] = str(e)
    k["house_rules"] = "16 Dec 2026: data colours from te_palette, headline in an approved headline font; background, header, footer unchanged"
    k["kit_before"] = before
    return k


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "list":
        print("TRUE ECONOMY PALETTE (16 Dec 2026)    light / main / dark")
        for f, t in FAMILIES.items(): print("  %-7s %s  %s  %s" % (f, *t))
        print("  maroon  %s  (darkest heat step only)" % MAROON)
        print("  neutrals: ink %s, warm grey %s, taupe %s, sand %s, line %s" % tuple(NEUTRALS))
        for r in RULES: print("  - " + r)
    elif cmd == "check":
        bad_any = False
        for f in [a for a in sys.argv[2:] if not a.startswith("--")]:
            cols = sorted(set(m.upper() for m in re.findall(r"#[0-9A-Fa-f]{6}\b", open(f, encoding="utf-8", errors="ignore").read())))
            bad = [c for c in cols if not on_palette(c)]
            print("%s: %s" % (f, "all colours on the palette" if not bad else "OFF PALETTE: " + ", ".join(
                "%s (nearest %s)" % (c, min(allowed(), key=lambda x: dist(c, x))) for c in bad)))
            bad_any = bad_any or bool(bad)
        if bad_any and "--strict" in sys.argv: sys.exit(1)
    elif cmd == "selftest":
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import te_lib
        assert te_lib.FAMILIES == FAMILIES and te_lib.MAROON == MAROON and te_lib.LINE == LINE, "te_lib and te_palette disagree"
        print("ok: te_lib and te_palette match")
