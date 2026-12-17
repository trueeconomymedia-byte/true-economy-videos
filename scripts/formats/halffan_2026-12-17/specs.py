"""Writes every A-F / R-Z / J-M spec, builds and renders them. python3 specs.py [letters]"""
import json, subprocess, sys
K = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
sys.path.insert(0, "/tmp/tev/scripts"); from te_palette import house_kit
def kit(i, **o):
    k = house_kit(K[i], i + "halffan"); f = k["fonts"]; c = dict(cb=k["main"], bar=k["second"], jew=k["third"], etf=k["rest"], tech="#A3978A")
    d = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], tfont=f["title"][0], tw=f["title"][1], body=f["body"][0], col=c, radius=k["radius"], accent=k["accent"], bar=None); d.update(o); return d
h = dict(jew="#E8B83A", cb="#1F2F63", bar="#2E8F6C", etf="#B5CBE6", tech="#A3978A"); G = "Where the world’s gold goes"; SUB = "Share of gold demand, July to September 2026"; YSUB = "Share of gold demand, a year apart"
TSUB = "Tonnes of gold, July to September, 2025 and 2026"
SP = {
 "A": dict(W=1080, H=900, B=76, layout="chartfirst", table=False, tfont="DM Serif Display", tw=400, bg="#FFFFFF", body="Libre Franklin", logo="none", bar=None),
 "B": dict(W=1080, H=800, B=56, bare=True, bar=None, table=False, sub=SUB, gap=20, gapb=24, foot="divider", col={**h, "cb": "#D94437", "bar": "#3A6FC4", "etf": "#C3CFEC"}, tfont="Gloock"),
 "C": dict(W=1080, H=760, B=56, bare=True, bar=None, form="bar100", sub=YSUB, gap=20, gapb=4, logo="none", foot="x", col={**h, "cb": "#6C2360", "bar": "#3A6FC4"}),
 "D": dict(W=1080, H=1080, title=["Central banks now take", "a quarter of the world’s gold"], tsize=66, bar="left_thick_34", tfont="Frank Ruhl Libre", body="Libre Franklin", form="stack2", sub=YSUB, foot="rule_above", bg="#FFFFFF", gap=26, labr=270, lab=0, cw=.25, sorder=["cb","jew","bar","etf","tech"]),
 "E": dict(W=1080, H=1080, tfont="Libre Caslon Text", body="DM Sans", align="centre", form="donut", side=True, logo="text", foot="x", bar=None, hole=.5, col=dict(jew="#E8B83A", cb="#17458F", bar="#3A6FC4", etf="#B5CBE6", tech="#A3978A"), order=["cb","jew","bar","etf","tech"]),
 "F": dict(W=1080, H=864, tfont="PT Serif", bar="top_thick", form="bars", logo="none", foot="x", table=False, col=dict(jew="#B5CBE6", cb="#1F2F63", bar="#B5CBE6", etf="#B5CBE6", tech="#B5CBE6")),
 "R": kit("lab-clean", W=1080, H=1080, form="waffle", side=True, wc=[5,20], title=["Every bar is 1% of the gold"], tsize=78, sub="Where the world’s gold went, July to September 2026", foot="divider"),
 "S": kit("teal-mustard", W=1080, H=864, form="treemap", title=[G], bar="top_thick", logo="text", foot="x", gap=24, gapb=18),
 "T": kit("research-report", W=1080, H=1080, form="bubbles", title=[G], sub="Tonnes of gold by use, July to September 2026", logo="none", foot="x", rot=.25),
 "U": kit("civic-bright", W=1080, H=1080, form="fan", table=False, title=["Central banks take a quarter", "of the world’s gold"], tsize=68, bar="left_thin_44", order=["cb","jew","bar","etf","tech"], foot="logo_underline_bleed"),
 "V": kit("stat-sheet", W=1080, H=1200, form="donut", th=390, hole=.54, title=[G], logo="text", foot="x", order=["cb","jew","bar","etf","tech"]),
 "W": kit("consultant-blue", W=1080, H=810, form="bar100", title=["Central banks take more of the gold"], tsize=62, sub=YSUB, logo="none", foot="x", gap=20, gapb=0),
 "X": kit("salmon-ledger", W=1080, H=864, form="change", title=["Who bought more gold, and who bought less"], bar="top_thick", sub="Change in tonnes, July to September 2026 on a year earlier", upc="#17458F", dnc="#9F130E", foot="rule_above"),
 "Y": kit("slab-cream", W=1080, H=1200, form="slope", title=["Central banks are closing in on jewellery"], sub=TSUB, logo="text", foot="x"),
 "Z": kit("apricot-page", W=1080, H=1080, form="bars", ghost=True, title=["Central banks bought more gold"], sub="Tonnes, July to September 2026. Black line = a year earlier", logo="none", foot="x", tsize=74),
 "J": kit("puce-teal", form="fan", table=True, title=[G], foot="divider", order=["cb","jew","bar","etf","tech"]),
 "K": kit("vivid-brief", form="donut", th=400, hole=.52, title=["Where 1,225 tonnes of gold went"], sub="World gold demand, July to September 2026", logo="text", foot="x"),
 "L": kit("open-data", form="stack2", title=["Central banks’ share of gold is growing"], sub=YSUB, logo="none", foot="x", labr=270, cw=.25),
 "M": kit("mint-ledger", form="waffle", wc=[10,10], wf=.60, title=[G], bar="top_thin", sub="Each gold bar is 1% of demand, July to September 2026", foot="logo_underline"),
}
SP["Z"]["col"].update(cb="#D94437", jew="#3A6FC4")
SP["E"]["order"] = ["jew","cb","bar","etf","tech"]; SP["E"]["col"]["bar"] = "#2E8F6C"
for q in (sys.argv[1] if len(sys.argv) > 1 else "ABCDEFRSTUVWXYZJKLM"):
    d = SP[q]; json.dump(d, open(f"specs/{q}.json", "w"), ensure_ascii=False, indent=0); p = f"/mnt/user-data/outputs/d/{q}"
    r = subprocess.run(["python3", "build.py", p + ".svg", f"specs/{q}.json"], capture_output=True, text=True)
    print(q, r.stdout.strip().splitlines()[-1][:70] if r.returncode == 0 else r.stderr[-400:])
    if r.returncode == 0: subprocess.run(["python3", "render.py", p + ".svg", p + ".png"], check=True)
