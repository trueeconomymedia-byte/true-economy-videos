import json, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True)
K = {k["name"]: k for k in (json.loads(l) for l in open(D + "/kits.jsonl") if l.startswith("{"))}
def kit(n, ci="main", cd="second", **kw):
    k = K[n]; return dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], ci=k.get(ci, ci), cd=k.get(cd, cd), fonts=k["fonts"], radius=0, kit=n) | kw
h = lambda t, w=700, **kw: dict(fonts={"title": [t, w], "body": ["DM Sans", 500], "num": ["DM Sans", 700]}, tsize=96) | kw
T2 = ["How credit card", "minimum payments work"]; TK = "The minimum shrinks as the debt does, so it takes 19 years to clear"; N19 = ["£1,000 on a card: 19 years to clear"]
SP = {
 "A": h("PT Serif", H=1080, B=74, form="bars", layout="chart first", logo="none", bg="#FFFFFF", bar_h=190),
 "B": h("Libre Caslon Text", H=864, B=68, form="area", logo="text", headbar="top_thin", bg="#FFFFFF", ci="#9F130E", cd="#17458F"),
 "C": h("Libre Franklin", H=560, B=50, form="coins", ncol=14, logo="full", footer="divider", title=[]),
 "D": h("PT Serif", H=720, B=50, form="area", logo="none", title=[], bg="#FBF9F0"),
 "E": h("Gloock", 400, H=1350, B=70, form="ribbons+bars", split=.52, headbar="left_thick_44", title=T2, tsize=70, logo="full", footer="rule_above", ci="#DD7F2E", cd="#1F2F63", takeaway=TK),
 "F": h("Frank Ruhl Libre", H=1080, B=66, form="paycols", logo="full", footer="logo_underline_bleed", text_align="centre", ci="#D94437", cd="#B5CBE6", takeaway=TK),
 "R": kit("Mint ledger", cd="third", H=1080, B=64, form="coins", ncol=7, cx=1, title=["Where your first £28 goes"], tsize=84, sub="Minimum payment on a £1,000 card debt at 21.48%, the UK average", logo="full", footer="rule_above"),
 "S": kit("Sky paper", H=1200, B=62, form="dots", nc=22, title=["Every circle is a", "monthly payment"], tsize=70, sub="Clearing a £1,000 card debt at 21.48%, the UK average rate", headbar="left_thin_34", logo="text"),
 "T": kit("Lavender note", ci="second", cd="main", H=864, B=60, form="area", title=N19, tsize=84, sub="What is still owed at 21.48%, the UK average rate, with no new spending", logo="none"),
 "U": kit("Quiet broadsheet", H=1080, B=66, form="table", logo="full", footer="divider", headbar="top_thick", tsize=84),
 "V": kit("Butter and ink", H=810, B=56, form="paycols", logo="text", tsize=84),
 "W": kit("Red rule", H=1200, B=66, form="cols", title=["Borrow £1,000, pay back", "£1,609 or £2,579"], tsize=66, logo="none"),
 "X": kit("Marker and navy", H=1200, B=64, form="steps", logo="full", footer="logo_underline", tsize=84),
 "Y": kit("Salmon ledger", H=1080, B=64, form="circles", title=["The interest can cost more", "than the debt"], tsize=64, sub="A £1,000 card debt at 21.48%, the UK average rate. Circle area = pounds", logo="text", headbar="top_thin"),
 "Z": kit("Open data", H=864, B=60, form="strip+bars", split=.36, logo="none", tsize=84, bar_h=80),
 "J": kit("Terracotta and pine", H=1350, B=66, form="ribbons+bars", split=.53, title=T2, tsize=74, logo="full", footer="rule_above", bar_h=96),
 "K": kit("Lab clean", H=1350, B=66, form="coins+dots", ncol=14, split=.36, nc=29, title=T2, tsize=70, headbar="top_thick", logo="text"),
 "L": kit("Teal and mustard", H=1350, B=66, form="strip+area", split=.31, title=T2, tsize=74, logo="none", takeaway=TK),
 "M": kit("Research report", H=1350, B=66, form="strip+cols", split=.27, title=T2, tsize=70, headbar="left_thick_34", logo="full", footer="logo_underline_bleed"),
}
for n, s in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    json.dump(s, open(f"{D}/specs/{n}.json", "w"), indent=1); r = subprocess.run(["python3", D + "/draft.py", f"{D}/specs/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-400:]); continue
    subprocess.run(["rsvg-convert", "-w", "2160" if n in "CD" else "1080", f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    q = lambda *a: subprocess.run(["python3", *a, f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "caps", q("/tmp/tev/scripts/caps_check.py").returncode, q("/tmp/tev/scripts/te_palette.py", "check").stdout.strip()[-110:])
