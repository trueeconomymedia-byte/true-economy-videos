#!/usr/bin/env python3
"""A-F looks, R-Z style experiments and J-M remixes for the 19 Dec births vs deaths post -> /tmp/w/d/<letter>.png"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); O = "/tmp/w/d"; os.makedirs(O, exist_ok=True); S = os.path.join(H, "..", "..")
K = {k["id"]: k for k in map(json.loads, filter(None, open(H + "/kits.jsonl").read().splitlines()))}
T2 = ["The UK had 650,000 births", "and 650,000 deaths in 2025"]; T1 = ["UK births and deaths are now level"]; LF = {"title": ["PT Serif", 700], "body": ["Lora", 500], "num": ["Lora", 700]}
def fonts(t, w=700): return {"title": [t, w], "body": ["Lora", 500], "num": ["Lora", 700]}
X = {}
X["A"] = dict(W=1080, H=900, B=40, show_title=False, bg="#FFFFFF", footer="logo_underline", logo="none")
X["B"] = dict(W=1080, H=860, B=40, show_title=False, logo="none", form="gap", sub="Live births and deaths each year, UK, 1950-2025")
X["C"] = dict(W=1080, H=860, B=40, show_title=False, form="lines", footer="rule_above")
X["D"] = dict(W=1080, H=1080, B=72, title=T1, one_line=True, layout="chart first", align="centre", footer="logo_underline", bg="#FFFFFF", fonts=fonts("DM Serif Display", 400))
X["E"] = dict(W=1080, H=864, B=56, title=T2, tsize=60, bar="left_thick_34", form="gap", logo="none", fonts=fonts("Liberation Serif"))
X["F"] = dict(W=1080, H=1080, B=60, title=["The UK's baby surplus has vanished"], one_line=True, bar="top_thick", form="net", logo="text", sub="Births minus deaths each year, UK, 1950-2025", fonts=fonts("Gloock", 400), take="In 2025 births and deaths were within 1,000 of each other.")
def kit(L, i, cb, cd, W, Hh, **q):
    k = K[i]; fo = k["fonts"]; X[L] = dict(W=W, H=Hh, B=60, bg=k["bg"], ink=k["ink"], muted=k["muted"], grid=k["grid"], cb=cb, cd=cd, fonts={"title": fo["title"], "body": fo["body"], "num": fo["num"]}, italic=False, tsize=k["title_size"], **q)
    h = k["header"]
    if h in ("redrule", "goldrule"): X[L]["rule"] = "#D94437" if h == "redrule" else "#E8B83A"
    if h == "shortbar": X[L]["bar"] = "top_thick"
sq, p54, p910, p43, p45 = (1080, 1080), (1080, 864), (1080, 1200), (1080, 810), (1080, 1350)
kit("R", "red-rule", "#3A6FC4", "#D94437", *p54, form="ratio", title=["100 births for every 100 deaths"], one_line=True, sub="UK births for every 100 deaths, 1950-2025", footer="logo_underline")
kit("S", "marker-navy", "#1F2F63", "#D94437", *sq, form="mirror", title=["Deaths have caught up with births"], one_line=True, sub="Live births (up) and deaths (down) each year, UK, 1950-2025", logo="text")
kit("T", "lab-clean", "#3A6FC4", "#D94437", *p910, form="dumbbell", title=["How the gap between UK", "births and deaths closed"], sub="Live births and deaths in ten selected years, UK", footer="divider", bar="left_thin_34")
kit("U", "teal-mustard", "#1F2F63", "#DD7F2E", *p43, form="net", title=["Britain's baby surplus has gone"], one_line=True, sub="Births minus deaths each year, UK, 1950-2025", logo="none")
kit("V", "research-report", "#3A6FC4", "#6C2360", *sq, form="scatter", title=["The UK's path from baby boom to level"], one_line=True, sub="Each dot is one year in the UK, 1950-2025. On the dotted line, births equal deaths", footer="rule_above")
kit("W", "civic-bright", "#3A6FC4", "#0D1A45", *p910, form="rows", title=["For every 100 deaths,", "how many births?"], sub="UK, calendar years. One square = one birth or one death", logo="text")
kit("X", "stat-sheet", "#3A6FC4", "#D94437", *p43, form="stripes", title=["The fading baby surplus"], one_line=True, sub="One stripe a year, UK, 1950-2025: births minus deaths", logo="none")
kit("Y", "consultant-blue", "#3A6FC4", "#0D1A45", *p54, form="decades", title=["Births used to beat deaths by 250,000 a year"], one_line=True, sub="Births minus deaths, UK, average per year in each decade", footer="logo_underline_bleed")
kit("Z", "salmon-ledger", "#17458F", "#9F130E", *p43, form="circles", title=["A million births, then 650,000"], one_line=True, sub="UK births and deaths; circle area shows the number", logo="text")
kit("J", "slab-cream", "#1F2F63", "#D94437", *p45, form="hero", title=["UK births and deaths", "are now level"], sub="Live births and deaths each year, UK, 1950-2025", footer="divider")
kit("K", "apricot-page", "#3A6FC4", "#0D1A45", *p45, form="combo", title=T2, sub="Live births and deaths each year, UK, 1950-2025", logo="text")
kit("L", "puce-teal", "#2E8F6C", "#9C4A8C", *p45, form="range", title=T2, sub="Live births and deaths each year, UK, 1950-2025", footer="rule_above", bar="left_thick_44")
kit("M", "vivid-brief", "#DD7F2E", "#3A6FC4", *p45, form="multiples", title=["Births fell. Deaths rose.", "Now they match."], sub="Live births and deaths each year, UK, 1950-2025", logo="none", bar="top_thin")
only = sys.argv[1:] or list(X)
run = lambda *c: subprocess.run(c, capture_output=True, text=True)
for L in only:
    json.dump(X[L], open(f"{H}/specs/{L}.json", "w"), indent=1); v = f"{O}/{L}.svg"; r = run("python3", H + "/build.py", f"{H}/specs/{L}.json", v); print(L, r.stdout.strip(), r.stderr[-400:])
    print("  ", run("python3", S + "/te_palette.py", "check", v).stdout.strip()[-300:], run("python3", S + "/caps_check.py", v).stdout.strip()); raw = f"{O}/{L}{'-raw' if L in 'ABC' else ''}.png"; run("rsvg-convert", "-w", "2160" if L in "ABC" else "1080", v, "-o", raw)
    art = dict(A=("light", "top"), B=("dark", "bottom"))
    if L in art: print(run("python3", S + "/article_card.py", raw, f"{O}/{L}.png", "--theme", art[L][0], "--pos", art[L][1], "--kicker", "UK population", "--title", "As many deaths as births", "--stand", "The UK had about 650,000 of each in 2025. At the height of the baby boom there were 404,000 more births than deaths.").stdout)
    if L == "C": print(run("python3", S + "/header_band.py", raw, f"{O}/C.png", "--title", " ".join(T2), "--theme", "light", "--pos", "bottom", "--corners", "square").stdout)
