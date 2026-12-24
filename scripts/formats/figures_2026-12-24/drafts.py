#!/usr/bin/env python3
"""A-F looks, R-Z style experiments (kits 1-9) and J-M remixes (kits 10-13) for the 24 Dec figures post. Writes specs to drafts/ and SVG/PNG to /tmp/dr."""
import json, subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); MK = os.path.join(HERE, "make.py"); OUT = "/tmp/dr"
kits = [json.loads(l) for l in open("/tmp/kits.jsonl") if l.strip()]
def kit_spec(k):
    hd = k["header"] if k["header"] in ("redrule", "shortbar", "goldrule") else "plain"
    pal = {"#111111", "#5A554B", "#1F2F63", "#0D1A45", "#17458F"}
    ink = k["ink"] if k["ink"].upper() in pal else "#111111"; mut = k["muted"] if k["muted"].upper() in pal else "#5A554B"   # te_palette check: text in palette ink/grey
    return {"bg": k["bg"], "ink": ink, "muted": mut, "grid": k["grid"], "main": k["main"], "rest": k["rest"], "second": k["second"],
            "third": k["third"], "accent": k["accent"], "fonts": k["fonts"], "tsize": k["title_size"] + 8, "header": hd, "radius": min(k["radius"], 6),
            "highlight": k["highlight"] if k["highlight"] in ("color", "italic", "marker") else "none", "italic_sub": False}
T2 = ["Factory jobs as a share of", "all UK jobs, 1978 vs 2026"]
def build(name, spec):
    p = os.path.join(HERE, "drafts", name + ".json"); json.dump(spec, open(p, "w"), indent=1)
    svg = f"{OUT}/{name}.svg"; r = subprocess.run(["python3", MK, p, svg], capture_output=True, text=True, cwd="/tmp")
    if r.returncode: print(r.stderr); sys.exit(1)
    subprocess.run(["rsvg-convert", "-w", "1080", svg, "-o", f"{OUT}/{name}.png"], check=True); return f"{OUT}/{name}.png"
R = {}
# ---------- R-Z: nine style experiments, kits 1-9 ----------
plan = [("R", "rows", {"title_mode": "full", "title": ["UK factory jobs, 1978 vs 2026"], "header": "dash", "bar_t": 9, "take_pos": "chart", "logo": "full", "footer": "rule_above"}, "one-line title, figures rows with the takeaway under the chart"),
        ("S", "line", {"H": 1080, "take_pos": "none", "header": "bar_left", "bar_t": 12, "bar_gap": 34, "footer": "divider", "sub": "Manufacturing's share of all UK jobs, every June 1978-2025, then September 2026"}, "line of the share every year: the slide was steady, not one sudden collapse"),
        ("T", "grid100", {"H": 1080, "take_pos": "title", "footer": "logo_underline", "sub": "Out of every 100 UK jobs, how many were in manufacturing?"}, "two 100-dot squares: 25 dots in 1978, 7 today"),
        ("U", "ratio", {"H": 810, "sub": "Manufacturing jobs as a share of all UK jobs, June 1978 and September 2026", "title": ["One UK job in four was in a", "factory in 1978. Now: one in 15"], "take_pos": "none", "footer": "rule_above"}, "one-in-N ratio rows, one coloured figure per group"),
        ("V", "bars", {"H": 1000, "take_pos": "title", "footer": "divider", "header": "dash", "bar_t": 4}, "nested bars on one scale: factory jobs inside all jobs"),
        ("W", "cols", {"H": 1200, "take_pos": "title", "footer": "logo_underline_bleed"}, "two stacked columns on one scale from zero"),
        ("X", "pies", {"H": 960, "take_pos": "none", "footer": "rule_above", "logo": "text"}, "two pies, circle area = all UK jobs, factory slice in colour"),
        ("Y", "dots", {"H": 1080, "take_pos": "chart", "footer": "divider", "logo": "none"}, "dots instead of figures, no logo"),
        ("Z", "line", {"layout": "chart first", "title_mode": "full", "title": ["One in four to one in 15"], "H": 1080, "footer": "rule_above"}, "chart-first: the share line on top, one-line headline at the bottom")]
for (L, form, extra, idea), k in zip(plan, kits[:9]):
    s = kit_spec(k); s.update({"form": form}); s.update(extra)
    if s.get("highlight") in ("color", "italic", "marker"): s["hl"] = "1978 vs 2026" if "1978 vs 2026" in " ".join(s.get("title", T2)) else s.get("title", T2)[-1].split()[-1]
    R[L] = (build("draft-" + L, s), f"{idea} (kit: {k['name']})")
# ---------- J-M: remixes of the posted picture, kits 10-13, 1080x1350 ----------
plan2 = [("J", {"form": "rows", "take_pos": "title"}, "remix: same rows, kit colours"),
         ("K", {"form": "rows", "title_mode": "full", "title": ["UK factory jobs, 1978 vs 2026"], "header": "dash", "bar_t": 9, "take_pos": "chart"}, "remix: one-line title, takeaway under the rows"),
         ("L", {"form": "rows", "layout": "chart first", "title_mode": "full", "title": ["Factory jobs, 1978 vs 2026"]}, "remix: chart first, headline at the bottom"),
         ("M", {"form": "dots", "take_pos": "title", "header": "bar_left", "bar_t": 5, "bar_gap": 34}, "remix: dots instead of figures")]
for (L, extra, idea), k in zip(plan2, kits[9:13]):
    s = kit_spec(k); s.update({"W": 1080, "H": 1350}); s.update(extra)
    if s.get("highlight") in ("color", "italic", "marker"): s["hl"] = "1978 vs 2026"
    R[L] = (build("draft-" + L, s), f"{idea} (kit: {k['name']})")
json.dump(R, open(f"{OUT}/drafts.json", "w"), indent=1); print("built", list(R))
