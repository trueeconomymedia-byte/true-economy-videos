import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); os.makedirs(H0 + "/specs", exist_ok=True); sys.path.insert(0, "/tmp/tev/scripts")
from te_palette import house_kit
KS = {k["id"]: house_kit(k, "where_tax_goes-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"where_tax_goes"' in l][-13:]
LT = {"#3A6FC4": "#B5CBE6", "#1F2F63": "#C3CFEC", "#0D1A45": "#C3CFEC", "#17458F": "#B5CBE6", "#D94437": "#EFA9A3", "#9F130E": "#EFA9A3", "#2E8F6C": "#B5D9CB", "#0B6348": "#B5D9CB", "#E8B83A": "#F5E3B5", "#B48A0E": "#F5E3B5", "#DD7F2E": "#EFC9AB", "#A65A0A": "#EFC9AB", "#9C4A8C": "#E8C3E0", "#6C2360": "#E8C3E0"}
DK = {"#B5CBE6": "#3A6FC4"}; RED = ("#D94437", "#9F130E", "#EFA9A3")
def kit(i, **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]; cs = [c for c in (k["main"], k["second"], k["third"]) if c not in RED]        # red is kept for the borrowing
    for c in ("#3A6FC4", "#1F2F63", "#E8B83A", "#9C4A8C"):
        if len(cs) < 3 and c not in cs and not (c == "#1F2F63" and "#0D1A45" in cs): cs.append(c)
    pal = [cs[0], LT.get(cs[0], "#B5CBE6"), cs[2], LT.get(cs[1], "#B5CBE6") if LT.get(cs[1]) != LT.get(cs[0]) else LT.get(cs[2], "#F5E3B5"), cs[1], "#A3978A"]
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], pal=pal, fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 6), kit=k["name"], notecol=k["ink"], tsize=90)
    s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, tsize=96) | kw
T2 = ["For every £1 the UK raises,", "it plans to spend £1.08"]; B8 = "The extra 8p on every £1 is borrowed"; RND = "Source: HM Treasury, Budget 2026; OBR · pence rounded"
SP = {
 "A": h(["Gloock", 400], H=1080, B=72, form="sankey", layout="chart first", logo="full", bg="#FFFFFF"),
 "B": h(["DM Serif Display", 400], H=1200, B=78, form="hbars", text_align="centre", logo="text", headbar="top_thin", pal=["#17458F", "#3A6FC4", "#E8B83A", "#3A6FC4", "#17458F", "#A3978A"], takeaway=B8, bg="#FFFFFF"),
 "C": h(["Libre Franklin", 700], H=900, B=44, form="sankey", logo="full", footer="divider", title=[]),
 "D": h(["PT Serif", 700], H=800, B=56, form="vcols", logo="none", title=[]),
 "E": h(["PT Serif", 700], H=900, B=56, form="cols2", logo="none", title=[], source=RND, sub="Pence per £1 raised, 2027-28 forecast"),
 "F": h(["Liberation Serif", 700], H=1350, B=70, form="jelly", logo="none", headbar="left_thick_44", title=T2, tsize=70, pal=["#1F2F63", "#3A6FC4", "#E8B83A", "#B5CBE6", "#0B6348", "#A3978A"], takeaway=B8, bg="#FFFFFF"),
 "R": kit(0, H=1350, B=60, form="receipt", logo="full", footer="rule_above", title=["The UK’s bill for", "every £1 it raises"], tsize=64, headbar="top_thick"),
 "S": kit(1, H=864, B=56, form="waffle", logo="text"),
 "T": kit(2, H=1080, B=62, form="treemap", takeaway=B8, logo="none"),
 "U": kit(3, H=810, B=52, form="waterfall", logo="full", footer="divider", title=["How Britain’s £1 runs out"], tsize=72),
 "V": kit(4, H=864, B=60, form="strip", logo="text", headbar="top_thin"),
 "W": kit(5, H=1200, B=64, form="cols2", logo="none", title=["What the UK takes in", "and what it spends"], sub="Pence per £1 raised, 2027-28 forecast", source=RND, tsize=66),
 "X": kit(6, H=810, B=54, form="vcols", logo="full", footer="logo_underline"),
 "Y": kit(7, H=1080, B=64, form="coins", logo="text", title=T2, tsize=66, headbar="left_thick_34", takeaway=B8),
 "Z": kit(8, H=1080, B=72, form="hbars", all=True, layout="chart first", logo="none"),
 "J": kit(9, H=1350, B=66, form="sankey", ins=True, all=True, gp=12, vs=30, vs_=0, rw=250, logo="full", footer="rule_above", title=T2, tsize=66, sub="Pence per £1 raised, 2027-28 forecast", source=RND),
 "K": kit(10, H=1350, B=66, form="jelly", kids=True, logo="text", headbar="top_thin"),
 "L": kit(11, H=1350, B=66, form="rowsfall", logo="none", title=["How Britain’s £1 runs out"], tsize=84),
 "M": kit(12, H=1350, B=66, form="cols2", colw=.26, logo="full", footer="logo_underline_bleed", title=["Money in and money out:", "the UK’s £1 explained"], sub="Pence per £1 raised, 2027-28 forecast", source=RND, tsize=66),
}
only = sys.argv[1:]
for n, s in SP.items():
    if only and n not in only: continue
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-500:]); continue
    z = 2 if n in "CDE" else 1; subprocess.run(["rsvg-convert", "-w", str(1080 * z), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-160:]
    print(n, s.get("kit", "house"), s["form"], "caps", c, "|", p)
