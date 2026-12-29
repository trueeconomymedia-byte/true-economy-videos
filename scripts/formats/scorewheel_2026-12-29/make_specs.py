import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/scorewheel_2026-12-29"; B = "/tmp/tev/scripts/formats/scorewheel_gii_2026-12-29.py"; O = sys.argv[1]; os.makedirs(O, exist_ok=True)
K = {}
for l in subprocess.run(["python3", "/tmp/tev/scripts/kit_pick.py", "polar wedges on a 0-100 scale", "20"], capture_output=True, text=True).stdout.splitlines():
    if l.startswith("{"): k = json.loads(l); K[k["id"]] = k
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces")
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_top": k["main"], "c_mid": k["second"], "c_low": k["third"], "c_rest": k["rest"], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 58),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "radius": k.get("radius", 0) and 6, "italic_sub": not sans,
         "bands": [k["main"], k["second"], k["third"], k["rest"], k["muted"]] if False else None, "uk_col": k["main"]}
    if s["bands"] is None: del s["bands"]
    s.update(kw); return s
TT = ["The UK ranks 6th of 139", "for innovation. Here is why"]; ONE = ["The UK ranks 6th of 139 for innovation"]
SUBP = "Share of the other 138 economies the UK ranks above, by area · Global Innovation Index 2026"
SUBK = "Share of the other 138 economies the UK beats, by area · 2026"
SUBR = "The UK's rank in each part of the Global Innovation Index 2026 · 1st = best of 139"
SP = {
 # ---- A-F Facebook looks (house palette, approved headline fonts)
 "A": {"W": 1080, "H": 1350, "B": 72, "layout": "chart first", "title_mode": "full", "title": ONE, "sub": SUBR, "form": "rankstrip", "fonts": {"title": ["Gloock", 400], "body": ["Lora", 500], "num": ["Lora", 700]}, "logo": "full", "bg": "#FFFFFF"},
 "B": {"W": 1080, "H": 1080, "B": 76, "title_mode": "full", "title_align": "centre", "title": ONE, "sub": SUBP, "form": "wheel", "fonts": {"title": ["DM Serif Display", 400], "body": ["DM Sans", 500], "num": ["DM Sans", 700]}, "italic_sub": False, "take_pos": "none", "logo": "text", "footer": "rule"},
 "C0": {"W": 1080, "H": 1200, "B": 44, "show_title": False, "sub": SUBR, "form": "rankstrip", "take_pos": "none", "footer": "divider", "fonts": {"title": ["PT Serif", 700], "body": ["Inter", 400], "num": ["Inter", 600]}, "italic_sub": False, "notes": False},
 "D0": {"W": 1080, "H": 900, "B": 44, "show_title": False, "sub": SUBK, "form": "hbars", "take_pos": "none", "logo": "none", "footer": "source", "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}},
 "E0": {"W": 1080, "H": 880, "B": 44, "show_title": False, "sub": SUBK, "form": "fan", "take_pos": "none", "logo": "none", "footer": "source"},
 "F": {"W": 1080, "H": 1200, "B": 70, "title": TT, "tsize": 58, "headbar": "top_thick", "form": "bignum", "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Inter", 500], "num": ["Inter", 700]}, "italic_sub": False, "sub": SUBR, "take_pos": "none", "logo": "none", "footer": "rule_above", "bg": "#FFFFFF"},
 # ---- R-Z style experiments (one approved kit each; Facebook shapes)
 "draft-R": kit("teal-mustard", W=1080, H=1350, B=60, form="rankstrip", title=TT, sub=SUBR, logo="none", take_pos="none", headbar="left_thick_44", footer="rule_above"),
 "draft-S": kit("research-report", W=1080, H=1080, B=64, form="wheel", title=ONE, title_mode="full", sub=SUBK, logo="full", footer="divider", take_pos="none"),
 "draft-T": kit("civic-bright", W=1080, H=1200, B=60, form="bignum", title=TT, sub=SUBR, logo="text", take_pos="none", overall_col="#111111"),
 "draft-U": kit("stat-sheet", W=1080, H=864, B=52, form="cols", title=ONE, title_mode="full", sub=SUBK, logo="none", take_pos="none", footer="source"),
 "draft-V": kit("consultant-blue", W=1080, H=1080, B=60, form="hbars", title=TT, sub=SUBK, logo="full", footer="logo_underline", take_pos="none"),
 "draft-W": kit("slab-cream", W=1080, H=1080, B=60, form="fan", title=ONE, title_mode="full", sub="Share of the other 138 economies the UK beats, by area · 2026", logo="text", take_pos="none", headbar="top_thin"),
 "draft-X": kit("apricot-page", W=1080, H=1350, B=66, form="rankstrip", layout="chart first", title_mode="full", title=ONE, sub=SUBR, logo="full", notes=False),
 "draft-Y": kit("puce-teal", W=1080, H=1200, B=60, form="wheel", title=TT, sub=SUBK, logo="none", footer="source", take_pos="title"),
 "draft-Z": kit("vivid-brief", W=1080, H=864, B=52, form="hbars", title=ONE, title_mode="full", sub=SUBK, logo="full", footer="logo_underline_bleed", take_pos="none"),
 # ---- J-M remixes of the posted rank strip (1080x1350)
 "draft-J": kit("mint-ledger", W=1080, H=1350, B=64, form="rankstrip", title=TT, sub=SUBR, logo="full", footer="rule_above", take_pos="chart", notes=False),
 "draft-K": kit("sky-paper", W=1080, H=1350, B=64, form="bignum", title=TT, sub=SUBR, logo="text", take_pos="chart", headbar="left_thin_44", overall_col="#111111"),
 "draft-L": kit("lavender-note", W=1080, H=1350, B=64, form="hbars", title=TT, sub=SUBK, logo="none", footer="source", take_pos="chart"),
 "draft-M": kit("quiet-broadsheet", W=1080, H=1350, B=70, form="wheel", title=ONE, title_mode="full", layout="chart first", sub=SUBK, logo="full"),
}
only = sys.argv[2:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    pc = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()
    print(n, "ok", "caps", c.returncode, "|", pc[-90:])
