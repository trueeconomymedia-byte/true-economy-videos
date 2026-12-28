import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/m/d"; sys.path.insert(0, "/tmp/tev/scripts"); os.makedirs(O, exist_ok=True)
from te_palette import house_kit, FAMILIES
KS = {k["id"]: house_kit(k, "mirror-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"mirror"' in l and "2026-12-28" in l][:13]
def fam(c):
    for n, f in FAMILIES.items():
        v = list(f.values()) if isinstance(f, dict) else list(f)
        if c.upper() in [x.upper() for x in v]: return n
    return None
SUBC = "Goods bought from and sold to China, each month added to the running total, January 2025 to October 2026"
SUBM = "Goods bought from and sold to China in each month, January 2025 to October 2026"
def kit(i, **kw):
    k = KS[ORDER[i]]; cs = [k["main"], k["third"], k["second"]]
    buy = next((c for c in cs if fam(c) in ("red", "orange", "plum", "maroon")), k["main"])
    sell = next((c for c in [k["second"], k["third"], k["main"]] if c != buy and fam(c) != fam(buy)), k["second"])
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], cin=buy, cout=sell, tfont=k["fonts"]["title"][0], tw=k["fonts"]["title"][1],
             bfont=k["fonts"]["body"][0], numfont=k["fonts"]["num"][0], header=k.get("header", "plain"), accent=k["accent"], kit=k["name"]); s.update(kw); return s
def h(tf, tw=700, **kw): s = dict(tfont=tf, tw=tw, bfont="Libre Franklin", bg="#FAF7F0"); s.update(kw); return s
T1 = "US trade with China since 2025"; T2 = "America bought $556bn from China and sold it $202bn"; T3 = "$2.76 bought for every $1 sold"
SP = {
 "A": h("DM Serif Display", 400, size=[1080, 1080], layout="chart_first", logo_pos="tr", logo="full", tsize=54, sub="Goods bought from and sold to China, running totals, Jan 2025 to Oct 2026", subchars=80, note=False, toppad=70, margin=72),
 "B": h("PT Serif", size=[1080, 1000], notitle=True, sub="Goods bought from and sold to China, running totals, January 2025 to October 2026", note=False, form="overlay", logo="full"),
 "C": h("PT Serif", size=[1080, 820], notitle=True, sub=SUBC, note=False, form="mirror", logo="none", bg="#FAF7F0"),
 "D": h("Frank Ruhl Libre", size=[1080, 1350], form="overlay", title=T1, tsize=60, tchars=34, logo="text", bar="top_thin", bg="#FFFFFF", note=False, sub=SUBC),
 "E": h("Libre Caslon Text", size=[1080, 864], form="lines", title=T1, tsize=50, logo="none", bar="none", bg="#FDFBF6", sub=SUBC, subchars=90, cin="#9F130E", cout="#17458F", gapfill="#EFA9A3"),
 "F": h("PT Serif", size=[1080, 820], notitle=True, sub=SUBM, note=False, form="monthly", logo="none"),
 "R": kit(0, size=[1080, 1350], form="mirror", title=T2, tsize=58, bar="left_thick_34", logo="full", footer="rule_above", sub=SUBC),
 "S": kit(1, size=[1080, 1080], form="gap", title="The monthly US trade gap with China", tsize=48, logo="text", sub="Goods bought from China minus goods sold to China, each month, Jan 2025 to Oct 2026", subchars=80, cin_l=None),
 "T": kit(2, grid="#D9CFBF", size=[1080, 864], form="dual", title=T1, tsize=52, logo="none", bar="top_thick", sub=SUBM, subchars=90),
 "U": kit(3, ink="#1F2F63", size=[1080, 1080], form="hbars", title=T2, tsize=50, logo="full", footer="divider", sub=SUBC, subchars=80, lpad=40, rpad=40),
 "V": kit(4, size=[1080, 1200], form="lines", title=T3, tsize=60, logo="text", sub=SUBC, colnum=True),
 "W": kit(5, size=[1080, 864], form="monthly", title="US trade with China, month by month", tsize=50, logo="none", bar="top_thin", sub=SUBM, subchars=90),
 "X": kit(6, size=[1080, 1080], form="overlay", title=T3, tsize=56, logo="full", footer="logo_underline", sub=SUBC, subchars=80),
 "Y": kit(7, size=[1080, 1200], form="mirror", title=T1, tsize=58, logo="text", sub=SUBC, colnum=True, note=False, gaplab=True),
 "Z": kit(8, size=[1080, 1350], form="gap", title="The US-China gap each month", tsize=60, logo="none", sub="Goods bought from China minus goods sold to China, each month, January 2025 to October 2026"),
 "J": kit(9, size=[1080, 1350], form="mirror", title=T1, tsize=60, logo="full", footer="rule_above", sub=SUBC, colnum=True),
 "K": kit(10, ink="#0D1A45", size=[1080, 1350], form="overlay", title=T2, tsize=56, logo="text", bar="left_thick_34", sub=SUBC),
 "L": kit(11, size=[1080, 1350], form="lines", title=T1, tsize=60, logo="none", bar="top_thick", sub=SUBC),
 "M": kit(12, size=[1080, 1350], form="hbars", title=T3, tsize=58, logo="full", footer="logo_underline_bleed", sub=SUBC, lpad=40, rpad=40),
}
for n, s in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    s = {k: v for k, v in s.items() if v is not None}
    os.makedirs(H0 + "/specs", exist_ok=True); f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1)
    r = subprocess.run(["python3", H0 + "/draw.py", f, f"{O}/{n}.png"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-900:]); continue
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-120:]
    print(n, s.get("kit", "house"), s["form"] if "form" in s else "mirror", "caps", c, "|", p)
