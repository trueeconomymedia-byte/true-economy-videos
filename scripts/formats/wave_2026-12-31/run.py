import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); os.makedirs(H0 + "/specs", exist_ok=True)
KS = [json.loads(l) for l in open("/tmp/kits.txt")]
def kit(i, **kw):
    k = KS[i]; b = k["fonts"]["body"]; red = k["main"] if k["main"] in ("#D94437", "#9F130E") else None
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], hi=k["main"], second=k["second"], third=k["third"], rest=k["rest"], fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 4), kit=k["name"], notecol=k["ink"], tsize=90); s.update(kw); return s
h = lambda t, **kw: dict(fonts={"title": t, "body": ["Libre Franklin", 500], "num": ["Libre Franklin", 700]}, tsize=96, flagcol=True) | kw
SP = {
 "A": h(["Frank Ruhl Libre", 700], H=1200, B=80, form="ribbon", layout="chart first", logo="none", bg="#FFFFFF"),
 "B": h(["DM Serif Display", 400], H=864, B=66, form="ghostcols", text_align="centre", logo="text", headbar="top_thin", title=["China now makes over half the world’s steel"]),
 "C": h(["Libre Franklin", 700], H=860, B=40, form="ribbon", logo="none", title=[]),
 "D": h(["PT Serif", 700], H=800, B=56, form="balance", logo="none", title=[], sub="Crude steel made in 2025, million tonnes", hi="#D94437", five=["#B5CBE6", "#1F2F63", "#EFA9A3", "#3A6FC4", "#DD7F2E"]),
 "E": h(["PT Serif", 700], H=845, B=56, form="arrows", logo="none", title=[], up="#2E8F6C", down="#D94437"),
 "F": h(["Gloock", 400], H=1350, B=70, form="tornado", logo="full", footer="logo_underline", headbar="left_thick_44", title=["Which country makes", "the most steel?"], tsize=76, bg="#FFFFFF", flagcol=False, hi="#D94437", second="#3A6FC4", plain="#1F2F63", ghost="#C3CFEC", third="#9C4A8C"),
 "R": kit(0, H=1200, B=60, form="rank", logo="full", footer="rule_above", title=["China stays first, the UK drops to last"], headbar="top_thick", sub="Crude steel made a year, rank among these ten countries"),
 "S": kit(1, H=864, B=56, form="change", logo="text", title=["Who makes more steel, and who makes less"], sub="Change in crude steel made a year, 2000 to 2025, million tonnes", up="#17458F", down="#9F130E"),
 "T": kit(2, H=1080, B=62, form="balance", logo="none", title=["China out-makes the next five combined"], sub="Crude steel made in 2025, million tonnes"),
 "U": kit(3, H=1080, B=62, form="rank", logo="full", footer="divider", title=["China climbs past them all"], tsize=70, hi="#D94437", second="#3A6FC4", third="#0D1A45", sub="Crude steel made a year, ranked among these ten countries", headbar="top_thin"),
 "V": kit(4, H=1080, B=60, form="squares", logo="text", title=["How big each steel industry was, and is now"], sub="Area = steel made a year. Dashed outline: 2000. Solid: 2025"),
 "W": kit(5, H=810, B=54, form="donuts", logo="none", title=["China’s share of the world’s steel: 15% to 52%"], sub="Share of all crude steel made in the world"),
 "X": kit(6, H=864, B=54, form="ghostcols", logo="full", footer="logo_underline", title=["Steel making, then and now"], tsize=66),
 "Y": kit(7, H=1200, B=64, form="tornado", logo="text", title=["Ten steel makers,", "then and now"], tsize=66, headbar="left_thin_34", third="#17458F", ghost="#B5D9CB", plain="#2E8F6C"),
 "Z": kit(8, H=1080, B=64, form="lists", logo="none", title=["The steel league, 2000 and 2025"], tsize=74, sub="Crude steel made a year, million tonnes · rank among these ten", third="#17458F"),
 "J": kit(9, H=1350, B=66, form="arrows", logo="full", footer="rule_above", title=["Twenty-five years of", "making steel"], tsize=72, up="#2E8F6C", down="#DD7F2E", headbar="left_thin_34"),
 "K": kit(10, H=1350, B=62, form="panels", logo="text", title=["Ten steel-making countries, one scale"], plain="#0B6348"),
 "L": kit(11, H=1350, B=62, form="lists", logo="none", title=["Ten steel makers, ranked then and now"], sub="Crude steel made a year, million tonnes · rank among these ten", headbar="top_thick", third="#9C4A8C"),
 "M": kit(12, H=1350, B=60, form="squares", logo="full", footer="logo_underline_bleed", title=["China’s steel industry", "dwarfs the rest"], tsize=70, sub="Area = steel made a year. Dashed outline: 2000. Solid: 2025", third="#3A6FC4", second="#0D1A45"),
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
