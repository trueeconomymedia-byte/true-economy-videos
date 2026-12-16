import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/d"; sys.path.insert(0, "/tmp/tev/scripts")
from te_palette import house_kit
KS = {k["id"]: house_kit(k, "mapfill-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"mapfill"' in l and "2026-12-16" in l][:13]
T1 = ["The UK produces 58% of the food it eats"]; T2 = ["The UK produces 58%", "of the food it eats"]; T3 = ["Where the UK’s food comes from"]
def kit(i, c=("main", "second", "third"), **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]; s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], uk=k[c[0]], eu=k[c[1]], aas=k[c[2]], els=k["rest"], fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 4), kit=k["name"]); s.update(kw); return s
G = dict(uk="#2E8F6C", eu="#3A6FC4", aas="#E8B83A", els="#A3978A")
def h(t, **kw): s = dict(G, fonts={"title": t, "body": ["DM Sans", 500], "num": ["DM Sans", 700]}, bg="#FAF7F0"); s.update(kw); return s
SP = {
 "V2": h(["Frank Ruhl Libre", 700], W=1080, H=1350, B=66, form="mapbar8", logo="full", footer="divider", headbar="left_thick_44", tsize=88, sub_size=28, gap_top=56, gap_bot=62),
 "A": h(["Gloock", 400], W=1080, H=1080, B=76, form="mapbar", layout="chart first", logo="full", title=T1, tsize=90),
 "B": h(["DM Serif Display", 400], W=1080, H=1200, B=76, form="mapbar", text_align="centre", logo="text", bg="#FFFFFF", title=T1, tsize=90, headbar="top_thin"),
 "C": h(["Libre Franklin", 700], W=1080, H=900, B=44, form="bars", logo="full", footer="divider", title=[]),
 "D": h(["PT Serif", 700], W=1080, H=840, B=50, form="mapbar", logo="none", title=[], big=42, sm=24),
 "E": h(["Libre Caslon Text", 700], W=1080, H=1350, B=72, form="mapall", logo="none", headbar="left_thick_44", tsize=70, uk="#0B6348", eu="#1F2F63", aas="#DD7F2E", els="#A3978A", bg="#FDFBF6"),
 "F": h(["PT Serif", 700], W=1080, H=864, B=62, form="cols", logo="full", footer="logo_underline", title=T1, tsize=80, bg="#FFFFFF", headbar="top_thick"),
 "R": kit(0, W=1080, H=1200, B=68, form="bag", logo="full", footer="rule_above", title=T3, tsize=80, headbar="top_thick"),
 "S": kit(1, W=1080, H=1350, B=64, form="receipt", logo="text", title=["Where £100 of the UK’s", "food comes from"], tsize=66),
 "T": kit(2, W=1080, H=1080, B=66, form="abroad", logo="none", title=["Who supplies the 42% of food", "the UK does not produce"], tsize=58, sub="Share of all food eaten in the UK, 2025, by farm-gate value", headbar="left_thin_34"),
 "U": kit(3, W=1080, H=1080, B=66, form="bars", logo="full", footer="divider", title=T1, tsize=80),
 "V": kit(4, ink="#0D1A45", W=1080, H=864, B=56, form="waterfall", logo="text", title=T1, tsize=80),
 "W": kit(5, W=1080, H=864, B=58, form="cols", logo="none", title=T3, tsize=64, headbar="top_thin"),
 "X": kit(6, W=1080, H=1080, B=66, form="onenum", logo="full", footer="logo_underline", tsize=64, els="#D9CFBF"),
 "Y": kit(7, W=1080, H=1080, B=66, form="plates", logo="text", title=T3, tsize=70),
 "Z": kit(8, W=1080, H=810, B=56, form="barcode", logo="none", title=T3, tsize=66, sub="One stripe = 1% of the food eaten in the UK, 2025, by farm-gate value"),
 "J": kit(9, W=1080, H=1350, B=66, form="mapdirect", logo="full", footer="rule_above", tsize=70),
 "K": kit(10, ink="#1F2F63", W=1080, H=1350, B=66, form="mapzoom", logo="text", tsize=70, headbar="left_thick_34"),
 "L": kit(11, W=1080, H=1350, B=66, form="mapstrip", logo="none", title=T3, tsize=80, headbar="top_thick"),
 "M": kit(12, els="#A3978A", ink="#0D1A45", W=1080, H=1350, B=66, form="mapall", logo="full", footer="logo_underline_bleed", tsize=66),
}
for n, s in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-700:]); continue
    subprocess.run(["rsvg-convert", "-w", str(s["W"] * (2 if n in "CD" else 1)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-200:]
    print(n, s.get("kit", "house"), s["form"], s["uk"], s["eu"], s["aas"], s["els"], r.stdout.strip(), "caps", c, "|", p)
