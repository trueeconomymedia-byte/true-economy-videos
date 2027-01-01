"""A-F, R-Z and J-M drafts for the 1 Jan 2027 trend post. run.py [letters]"""
import json, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/out"; os.makedirs(O, exist_ok=True); S = "/tmp/tev/scripts"
sys.path.insert(0, S); from te_palette import FAMILIES as FA
K = {k["id"]: k for k in map(json.loads, open(D + "/kits.jsonl"))}
def fam(h): return next((f for f in FA.values() if h in f), None)
def kit(i, **kw):
    k = K[i]; s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "can": k["main"], "fonts": k["fonts"], "radius": min(k.get("radius", 0), 6), "kit": k["name"]}
    f2, f3 = fam(k["second"]) or FA["blue"], fam(k["third"]) or FA["gold"]
    s["sev"] = [f2[1], f2[0], f3[1], f3[0], k["rest"], f2[2], f3[2]]   # the seven in the kit's second/third families, light and dark alternating
    s["sev_one"] = k["second"]; s.update(kw); return s
f = lambda t, w=700, b="Libre Franklin": {"title": [t, w], "body": [b, 400], "num": [b, 600]}
ONE = ["Canada buys more US cars than seven countries combined"]
SHORT2 = ["Canada out-buys seven", "countries combined"]
NOH = dict(nohead=True)
SP = {
 # A-F: house palette, built layout variations
 "A": dict(form="cols", W=1080, H=1080, B=72, layout="chart first", title=ONE, tsize=70, fonts=f("PT Serif"), logo="full", footer="divider", bw=220, gap=60, name_size=22, lab_size=22, lab_pitch=35),
 "B": dict(form="cols", W=1080, H=900, B=56, logo="full", take_on=False, fonts=f("DM Serif Display", 400), bw=230, lab_size=22, lab_pitch=30, _post=["band", "dark", "top"], **NOH),
 "C": dict(form="hbars", W=1080, H=760, B=56, logo="none", take_on=False, fonts=f("Liberation Serif"), _post=["article", "dark", "bottom"], **NOH),
 "D": dict(form="split", W=1080, H=1080, B=60, bh=96, key_pitch=42, title=["Canada buys more US cars than seven nations combined"], tsize=64, logo="text", fonts=f("Gloock", 400), bar="top_thick", take_on=False, key_cols=2),
 "E": dict(form="circles", W=1080, H=1200, B=64, logo="none", fonts=f("Frank Ruhl Libre"), bar="left_thin_34", tsize=56, sev_one="#1F2F63", bg="#FFFFFF", take_on=False, sub="US exports of cars and trucks, 2025, US dollars. Circle area = value"),
 "F": dict(form="units", W=1080, H=820, B=56, logo="none", take_on=False, fonts=f("Libre Caslon Text"), _post=["article", "light", "top"], **NOH),
 # R-Z: nine kits, Facebook shapes
 "R": kit("sky-paper", form="hbars", W=1080, H=1200, B=60, footer="rule_above", tsize=54, bar="top_thin", take_on=False),
 "S": kit("lavender-note", form="split", W=1080, H=1080, B=56, bh=84, key_pitch=40, logo="text", tsize=50, take_on=False),
 "T": kit("butter-ink", form="units", W=1080, H=1350, B=60, logo="none", tsize=52, take_on=False),
 "U": kit("red-rule", form="circles", W=1080, H=1200, B=58, footer="divider", tsize=50, bar="left_thick_34", take_on=False, sub="US exports of cars and trucks, 2025. Circle area = value"),
 "V": kit("marker-navy", form="cols", W=1080, H=1080, B=58, logo="text", tsize=52, take_on=False, bw=220, lab_size=22, lab_pitch=30),
 "W": kit("salmon-ledger", form="hbars", W=1080, H=1080, B=56, logo="none", title=SHORT2, tsize=60, take_on=False),
 "X": kit("open-data", form="cols", W=1080, H=864, B=52, footer="logo_underline", title=ONE, tsize=50, take_on=False, bw=200, gap=50, name_size=21, lab_size=20, lab_pitch=28, val_size=26),
 "Y": kit("terracotta-sage", form="units", W=1080, H=1200, B=56, logo="text", tsize=50, bar="top_thick", take_on=False, cr=5),
 "Z": kit("lab-clean", form="cols", W=1080, H=1200, B=60, logo="none", layout="chart first", title=ONE, tsize=60, bw=240, lab_size=22, lab_pitch=30),
 # J-M: four remixes, always 1080x1350
 "J": kit("teal-mustard", form="cols", W=1080, H=1350, B=66, footer="logo_underline_bleed", tsize=58, bar="left_thin_44", bw=250),
 "K": kit("research-report", form="hbars", W=1080, H=1350, B=66, logo="text", tsize=56),
 "L": kit("civic-bright", form="split", W=1080, H=1350, B=66, logo="none", tsize=58, bar="top_thin", bh=150, key_cols=1, key_pitch=52),
 "M": kit("stat-sheet", form="units", W=1080, H=1350, B=66, footer="rule_above", tsize=56),
}
TITLE = "Canada buys more US cars and trucks than seven countries combined"
for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    post = sp.pop("_post", None)
    json.dump(sp, open(f"{D}/specs/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", D + "/draft.py", f"{D}/specs/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}-body.png" if post else f"{O}/{n}.png"])
    if post and post[0] == "band":
        subprocess.run(["python3", S + "/header_band.py", f"{O}/{n}-body.png", f"{O}/{n}.png", "--title", TITLE, "--theme", post[1], "--pos", post[2], "--corners", "round"])
    elif post:
        subprocess.run(["python3", S + "/article_card.py", f"{O}/{n}-body.png", f"{O}/{n}.png", "--kicker", "Trade war", "--title", TITLE,
                        "--stand", "The US is raising tariffs on Canadian cars to 35%, yet Canada is its biggest car customer.", "--theme", post[1], "--pos", post[2]])
    caps = subprocess.run(["python3", S + "/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    pal = subprocess.run(["python3", S + "/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-70:]
    print(n, sp["form"], "caps", caps, pal)
