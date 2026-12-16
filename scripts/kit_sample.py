#!/usr/bin/env python3
"""Sample card for the style kits in playbook/league/kits.json (user 6 Dec 2026: 20 curated kits for the no-rules drafts).
Builds the SAME ranked chart in every kit so the looks can be compared, 1080x1350.

  python3 kit_sample.py OUTDIR [kit-id ...]        # one PNG + SVG per kit
  python3 kit_sample.py --sheet OUTDIR SHEET.png [n-from n-to]   # contact sheet (2 columns) from the PNGs in OUTDIR

Fonts: scripts/assets/fonts/kits/*.ttf must be installed (copy to ~/.fonts/kits and fc-cache -f).
This is a SAMPLE builder, never a post: nothing here is uploaded anywhere."""
import os, sys, json, subprocess, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFont
from te_logo import logo
KITS = json.load(open(os.path.join(HERE, "..", "playbook", "league", "kits.json")))["kits"]
if "--raw" not in sys.argv:                      # 16 Dec 2026: show the kits as the drafts now use them (house palette + approved headline font)
    sys.path.insert(0, HERE); from te_palette import house_kit; KITS = [house_kit(k) for k in KITS]
FDIR = os.path.join(HERE, "assets", "fonts", "kits")
W, H = 1080, 1350
DATA = [("ICBC", 7.65, "main"), ("Agricultural Bank", 6.97, "main"), ("China Construction", 6.52, "main"), ("Bank of China", 5.48, "main"),
        ("JPMorgan Chase", 4.42, "second"), ("Bank of America", 3.41, "second"), ("BNP Paribas", 3.28, "third"), ("HSBC", 3.21, "third"),
        ("Crédit Agricole", 3.15, "third"), ("Postal Savings", 2.67, "main")]
GROUPS = [("main", "China"), ("second", "United States"), ("third", "Europe")]
T1, T2a, T2b = "The world's four biggest", "banks are ", "all Chinese"
SUB = "Total assets, US$ trillions, end of 2025"
TAKE = ["China's big four hold $26.6tn,", "more than the next six combined ($20.1tn)"]
SRC = "Source: S&P Global Market Intelligence, largest banks by assets 2026 · end-2025 balance sheets"
FILES = {"Newsreader": "Newsreader[opsz,wght].ttf", "Libre Franklin": "LibreFranklin[wght].ttf", "JetBrains Mono": "JetBrainsMono[wght].ttf",
         "Bricolage Grotesque": "BricolageGrotesque[opsz,wdth,wght].ttf", "Manrope": "Manrope[wght].ttf", "Playfair Display": "PlayfairDisplay[wght].ttf",
         "Lato": {400: "Lato-Regular.ttf", 700: "Lato-Bold.ttf"}, "Gloock": "Gloock-Regular.ttf", "Work Sans": "WorkSans[wght].ttf",
         "Fraunces": "Fraunces[SOFT,WONK,opsz,wght].ttf", "DM Sans": "DMSans[opsz,wght].ttf", "Oswald": "Oswald[wght].ttf",
         "Old Standard TT": {400: "OldStandard-Regular.ttf", 700: "OldStandard-Bold.ttf"}, "Inter": "Inter[opsz,wght].ttf",
         "Space Grotesk": "SpaceGrotesk[wght].ttf", "Barlow Condensed": {500: "BarlowCondensed-Medium.ttf", 700: "BarlowCondensed-Bold.ttf"},
         "IBM Plex Mono": {400: "IBMPlexMono-Regular.ttf", 500: "IBMPlexMono-Medium.ttf", 700: "IBMPlexMono-Bold.ttf"},
         "Instrument Serif": "InstrumentSerif-Regular.ttf", "Domine": "Domine[wght].ttf", "Sora": "Sora[wght].ttf", "DM Serif Display": "DMSerifDisplay-Regular.ttf"}
_twc = {}
def tw(fam, wt, size, text, italic=False):
    """Text width measured with the real renderer (rsvg), so marker bands and split-colour headlines line up exactly."""
    key = (fam, wt, text, italic)
    if key not in _twc:
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="3000" height="300"><text x="40" y="200" font-family="{fam}" font-size="100" font-weight="{wt}" {"font-style=\"italic\"" if italic else ""} fill="#000">{esc(text)}</text></svg>'
        open("/tmp/_tw.svg", "w").write(svg); subprocess.run(["rsvg-convert", "/tmp/_tw.svg", "-o", "/tmp/_tw.png"], check=True)
        bb = Image.open("/tmp/_tw.png").split()[-1].getbbox(); _twc[key] = (bb[2] - 40) if bb else 0
    return _twc[key] * size / 100
def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, t, c, fw, a="start", ex="", raw=False):
    fam, wt = fw
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{s}" font-weight="{wt}" fill="{c}" text-anchor="{a}" {ex}>{t if raw else esc(t)}</text>'

def build(k):
    M = 96 if k["header"] == "certificate" else 72
    bg, ink, mut, grid = k["bg"], k["ink"], k["muted"], k["grid"]
    FT, FB, FN = k["fonts"]["title"], k["fonts"]["body"], k["fonts"]["num"]
    ts = k["title_size"]; defs = ""; o = ""
    # ---------- background ----------
    if "bg3" in k:
        defs += f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg}"/><stop offset=".62" stop-color="{k["bg2"]}"/><stop offset="1" stop-color="{k["bg3"]}"/></linearGradient>'
        o += f'<rect width="{W}" height="{H}" fill="url(#g)"/>'
    elif "bg2" in k:
        defs += f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{k["bg2"]}"/><stop offset="1" stop-color="{bg}"/></linearGradient>'
        o += f'<rect width="{W}" height="{H}" fill="url(#g)"/>'
    else: o += f'<rect width="{W}" height="{H}" fill="{bg}"/>'
    if k.get("backdrop") == "grid":
        defs += f'<pattern id="bp" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="{grid}" stroke-width="1"/></pattern>'
        o += f'<rect width="{W}" height="{H}" fill="url(#bp)"/>'
    # ---------- fills per role ----------
    hier_one = k.get("hierarchy") == "one"
    if k["bar"] == "engraved":
        g = k["main"]
        defs += (f'<pattern id="h1" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{g}"/><line x1="0" y1="0" x2="0" y2="7" stroke="{bg}" stroke-width="1.2" opacity=".55"/></pattern>'
                 f'<pattern id="h2" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="{g}" stroke-width="2.6"/></pattern>'
                 f'<pattern id="h3" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="{g}"/><circle cx="6" cy="6" r="1.5" fill="{g}"/></pattern>')
        FILL = {"main": "url(#h1)", "second": "url(#h2)", "third": "url(#h3)"}
    else: FILL = {r: k[r] for r in ("main", "second", "third")}
    if k["bar"] == "glow":
        defs += '<filter id="gl" x="-10%" y="-80%" width="120%" height="260%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    def mark(x, y, w, h, role, small=False):
        f = FILL[role]; st = k["bar"]; r = min(k.get("radius", 0), h / 2)
        if st == "brutal": return f'<rect x="{x+5}" y="{y+5}" width="{w}" height="{h}" fill="{ink}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{ink}" stroke-width="3"/>'
        if st == "pill": return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{f}" stroke="{ink}" stroke-width="2.5"/>'
        if st == "glow": return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" filter="url(#gl)"/>'
        if st == "drafted":
            s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" fill-opacity=".92" stroke="{ink}" stroke-width="1.5"/>'
            return s if small else s + f'<line x1="{x+w}" y1="{y-7}" x2="{x+w}" y2="{y+h+7}" stroke="{ink}" stroke-width="1.5"/>'
        if st == "engraved": return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{k["main"]}" stroke-width="1.8"/>'
        if st == "lollipop" and not small:
            cy = y + h / 2; return f'<line x1="{x}" y1="{cy}" x2="{x+w}" y2="{cy}" stroke="{f}" stroke-width="5" stroke-linecap="round"/><circle cx="{x+w}" cy="{cy}" r="12" fill="{f}" stroke="{bg}" stroke-width="2.5"/>'
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
    # ---------- header ----------
    hd = k["header"]; cx = W / 2; centre = hd == "certificate"; ax = cx if centre else M; an = "middle" if centre else "start"
    top = {"plain": 70, "shortbar": 92, "redrule": 98, "prompt": 112, "doublerule": 92, "thickrule": 104, "kicker": 112, "certificate": 118, "goldrule": 112}[hd]
    if hd == "shortbar": o += f'<rect x="{M}" y="62" width="96" height="8" fill="{ink}"/>'
    if hd == "redrule": o += f'<rect x="{M}" y="56" width="{W-2*M}" height="2.5" fill="{k["accent"]}"/><rect x="{M}" y="56" width="74" height="18" fill="{k["accent"]}"/>'
    if hd == "prompt": o += T(M, 84, 22, "> top 10 banks / total assets_", k["main"], FB)
    if hd == "doublerule": o += f'<rect x="{M}" y="58" width="{W-2*M}" height="4" fill="{ink}"/><rect x="{M}" y="66" width="{W-2*M}" height="1.2" fill="{ink}"/>'
    if hd == "thickrule": o += f'<rect x="{M}" y="58" width="{W-2*M}" height="16" fill="{ink}"/>'
    if hd == "kicker": o += f'<rect x="{M}" y="62" width="10" height="26" fill="{k["main"]}"/>' + T(M + 22, 83, 23, "World banking", k["main"], (FB[0], 700))
    if hd == "goldrule": o += f'<rect x="{M}" y="62" width="{W-2*M}" height="1.5" fill="{k["accent"]}"/>' + T(M, 94, 20, "Global banking · 2025", k["accent"], FB, ex='letter-spacing="2"')
    if hd == "certificate":
        o += (f'<rect x="30" y="30" width="{W-60}" height="{H-60}" fill="none" stroke="{ink}" stroke-width="3"/>'
              f'<rect x="40" y="40" width="{W-80}" height="{H-80}" fill="none" stroke="{ink}" stroke-width="1"/>'
              f'<rect x="46" y="46" width="{W-92}" height="{H-92}" fill="none" stroke="{k["main"]}" stroke-width="1" stroke-dasharray="2 4"/>')
    b1 = top + ts * 0.86; b2 = b1 + ts * 1.1
    hl = k["highlight"]; acc = k["accent"]
    o += T(ax, b1, ts, T1, ink, FT, an)
    it = hl == "italic"; wB = tw(FT[0], FT[1], ts, T2b, italic=it); wA = tw(FT[0], FT[1], ts, T2a + "all") - tw(FT[0], FT[1], ts, "all") + (ts * 0.02 if it else 0)
    if hl == "block": wA += 16
    x2 = (cx - (wA + wB) / 2) if centre else M
    if hl == "marker": o += f'<rect x="{x2+wA-6:.1f}" y="{b2-ts*0.42:.1f}" width="{wB+12:.1f}" height="{ts*0.46:.1f}" fill="{acc}"/>'
    if hl == "block": o += f'<rect x="{x2+wA-8:.1f}" y="{b2-ts*0.80:.1f}" width="{wB+16:.1f}" height="{ts*1.02:.1f}" fill="{acc}" stroke="{ink}" stroke-width="3"/>'
    o += T(x2, b2, ts, T2a, ink, FT)
    cB = acc if hl in ("color", "italic") else ink
    o += T(x2 + wA, b2, ts, T2b, cB, FT, ex='font-style="italic"' if it else "")
    sb = b2 + 48; o += T(ax, sb, 25, SUB, mut, FB, an, ex='font-style="italic"' if FB[0] in ("Newsreader", "Old Standard TT") else "")
    # ---------- legend (names every group; no separate key needed further down) ----------
    lg = sb + 46; items = [("main", "China"), ("second", "Everyone else")] if hier_one else GROUPS
    wid = [26 + 10 + tw(FB[0], FB[1], 22, n) for _, n in items]; tot = sum(wid) + 34 * (len(items) - 1)
    lx = cx - tot / 2 if centre else M
    for (r, n), w_ in zip(items, wid):
        o += mark(lx, lg - 19, 26, 20, r, small=True).replace('filter="url(#gl)"', "") + T(lx + 36, lg, 22, n, ink, FB); lx += w_ + 34
    if hd == "doublerule": o += f'<rect x="{M}" y="{lg+22}" width="{W-2*M}" height="1.2" fill="{ink}"/>'
    # ---------- chart ----------
    ctop = lg + (52 if hd == "doublerule" else 40); cbot = 1128; n = len(DATA); pitch = (cbot - ctop) / n
    left = k.get("names", "above") == "left"; bh = k["bar_h"]; rank = k.get("rank") == "circle"
    x0 = M + (236 if left else 0); xmax = W - M - 118; sc = (xmax - x0) / 7.65
    gd = k.get("guides")
    if gd in ("dotted", "axis"):
        for v in (0, 2, 4, 6):
            gx = x0 + v * sc
            o += f'<line x1="{gx:.1f}" y1="{ctop-4}" x2="{gx:.1f}" y2="{cbot}" stroke="{grid}" stroke-width="{1.5 if gd=="dotted" else 1}" {"stroke-dasharray=\"2 5\"" if gd=="dotted" else ""}/>'
            o += T(gx, cbot + 24, 18, f"${v}tn" if v else "0", mut, FB, "middle")
        if gd == "axis": o += f'<line x1="{x0}" y1="{ctop-4}" x2="{x0}" y2="{cbot}" stroke="{ink}" stroke-width="1.5"/>'
    for i, (nm, v, role) in enumerate(DATA):
        ry = ctop + i * pitch; w_ = v * sc
        if gd == "hair" and i: o += f'<line x1="{M}" y1="{ry-2:.1f}" x2="{W-M}" y2="{ry-2:.1f}" stroke="{grid}" stroke-width="1"/>'
        story = role == "main"; nw = (FB[0], 700 if story else FB[1])
        if left:
            by = ry + (pitch - bh) / 2 - 4; o += T(M, by + bh / 2 + 8, 22, nm, ink, nw)
        else:
            nx = M + (12 if gd == "axis" else 0)
            if rank:
                o += f'<circle cx="{M+15}" cy="{ry+13:.1f}" r="15" fill="none" stroke="{k[role]}" stroke-width="2"/>' + T(M + 15, ry + 20, 18, i + 1, ink, FN, "middle"); nx = M + 42
            o += T(nx, ry + 21, 22, nm, ink, nw); by = ry + 32
        o += mark(x0, by, w_, bh, role)
        o += T(x0 + w_ + (22 if k["bar"] == "lollipop" else 14), by + bh / 2 + 8.5, 24, f"${v:.2f}tn", ink, FN)
    # ---------- footer ----------
    fy = 1196 if gd not in ("dotted", "axis") else 1204
    if centre:
        o += T(cx, 1190, 24, TAKE[0] + " " + TAKE[1], ink, (FB[0], 700 if FB[0] != "Old Standard TT" else 700), "middle")
        o += T(cx, 1286, 15.5, SRC, mut, FB, "middle") + logo(cx + 88, 1206, 52, dark=k["dark"])
    else:
        fwt = (FB[0], 700)
        o += T(M, fy, 26, TAKE[0], ink, fwt) + T(M, fy + 34, 26, TAKE[1], ink, fwt)
        o += T(M, 1296, 16.5, SRC, mut, FB) + logo(W - M, 1182, 62, dark=k["dark"])
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{o}</svg>'

def sheet(outdir, dest, a, b):
    ks = [k for k in KITS if a <= k["n"] <= b]; cols = 2; TWd = 520; TH = 650; G = 28; CAP = 150; P = 36; HEAD = 84
    rows = (len(ks) + cols - 1) // cols
    im = Image.new("RGB", (P * 2 + cols * TWd + (cols - 1) * G, HEAD + P + rows * (TH + CAP + G)), "#1C1C1E"); d = ImageDraw.Draw(im)
    f = lambda s, b=False: ImageFont.truetype(os.path.join(HERE, "assets", "fonts", "family", "DMSans", "Bold.ttf" if b else "Medium.ttf"), s)
    d.text((P, 30), f"STYLE KITS {a}-{b}  -  same chart, {len(ks)} looks. Reply with the numbers you like", fill="#E8B83A", font=f(25, True))
    for i, k in enumerate(ks):
        x = P + (i % cols) * (TWd + G); y = HEAD + P + (i // cols) * (TH + CAP + G)
        t = Image.open(os.path.join(outdir, k["id"] + ".png")).convert("RGB").resize((TWd, TH), Image.LANCZOS); im.paste(t, (x, y))
        d.ellipse((x, y + TH + 14, x + 46, y + TH + 60), fill="#E8B83A"); nn = str(k["n"]); wn = d.textlength(nn, font=f(24, True))
        d.text((x + 23 - wn / 2, y + TH + 21), nn, fill="#1C1C1E", font=f(24, True))
        d.text((x + 58, y + TH + 14), k["name"], fill="#FFFFFF", font=f(26, True))
        d.text((x + 58, y + TH + 48), k["mood"], fill="#B9B9BE", font=f(19))
        # wrap the inspiration line
        words = ("After: " + k["inspired_by"].split(":")[0]).split(); line = ""; yy = y + TH + 76
        for w_ in words:
            if d.textlength(line + " " + w_, font=f(18)) > TWd - 190 and line: d.text((x, yy), line, fill="#8E8E93", font=f(18)); yy += 23; line = w_
            else: line = (line + " " + w_).strip()
        d.text((x, yy), line, fill="#8E8E93", font=f(18))
        sx = x + TWd - 6 * 28
        for j, r in enumerate(("bg", "ink", "main", "second", "third", "accent")):
            d.rectangle((sx + j * 28, y + TH + 80, sx + j * 28 + 24, y + TH + 104), fill=k[r], outline="#5A5A5E")
    im.save(dest); print("sheet", dest, im.size)

if __name__ == "__main__":
    if sys.argv[1] == "--sheet":
        a, b = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1, 99); sheet(sys.argv[2], sys.argv[3], a, b); sys.exit()
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); want = sys.argv[2:]
    for k in KITS:
        if want and k["id"] not in want: continue
        if not want and k["status"] == "rejected": continue
        p = os.path.join(out, k["id"]); open(p + ".svg", "w").write(build(k))
        subprocess.run(["rsvg-convert", "-w", str(W), p + ".svg", "-o", p + ".png"], check=True); print("ok", k["n"], k["id"])
