import json, subprocess, sys, os
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
O = "/tmp/work/out"; D = "/tmp/work/specs"; os.makedirs(D, exist_ok=True)
SHORT = ["Boomers own over half of US wealth"]
AVG_T = ["Boomer households average $2.4m.", "Millennial and Gen Z ones, $413,000"]; AVG_S = "Average wealth per US household by generation (total wealth ÷ households) · Q2 2026"
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cols": [k["rest"], k["main"], k["third"], k["second"]], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 60),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "italic_sub": body[0] in ("Lora", "Newsreader", "Fraunces"), "kit": k["name"]}
    s.update(kw); return s
HB = ["Liberation Serif", 400]; HN = ["Liberation Serif", 700]
SP = {
 "A": {"W": 1080, "H": 864, "B": 70, "title_mode": "full", "title": SHORT, "fonts": {"title": ["Gloock", 400], "body": HB, "num": HN}, "form": "hflow", "footer": "divider", "take_pos": "none"},
 "B": {"W": 1080, "H": 1080, "B": 78, "layout": "chart first", "title_mode": "full", "title": SHORT, "fonts": {"title": ["DM Serif Display", 400], "body": HB, "num": HN}, "form": "pairs", "logo": "text", "bg": "#FFFFFF", "take_pos": "none"},
 "C0": {"W": 1080, "H": 1100, "B": 40, "show_title": False, "form": "flow", "footer": "logo_underline"},
 "D0": {"W": 1080, "H": 830, "B": 40, "show_title": False, "form": "flow", "logo": "none", "take_pos": "none"},
 "E0": {"W": 1080, "H": 860, "B": 40, "show_title": False, "form": "slope", "logo": "none", "take_pos": "none"},
 "F": {"W": 1080, "H": 1200, "B": 70, "fonts": {"title": ["Frank Ruhl Libre", 700], "body": HB, "num": HN}, "tsize": 52, "form": "avg", "logo": "none", "take_pos": "none", "bg": "#FDFCF7", "title": AVG_T, "sub": AVG_S},
 "R": kit("vivid-brief", W=1080, H=1080, B=62, form="dots", logo="full", footer="divider", take_pos="none", tsize=46),
 "S": kit("open-data", W=1080, H=864, B=60, form="slope", logo="text", title_mode="full", title=SHORT, take_pos="none"),
 "T": kit("mint-ledger", W=1080, H=1080, B=64, form="blocks", logo="none", tsize=46, take_pos="none"),
 "U": kit("sky-paper", W=1080, H=810, B=56, form="hflow", logo="full", footer="rule_above", title_mode="full", title=SHORT, take_pos="none"),
 "V": kit("lavender-note", W=1080, H=1200, B=68, form="pairs", logo="none", tsize=44),
 "W": kit("terracotta-sage", W=1080, H=1350, B=66, form="flow", logo="text", tsize=60),
 "X": kit("quiet-broadsheet", W=1080, H=864, B=58, form="cols", logo="none", tsize=44, take_pos="none"),
 "Y": kit("butter-ink", W=1080, H=1080, B=64, form="avg", logo="text", tsize=50, title=AVG_T, sub=AVG_S, take_pos="none"),
 "Z": kit("red-rule", W=1080, H=1200, B=64, form="dots", logo="full", footer="logo_underline_bleed", tsize=50, take_pos="title"),
 "J": kit("marker-navy", W=1080, H=1350, B=66, form="flow", logo="full", footer="divider", tsize=56),
 "K": kit("lab-clean", W=1080, H=1350, B=66, form="pairs", show_tn=True, logo="text", tsize=50, take_pos="title"),
 "L": kit("teal-mustard", W=1080, H=1350, B=66, form="slope", logo="none", tsize=50),
 "M": kit("research-report", W=1080, H=1350, B=70, form="blocks", logo="full", layout="chart first", logo_top=True, title_mode="full", title=SHORT, take_pos="none"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", "/tmp/work/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok caps", c.returncode)
