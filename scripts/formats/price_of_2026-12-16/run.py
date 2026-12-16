import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(H0 + "/specs", exist_ok=True); sys.path.insert(0, "/tmp/tev/scripts")
from te_palette import house_kit
KS = {k["id"]: house_kit(k, "price_of-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"price_of"' in l][-13:]
T1 = ["What a tank of petrol costs, by country"]; T2 = ["A tank of petrol costs $116 in", "the Netherlands, $46 in the US"]; SS = "50 litres (13.2 US gallons), in US dollars, 7 December 2026"
def kit(i, **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], hi=k["main"], lo=k["second"], mid=k["rest"], dot=k["rest"], fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 6), kit=k["name"], title=T2, sub=SS)
    s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, title=T2, sub=SS, **kw)
SP = {
 "A": h(["Gloock", 400], W=1080, H=1080, B=72, form="hbars", layout="chart first", logo="full", title_="", bg="#FFFFFF", flags=True, litre=False) | dict(title=T1, tsize=96),
 "B": h(["DM Serif Display", 400], W=1080, H=1200, B=76, form="hbars", text_align="centre", logo="text", bg="#FFFFFF", headbar="top_thin") | dict(title=T1, tsize=96),
 "C": h(["Libre Franklin", 700], W=1080, H=1000, B=44, form="hbars", logo="full", footer="divider", litre=False) | dict(title=[]),
 "D": h(["PT Serif", 700], W=1080, H=905, B=56, form="hbars", logo="none", litre=False, mid="#C3CFEC", lo="#1F2F63") | dict(title=[]),
 "E": h(["Libre Caslon Text", 700], W=1080, H=864, B=56, form="cols", logo="none", headbar="left_thin_34", mid="#B5D9CB", lo="#0B6348", bg="#FDFBF6", tsize=50),
 "F": h(["Liberation Serif", 700], W=1080, H=1350, B=70, form="inside", logo="full", footer="logo_underline", headbar="left_thick_44", mid="#B5CBE6", lo="#17458F", tsize=56),
 "R": kit(0, W=1080, H=1350, B=64, form="drops", logo="full", footer="rule_above", tsize=60, headbar="top_thick", italic_sub=False),
 "S": kit(1, W=1080, H=864, B=56, form="tanks", logo="text", title=["How much petrol does $50 buy?"], tsize=66, sub="Litres at the pump price in each country, 7 December 2026"),
 "T": kit(2, W=1080, H=1350, B=60, form="board", logo="none", title=T1, tsize=90, rowa="#F5E3B5", rowb="#F5E3B5"),
 "U": kit(3, W=1080, H=1200, B=66, form="lolli", logo="full", footer="divider", headbar="left_thick_34", tsize=52),
 "V": kit(4, W=1080, H=810, B=56, form="strip", logo="text", title=T1, tsize=80, dot="#1F2F63"),
 "W": kit(5, W=1080, H=864, B=56, form="bubbles", logo="none", tsize=50, gap_top=26),
 "X": kit(6, W=1080, H=810, B=54, form="cols", logo="full", footer="logo_underline", title=T1, tsize=80, headbar="top_thick", bar_frac=.6),
 "Y": kit(7, W=1080, H=1350, B=64, form="extra", logo="text", tsize=56, title=["How much more than Americans", "does everyone else pay for petrol?"]),
 "Z": kit(8, W=1080, H=1080, B=70, form="hbars", layout="chart first", logo="none", title=T1, tsize=90, litre=False, bar_frac=.5),
 "J": kit(9, W=1080, H=1350, B=66, form="table", logo="full", footer="rule_above", tsize=56),
 "K": kit(10, W=1080, H=1350, B=66, form="cols", logo="text", tsize=56, val_size=28, gap_top=56),
 "L": kit(11, W=1080, H=1350, B=66, form="inside", logo="none", tsize=58, headbar="top_thin"),
 "M": kit(12, W=1080, H=1350, B=66, form="hbars", logo="full", footer="logo_underline_bleed", tsize=56, headbar="left_thin_44", bar_frac=.34),
}
only = sys.argv[1:]
for n, s in SP.items():
    if only and n not in only: continue
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-700:]); continue
    z = 2 if n in "CD" else 1; subprocess.run(["rsvg-convert", "-w", str(s["W"] * z), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-230:]
    print(n, s.get("kit", "house"), s["form"], "caps", c, "|", p)
