import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d28"; os.makedirs(O, exist_ok=True); os.makedirs(H0 + "/specs", exist_ok=True); sys.path.insert(0, "/tmp/tev/scripts")
from te_palette import house_kit
KS = {k["id"]: house_kit(k, "biggest_companies-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"biggest_companies"' in l][-13:]
def kit(i, **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], hi=k["main"], lo=k["second"], mid=k["rest"], alt=[k["second"], k["third"]], fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 6), kit=k["name"], notecol=k["main"], tsize=86)
    s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, hi="#D94437", lo="#3A6FC4", tsize=92) | kw
TK = "The top 10 brands are worth more than the other 90 combined"
SP = {
 "A": h(["Gloock", 400], H=1080, B=72, form="treemap", others=True, brand=True, layout="chart first", logo="full", bg="#FFFFFF", radius=4),
 "B": h(["PT Serif", 700], H=1200, B=78, form="hbars", text_align="centre", logo="text", bg="#FFFFFF", headbar="top_thin", lo="#1F2F63", title=["The world’s most valuable brands"], tsize=60),
 "C": h(["Libre Franklin", 700], H=940, B=44, form="inside", brand=True, logo="full", footer="divider", title=[]),
 "D": h(["PT Serif", 700], H=780, B=56, form="cols", logo="none", title=[], lo="#2E8F6C"),
 "E": h(["PT Serif", 700], H=900, B=56, form="lolli", brand=True, logo="none", title=[], bg="#FBF8F1"),
 "F": h(["Frank Ruhl Libre", 700], H=1350, B=70, form="lolli", logo="none", headbar="left_thick_44", brand=True, title=["Apple is still the world’s", "most valuable brand"], tsize=70, sub="Brand value in 2026, US dollars · Interbrand’s top 10"),
 "R": kit(0, H=1350, B=62, form="treemap", others=True, logo="full", footer="rule_above", title=["The top 10 brands outweigh", "the other 90"], headbar="top_thick", tsize=66, sub="Box size = brand value · Interbrand top 100, 2026"),
 "S": kit(1, H=900, B=60, form="cols", takeaway="Apple’s brand alone is worth more than Samsung, Nvidia, Instagram, Coca-Cola, Toyota and YouTube together", logo="text"),
 "T": kit(2, H=1080, B=62, form="treemap", takeaway="Box size = brand value", logo="none"),
 "U": kit(3, H=1080, B=62, form="strip", logo="full", footer="divider"),
 "V": kit(4, H=1200, B=64, form="blocks", logo="text", headbar="top_thin"),
 "W": kit(5, H=864, B=56, form="cols", logo="none", headbar="left_thin_34", title=["The world’s most", "valuable brands"], tsize=56),
 "X": kit(6, H=1000, B=56, form="hbars", takeaway=TK, logo="full", footer="logo_underline", tsize=70, val_size=28),
 "Y": kit(7, H=1080, B=64, form="lolli", logo="text", tsize=72),
 "Z": kit(8, H=1080, B=72, form="inside", layout="chart first", logo="none"),
 "J": kit(9, H=1350, B=66, form="hbars", logo="full", footer="rule_above", takeaway=TK),
 "K": kit(10, H=1350, B=66, form="treemap", others=True, logo="text", headbar="top_thick", takeaway=TK),
 "L": kit(11, H=1350, B=66, form="strip", logo="none"),
 "M": kit(12, H=1350, B=66, form="inside", logo="full", footer="logo_underline_bleed", takeaway=TK),
}
only = sys.argv[1:]
for n, s in SP.items():
    if only and n not in only: continue
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-700:]); continue
    z = 2 if n in "CDE" else 1; subprocess.run(["rsvg-convert", "-w", str(1080 * z), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-120:]
    print(n, s.get("kit", "house"), s["form"], "caps", c, "|", p)
