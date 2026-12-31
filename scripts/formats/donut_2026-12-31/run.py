"""A-F looks, R-Z experiments, J-M remixes for the 31 Dec donut. run.py [letters]"""
import json, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/out"; sys.path.insert(0, D + "/../.."); from te_palette import FAMILIES as FA
K = [json.loads(l) for l in open(D + "/kits.jsonl")]
def fam(h): return next((f for f in FA.values() if h in f), None)
def mix(a, b, t=.5): return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02X}" for i in (1, 3, 5))
def kit(i, **kw):
    k = K[i]; a, b, c = k["main"], k["second"], k["third"]; f = fam(c) or [mix(c, "#FFFFFF", .6), c, c]
    lt, mn, dk = f[0], f[1], f[2]
    cols = [a, b, dk, mn, mix(mn, lt, .4), mix(mn, lt, .75), lt, k["rest"]]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "cols": cols, "fonts": k["fonts"], "radius": min(k.get("radius", 0), 6), "kit": k["name"], "italic_sub": False}
    s.update(kw); return s
f = lambda t, w=700, b="Lora", it=True: {"title": [t, w], "body": [b, 500], "num": [b, 700]}
ONE = ["Where UK emissions come from"]
MONO = ["#9F130E", "#17458F", "#3A6FC4", "#6F95D4", "#94B1DD", "#B5CBE6", "#D9CFBF", "#A3978A"]
SP = {
 "A": dict(form="list", W=1080, H=1080, B=78, layout="chart first", title=ONE, toplogo="full", toplogo_side="left", logo="none", cf_top=88, fonts=f("PT Serif"), rk=.24, pitch=74, fs=27, sub="Share of UK greenhouse gas emissions by sector, 2024", tsize=58),
 "B": dict(form="overline", W=1080, H=1200, B=70, title=ONE, align="centre", fonts=f("Gloock", 400), logo="text", bg="#FBF9F0", pitch=46, fs=25, mid=30, tsize=64),
 "C": dict(form="donut", W=1080, H=1000, B=60, nohead=True, colour_labels=True, rot=110, label_w=190, lab=64, footer="divider", fonts=f("Frank Ruhl Libre", 700, "Libre Franklin"), italic_sub=False),
 "D": dict(form="list", W=1080, H=860, B=60, nohead=True, logo="none", rk=.24, pitch=76, fs=27, fonts=f("PT Serif"), sub="Share of UK greenhouse gas emissions by sector, 2024"),
 "E": dict(form="bars", W=1080, H=864, B=66, title=["Transport makes 30% of UK", "emissions, buildings 22%"], bar="left_thick_34", tsize=54, fonts=f("DM Serif Display", 400), logo="none", lw=230, sub="Share of UK greenhouse gas emissions, 2024"),
 "F": dict(form="waffle", W=1080, H=1350, B=70, title=["Every square is 1% of the", "UK's greenhouse gases"], bar="top_thick", tsize=60, fonts=f("Frank Ruhl Libre", 700), cols=MONO, key_h=200, fs=25, footer="rule_above", bg="#FFFFFF", sub="By sector, 2024 (land use rounds to zero squares)"),
 "R": kit(0, form="plate", W=1080, H=1080, B=64, title=ONE, tsize=60, sub="UK greenhouse gas emissions cut by sector, 2024", gap=62, rk=.28, logo="text"),
 "S": kit(1, form="flowin", W=1080, H=864, B=58, head_gap=64, title=ONE, tsize=54, bar="top_thin", footer="divider", lw=310, bw=130),
 "T": kit(2, form="fork", W=1080, H=1350, B=64, title=["Transport alone makes almost", "a third of UK emissions"], fork_a="All UK emissions", fork_b="The other 70%, enlarged", rest_lab="70%", tsize=60, logo="none"),
 "U": kit(3, form="donut", rot=110, W=1080, H=1080, B=62, title=ONE, tsize=58, colour_labels=True, label_w=190, lab=62, footer="logo_underline"),
 "V": kit(4, form="minis", W=1080, H=810, B=54, title=ONE, tsize=52, mcols=4, logo="text", sub="Share of UK greenhouse gas emissions by sector, 2024"),
 "W": kit(5, form="waffle", W=1080, H=1200, B=60, title=["100 squares, one for each 1%", "of the UK's greenhouse gases"], tsize=54, key_h=180, fs=24, logo="none", bar="left_thin_44"),
 "X": kit(6, form="bars", W=1080, H=864, B=62, title=ONE, tsize=56, lw=240, footer="rule_above"),
 "Y": kit(7, form="ledger", W=1080, H=1350, B=62, title=["The UK's emissions,", "sector by sector"], tsize=62, logo="text", paper="#FFFFFF", bg="#EEF1F2"),
 "Z": kit(8, form="list", W=1080, H=1080, B=62, title=ONE, tsize=58, rk=.23, pitch=74, fs=26, logo="none"),
 "J": kit(9, form="overline", W=1080, H=1350, B=64, tsize=64, pitch=52, fs=28, footer="logo_underline_bleed"),
 "K": kit(10, form="waffle", W=1080, H=1350, B=64, tsize=62, key_h=190, fs=25, logo="text", sub="One square = 1% of UK greenhouse gas emissions, 2024"),
 "L": kit(11, form="flowin", W=1080, H=1350, B=64, head_gap=70, tsize=62, lw=320, bw=150, logo="none", bar="top_thick"),
 "M": kit(12, form="donut", rot=110, W=1080, H=1350, B=64, tsize=62, take_on=True, colour_labels=True, label_w=150, lab=66, footer="divider"),
}
if __name__ == "__main__":
  for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/specs/{n}.json", "w"), indent=1, ensure_ascii=False)
    r = subprocess.run(["python3", D + "/draft.py", f"{D}/specs/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    print(n, r.stdout.strip()[:60], subprocess.run(["python3", D + "/../../caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode, subprocess.run(["python3", D + "/../../te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-140:])
