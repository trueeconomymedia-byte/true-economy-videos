import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/spread_2026-12-10"; B = "/tmp/tev/scripts/formats/spread_inflation_2026-12-10.py"; O = "/tmp/work/out"; os.makedirs(O, exist_ok=True)
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]} if isinstance(json.load(open("/tmp/tev/playbook/league/kits.json")), dict) else {}
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; Bb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, Bb))
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces")
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_story": k["main"], "c_rest": k["rest"], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 60),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "radius": k.get("radius", 0), "italic_sub": not sans,
         "heat": [mix(k["third"], k["bg"], 0.45), k["rest"], mix(k["main"], k["bg"], 0.66), mix(k["main"], k["bg"], 0.33), k["main"], mix(k["main"], k["ink"], 0.55)]}
    s.update(kw); return s
T2 = ["The UK's 14 highest inflation months", "since 1989 all came in 2022-23"]
SP = {
 # ---- A-F Facebook looks (house palette; headline fonts from the five approved)
 "A": {"W": 1080, "H": 864, "B": 70, "title_mode": "full", "title": ["Britain's inflation, month by month"], "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Lora", 500], "num": ["Lora", 700]},
       "sub": "All 454 months from January 1989 to October 2026, sorted by annual CPI inflation rate", "form": "cols", "footer": "divider", "takeaway": "Every month above 8.4% came in 2022 or 2023.", "annot": True},
 "B": {"W": 1080, "H": 1080, "B": 78, "layout": "chart first", "title_mode": "full", "title": ["The UK's 14 highest inflation months"], "fonts": {"title": ["DM Serif Display", 400], "body": ["DM Sans", 500], "num": ["DM Sans", 700]},
       "sub": "since 1989 all came in 2022-23 · every month by its annual CPI rate", "italic_sub": False, "logo": "text", "bg": "#FFFFFF", "form": "dots"},
 "C0": {"W": 1080, "H": 900, "B": 40, "show_title": False, "take_pos": "chart", "footer": "logo_underline", "bg": "#FBF9F0"},
 "D0": {"W": 1080, "H": 770, "B": 40, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "cols", "bg": "#FBF9F0",
        "sub": "UK inflation (CPI annual rate) in each month, January 1989 to October 2026, by half-point band"},
 "E0": {"W": 1080, "H": 880, "B": 40, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "blocks", "bg": "#FBF9F0", "c_story": "#22387F",
        "sub": "UK inflation (CPI annual rate) in each month, January 1989 to October 2026, by half-point band"},
 "F": {"W": 1080, "H": 1350, "B": 70, "fonts": {"title": ["Libre Caslon Text", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}, "tsize": 50, "take_pos": "title", "logo": "none", "form": "hbars",
       "bg": "#FDFCF7", "footer": "rule_above"},
 # ---- R-Z style experiments (one approved kit each; Facebook shapes)
 "draft-R": kit("lavender-note", W=1080, H=1080, B=66, form="dots", logo="full", footer="divider", tsize=46),
 "draft-S": kit("terracotta-sage", W=1080, H=864, B=62, form="cols", logo="text", title_mode="full", title=["Britain's inflation, month by month"], sub="All 454 months, January 1989 to October 2026, sorted by annual CPI inflation rate", takeaway="Every month above 8.4% came in 2022 or 2023."),
 "draft-T": kit("quiet-broadsheet", W=1080, H=810, B=60, form="line", logo="none", tsize=44, take_pos="none", sub="UK consumer price inflation (CPI annual rate), every month from January 1989 to October 2026"),
 "draft-U": kit("butter-ink", W=1080, H=1350, B=64, form="heat", logo="full", footer="logo_underline", tsize=54, sub="UK inflation (CPI annual rate) in every month, January 1989 to October 2026"),
 "draft-V": kit("red-rule", W=1080, H=864, B=60, form="blocks", logo="text", tsize=44, take_pos="none"),
 "draft-W": kit("marker-navy", W=1080, H=1080, B=72, form="cols", logo="none", layout="chart first", title_mode="full", title=["The UK's 14 highest inflation months"], sub="since 1989 all came in 2022-23 · every month by its annual CPI rate"),
 "draft-X": kit("lab-clean", W=1080, H=1200, B=64, form="hbars", logo="full", footer="logo_underline_bleed", tsize=50, take_pos="title"),
 "draft-Y": kit("teal-mustard", W=1080, H=1080, B=60, form="heat", logo="text", tsize=44, take_pos="none", sub="UK inflation (CPI annual rate) in every month, January 1989 to October 2026"),
 "draft-Z": kit("research-report", W=1080, H=864, B=60, form="dots", logo="none", tsize=42, take_pos="none"),
 # ---- J-M remixes (1080x1350)
 "draft-J": kit("civic-bright", W=1080, H=1350, B=66, form="blocks", logo="full", footer="divider", tsize=56),
 "draft-K": kit("stat-sheet", W=1080, H=1350, B=66, form="hbars", logo="text", tsize=54, take_pos="title"),
 "draft-L": kit("consultant-blue", W=1080, H=1350, B=66, form="heat", logo="none", tsize=56, sub="UK inflation (CPI annual rate) in every month, January 1989 to October 2026"),
 "draft-M": kit("slab-cream", W=1080, H=1350, B=70, form="dots", logo="full", layout="chart first", title_mode="full", title=["The UK's 14 highest inflation months"], sub="since 1989 all came in 2022-23 · every month by its annual CPI rate"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok", "caps", c.returncode)
