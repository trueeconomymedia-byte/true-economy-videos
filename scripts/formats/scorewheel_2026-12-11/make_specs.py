import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/scorewheel_2026-12-11"; B = "/tmp/tev/scripts/formats/scorewheel_uktax_2026-12-11.py"; O = sys.argv[1]; os.makedirs(O, exist_ok=True)
kj = json.load(open("/tmp/tev/playbook/league/kits.json")); K = {k["id"]: k for k in (kj["kits"] if isinstance(kj, dict) else kj)}
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces")
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_low": k["main"], "c_top": k["second"], "c_mid": k["third"], "c_rest": k["rest"], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 58),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "radius": k.get("radius", 0) and 6, "italic_sub": not sans}
    s.update(kw); return s
ONE = ["The UK's tax system ranks 30th of 38"]; SUB1 = "UK scores out of 100 on five parts of its tax system · 100 = the best of the 38 OECD countries · 2026"
SUB0 = "The UK's tax system, scored out of 100 on five measures · 100 = the best of the 38 OECD countries · 2026"
SHORT = "Source: Tax Foundation, International Tax Competitiveness Index 2026"
SP = {
 # ---- A-F Facebook looks (house palette; headline fonts from the five approved)
 "A": {"W": 1080, "H": 1080, "B": 72, "title_mode": "full", "title": ONE, "fonts": {"title": ["Gloock", 400], "body": ["Lora", 500], "num": ["Lora", 700]}, "footer": "divider", "take_pos": "none"},
 "B": {"W": 1080, "H": 1200, "B": 78, "layout": "chart first", "title_mode": "full", "title": ONE, "fonts": {"title": ["DM Serif Display", 400], "body": ["DM Sans", 500], "num": ["DM Sans", 700]},
       "italic_sub": False, "logo": "text", "bg": "#FFFFFF", "src": SHORT + " · a US think tank that scores low, simple taxes higher"},
 "C0": {"W": 1080, "H": 1080, "B": 40, "show_title": False, "take_pos": "none", "footer": "rule_above"},
 "D0": {"W": 1080, "H": 800, "B": 40, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "hbars", "sub": SUB0},
 "E0": {"W": 1080, "H": 790, "B": 40, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "strip", "sub": SUB0},
 "F": {"W": 1080, "H": 1350, "B": 70, "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}, "tsize": 56, "take_pos": "title", "logo": "none", "form": "cols", "median": False,
       "bg": "#FDFCF7", "c_mid": "#22387F", "footer": "rule_above"},
 # ---- R-Z style experiments (one approved kit each; Facebook shapes)
 "draft-R": kit("sky-paper", W=1080, H=864, B=58, form="hbars", logo="none", tsize=44, take_pos="none"),
 "draft-S": kit("lavender-note", W=1080, H=1080, B=64, form="strip", logo="full", footer="divider", tsize=44, take_pos="none"),
 "draft-T": kit("terracotta-sage", W=1080, H=1080, B=66, form="wheel", logo="text", title_mode="full", title=ONE, take_pos="none"),
 "draft-U": kit("quiet-broadsheet", W=1080, H=864, B=58, form="cols", logo="none", tsize=42, take_pos="none", median=False),
 "draft-V": kit("butter-ink", W=1080, H=1080, B=64, form="ranks", logo="full", footer="logo_underline", tsize=46, take_pos="none"),
 "draft-W": kit("red-rule", W=1080, H=864, B=56, form="fan", logo="text", tsize=40, take_pos="none"),
 "draft-X": kit("marker-navy", W=1080, H=1200, B=72, form="wheel", logo="none", layout="chart first", title_mode="full", title=ONE),
 "draft-Y": kit("lab-clean", W=1080, H=1200, B=64, form="strip", logo="full", footer="logo_underline_bleed", tsize=46, take_pos="title"),
 "draft-Z": kit("teal-mustard", W=1080, H=1080, B=62, form="hbars", logo="text", tsize=44, take_pos="none"),
 # ---- J-M remixes (1080x1350)
 "draft-J": kit("research-report", W=1080, H=1350, B=66, form="wheel", logo="full", footer="rule_above", tsize=50),
 "draft-K": kit("civic-bright", W=1080, H=1350, B=66, form="ranks", logo="text", tsize=52),
 "draft-L": kit("stat-sheet", W=1080, H=1350, B=66, form="hbars", logo="none", tsize=52, take_pos="title"),
 "draft-M": kit("consultant-blue", W=1080, H=1350, B=70, form="strip", logo="full", layout="chart first", title_mode="full", title=ONE),
}
only = sys.argv[2:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-500:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok", "caps", c.returncode)
