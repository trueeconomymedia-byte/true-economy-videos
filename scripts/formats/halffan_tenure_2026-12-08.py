#!/usr/bin/env python3
"""Half fan (and its look options / drafts): households in England by tenure, 2025-26 (MHCLG English Housing Survey, 26 Nov 2026).
  python3 halffan_tenure_2026-12-08.py OUT.svg [spec.json]
Forms: "fan" (half ring, ANGLE = share of 180 deg, drawn from household numbers), "donut", "bars", "stack" (100% bar), "waffle" (252 squares = 100,000 households each).
Labels print the published rounded percentages and household numbers."""
import sys, math, json, glob, os, re
sys.path.insert(0, "/tmp/tev/scripts")
from te_logo import logo
from PIL import ImageFont

# name, households (millions), published share %, key
D = [("Own outright", 8.9, 35, "own"), ("Own with a mortgage", 7.4, 29, "mort"), ("Rent privately", 4.8, 19, "priv"), ("Rent from a council or housing association", 4.1, 16, "soc")]
TOT = sum(d[1] for d in D)
SHORT = {"own": "Own outright", "mort": "Mortgage", "priv": "Private rent", "soc": "Social rent"}
S = {"W": 1080, "H": 1350, "B": 64, "bg": "#FBF9F0", "ink": "#141414", "muted": "#5A554B",
     "tfont": "Liberation Serif", "tweight": 700, "bfont": "Lora", "bweight": 600, "nweight": 700, "italic_sub": True,
     "col": {"own": "#249972", "mort": "#3670D0", "priv": "#F0C33A", "soc": "#22387F"},
     "form": "fan", "header": "two", "align": "left", "tsize": 64,
     "title": ["More English homes are owned", "outright than with a mortgage"],
     "sub": "Households in England by tenure, 2025-26, share of all households",
     "key": None,
     "take": "Outright owners are the biggest group: 8.9 million households.", "take_pos": "bottom",
     "src": ["Source: MHCLG, English Housing Survey 2025-26 headline findings, 26 Nov 2026",
             "Angles drawn from household numbers; percentages as published (rounded)"],
     "logo": "br", "logo_h": 68, "device": "plain", "hl": None, "hl_mode": "none", "accent": "#141414",
     "kicker": "Housing", "gap_chart": 30, "sep": 4, "radius": 0, "hero": None, "legend": "below",
     "hole": 0.50, "labels": "out", "centre": True,
     "names": {"Own with a mortgage": ["Own with", "a mortgage"], "Rent from a council or housing association": ["Rent from council or", "housing association"]}}
if len(sys.argv) > 2: S.update(json.load(open(sys.argv[2])))
W, H, B = S["W"], S["H"], S["B"]; INK, MUT, BG = S["ink"], S["muted"], S["bg"]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']

# ---------- text ----------
_FF = {}
def _file(fam):
    if fam in _FF: return _FF[fam]
    if fam == "Liberation Serif": _FF[fam] = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"; return _FF[fam]
    key = re.sub(r"[^a-z0-9]", "", fam.lower()); hit = None
    for p in glob.glob(os.path.expanduser("~/.fonts/kits/*.ttf")) + glob.glob(os.path.expanduser("~/.fonts/fam/*Bold.ttf")) + glob.glob("/usr/share/fonts/truetype/google-fonts/*.ttf") + glob.glob("/tmp/tev/scripts/assets/fonts/*.ttf") + glob.glob("/usr/share/fonts/truetype/liberation/*.ttf"):
        b = re.sub(r"[^a-z0-9]", "", os.path.basename(p).lower())
        if b.startswith(key) and "italic" not in b: hit = p; break
    _FF[fam] = hit; return hit
def tw(s, size, fam=None, weight=700):
    fam = fam or S["bfont"]; p = _file(fam)
    if not p: return len(s) * size * 0.57
    try:
        f = ImageFont.truetype(p, 200)
        try:
            ax = f.get_variation_axes(); f.set_variation_by_axes([min(max(weight, a["minimum"]), a["maximum"]) if a["name"] in (b"Weight", "Weight") else a["default"] for a in ax])
            k = 1.0
        except Exception: k = 1.0 if ("Bold" in p or weight < 600) else 1.05
        return f.getlength(s) * size / 200 * k
    except Exception: return len(s) * size * 0.57
def fit(s, size, maxw, fam=None, weight=700, lo=10):
    while size > lo and tw(s, size, fam, weight) > maxw: size -= 1
    return size
def T(x, y, s, size, weight=None, fill=None, anchor="start", italic=False, fam=None):
    s = s.replace("&", "&amp;")
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam or S["bfont"]}" font-size="{size:.1f}" font-weight="{weight or S["bweight"]}" fill="{fill or INK}" text-anchor="{anchor}"'
               + (' font-style="italic"' if italic else '') + f'>{s}</text>')
def lum(h): r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return 0.2126 * r + 0.7152 * g + 0.0722 * b
def on(h): return "#FFFFFF" if lum(h) < 0.52 else S.get("on_light", "#141414")
def pv(v): return f"{v:.1f}%"
COL = S["col"]
CW = W - 2 * B; AX = {"left": B, "centre": W / 2}[S["align"]]; ANC = {"left": "start", "centre": "middle"}[S["align"]]

def te_logo(right_x, top_y, h):
    """logo: circle + words, or (logo_mark False) just the words 'True / Economy' stacked and LEFT-aligned, block ending at right_x (user 8 Dec 2026)."""
    if S.get("logo_mark", True): return logo(right_x, top_y, h)
    ts = h * 0.86 / (0.655 + 0.98); lh = ts * 0.98; y1 = top_y + h * 0.07 + 0.655 * ts; x = right_x - tw("Economy", ts, "Lora", 700)
    mark = ""
    if S.get("logo_te"):   # user 8 Dec 2026: the black TE lettering from the logo beside the words, as tall as the word block
        import base64
        from PIL import Image as _I
        mp = "/tmp/tev/scripts/assets/te_mark_black.png"; mw, mh = _I.open(mp).size
        bh = 0.655 * ts + lh; bw = bh * mw / mh; my = y1 - 0.655 * ts
        if S.get("logo_fit_desc"):   # user 8 Dec 2026: words a little smaller, so cap top of True to the bottom of the y in Economy spans the TE height
            ts = bh / (0.70 + 0.98 + 0.27); lh = ts * 0.98; y1 = my + 0.70 * ts; x = right_x - tw("Economy", ts, "Lora", 700)
        mx = x - S.get("logo_te_gap", 0.22) * bh - bw
        mark = f'<image x="{mx:.1f}" y="{my + S.get("logo_te_dy", 0) * bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" href="data:image/png;base64,{base64.b64encode(open(mp, "rb").read()).decode()}"/>'
        if S.get("logo_rule"):       # user 8 Dec 2026: try an underline under the whole logo
            ry = my + bh + S.get("logo_rule_gap", 0.20) * bh
            rx0 = S["B"] if S.get("logo_rule_full") else mx
            mark += f'<rect x="{rx0:.1f}" y="{ry:.1f}" width="{right_x - rx0:.1f}" height="{S.get("logo_rule_w", 2.4):.1f}" fill="#141414"/>'
    return (f'<g>{mark}<text x="{x:.1f}" y="{y1:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="#141414">True</text>'
            f'<text x="{x:.1f}" y="{y1 + lh:.1f}" font-family="Lora" font-weight="700" font-size="{ts:.1f}" fill="#141414">Economy</text></g>')

# ---------- header / footer ----------
def title_lines(lines, ts, y, maxw):
    ts = min(fit(l, ts, maxw, S["tfont"], S["tweight"]) for l in lines)
    y += ts * 0.76
    for l in lines:
        x0 = AX if ANC == "start" else AX - tw(l, ts, S["tfont"], S["tweight"]) / 2
        if S["hl"] and S["hl"] in l and S["hl_mode"] in ("marker", "color"):
            pre, word = l.split(S["hl"])[0], S["hl"]; xa = x0 + tw(pre, ts, S["tfont"], S["tweight"]); ww = tw(word, ts, S["tfont"], S["tweight"])
            if S["hl_mode"] == "marker":
                out.append(f'<rect x="{xa - 5:.1f}" y="{y - ts * 0.42:.1f}" width="{ww + 10:.1f}" height="{ts * 0.50:.1f}" fill="{S["accent"]}"/>')
                T(x0, y, l, ts, S["tweight"], INK, "start", fam=S["tfont"])
            else:
                post = l.split(S["hl"], 1)[1]
                out.append(f'<text x="{x0:.1f}" y="{y:.1f}" font-family="{S["tfont"]}" font-size="{ts}" font-weight="{S["tweight"]}" fill="{INK}">{pre}<tspan fill="{S["accent"]}">{word}</tspan>{post}</text>')
        else: T(x0, y, l, ts, S["tweight"], INK, "start", fam=S["tfont"])
        y += ts * 1.13
    return y - ts * 1.13, ts

top = B; bot = H - B; lh = S["logo_h"]; logo_w = lh * 2.75
if S["header"] != "chartfirst":
    y = B
    if S["device"] == "shortbar": out.append(f'<rect x="{B}" y="{B}" width="64" height="9" fill="{INK}"/>'); y += 30
    if S["device"] == "redrule": out.append(f'<rect x="{B}" y="{B}" width="{CW}" height="4" fill="{S["accent"]}"/><rect x="{B}" y="{B}" width="56" height="14" fill="{S["accent"]}"/>'); y += 36
    if S["device"] == "kicker": T(AX, y + 20, S["kicker"], 22, 700, S["accent"], ANC); y += 40
    maxw = CW - (logo_w + 24 if S["logo"] == "tr" else 0)
    y, ts = title_lines(S["title"], S["tsize"], y, maxw)
    if S["device"] == "goldrule": y += 22; out.append(f'<rect x="{B}" y="{y}" width="{CW}" height="3" fill="{S["accent"]}"/>'); y += 4
    if S["header"] != "minimal" and S["sub"]:
        ss = fit(S["sub"], 25, CW, S["bfont"], 500); y += ss + 22; T(AX, y, S["sub"], ss, 500, MUT, ANC, italic=S["italic_sub"])
    if S["take"] and S["take_pos"] == "top":
        s2 = fit(S["take"], 28, CW, S["bfont"], 700); y += s2 + 20; T(AX, y, S["take"], s2, 700, INK, ANC)
    if S["key"]:
        ks = fit(S["key"], 21, CW, S["bfont"], 600); y += ks + 22; T(AX, y, S["key"], ks, 600, INK, ANC)
    top = y + S["gap_chart"]
    # footer
    FV = S.get("footer")
    if FV:   # footer variations (user 8 Dec 2026): one short source line + the TE lockup, arranged differently
        import te_logo as _tl
        h = 0.86 * lh; LW = _tl.lockup_width(h); src = S["src"][0]; ss = S.get("src_size", 15); ink = INK; R = W - B
        if FV == "rule_above":        # thin full-width line ABOVE the footer row; source left and logo right under it
            g_ = S.get("rule_gap", 22); ytop = H - B - h; out.append(f'<rect x="{B}" y="{ytop - g_:.1f}" width="{CW}" height="2.4" fill="{ink}"/>')
            out.append(_tl.lockup(R, ytop + 6, h)); T(B, ytop + 6 + h * 0.70 / 1.95 + h * 0.98 / 1.95, src, fit(src, ss, CW - LW - 30, S["bfont"], 500), 500, MUT)
            bot = ytop - g_ - 30
        elif FV == "centred":         # logo centred at the bottom, the source centred above it
            ytop = H - B - h; out.append(_tl.lockup(W / 2 + LW / 2, ytop, h))
            T(W / 2, ytop - 22, src, fit(src, ss, CW, S["bfont"], 500), 500, MUT, "middle"); bot = ytop - 22 - ss - 30
        elif FV == "corners":         # no line: source bottom left on the same baseline as "Economy", logo bottom right
            ytop = H - B - h; out.append(_tl.lockup(R, ytop, h)); by = ytop + (0.70 + 0.98) * h / 1.95
            T(B, by, src, fit(src, ss, CW - LW - 30, S["bfont"], 500), 500, MUT); bot = ytop - 30
        elif FV == "band":            # full-bleed tinted band across the bottom; source left, logo right, centred in the band
            bh_ = h + 2 * 30; y0_ = H - bh_; out.append(f'<rect x="0" y="{y0_:.1f}" width="{W}" height="{bh_:.1f}" fill="{S.get("band", "#EFE9DA")}"/>')
            out.append(_tl.lockup(R, y0_ + 30, h)); T(B, y0_ + bh_ / 2 + ss * 0.35, src, fit(src, ss, CW - LW - 30, S["bfont"], 500), 500, MUT); bot = y0_ - 28
        elif FV == "divider":         # source right-aligned against a thin vertical divider, logo right of it
            ytop = H - B - h; out.append(_tl.lockup(R, ytop, h)); dx = R - LW - 22
            out.append(f'<rect x="{dx:.1f}" y="{ytop - 0.08 * h:.1f}" width="2" height="{h * 1.05:.1f}" fill="{ink}"/>')
            if S.get("src_left"): T(B, ytop + h * 0.55, src, fit(src, ss, dx - 30 - B, S["bfont"], 500), 500, MUT)
            else: T(dx - 18, ytop + h * 0.55, src, fit(src, ss, dx - 18 - B, S["bfont"], 500), 500, MUT, "end")
            bot = ytop - 30
        elif FV == "bookends":        # thin full-width lines above AND below the footer row
            ytop = H - B - h - 16; out.append(f'<rect x="{B}" y="{ytop - 18:.1f}" width="{CW}" height="1.6" fill="{ink}"/>')
            out.append(f'<rect x="{B}" y="{ytop + h + 16:.1f}" width="{CW}" height="1.6" fill="{ink}"/>')
            out.append(_tl.lockup(R, ytop, h)); T(B, ytop + h * 0.62, src, fit(src, ss, CW - LW - 30, S["bfont"], 500), 500, MUT); bot = ytop - 18 - 30
        elif FV in ("logo_underline", "logo_underline_bleed"):   # a line under the logo only, or under it and running off the right edge
            ytop = H - B - h - 12; out.append(_tl.lockup(R, ytop, h)); ly = ytop + h + 9
            x0_ = R - LW - 0.0; x1_ = W if FV == "logo_underline_bleed" else R
            out.append(f'<rect x="{x0_:.1f}" y="{ly:.1f}" width="{x1_ - x0_:.1f}" height="2.4" fill="{ink}"/>')
            T(B, ytop + (0.70 + 0.98) * h / 1.95, src, fit(src, ss, CW - LW - 30, S["bfont"], 500), 500, MUT); bot = ytop - 30
        sy = None
    if FV: pass
    else:
     sy = S.get("src_y", H - B - 4); sp = S.get("src_pitch", 23)
     for i, l in enumerate(reversed(S["src"])):
        s3 = fit(l, S.get("src_size", 16.5), CW - (logo_w + 20 if S["logo"] == "br" else 0), S["bfont"], 500); T(B, sy - i * sp, l, s3, 500, MUT, italic=S["italic_sub"])
     bot = sy - (len(S["src"]) - 1) * sp - 30
     if S["take"] and S["take_pos"] == "bottom":
        s2 = fit(S["take"], 29, CW - (logo_w + 20 if S["logo"] == "br" else 0), S["bfont"], 700)
        tx = B if S["logo"] == "br" or ANC == "start" else AX
        T(tx, bot - 14, S["take"], s2, 700, INK, "start" if tx == B else ANC); bot -= 14 + s2 + 18
     if S["logo"] == "br": out.append(te_logo(W - B, H - B - lh + S.get("logo_dy", 0), lh))
     elif S["logo"] == "tr": out.append(te_logo(W - B, B, lh))
else:   # chart first: chart on top, one-line headline + italic subheading + source at the bottom, logo pinned 40 px from a top corner
    sy = H - B - 28
    s3 = fit(S["src"][0] + " · " + S["src"][1] if len(S["src"]) > 1 and tw(S["src"][0] + " · " + S["src"][1], 13, S["bfont"], 500) < CW else S["src"][0], 15, CW, S["bfont"], 500)
    if len(S["src"]) > 1 and tw(S["src"][0] + " · " + S["src"][1], 13, S["bfont"], 500) < CW:
        l = S["src"][0] + " · " + S["src"][1]; T(B, sy, l, fit(l, 15, CW, S["bfont"], 500), 500, MUT, italic=S["italic_sub"])
    else:
        T(B, sy, S["src"][1], 15, 500, MUT, italic=S["italic_sub"]); sy -= 21; T(B, sy, S["src"][0], 15, 500, MUT, italic=S["italic_sub"])
    ss = fit(S["sub"], 25, CW, S["bfont"], 500); y = sy - 64; T(AX, y, S["sub"], ss, 500, MUT, ANC, italic=S["italic_sub"])
    l = " ".join(S["title"]); ts = fit(l, 96, CW, S["tfont"], S["tweight"]); y -= ss + 22
    x0 = AX if ANC == "start" else AX - tw(l, ts, S["tfont"], S["tweight"]) / 2
    T(x0, y, l, ts, S["tweight"], INK, "start", fam=S["tfont"]); bot = y - ts * 0.76 - 64; top = B
    if S["logo"] == "tr": out.append(te_logo(W - 40, 40, lh * 1.05))

X0, X1, Y0, Y1 = B, W - B, top, bot
if "box" in S: X0, X1, Y0, Y1 = [a + b for a, b in zip((X0, X1, Y0, Y1), S["box"])]

# ---------- chart forms ----------
def pv(v): return f"{v}%"
def mm(m): return f"{m:.1f}m"
def ang_parts():
    c = 0.0; res = []
    for name, m, p, key in D:
        a0 = c / TOT; c += m; a1 = c / TOT; res.append((name, m, p, key, a0, a1))
    return res
def P(cx, cy, r, f, sweep=180.0, start=180.0):   # f = fraction along the sweep; half fan runs left (180) over the top to right (0)
    a = math.radians(start - f * sweep); return cx + r * math.cos(a), cy - r * math.sin(a)
def ring_seg(cx, cy, R, r, f0, f1, sweep=180.0, start=180.0, col="#000"):
    n = max(8, int(60 * (f1 - f0) * sweep / 180)); pts = [P(cx, cy, R, f0 + (f1 - f0) * i / n, sweep, start) for i in range(n + 1)]
    pts += [P(cx, cy, r, f1 - (f1 - f0) * i / n, sweep, start) for i in range(n + 1)]
    out.append('<path d="M' + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + f' Z" fill="{col}"/>')
def lblock(x, y, anc, name, m, p, vs, ns, fc=None):
    fc = fc or INK; T(x, y + vs * 0.78, pv(p), vs, S["nweight"], fc, anc)
    lines = S.get("names", {}).get(name, [name]) if isinstance(S.get("names", {}).get(name), list) else [S.get("names", {}).get(name, name)]
    yy = y + vs + 6
    for l in lines: yy += ns * 1.08; T(x, yy, l, ns, S["bweight"], fc, anc)
    yy += ns * 1.12; T(x, yy, f"{mm(m)} households", ns * 0.86, 500, MUT if fc == INK else fc, anc, italic=S["italic_sub"])
    return yy + 6
def lsize(name, m, p, vs, ns):
    lines = S.get("names", {}).get(name, [name]); lines = lines if isinstance(lines, list) else [lines]
    w = max([tw(pv(p), vs, None, S["nweight"])] + [tw(l, ns, None, S["bweight"]) for l in lines] + [tw(f"{mm(m)} households", ns * 0.86, None, 500)])
    return w, vs + 6 + len(lines) * ns * 1.08 + ns * 1.12 + 6

def fan(x0, y0, x1, y1):
    parts = ang_parts(); vs, ns = S.get("vs", 62), S.get("ns", 25); hole = S["hole"]
    # label rule: parts whose middle is within 40 deg of the baseline get their label BELOW the baseline under the band;
    # the others sit outside the ring on a thin leader line along their middle angle.
    def layout(R):
        cx = (x0 + x1) / 2 + S.get("dx", 0); r = R * hole; boxes = []; info = []
        top_needed = 0
        for name, m, p, key, f0, f1 in parts:
            fm = (f0 + f1) / 2; am = 180 - fm * 180; w, hh = lsize(name, m, p, vs, ns)
            if am > 140 or am < 40:     # below the baseline, under the band at that end
                xb = cx - (R + r) / 2 if am > 90 else cx + (R + r) / 2
                info.append((name, m, p, key, f0, f1, "below", xb, w, hh))
            else:
                info.append((name, m, p, key, f0, f1, "out", am, w, hh))
        return cx, r, info
    # choose R: widest ring whose labels stay inside x0..x1 and whose height fits
    best = None
    for R in range(560, 200, -4):
        cx, r, info = layout(R); ok = True; top = 0; below = 0; xs = []
        for it in info:
            if it[6] == "below":
                xb, w, hh = it[7], it[8], it[9]; xs += [xb - w / 2, xb + w / 2]; below = max(below, hh + 26)
            else:
                am = it[7]; w, hh = it[8], it[9]; ca, sa = math.cos(math.radians(am)), math.sin(math.radians(am))
                px, py = cx + (R + 34) * ca, -(R + 34) * sa
                if abs(ca) < 0.35: xs += [px - w / 2, px + w / 2]; top = max(top, -py + hh)
                elif ca > 0: xs += [px + 10, px + 10 + w]; top = max(top, -py + hh / 2)
                else: xs += [px - 10 - w, px - 10]; top = max(top, -py + hh / 2)
        xs += [cx - R, cx + R]
        cen = 0
        if min(xs) < x0 or max(xs) > x1 or top + below + 4 > (y1 - y0): continue
        best = (R, cx, r, info, top, below); break
    R, cx, r, info, top, below = best
    cy = y0 + top + ((y1 - y0) - top - below) / 2 * (0 if S.get("valign") == "top" else 1) if S.get("valign") == "top" else y0 + top + ((y1 - y0) - top - below) / 2
    chk = []
    for name, m, p, key, f0, f1, *_ in info:
        ring_seg(cx, cy, R, r, f0, f1, col=COL[key]); chk.append((f1 - f0) * 180 / m)
    for name, m, p, key, f0, f1, *_ in info[1:]:
        a, b = P(cx, cy, r - 2, f0), P(cx, cy, R + 2, f0); out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{BG}" stroke-width="{S["sep"]}"/>')
    for name, m, p, key, f0, f1, mode, a3, w, hh in info:
        if mode == "below":
            xb = a3; T  # label centred under the band end
            out.append(f'<line x1="{xb:.1f}" y1="{cy + 6:.1f}" x2="{xb:.1f}" y2="{cy + 20:.1f}" stroke="{INK}" stroke-width="1.6"/>')
            lblock(xb, cy + 22, "middle", name, m, p, vs, ns)
        else:
            am = a3; ca, sa = math.cos(math.radians(am)), math.sin(math.radians(am))
            e0 = (cx + (R + 6) * ca, cy - (R + 6) * sa); e1 = (cx + (R + 30) * ca, cy - (R + 30) * sa)
            out.append(f'<line x1="{e0[0]:.1f}" y1="{e0[1]:.1f}" x2="{e1[0]:.1f}" y2="{e1[1]:.1f}" stroke="{INK}" stroke-width="1.6"/>')
            if abs(ca) < 0.35: lblock(e1[0], e1[1] - hh - 2, "middle", name, m, p, vs, ns)
            elif ca > 0:
                out.append(f'<line x1="{e1[0]:.1f}" y1="{e1[1]:.1f}" x2="{e1[0] + 10:.1f}" y2="{e1[1]:.1f}" stroke="{INK}" stroke-width="1.6"/>'); lblock(e1[0] + 14, e1[1] - hh / 2, "start", name, m, p, vs, ns)
            else:
                out.append(f'<line x1="{e1[0]:.1f}" y1="{e1[1]:.1f}" x2="{e1[0] - 10:.1f}" y2="{e1[1]:.1f}" stroke="{INK}" stroke-width="1.6"/>'); lblock(e1[0] - 14, e1[1] - hh / 2, "end", name, m, p, vs, ns)
    if S["centre"]:
        cs = min(r * 0.62, 96); T(cx, cy - 58, "16.3m", cs, S["nweight"], COL["own"] if S.get("centre_col") else INK, "middle")
        T(cx, cy - 18, "own their home", fit("own their home", 28, r * 1.6, None, S["bweight"]), S["bweight"], INK, "middle")
    out.append(f'<line x1="{cx - R - 8:.1f}" y1="{cy + 1:.1f}" x2="{cx + R + 8:.1f}" y2="{cy + 1:.1f}" stroke="{INK}" stroke-width="2"/>')
    print("fan R", R, "r", round(r), "centre", round(cx), round(cy), "deg per million spread %:", round(100 * (max(chk) - min(chk)) / min(chk), 6))
    for it in info: print("  ", it[0], it[2], "%  angle", round((it[5] - it[4]) * 180, 2), "deg")

def donut(x0, y0, x1, y1):
    parts = ang_parts(); vs, ns = S.get("vs", 54), S.get("ns", 23)
    lh = max(lsize(n_, m_, p_, vs, ns)[1] for n_, m_, p_, k_ in D); lw = max(lsize(n_, m_, p_, vs, ns)[0] for n_, m_, p_, k_ in D)
    if S.get("side_labels"):   # every label beside the ring (left or right), so the ring can use the full height
        R = min(((x1 - x0) - 2 * (lw + 64)) / 2, ((y1 - y0) - lh - 40) / 2)
    else: R = min((x1 - x0) * S.get("dw", 0.30), ((y1 - y0) - 2 * (lh + 46)) / 2)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = R * 0.56; chk = []
    if S.get("side_labels"):
        for name, m, p, key, f0, f1 in parts: ring_seg(cx, cy, R, r, f0, f1, 360, 90, COL[key]); chk.append((f1 - f0) / m)
        for name, m, p, key, f0, f1 in parts:
            fm = (f0 + f1) / 2; a = math.radians(90 - fm * 360); ca, sa = math.cos(a), math.sin(a); w, hh = lsize(name, m, p, vs, ns)
            right = ca > 0.3 or (abs(ca) <= 0.3 and sa < 0)
            e0 = (cx + (R + 6) * ca, cy - (R + 6) * sa); e1 = (cx + (R + 26) * ca, cy - (R + 26) * sa)
            xs = cx + (R + 48) * (1 if right else -1)
            out.append(f'<path d="M{e0[0]:.1f},{e0[1]:.1f} L{e1[0]:.1f},{e1[1]:.1f} L{xs:.1f},{e1[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
            ly = min(max(e1[1] - hh / 2, y0), y1 - hh)
            lblock(xs + (8 if right else -8), ly, "start" if right else "end", name, m, p, vs, ns)
        for name, m, p, key, f0, f1 in parts:
            a, b = P(cx, cy, r - 2, f0, 360, 90), P(cx, cy, R + 2, f0, 360, 90); out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{BG}" stroke-width="{S["sep"]}"/>')
        cs = r * 0.5; T(cx, cy + cs * 0.1, "16.3m", cs, S["nweight"], INK, "middle"); T(cx, cy + cs * 0.1 + cs * 0.45, "own their home", fit("own their home", cs * 0.32, r * 1.6, None, S["bweight"]), S["bweight"], INK, "middle")
        print("donut (side labels) R", round(R), "spread %", round(100 * (max(chk) - min(chk)) / min(chk), 6)); return
    for name, m, p, key, f0, f1 in parts:
        ring_seg(cx, cy, R, r, f0, f1, 360, 90, COL[key]); chk.append((f1 - f0) / m)
        fm = (f0 + f1) / 2; a = math.radians(90 - fm * 360); ca, sa = math.cos(a), math.sin(a); w, hh = lsize(name, m, p, vs, ns)
        e0 = (cx + (R + 8) * ca, cy - (R + 8) * sa); e1 = (cx + (R + 40) * ca, cy - (R + 40) * sa)
        out.append(f'<line x1="{e0[0]:.1f}" y1="{e0[1]:.1f}" x2="{e1[0]:.1f}" y2="{e1[1]:.1f}" stroke="{INK}" stroke-width="1.6"/>')
        if abs(ca) < 0.5: lblock(e1[0], e1[1] - hh - 2 if sa > 0 else e1[1] + 4, "middle", name, m, p, vs, ns)
        elif ca > 0: lblock(e1[0] + 8, e1[1] - hh / 2, "start", name, m, p, vs, ns)
        else: lblock(e1[0] - 8, e1[1] - hh / 2, "end", name, m, p, vs, ns)
    for name, m, p, key, f0, f1 in parts:
        a, b = P(cx, cy, r - 2, f0, 360, 90), P(cx, cy, R + 2, f0, 360, 90); out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{BG}" stroke-width="{S["sep"]}"/>')
    cs = r * 0.5; T(cx, cy + cs * 0.1, "16.3m", cs, S["nweight"], INK, "middle"); T(cx, cy + cs * 0.1 + 36, "own their home", fit("own their home", 26, r * 1.6, None, S["bweight"]), S["bweight"], INK, "middle")
    print("donut R", round(R), "spread %", round(100 * (max(chk) - min(chk)) / min(chk), 6))

def bars(x0, y0, x1, y1):
    n = len(D); rh = (y1 - y0) / n; bh = min(rh * 0.5, S.get("bar_h", 86)); ns = S.get("ns", 26); vs = S.get("vs", 40)
    sc = (x1 - x0 - tw("35%", vs, None, S["nweight"]) - 20) / max(d[2] for d in D)
    out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x0:.1f}" y2="{y1:.1f}" stroke="{INK}" stroke-width="2.5"/>')
    for i, (name, m, p, key) in enumerate(D):
        yc = y0 + rh * (i + 0.5); w = p * sc
        T(x0 + 12, yc - bh / 2 - 12, f"{name}  ·  {mm(m)} households", fit(f"{name}  ·  {mm(m)} households", ns, x1 - x0, None, S["bweight"]), S["bweight"], INK)
        out.append(f'<rect x="{x0:.1f}" y="{yc - bh / 2:.1f}" width="{w:.1f}" height="{bh:.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
        T(x0 + w + 12, yc + vs * 0.36, pv(p), vs, S["nweight"], INK)
    print("bars px per point", round(sc, 3))

def stack(x0, y0, x1, y1):   # one 100% bar across, labels above and below alternating
    bh = S.get("bar_h", 150); yc = (y0 + y1) / 2 - bh / 2 + S.get("dy", 0); x = x0; vs, ns = S.get("vs", 56), S.get("ns", 23); W0 = x1 - x0
    for i, (name, m, p, key) in enumerate(D):
        w = W0 * m / TOT; out.append(f'<rect x="{x + 2:.1f}" y="{yc:.1f}" width="{w - 4:.1f}" height="{bh}" rx="{S["radius"]}" fill="{COL[key]}"/>')
        T(x + w / 2, yc + bh / 2 + vs * 0.36, pv(p), vs, S["nweight"], on(COL[key]), "middle"); xm = x + w / 2
        up = i % 2 == 0; lines = S.get("names", {}).get(name, [name]); lines = lines if isinstance(lines, list) else [lines]
        anc = "middle"; xl = min(max(xm, x0 + max(tw(l, ns, None, S["bweight"]) for l in lines) / 2), x1 - max(tw(l, ns, None, S["bweight"]) for l in lines) / 2)
        if up:
            yy = yc - 22 - (len(lines)) * ns * 1.1 - ns
            for j, l in enumerate(lines): T(xl, yy + (j + 1) * ns * 1.1, l, ns, S["bweight"], INK, anc)
            T(xl, yc - 18, f"{mm(m)} households", ns * 0.86, 500, MUT, anc, italic=S["italic_sub"])
        else:
            for j, l in enumerate(lines): T(xl, yc + bh + 18 + (j + 1) * ns * 1.1, l, ns, S["bweight"], INK, anc)
            T(xl, yc + bh + 24 + (len(lines) + 1) * ns * 1.1, f"{mm(m)} households", ns * 0.86, 500, MUT, anc, italic=S["italic_sub"])
        x += w
    own = W0 * 16.3 / TOT
    out.append(f'<path d="M{x0 + 2:.1f},{yc + bh + 150:.1f} v12 H{x0 + own - 2:.1f} v-12" fill="none" stroke="{INK}" stroke-width="1.8"/>') if S.get("bracket") else None
    if S.get("bracket"): T(x0 + own / 2, yc + bh + 196, "16.3 million own their home", 26, S["bweight"], INK, "middle")
    print("stack px per million", round(W0 / TOT, 3))

def waffle(x0, y0, x1, y1):   # 252 squares, one per 100,000 households (exact: 89 + 74 + 48 + 41)
    cnt = [round(d[1] * 10) for d in D]; cols = S.get("wcols", 14); rows = math.ceil(sum(cnt) / cols)
    gw = (x1 - x0) * (0.58 if S["legend"] == "right" else 1.0); gh = (y1 - y0) * (1.0 if S["legend"] == "right" else 0.66)
    cs = min(gw / cols, gh / rows); g = cs * 0.14; ox = x0 + ((x1 - x0) - cs * cols) / 2 if S["legend"] != "right" else x0; oy = y0
    seq = [d[3] for d, c in zip(D, cnt) for _ in range(c)]
    for i, key in enumerate(seq):
        c, rr = i % cols, i // cols
        out.append(f'<rect x="{ox + c * cs + g / 2:.1f}" y="{oy + rr * cs + g / 2:.1f}" width="{cs - g:.1f}" height="{cs - g:.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
    ly0 = oy + rows * cs + 30 if S["legend"] != "right" else y0; lx0 = x0 if S["legend"] != "right" else ox + cols * cs + 36
    n = len(D); rh = ((y1 - ly0) / n) if S["legend"] != "right" else (rows * cs / n); ns = min(26, rh * 0.34)
    for i, (name, m, p, key) in enumerate(D):
        yc = ly0 + rh * (i + 0.5); sq = ns
        out.append(f'<rect x="{lx0:.1f}" y="{yc - sq / 2:.1f}" width="{sq:.1f}" height="{sq:.1f}" rx="{S["radius"]}" fill="{COL[key]}"/>')
        nm = S.get("names", {}).get(name, name); nm = nm if isinstance(nm, str) else " ".join(nm)
        if fit(nm, ns, x1 - lx0 - sq - 150, None, S["bweight"]) < ns * 0.85: nm = SHORT[key]
        T(lx0 + sq + 12, yc + ns * 0.35, nm, fit(nm, ns, x1 - lx0 - sq - 150, None, S["bweight"]), S["bweight"], INK); T(x1, yc + ns * 0.38, f"{pv(p)}  {mm(m)}", ns * 1.05, S["nweight"], INK, "end")
    print("waffle cells", cnt, "sum", sum(cnt), "cols", cols)

f = S["form"]
{"fan": fan, "donut": donut, "bars": bars, "stack": stack, "waffle": waffle}[f](X0, Y0, X1, Y1)
out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(out))
print("ok", sys.argv[1], f"{W}x{H}", "chart box", [round(a) for a in (X0, Y0, X1, Y1)])
