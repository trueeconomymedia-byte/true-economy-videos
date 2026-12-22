#!/usr/bin/env python3
"""True Economy LEAGUE (user design, 4 Dec 2026): three daily slots, one pyramid.
  premier 19:30 UK (7 series) > championship 17:00 UK (10 series: proven and new mixed, 6 Dec 2026 23:35) > league_one 12:30 UK (everything else). NEW series start in the
  Championship (user 6 Dec 2026); the Championship's worst established series drops to make room. Paused series leave the table.
usage: python3 league.py table [--init] [--dry]   refresh the table from playbook/brain data, apply promotion/relegation, write
                                                  playbook/league/league.json + table.md
       python3 league.py plan SLOT [--date D]     ordered candidate series for premier|championship|league_one today (JSON)
RATING  each post = its primary metric / that platform's median over all league posts in the window, averaged (geometric) over
        platforms, WEIGHTED Facebook 50% / Instagram 25% / TikTok 25% (re-normalised when a post skipped a platform; 6 Dec 2026).
        A series' rating = sqrt(typical x best): typical = RECENCY-WEIGHTED median of its last 8 posts (a post 14 days old
        counts half), best = its best post fading with a 42-day half-life (capped 100x). (Recency added 6 Dec 2026.)
        Under 3 matured posts the rating is pulled towards 1.0 (unknown, not bad). 1.0 = an average post.
MOVES   checked every day, at most one swap per boundary per 7 days: the best series of the lower league swaps with the worst of
        the upper league when it beats it by 15%+, both have 3+ matured posts, and neither moved in the last 7 days.
PLAN    never the same series two days running in a slot, never a series twice on one day, at most 2 posts per series per 7
        days; the series waiting longest relative to its turn goes first, the rest follow as fallbacks.
        FAST TRACK (user 18 Dec 2026): a registry entry with "fast_track": {"posts": 3, "every_days": 7} goes first in its slot whenever
        it has not posted for every_days, until it has that many posts; then the normal turn applies. All other plan rules still hold."""
import json, os, sys, math, statistics as st, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "playbook", "brain"); L = os.path.join(ROOT, "playbook", "league")
SLOTS = {"premier": ("Premier League", "19:30", 7), "championship": ("Championship", "17:00", 10), "league_one": ("League One", "12:30", 99)}   # opened up 6 Dec 2026 (was 5 / 6)
ORDER = ["premier", "championship", "league_one"]
PRIM = {"tiktok": "views", "instagram": "views", "facebook": "impressions"}
PW = {"facebook": 0.5, "instagram": 0.25, "tiktok": 0.25}   # platform weights (user 6 Dec 2026); re-normalised over the platforms a post went to
WINDOW, MATURE, MINP, EDGE, COOL = 42, 2, 3, 1.15, 7
HALF = 14            # recency (user 6 Dec 2026): a post HALF days old counts half as much as a new one in "typical"
FILLP = 2            # an empty seat can be filled by a series with 2+ matured posts
def jl(p): return [json.loads(x) for x in open(p) if x.strip()] if os.path.exists(p) else []
def roster():
    r = {}
    for k, s in json.load(open(os.path.join(ROOT, "playbook", "series.json")))["series"].items():
        if s.get("status") != "paused": r[k] = {"name": s.get("name", k), "kind": "card"}       # paused (rested) card series leave the table
    for k, v in json.load(open(os.path.join(ROOT, "playbook", "animated", "registry.json")))["series"].items():
        if v.get("status") != "paused": r[k] = {"name": v.get("name", k), "kind": "still" if v.get("kind") == "still" else "animated"}
    return r
def sid(series, R):
    if series in R: return series
    if series.startswith("anim_"):
        k = series.split("_")[1]
        return k if k in R else None
def posts(now):
    R = roster(); M = {}
    for m in jl(os.path.join(B, "metrics.jsonl")):
        if m["post_id"] not in M or m["snapshot_at"] > M[m["post_id"]]["snapshot_at"]: M[m["post_id"]] = m
    out = []
    for p in jl(os.path.join(B, "posts.jsonl")):
        s = sid(p["series"], R); d = dt.date.fromisoformat(p["sent_at"][:10])
        if s and p["platform"] in PRIM: out.append({"series": s, "day": d, "platform": p["platform"], "v": (M.get(p["post_id"]) or {}).get(PRIM[p["platform"]])})
    return R, out
def ratings(now):
    R, P = posts(now)
    win = [p for p in P if MATURE <= (now - p["day"]).days <= WINDOW and p["v"]]
    med = {pl: st.median([p["v"] for p in win if p["platform"] == pl] or [1]) for pl in PRIM}
    by = {}
    for p in win: by.setdefault((p["series"], p["day"]), []).append((PW[p["platform"]], math.log(max(p["v"], 1) / med[p["platform"]])))
    T = {}
    for s in R:
        pts = [(d, math.exp(sum(w * x for w, x in v) / sum(w for w, _ in v))) for (ss, d), v in sorted(by.items(), key=lambda x: x[0][1]) if ss == s]
        idx = [x for _, x in pts]
        last = max([p["day"] for p in P if p["series"] == s], default=None)
        if idx:
            ws = [(x, 0.5 ** ((now - d).days / HALF)) for d, x in pts[-8:]]           # recency-weighted median of the last 8 posts
            ws.sort(); half = sum(w for _, w in ws) / 2; acc = 0; typ = ws[-1][0]
            for x, w in ws:
                acc += w
                if acc >= half: typ = x; break
            best = min(max(x * (0.5 ** ((now - d).days / (3 * HALF))) for d, x in pts), 100)   # best post fades slowly (42-day half-life)
            raw = math.sqrt(typ * best)
            rt = raw ** min(1, len(idx) / MINP)
        else: typ = best = None; rt = 1.0
        T[s] = dict(R[s], posts=len(idx), typical=typ and round(typ, 2), best=best and round(best, 1), rating=round(rt, 2), last=last and last.isoformat())
    return T, med
def table(now, init=False, dry=False):
    T, med = ratings(now); fp = os.path.join(L, "league.json")
    S = json.load(open(fp)) if os.path.exists(fp) and not init else {"series": {}, "moves": []}
    rank = sorted(T, key=lambda s: -T[s]["rating"])
    if not S["series"]:
        for i, s in enumerate(rank):            # starting table: by rating (ratings of series with few posts are already pulled towards 1.0)
            S["series"][s] = {"league": "premier" if i < 5 else "championship" if i < 11 else "league_one", "since": now.isoformat()}
    START = {k: v["start_league"] for k, v in json.load(open(os.path.join(ROOT, "playbook", "animated", "registry.json")))["series"].items() if v.get("start_league") in ORDER}
    for s in T:   # new series start in the CHAMPIONSHIP (user 6 Dec 2026) unless the registry entry names a "start_league" (18 Dec 2026: the flag series start in League One, the Championship being full)
        S["series"].setdefault(s, {"league": START.get(s, "championship"), "since": now.isoformat(), "new": True})
    S["series"] = {s: v for s, v in S["series"].items() if s in T}
    moved = []
    for up in ("premier", "championship"):                                                   # empty seats first, top down, from ANY lower league
        below = ORDER[ORDER.index(up) + 1:]
        while sum(1 for v in S["series"].values() if v["league"] == up) < SLOTS[up][2]:
            c = sorted([s for s, v in S["series"].items() if v["league"] in below and T[s]["posts"] >= FILLP], key=lambda s: -T[s]["rating"])
            if not c: break
            S["series"][c[0]] = {"league": up, "since": now.isoformat()}; moved.append({"date": now.isoformat(), "boundary": up, "up": c[0], "down": None, "seat": True})
    for up, lo in (("premier", "championship"), ("championship", "league_one")):
        if any(m["boundary"] == up and not m.get("seat") and (now - dt.date.fromisoformat(m["date"])).days < COOL for m in S["moves"] + moved): continue
        ok = lambda s: T[s]["posts"] >= MINP and (now - dt.date.fromisoformat(S["series"][s]["since"])).days >= COOL
        U = [s for s in S["series"] if S["series"][s]["league"] == up]; D = [s for s in S["series"] if S["series"][s]["league"] == lo]
        while len(U) > SLOTS[up][2]:                                                       # too many (a new series joined): the worst established one drops
            est = [s for s in U if not (S["series"][s].get("new") and T[s]["posts"] < MINP)]
            if not est: break
            w = min(est, key=lambda s: T[s]["rating"]); S["series"][w] = {"league": lo, "since": now.isoformat()}; U.remove(w); D.append(w)
            moved.append({"date": now.isoformat(), "boundary": up, "up": None, "down": w})
        for s in U:
            if S["series"][s].get("new") and T[s]["posts"] >= MINP: S["series"][s].pop("new")
        if len(U) < SLOTS[up][2]:                                                           # empty seat: promote the best eligible
            for _ in range(SLOTS[up][2] - len(U)):                                     # fill every empty seat with the best eligible
                c = sorted([s for s in D if T[s]["posts"] >= FILLP], key=lambda s: -T[s]["rating"])
                if not c: break
                S["series"][c[0]] = {"league": up, "since": now.isoformat()}; moved.append({"date": now.isoformat(), "boundary": up, "up": c[0], "down": None}); D.remove(c[0])
            continue
        U = sorted([s for s in U if ok(s)], key=lambda s: T[s]["rating"]); D = sorted([s for s in D if ok(s)], key=lambda s: -T[s]["rating"])
        if U and D and T[D[0]]["rating"] >= T[U[0]]["rating"] * EDGE:
            S["series"][D[0]] = {"league": up, "since": now.isoformat()}; S["series"][U[0]] = {"league": lo, "since": now.isoformat()}
            moved.append({"date": now.isoformat(), "boundary": up, "up": D[0], "down": U[0]})
    S["moves"] = (S["moves"] + moved)[-60:]; S["updated"] = now.isoformat(); S["ratings"] = T; S["baseline"] = med
    md = [f"# True Economy league table - {now.isoformat()}", "", "Rating 1.0 = an average post. Typical = the series' usual post, best = its best post (x the average).", ""]
    for lg in ORDER:
        md += [f"## {SLOTS[lg][0]} ({SLOTS[lg][1]} UK)", "", "| # | Series | Type | Rating | Typical | Best | Posts | Last |", "|---|---|---|---|---|---|---|---|"]
        for i, s in enumerate(sorted([x for x in S["series"] if S["series"][x]["league"] == lg], key=lambda x: -T[x]["rating"]), 1):
            t = T[s]; md.append(f"| {i} | {t['name']} | {t['kind']} | {t['rating']} | {t['typical'] or '-'} | {t['best'] or '-'} | {t['posts']} | {t['last'] or '-'} |")
        md.append("")
    md += ["Moves today: " + ("; ".join((f"{T[m['up']]['name']} up to {SLOTS[m['boundary']][0]}" if m["up"] else f"{T[m['down']]['name']} down from {SLOTS[m['boundary']][0]}") + (f", {T[m['down']]['name']} down" if m["down"] and m["up"] else "") for m in moved) or "none")]
    if not dry:
        os.makedirs(L, exist_ok=True); json.dump(S, open(fp, "w"), indent=1); open(os.path.join(L, "table.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md)); return S
def plan(slot, now):
    S = json.load(open(os.path.join(L, "league.json"))); T = S["ratings"]; log = jl(os.path.join(L, "log.jsonl"))
    mine = [s for s, v in S["series"].items() if v["league"] == slot]
    FAST = {k: v["fast_track"] for k, v in json.load(open(os.path.join(ROOT, "playbook", "animated", "registry.json")))["series"].items() if isinstance(v.get("fast_track"), dict)}
    def days(s, slot_only=False):
        ds = [dt.date.fromisoformat(x["date"]) for x in log if x.get("series") == s and x.get("status") == "scheduled" and (not slot_only or x.get("slot") == slot)]
        if T[s].get("last") and not slot_only: ds.append(dt.date.fromisoformat(T[s]["last"]))
        return ds
    out = []
    for s in mine:
        d = days(s); last = max(d, default=None); since = (now - last).days if last else 99
        week = len({x for x in d if 0 <= (now - x).days < 7}); why = "ok"
        if any(x == now for x in d): why = "already posted or scheduled today"
        elif since <= 1 and len(mine) > 1: why = "posted yesterday"
        elif week >= 2: why = "2 posts in the last 7 days"
        turn = max(1.0, len(mine) / (1 + 0.5 * (T[s]["rating"] > 1.5)))                   # stronger series come round a little sooner
        pr = since / turn; ft = FAST.get(s)
        if ft and len(set(d)) < ft.get("posts", 3):                                        # FAST TRACK (user 18 Dec 2026): a new series the user backs posts every "every_days" until it has "posts" posts
            pr = 10 + since / ft.get("every_days", 7) if since >= ft.get("every_days", 7) else 0.0; why = why if why != "ok" else "ok (fast track)"
        out.append({"series": s, "name": T[s]["name"], "kind": T[s]["kind"], "rating": T[s]["rating"], "days_since": since, "allowed": why.startswith("ok"), "why": why, "priority": round(pr, 2)})
    out.sort(key=lambda x: (not x["allowed"], -x["priority"], -x["rating"]))
    print(json.dumps({"date": now.isoformat(), "slot": slot, "league": SLOTS[slot][0], "post_time_uk": SLOTS[slot][1], "candidates": out}, indent=1))
if __name__ == "__main__":
    a = sys.argv[1:]; now = dt.date.fromisoformat(a[a.index("--date") + 1]) if "--date" in a else dt.datetime.now(dt.timezone.utc).date()
    if a and a[0] == "table": table(now, "--init" in a, "--dry" in a)
    elif a and a[0] == "plan": plan(a[1], now)
    else: print(__doc__)
