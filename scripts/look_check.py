#!/usr/bin/env python3
"""True Economy series style register (user, 5 Dec 2026): every series gets its OWN fixed title font, chosen by the user.
Until a series has an approved font, each scheduled run of that series sends a checklist + a sheet of options and asks again.
Register: playbook/league/looks.json.   Fonts: scripts/assets/fonts/ (all open licence, static bold) + Lora + Liberation Serif.

  look_check.py status  <series>                         -> "font: approved <name>" or "font: PENDING" (+ checklist lines)
  look_check.py env     <series>                         -> prints TE_TITLE_FONT=<path> (+ TE_TEXT_FONT_DIR=<dir>: ALL card text in the series font, user 6 Dec 2026) when approved; export BOTH for every build command
  look_check.py fontsheet <series> "<line 1>" "<line 2>" OUT.png   -> reference sheet of the APPROVED headline fonts only (A-F,
                                                            user 9 Dec 2026); records the offer in looks.json
  look_check.py approve <series> <letter | font name | keep>  -> sets the font (refused if another series owns it); "keep" = today's font
  look_check.py clear   <series>                         -> back to pending
  look_check.py list                                     -> every series and its font
The builders honour TE_TITLE_FONT: te_lib cards (title key "cb"), still_chart.py (chart_title), make_flow.py / make_flow_detail.py.
The animated HTML series (funnel, h2h, thennow, hundred, howbig) are NOT wired yet: the choice is recorded and applies once they are."""
import json, os, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); REG = os.path.join(HERE, "..", "playbook", "league", "looks.json")
A = os.path.join(HERE, "assets"); FD = os.path.join(A, "fonts")
NICE = {"AbrilFatface": "Abril Fatface", "CrimsonText": "Crimson Text", "DMSans": "DM Sans", "DMSerifDisplay": "DM Serif Display", "FrankRuhlLibre": "Frank Ruhl Libre",
        "IBMPlexSerif": "IBM Plex Serif", "LibreBaskerville": "Libre Baskerville", "OldStandard": "Old Standard", "PTSerif": "PT Serif", "PlayfairDisplay": "Playfair Display",
        "SourceSerif4": "Source Serif", "YoungSerif": "Young Serif", "ZillaSlab": "Zilla Slab"}
def pool():
    p = {"Lora": os.path.join(A, "Lora-Bold.ttf"), "Times-style": os.path.join(A, "LiberationSerif-Bold.ttf")}
    for f in sorted(os.listdir(FD)) if os.path.isdir(FD) else []:
        if f.endswith(".ttf"): k = f.split("-")[0]; p[NICE.get(k, k)] = os.path.join(FD, f)
    for n, f in APPROVED: p[n] = os.path.join(FD, "headline", f)
    return p
# user 9 Dec 2026 12:37: the font sheet shows ONLY the approved headline fonts (same list as te_headline.py), so it works as a reference card
APPROVED = [("PT Serif", "PTSerif-Bold.ttf"), ("Times-style", "LiberationSerif-Bold.ttf"),   # user 11 Dec 2026: PT Serif default, Times-style kept
             ("DM Serif Display", "DMSerifDisplay-Regular.ttf"), ("Gloock", "Gloock-Regular.ttf"),
            ("Frank Ruhl Libre", "FrankRuhlLibre-Bold.ttf"), ("Libre Caslon Text", "LibreCaslonText-Bold.ttf")]   # 9 Dec 12:56
APPROVED_N = [n for n, _ in APPROVED]
def load(): return json.load(open(REG))
def save(d): json.dump(d, open(REG, "w"), indent=1, ensure_ascii=False); open(REG, "a").write("\n")
def entry(d, s):
    return d["series"].setdefault(s, {"font": None, "shown": [], "last_offer": {}})
def owner(d, name): return next((k for k, v in d["series"].items() if v.get("font") == name), None)
def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return 1
    d = load(); P = pool(); cmd = a[0]
    if cmd == "list":
        for k, v in d["series"].items(): print(f"{k:22s} {v.get('font') or 'PENDING'}")
        return 0
    s = a[1]; e = entry(d, s)
    if cmd == "status":
        if e.get("font"): print(f"font: approved {e['font']}")
        elif e.get("title_font"): print(f"font: approved (title only) {e['title_font']}")   # user 11 Dec 2026: flow series title font
        else:
            print("font: PENDING")
            print(f"CHECKLIST for {s}: [ ] Title font not chosen yet - send the font sheet and ask the user to reply with a letter (or 'more').")
        return 0
    if cmd == "env":
        try:   # user 8 Dec 2026: every post uses one of the four fixed footers (te_footer.py), rotating per series by day
            import te_footer; print(f"TE_FOOTER={te_footer.pick(s)}")
        except Exception: pass
        if e.get("font") and e["font"] in P:
            print(f"TE_TITLE_FONT={os.path.abspath(P[e['font']])}")
            fam = os.path.join(FD, "family", os.path.basename(P[e["font"]]).split("-")[0])     # whole-card text in the series font (user 6 Dec 2026)
            if os.path.exists(os.path.join(fam, "Bold.ttf")): print(f"TE_TEXT_FONT_DIR={os.path.abspath(fam)}")
        else:   # user 8 Dec 2026: the True Economy DEFAULT HEADLINE font is the Times-style serif (Liberation Serif Bold), headline only
            try:   # user 8 Dec 2026: Times-style default + three Times-vibe variations, picked per series per day (te_headline.py)
                import te_headline; _p, _fam = te_headline.pick(s)
                print(f"TE_TITLE_FONT={_p}"); print(f"TE_TITLE_FAMILY={_fam}")
            except Exception:
                print(f"TE_TITLE_FONT={os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'fonts', 'headline', 'PTSerif-Bold.ttf'))}")
        return 0
    if cmd == "clear": e["font"] = None; save(d); print("cleared"); return 0
    if cmd == "approve":
        pick = " ".join(a[2:]).strip()
        if pick.lower() in ("keep", "now", "current"):                          # keep today's font as the series default (may be shared: it is what the series already uses)
            e["font"] = e.get("current", "PT Serif"); e["approved_on"] = datetime.date.today().isoformat(); save(d); print(f"approved {s}: {e['font']} (kept)"); return 0
        name = e.get("last_offer", {}).get(pick.upper()) if len(pick) == 1 else next((n for n in P if n.lower() == pick.lower()), None)
        if not name or name not in P: print(f"unknown choice {pick!r}; last offer: {e.get('last_offer')}"); return 2
        o = owner(d, name)
        if o and o != s and name not in APPROVED_N: print(f"{name} already belongs to series {o}; offer another"); return 3   # approved headline fonts may be shared
        e["font"] = name; e["approved_on"] = datetime.date.today().isoformat(); save(d); print(f"approved {s}: {name}")
        import subprocess                                                     # build the whole text family for the series (user 6 Dec 2026)
        subprocess.run([sys.executable, os.path.join(HERE, "font_family.py"), "build", os.path.basename(P[name]).split("-")[0]])
        return 0
    if cmd == "fontsheet":
        from PIL import Image, ImageDraw, ImageFont
        l1, l2, out = a[2], a[3], a[4]
        cur = e.get("current", "PT Serif")
        offer = dict(zip("ABCDEFGH", APPROVED_N)); e["last_offer"] = offer; e["asked"] = e.get("asked", 0) + 1; save(d)   # approved fonts only (9 Dec 12:37)
        rows = ([("NOW", cur)] if cur not in APPROVED_N else []) + list(offer.items())
        W, RH = 1080, 250; im = Image.new("RGB", (W, 150 + RH * len(rows) + 30), (250, 246, 240)); dr = ImageDraw.Draw(im)
        ui = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 34); us = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 24)
        dr.text((50, 44), f"Approved headline fonts: {d['series'][s].get('name', s)}", font=ui, fill=(17, 17, 17)); dr.line((50, 110, W - 50, 110), fill=(17, 17, 17), width=3)
        for i, (L, n) in enumerate(rows):
            y = 150 + i * RH
            if L == "NOW": dr.rounded_rectangle((50, y + 6, 122, y + 58), 10, fill=(240, 195, 58)); dr.text((86, y + 32), "NOW", font=us, fill=(17, 17, 17), anchor="mm"); dr.text((142, y + 18), f"{n}  -  used today. Reply KEEP to make it this series' font", font=us, fill=(85, 85, 85))
            else: dr.ellipse((50, y + 4, 106, y + 60), fill=(17, 17, 17)); dr.text((78, y + 32), L, font=ui, fill=(250, 246, 240), anchor="mm"); dr.text((126, y + 18), n + ("  -  used today" if n == cur else ""), font=us, fill=(85, 85, 85))
            size = 60
            while size > 30:
                f = ImageFont.truetype(P[n], size)
                if max(dr.textlength(l1, font=f), dr.textlength(l2, font=f)) <= W - 176: break
                size -= 2
            dr.text((126, y + 62), l1, font=f, fill=(17, 17, 17)); dr.text((126, y + 62 + size * 1.08), l2, font=f, fill=(17, 17, 17))
            if i: dr.line((50, y - 14, W - 50, y - 14), fill=(215, 210, 200), width=1)
        im.save(out); print("offer " + json.dumps(offer)); return 0
    print(__doc__); return 1
if __name__ == "__main__": sys.exit(main())
