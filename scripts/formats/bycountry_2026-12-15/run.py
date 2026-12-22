import json, subprocess, sys
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}; O = "/tmp/work/out"; D = "/tmp/work/specs"
SUB = {"Spectral": "Frank Ruhl Libre", "IBM Plex Serif": "PT Serif", "Libre Baskerville": "Libre Caslon Text", "Merriweather": "PT Serif", "Young Serif": "DM Serif Display"}
def kit(id, c=("main", "second", "third"), **kw):
    k = K[id]; f = k["fonts"]; s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cash": k[c[0]], "card": k[c[1]], "phone": k[c[2]], "other": k["rest"], "accent": k["accent"],
      "fonts": {"title": [SUB.get(f["title"][0], f["title"][0]), f["title"][1]], "body": f["body"], "num": f["num"]}, "tsize": min(k["title_size"], 60), "header": {"redrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "radius": min(k.get("radius", 0), 4), "kit": k["name"]}
    s.update(kw); return s
Q = dict(title_mode="full", title=["Where cash still beats cards in Europe"])
H = lambda **kw: dict({"bg": "#FBF9F0", "italic_sub": True, "fonts": {"title": ["Fraunces", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}}, **kw)
G = dict(sub="Cash and card shares of in-person payments, % · 2026")
SP = {
 "R": kit("research-report", W=1080, H=864, B=52, form="waffle", vals=1, logo="full", footer="divider", takeaway="", **Q),
 "S": kit("civic-bright", ("main","third","second"), W=1080, H=1080, B=60, form="butterfly", logo="none", **G),
 "T": kit("stat-sheet", W=1080, H=1200, B=60, form="bubbles", logo="text"),
 "U": kit("consultant-blue", W=1080, H=1080, B=60, form="pairs", logo="full", footer="logo_underline"),
 "V": kit("salmon-ledger", W=1080, H=1080, B=60, form="split", logo="none"),
 "W": kit("slab-cream", W=1080, H=1200, B=60, form="slope", logo="text", **G),
 "X": kit("apricot-page", W=1080, H=864, B=52, form="vcols", logo="none", takeaway="", **Q),
 "Y": kit("puce-teal", W=1080, H=864, B=52, form="gap", logo="text", takeaway="", title=["Where cash still beats cards in Europe"], title_mode="full", sub="Gap between cash and physical cards, percentage points of in-person payments · 2026"),
 "Z": kit("vivid-brief", W=1080, H=1080, B=60, form="scatter", logo="full", footer="logo_underline_bleed", takeaway="", **G),
 "J": kit("open-data", W=1080, H=1350, B=64, form="donuts", no_ea=1, nc=3, logo="full", footer="divider"),
 "K": kit("mint-ledger", W=1080, H=1350, B=64, form="table", logo="text"),
 "L": kit("sky-paper", W=1080, H=1350, B=64, form="ticks", logo="none"),
 "M": kit("lavender-note", W=1080, H=1350, B=64, form="hbars", fat=.92, nsize=27, logo="full", footer="rule_above", tsize=66),
 "A": H(W=1080, H=1200, B=70, form="hbars", layout="chart first", logo="full", logo_top=True, tscale=.94, **Q),
 "B": H(W=1080, H=864, B=66, form="vcols", logo="text", text_align="centre", bg="#FFFFFF", takeaway="", tscale=.94, **Q),
 "C0": H(W=1080, H=860, B=50, form="split", logo="full", title=[], takeaway=""),
 "D0": H(W=1080, H=860, B=50, form="hbars", logo="off", title=[], takeaway=""),
 "E": H(W=1080, H=1080, B=60, form="pairs", logo="full", footer="logo_underline", bg="#FFFFFF"),
 "F0": H(W=1080, H=800, B=50, form="butterfly", logo="none", title=[], takeaway="", **G),
}
for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1); r = subprocess.run(["python3", "/tmp/work/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-500:]); continue
    z = 2 if n[-1] == "0" else 1; subprocess.run(["rsvg-convert", "-w", str(sp["W"] * z), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    print(n, sp["form"], "caps", subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True).returncode)
