import json, subprocess, sys
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}; O = "/tmp/work/out"; D = "/tmp/work/specs"
SUB = {"Spectral": "Frank Ruhl Libre", "IBM Plex Serif": "PT Serif", "Libre Baskerville": "Libre Caslon Text"}
def kit(id, keep="main", **kw):
    k = K[id]; f = k["fonts"]; s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "keep": k[keep], "cost": k["rest"], "second": k["second" if keep != "second" else "main"], "third": k["third"], "accent": k["accent"],
      "fonts": {"title": [SUB.get(f["title"][0], f["title"][0]), f["title"][1]], "body": f["body"], "num": f["num"]}, "tsize": min(k["title_size"], 60), "header": {"redrule": "rule", "shortbar": "bar"}.get(k["header"], "plain"), "italic_sub": False, "radius": min(k.get("radius", 0), 4), "kit": k["name"]}
    s.update(kw); return s
ONE = ["Cinemark keeps more from snacks than tickets"]; Q = dict(title_mode="full", title=ONE)
H = lambda f, **kw: dict({"bg": "#FBF9F0", "fonts": {"title": f, "body": ["Liberation Serif", 400], "num": ["Liberation Serif", 700]}}, **kw)
SP = {
 "R": kit("teal-mustard", "second", W=1080, H=1350, B=64, form="receipt", logo="full"),
 "S": kit("butter-ink", tsize=43, W=1080, H=1080, B=56, form="fill", logo="none", takeaway="", **Q),
 "T": kit("mint-ledger", "third", W=1080, H=864, B=52, form="dots", logo="text", takeaway="", **Q),
 "U": kit("quiet-broadsheet", W=1080, H=810, B=50, form="waterfall", logo="none", takeaway="", **Q),
 "V": kit("marker-navy", W=1080, H=1080, B=60, form="slope", logo="text"),
 "W": kit("lavender-note", W=1080, H=864, B=52, form="donut", logo="full", footer="rule_above", takeaway="", **Q),
 "X": kit("red-rule", "second", tsize=43, W=1080, H=810, B=52, form="hstack", logo="none", takeaway="", **Q),
 "Y": kit("sky-paper", "second", W=1080, H=1080, B=60, form="blocks", logo="full", footer="logo_underline"),
 "Z": kit("open-data", "third", W=1080, H=1200, B=70, form="paired", layout="chart first", logo="text", **Q),
 "J": kit("puce-teal", "second", W=1080, H=1350, B=64, form="sankey", logo="full", footer="divider"),
 "K": kit("lab-clean", "third", W=1080, H=1350, B=64, form="lines", logo="text"),
 "L": kit("terracotta-sage", "second", W=1080, H=1350, B=64, form="cols", logo="none", gap=.03, tsize=70),
 "M": kit("vivid-brief", W=1080, H=1350, B=64, form="hstack", logo="full", footer="logo_underline_bleed"),
 "A": H(["Gloock", 400], W=1080, H=1080, B=70, form="cols", layout="chart first", logo="full", logo_top=True, **Q),
 "B": H(["DM Serif Display", 400], W=1080, H=864, B=66, form="hstack", logo="text", text_align="centre", bg="#FFFFFF", takeaway="", **Q),
 "C0": H(["PT Serif", 700], W=1080, H=900, B=50, form="cols", logo="full", title=[], takeaway=""),
 "D0": H(["PT Serif", 700], W=1080, H=760, B=50, form="hstack", logo="off", title=[], takeaway=""),
 "E": H(["Frank Ruhl Libre", 700], W=1080, H=1200, B=60, form="slope", logo="full", footer="rule_above", bg="#FFFFFF"),
 "F0": H(["PT Serif", 700], W=1080, H=800, B=50, form="waterfall", logo="none", title=[], takeaway=""),
}
for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1); r = subprocess.run(["python3", "/tmp/work/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-500:]); continue
    z = 2 if n[-1] == "0" else 1; subprocess.run(["rsvg-convert", "-w", str(sp["W"] * z), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    print(n, sp["form"], "caps", subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True).returncode)
