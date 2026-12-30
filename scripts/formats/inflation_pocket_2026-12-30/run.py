import json, subprocess, sys, os
K = {k["id"]: k for k in map(json.loads, open("/tmp/work/kitsall.jsonl"))}
O = "/tmp/work/out"; D = "/tmp/work/specs"; os.makedirs(D, exist_ok=True); os.makedirs(O, exist_ok=True)
SHORT = ["£100 of 2000 shopping now costs £199"]
HALF_T = ["£100 today buys half", "what it bought in 2000"]
HALF_S = "Each square = £1 of shopping at 2000 prices · ONS CPI, Nov 2026 vs the 2000 average"
HALF_K = "£100 now buys what £50.31 bought in 2000"
MS_S = "Cost of the same shopping in milestone years, by the UK consumer price index"
def kit(id, keep="second", lost="main", **kw):
    k = K[id]; body = k["fonts"]["body"]
    s = {"bg": k["bg"], "ink": k["ink"], "muted": k["muted"], "grid": k["grid"], "c_lost": k[lost] if lost in k else lost, "c_keep": k[keep] if keep in k else keep,
         "fonts": {"title": k["fonts"]["title"], "body": [body[0], max(body[1], 400)], "num": k["fonts"]["num"]}, "tsize": min(k["title_size"], 60),
         "radius": k.get("radius", 0), "italic_sub": body[0] in ("Lora", "Newsreader", "Fraunces"), "kit": k["name"]}
    s.update(kw); return s
HB = ["Liberation Serif", 400]; HN = ["Liberation Serif", 700]
def house(tf, **kw):
    s = {"fonts": {"title": tf, "body": HB, "num": HN}}; s.update(kw); return s
SP = {
 # ---- A-F: house palette, approved headline fonts, built layout variations
 "A": house(["DM Serif Display", 400], W=1080, H=1080, B=72, layout="chart first", title=SHORT, form="cols", logo_top=True, bar=0.7),
 "B": house(["Gloock", 400], W=1080, H=864, B=70, title_mode="full", title=SHORT, form="line", logo="text", text_align="centre", take_pos="none", footer="divider"),
 "C0": house(["PT Serif", 700], W=1080, H=1000, B=44, show_title=False, form="step", take_pos="none", footer="logo_underline"),
 "D0": house(["PT Serif", 700], W=1080, H=860, B=44, show_title=False, form="milestones", logo="none", take_pos="none", sub=MS_S, bg="#FFFFFF"),
 "E0": house(["PT Serif", 700], W=1080, H=760, B=44, show_title=False, form="halves", logo="none", take_pos="none", sub=HALF_S),
 "F": house(["Libre Caslon Text", 700], W=1080, H=1350, B=66, form="cols", headbar="top_thick", logo="none", take_pos="title", tsize=58, bar=0.78, bg="#FDFCF7"),
 # ---- R-Z: one approved kit each (kit_pick order), Facebook shapes
 "R": kit("apricot-page", keep="second", lost="third", W=1080, H=1080, B=66, form="halves", title=HALF_T, sub=HALF_S, takeaway=HALF_K, logo="full", footer="rule_above", headbar="left_thick_44"),
 "S": kit("puce-teal", keep="second", lost="main", W=1080, H=864, B=60, form="line", title_mode="full", title=SHORT, logo="text", take_pos="none"),
 "T": kit("vivid-brief", keep="second", lost="main", W=1080, H=1080, B=64, form="step", logo="none", tsize=52, headbar="top_thin"),
 "U": kit("mint-ledger", keep="third", lost="main", W=1080, H=864, B=60, form="milestones", title_mode="full", title=SHORT, sub=MS_S, logo="full", footer="logo_underline", take_pos="none"),
 "V": kit("sky-paper", keep="second", lost="main", W=1080, H=810, B=56, form="cols", title_mode="full", title=SHORT, logo="none", take_pos="none", bar=0.8),
 "W": kit("lavender-note", keep="main", lost="second", W=1080, H=1200, B=68, form="halves", title=HALF_T, sub=HALF_S, takeaway=HALF_K, logo="text"),
 "X": kit("quiet-broadsheet", keep="second", lost="main", W=1080, H=1080, B=66, form="line", logo="full", footer="logo_underline_bleed", layout="chart first", title=SHORT, logo_top=True),
 "Y": kit("butter-ink", keep="second", lost="main", W=1080, H=1200, B=66, form="milestones", sub=MS_S, logo="none", headbar="left_thin_44"),
 "Z": kit("red-rule", keep="second", lost="main", W=1080, H=1350, B=64, form="cols", logo="full", footer="divider", tsize=56),
 # ---- J-M: remixes of today's post, 1080x1350
 "J": kit("marker-navy", keep="second", lost="main", W=1080, H=1350, B=66, form="line", logo="full", footer="rule_above", headbar="top_thick"),
 "K": kit("salmon-ledger", keep="second", lost="main", W=1080, H=1350, B=66, form="step", logo="text", take_pos="title"),
 "L": kit("open-data", keep="second", lost="main", W=1080, H=1350, B=66, form="milestones", sub=MS_S, logo="none"),
 "M": kit("terracotta-sage", keep="second", lost="main", W=1080, H=1350, B=70, form="cols", logo="full", footer="logo_underline", layout="chart first", title=SHORT, logo_top=True, bar=0.7),
}
only = sys.argv[1:]
for n, sp in SP.items():
    if only and n not in only: continue
    json.dump(sp, open(f"{D}/{n}.json", "w"), indent=1)
    r = subprocess.run(["python3", "/tmp/work/draft.py", f"{D}/{n}.json", f"{O}/{n}.svg"], capture_output=True, text=True)
    if r.returncode: print(n, "BUILD FAILED", r.stderr[-600:]); continue
    subprocess.run(["rsvg-convert", "-w", str(sp["W"]), f"{O}/{n}.svg", "-o", f"{O}/{n}.png"])
    c = subprocess.run(["python3", "/tmp/tev/scripts/caps_check.py", f"{O}/{n}.svg"], capture_output=True, text=True)
    p = subprocess.run(["python3", "/tmp/tev/scripts/te_palette.py", "check", f"{O}/{n}.svg"], capture_output=True, text=True)
    print(n, "ok caps", c.returncode, p.stdout.strip().splitlines()[-1][-60:] if p.stdout.strip() else p.stderr[-100:])
