"""A-F, R-Z and J-M drafts. run.py [letters]"""
import json, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/out"; os.makedirs(O, exist_ok=True)
sys.path.insert(0, "/tmp/tev/scripts"); from te_palette import FAMILIES as FA
K = {k["id"]: k for k in map(json.loads, open(D + "/kits.jsonl"))}
def fam(h): return next(f for f in FA.values() if h in f)
def kit(i, film="light", **kw):
    k = K[i]; fl = fam(k["second"]); s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "game": k["main"], "game2": fam(k["main"])[0],
        "film": fl[0] if film == "light" else k["second"] if film == "main" else film, "fonts": k["fonts"], "radius": min(k.get("radius", 0), 6), "kit": k["name"]}
    s.update(kw); return s
f = lambda t, w=700, b="Libre Franklin": {"title": [t, w], "body": [b, 500], "num": [b, 700]}
ONE = ["GTA VI made more in a day than any film"]
def C3(n): return FA[n]
SP = {
 "A": dict(form="cols", W=1080, H=1080, B=70, layout="chart first", title=ONE, tsize=80, logo="none", fonts=f("PT Serif"), val_size=31),
 "B": dict(note=False, sub="First-day sales for games, whole cinema run for films. US dollars, not adjusted for inflation", form="cols", W=1080, H=864, B=68, title=ONE, tsize=80, bar="top_thin", logo="text", take_on=False, fonts=f("Liberation Serif"), game="#1F2F63", game2="#C3CFEC", film="#F5E3B5", val_size=31, name_size=21, sub_size=24),
 "C": dict(form="cols", W=1080, H=900, B=50, nohead=True, take_on=False, val_size=32, footer="divider", game="#D94437", game2="#EFA9A3", film="#B5CBE6", note_size=23),
 "D": dict(form="hbars", W=1080, H=760, B=50, nohead=True, take_on=False, logo="none", labels_above=False, lw=230, game="#3A6FC4", game2="#B5CBE6", film="#E8B83A", bg="#FBF9F0"),
 "E": dict(form="hbars", W=1080, H=1350, B=70, labels_above=True, fonts=f("Libre Caslon Text"), tsize=54, bar="top_thick", footer="logo_underline", game="#2E8F6C", game2="#B5D9CB", film="#1F2F63", bg="#FFFFFF"),
 "F": dict(form="ghost", W=1080, H=1080, B=60, fonts=f("Frank Ruhl Libre"), tsize=56, footer="logo_underline_bleed", game="#17458F", game2="#B5CBE6", film="#DD7F2E", sub="Worldwide sales in US dollars, not adjusted for inflation. Inside: share of GTA VI's first day", take_on=False, val_size=31, name_size=22),
 "R": kit("stat-sheet", "main", form="circles", W=1080, H=1080, B=60, footer="divider", tsize=52, take_on=False, sub="Worldwide sales in US dollars, not adjusted for inflation. Circle area = sales"),
 "S": kit("consultant-blue", form="table", W=1080, H=1200, B=64, logo="text", tsize=58, game2="#B5CBE6", film="#1F2F63"),
 "T": kit("slab-cream", form="units", W=1080, H=1350, B=62, logo="none", tsize=52, film_dot="#1F2F63", take_on=False, sub="Worldwide sales, not adjusted for inflation. One square = $10 million"),
 "U": kit("apricot-page", "main", form="behind", W=1080, H=1080, B=62, footer="rule_above", tsize=58, bar="top_thin", take_on=False),
 "V": kit("puce-teal", "main", note=False, sub="First-day sales for games, whole cinema run for films. US dollars, not adjusted for inflation", form="cols", W=1080, H=864, B=58, logo="text", tsize=52, take_on=False, note_size=22, name_size=21, val_size=31),
 "W": kit("vivid-brief", "main", form="squares", W=1080, H=1080, B=62, logo="none", tsize=50, bar="left_thin_34", take_on=False, sub="Worldwide sales in US dollars, not adjusted for inflation. Square area = sales"),
 "X": kit("mint-ledger", "main", form="hbars", W=1080, H=864, B=56, footer="logo_underline", tsize=80, title=ONE, take_on=False, lw=230),
 "Y": kit("sky-paper", form="nested", W=1080, H=1080, B=60, logo="text", tsize=52, take_on=False, shades=["#D94437", "#17458F", "#3A6FC4", "#B5CBE6", "#EFA9A3"], sub="Worldwide sales in US dollars, not adjusted for inflation. Square area = sales"),
 "Z": kit("lavender-note", form="ghost", W=1080, H=864, B=54, logo="none", tsize=56, film="#DD7F2E", take_on=False, sub="Worldwide sales, not adjusted for inflation. Inside: share of GTA VI's first day", val_size=31, name_size=21),
 "J": kit("quiet-broadsheet", "main", bar="top_thin", form="hbars", labels_above=True, W=1080, H=1350, B=66, footer="divider", tsize=58, gap=34),
 "K": kit("butter-ink", "main", form="cols", W=1080, H=1350, B=66, logo="text", tsize=56, bar="top_thick", val_size=31),
 "L": kit("red-rule", form="behind", W=1080, H=1350, B=66, logo="none", tsize=58, film="#3A6FC4"),
 "M": kit("marker-navy", "main", form="ghost", W=1080, H=1350, B=66, footer="logo_underline_bleed", tsize=58, bar="left_thick_34", val_size=31, sub="Worldwide sales, not adjusted for inflation. Inside: share of GTA VI's first day"),
}
for n, sp in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(sp, open(f"{D}/specs/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", D + "/draft.py", f"{D}/specs/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-500:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    for t in ("caps_check.py",): print(n, sp["form"], subprocess.run(["python3", "/tmp/tev/scripts/" + t, f"{O}/{n}.svg"], capture_output=True, text=True).returncode, subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-60:])
