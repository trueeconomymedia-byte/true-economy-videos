#!/usr/bin/env python3
"""Series TEXT font family (user, 6 Dec 2026: "when I pick a font for a series this is what I mean").
When the user approves a font for a series, EVERY piece of text on that series' cards uses that font (title, subtitle, labels,
numbers, notes, footer, source), not just the title. Only the True Economy logo artwork keeps its own lettering.

  font_family.py build <FilePrefix>   e.g. DMSans, Fraunces, Bitter  (the prefix of scripts/assets/fonts/<Prefix>-Bold.ttf)
      -> scripts/assets/fonts/family/<Prefix>/{Bold,SemiBold,Medium,Italic}.ttf  (static instances made from the Google Fonts
         variable font on raw.githubusercontent.com/google/fonts; Italic falls back to Medium when the family has no italic)
      prints "ok family <dir>" or "NO FAMILY <prefix>" (single-weight display faces: then only the title changes)
  font_family.py dir <FilePrefix>     -> prints the family dir if it exists
look_check.py env <series> prints TE_TEXT_FONT_DIR=<dir> next to TE_TITLE_FONT when the family exists (and builds it on approve).
te_lib.py (cards + still_chart.py), make_flow.py and make_flow_detail.py honour TE_TEXT_FONT_DIR."""
import os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "assets", "fonts", "family")
RAW = "https://raw.githubusercontent.com/google/fonts/main/{lic}/{dir}/{file}"
AXES = ["[wght]", "[opsz,wght]", "[SOFT,WONK,opsz,wght]", "[wdth,wght]", "[opsz,wdth,wght]", "[GRAD,opsz,wght]", "[ital,wght]"]
WEIGHTS = {"Bold": 700, "SemiBold": 600, "Medium": 500, "Italic": 400}
def fetch(url, out):
    return subprocess.run(["curl", "-sfL", "-o", out, url]).returncode == 0 and os.path.getsize(out) > 10000
def find(prefix, italic, tmp):
    d = prefix.lower()
    for lic in ("ofl", "apache", "ufl"):
        for ax in AXES:
            name = f"{prefix}{'-Italic' if italic else ''}{ax}"
            out = os.path.join(tmp, (name + ".ttf").replace("[", "_").replace("]", "_").replace(",", "_"))
            if fetch(RAW.format(lic=lic, dir=d, file=(name + ".ttf").replace("[", "%5B").replace("]", "%5D")), out): return out, True
        # static families
        st = {}
        for w in (("BoldItalic", "MediumItalic", "Italic") if italic else ("Bold", "SemiBold", "Medium")):
            for sub in ("static/", ""):
                out = os.path.join(tmp, f"{prefix}-{w}.ttf")
                if fetch(RAW.format(lic=lic, dir=d, file=f"{sub}{prefix}-{w}.ttf"), out): st[w] = out; break
        if st: return st, False
    return None, None
def build(prefix):
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    dest = os.path.join(FD, prefix); os.makedirs(dest, exist_ok=True); tmp = tempfile.mkdtemp()
    up, var = find(prefix, False, tmp)
    if not up: print(f"NO FAMILY {prefix}"); return 1
    it, ivar = find(prefix, True, tmp)
    def inst(src, w, out):
        f = TTFont(src); loc = {}
        for a in f["fvar"].axes:
            if a.axisTag == "wght": loc["wght"] = max(a.minValue, min(a.maxValue, w))
            elif a.axisTag == "opsz": loc["opsz"] = max(a.minValue, min(a.maxValue, 14))
            else: loc[a.axisTag] = a.defaultValue
        instantiateVariableFont(f, loc).save(out)
    for k, w in WEIGHTS.items():
        out = os.path.join(dest, k + ".ttf")
        if k == "Italic":
            if it and ivar: inst(it, 400, out)
            elif it: TTFont(it.get("Italic") or it.get("MediumItalic") or list(it.values())[0]).save(out)
            else:
                src = os.path.join(dest, "Medium.ttf"); TTFont(src).save(out)
        elif var: inst(up, w, out)
        else:
            src = up.get(k) or up.get("Medium") or up.get("Bold"); TTFont(src).save(out)
    print(f"ok family {dest}"); return 0
def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); return 1
    if a[0] == "build": return build(a[1])
    if a[0] == "dir":
        d = os.path.join(FD, a[1])
        if os.path.exists(os.path.join(d, "Bold.ttf")): print(d)
        return 0
    print(__doc__); return 1
if __name__ == "__main__": sys.exit(main())
