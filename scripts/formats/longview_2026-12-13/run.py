#!/usr/bin/env python3
"""Builds every look (A-F) and draft (R-Z, J-M) of the 13 Dec 2026 long view post. usage: run.py  (writes specs/ and out/)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(HERE + "/specs", exist_ok=True); os.makedirs(HERE + "/out", exist_ok=True)
KITS = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
def mix(a, b, t):
    r = lambda h: [int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(r(a), r(b)))
def kit(id_, **kw):
    k = KITS[id_]; bg = k["bg"]
    s = {"bg": bg, "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "fonts": k["fonts"], "accent": k["accent"], "italic_sub": False,
         "header": {"redrule": "redrule", "shortbar": "shortbar"}.get(k.get("header"), "plain"), "tsize": min(k.get("title_size", 58), 60),
         "cols": {"China": k["main"], "Japan": k["second"], "United States": k["third"], "EU": mix(k["third"], bg, 0.5), "UK": mix(k["second"], bg, 0.5),
                  "India": mix(k["main"], bg, 0.5), "Rest of world": k["rest"]}}
    s.update(kw); return s
T2 = ["China up, Japan down,", "US the same"]; T1 = ["China up, Japan down, US the same"]
SP = {
 "A": {"W": 1080, "H": 864, "B": 70, "form": "area", "title": T1, "title_mode": "full", "footer": "rule_above", "bg": "#FFFFFF"},
 "B": {"W": 1080, "H": 1080, "B": 80, "form": "cols5", "layout": "chart first", "title": T1, "title_mode": "full", "logo": "text", "logo_top": True, "bg": "#FBF9F3",
       "fonts": {"title": ["DM Serif Display", 400], "body": ["Lora", 400], "num": ["Lora", 700]}, "sub": "Each economy's share of world GDP in US dollars, every five years 1990–2025"},
 "C0": {"W": 1080, "H": 720, "B": 48, "form": "area", "show_title": False, "footer": "divider", "bg": "#FAF7F0"},
 "D0": {"W": 1080, "H": 720, "B": 48, "form": "area", "show_title": False, "logo": "none", "bg": "#FAF7F0"},
 "E0": {"W": 1080, "H": 760, "B": 48, "form": "lines", "show_title": False, "logo": "none", "bg": "#FAF7F0", "sub": "Each economy's share of world GDP in US dollars, every year 1990–2025"},
 "F": {"W": 1080, "H": 1350, "B": 84, "form": "multiples", "text_align": "centre", "title": T2, "logo": "none", "bg": "#FFFFFF",
       "fonts": {"title": ["Libre Caslon Text", 700], "body": ["Lora", 400], "num": ["Lora", 700]}},
 "R": kit("open-data", W=1080, H=1080, form="slope", title=T2, footer="rule_above", sub="Share of world GDP in US dollars, 1990 and 2025"),
 "S": kit("mint-ledger", W=1080, H=864, form="change", title=["Whose slice of the world economy grew?"], title_mode="full", logo="text",
          sub="Change in each economy's share of world GDP in US dollars, 1990 to 2025, percentage points"),
 "T": kit("sky-paper", W=1080, H=810, form="twobars", title=["The world economy, 1990 and 2025"], title_mode="full", logo="none", header="plain",
          sub="Each economy's share of world GDP in US dollars"),
 "U": kit("lavender-note", W=1080, H=810, form="area", title=T1, title_mode="full", footer="divider"),
 "V": kit("terracotta-sage", W=1080, H=864, form="lines", only=["United States", "EU", "China", "Japan"], title=["China passed Japan in 2010"], title_mode="full", logo="text",
          sub="Share of world GDP in US dollars, the four biggest economies, every year 1990–2025"),
 "W": kit("quiet-broadsheet", W=1080, H=1080, form="multiples", grid_cols=3, title=T1, title_mode="full", logo="none",
          panel_note=["Same scale in every panel:", "0 to 35% of world GDP."]),
 "X": kit("butter-ink", W=1080, H=1350, form="paired", title=T2, footer="logo_underline", sub="Each economy's share of world GDP in US dollars, 1990 and 2025"),
 "Y": kit("red-rule", W=1080, H=1080, form="cols5", title=T1, title_mode="full", logo="text", sub="Each economy's share of world GDP in US dollars, every five years 1990–2025"),
 "Z": kit("marker-navy", W=1080, H=1200, form="dumbbell", title=T2, logo="none", sub="Each economy's share of world GDP in US dollars, 1990 and 2025"),
 "J": kit("lab-clean", W=1080, H=1350, form="area", title=T2, footer="logo_underline_bleed"),
 "K": kit("teal-mustard", W=1080, H=1350, form="lines", title=T2, logo="text"),
 "L": kit("research-report", W=1080, H=1350, form="multiples", title=T2, logo="none"),
 "M": kit("civic-bright", W=1080, H=1350, form="cols", layout="chart first", title=T1, title_mode="full", logo_top=True, footer="rule_above"),
}
for k, s in SP.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    json.dump(s, open(f"{HERE}/specs/{k}.json", "w"), indent=1)
    subprocess.run([sys.executable, HERE + "/draft.py", f"{HERE}/specs/{k}.json", f"{HERE}/out/{k}.svg"], check=True)
