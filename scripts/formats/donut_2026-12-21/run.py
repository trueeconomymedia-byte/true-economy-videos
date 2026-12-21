"""A-F, R-Z and J-M drafts. run.py [letters]"""
import json, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/out"; sys.path.insert(0, D + "/../.."); from te_palette import FAMILIES as FA
K = {}
for l in open(D + "/kits.jsonl"):
    try: k = json.loads(l); K[k["id"]] = k
    except Exception: pass
fam = lambda h: next(f for f in FA.values() if h in f)
def kit(i, **kw):
    k = K[i]; a, b, c = k["main"], k["second"], k["third"]; light = fam(b)[0]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cols": [a, b, c, k["accent"] if k["accent"] not in (a, b, c) else k["rest"], light], "fonts": k["fonts"], "radius": min(k.get("radius", 0), 6), "kit": k["name"]}
    s.update(kw); return s
f = lambda t, w=700, b="Libre Franklin": {"title": [t, w], "body": [b, 500], "num": [b, 700]}
HALF = ["Lottery players get back", "55p of every £1 they spend"]
SP = {
 "A": dict(form="over", W=1080, H=1350, B=76, fonts=f("PT Serif"), align="centre", logo="text", take_on=False, pitch=98, stackamt=True, fs=34),
 "B": dict(form="list", W=1080, H=800, B=46, nohead=True, take_on=False, footer="divider", stackamt=True, fs=34, pitch=122, rk=.225, bg="#FBF9F0", fonts=f("PT Serif")),
 "C": dict(form="stack", W=1080, H=740, B=46, nohead=True, take_on=False, logo="none", gap=98),
 "D": dict(form="donut", W=1080, H=1080, B=62, title=HALF, tsize=60, bar="left_thick_34", fonts=f("Gloock", 400), bg="#FBF9F0", take_on=False, footer="logo_underline", rot=62, label_w=205, lab=106),
 "E": dict(form="bars", W=1080, H=864, B=72, layout="chart first", fonts=f("Frank Ruhl Libre"), logo="none", cols=["#1F2F63", "#3A6FC4", "#3A6FC4", "#B5CBE6", "#B5CBE6"]),
 "F": dict(form="bands", W=1080, H=1080, B=66, fonts=f("Liberation Serif", 700, "Lora"), footer="logo_underline_bleed", bar="top_thick", rk=.27, gap=108),
 "R": kit("butter-ink", form="ledger", W=1080, H=1350, B=62, footer="divider", take_on=False),
 "S": kit("slab-cream", form="fork", W=1080, H=1080, B=62, logo="text", title=["55p comes back, 45p does not"], take_on=False),
 "T": kit("mint-ledger", form="rows", W=1080, H=1080, B=62, logo="none", sub="100 tickets, each one 1p of every £1 spent. National Lottery, year to March 2026", take_on=False, bar="top_thin", per=14, hd=44, gp=16),
 "U": kit("civic-bright", form="minis", W=1080, H=1080, B=60, footer="logo_underline", take_on=False),
 "V": kit("consultant-blue", form="left", W=1080, H=864, B=56, logo="text", title=["How each £1 of lottery money is used up"], take_on=False, bar="top_thick"),
 "W": kit("vivid-brief", form="strip", W=1080, H=810, B=56, logo="none", take_on=False, sh=230),
 "X": kit("sky-paper", form="bands", W=1080, H=864, B=54, footer="rule_above", title=["A pound coin, cut the way the lottery cuts it"], take_on=False, rk=.27, gap=92),
 "Y": kit("lavender-note", form="squares", W=1080, H=864, B=56, logo="text", take_on=False, sub="Square area = money. National Lottery ticket sales, April 2025 to March 2026"),
 "Z": kit("stat-sheet", form="donut", W=1080, H=1080, B=62, logo="none", take_on=False, ring=.72, rot=62, lab=106, title=HALF, tsize=62, bar="left_thin_44"),
 "J": kit("apricot-page", form="ledger", W=1080, H=1350, B=58, footer="logo_underline_bleed", paper="#FFFFFF", take_on=False),
 "K": kit("puce-teal", form="rows", W=1080, H=1350, B=62, logo="text", take_on=False, sub="100 tickets, each one 1p of every £1 spent. National Lottery, year to March 2026", per=12, hd=50, gp=24),
 "L": kit("quiet-broadsheet", form="fork", W=1080, H=1350, B=66, logo="none", title=HALF, tsize=64, bar="top_thin", take_on=False),
 "M": kit("red-rule", form="bands", W=1080, H=1350, B=62, footer="divider", take_on=True, rk=.29, gap=132),
}
if __name__ == "__main__":
  for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/specs/{n}.json", "w"), indent=1, ensure_ascii=False)
    r = subprocess.run(["python3", D + "/draft.py", f"{D}/specs/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"] * (2 if n in "BC" else 1)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    print(n, r.stdout.strip()[:120], subprocess.run(["python3", D + "/../../caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode, subprocess.run(["python3", D + "/../../te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-120:])
