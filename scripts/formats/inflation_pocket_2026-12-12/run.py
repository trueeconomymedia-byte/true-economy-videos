import json, subprocess, sys, os
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
O = "/tmp/work/out"; D = "/tmp/work/specs"; os.makedirs(D, exist_ok=True)
SHORT = ["$7.25 an hour buys 36% less than in 2009"]
def kit(id, keep="second", lost="main", **kw):
    k = K[id]; body = k["fonts"]["body"]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_lost": k[lost] if lost in k else lost, "c_keep": k[keep] if keep in k else keep, "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 60),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "italic_sub": body[0] in ("Lora", "Newsreader", "Fraunces"), "kit": k["name"]}
    s.update(kw); return s
HB = ["Liberation Serif", 400]; HN = ["Liberation Serif", 700]
SP = {
 "A": {"W": 1080, "H": 864, "B": 70, "title_mode": "full", "title": SHORT, "fonts": {"title": ["Gloock", 400], "body": HB, "num": HN}, "form": "area", "footer": "divider"},
 "B": {"W": 1080, "H": 1080, "B": 78, "layout": "chart first", "title_mode": "full", "title": SHORT, "fonts": {"title": ["DM Serif Display", 400], "body": HB, "num": HN}, "form": "cols", "logo": "text", "bg": "#FFFFFF", "take_pos": "none"},
 "C0": {"W": 1080, "H": 820, "B": 40, "show_title": False, "form": "area", "footer": "logo_underline"},
 "D0": {"W": 1080, "H": 780, "B": 40, "show_title": False, "form": "area", "logo": "none", "take_pos": "none"},
 "E0": {"W": 1080, "H": 800, "B": 40, "show_title": False, "form": "bars2", "logo": "none", "take_pos": "none"},
 "F": {"W": 1080, "H": 1200, "B": 70, "fonts": {"title": ["Libre Caslon Text", 700], "body": HB, "num": HN}, "tsize": 52, "form": "hbars", "logo": "none", "take_pos": "title", "bg": "#FDFCF7"},
 "R": kit("mint-ledger", keep="third", W=1080, H=1080, B=66, form="coins", coin_cols=10, logo="full", footer="divider"),
 "S": kit("sky-paper", W=1080, H=864, B=60, form="cols", logo="text", title_mode="full", title=SHORT),
 "T": kit("lavender-note", keep="main", lost="second", W=1080, H=1080, B=66, form="bars2", logo="none", tsize=46),
 "U": kit("terracotta-sage", W=1080, H=864, B=60, form="area", logo="full", footer="rule_above", title_mode="full", title=SHORT),
 "V": kit("quiet-broadsheet", W=1080, H=810, B=58, form="line", logo="none", tsize=44, take_pos="none"),
 "W": kit("butter-ink", W=1080, H=1080, B=64, form="need", logo="text", tsize=50, title=["America's $7.25 minimum wage", "would need to be $11.31 today"], sub="Hourly wage needed to buy what $7.25 bought in July 2009 · July 2009 to November 2026"),
 "X": kit("red-rule", W=1080, H=864, B=60, form="hbars", logo="full", footer="logo_underline_bleed", tsize=44, take_pos="none"),
 "Y": kit("marker-navy", W=1080, H=1200, B=72, form="area", logo="text", layout="chart first", title_mode="full", title=SHORT, take_pos="none"),
 "Z": kit("lab-clean", W=1080, H=1350, B=64, form="coins", coin_cols=6, logo="full", footer="logo_underline", tsize=54),
 "J": kit("teal-mustard", W=1080, H=1350, B=66, form="area", logo="full", footer="divider", tsize=56),
 "K": kit("research-report", W=1080, H=1350, B=66, form="hbars", logo="text", tsize=52, take_pos="title"),
 "L": kit("civic-bright", keep="main", lost="third", W=1080, H=1350, B=66, form="need", logo="none", tsize=56, title=["America's $7.25 minimum wage", "would need to be $11.31 today"], sub="Hourly wage needed to buy what $7.25 bought in July 2009 · July 2009 to November 2026"),
 "M": kit("stat-sheet", W=1080, H=1350, B=70, form="cols", logo="full", layout="chart first", logo_top=True, title_mode="full", title=SHORT, take_pos="none"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", "/tmp/work/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-500:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok caps", c.returncode)
