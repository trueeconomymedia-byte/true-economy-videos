import json, subprocess, sys, os
K = {}
for l in subprocess.run(["python3", "/tmp/tev/scripts/kit_pick.py", "100% stacked bar chart", "33"], capture_output=True, text=True).stdout.splitlines():
    if l.startswith("{"): k = json.loads(l); K[k["id"]] = k
HERE = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/out"; D = HERE + "/specs"
def kit(id, c=("main", "second", "third"), **kw):
    k = K[id]; f = k["fonts"]; s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cash": k[c[0]], "card": k[c[1]], "phone": k[c[2]], "other": k["rest"], "accent": k["ink"], "fonts": f, "tsize": min(k["title_size"], 62), "header": "plain", "radius": min(k.get("radius", 0), 4), "kit": k["name"]}
    s.update({"ink": "#111111", "muted": "#5A554B", "accent": "#111111"}); s.update(kw); return s
Q = dict(title_mode="full", title=["How Europe's new cars are powered"]); P = "Share of new cars registered, % · Jan to Nov 2026"
CC = dict(cash="#2E8F6C", card="#B5D9CB", phone="#3A6FC4", extra=["#E8B83A"], other="#A3978A")
H = lambda **kw: dict(dict({"bg": "#FBF9F0", "italic_sub": True, "sub": P, "fonts": {"title": ["Fraunces", 700], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}}, **CC), **kw)
SP = {
 "MAIN": H(W=1080, H=1350, B=64, form="solidwide", header="rule", logo="full", footer="logo_underline", **Q),
 "FB": H(W=1080, H=1350, B=30.3, form="solidwide", header="rule", logo="full", footer="logo_underline", **Q),
 "R": kit("sky-paper", W=1080, H=1200, B=60, form="ticks", logo="full", footer="divider", sub="Each line = 1% of new cars · Jan to Nov 2026", header="rule", **Q),
 "S": kit("quiet-broadsheet", ("second", "third", "main"), W=1080, H=864, B=52, form="table", logo="none", takeaway="", sub=P + " · darker = bigger share", **Q),
 "T": kit("lavender-note", W=1080, H=864, B=52, form="halfs", logo="text", title=["How many new cars are fully electric?"], title_mode="full", sub="Fully electric share in the middle · Jan to Nov 2026", takeaway=""),
 "U": kit("butter-ink", W=1080, H=864, B=52, form="waffle", vals=0, logo="full", footer="logo_underline", sub="Each dot = 1% of new cars · Jan to Nov 2026", takeaway="", **Q),
 "V": kit("red-rule", W=1080, H=864, B=52, form="minicols", logo="text", takeaway="", sub=P + " · petrol, diesel and other not shown", **Q),
 "W": kit("marker-navy", ("second", "main", "third"), W=1080, H=1080, B=60, form="numlist", logo="none", sub=P, header="rule", takeaway="", **Q),
 "X": kit("salmon-ledger", ("second", "third", "main"), W=1080, H=1200, B=60, form="splitwide", logo="full", footer="rule_above", takeaway="", sub=P + " · each part on one scale", **Q),
 "Y": kit("open-data", ("second", "third", "main"), W=1080, H=864, B=52, form="vcols", logo="text", takeaway="", sub=P, **Q),
 "Z": kit("terracotta-sage", W=1080, H=1080, B=60, form="hbars", layout="chart first", logo="none", **Q),
 "J": kit("lab-clean", ("second", "third", "main"), W=1080, H=1350, B=64, form="hbars", logo="full", footer="divider", sub=P, **Q),
 "K": kit("teal-mustard", W=1080, H=1350, B=64, form="solidwide", logo="text", sub=P, header="rule", **Q),
 "L": kit("research-report", ("second", "main", "third"), W=1080, H=1350, B=64, form="ticks", logo="none", sub="Each line = 1% of new cars · Jan to Nov 2026", **Q),
 "M": kit("civic-bright", W=1080, H=1350, B=64, form="waffle", square=1, nc=4, logo="full", footer="rule_above", sub="Each square = 1% of new cars · Jan to Nov 2026", **Q),
 "A": H(W=1080, H=1080, B=70, form="hbars", layout="chart first", logo="full", logo_top=True, **Q),
 "B": H(W=1080, H=864, B=66, form="vcols", logo="text", text_align="centre", bg="#FFFFFF", takeaway="", cash="#17458F", card="#2E8F6C", phone="#E8B83A", extra=["#9C4A8C"], **Q),
 "C0": H(W=1080, H=1120, B=50, form="solidwide", logo="full", title=[], takeaway="", footer="logo_underline"),
 "D0": H(W=1080, H=860, B=50, form="splitwide", logo="off", title=[], takeaway="", cash="#1F2F63", card="#2E8F6C", phone="#DD7F2E", extra=["#9C4A8C"]),
 "E": H(W=1080, H=1350, B=64, form="ticks", logo="none", title=["How Europe's new", "cars are powered"], left_bar=1, fonts={"title": ["DM Serif Display", 400], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}, cash="#9C4A8C", card="#2E8F6C", phone="#E8B83A", extra=["#3A6FC4"]),
 "F": H(W=1080, H=1200, B=60, form="table", logo="full", footer="divider", fonts={"title": ["Gloock", 400], "body": ["Fraunces", 500], "num": ["Fraunces", 700]}, cash="#3A6FC4", card="#2E8F6C", phone="#DD7F2E", extra=["#9C4A8C"], **Q),
}
if __name__ == "__main__":
  for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1); r = subprocess.run(["python3", HERE + "/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"] * (2 if n[-1] == "0" else 1)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = lambda *a: subprocess.run(["python3", *a, f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "caps", c("/tmp/tev/scripts/caps_check.py").returncode, c("/tmp/tev/scripts/te_palette.py", "check").stdout.strip()[-120:])
