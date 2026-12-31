import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); os.makedirs(H0 + "/specs", exist_ok=True)
KS = [json.loads(l) for l in open("/tmp/kits.txt")]
def kit(i, **kw):
    k = KS[i]; b = k["fonts"]["body"]; red = k["main"] if k["main"] in ("#D94437", "#9F130E") else None
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], hi=k["main"], second=k["second"], third=k["third"], rest=k["rest"], fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 4), kit=k["name"], notecol=k["ink"], tsize=90); s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, tsize=96, flagcol=True) | kw
SP = {
 "A": h(["Gloock", 400], H=1200, B=72, form="ribbon", text_align="centre", logo="full", footer="divider", headbar="top_thin", title=["Who spends the most on their military?"], tsize=64, bg="#FFFFFF"),
 "B": h(["Frank Ruhl Libre", 700], H=1200, B=80, form="ribbon", layout="chart first", logo="none", title=["Military spending, 2000 vs 2025"]),
 "C": h(["Libre Franklin", 700], H=860, B=40, form="ribbon", logo="none", title=[]),
 "D": h(["PT Serif", 700], H=800, B=56, form="balance", logo="none", title=[], sub="Military spending in 2025, billion US dollars at 2024 prices", hi="#3A6FC4", five=["#2E8F6C", "#9C4A8C", "#DD7F2E", "#1F2F63", "#C3CFEC", "#D94437"]),
 "E": h(["PT Serif", 700], H=845, B=56, form="change", logo="none", title=[], up="#2E8F6C", down="#D94437"),
 "F": h(["DM Serif Display", 400], H=1350, B=70, form="rank", logo="full", footer="rule_above", headbar="left_thick_44", title=["Who spends the most", "on their military?"], tsize=76, bg="#FFFFFF", flagcol=False, hi="#D94437", second="#3A6FC4", third="#9C4A8C", sub="Military spending a year, rank among today's 10 biggest spenders"),
 "R": kit(0, H=1200, B=60, form="rank", logo="full", footer="rule_above", title=["China climbs to second, the UK drops to sixth"], headbar="top_thick", sub="Military spending a year at 2024 prices, rank among these ten countries"),
 "S": kit(1, H=864, B=56, form="change", logo="text", title=["Every one of the ten now spends more than in 2000"], tsize=58, sub="Change in military spending a year, 2000 to 2025, billion US dollars at 2024 prices", up="#17458F", down="#9F130E"),
 "T": kit(2, H=1080, B=62, form="balance", logo="none", title=["The US outspends the next six combined"], sub="Military spending in 2025, billion US dollars at 2024 prices", hi="#3A6FC4", five=["#2E8F6C", "#9C4A8C", "#DD7F2E", "#1F2F63", "#C3CFEC", "#D94437"]),
 "U": kit(3, H=1080, B=62, form="lists", logo="full", footer="divider", title=["The military spending league, 2000 and 2025"], tsize=60, sub="Billion US dollars a year at 2024 prices · rank among these ten", headbar="top_thin"),
 "V": kit(4, H=1080, B=60, form="squares", logo="text", title=["How big each military budget was, and is now"], sub="Area = spending a year at 2024 prices. Dashed outline: 2000. Solid: 2025"),
 "W": kit(5, H=810, B=54, form="donuts", logo="none", title=["The US still spends a third of the world's total"], sub="Share of all military spending in the world, at 2024 prices"),
 "X": kit(6, H=864, B=54, form="ghostcols", logo="full", footer="logo_underline", title=["Military budgets, then and now"], tsize=66),
 "Y": kit(7, H=1200, B=64, form="tornado", logo="text", title=["Ten military budgets,", "then and now"], tsize=66, headbar="left_thin_34"),
 "Z": kit(8, H=1080, B=64, form="panels", logo="none", title=["Ten countries' military spending, one scale"], tsize=60),
 "J": kit(9, H=1350, B=66, form="arrows", logo="full", footer="rule_above", title=["Twenty-five years of", "military spending"], tsize=72, up="#2E8F6C", down="#DD7F2E", headbar="left_thin_44"),
 "K": kit(10, H=1350, B=62, form="ribbon", logo="text", title=["Who spends the most", "on their military?"], tsize=72, flagcol=True),
 "L": kit(11, H=1350, B=62, form="lists", logo="none", title=["Ten military spenders, ranked then and now"], sub="Billion US dollars a year at 2024 prices · rank among these ten", headbar="top_thick"),
 "M": kit(12, H=1350, B=60, form="tornado", logo="full", footer="logo_underline_bleed", title=["China's military budget", "is 8 times bigger"], tsize=70, sub="Military spending a year, billion US dollars at 2024 prices, 2000 vs 2025"),
}
only = sys.argv[1:]
for n, s in SP.items():
    if only and n not in only: continue
    f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", str(1080 * (2 if n in "CDE" else 1)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-150:]
    print(n, s["form"], "caps", c, "|", p)
