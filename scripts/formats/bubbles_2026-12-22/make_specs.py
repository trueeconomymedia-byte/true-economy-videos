import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/bubbles_2026-12-22"; B = "/tmp/tev/scripts/formats/bubbles_brics_2026-12-22.py"; O = sys.argv[1]; os.makedirs(O, exist_ok=True)
K = {}
for ln in open("/tmp/kits_now.jsonl"):
    ln = ln.strip()
    if ln.startswith("{"): k = json.loads(ln); K[k["id"]] = k   # kit_pick.py output: kits already moved onto the 16 Dec palette
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces")
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_us": k["main"], "c_rest": k["rest"], "c_sum": k["second"], "accent": k["ink"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 56),
         "header": "plain", "radius": k.get("radius", 0) and 6, "italic_sub": not sans, "start": 0.75}
    s.update(kw); return s
ONE = ["China outweighs the other four original BRICS, twice over"]
SUB = "Size of each economy (GDP) in 2025, US dollars"
SP = {
 "A": {"W": 1080, "H": 1080, "B": 76, "layout": "chart first", "title_mode": "full", "title": ONE, "fonts": {"title": ["Frank Ruhl Libre", 700], "body": ["Lora", 500], "num": ["Lora", 700]}, "bg": "#FFFFFF", "header": "plain", "start": 0.75},
 "B": {"W": 1080, "H": 1200, "B": 80, "title_mode": "full", "title": ONE, "fonts": {"title": ["Libre Caslon Text", 700], "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, "italic_sub": False,
       "header": "bar", "accent": "#111111", "footer": "rule_above", "take_pos": "title", "start": 0.75},
 "C0": {"W": 1080, "H": 620, "B": 48, "show_title": False, "take_pos": "none", "form": "row", "footer": "rule_above", "header": "plain"},
 "D0": {"W": 1080, "H": 700, "B": 48, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "squares", "header": "plain"},
 "E0": {"W": 1080, "H": 630, "B": 40, "show_title": False, "show_sub": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "bubbles", "header": "plain", "start": 0.62, "B": 56},
 "F": {"W": 1080, "H": 864, "B": 60, "fonts": {"title": ["DM Serif Display", 400], "body": ["DM Sans", 500], "num": ["DM Sans", 700]}, "tsize": 46, "italic_sub": False, "take_pos": "none", "logo": "text", "form": "tiles",
       "bg": "#FBF6EA", "footer": "source", "header": "vbar"},
 "draft-R": kit("research-report", W=1080, H=1080, B=62, form="bubbles", logo="full", footer="divider", tsize=44, take_pos="none", header="vbar"),
 "draft-S": kit("civic-bright", W=1080, H=864, B=56, form="squares", logo="text", tsize=40, take_pos="none"),
 "draft-T": kit("stat-sheet", W=1080, H=810, B=54, form="tiles", logo="none", footer="source", tsize=38, take_pos="none"),
 "draft-U": kit("consultant-blue", W=1080, H=1080, B=64, form="row", logo="full", footer="logo_underline", title_mode="full", title=ONE, take_pos="none", header="bar"),
 "draft-V": kit("slab-cream", W=1080, H=864, B=56, form="strip", logo="text", tsize=40, take_pos="none"),
 "draft-W": kit("apricot-page", W=1080, H=1200, B=64, form="cols", logo="none", footer="source", tsize=46, take_pos="title"),
 "draft-X": kit("puce-teal", W=1080, H=1080, B=66, form="bubbles", logo="full", layout="chart first", title_mode="full", title=ONE),
 "draft-Y": kit("vivid-brief", W=1080, H=864, B=56, form="hbars", logo="text", tsize=40, take_pos="none"),
 "draft-Z": kit("mint-ledger", W=1080, H=1350, B=66, form="tiles", logo="none", footer="source", tsize=50),
 "draft-J": kit("sky-paper", W=1080, H=1350, B=66, form="bubbles", logo="full", footer="rule_above", tsize=50, header="vbar"),
 "draft-K": kit("lavender-note", c_rest="#EFC9AB", W=1080, H=1350, B=66, form="strip", logo="text", tsize=50, take_pos="title"),
 "draft-L": kit("quiet-broadsheet", W=1080, H=1350, B=66, form="squares", logo="none", footer="source", tsize=50),
 "draft-M": kit("butter-ink", W=1080, H=1350, B=70, form="bubbles", logo="full", layout="chart first", title_mode="full", title=ONE),
}
only = sys.argv[2:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok", "caps", c.returncode, p.stdout.strip()[-60:])
