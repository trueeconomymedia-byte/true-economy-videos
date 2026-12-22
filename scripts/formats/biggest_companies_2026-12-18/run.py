import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); os.makedirs(H0 + "/specs", exist_ok=True); sys.path.insert(0, "/tmp/tev/scripts")
from te_palette import house_kit
KS = {k["id"]: house_kit(k, "biggest_companies-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"biggest_companies"' in l][-13:]
def kit(i, **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], hi=k["main"], lo=k["second"], mid=k["rest"], alt=[k["second"], k["third"]], rest="#D9CFBF", fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 6), kit=k["name"], notecol=k["ink"], tsize=90)
    s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, hi="#2E8F6C", lo="#3A6FC4", tsize=96) | kw
SP = {
 "A": h(["Gloock", 400], H=1080, B=72, form="hbars", layout="chart first", logo="full", bg="#FFFFFF", name_size=24, val_size=28),
 "B": h(["PT Serif", 700], H=1200, B=78, form="hbars", text_align="centre", logo="text", bg="#FFFFFF", headbar="top_thin", hi="#1F2F63", lo="#B5CBE6", bar_frac=.66),
 "C": h(["Libre Franklin", 700], H=940, B=44, form="hbars", logo="full", footer="divider", title=[]),
 "D": h(["PT Serif", 700], H=860, B=56, form="hbars", logo="none", title=[], hi="#E8B83A", lo="#1F2F63", notecol="#111111", name_size=24, val_size=28),
 "E": h(["PT Serif", 700], H=860, B=56, form="cols", logo="none", title=[], hi="#0B6348", lo="#B5D9CB", notes=False, bg="#FBF8F1", val_size=25),
 "F": h(["Liberation Serif", 700], H=1350, B=70, form="inside", logo="none", headbar="left_thick_44", brand=True, notes=False, title=["Who do Britons buy", "their groceries from?"], tsize=74),
 "R": kit(0, H=1350, B=60, form="receipt", takeaway="Highlighted: the two biggest gains in share over a year", logo="full", footer="rule_above", title=["Where every £100 of Britain’s", "grocery money goes"], sub="Spending at supermarkets, 12 weeks to 29 November 2026", tsize=62, headbar="top_thick"),
 "S": kit(1, H=864, B=56, form="waffle", takeaway="Red: the two biggest gains in share over a year", logo="text", sub="Each square is 1% of grocery sales, 12 weeks to 29 November 2026"),
 "T": kit(2, H=1080, B=62, form="treemap", takeaway="Highlighted: the two biggest gains in share over a year", logo="none"),
 "U": kit(3, H=810, B=52, form="tins", takeaway="Highlighted: the two biggest gains in share over a year", logo="full", footer="divider", tsize=72),
 "V": kit(4, H=1080, B=64, form="strip", takeaway="Orange: the two biggest gains in share over a year", logo="text", headbar="top_thin"),
 "W": kit(5, H=1200, B=64, form="steps", takeaway="Highlighted: the two biggest gains in share over a year", logo="none", title=["Three supermarkets take more than", "half of Britain’s grocery money"], sub="Running total of grocery sales share, 12 weeks to 29 November 2026", tsize=58),
 "X": kit(6, H=864, B=54, form="cols", logo="full", footer="logo_underline", tsize=76, val_size=27),
 "Y": kit(7, H=1080, B=64, form="pairs", logo="text", title=["Aldi and Lidl together", "outsell Sainsbury’s"], tsize=66, headbar="left_thick_34"),
 "Z": kit(8, H=1080, B=72, form="inside", layout="chart first", logo="none"),
 "J": kit(9, H=1350, B=66, form="inside", logo="full", footer="rule_above"),
 "K": kit(10, H=1350, B=66, form="table", logo="text"),
 "L": kit(11, H=1350, B=66, form="lolli", logo="none", headbar="top_thin"),
 "M": kit(12, H=1350, B=66, form="hbars", logo="full", footer="logo_underline_bleed", bar_frac=.36),
}
only = sys.argv[1:]
for n, s in SP.items():
    if only and n not in only: continue
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-700:]); continue
    z = 2 if n in "CDE" else 1; subprocess.run(["rsvg-convert", "-w", str(1080 * z), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-200:]
    print(n, s.get("kit", "house"), s["form"], "caps", c, "|", p)
