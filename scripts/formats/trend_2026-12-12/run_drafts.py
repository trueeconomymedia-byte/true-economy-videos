import json, subprocess, sys
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
SH = ["The Fed is raising interest rates again"]
def kit(id, keep="second", lost="main", **kw):
    k = K[id]; body = k["fonts"]["body"]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_lost": k[lost], "c_keep": k[keep], "accent": k["accent"],
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 60),
         "header": {"redrule": "rule", "goldrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "italic_sub": body[0] in ("Lora", "Newsreader", "Fraunces"), "kit": k["name"]}
    s.update(kw); return s
SP = {
 "R": kit("consultant-blue", keep="second", lost="main", W=1080, H=1080, B=66, form="step", logo="full", footer="divider"),
 "S": kit("salmon-ledger", W=1080, H=1080, B=66, form="dots", logo="text"),
 "T": kit("slab-cream", W=1080, H=864, B=58, form="change", logo="none", title_mode="full", title=SH, take_pos="none"),
 "U": kit("apricot-page", W=1080, H=1080, B=66, form="moments", logo="full", footer="rule_above"),
 "V": kit("puce-teal", W=1080, H=864, B=58, form="step", logo="text", title_mode="full", title=SH, take_pos="none"),
 "W": kit("vivid-brief", W=1080, H=1200, B=70, form="dots", logo="none", layout="chart first", title_mode="full", title=SH, take_pos="none"),
 "X": kit("open-data", W=1080, H=1080, B=66, form="change", logo="full", footer="logo_underline_bleed"),
 "Y": kit("mint-ledger", W=1080, H=864, B=58, form="moments", logo="text", title_mode="full", title=SH, take_pos="none"),
 "Z": kit("sky-paper", W=1080, H=1350, B=66, form="step", logo="none", tsize=56),
 "J": kit("lavender-note", W=1080, H=1350, B=66, form="dots", logo="full", footer="divider", tsize=56),
 "K": kit("terracotta-sage", W=1080, H=1350, B=66, form="step", logo="text", tsize=60, take_pos="title"),
 "L": kit("quiet-broadsheet", W=1080, H=1350, B=66, form="change", logo="none", tsize=54),
 "M": kit("butter-ink", W=1080, H=1350, B=70, form="moments", logo="full", layout="chart first", logo_top=True, title_mode="full", title=SH, take_pos="none"),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"specs/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", "draft.py", f"specs/{n}.json", f"out/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"out/{n}.svg", "-o", f"out/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"out/{n}.svg"], capture_output=True, text=True)
    print(n, "ok caps", c.returncode, c.stdout.strip()[:120])
