"""A-F, R-Z and J-M drafts. run.py [letters]"""
import json, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/out"; os.makedirs(O, exist_ok=True); sys.path.insert(0, D + "/../.."); from te_palette import FAMILIES as FA
K = {}
for l in open(D + "/kits.jsonl"):
    try: k = json.loads(l); K[k["id"]] = k
    except Exception: pass
fam = lambda h: next(f for f in FA.values() if h in f)
def mix(a, b, t=.5): return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02X}" for i in (1, 3, 5))
def kit(i, keyed=False, **kw):
    k = K[i]; a, b, c = k["main"], k["second"], k["third"]; A, B_, C_ = fam(a), fam(b), fam(c)
    cols = [a, b, c, A[0], mix(B_[0], B_[1], .55), B_[0], mix(C_[0], C_[1], .5), C_[0], k["rest"], A[2] if A[2] != a else A[1]]
    if not keyed: cols = [a, b, c] + [k["rest"]] + [C_[0]] * 4 + [k["rest"]] * 2 if kw.get("form") != "groups" else [a, b, c, k["rest"], B_[0], B_[0], B_[0], B_[0], k["rest"], k["rest"]]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cols": cols, "fonts": k["fonts"], "radius": min(k.get("radius", 0), 6), "kit": k["name"], "up": a, "down": b}
    s.update(kw); return s
f = lambda t, w=700, b="Libre Franklin": {"title": [t, w], "body": [b, 500], "num": [b, 700]}
CH = dict(title=["What got dearer, and cheaper, this Christmas"], sub="Price change on a year earlier, items in a Christmas dinner, 29 November 2026", take="The whole dinner costs £33.58 for four, up 3.3%.")
VEGT = ["A bottle of wine costs more than", "all the Christmas vegetables"]; TUR = ["Turkey is 43% of the cost", "of Christmas dinner"]
SP = {
 "A": dict(form="over", W=1080, H=1200, B=76, layout="chart first", fonts=f("PT Serif"), logo="none"),
 "B": dict(form="list", W=1080, H=800, B=46, nohead=True, take_on=False, logo="none", pitch=60, fonts=f("PT Serif")),
 "C": dict(form="groups", W=1080, H=860, B=46, nohead=True, take_on=False, footer="logo_underline", fonts=f("PT Serif"), cols=["#D94437", "#E8B83A", "#6C2360", "#A65A0A", "#0B6348", "#2E8F6C", "#B5D9CB", "#B5D9CB", "#D9CFBF", "#E8C3E0"]),
 "D": dict(form="donut", W=1080, H=1080, B=62, title=TUR, tsize=58, bar="left_thick_34", logo="text", fonts=f("Gloock", 400), bg="#FBF9F0", take_on=False),
 "E": dict(form="stack", W=1080, H=860, B=46, nohead=True, take_on=False, logo="none", gap=43, bg="#FBF9F0"),
 "F": dict(form="bars", W=1080, H=1080, B=66, fonts=f("Libre Caslon Text"), footer="logo_underline_bleed", bar="top_thin", cols=["#D94437", "#E8B83A", "#6C2360", "#A65A0A"] + ["#2E8F6C"] * 4 + ["#D9CFBF", "#9C4A8C"]),
 "R": kit("salmon-ledger", form="receipt", W=1080, H=1350, B=62, footer="divider", paper="#FFFFFF", title=["The Christmas dinner receipt"]),
 "S": kit("open-data", form="change", W=1080, H=1080, B=62, logo="text", **CH),
 "T": kit("terracotta-sage", form="stack", W=1080, H=1200, B=64, logo="none", title=TUR, tsize=66, take_on=False),
 "U": kit("lab-clean", form="circles", W=1080, H=1080, B=56, footer="logo_underline", take_on=False, tsize=60, sub="Circle area = price. Estimate for a family of four in Britain, 29 November 2026"),
 "V": kit("teal-mustard", form="cols", W=1080, H=864, B=54, logo="text", tsize=60, bar="top_thin", take_on=False),
 "W": kit("research-report", keyed=True, form="over", W=1080, H=1200, B=64, logo="none", take_on=False),
 "X": kit("civic-bright", form="groups", W=1080, H=864, B=54, footer="rule_above", title=VEGT, tsize=50, bar="left_thin_34", take_on=False),
 "Y": kit("stat-sheet", keyed=True, form="pennies", round=True, W=1080, H=864, B=56, logo="text", title=["Where each £1 of Christmas dinner goes"], take_on=False, sub="Each circle = 1p of every £1 spent, rounded. Britain, 29 November 2026"),
 "Z": kit("consultant-blue", form="waterfall", W=1080, H=1080, B=62, logo="none", title=["How Christmas dinner adds up to £33.58"], take_on=False),
 "J": kit("slab-cream", form="receipt", W=1080, H=1350, B=58, footer="logo_underline_bleed", pw=964, paper="#FFFFFF", take_on=False),
 "K": kit("apricot-page", keyed=True, form="over", W=1080, H=1350, B=66, logo="text", bar="top_thick"),
 "L": kit("puce-teal", form="stack", W=1080, H=1350, B=66, logo="none", gap=50),
 "M": kit("vivid-brief", form="groups", W=1080, H=1350, B=66, footer="divider", title=VEGT, tsize=56, bar="left_thick_44", take_on=False),
}
for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/specs/{n}.json", "w"), indent=1, ensure_ascii=False)
    r = subprocess.run(["python3", D + "/draft.py", f"{D}/specs/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"] * (2 if n in "BCE" else 1)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    print(n, sp["form"], subprocess.run(["python3", D + "/../../caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode, subprocess.run(["python3", D + "/../../te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-110:])
