import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); os.makedirs(H0 + "/specs", exist_ok=True); sys.path.insert(0, "/tmp/tev/scripts")
from te_palette import house_kit
KS = {k["id"]: house_kit(k, "where_tax_goes-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"where_tax_goes"' in l][-13:]
LT = {"#3A6FC4": "#B5CBE6", "#1F2F63": "#C3CFEC", "#0D1A45": "#C3CFEC", "#17458F": "#B5CBE6", "#D94437": "#EFA9A3", "#9F130E": "#EFA9A3", "#2E8F6C": "#B5D9CB", "#0B6348": "#B5D9CB", "#E8B83A": "#F5E3B5", "#B48A0E": "#F5E3B5", "#DD7F2E": "#EFC9AB", "#A65A0A": "#EFC9AB", "#9C4A8C": "#E8C3E0", "#6C2360": "#E8C3E0"}
RED = ("#D94437", "#9F130E", "#EFA9A3")
def kit(i, **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]; cs = [c for c in (k["main"], k["second"], k["third"]) if c not in RED]        # red is kept for the borrowing
    for c in ("#3A6FC4", "#1F2F63", "#E8B83A", "#9C4A8C"):
        if len(cs) < 3 and c not in cs and not (c == "#1F2F63" and "#0D1A45" in cs): cs.append(c)
    pal = [cs[0], LT.get(cs[0], "#B5CBE6"), cs[2], LT.get(cs[1], "#B5CBE6") if LT.get(cs[1]) != LT.get(cs[0]) else LT.get(cs[2], "#F5E3B5"), cs[1], "#A3978A"]
    GRP = {"#B5CBE6": "b", "#C3CFEC": "b", "#3A6FC4": "B", "#17458F": "B", "#1F2F63": "N", "#0D1A45": "N"}
    if GRP.get(pal[3], pal[3]) in (GRP.get(pal[1], pal[1]), GRP.get(pal[0], pal[0])) or pal[3] in (pal[1], pal[0]): pal[3] = next(c for c in ("#F5E3B5", "#E8C3E0", "#B5D9CB", "#EFC9AB", "#C3CFEC") if c not in pal)
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], pal=pal, fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 6), kit=k["name"], notecol=k["ink"], tsize=90)
    s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, tsize=96) | kw
T2 = ["For every $1 Australia’s government", "raised, it spent $1.04"]; B7 = "The extra 4¢ on every $1 was the deficit"
SUB = "Where the money went, in cents per A$1 raised, 2025-26"; SRC = "Source: Australian Government, Final Budget Outcome 2025-26"
DEEP = ["#1F2F63", "#3A6FC4", "#E8B83A", "#B5CBE6", "#0B6348", "#A3978A"]
SP = {
 # posted Facebook / Instagram picture = the saved main style (F3 of 18 Dec)
 "P0": h(["Liberation Serif", 700], H=1350, B=70, form="jelly", logo="full", headbar="top_thin", title=T2, tsize=70, pal=DEEP, takeaway=B7, bg="#FFFFFF", footer="logo_underline"),
 # A-F looks (house palette, approved headline fonts)
 "A": h(["Frank Ruhl Libre", 700], H=820, B=56, form="treemap", logo="none", title=[]),                                                   # -> light article card
 "B": h(["Libre Franklin", 700], H=900, B=44, form="sankey", logo="full", footer="divider", title=[]),                                         # -> dark headline band
 "C": h(["Gloock", 400], H=1080, B=72, form="hbars", layout="chart first", logo="text", bg="#FFFFFF", title=["Australia spent $1.04 for every $1 raised"]),
 "D": h(["PT Serif", 700], H=800, B=56, form="vcols", logo="none", title=[]),                                                                 # -> dark article card
 "E": h(["DM Serif Display", 400], H=864, B=60, form="waterfall", text_align="centre", logo="none", title=["How Australia’s $1 ran out"], tsize=72, headbar="top_thick"),
 "F": h(["Libre Caslon Text", 700], H=1200, B=78, form="receipt", logo="full", footer="rule_above", headbar="left_thin_34", title=["Australia’s bill for", "every $1 it raised"], tsize=60, bg="#FAF8F0"),
 # R-Z style experiments (kits 0-8)
 "R": kit(0, H=1080, B=60, form="receipt", logo="full", footer="rule_above", title=["Australia’s bill for", "every $1 it raised"], tsize=64, headbar="top_thick"),
 "S": kit(1, H=1080, B=56, form="waffle", logo="text", title=["Australia spent $1.04", "for every $1 raised"], tsize=60),
 "T": kit(2, H=1080, B=62, form="treemap", takeaway=B7, logo="none"),
 "U": kit(3, H=1080, B=56, form="sankey", logo="full", footer="divider", title=["Where Australia’s $1.04 went"], tsize=62),
 "V": kit(4, H=864, B=60, form="rowsfall", logo="text", headbar="top_thin", title=["How Australia’s $1 ran out"], tsize=60),
 "W": kit(5, H=1200, B=64, form="treemap", logo="none", title=["What Australia spent", "for every $1 it raised"], sub=SUB, source=SRC, tsize=66),
 "X": kit(6, H=864, B=54, form="vcols", logo="full", footer="logo_underline"),
 "Y": kit(7, H=1080, B=64, form="coins", logo="text", title=T2, tsize=58, headbar="left_thick_34", takeaway=B7),
 "Z": kit(8, H=1080, B=72, form="hbars", layout="chart first", logo="none"),
 # J-M remixes (kits 9-12), 4:5
 "J": kit(9, H=1350, B=66, form="sankey", ins=False, gp=16, val_size=30, rw=330, logo="full", footer="rule_above", title=T2, tsize=60, sub=SUB, source=SRC),
 "K": kit(10, H=1350, B=66, form="jelly", logo="text", headbar="top_thin", title=T2, tsize=58),
 "L": kit(11, H=1350, B=66, form="waterfall", logo="none", title=["How Australia’s $1 ran out"], tsize=84),
 "M": kit(12, H=1350, B=66, form="rowsfall", logo="full", footer="logo_underline_bleed", title=["How Australia’s $1", "ran out"], sub=SUB, source=SRC, tsize=62),
}
only = sys.argv[1:]
for n, s in SP.items():
    if only and n not in only: continue
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-500:]); continue
    z = 2 if n in "ABD" else 1; subprocess.run(["rsvg-convert", "-w", str(1080 * z), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-160:]
    print(n, s.get("kit", "house"), s["form"], "caps", c, "|", p)
