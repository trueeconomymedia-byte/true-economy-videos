import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); os.makedirs(H0 + "/specs", exist_ok=True)
KS = [json.loads(l) for l in open("/tmp/kits.txt")]
def kit(i, **kw):
    k = KS[i]; b = k["fonts"]["body"]; red = k["main"] if k["main"] in ("#D94437", "#9F130E") else None
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], hi=k["main"], second=k["second"], third=k["third"], rest=k["rest"], fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 4), kit=k["name"], notecol=k["ink"], tsize=90); s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, tsize=96, flagcol=True) | kw
SP = {
 "A": h(["Gloock", 400], H=1200, B=80, form="ribbon", layout="chart first", logo="none", bg="#FFFFFF"),
 "B": h(["DM Serif Display", 400], H=864, B=66, form="ghostcols", text_align="centre", logo="text", headbar="top_thin", title=["China now builds the most vehicles by far"]),
 "C": h(["Libre Franklin", 700], H=1060, B=40, form="ribbon", logo="full", footer="divider", title=[]),
 "D": h(["PT Serif", 700], H=800, B=56, form="balance", logo="none", title=[], sub="Cars, vans, trucks and buses built in 2025, in millions", hi="#D94437", five=["#3A6FC4"]*0 or ["#B5CBE6", "#1F2F63", "#DD7F2E", "#EFA9A3", "#3A6FC4"]),
 "E": h(["PT Serif", 700], H=845, B=56, form="arrows", logo="none", title=[], up="#2E8F6C", down="#D94437"),
 "F": h(["Liberation Serif", 700], H=1350, B=70, form="tornado", logo="full", footer="rule_above", headbar="left_thick_44", title=["Which country makes", "the most vehicles?"], tsize=76, bg="#FFFFFF", flagcol=False, hi="#D94437", second="#3A6FC4", plain="#1F2F63", ghost="#C3CFEC", third="#9C4A8C"),
 "R": kit(0, H=1200, B=60, form="cars", logo="full", footer="rule_above", title=["China builds 34.5 million vehicles a year"], headbar="top_thick", third="#2E8F6C", plain="#17458F"),
 "S": kit(1, H=864, B=56, form="change", logo="text", title=["Who builds more vehicles, and who builds fewer"], sub="Change in vehicles built a year, 2000 to 2025, in millions", up="#17458F", down="#9F130E"),
 "T": kit(2, H=1080, B=62, form="balance", logo="none", title=["China out-builds the next five combined"], sub="Cars, vans, trucks and buses built in 2025, in millions"),
 "U": kit(3, H=1080, B=62, form="rank", logo="full", footer="divider", title=["China climbs past them all"], tsize=70, hi="#D94437", second="#3A6FC4", third="#0D1A45", sub="Vehicles built a year, in millions, ranked among these ten countries", headbar="top_thin"),
 "V": kit(4, H=1080, B=60, form="squares", logo="text", title=["How big each car industry was, and is now"], sub="Area = vehicles built a year, in millions. Dashed outline: 2000. Solid: 2025"),
 "W": kit(5, H=810, B=54, form="donuts", logo="none", title=["China’s share of the world’s vehicles: 4% to 36%"], sub="Share of all cars, vans, trucks and buses built in the world"),
 "X": kit(6, H=864, B=54, form="ghostcols", logo="full", footer="logo_underline", title=["Vehicle making, then and now"], tsize=66),
 "Y": kit(7, H=1200, B=64, form="tornado", logo="text", title=["Ten vehicle makers,", "then and now"], tsize=66, headbar="left_thick_34", third="#17458F", ghost="#B5D9CB", plain="#2E8F6C"),
 "Z": kit(8, H=1080, B=64, form="minute", logo="none", title=["China builds 66 vehicles a minute"], tsize=80, sub="Cars, vans, trucks and buses built per minute in 2025 (year’s total ÷ 525,600 minutes)", source="Source: OICA 2025, our sums · Germany is cars only", third="#17458F", second="#D9CFBF"),
 "J": kit(9, H=1350, B=66, form="arrows", logo="full", footer="rule_above", title=["Twenty-five years of", "making vehicles"], tsize=72, up="#2E8F6C", down="#DD7F2E", headbar="left_thin_34"),
 "K": kit(10, H=1350, B=62, form="panels", logo="text", title=["Ten car-making countries, one scale"], plain="#0B6348"),
 "L": kit(11, H=1350, B=62, form="lists", logo="none", title=["Ten vehicle makers, ranked then and now"], sub="Cars, vans, trucks and buses built a year, in millions · rank among these ten", headbar="top_thick", third="#9C4A8C"),
 "M": kit(12, H=1350, B=60, form="ribbon", inside=False, tint=.4, logo="full", footer="logo_underline_bleed", label=20, third="#3A6FC4", second="#0D1A45"),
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
