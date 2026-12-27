import json, subprocess, sys, os
H0 = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/work/d"; sys.path.insert(0, "/tmp/tev/scripts"); os.makedirs(O, exist_ok=True)
from te_palette import house_kit, FAMILIES
def light(c):
    for f in FAMILIES.values():
        v = list(f.values()) if isinstance(f, dict) else list(f)
        if c.upper() in [x.upper() for x in v]: return v[0]
    return c
KS = {k["id"]: house_kit(k, "mapfill-" + k["id"]) for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"] if k["status"] == "approved"}
ORDER = [json.loads(l)["kit"] for l in open("/tmp/tev/playbook/league/kit_log.jsonl") if '"mapfill"' in l and "2026-12-27" in l][:13]
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; B = [int(b[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, B))
T1 = ["Japan has more over-75s than children"]; T2 = ["Japan has more people", "over 75 than under 15"]; T3 = ["Japan by age, September 2026"]
def kit(i, **kw):
    k = KS[ORDER[i]]; b = k["fonts"]["body"]
    s = dict(bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], c1=k["main"], c2=light(k["main"]), c3=k["rest"], c4=k["third"] if k["third"] != k["main"] else k["second"],
             fonts={"title": k["fonts"]["title"], "body": [b[0], max(b[1], 400)], "num": k["fonts"]["num"]}, radius=min(k.get("radius", 0), 4), kit=k["name"]); s.update(kw); return s
def h(t, **kw): s = dict(fonts={"title": t, "body": ["DM Sans", 500], "num": ["DM Sans", 700]}, bg="#FAF7F0"); s.update(kw); return s
SP = {
 "A": h(["Gloock", 400], W=1080, H=1080, B=76, form="mapbar", layout="chart first", logo="full", title=T1, tsize=66),
 "B": h(["DM Serif Display", 400], W=1080, H=1200, B=76, form="mapbar", text_align="centre", logo="text", bg="#FFFFFF", title=T1, tsize=66, headbar="top_thin"),
 "C": h(["PT Serif", 700], W=1080, H=1000, B=56, form="mapdirect", logo="full", footer="divider", title=[]),
 "D": h(["PT Serif", 700], W=1080, H=900, B=50, form="mapbar", logo="none", title=[], big=40, sm=23),
 "E": h(["PT Serif", 700], W=1080, H=900, B=50, form="compare", logo="none", title=[], sub="People in Japan, September 2026"),
 "F": h(["Libre Caslon Text", 700], W=1080, H=1350, B=72, form="bars", logo="none", headbar="left_thick_34", title=T2, tsize=70, c1="#9F130E", c2="#E2988F", c3="#C3CFEC", c4="#B48A0E", bg="#FDFBF6"),
 "R": kit(0, W=1080, H=1350, B=64, form="people", logo="full", footer="rule_above", title=T2, tsize=66, headbar="top_thick"),
 "S": kit(1, W=1080, H=1080, B=66, form="table", logo="text", title=["Japan's 122.6 million people, by age"], tsize=56),
 "T": kit(2, W=1080, H=864, B=56, form="barcode", logo="none", title=T1, tsize=60, headbar="left_thin_34"),
 "U": kit(3, W=1080, H=864, B=58, form="cols", logo="full", footer="divider", title=T1, tsize=58),
 "V": kit(4, W=1080, H=1200, B=64, form="stack", logo="text", title=T2, tsize=64),
 "W": kit(5, W=1080, H=1080, B=62, form="dots10", logo="none", title=T1, tsize=56, headbar="top_thin"),
 "X": kit(6, W=1080, H=1080, B=66, form="bignum", logo="full", footer="logo_underline", title=T3, tsize=60),
 "Y": kit(7, W=1080, H=1200, B=66, form="compare", logo="text", title=T2, tsize=64, sub="People in Japan, September 2026"),
 "Z": kit(8, W=1080, H=1350, B=64, form="mapstrip", logo="none", title=T2, tsize=64),
 "J": kit(9, W=1080, H=1350, B=66, form="mapbar", logo="full", footer="rule_above", title=T2, tsize=66),
 "K": kit(10, W=1080, H=1350, B=66, form="mapdirect", logo="text", title=T2, tsize=66, headbar="left_thick_34"),
 "L": kit(11, W=1080, H=1350, B=66, form="mapstrip", logo="none", title=T1, tsize=60, headbar="top_thick"),
 "M": kit(12, W=1080, H=1350, B=66, form="stack", logo="full", footer="logo_underline_bleed", title=T2, tsize=64),
}
for n, s in SP.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    os.makedirs(H0 + "/specs", exist_ok=True); f = f"{H0}/specs/{n}.json"; json.dump(s, open(f, "w"), indent=1); r = subprocess.run(["python3", H0 + "/draft.py", f, f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "FAILED", r.stderr[-900:]); continue
    subprocess.run(["rsvg-convert", "-w", str(s["W"] * (2 if n in "CDE" else 1)), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True).returncode
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True).stdout.strip()[-160:]
    print(n, s.get("kit", "house"), s["form"], r.stdout.strip()[-80:], "caps", c, "|", p)
