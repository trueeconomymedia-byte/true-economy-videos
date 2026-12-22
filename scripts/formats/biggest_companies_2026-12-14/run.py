import json, subprocess, sys, os
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
O = "/tmp/work/out"; D = "/tmp/work/specs"; os.makedirs(D, exist_ok=True)
def hue(h):
    import colorsys; r, g, b = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; return colorsys.rgb_to_hls(r, g, b)
def redness(h): r, g, b = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return r - (g + b) / 2
def blueness(h): r, g, b = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return b - (r + g) / 2
def kit(id, **kw):
    k = K[id]; body = k["fonts"]["body"]; cs = [k["main"], k["second"], k["third"]]
    cn = max(cs, key=redness); us = max([c for c in cs if c != cn], key=blueness); sa = [c for c in cs if c not in (cn, us)][0]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cc": {"US": us, "CN": cn, "SA": sa}, "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 58),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "italic_sub": body[0] in ("Lora", "Newsreader", "Fraunces"), "radius": k.get("radius", 0), "kit": k["name"]}
    s.update(kw); return s
SHORT = ["Amazon is now the world's biggest company"]
SP = {
 "R": kit("civic-bright", W=1080, H=864, B=56, form="cols", logo="full", footer="divider", title_mode="full", title=SHORT, take_pos="none"),
 "S": kit("stat-sheet", W=1080, H=1350, B=64, form="table", logo="text", tsize=54),
 "T": kit("consultant-blue", W=1080, H=1080, B=60, form="bubbles", logo="none", tsize=48, take_pos="none"),
 "U": kit("salmon-ledger", W=1080, H=1350, B=64, form="hbars_top", logo="full", footer="rule_above", tsize=54),
 "V": kit("slab-cream", W=1080, H=1080, B=60, form="blocks", logo="text", tsize=46, take_pos="none"),
 "W": kit("apricot-page", W=1080, H=1350, B=64, form="split", logo="none", tsize=52, take_pos="none"),
 "X": kit("puce-teal", W=1080, H=810, B=52, form="cols", logo="full", footer="logo_underline", title_mode="full", title=SHORT, take_pos="none", sub="Revenue in each company's latest financial year (Fortune Global 500, 2026)"),
 "Y": kit("vivid-brief", W=1080, H=1200, B=60, form="hbars", logo="text", tsize=50),
 "Z": kit("open-data", W=1080, H=1350, B=72, form="hbars", layout="chart first", logo="none", title_mode="full", title=SHORT, take_pos="none", bar_frac=0.5),
 "J": kit("mint-ledger", W=1080, H=1350, B=66, form="hbars", logo="full", footer="divider", tsize=56),
 "K": kit("sky-paper", W=1080, H=1350, B=66, form="table", logo="text", tsize=50, take_pos="title"),
 "L": kit("lavender-note", W=1080, H=1350, B=66, form="cols", logo="none", tsize=50),
 "M": kit("terracotta-sage", W=1080, H=1350, B=66, form="split", logo="full", footer="logo_underline_bleed", tsize=58, take_pos="none"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", "/tmp/work/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, sp["kit"], sp["form"], f'{sp["W"]}x{sp["H"]}', "caps", c.returncode)
