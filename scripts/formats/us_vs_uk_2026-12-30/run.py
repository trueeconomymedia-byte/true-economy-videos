import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d30"; sys.path.insert(0, "/tmp/tev/scripts")
from te_palette import house_kit, FAMILIES, oklab, dist
KS = {k["id"]: house_kit(k, "us_vs_uk-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"us_vs_uk"' in l][-13:]
fam_of = lambda h: min(FAMILIES, key=lambda f: min(dist(h, c) for c in FAMILIES[f]))
def light(h):
    f = FAMILIES[fam_of(h)]; return f[0] if isinstance(f, (list, tuple)) else f["light"]
def near(cols, target):
    return min(cols, key=lambda c: dist(c, target))
def kit(i, **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]; cols = [k["main"], k["second"], k["third"]]
    us = near(cols, "#3A6FC4"); uk = near([c for c in cols if c != us], "#D94437")
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], us=us, uk=uk, us_l=light(us), uk_l=light(uk),
             fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 6), kit=k["name"])
    for key, v in (("ink", "#111111"), ("muted", "#5A554B"), ("grid", "#D5CDBD")):
        if not __import__("te_palette").on_palette(s[key]) if hasattr(__import__("te_palette"), "on_palette") else False: s[key] = v
    s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}) | kw
T1 = ["US vs UK: who gets more for", "their health spending?"]
SP = {
 "A": h(["DM Serif Display", 400], H=1080, B=72, form="axis", layout="chart first", title=["More spending, shorter lives"], sub="US vs UK · health spending 2024 · life expectancy 2023", bh=100, val_size=40, tsize=60),
 "B": h(["PT Serif", 700], H=1200, B=78, form="axis", headbar="top_thick", title=["The US spends more, Britons live longer"], tsize=60, logo="text", text_align="centre", bg="#FFFFFF", us="#1F2F63", us_l="#C3CFEC", bh=110),
 "C": h(["Libre Franklin", 700], H=1000, B=44, form="paired", title=[], band="dark", btitle="The US spends more on health, but Britons live longer"),
 "D": h(["Gloock", 400], H=840, B=56, form="dots", title=[], article="light", btitle="More spending has not bought Americans longer lives"),
 "E": h(["Frank Ruhl Libre", 700], H=900, B=56, form="big", title=[], article="dark", btitle="Americans spend more on health and live shorter lives", logo="none", us="#17458F"),
 "F": h(["Libre Caslon Text", 700], H=1350, B=70, form="scatter", headbar="left_thick_34", title=["Spending more on health,", "living shorter lives"], tsize=64, logo="none", takeaway=None),
 "R": kit(0, H=1350, B=62, form="scatter", title=["The US is the outlier"], headbar="top_thin", tsize=66, sub="Health spending vs life expectancy · US, UK and the OECD average", logo="full", footer="rule_above"),
 "S": kit(1, H=1080, B=60, form="big", title=["US vs UK health"], tsize=64, logo="text"),
 "T": kit(2, H=864, B=56, form="paired", title=["Spend more, live less?"], tsize=56, logo="none", takeaway=None),
 "U": kit(3, H=1080, B=60, form="dots", title=["Two numbers, one gap"], tsize=60, logo="full", footer="divider", takeaway=None),
 "V": kit(4, H=1200, B=64, form="axis", title=["The US spends more on health,", "but Britons live longer"], headbar="left_thick_44", tsize=56, logo="text", bh=110),
 "W": kit(5, H=1080, B=64, form="axis", layout="chart first", title=["Spending vs living"], tsize=58, logo="none", bh=96, val_size=40),
 "X": kit(6, H=1350, B=60, form="paired", title=["America pays more and gets less"], tsize=58, logo="full", footer="logo_underline"),
 "Y": kit(7, H=1080, B=64, form="scatter", title=["More money, fewer years"], tsize=58, logo="text", takeaway=None),
 "Z": kit(8, H=1200, B=64, form="big", title=["The health gap"], headbar="top_thick", tsize=66, logo="none"),
 "J": kit(9, H=1350, B=66, form="axis", logo="full", footer="rule_above", headbar="top_thin"),
 "K": kit(10, H=1350, B=66, form="paired", logo="text", headbar="left_thin_34"),
 "L": kit(11, H=1350, B=66, form="dots", logo="none"),
 "M": kit(12, H=1350, B=66, form="big", logo="full", footer="logo_underline_bleed"),
}
only = sys.argv[1:]
for n, s in SP.items():
    if only and n not in only: continue
    s = {k: v for k, v in s.items() if v is not None or k == "takeaway"}
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1)
    r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-700:]); continue
    subprocess.run(["rsvg-convert", "-w", "1080", f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    if s.get("band"):
        subprocess.run(["python3", "/tmp/tev/scripts/header_band.py", f"{O}/{n}.png", f"{O}/{n}.png", "--title", s["btitle"], "--theme", s["band"], "--pos", "top", "--corners", "round"], capture_output=True)
    if s.get("article"):
        r2 = subprocess.run(["python3", "/tmp/tev/scripts/article_card.py", f"{O}/{n}.png", f"{O}/{n}.png", "--kicker", "US vs UK health", "--title", s["btitle"], "--stand", "The US spends 17.2% of its economy on health, the UK 11.1%; people in the UK live 2.6 years longer.", "--theme", s["article"], "--pos", "bottom" if s["article"] == "dark" else "top"], capture_output=True, text=True)
        if r2.returncode: print(n, "article fail", r2.stderr[-300:])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-90:]
    print(n, s.get("kit", "house"), s["form"], "caps", c, "|", p)
