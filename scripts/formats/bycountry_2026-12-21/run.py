import json, subprocess, sys, os
K = {}
for l in subprocess.run(["python3", "/tmp/tev/scripts/kit_pick.py", "100% stacked bar chart", "33"], capture_output=True, text=True).stdout.splitlines():
    if l.startswith("{"): k = json.loads(l); K[k["id"]] = k
HERE = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/out"; D = HERE + "/specs"
def kit(id, c=("main", "second", "third"), **kw):
    k = K[id]; f = k["fonts"]; s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cash": k[c[0]], "card": k[c[1]], "phone": k[c[2]], "other": k["rest"], "accent": k["ink"], "fonts": f, "tsize": min(k["title_size"], 62), "header": "plain", "radius": min(k.get("radius", 0), 4), "kit": k["name"]}
    s.update(kw); return s
Q = dict(title_mode="full", title=["Who owns their home outright?"]); P = "Share of households, % · 2024 or latest year"
H = lambda **kw: dict({"bg": "#FBF9F0", "italic_sub": True, "sub": P, "fonts": {"title": ["Fraunces", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}}, **kw)
SP = {
 "R": kit("sky-paper", ("second", "third", "main"), W=1080, H=1200, B=60, form="houses", logo="full", footer="divider", sub="Ten houses = all households · 2024 or latest year", header="rule", **Q),
 "S": kit("civic-bright", ("second", "third", "main"), W=1080, H=864, B=52, form="treemap", logo="none", takeaway="", sub="Each square is all of a country's households, split by area · 2024 or latest year", **Q),
 "T": kit("mint-ledger", ("second", "main", "third"), W=1080, H=1080, B=60, form="street", logo="text", title=["If the UK were 100 homes"], title_mode="full", sub="How households hold their home · UK 2024-25, others 2024 or latest", takeaway="", header="rule"),
 "U": kit("apricot-page", ("main", "second", "third"), W=1080, H=1080, B=60, form="groups", logo="full", footer="logo_underline", title=["Own, borrow or rent?"], title_mode="full", sub="The most common way to hold a home, and its share of households · 2024 or latest", takeaway=""),
 "V": kit("puce-teal", ("second", "third", "main"), W=1080, H=864, B=52, form="halfs", logo="text", takeaway="", sub=P + " · number = owned outright", **Q),
 "W": kit("stat-sheet", ("second", "third", "main"), W=1080, H=1080, B=60, form="minicols", logo="none", sub=P, header="rule", **Q),
 "X": kit("slab-cream", ("second", "third", "main"), W=1080, H=864, B=52, form="roofs", logo="full", footer="rule_above", takeaway="", sub=P, **Q),
 "Y": kit("consultant-blue", ("second", "main", "third"), W=1080, H=1200, B=60, form="strips", logo="text", sub=P, **Q),
 "Z": kit("vivid-brief", ("second", "main", "third"), W=1080, H=1080, B=60, form="diverge", logo="full", footer="logo_underline_bleed", sub=P + ' · "other" not shown', header="rule", **Q),
 "J": kit("lavender-note", W=1080, H=1350, B=64, form="twobars", logo="full", footer="divider", sub=P, **Q),
 "K": kit("lab-clean", ("second", "third", "main"), W=1080, H=1350, B=64, form="numlist", logo="text", sub=P, **Q),
 "L": kit("terracotta-sage", ("second", "third", "main"), W=1080, H=1350, B=64, form="steps", logo="none", sub=P, header="rule", **Q),
 "M": kit("research-report", W=1080, H=1350, B=64, form="bighouse", logo="full", footer="rule_above", sub=P, **Q),
 "A": H(W=1080, H=1080, B=70, form="hbars", layout="chart first", logo="full", logo_top=True, **Q),
 "B": H(W=1080, H=864, B=66, form="vcols", logo="text", text_align="centre", bg="#FFFFFF", takeaway="", cash="#0B6348", card="#B5D9CB", phone="#DD7F2E", **Q),
 "C0": H(W=1080, H=1120, B=50, form="ticks", logo="full", title=[], takeaway="", footer="logo_underline"),
 "D0": H(W=1080, H=860, B=50, form="hbars", logo="off", title=[], takeaway="", cash="#17458F", card="#B5CBE6", phone="#E8B83A"),
 "E": H(W=1080, H=1350, B=64, form="butterfly", logo="full", footer="rule_above", title=["Own outright", "or rent?"], left_bar=1, sub="Share of households · mortgage-holders not shown · 2024 or latest", phone="#D94437"),
 "F0": dict(H(W=1080, H=860, B=50, form="split", logo="none", title=[], takeaway="", cash="#9C4A8C", card="#E8C3E0", phone="#3A6FC4"), sub=""),
}
if __name__ == "__main__":
  for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1); r = subprocess.run(["python3", HERE + "/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"] * (2 if n[-1] == "0" else 1)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = lambda *a: subprocess.run(["python3", *a, f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "caps", c("/tmp/tev/scripts/caps_check.py").returncode, c("/tmp/tev/scripts/te_palette.py", "check").stdout.strip()[-160:])
