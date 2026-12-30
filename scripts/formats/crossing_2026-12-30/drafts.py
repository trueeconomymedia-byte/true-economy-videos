#!/usr/bin/env python3
"""A-F looks, R-Z style experiments and J-M remixes for the 30 Dec mobile subscriptions vs people post -> /tmp/w/d/<letter>.png"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); S = os.path.join(H, "..", "..")
K = {k["id"]: k for k in map(json.loads, filter(None, open(H + "/kits.jsonl").read().splitlines()))}
T2 = ["The world has more mobile", "subscriptions than people"]; T1 = ["More mobile subscriptions than people"]
SUB = "Mobile phone subscriptions, landlines and people, world, 2005-2025"
def fonts(t, w=700): return {"title": [t, w], "body": ["Lora", 500], "num": ["Lora", 700]}
X = {}
# A-F: Facebook looks of the house style (layout variations 1-5 + rebuilds), house palette
X["A"] = dict(W=1080, H=870, B=40, show_title=False, bg="#FFFFFF", footer="logo_underline", logo="none")
X["B"] = dict(W=1080, H=860, B=40, show_title=False, logo="none", form="per100", sub="Subscriptions per 100 people, world, 2005-2025")
X["C"] = dict(W=1080, H=860, B=40, show_title=False, form="lines", footer="divider")
X["D"] = dict(W=1080, H=1080, B=72, title=T1, one_line=True, layout="chart first", align="centre", footer="logo_underline", bg="#FFFFFF", fonts=fonts("DM Serif Display", 400))
X["E"] = dict(W=1080, H=1200, B=56, title=T2, tsize=60, bar="left_thick_34", form="combo", logo="text", fonts=fonts("Gloock", 400))
X["F"] = dict(W=1080, H=1200, B=60, title=["Phones now outnumber people"], one_line=True, bar="top_thick", form="gap", sub="Mobile subscriptions minus people, world, 2005-2025", fonts=fonts("Frank Ruhl Libre"), take="In 2025 there were 1.1bn more subscriptions than people.")
def kit(L, i, cm, cp, cf, W, Hh, **q):
    k = K[i]; fo = k["fonts"]; X[L] = dict(W=W, H=Hh, B=60, bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], cm=cm, cp=cp, cf=cf, fonts={"title": fo["title"], "body": fo["body"], "num": fo["num"]}, italic=False, tsize=k["title_size"], **q)
    h = k["header"]
    if h in ("redrule", "goldrule"): X[L]["rule"] = "#D94437" if h == "redrule" else "#E8B83A"
    if h == "shortbar": X[L]["bar"] = "top_thick"
sq, p54, p910, p43, p45 = (1080, 1080), (1080, 864), (1080, 1200), (1080, 810), (1080, 1350)
TP = "#A3978A"
kit("R", "quiet-broadsheet", "#D94437", "#3A6FC4", TP, *p54, form="ratio", title=["1.13 mobile subscriptions per person"], one_line=True, sub="Mobile subscriptions for every person on Earth, 2005-2025", footer="logo_underline")
kit("S", "butter-ink", "#D94437", "#0D1A45", TP, *sq, form="circles", title=["2005 vs 2025"], one_line=True, sub="Mobile subscriptions, people and landlines, world; circle area shows the number", logo="text")
kit("T", "red-rule", "#3A6FC4", "#D94437", TP, *p910, form="dumbbell", title=["How mobiles caught up", "with the world's population"], sub="Mobile subscriptions and people, world, every other year", footer="divider", bar="left_thin_34")
kit("U", "marker-navy", "#1F2F63", "#3A6FC4", TP, *p43, form="gap", title=["From 4.4bn short to 1.1bn ahead"], one_line=True, sub="Mobile subscriptions minus people, world, 2005-2025", logo="none")
kit("V", "salmon-ledger", "#9F130E", "#17458F", TP, *sq, form="per100", title=["Per 100 people: mobiles vs landlines"], one_line=True, sub="Subscriptions for every 100 people, world, 2005-2025", footer="rule_above")
kit("W", "open-data", "#9F130E", "#3A6FC4", "#2E8F6C", *p910, form="rows", title=["For every 100 people,", "how many subscriptions?"], sub="World, one square = one subscription", logo="text")
kit("X", "terracotta-sage", "#D94437", "#0B6348", "#DD7F2E", *p54, form="cols", title=["Five snapshots, 2005-2025"], one_line=True, sub="Mobile subscriptions, people and landlines, world, billions", logo="none")
kit("Y", "lab-clean", "#D94437", "#3A6FC4", "#2E8F6C", *p45, form="multiples", title=["Up, steady, down"], one_line=True, sub="Mobile subscriptions, people and landlines, world, 2005-2025", footer="logo_underline_bleed")
kit("Z", "teal-mustard", "#DD7F2E", "#1F2F63", "#E8B83A", *p43, form="step", title=["Mobiles passed people in 2017"], one_line=True, sub=SUB, logo="text")
kit("J", "research-report", "#3A6FC4", "#6C2360", "#B48A0E", *p45, form="hero", title=T2, sub=SUB, footer="divider")
kit("K", "civic-bright", "#3A6FC4", "#0D1A45", "#E8B83A", *p45, form="combo", title=T2, sub=SUB, logo="text")
kit("L", "stat-sheet", "#D94437", "#3A6FC4", "#2E8F6C", *p45, form="per100", title=["Mobiles per 100 people", "passed 100 in 2017"], sub="Subscriptions for every 100 people, world, 2005-2025", footer="rule_above", bar="left_thick_44")
kit("M", "consultant-blue", "#3A6FC4", "#0D1A45", "#2E8F6C", *p45, form="lines", title=["Mobiles up, landlines down,", "people in between"], sub=SUB, logo="none", bar="top_thin")
X["S"].update(ink="#0D1A45", muted="#5A554B"); X["W"].update(ink="#1F2F63"); X["M"].update(ink="#0D1A45")
only = sys.argv[1:] or list(X)
run = lambda *c: subprocess.run(c, capture_output=True, text=True)
for L in only:
    json.dump(X[L], open(f"{H}/specs/{L}.json", "w"), indent=1); v = f"{O}/{L}.svg"; r = run("python3", H + "/build.py", f"{H}/specs/{L}.json", v); print(L, r.stdout.strip(), r.stderr[-400:])
    print("  ", run("python3", S + "/te_palette.py", "check", v).stdout.strip()[-300:], run("python3", S + "/caps_check.py", v).stdout.strip()); raw = f"{O}/{L}{'-raw' if L in 'ABC' else ''}.png"; run("rsvg-convert", "-w", "2160" if L in "ABC" else "1080", v, "-o", raw)
    art = dict(A=("light", "top"), B=("dark", "bottom"))
    if L in art: print(run("python3", S + "/article_card.py", raw, f"{O}/{L}.png", "--theme", art[L][0], "--pos", art[L][1], "--kicker", "Mobile phones", "--title", "More phones than people", "--stand", "The world had 9.3 billion mobile subscriptions in 2025 for 8.2 billion people. Subscriptions passed the population in 2017, while landlines peaked in 2006.").stdout)
    if L == "C": print(run("python3", S + "/header_band.py", raw, f"{O}/C.png", "--title", " ".join(T2), "--theme", "light", "--pos", "bottom", "--corners", "square").stdout)
