#!/usr/bin/env python3
"""Builds the A-F looks and the R-Z / J-M drafts of the 31 Dec 2026 long view (Germany's electricity). usage: run.py [keys]"""
import json, os, subprocess, sys
sys.path.insert(0, "/tmp/tev/scripts")
import te_palette
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(HERE + "/specs", exist_ok=True); os.makedirs(HERE + "/out", exist_ok=True)
KITS = json.load(open("/tmp/lv/kits13.json"))
def light_of(h):
    for lt, mn, dk in te_palette.FAMILIES.values():
        if h.upper() in (mn.upper(), dk.upper(), lt.upper()): return lt
    return "#D9CFBF"
def kit(id_, **kw):
    k = KITS[id_]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "fonts": k["fonts"], "accent": k["accent"],
         "header": {"redrule": "redrule", "kicker": "kicker"}.get(k.get("header"), "plain"), "tsize": min(k.get("title_size", 58), 60),
         "cols": {"Wind": k["main"], "Solar": k["third"], "Coal": "#2E2E2E", "Gas": k["second"], "Nuclear": light_of(k["second"]), "Other": k["rest"]}}
    s.update(kw); return s
T1 = ["How Germany makes its electricity"]; T2 = ["How Germany makes", "its electricity"]
SUBY = "Share of electricity generation by source, every year 2015–2025"
SUB2 = "Share of electricity generation by source, 2015 and 2025"
SP = {
 "A": {"W": 1080, "H": 864, "B": 72, "form": "area", "layout": "chart first", "logo_top": True, "title": T1, "bg": "#FFFFFF", "wind_light": True,
       "fonts": {"title": ["Gloock", 400], "body": ["Libre Franklin", 400], "num": ["Libre Franklin", 600]}},
 "B": {"W": 1080, "H": 1080, "B": 80, "form": "cols", "text_align": "centre", "title": ["Coal halved, wind and sun took over"], "sub": SUBY, "logo": "text",
       "bg": "#FBF9F3", "bar": "top_thin", "fonts": {"title": ["DM Serif Display", 400], "body": ["Libre Franklin", 400], "num": ["Libre Franklin", 600]}},
 "C0": {"W": 1080, "H": 720, "B": 48, "form": "area", "show_title": False, "footer": "divider", "bg": "#FAF7F0", "wind_light": True},
 "D0": {"W": 1080, "H": 760, "B": 48, "form": "lines", "show_title": False, "logo": "none", "bg": "#FFFFFF", "sub": SUBY},
 "E0": {"W": 1080, "H": 720, "B": 48, "form": "area", "bands": 6, "show_title": False, "logo": "none", "bg": "#FAF7F0", "lab": 19},
 "F": {"W": 1080, "H": 1350, "B": 80, "form": "multiples", "title": T2, "title_mode": "two", "bar": "left_thin_44", "logo": "none", "sub": SUBY, "bg": "#FFFFFF",
       "fonts": {"title": ["Libre Caslon Text", 700], "body": ["Libre Franklin", 400], "num": ["Libre Franklin", 600]}},
 "R": kit("slab-cream", W=1080, H=1080, form="slope", title=T2, title_mode="two", bar="top_thin", footer="rule_above", sub=SUB2),
 "S": kit("apricot-page", W=1080, H=864, form="change", title=["Who gained in Germany's power mix?"], logo="text",
          sub="Change in share of electricity generation, 2015 to 2025, percentage points"),
 "T": kit("puce-teal", W=1080, H=810, form="twobars", kicker="Energy", title=["Germany's power, 2015 and 2025"], logo="none", sub="Share of electricity generation by source"),
 "U": kit("vivid-brief", W=1080, H=1080, form="heat", title=["Germany's wind and solar, month by month"], footer="divider",
          sub="Wind + solar share of electricity generation, %, Jan 2015 – Nov 2026"),
 "V": kit("mint-ledger", W=1080, H=864, form="lines", bar="top_thick", title=["Wind passed coal in Germany"], logo="text", sub=SUBY),
 "W": kit("sky-paper", W=1080, H=1080, form="multiples", grid_cols=3, title=T1, logo="none", sub=SUBY),
 "X": kit("lavender-note", W=1080, H=1350, form="paired", title=T2, title_mode="two", bar="left_thin_34", footer="logo_underline", sub=SUB2),
 "Y": kit("quiet-broadsheet", W=1080, H=864, form="cols", title=T1, logo="text", sub=SUBY),
 "Z": kit("butter-ink", W=1080, H=1200, form="dumbbell", title=T2, title_mode="two", logo="none", sub=SUB2),
 "J": kit("red-rule", W=1080, H=1350, form="area", bands=6, title=T2, title_mode="two", footer="logo_underline_bleed", lab=20),
 "K": kit("marker-navy", W=1080, H=1350, form="heat", heat=["#C3CFEC", "#B5CBE6", "#3A6FC4", "#17458F", "#0D1A45"], title=T2, title_mode="two", logo="text",
          sub="Wind + solar share of electricity generation, %, Jan 2015 – Nov 2026"),
 "L": kit("salmon-ledger", W=1080, H=1350, form="lines", title=T2, title_mode="two", logo="none", sub=SUBY),
 "M": kit("open-data", W=1080, H=1350, form="cols", layout="chart first", title=T1, logo_top=True, sub=SUBY),
}
for k, s in SP.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    json.dump(s, open(f"{HERE}/specs/{k}.json", "w"), indent=1)
    subprocess.run([sys.executable, HERE + "/draft.py", f"{HERE}/specs/{k}.json", f"{HERE}/out/{k}.svg"], check=True)
