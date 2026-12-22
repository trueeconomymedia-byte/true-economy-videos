#!/usr/bin/env python3
"""Flat or textured? The finish dice for every STILL picture post (user, 8 Dec 2026: "add this printed ink and card texture style to
like 50% of future posts ... vary the softness of the texture of the card and the ink").
  python3 finish_pick.py <series> [--log playbook/league/finish_log.jsonl] [--date YYYY-MM-DD]
Prints one JSON line: {"finish": "flat"} or {"finish": "paper", "paper": 0.30-0.70, "ink": 0.45-1.20, "cmd": "..."}.
- About half the posts are flat and half textured; a series never gets the same result three times in a row (read from the log).
- paper 0.30-0.70: the user's approved post (0.60) is "as pronounced as I'd like", so mostly at or below it, only a little above.
- ink 0.45-1.20 and never below the paper value: "the ink could go more pronounced".
With --log the choice is recorded (date, series, finish, paper, ink) so the weekly Brain can compare flat and textured posts."""
import sys, json, random, datetime, os
a = sys.argv[1:]; series = a[0]
def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
log = opt("--log"); date = opt("--date", datetime.date.today().isoformat()); last = []
if log and os.path.exists(log):
    for l in open(log):
        try:
            d = json.loads(l)
            if d.get("series") == series: last.append(d["finish"])
        except Exception: pass
r = random.Random(f"{series}{date}{len(last)}")
f = "flat"   # user 8 Dec 2026 22:29: "I don't want any more" paper background - every still is flat now (was a 50/50 roll)
if len(last) >= 2 and last[-1] == last[-2] == f: f = "flat" if f == "paper" else "paper"
out = {"finish": f}
if f == "paper":
    p = round(min(0.70, max(0.30, r.triangular(0.30, 0.70, 0.55))), 2); i = round(max(p, r.uniform(0.45, 1.20)), 2)
    out.update(paper=p, ink=i, cmd=f"python3 /tmp/tev/scripts/soft_paper.py FLAT.png OUT.png --paper {p} --ink {i} --seed {r.randint(1, 999)}")
if log: open(log, "a").write(json.dumps({"date": date, "series": series, **{k: v for k, v in out.items() if k != "cmd"}}) + "\n")
print(json.dumps(out))
