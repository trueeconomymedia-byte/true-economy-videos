import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/bubbles_2026-12-11"; B = "/tmp/tev/scripts/formats/bubbles_g7milex_2026-12-11.py"; O = sys.argv[1]; os.makedirs(O, exist_ok=True)
kj = json.load(open("/tmp/tev/playbook/league/kits.json")); K = {k["id"]: k for k in (kj["kits"] if isinstance(kj, dict) else kj)}
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces")
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_us": k["main"], "c_rest": k["rest"], "c_sum": k["second"], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 56),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "radius": k.get("radius", 0) and 6, "italic_sub": not sans}
    s.update(kw); return s
ONE = ["The US outspends the rest of the G7, twice over"]
TWO = ["The US spends more than twice as much", "on its military as the rest of the G7"]
SUB = "Military spending by the G7 countries in 2025, US dollars"
SP = {
 "A": {"W": 1080, "H": 1080, "B": 72, "title_mode": "full", "title": ONE, "fonts": {"title": ["Gloock", 400], "body": ["Lora", 500], "num": ["Lora", 700]}, "footer": "divider", "take_pos": "none"},
 "B": {"W": 1080, "H": 1200, "B": 80, "layout": "chart first", "title_mode": "full", "title": ONE, "fonts": {"title": ["DM Serif Display", 400], "body": ["DM Sans", 500], "num": ["DM Sans", 700]},
       "italic_sub": False, "logo": "text", "bg": "#FFFFFF"},
 "C0": {"W": 1080, "H": 620, "B": 48, "show_title": False, "take_pos": "none", "form": "row", "footer": "rule_above"},
 "D0": {"W": 1080, "H": 820, "B": 48, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "tiles", "sub": SUB},
 "E0": {"W": 1080, "H": 640, "B": 40, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "bubbles"},
 "F": {"W": 1080, "H": 864, "B": 60, "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}, "tsize": 44, "take_pos": "none", "logo": "none", "form": "hbars",
       "bg": "#FDFCF7", "footer": "source"},
 "draft-R": kit("marker-navy", W=1080, H=1080, B=62, form="bubbles", logo="full", footer="divider", tsize=44, take_pos="none"),
 "draft-S": kit("lab-clean", W=1080, H=864, B=56, form="squares", logo="text", tsize=40, take_pos="none"),
 "draft-T": kit("teal-mustard", W=1080, H=810, B=54, form="tiles", logo="none", footer="source", tsize=38, take_pos="none"),
 "draft-U": kit("research-report", W=1080, H=1080, B=64, form="row", logo="full", footer="logo_underline", title_mode="full", title=ONE, take_pos="none"),
 "draft-V": kit("civic-bright", W=1080, H=864, B=56, form="strip", logo="text", tsize=40, take_pos="none"),
 "draft-W": kit("stat-sheet", W=1080, H=1200, B=64, form="cols", logo="none", footer="source", tsize=46, take_pos="title"),
 "draft-X": kit("consultant-blue", W=1080, H=1080, B=66, form="bubbles", logo="full", layout="chart first", title_mode="full", title=ONE, ghost=True),
 "draft-Y": kit("salmon-ledger", W=1080, H=864, B=56, form="hbars", logo="text", tsize=40, take_pos="none"),
 "draft-Z": kit("slab-cream", W=1080, H=1350, B=66, form="tiles", logo="none", footer="source", tsize=50),
 "draft-J": kit("apricot-page", W=1080, H=1350, B=66, form="bubbles", logo="full", footer="rule_above", tsize=50),
 "draft-K": kit("puce-teal", W=1080, H=1350, B=66, form="strip", logo="text", tsize=50, take_pos="title"),
 "draft-L": kit("vivid-brief", W=1080, H=1350, B=66, form="squares", logo="none", footer="source", tsize=50),
 "draft-M": kit("open-data", W=1080, H=1350, B=70, form="bubbles", logo="full", layout="chart first", title_mode="full", title=ONE),
}
only = sys.argv[2:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok", "caps", c.returncode)
