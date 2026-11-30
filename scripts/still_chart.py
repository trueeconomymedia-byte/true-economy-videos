#!/usr/bin/env python3
"""TRUE ECONOMY STILL CHART CARDS for the 5pm Daily Post (user-approved looks, 29 Nov 2026). Original True Economy designs
on the card template (te_lib): Lora headline with the gold marker, the paper, round flags, the expanded palette.
usage: python3 -I still_chart.py data.json out.svg        exit 4 = data problem (message says what)
Then: video_card.py out.svg raw.mp4 <bg> with LOOP_LEN 10-12 (rules: playbook/animated/stills.md).

data.json (all types): {"type", "title": [line1, line2, words to mark gold], "subtitle", "footer", "source" (one line shown on
the card), "sources": [2+ page URLs], "period": "what years / release"} plus:

type "one_vs_rest"  (series onevsrest: one country or company against everyone else, over time; two layers)
  "years": [..], "focus": {"name", "code" (flag, optional), "colour" (optional)}, "focus_values": [..],
  "rest": {"name": "Rest of world"}, "rest_values": [..], "unit": "m" (suffix after the end values), "decimals": 0,
  "ticks": [500, 1000, ...] (optional round axis values)
type "bars100"      (series bycountry: the same breakdown for 6-10 countries; every bar adds to 100%)
  "categories": [{"name", "colour" (optional)}, ...] (3-7), "rows": [{"name", "code", "values": [..]}, ...] in the order shown
type "shares"       (series worldshares and longview: how a world total splits between the big players over time)
  "years": [..], "series": [{"name", "code" (optional), "colour" (optional), "values": [..]}, ...] bottom layer first (2-8),
  "events": [{"year", "label"}] (optional, at most 4, label at most 24 characters: thin marker lines with a short label; the longview series needs 2+),
  "notes": [{"year", "share" (0-100 height), "text", "colour": "white"|"ink"}] (optional, at most 2 short notes inside a layer)
  "partial": true  = NO "rest of world" layer (the longview default, user 29 Nov 2026): only the named players are drawn, each at its true
  share of the world total, so the layers add to less than 100 and the jagged top edge is their combined share. The subtitle must
  say "share of world ..." so that is clear. Without "partial" the layers must add to 100.
Values are drawn EXACTLY as given (never smoothed). Unless "partial" is set, shares must add to 100 (+-1.5) in every year / row; they are then scaled to 100.
Colours: give "colour" as a palette name (blue red gold teal navy plum orange rose olive taupe sand lightblue lightred lightteal)
or leave it out for the default order (blue, red, teal, gold first: the main True Economy colours; the extra colours navy, lightblue, plum,
orange, rose, olive are allowed only on a card that already uses all four); "Rest of world" / "Other" is taupe. Neighbouring layers never share a hue."""
import sys, json, os
sys.path.insert(0, "/tmp"); sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_lib import *
import te_lib
PAL = {"blue": BLUE, "red": RED, "gold": YEL, "teal": GREEN, "navy": te_lib.NAVY, "plum": te_lib.PLUM, "orange": te_lib.ORANGE, "rose": te_lib.ROSE,
       "olive": te_lib.OLIVE, "taupe": te_lib.TAUPE, "sand": te_lib.SAND, "lightblue": BLUE_L, "lightred": te_lib.RED_L, "lightteal": GREEN_L}
ORDER = ["blue", "red", "teal", "gold", "navy", "lightblue", "plum", "orange", "rose", "olive"]   # the True Economy colours FIRST (user, 30 Nov 2026); the extra colours only once those four are used
CORE = ["blue", "red", "teal", "gold"]; NEUTRAL = {"taupe", "sand"}
LIGHT = {YEL, te_lib.SAND, BLUE_L, te_lib.RED_L, GREEN_L}
GRID = "#CFC8B8"
RESTS = {"rest", "rest of world", "rest of the world", "other", "others", "everyone else", "all others"}
def fail(m): print("CHECK:", m, file=sys.stderr); sys.exit(4)
def colours(items):
    out = []; free = [c for c in ORDER if c not in [(i.get("colour") or "").lower() for i in items]]
    for i in items:
        k = (i.get("colour") or "").lower()
        if not k: k = "taupe" if i["name"].lower() in RESTS else (free.pop(0) if free else "taupe")
        if k not in PAL: fail(f"unknown colour '{k}' for {i['name']}")
        out.append(PAL[k])
    used = [(i.get("colour") or "").lower() for i in items]; names = {v: k for k, v in PAL.items()}; used = [names[c] for c in out]
    extra = [k for k in used if k not in CORE and k not in NEUTRAL]; missing = [k for k in CORE if k not in used]
    if extra and missing and len(items) > 1: fail(f"colour '{extra[0]}' used while the main True Economy colour(s) {missing} are unused: use blue, red, teal and gold first")
    for a, b, i in zip(out, out[1:], items[1:]):
        if a == b: fail(f"two neighbouring parts share a colour at '{i['name']}'")
    return out
def on(col): return INK if col in LIGHT else "#FFFFFF"
def base_checks(d):
    for k in ("type", "title", "subtitle", "footer", "source", "sources", "period"):
        if not d.get(k): fail(f"missing '{k}'")
    if len(d["sources"]) < 2: fail("need 2 or more source pages in 'sources'")
    t = d["title"]
    if len(t) != 3 or (t[2] not in t[0] and t[2] not in t[1]): fail("title must be [line1, line2, marked words] and the marked words must be in a line")
    if max(len(t[0]), len(t[1])) > 30: fail("a title line is over 30 characters")
def xlabels(c, years, X, base, n=4):
    y0, y1 = years[0], years[-1]; span = y1 - y0
    step = next(s for s in (5, 10, 20, 25, 50, 100) if span / s <= n + 1.5)
    ticks = [y0] + [y for y in range((y0 // step + 1) * step, y1, step) if y - y0 >= step * 0.6 and y1 - y >= step * 0.6] + [y1]
    for y in ticks: c.text(X(y), base + 34, str(y), 24, GREY, "m", "l" if y == y0 else ("r" if y == y1 else "m"))

def one_vs_rest(d, c):
    yrs = d["years"]; f = d["focus_values"]; r = d["rest_values"]
    if not (len(yrs) == len(f) == len(r)) or len(yrs) < 8: fail("years, focus_values and rest_values must have the same length (8+ years)")
    T, B = c.top, c.bottom; AX, R = 110, 948; top, base = T + 20, B - 70
    tot = [a + b for a, b in zip(f, r)]; mx = max(tot)
    ticks = d.get("ticks")
    if not ticks:
        import math
        mag = 10 ** math.floor(math.log10(mx)); stepv = next(s * mag for s in (0.25, 0.5, 1, 2.5, 5) if mx / (s * mag) <= 4.6)
        ticks = [stepv * i for i in range(1, int(mx / stepv) + 1)]
    sc = (base - top) / max(mx, ticks[-1]); X = lambda y: AX + (y - yrs[0]) / (yrs[-1] - yrs[0]) * (R - AX)
    fc = colours([d["focus"]])[0]; rc = PAL["taupe"]; u = d.get("unit", ""); dp = d.get("decimals", 0)
    with c.group("body"):
        for v in ticks:
            c.line(AX + 6, base - v * sc, R, base - v * sc, GRID, 3, "2 9"); c.text(AX - 14, base - v * sc + 9, f"{v:,.{0 if v == int(v) else 1}f}", 24, GREY, "m", "r")
        c.polygon([(X(y), base - v * sc) for y, v in zip(yrs, r)] + [(R, base), (AX, base)], rc)
        c.polygon([(X(y), base - t * sc) for y, t in zip(yrs, tot)] + [(X(y), base - v * sc) for y, v in zip(yrs[::-1], r[::-1])], fc)
        c.line(AX, base, R, base, INK, 3); xlabels(c, yrs, X, base)
    with c.group("labels"):
        ft = f"{d['focus']['name']}  {f[-1]:,.{dp}f}{u}"; fy = base - (r[-1] + f[-1] * 0.5) * sc
        if f[-1] * sc < 44: fy = base - tot[-1] * sc - 16                     # thin layer: label sits just above it, in ink
        col = on(fc) if f[-1] * sc >= 44 else INK
        c.text(R - 26, fy + 10, ft, 30, col, "b", "r")
        if d["focus"].get("code"): c.flag(R - 26 - width("b", ft, 30) - 26, fy, 17, d["focus"]["code"])
        c.text(R - 26, base - r[-1] * 0.5 * sc + 10, f"{d['rest']['name']}  {r[-1]:,.{dp}f}{u}", 30, on(rc), "b", "r")

def bars100(d, c):
    cats, rows = d["categories"], d["rows"]
    if not 3 <= len(cats) <= 7: fail("3 to 7 categories")
    if not 6 <= len(rows) <= 10: fail("6 to 10 rows")
    for r_ in rows:
        if len(r_["values"]) != len(cats): fail(f"{r_['name']}: one value per category")
        if abs(sum(r_["values"]) - 100) > 1.5: fail(f"{r_['name']}: values add to {sum(r_['values']):.1f}, not 100")
    cols = colours(cats); T, B = c.top, c.bottom
    per = 3 if len(cats) > 4 else len(cats); nk = -(-len(cats) // per)
    LX, RX = 182, 948; top = T + 20 + 38 * nk; gap = 12; bh = (B - 30 - top - gap * (len(rows) - 1)) / len(rows)
    with c.group("key"):
        for j, (ct, col) in enumerate(zip(cats, cols)):
            kx = (j % per) * (948 / per); ky = T + 4 + 38 * (j // per)
            c.rough(kx, ky - 4, 22, 22, col, int(kx) + j); c.text(kx + 32, ky + 15, ct["name"], fit("m", ct["name"], 25, 948 / per - 44), INK, "m")
    with c.group("body"):
        for i, r_ in enumerate(rows):
            y = top + i * (bh + gap); x = LX; tot = sum(r_["values"])
            if r_.get("code"): c.flag(22, y + bh / 2, 17, r_["code"])
            nx = 50 if r_.get("code") else 0   # name sits right next to the flag (user, 30 Nov 2026)
            c.text(nx, y + bh / 2 + 10, r_["name"], fit("sb", r_["name"], 27, LX - 14 - nx), INK, "sb", "l")
            for col, v in zip(cols, r_["values"]):
                w = v / tot * (RX - LX)
                if w > 0: c.rect(x, y, w + 0.6, bh, col)
                if w >= 46: c.text(x + w / 2, y + bh / 2 + 10, f"{v:.0f}%", 27, on(col), "b", "m")
                x += w

def shares(d, c):
    yrs, S = d["years"], d["series"]
    if not 2 <= len(S) <= 8: fail("2 to 8 series")
    if len(yrs) < 8 or any(len(s["values"]) != len(yrs) for s in S): fail("every series needs one value per year (8+ years)")
    n = len(yrs); partial = bool(d.get("partial"))
    for k in range(n):
        t = sum(s["values"][k] for s in S)
        if partial and t > 100.5: fail(f"{yrs[k]}: shares add to {t:.1f}, over 100")
        if not partial and abs(t - 100) > 1.5: fail(f"{yrs[k]}: shares add to {t:.1f}, not 100")
    if partial:                                      # named players only, no "rest" layer: each value is its true share of the world total, drawn as given;
        M = [list(map(float, s["values"])) for s in S]   # the top edge is the players' combined share and the paper above it is everyone else
        if any(s["name"].lower() in RESTS for s in S): fail("partial charts have no 'rest' layer")
    else:
        M = [[s["values"][k] / sum(x["values"][k] for x in S) * 100 for k in range(n)] for s in S]
    import math
    peak = max(sum(M[i][k] for i in range(len(S))) for k in range(n)); full = 100 if not partial else min(100, math.ceil(peak / 5) * 5)
    ev = d.get("events") or []; notes = d.get("notes") or []
    if len(ev) > 4 or len(notes) > 2: fail("at most 4 events and 2 notes")
    cols = colours(S); T, B = c.top, c.bottom; AX, R = 96, 700; top, base = T + (12 + 48 * min(len(ev), 3) if ev else 10), B - 70
    X = lambda y: AX + (y - yrs[0]) / (yrs[-1] - yrs[0]) * (R - AX); sc = (base - top) / full; cum = [0.0] * n; ends = []
    with c.group("body"):
        for i, s in enumerate(S):
            lo = cum[:]; hi = [a + b for a, b in zip(cum, M[i])]
            c.polygon([(X(y), base - h * sc) for y, h in zip(yrs, hi)] + [(X(y), base - l * sc) for y, l in zip(yrs[::-1], lo[::-1])], cols[i])
            ends.append((i, base - (lo[0] + hi[0]) / 2 * sc, base - (lo[-1] + hi[-1]) / 2 * sc)); cum = hi
        c.line(AX, base, R, base, INK, 3); xlabels(c, yrs, X, base)
        for e in ev:                                                      # event markers: thin ink line with a short label above the chart
            if not yrs[0] <= e["year"] <= yrs[-1]: fail(f"event year {e['year']} is outside the chart")
            if len(e["label"]) > 24: fail(f"event label over 24 characters: {e['label']}")
            ex = X(e["year"]); j = sorted(ev, key=lambda q: q["year"]).index(e); up = 48 * (j % 3)      # labels step up over three rows so neighbours never collide
            c.line(ex, top - 8 - up, ex, base, INK, 1.6)
            anc = "l" if ex < AX + 0.6 * (R - AX) else "r"; dx = 7 if anc == "l" else -7
            c.text(ex + dx, top - 36 - up, str(e["year"]), 21, INK, "b", anc); c.text(ex + dx, top - 14 - up, e["label"], fit("m", e["label"], 20, 250), INK, "m", anc)
    def spread(ys, gap=31):                                              # keep side labels from colliding: push neighbours apart, top to bottom
        o = sorted(range(len(ys)), key=lambda k: ys[k]); out = ys[:]
        for a, b in zip(o, o[1:]):
            if out[b] - out[a] < gap: out[b] = out[a] + gap
        over = max(0, max(out) - (base - 6))
        return [y - over for y in out]
    with c.group("labels"):
        for side, anc, xx in ((0, "r", AX - 14), (-1, "l", R + 14)):
            vis = [(i, e[1 + (side == -1)]) for i, e in zip(range(len(S)), ends) if M[i][side] >= 2.0]
            ys = spread([y for _, y in vis])
            for (i, _), ym in zip(vis, ys):
                txt = f"{M[i][side]:.0f}%"; c.text(xx, ym + 10, txt, 27, INK, "b", anc)
                if side == -1:
                    lx = xx + width("b", txt, 27) + 10
                    if S[i].get("code"): c.flag(lx + 13, ym, 13, S[i]["code"]); lx += 34
                    nm = S[i].get("short") or S[i]["name"]; c.text(lx, ym + 9, nm, fit("sb", nm, 24, 948 - lx), INK, "sb")
        if not ev:
            c.text(AX - 14, top - 14, str(yrs[0]), 20, GREY, "m", "r"); c.text(R + 14, top - 14, str(yrs[-1]), 20, GREY, "m", "l")
        for nt in notes:
            lines = nt["text"].split("\n"); col = "#FFFFFF" if nt.get("colour", "white") == "white" else INK
            for j, ln in enumerate(lines[:3]): c.text(X(nt["year"]), base - nt["share"] * sc + j * 25, ln, 20, col, "m")

def main():
    d = json.load(open(sys.argv[1])); base_checks(d)
    c = Card(); c.title(d["title"][0], d["title"][1], mark=d["title"][2], accent="none"); c.subtitle(d["subtitle"])
    {"one_vs_rest": one_vs_rest, "bars100": bars100, "shares": shares}.get(d["type"], lambda *_: fail(f"unknown type {d['type']}"))(d, c)
    c.footer(d["footer"]); c.source(d["source"]); c.save(sys.argv[2])
    aj = sys.argv[2].replace(".svg", ".anim.json")           # still cards use the CLEAN print finish (user, 29 Nov 2026: option C, almost flat colour that still sits on the paper)
    a = json.load(open(aj)) if os.path.exists(aj) else {}
    a["ink_clean"] = float(d.get("ink_clean", 1.0)); json.dump(a, open(aj, "w")); print("wrote", sys.argv[2], "print finish: clean", a["ink_clean"])
if __name__ == "__main__": main()
