import json, subprocess, sys
K = {k["id"]: k for k in json.load(open("kits_today.json"))["kits"]}
T2 = ["Solar's share of the world's", "power has nearly doubled"]; T1 = ["Solar's share of world power nearly doubled"]
SEPT = "World electricity generation each September, terawatt-hours, 2023-2026"
SHSUB = "Solar's share of world electricity each month, Sep. 2023 to Sep. 2026"
SOLSUB = "Solar electricity generation in the world each month, terawatt-hours"
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_main": k["main"], "c_rest": k["rest"], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 58),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "italic_sub": body[0] in ("Lora", "Newsreader", "Fraunces"), "kit": k["name"]}
    s.update(kw); return s
H = lambda t: {"title": [t, 700] if t not in ("Gloock", "DM Serif Display") else [t, 400], "body": ["Lora", 400], "num": ["Lora", 700]}
SP = {
 "A": {"W": 1080, "H": 864, "B": 70, "title_mode": "full", "title": T1, "fonts": H("Gloock"), "footer": "divider", "take_pos": "none", "form": "stack", "headbar": "top_thin"},
 "B": {"W": 1080, "H": 1080, "B": 72, "layout": "chart first", "title_mode": "full", "title": T1, "fonts": H("DM Serif Display"), "logo": "text", "logo_top": True, "take_pos": "none", "form": "sept", "sub": SEPT},
 "C0": {"W": 1080, "H": 810, "B": 56, "show_title": False, "fonts": H("PT Serif"), "footer": "rule_above", "take_pos": "none", "form": "stack"},
 "D0": {"W": 1080, "H": 810, "B": 56, "show_title": False, "logo": "none", "sub": "", "take_pos": "none", "form": "share", "fonts": H("PT Serif")},
 "E0": {"W": 1080, "H": 810, "B": 56, "show_title": False, "take_pos": "none", "form": "area", "fonts": H("PT Serif"), "logo": "none"},
 "F": {"W": 1080, "H": 1350, "B": 72, "title": T2, "tsize": 60, "fonts": H("Libre Caslon Text"), "logo": "none", "sub": SEPT, "takeaway": "Solar made 6.3% of the world's power in Sep. 2023 and 11.5% in Sep. 2026.", "take_pos": "title", "form": "sept", "headbar": "left_thin", "key": "top"},
 "R": kit("butter-ink", W=1080, H=1080, B=66, form="sept", sub=SEPT, logo="full", footer="divider", title=T2, headbar="top_thick", header="plain"),
 "S": kit("red-rule", W=1080, H=864, B=58, form="share", sub=SHSUB, title_mode="full", title=T1, take_pos="none", logo="text", key="none"),
 "T": kit("marker-navy", W=1080, H=1080, B=66, form="solar", sub=SOLSUB, logo="none", title=["Solar's monthly output has", "doubled in three years"], takeaway="310 TWh in Sep. 2026, up from 155 TWh in Sep. 2023."),
 "U": kit("salmon-ledger", W=1080, H=864, B=58, form="area", title_mode="full", title=T1, take_pos="none", logo="full", footer="rule_above"),
 "V": kit("open-data", W=1080, H=1200, B=66, form="share100", sub="Share of world electricity each month, Sep. 2023 to Sep. 2026", title=T2, logo="text", headbar="left_thick"),
 "W": kit("terracotta-sage", W=1080, H=810, B=56, form="stack", title_mode="full", title=T1, take_pos="none", logo="none", bar_w=0.6),
 "X": kit("lab-clean", W=1080, H=1080, B=66, form="stack", axis=False, logo="full", footer="logo_underline", title=T2, layout="chart first", logo_top=True, tsize=50, header="plain"),
 "Y": kit("teal-mustard", W=1080, H=1350, B=70, form="sept", sub=SEPT, logo="text", title=T2),
 "Z": kit("research-report", W=1080, H=1080, B=66, form="share", sub=SHSUB, logo="none", title=T2, take_pos="title"),
 "J": kit("civic-bright", W=1080, H=1350, B=66, form="stack", logo="full", footer="divider", title=T2, tsize=58, header="plain", headbar="top_thin"),
 "K": kit("stat-sheet", W=1080, H=1350, B=66, form="sept", sub=SEPT, logo="text", title=T2, take_pos="title", header="plain"),
 "L": kit("consultant-blue", W=1080, H=1350, B=66, form="share", logo="none", sub=SHSUB, title=T2),
 "M": kit("slab-cream", W=1080, H=1350, B=70, form="area", logo="full", layout="chart first", logo_top=True, title_mode="full", title=T1, take_pos="none"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"specs/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", "draft.py", f"specs/{n}.json", f"out/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"out/{n}.svg", "-o", f"out/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"out/{n}.svg"], capture_output=True, text=True)
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"out/{n}.svg"], capture_output=True, text=True)
    print(n, "caps", c.returncode, p.stdout.strip()[-60:])
