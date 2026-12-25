import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/spread_2026-12-25"; B = "/tmp/tev/scripts/formats/spread_sp500_2026-12-25.py"; O = "/tmp/work/out"; os.makedirs(O, exist_ok=True)
K = {json.loads(l)["id"]: json.loads(l) for l in open("/tmp/work/kits.jsonl")}
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces")
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_story": k["main"], "c_rest": k["rest"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 60),
         "radius": k.get("radius", 0) and 3, "italic_sub": not sans, "headbar": "none"}
    s.update(kw); return s
SUB1 = "S&P 500 return in each year, 1928 to 2025, dividends included"
FT = ["US stocks fell in 26 of 98 years"]
SP = {
 # ---- A-F Facebook looks (house palette, approved headline fonts, red = a losing year is locked)
 "A": {"W": 1080, "H": 864, "B": 72, "title_mode": "full", "title": FT, "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Lora", 500], "num": ["Lora", 700]},
       "sub": SUB1, "form": "cols", "footer": "divider", "headbar": "none", "annot": False, "takeaway": "Most falls were small: 14 of the 26 were under 10%."},
 "B": {"W": 1080, "H": 1080, "B": 80, "layout": "chart first", "title_mode": "full", "title": FT, "fonts": {"title": ["Gloock", 400], "body": ["DM Sans", 500], "num": ["DM Sans", 700]},
       "sub": SUB1, "italic_sub": False, "logo": "text", "bg": "#FFFFFF", "form": "split", "headbar": "none", "labels": False},
 "C0": {"W": 1080, "H": 900, "B": 44, "show_title": False, "take_pos": "none", "footer": "logo_underline", "bg": "#FBF9F0", "form": "blocks", "annot": True},
 "D0": {"W": 1080, "H": 780, "B": 44, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "timeline", "bg": "#FBF9F0", "key": True},
 "E0": {"W": 1080, "H": 820, "B": 44, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "sorted", "bg": "#FFFFFF"},
 "F": {"W": 1080, "H": 1350, "B": 70, "fonts": {"title": ["Libre Caslon Text", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}, "tsize": 54,
       "take_pos": "title", "logo": "none", "form": "hbars", "bg": "#FDFCF7", "footer": "rule_above", "headbar": "top_thick"},
 # ---- R-Z style experiments (one approved kit each)
 "draft-R": kit("terracotta-sage", W=1080, H=1080, B=64, form="split", logo="full", footer="divider", headbar="top_thin"),
 "draft-S": kit("lab-clean", W=1080, H=810, B=58, form="timeline", logo="text", title_mode="full", title=FT, sub=SUB1, take_pos="none"),
 "draft-T": kit("teal-mustard", W=1080, H=864, B=60, form="sorted", logo="none", tsize=44, take_pos="none", footer="source"),
 "draft-U": kit("research-report", W=1080, H=1200, B=64, form="decades", logo="full", footer="logo_underline", tsize=50, headbar="top_thick"),
 "draft-V": kit("civic-bright", W=1080, H=864, B=60, form="cols", logo="text", title_mode="full", title=FT, sub=SUB1, annot=False, takeaway="Most falls were small: 14 of the 26 were under 10%."),
 "draft-W": kit("stat-sheet", W=1080, H=1350, B=64, form="hbars", logo="none", footer="source", tsize=54, take_pos="title"),
 "draft-X": kit("consultant-blue", W=1080, H=1080, B=60, form="blocks", logo="full", footer="logo_underline_bleed", tsize=46, take_pos="none", annot=False, ink="#0D1A45"),
 "draft-Y": kit("slab-cream", W=1080, H=1080, B=74, form="timeline", logo="text", layout="chart first", title_mode="full", title=FT, sub=SUB1),
 "draft-Z": kit("apricot-page", W=1080, H=810, B=56, form="split", logo="none", footer="source", title_mode="full", title=FT, sub=SUB1, take_pos="none"),
 # ---- J-M remixes of the posted picture (1080x1350, same information)
 "draft-J": kit("puce-teal", W=1080, H=1350, B=66, form="blocks", logo="full", footer="rule_above", tsize=58, headbar="top_thin"),
 "draft-K": kit("vivid-brief", W=1080, H=1350, B=66, form="split", logo="text", tsize=56),
 "draft-L": kit("mint-ledger", W=1080, H=1350, B=66, form="hbars", logo="none", footer="source", tsize=56, take_pos="title"),
 "draft-M": kit("sky-paper", W=1080, H=1350, B=72, form="blocks", logo="full", layout="chart first", title_mode="full", title=FT, sub=SUB1, radius=3, ink="#0D1A45"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok caps", c.returncode, "|", p.stdout.strip().split(": ", 1)[-1][:120])
