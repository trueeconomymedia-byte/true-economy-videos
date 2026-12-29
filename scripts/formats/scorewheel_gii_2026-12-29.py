#!/usr/bin/env python3
"""Score wheel / rank strip: the UK in the Global Innovation Index 2026 (WIPO), 7 pillars ranked among 139 economies.
  python3 scorewheel_gii_2026-12-29.py SPEC.json OUT.svg
Adapted from scorewheel_uktax_2026-12-11.py (same spec keys). "score" here = share of the other 138 economies the UK ranks above, (139-rank)/138*100, derived from the verified ranks.
One builder for the posted picture, the A-F looks and the R-Z / J-M drafts. Spec keys (all optional): W H B bg ink muted grid c_top c_mid c_low c_rest
accent fonts{title,body,num:[family,weight]} title[lines] tsize title_mode(lines|full) title_align(left|centre) sub show_title show_sub italic_sub
takeaway take_pos(chart|title|none) form(wheel|fan|hbars|cols|strip|ranks) footer(variant|source|none) logo(full|text|none) layout(normal|chart first)
header(plain|rule|bar) median radius panel.
Data: scorewheel_2026-12-11/data.json (written from the Tax Foundation's own results file, final_outputs/data_2026_run.csv, 11 Dec 2026).
ACCURACY: wheel and fan wedges have equal angles and AREA-true lengths: outer radius = R * sqrt(score / 100); rings at 25/50/75/100 use the same rule.
Bars, columns and dot strips run from 0 to 100 on one linear scale."""
import sys, os, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import te_logo, te_footer
from PIL import ImageFont
D = json.load(open(os.path.join(HERE, "scorewheel_2026-12-29", "data.json"))); MS = D["measures"]; N = D["countries"]
assert [m["rank"] for m in MS] == [3, 4, 5, 7, 15, 19, 28] and D["overall"] == {"rank": 6, "score": 59.6} and N == 139
assert all(abs(m["score"] - (N - m["rank"]) / (N - 1) * 100) < 0.06 for m in MS)
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B", "grid": "#D5CDBD",
     "c_top": "#2E8F6C", "c_mid": "#3A6FC4", "c_low": "#DD7F2E", "c_rest": "#D9CFBF", "accent": "#E8B83A",
     "fonts": {"title": ["Liberation Serif", 700], "body": ["Lora", 500], "num": ["Lora", 700]},
     "title": ["The UK ranks 6th of 139", "for innovation. Here is why"], "tsize": 62, "title_mode": "lines", "title_align": "left",
     "sub": "The UK's rank in each part of the Global Innovation Index 2026 · 1st = best of 139 economies", "show_title": True, "show_sub": True,
     "italic_sub": True, "takeaway": "Top ten in four of seven areas; institutions, at 28th, are the weakest.", "take_pos": "chart",
     "form": "wheel", "footer": "logo_underline", "logo": "full", "layout": "normal", "header": "plain",
     "src": "Source: WIPO, Global Innovation Index 2026 (139 economies, 79 measures)", "logo_h": 43,
     "median": False, "headbar": None, "radius": 0, "panel": None, "white_in": "#FFFFFF"}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]): S.update(json.load(open(sys.argv[1])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]
FT, FB, FN = S["fonts"]["title"], S["fonts"]["body"], S["fonts"]["num"]
def col(m): return S["c_top"] if m["rank"] <= 10 else S["c_mid"] if m["rank"] <= 20 else S["c_low"]     # top ten / 11-20 / below 20
def _rgb(h): return [int(h[i:i + 2], 16) for i in (1, 3, 5)]
def on(c):       # white on dark fills, ink on light fills
    r, g, b = _rgb(c); return "#FFFFFF" if 0.299 * r + 0.587 * g + 0.114 * b < 165 else S["ink"]
def mix(a, b, t): return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(_rgb(a), _rgb(b)))
def ordn(n): return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
def sc(v): return f"{v:.0f}%"
_fc = {}
def tw(s, fam, wt, size, italic=False):
    k = (fam, wt, italic)
    if k not in _fc:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={200 if wt >= 600 else 80}" + (":slant=100" if italic else "")], capture_output=True, text=True).stdout
        f = ImageFont.truetype(p, 200)
        try: f.set_variation_by_axes([wt])
        except Exception: pass
        _fc[k] = f
    return _fc[k].getlength(s) * size / 200
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, size, f=None, fill=None, anchor="start", italic=False, halo=False):
    f = f or FB
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f[0]}" font-size="{size:.1f}" font-weight="{f[1]}" fill="{fill or INK}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + (f' stroke="{S["panel"] or BG}" stroke-width="9" paint-order="stroke" stroke-linejoin="round"' if halo else '') + f'>{esc(s)}</text>')
def R(x, y, w, h, fill, rx=0): out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"' + (f' rx="{rx}"' if rx else '') + '/>')
def LN(x1, y1, x2, y2, col=None, w=1.6, dash=None):
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col or INK}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
L, Rr = B, W - B
IT = S["italic_sub"]

def draw_footer(bottom):
    lh = S["logo_h"]; src = S["src"]
    if S["footer"] == "none": return bottom
    if S["footer"] == "source":
        z = 15
        while tw(src, FB[0], FB[1], z, IT) > Rr - L: z -= 0.25
        T(L, bottom - 4, src, z, FB, MUT, italic=IT); return bottom - 30
    if S["footer"] == "plain_logo":      # user 11 Dec: no footer line, logo a little lower and 20% more transparent
        z = 15; mw = Rr - L - te_logo.lockup_width(lh) - 30
        while tw(src, FB[0], FB[1], z, IT) > mw: z -= 0.25
        top = bottom - lh + S.get("logo_dy", 14)
        out.append(f'<g opacity="{S.get("logo_op", 0.8)}">' + te_logo.lockup(Rr, top, lh) + '</g>'); T(L, bottom - 4, src, z, FB, MUT, italic=IT); return bottom - lh - 14
    if S["logo"] == "full":
        svg, top = te_footer.footer(S["footer"], L, Rr, bottom, src, h=lh, size=15, ink=INK, muted=MUT, font=FB[0], italic=IT, bleed_right=W)
        out.append(svg); return top
    z = 14.5; mw = Rr - L - (te_logo.lockup_width(lh * 1.2) + 30 if S["logo"] == "text" else 0)
    while tw(src, FB[0], FB[1], z, IT) > mw: z -= 0.25
    if S["logo"] == "text":
        hh = lh * 1.2; top = bottom - hh; ry = top - 10
        R(L, ry, Rr - L, 2.4, INK); out.append(te_logo.logo(Rr, top - 0.07 * hh, hh, mark=False))
        T(L, bottom - 6, src, z, FB, MUT, italic=IT); return ry
    ry = bottom - 34; R(L, ry, Rr - L, 2.4, INK); T(L, bottom - 6, src, z, FB, MUT, italic=IT); return ry

def title_block(y, measure=False):
    global out
    keep = out
    if measure: out = []
    aw = Rr - L; al = S["title_align"]; ax = L if al == "left" else W / 2; anc = "start" if al == "left" else "middle"
    hb = S.get("headbar"); 
    if hb and S["show_title"]:
        import te_headbar; sp = te_headbar.spec(hb, W)
        if sp["kind"] == "top": R(L, y, sp["w"], sp["t"], INK); y += sp["t"] + sp["gap"] - 6
        else:
            off = sp["t"] + sp["gap"]; L0 = L; globals()["L"] = L + off; aw -= off; ax = L if al == "left" else ax
    if S["header"] == "rule" and not hb: R(L, y, aw, 3, S["accent"]); y += 26
    elif S["header"] == "bar" and not hb: R(L, y, 72, 9, S["accent"]); y += 32
    if S["show_title"]:
        lines = [" ".join(S["title"])] if S["title_mode"] == "full" else S["title"]; ts = S["tsize"] if S["title_mode"] != "full" else 96
        if S["title_mode"] == "fill": ts = 120       # user 11 Dec: headline lines sized so the longest runs the full width
        while max(tw(t, FT[0], FT[1], ts) for t in lines) > aw: ts -= 0.5
        S["_tb0"] = y + ts * 0.06; y += ts * 0.80
        for t in lines: T(ax, y, t, ts, FT, INK, anc); y += ts * 1.13
        S["_tb1"] = y - ts * 1.13 + ts * 0.02
        y -= ts * 1.13; y += ts * 0.24
    if S["show_sub"]:
        ss = 24
        while tw(S["sub"], FB[0], FB[1], ss, IT) > aw: ss -= 0.5
        y += ss + 12; T(ax, y, S["sub"], ss, FB, MUT, anc, italic=IT); y += 8
    for dl in S.get("desc", []):       # description lines under the subheading (user 11 Dec)
        dz = S.get("desc_size", 22)
        while tw(dl, FB[0], FB[1], dz) > aw: dz -= 0.5
        y += dz + 10; T(ax, y, dl, dz, FB, INK, anc)
    if S.get("desc"): y += 10
    if S["take_pos"] == "title" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > aw: s2 -= 0.5
        y += s2 + 16; T(ax, y, S["takeaway"], s2, FN, INK, anc); y += 8
    if hb and S["show_title"] and te_headbar.spec(hb, W)["kind"] == "left":
        ys = S.get("_ty0", 0)
        globals()["L"] = L0
        if not measure: R(L0, S["_tb0"], sp["t"], S["_tb1"] - S["_tb0"], INK)
    if measure: out = keep
    return y

def wedge(cx, cy, r, a0, a1, fill):
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0); x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    out.append(f'<path d="M{cx:.2f},{cy:.2f} L{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 {1 if a1 - a0 > math.pi else 0} 1 {x1:.2f},{y1:.2f} Z" fill="{fill}" stroke="{S["panel"] or BG}" stroke-width="3.5" stroke-linejoin="round"/>')

def chart_polar(y0, y1, fan=False):
    """equal-angle wedges, best score first, clockwise; AREA carries the score (radius = R * sqrt(score / 100))"""
    n = len(MS); ns, rs = 24, 19; PT = 62 if H >= 1300 and S["layout"] == "normal" and S["show_title"] and S["title_mode"] == "lines" and S["take_pos"] == "chart" else 86
    lw = max(tw(w, FN[0], FN[1], ns) for m in (MS if fan else (MS[1], MS[-1])) for w in m["name"].split()) + 10      # side labels are stacked on two lines
    if fan:      # half wheel: five 36-degree wedges on a flat base
        sweep = math.pi / n; start = math.pi; cx = W / 2; padb = 70
        Rm = min((Rr - L) / 2 - 8 - 96, (y1 - y0) - padb - 74); cy = y0 + 74 + Rm + max(0, ((y1 - y0) - padb - 74 - Rm) / 2)
    else:
        sweep = 2 * math.pi / n; start = -math.pi / 2 - sweep / 2; cx = W / 2
        Rm = min(((Rr - L) / 2 - lw) / 0.951 - 26, (y1 - y0 - PT - 52) / 2); cy = y0 + PT + Rm + max(0, (y1 - y0 - PT - 52 - 2 * Rm) / 2)
    rad = lambda v: Rm * math.sqrt(v / 100)
    # rings (drawn first, under the wedges) and their numbers on the ray between the two shortest wedges
    for v in (25, 50, 75, 100):
        r = rad(v)
        if fan: out.append(f'<path d="M{cx - r:.1f},{cy:.1f} A{r:.1f},{r:.1f} 0 0 1 {cx + r:.1f},{cy:.1f}" fill="none" stroke="{S["grid"]}" stroke-width="{2 if v == 100 else 1.4}"' + ('' if v == 100 else ' stroke-dasharray="2 7"') + '/>')
        else: out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{S["grid"]}" stroke-width="{2 if v == 100 else 1.4}"' + ('' if v == 100 else ' stroke-dasharray="2 7"') + '/>')
    if fan: LN(cx - Rm - 8, cy, cx + Rm + 8, cy, INK, 2.4)
    chk = []
    for i, m in enumerate(MS):
        a0 = start + i * sweep; a1 = a0 + sweep; am = (a0 + a1) / 2; r = rad(m["score"]); wedge(cx, cy, r, a0, a1, col(m))
        chk.append((0.5 * r * r * sweep) / m["score"])
        # score inside the wedge
        rr = r * 0.63; z = min(58 if m["score"] > 90 else 46, r * 0.21 + 4) * (0.82 if fan else 1)
        T(cx + rr * math.cos(am), cy + rr * math.sin(am) + z * 0.35, sc(m["score"]), z, FN, on(col(m)), "middle")
        # name + rank outside the 100 ring
        lx, ly = cx + (Rm + 22) * math.cos(am), cy + (Rm + 22) * math.sin(am); c = math.cos(am); anc = "start" if c > 0.3 else "end" if c < -0.3 else "middle"
        if fan:
            words = m["name"].split(); anc = "middle"; ly = cy + (Rm + 16) * math.sin(am); lx = cx + (Rm + 16 + (46 if abs(c) > 0.5 else 0)) * math.cos(am)
            T(lx, ly - 40, words[0], ns - 3, FN, INK, anc); T(lx, ly - 18, " ".join(words[1:]), ns - 3, FN, INK, anc); T(lx, ly + 3, f"{ordn(m['rank'])} of {N}", rs - 2, FB, MUT, anc, italic=IT)
        elif anc == "middle": T(lx, ly - 30, m["name"], ns, FN, INK, anc); T(lx, ly - 6, f"{ordn(m['rank'])} of {N}", rs, FB, MUT, anc, italic=IT)
        elif abs(c) > 0.8:       # beside the wheel: name on two lines
            w = m["name"].split(); T(lx, ly - 14, w[0], ns, FN, INK, anc); T(lx, ly + 12, " ".join(w[1:]), ns, FN, INK, anc); T(lx, ly + 36, f"{ordn(m['rank'])} of {N}", rs, FB, MUT, anc, italic=IT)
        else:
            T(lx, ly + 26, m["name"], ns, FN, INK, anc); T(lx, ly + 50, f"{ordn(m['rank'])} of {N}", rs, FB, MUT, anc, italic=IT)
    assert max(chk) / min(chk) < 1.01, chk
    ar = (math.pi + 0.0) if fan else start + 4 * sweep      # ring numbers: fan = along the base line, wheel = on the ray between the two shortest wedges
    if fan:
        for v in (25, 50, 75, 100): T(cx - rad(v), cy + 24, str(v), 15.5, FN, MUT, "middle"); T(cx + rad(v), cy + 24, str(v), 15.5, FN, MUT, "middle")
        T(cx, cy + 24, "0", 15.5, FN, MUT, "middle"); T(cx, cy + 52, "Wedge area = share of the other 138 economies the UK beats", 16, FB, MUT, "middle", italic=IT)
    else:
        for v in (50, 75, 100):
            r = rad(v) - 4; T(cx + r * math.cos(ar) + 2, cy + r * math.sin(ar) + 16, str(v), 15, FN, MUT, "end", halo=True)
        pass      # the subheading says what the wedges show (the note collided with the bottom labels)
    print("area check k:", [round(c, 3) for c in chk], "R", round(Rm, 1))

def chart_hbars(y0, y1):
    """horizontal bars, 0 to 100, best first; rank after the score; tick at the OECD median"""
    n = len(MS); rh = (y1 - y0 - 40) / n; bh = min(rh * 0.42, 64); x0 = L; x1 = Rr - 6; k = (x1 - x0) / 100; ns = min(27, rh * 0.2 + 8)
    for v in (0, 25, 50, 75, 100): LN(x0 + v * k, y0, x0 + v * k, y1 - 30, S["grid"], 1.3, None if v == 0 else "2 7"); T(x0 + v * k, y1 - 6, str(v), 16, FN, MUT, "start" if v == 0 else "end" if v == 100 else "middle")
    for i, m in enumerate(MS):
        y = y0 + i * rh + 8; T(x0, y + ns, m["name"], ns, FN, INK); by = y + ns + 12
        R(x0, by, 100 * k, bh, mix(S["c_rest"], S["panel"] or BG, 0.6), S["radius"]); R(x0, by, m["score"] * k, bh, col(m), S["radius"])
        z = min(34, bh * 0.62); inside = m["score"] > 30
        T(x0 + m["score"] * k - 12, by + bh / 2 + z * 0.35, sc(m["score"]), z, FN, on(col(m)), "end")
        rt = f"{ordn(m['rank'])} of {N}"; T(x1, y + ns, rt, ns - 4, FB, MUT, "end", italic=IT)
        if S["median"]:
            mx = x0 + m["median"] * k; LN(mx, by - 5, mx, by + bh + 5, INK, 2.6)
            if i == 0: T(mx, by + bh + 22, f"OECD median", 14.5, FB, MUT, "middle", italic=IT)

def chart_cols(y0, y1):
    """columns from zero on one 0-100 scale, best first, score on top, name and rank underneath"""
    n = len(MS); base = y1 - 86; top = y0 + 46; x0 = L + 46; x1 = Rr; sw = (x1 - x0) / n; cw = sw * 0.62; k = (base - top) / 100
    for v in (0, 25, 50, 75, 100):
        if v: LN(x0, base - v * k, x1, base - v * k, S["grid"], 1.3, "2 7")
        T(x0 - 10, base - v * k + 6, str(v), 16, FN, MUT, "end")
    for i, m in enumerate(MS):
        x = x0 + i * sw + (sw - cw) / 2; h = m["score"] * k; R(x, base - h, cw, h, col(m), S["radius"])
        T(x + cw / 2, base - h - 12, sc(m["score"]), 34, FN, INK, "middle")
        w = m["name"].split(); h2 = max(1, len(w) // 2); a1, a2 = " ".join(w[:h2]), " ".join(w[h2:]); lz = 19.5
        while max(tw(a1, FN[0], FN[1], lz), tw(a2, FN[0], FN[1], lz)) > sw - 8: lz -= 0.5
        T(x + cw / 2, base + 30, a1, lz, FN, INK, "middle"); T(x + cw / 2, base + 53, a2, lz, FN, INK, "middle")
        T(x + cw / 2, base + 76, f"{ordn(m['rank'])} of {N}", 16.5, FB, MUT, "middle", italic=IT)
        if S["median"]:
            my = base - m["median"] * k; LN(x - 8, my, x + cw + 8, my, INK, 2.4, "5 4")
            if i == n - 1: T(x + cw + 8, my - 8, "OECD median", 14.5, FB, MUT, "end", italic=IT)
    R(x0, base, x1 - x0, 2.6, INK)

def chart_strip(y0, y1):
    """dot strip plot: one row per measure, every OECD country a grey dot at its score, the UK large in colour"""
    n = len(MS); rh = (y1 - y0 - 58) / n; x0 = L + 14; x1 = Rr - 18; k = (x1 - x0) / 100; ns = min(25, rh * 0.2 + 8); rr = min(8.5, rh * 0.075)
    for v in (0, 25, 50, 75, 100): LN(x0 + v * k, y0 + 4, x0 + v * k, y1 - 50, S["grid"], 1.3, "2 7"); T(x0 + v * k, y1 - 26, str(v), 16, FN, MUT, "middle")
    T((x0 + x1) / 2, y1 - 2, f"Score out of 100 · each dot is one of the {N} OECD countries", 15.5, FB, MUT, "middle", italic=IT)
    for i, m in enumerate(MS):
        y = y0 + i * rh + 6; T(L, y + ns, m["name"], ns, FN, INK); T(Rr, y + ns, f"{ordn(m['rank'])} of {N}", ns - 4, FB, MUT, "end", italic=IT)
        cy = y + ns + rh * 0.36; LN(x0, cy, x1, cy, S["grid"], 1.6); allv = list(m["all"]); allv.remove(m["score"])
        for v in allv: out.append(f'<circle cx="{x0 + v * k:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{S["c_rest"]}" stroke="{S["panel"] or BG}" stroke-width="1.2"/>')
        ux = x0 + m["score"] * k; out.append(f'<circle cx="{ux:.1f}" cy="{cy:.1f}" r="{rr * 2.1:.1f}" fill="{col(m)}" stroke="{S["panel"] or BG}" stroke-width="2.5"/>')
        T(ux, cy + rr * 2.1 + 24, f"UK {sc(m['score'])}", 20, FN, col(m) if col(m) != S["c_rest"] else INK, "end" if m["score"] > 92 else "middle", halo=True)

def chart_ranks(y0, y1):
    """rank ladder: one row per measure, 38 squares from 1st to 38th, the UK's place filled; score at the right"""
    n = len(MS); rh = (y1 - y0 - 30) / n; x0 = L; x1 = Rr - 92; cw = (x1 - x0) / N; sq = cw - 3; ns = min(25, rh * 0.2 + 8)
    for i, m in enumerate(MS):
        y = y0 + i * rh + 6; T(L, y + ns, m["name"], ns, FN, INK); by = y + ns + 16
        for j in range(N):
            me = j + 1 == m["rank"]; R(x0 + j * cw, by - (sq * 0.35 if me else 0), sq, sq * (1.7 if me else 1), col(m) if me else S["c_rest"], S["radius"] and 3)
        ux = x0 + (m["rank"] - 0.5) * cw - 1.5; T(ux, by + sq + 30, f"UK: {ordn(m['rank'])}", 19, FN, INK, "start" if m["rank"] < 4 else "end" if m["rank"] > 35 else "middle")
        T(Rr, by + sq * 0.5 + 12, sc(m["score"]), 36, FN, col(m), "end")
        if i == 0: T(Rr, y + ns - 4, "score / 100", 14.5, FB, MUT, "end", italic=IT)
    T(x0, y1 - 2, "1st (best)", 15.5, FB, MUT, italic=IT); T(x1 - 3, y1 - 2, f"{N}th", 15.5, FB, MUT, "end", italic=IT)
    T((x0 + x1) / 2, y1 - 2, f"each square = one place among the {N} OECD countries", 15.5, FB, MUT, "middle", italic=IT)

def band(r):      # rank bands, good to bad across all 139 places (fifths)
    c = S.get("bands", ["#2E8F6C", "#B5D9CB", "#F5E3B5", "#EFA9A3", "#D94437"]); return c[min(4, (r - 1) * 5 // N)]
def chart_rankstrip(y0, y1):
    """rank strip: one row per area, 139 places from 1st (best, left) to 139th (worst, right), the UK's place large; colour = fifth of the field"""
    rows = ([{"name": "Overall", "rank": D["overall"]["rank"], "note": "all seven areas together"}] if S.get("overall_row", True) else []) + MS; n = len(rows)
    rh = (y1 - y0 - 74) / n; ur = S.get("uk_px", 19); x0 = L + ur; x1 = Rr - 6; k = (x1 - x0) / (N - 1); ns = min(26, rh * 0.21 + 6); rr = min(2.6, k * 0.39)
    for i, m in enumerate(rows):
        y = y0 + i * rh + 4; b = band(m["rank"]); nm = m["name"]; T(L, y + ns, nm, ns, FN, INK)
        nt = m.get("note") if S.get("notes", True) else None
        if nt: T(L + tw(nm, FN[0], FN[1], ns) + 12, y + ns, f"({nt})", ns - 7, FB, MUT, italic=IT)
        cy = y + ns + rh * 0.40
        out.append(f'<line x1="{x0:.1f}" y1="{cy:.1f}" x2="{x1:.1f}" y2="{cy:.1f}" stroke="{S["grid"]}" stroke-width="1"/>')
        for r in range(1, N + 1):
            if r != m["rank"]: out.append(f'<circle cx="{x0 + (r - 1) * k:.2f}" cy="{cy:.1f}" r="{rr:.2f}" fill="{mix(band(r), S["panel"] or BG, S.get("pale", 0))}"/>')
        ux = x0 + (m["rank"] - 1) * k; out.append(f'<circle cx="{ux:.1f}" cy="{cy:.1f}" r="{ur:.1f}" fill="{S.get("uk_col") or b}" stroke="{S["panel"] or BG}" stroke-width="3"/>')
        T(ux, cy + ur * 0.36, str(m["rank"]), ur * 1.0, FN, on(S.get("uk_col") or b), "middle")
        T(ux + ur + 10, cy + 7, f"UK: {ordn(m['rank'])}", 20, FN, INK, halo=True)
        if i == 0 and n > 1 and S.get("overall_row", True): LN(L, y + rh - 4, Rr, y + rh - 4, S["grid"], 1.4)
    ay = y1 - 36
    for r in S.get("ticks", (1, 25, 50, 75, 100, 125, 139)): T(Rr if r == N else x0 + (r - 1) * k, ay, ordn(r), 16, FN, MUT, "end" if r == N else "middle")
    T(L, y1 - 4, "Best", 17, FN, band(1)); T(Rr, y1 - 4, "Worst", 17, FN, band(N), "end")
    T(W / 2, y1 - 4, f"each dot = one place among the {N} economies", 15, FB, MUT, "middle", italic=IT)

def chart_bignum(y0, y1):
    """short table to make a point: one tile per area, the UK's rank large, best first; colour = top ten / 11-20 / below 20"""
    rows = [{"name": "Overall", "rank": D["overall"]["rank"], "note": "all seven areas together"}] + MS; n = len(rows); cols = 2; rws = (n + 1) // 2
    gw = 26; tw_ = (Rr - L - gw) / cols; th = (y1 - y0 - gw * (rws - 1) - 30) / rws
    for i, m in enumerate(rows):
        x = L + (i % cols) * (tw_ + gw); y = y0 + (i // cols) * (th + gw); c = S["c_top"] if i == 0 and S.get("overall_ink") is None else col(m)
        if i == 0: c = S.get("overall_col", INK)
        R(x, y, tw_, th, mix(c, S["panel"] or BG, 0.86), S["radius"]); R(x, y, 8, th, c)
        z = min(th * 0.5, 110); T(x + 30, y + th * 0.5 + z * 0.36, ordn(m["rank"]), z, FT, c)
        nx = x + 30 + tw(ordn(m["rank"]), FT[0], FT[1], z) + 20; ws = m["name"].split(); nz = 22
        l1, l2 = (m["name"], "") if tw(m["name"], FN[0], FN[1], nz) < x + tw_ - nx - 14 else (" ".join(ws[:2]), " ".join(ws[2:]))
        T(nx, y + th * 0.5 - (6 if l2 else -8), l1, nz, FN, INK); 
        if l2: T(nx, y + th * 0.5 + 20, l2, nz, FN, INK)
    T(L, y1 - 2, f"Rank among {N} economies · 1st = best", 16, FB, MUT, italic=IT)

CH = {"wheel": chart_polar, "fan": lambda a, b: chart_polar(a, b, fan=True), "hbars": chart_hbars, "cols": chart_cols, "strip": chart_strip, "ranks": chart_ranks, "rankstrip": chart_rankstrip, "bignum": chart_bignum}

if S["layout"] == "chart first":      # chart on top, then one-line headline + subheading + source; logo in a top corner (feedback 7 Dec 20:30-21:40)
    lg = S["logo"]; S["footer"] = "source"
    if lg == "full": out.append(te_logo.lockup(Rr, B - 8, S["logo_h"]))
    elif lg == "text": out.append(te_logo.logo(Rr, B - 10, S["logo_h"] * 1.2, mark=False))
ftop = draw_footer(H - B)
if S["layout"] == "chart first":
    S["take_pos"] = "none"; hb = title_block(0, measure=True); ty = ftop - 40 - hb; title_block(ty); ca, cb = B + (30 if S["logo"] != "none" else -6), ty - 40
else:
    y = title_block(B if S["show_title"] or S["show_sub"] else B - 20); bottom = ftop - 24
    if S["take_pos"] == "chart" and S["takeaway"]:
        s2 = 25
        while tw(S["takeaway"], FN[0], FN[1], s2) > Rr - L: s2 -= 0.5
        T(L, bottom, S["takeaway"], s2, FN); bottom -= s2 + 22
    ca, cb = y + 16, bottom
if S["panel"]: R(L - 18, ca - 6, Rr - L + 36, cb - ca + 12, S["panel"], 10)
CH[S["form"]](ca, cb)
out.append("</svg>"); open(sys.argv[2], "w").write("\n".join(out))
print("ok", sys.argv[2], "|", [(m["name"], m["score"], m["rank"]) for m in MS])
