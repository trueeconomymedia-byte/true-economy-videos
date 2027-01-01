import json, os, subprocess, sys
D = "/tmp/tev/scripts/formats/bubbles_2027-01-01"; B = "/tmp/tev/scripts/formats/bubbles_gold_2027-01-01.py"; O = sys.argv[1]; os.makedirs(O, exist_ok=True)
K = {}
for ln in open("/tmp/kits_now.jsonl"):
    ln = ln.strip()
    if ln.startswith("{"): k = json.loads(ln); K[k["id"]] = k   # kit_pick.py output: kits already on the 16 Dec palette
OK = {"#111111","#141414","#22262B","#5A554B","#646B73","#D9CFBF","#A3978A"} | set(x.upper() for x in subprocess.run(["python3","/tmp/tev/scripts/te_palette.py","list"],capture_output=True,text=True).stdout.replace(",", " ").split() if x.startswith("#"))
def redish(h): r, g, b = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return r > 150 and g < 120 and b < 120
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; sans = body[0] not in ("Lora", "Newsreader", "Fraunces")
    s = {"bg": k["bg"], "ink": k["ink"] if k["ink"].upper() in OK else "#111111", "muted": k["muted"] if k["muted"].upper() in OK else "#5A554B", "grid": k["grid"], "c_us": k["main"], "c_rest": k["rest"] if k["rest"].upper() in OK else "#D9CFBF", "c_sum": k["second"],
         "c_hi": "#1F2F63" if redish(k["main"]) else "#D94437", "accent": k["ink"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 56),
         "header": "plain", "radius": k.get("radius", 0) and 6, "italic_sub": not sans, "start": 0.75}
    s.update(kw); return s
ONE = ["The US holds 26 times as much gold as the UK"]
SHORT = ["The US holds 26 times the UK's gold"]
LF = ["Libre Franklin", 400]; LFB = ["Libre Franklin", 600]
SP = {
 "A": {"W": 1080, "H": 1080, "B": 76, "layout": "chart first", "title_mode": "full", "title": SHORT, "fonts": {"title": ["Frank Ruhl Libre", 700], "body": LF, "num": LFB}, "bg": "#FFFFFF", "header": "plain", "label_room": 70},
 "B": {"W": 1080, "H": 1200, "B": 80, "title_mode": "full", "title": ONE, "fonts": {"title": ["Gloock", 400], "body": LF, "num": LFB}, "header": "thin", "footer": "rule_above", "take_pos": "title", "logo": "text", "label_room": 70},
 "C0": {"W": 1080, "H": 640, "B": 48, "show_title": False, "take_pos": "none", "form": "row", "footer": "divider", "header": "plain"},
 "D0": {"W": 1080, "H": 720, "B": 48, "show_title": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "squares", "header": "plain"},
 "E0": {"W": 1080, "H": 680, "B": 56, "show_title": False, "show_sub": False, "take_pos": "none", "logo": "none", "footer": "source", "form": "bubbles", "header": "plain", "start": 0.62, "label_room": 70},
 "F": {"W": 1080, "H": 864, "B": 60, "fonts": {"title": ["DM Serif Display", 400], "body": LF, "num": LFB}, "tsize": 50, "take_pos": "none", "logo": "none", "form": "tiles",
       "bg": "#FBF6EA", "footer": "source", "header": "vbar"},
 "draft-R": kit("consultant-blue", W=1080, H=1080, B=62, form="bubbles", logo="full", footer="divider", tsize=44, take_pos="none", header="vbar", label_room=70),
 "draft-S": kit("quiet-broadsheet", W=1080, H=864, B=56, form="squares", logo="text", tsize=40, take_pos="none", header="bar"),
 "draft-T": kit("slab-cream", W=1080, H=810, B=54, form="tiles", logo="none", footer="source", tsize=38, take_pos="none"),
 "draft-U": kit("apricot-page", W=1080, H=1080, B=64, form="row", logo="full", footer="logo_underline", title_mode="full", title=ONE, take_pos="none", header="thin"),
 "draft-V": kit("puce-teal", c_rest="#B5D9CB", W=1080, H=864, B=56, form="strip", logo="text", tsize=40, take_pos="none"),
 "draft-W": kit("vivid-brief", W=1080, H=1200, B=64, form="cols", logo="none", footer="source", tsize=46, take_pos="title"),
 "draft-X": kit("mint-ledger", W=1080, H=1080, B=66, form="bubbles", logo="full", layout="chart first", title_mode="full", title=SHORT, label_room=70),
 "draft-Y": kit("sky-paper", W=1080, H=864, B=56, form="hbars", logo="text", tsize=40, take_pos="none"),
 "draft-Z": kit("lavender-note", W=1080, H=1350, B=66, form="tiles", logo="none", footer="source", tsize=50),
 "draft-J": kit("butter-ink", W=1080, H=1350, B=66, form="bubbles", logo="full", footer="rule_above", tsize=50, header="vbar", label_room=70),
 "draft-K": kit("red-rule", W=1080, H=1350, B=66, form="strip", logo="text", tsize=50, take_pos="title"),
 "draft-L": kit("marker-navy", W=1080, H=1350, B=66, form="squares", logo="none", footer="source", tsize=50),
 "draft-M": kit("salmon-ledger", W=1080, H=1350, B=70, form="hbars", logo="full", layout="chart first", title_mode="full", title=SHORT),
}
only = sys.argv[2:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", B, f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), "-b", sp.get("bg", "#FBF9F0"), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok", "caps", c.returncode, p.stdout.strip()[-60:])
