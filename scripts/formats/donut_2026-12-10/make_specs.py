import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/donut_2026-12-10"; B = "/tmp/tev/scripts/formats/donut_spending_2026-12-10.py"; O = "/tmp/work/out"; os.makedirs(O, exist_ok=True)
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; Bb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, Bb))
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces", "Spectral")
    m, s2, s3, bg, ink = k["main"], k["second"], k["third"], k["bg"], k["ink"]
    cols = [m, s2, s3, mix(m, bg, 0.45), mix(s2, bg, 0.45), mix(s3, bg, 0.45), mix(m, bg, 0.7), mix(s2, bg, 0.7), mix(s3, bg, 0.7), k["rest"]]
    s = {"bg": bg, "ink": ink, "muted": k["muted"], "grid": k["grid"], "cols": cols, "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 58),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "radius": k.get("radius", 0), "italic_sub": not sans}
    s.update(kw); return s
SUBF = "Average yearly spending per US household, 2025 · total $81,905"
HL = {"Gloock": ["Gloock", 400], "FRL": ["Frank Ruhl Libre", 700], "Caslon": ["Libre Caslon Text", 700], "Times": ["Liberation Serif", 700], "DMS": ["DM Serif Display", 400]}
SP = {
 "P": {"label_w": 182},
 # ---- A-F Facebook looks (house palette; approved headline fonts)
 "A": {"W": 1080, "H": 1080, "B": 72, "title_mode": "full", "title": ["Where a US household's money goes"], "fonts": {"title": HL["Gloock"], "body": ["Lora", 500], "num": ["Lora", 700]},
       "form": "list", "footer": "rule_above", "takeaway": "Housing and transport together: 50.4% of all spending.", "bg": "#FFFFFF"},
 "B": {"W": 1080, "H": 1200, "B": 80, "layout": "chart first", "title_mode": "full", "title": ["Half goes on housing and transport"], "fonts": {"title": HL["FRL"], "body": ["Lora", 500], "num": ["Lora", 700]},
       "sub": "Average yearly spending per US household, 2025 · total $81,905", "logo": "text", "label_w": 182, "bg": "#FDFBF5"},
 "C0": {"W": 1080, "H": 1000, "B": 48, "show_title": False, "show_sub": True, "take_pos": "none", "footer": "logo_underline", "form": "list", "bg": "#FBF9F0"},
 "D0": {"W": 1080, "H": 900, "B": 44, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "label_w": 182, "bg": "#FBF9F0", "dollars": False},
 "E0": {"W": 1080, "H": 900, "B": 44, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "treemap", "bg": "#FFFFFF",
        "sub": "Average yearly spending per US household, 2025 · area = share of the $81,905 total"},
 "F": {"W": 1080, "H": 1350, "B": 70, "fonts": {"title": HL["Caslon"], "body": ["Lora", 500], "num": ["Lora", 700]}, "tsize": 50, "take_pos": "title", "logo": "none", "form": "bars",
       "title": ["Housing and transport take half", "of US household spending"], "sub": "Average yearly spending per US household, 2025 · total $81,905", "bg": "#FDFCF7", "footer": "rule_above"},
 # ---- R-Z style experiments (one approved kit each)
 "draft-R": kit("lab-clean", W=1080, H=1080, B=64, form="waffle", logo="full", footer="divider", tsize=46, title=["Half of US household spending", "goes on housing and transport"]),
 "draft-S": kit("teal-mustard", W=1080, H=864, B=58, form="treemap", logo="text", title_mode="full", title=["Where a US household's $81,905 goes"], take_pos="none"),
 "draft-T": kit("research-report", W=1080, H=864, B=58, form="bars", logo="none", tsize=42, take_pos="none"),
 "draft-U": kit("civic-bright", W=1080, H=1350, B=64, form="donut", ring=0.74, logo="full", footer="logo_underline", tsize=52, label_w=182),
 "draft-V": kit("stat-sheet", W=1080, H=810, B=52, form="list", logo="text", title_mode="full", title=["Half goes on housing and transport"], take_pos="none"),
 "draft-W": kit("consultant-blue", W=1080, H=1080, B=70, form="donut", ring=0.5, logo="none", layout="chart first", title_mode="full", title=["Where a US household's money goes"], label_w=182, dollars=False),
 "draft-X": kit("slab-cream", W=1080, H=1200, B=62, form="treemap", logo="full", footer="logo_underline_bleed", tsize=50, take_pos="title", key_room=66),
 "draft-Y": kit("apricot-page", W=1080, H=1080, B=60, form="list", ring=0.68, logo="text", tsize=44, take_pos="none"),
 "draft-Z": kit("salmon-ledger", W=1080, H=1200, B=64, form="waffle", logo="none", tsize=48, take_pos="title"),
 # ---- J-M remixes (1080x1350, same information as the post)
 "draft-J": kit("puce-teal", W=1080, H=1350, B=66, form="donut", logo="full", footer="divider", tsize=54, label_w=182),
 "draft-K": kit("vivid-brief", W=1080, H=1350, B=66, form="bars", logo="text", tsize=54, take_pos="title"),
 "draft-L": kit("open-data", W=1080, H=1350, B=66, form="treemap", logo="none", tsize=54, takeaway="Housing alone takes about 34 cents of every dollar spent."),
 "draft-M": kit("mint-ledger", W=1080, H=1350, B=70, form="list", logo="full", layout="chart first", title_mode="full", title=["Half goes on housing and transport"], ring=0.62),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp.get("W", 1080)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok", "caps", c.returncode)
