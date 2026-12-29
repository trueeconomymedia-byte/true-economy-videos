"""Writes every A-F / R-Z / J-M spec for 29 Dec, builds and renders them. python3 specs.py [letters]"""
import json, subprocess, sys
K0 = {k["id"]: k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
sys.path.insert(0, "/tmp/tev/scripts"); from te_palette import house_kit
def kit(i, **o):
    k = house_kit(K0[i], i + "halffan"); f = k["fonts"]; c = dict(tv=k["main"], com=k["second"], match=k["third"])
    d = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], tfont=f["title"][0], tw=f["title"][1], body=f["body"][0], col=c, radius=k["radius"], accent=k["accent"], bar=None); d.update(o); return d
h = dict(tv="#3A6FC4", com="#9C4A8C", match="#E8B83A"); G = "Premier League clubs’ income"; SUB = "Share of the 20 clubs’ revenue, 2024/25 season"
YSUB = "Share of the 20 clubs’ revenue, two seasons"; MSUB = "£m, 2023/24 and 2024/25 seasons"
SP = {
 "A": dict(W=1080, H=900, B=76, layout="chartfirst", table=False, tfont="DM Serif Display", tw=400, bg="#FFFFFF", body="Libre Franklin", logo="full", lside="l", bar=None, hole=.5),
 "B0": dict(W=1080, H=820, B=56, bare=True, bar=None, form="donut", side=True, table=False, gap=20, gapb=24, foot="divider", logo="none", col={**h, "tv": "#17458F", "com": "#3A6FC4", "match": "#B5CBE6"}, body="DM Sans"),
 "C0": dict(W=1080, H=760, B=56, bare=True, bar=None, form="bar100", sub=YSUB, gap=20, gapb=4, logo="none", foot="x", col={**h, "tv": "#1F2F63", "com": "#2E8F6C", "match": "#E8B83A"}, body="Libre Franklin"),
 "D": dict(W=1080, H=1080, title=["TV money’s share fell", "as other income grew"], tsize=70, bar="left_thick_34", tfont="Frank Ruhl Libre", body="Libre Franklin", form="stack2", sub=YSUB, foot="rule_above", bg="#FFFFFF", gap=26, labr=300, lab=0, cw=.25),
 "E0": dict(W=1080, H=760, B=44, bare=True, bar=None, form="treemap", sub="", gap=0, gapb=10, logo="none", foot="x", col={**h, "tv": "#D94437", "com": "#1F2F63", "match": "#A3978A"}, body="Inter"),
 "F": dict(W=1080, H=864, tfont="PT Serif", bar="top_thick", form="bars", logo="none", foot="x", table=False, ton=True, sub="Revenue of the 20 clubs by source, 2024/25 season", col=dict(tv="#3A6FC4", com="#B5CBE6", match="#B5CBE6")),
 "R": kit("butter-ink", W=1080, H=1080, form="bubbles", title=["£6.8bn, and where it came from"], tsize=66, sub="Premier League clubs’ revenue, 2024/25 · circle area = money", foot="divider", logo="full", bar="top_thick"),
 "S": kit("red-rule", W=1080, H=1200, form="slope", title=["Commercial money is closing in on TV"], tsize=60, sub=MSUB, logo="text", foot="x", gap=30),
 "T": kit("marker-navy", W=1080, H=864, form="bar100", title=["TV’s share of the money is shrinking"], tsize=58, sub=YSUB, logo="none", foot="x", gap=20, gapb=0),
 "U": kit("salmon-ledger", W=1080, H=1080, form="treemap", title=[G], sub=SUB, bar="top_thin", logo="full", foot="logo_underline", gap=26),
 "V": kit("open-data", W=1080, H=900, form="donut", side=True, table=False, title=["Almost half the money comes from TV"], tsize=58, sub=SUB, logo="text", foot="x", hole=.55),
 "W": kit("terracotta-sage", W=1080, H=1200, form="stack2", title=["Where the clubs’ money", "comes from, then and now"], tsize=62, bar="left_thin_44", sub=YSUB, logo="none", foot="x", labr=300, cw=.25),
 "X": kit("lab-clean", W=1080, H=864, form="bars", title=["TV brings in almost half the money"], tsize=60, sub="Share of Premier League clubs’ revenue, 2024/25", logo="full", foot="rule_above", table=False),
 "Y": kit("teal-mustard", W=1080, H=1350, form="fan", table=True, title=[G], sub=SUB, logo="text", foot="x", updown=True, pct_only=40),
 "Z": kit("research-report", W=1080, H=1350, form="donut", table=True, th=330, hole=.56, title=["Where £6.8bn came from"], sub="Premier League clubs’ revenue, 2024/25 season", logo="full", foot="logo_underline_bleed"),
 "J": kit("civic-bright", form="fan", table=True, title=[G], sub=SUB, foot="divider", logo="full", pct_only=40, updown=True),
 "K": kit("stat-sheet", form="fan", table=True, title=["Almost half the money comes from TV"], tsize=64, sub=SUB, logo="text", foot="x", bar="top_thick", pct_only=44, hole=.5),
 "L": kit("consultant-blue", form="fan", table=True, title=[G], align="centre", sub=SUB, logo="none", foot="x", pct_only=40, updown=True, seams=False),
 "M": kit("slab-cream", form="donut", table=True, th=330, hole=.5, title=[G], bar="top_thin", sub=SUB, foot="logo_underline", logo="full"),
}
for q in (sys.argv[1:] or list(SP)):
    d = SP[q]; json.dump(d, open(f"specs/{q}.json", "w"), ensure_ascii=False, indent=0); p = f"/mnt/user-data/outputs/d/{q}"
    r = subprocess.run(["python3", "build.py", p + ".svg", f"specs/{q}.json"], capture_output=True, text=True)
    print(q, r.stdout.strip().splitlines()[-1][:60] if r.returncode == 0 else r.stderr[-500:])
    if r.returncode == 0:
        subprocess.run(["python3", "render.py", p + ".svg", p + ".png"], check=True)
        pc = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", p + ".svg"], capture_output=True, text=True).stdout.strip()
        cc = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", p + ".svg"], capture_output=True, text=True)
        print("   ", pc[-60:], "| caps", cc.returncode, cc.stdout.strip()[-80:])
