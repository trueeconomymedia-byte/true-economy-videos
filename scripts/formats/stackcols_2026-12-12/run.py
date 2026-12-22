import json, subprocess, sys
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
T2 = ["China now emits almost", "a third of the world's CO2"]; T1 = ["China now emits almost a third of the world's CO2"]
SHSUB = "China's share of yearly CO2 from fossil fuels and cement, 1990-2025"
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_main": k["main"], "c_rest": k["rest"], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 58),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "italic_sub": body[0] in ("Lora", "Newsreader", "Fraunces"), "kit": k["name"]}
    s.update(kw); return s
H = lambda t: {"title": [t, 700] if t not in ("Gloock", "DM Serif Display") else [t, 400], "body": ["Lora", 400], "num": ["Lora", 700]}
SP = {
 # A-F house looks (the posted chart is make_stackcols.py; these are its six suggested edits)
 "A": {"W": 1080, "H": 864, "B": 70, "title_mode": "full", "title": T1, "fonts": H("Gloock"), "footer": "divider", "take_pos": "none", "form": "stack"},
 "B": {"W": 1080, "H": 1080, "B": 72, "layout": "chart first", "title_mode": "full", "title": T1, "fonts": H("DM Serif Display"), "logo": "text", "logo_top": True, "take_pos": "none", "form": "five", "key": "top"},
 "C0": {"W": 1080, "H": 760, "B": 56, "show_title": False, "fonts": H("PT Serif"), "footer": "rule_above", "take_pos": "chart", "form": "stack"},
 "D0": {"W": 1080, "H": 760, "B": 56, "show_title": False, "logo": "none", "sub": SHSUB, "take_pos": "none", "form": "share", "fonts": H("PT Serif")},
 "E0": {"W": 1080, "H": 800, "B": 56, "show_title": False, "logo": "none", "take_pos": "none", "form": "area", "fonts": H("PT Serif")},
 "F": {"W": 1080, "H": 1350, "B": 72, "title": T2, "tsize": 60, "fonts": H("Libre Caslon Text"), "logo": "none", "text_align": "centre", "sub": SHSUB, "takeaway": "In 1990 China made 11% of the world's CO2. In 2025 it made 32%.", "take_pos": "title", "form": "line", "key": "none"},
 # R-T: still-picture ideas for Facebook; U-Z: chart-type styles (all in approved kits)
 "R": kit("red-rule", W=1080, H=1080, B=66, form="pair", logo="full", footer="divider", title=T2),
 "S": kit("marker-navy", W=1080, H=864, B=58, form="line", sub=SHSUB, title_mode="full", title=T1, take_pos="none", logo="text", key="none"),
 "T": kit("lab-clean", W=1080, H=1080, B=66, form="five", logo="none", title=T2),
 "U": kit("teal-mustard", W=1080, H=864, B=58, form="area", title_mode="full", title=T1, take_pos="none", logo="full", footer="rule_above"),
 "V": kit("research-report", W=1080, H=1200, B=66, form="share", sub=SHSUB, title=T2, logo="text"),
 "W": kit("civic-bright", W=1080, H=810, B=56, form="stack", title_mode="full", title=T1, take_pos="none", logo="none", bar_w=0.6),
 "X": kit("stat-sheet", W=1080, H=1080, B=66, form="stack", axis=False, logo="full", footer="logo_underline", title=T2, layout="chart first", logo_top=True, tsize=50),
 "Y": kit("consultant-blue", W=1080, H=1350, B=70, form="five", logo="text", title=T2),
 "Z": kit("salmon-ledger", W=1080, H=1080, B=66, form="area", logo="none", title=T2, take_pos="title"),
 # J-M: remixes of today's post, 4:5
 "J": kit("slab-cream", W=1080, H=1350, B=66, form="stack", logo="full", footer="divider", title=T2, tsize=58),
 "K": kit("apricot-page", W=1080, H=1350, B=66, form="five", logo="text", title=T2, take_pos="title"),
 "L": kit("puce-teal", W=1080, H=1350, B=66, form="share", logo="none", sub=SHSUB, title=T2),
 "M": kit("vivid-brief", W=1080, H=1350, B=70, form="area", logo="full", layout="chart first", logo_top=True, title_mode="full", title=T1, take_pos="none"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"specs/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", "draft.py", f"specs/{n}.json", f"out/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"out/{n}.svg", "-o", f"out/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"out/{n}.svg"], capture_output=True, text=True)
    print(n, "ok caps", c.returncode)
