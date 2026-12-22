#!/usr/bin/env python3
"""Shared parts of the three FLAG series (user 17 Dec 2026): rankflags (ranked flag bars), flagscale (flags to scale + key),
flagpath (same-size flags joined by a dotted arrow path). Flags: scripts/assets/flags/<iso2>.svg (flag-icons, MIT).
Everything is on the tuned palette (te_palette), headline = approved font (te_headline) + approved headline bar (te_headbar),
footer = one of the four fixed footers (te_footer), real TE logo. 1080x1350.
DATA shared by all three: "title": ["ONE line"] (DEFAULT, user 18 Dec 2026: one line leaves more room for the visual; two lines
  ["line 1", "line 2"] only when the headline really cannot be said in one - head() prints a warning), "sub": "...", "source": "Source: ...", "ask": "Where does your country rank?"
  (optional bold question above the footer, the comment hook), "rows": [{"code": "gb", "name": "United Kingdom", "value": 5.1,
  "label": "$1.23tn" (optional, else prefix/decimals/unit), "fact": "Top export: gold" (optional)}], "prefix", "unit", "decimals"."""
import sys, os, json, base64, subprocess, html, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import te_palette as P, te_headbar as HB
from te_footer import footer, pick as fpick
from te_headline import pick as hpick
from PIL import ImageFont
FL = os.path.join(HERE, "assets", "flags"); W, H = 1080, 1350; BG = "#FAF8F0"; INK, GREY = P.INK, P.GREY; EDGE = "#B9B1A1"
E = lambda t: html.escape(str(t), quote=False)
_fc = {}
def font(weight=600, size=19, fam="Inter"):
    k = (fam, weight)
    if k not in _fc: _fc[k] = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={ {400: 80, 500: 100, 600: 180, 700: 200, 800: 205}.get(weight, 80)}"], capture_output=True, text=True).stdout
    return ImageFont.truetype(_fc[k], size)
def tw(t, size, weight=600): return font(weight, 100).getlength(t) * size / 100
def load(path):
    D = json.load(open(path)); bad = [r.get("code") for r in D["rows"] if not os.path.exists(os.path.join(FL, str(r.get("code")) + ".svg"))]
    if bad: print("no flag for:", bad); sys.exit(4)
    D["rows"] = sorted(D["rows"], key=lambda r: r["value"] if D.get("reverse") else -r["value"])
    for r in D["rows"]: r.setdefault("label", f'{D.get("prefix", "")}{r["value"]:,.{D.get("decimals", 1)}f}{D.get("unit", "")}')
    return D
def png64(code, w=640): return base64.b64encode(subprocess.run(["rsvg-convert", "-w", str(w), os.path.join(FL, code + ".svg")], capture_output=True, check=True).stdout).decode()
def flag(code, x, y, w, h=None, key="f", align="xMidYMid", rx=3):
    """a flag picture; h=None keeps 4:3, else the flag is cropped to cover w x h"""
    h = h or w * .75; cid = f"{key}{code}{int(x)}{int(y)}"
    return (f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}"/></clipPath>'
            f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" preserveAspectRatio="{align} slice" clip-path="url(#{cid})" href="data:image/png;base64,{png64(code, max(96, int(w * 3)))}"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="none" stroke="{EDGE}" stroke-width="1"/>')
def T(x, y, s, size, fill=INK, wt=400, fam="Inter", anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" font-weight="{wt}" fill="{fill}" text-anchor="{anchor}">{E(s)}</text>'
def dot(cx, cy, r, n, ring=False):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{INK}"' + (f' stroke="{BG}" stroke-width="2"' if ring else "") + "/>"
            + T(cx, cy + r * .38, n, round(r * 1.12, 1), "#FFFFFF", 700, anchor="middle"))
def head(series, D, M):
    """headline (approved font, shrunk to fit) + approved headline bar + grey subheading; returns svg, y under the subheading"""
    lines = D["title"] if isinstance(D["title"], list) else [D["title"]]; path, fam = hpick(series, D.get("date"))
    shape = D.get("bar") or HB.pick(series, len(lines), D.get("date")); s = HB.spec(shape); o = []; y = 58; x = M
    if s["kind"] == "top": o.append(HB.svg(shape, M, y)); y += s["t"] + s["gap"]
    else: x = M + s["t"] + s["gap"]
    size = 60; f = ImageFont.truetype(path, 100)
    while size > 40 and max(f.getlength(l) for l in lines) * size / 100 > W - M - x: size -= 1
    if len(lines) > 1: print('note: two-line headline - one line is the default for the flag series (use two only if really needed)')
    lh = size * 1.14; y0 = y
    for i, l in enumerate(lines): o.append(T(x, y + size * .82 + i * lh, l, size, INK, 700 if fam in ("PT Serif", "Liberation Serif", "Frank Ruhl Libre", "Libre Caslon Text") else 400, fam))
    yb = y + lh * len(lines)
    if s["kind"] == "left": o.append(HB.svg(shape, M, y0 + 6, yb - 8))
    o.append(T(x, yb + 30, D["sub"], 25, GREY)); return "".join(o), yb + 30
def foot(series, D, M):
    """one of the four fixed footers + the optional bold question above it; returns svg, y the chart must stay above"""
    svg, top = footer(D.get("footer") or fpick(series, D.get("date")), M, W - M, H - 40, D["source"], bleed_right=W)
    if D.get("ask"): svg += T(M, top - 20, D["ask"], 27, INK, 700); top -= 62
    return svg, top
def save(body, out):
    open(out + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), out + ".svg", "-o", out + ".png"], check=True); print("ok", out + ".png")
