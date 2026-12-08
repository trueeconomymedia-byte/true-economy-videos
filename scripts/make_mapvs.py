#!/usr/bin/env python3
"""COUNTRY VS COUNTRY - MAP VS MAP (user 6 Dec 2026 23:28: "replace it" - the series' grouped bars give way to two country maps used
as the chart). Two outlines side by side, drawn the SAME size (not to scale, said on the picture), each filled to show its number.
Fills are cut by AREA from the rasterised outline, so 50% really covers half the country.

  python3 make_mapvs.py DATA.json OUT_PREFIX [--anim]      -> OUT.png (1080x1350) [+ OUT-tiktok.mp4, 8 s, the maps fill up]

DATA common: "title": ["line 1", "line 2"], "sub": "...", "source": "Source: ...", "verdict": "one line", optional "font" (default Bitter,
             the series' approved font), "bg" (default #FAF7F0), "paper": true
MODE "fill" (default) - one percentage each, filled from the bottom up like a glass:
  "countries": [{"name": "United Kingdom", "label": "UK", "pct": 50.4, "col": "#3670D0"}, {...}]
  optional "unit_label": "of electricity from renewables" (printed under each big number)
MODE "bands" - the same breakdown for both, bands top to bottom, largest first (order fixed by the FIRST country):
  "mode": "bands", "parts": [{"name": "Gas", "col": "#E58A2E"}, ...],
  "countries": [{"name": "United Kingdom", "label": "UK", "pcts": [30.4, 29.2, ...]}, {...}]   (each adds to 100 +-0.6, else exit 4)
Country names are Natural Earth names. Long thin countries (Chile, Norway, Vietnam...) do not fill well: exit 5 if a map's height:width
is above 2.6 or below 0.38 - pick another pair. Mainland only by default (geo_main.mjs drops far-away overseas parts and specks; "whole": true on a country keeps them). Prints the area check."""
import sys, os, json, subprocess, html, shutil, numpy as np
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_logo import logo
D = json.load(open(sys.argv[1])); OUT = sys.argv[2]; ANIM = "--anim" in sys.argv
MODE = D.get("mode", "fill"); C = D["countries"]
if len(C) != 2: print("exactly two countries"); sys.exit(4)
if MODE == "bands":
    for c in C:
        if abs(sum(c["pcts"]) - 100) > 0.6: print(f"{c['label']} parts add to {sum(c['pcts'])}, not 100"); sys.exit(4)
W, H = 1080, 1350; BW, BH = 450, 600; BY = 300; BXS = [60, 580]           # two equal map boxes
G = "/tmp/geo"
if not os.path.exists(f"{G}/node_modules/d3-geo"):
    os.makedirs(G, exist_ok=True); subprocess.run(["npm", "i", "--prefix", G, "topojson-client", "d3-geo"], check=True, capture_output=True)
shutil.copy(os.path.join(HERE, "geo_main.mjs"), f"{G}/geo_main.mjs")
E_ = lambda t: html.escape(str(t), quote=False)
F = D.get("font", "Bitter"); INK = "#141414"; BG = D.get("bg", "#FAF7F0"); GREY = "#5A5A5A"
maps = []
for i, c in enumerate(C):
    pp = f"{OUT}-{i}.path"
    subprocess.run(["node", f"{G}/geo_main.mjs", c["name"], str(BW), str(BH), os.path.abspath(pp), os.path.join(HERE, "assets", "geo", "countries-10m.json")] + (["whole"] if c.get("whole") else []), check=True)
    P = open(pp).read()
    open(f"{OUT}-m{i}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{BW}" height="{BH}"><path d="{P}" fill="#000"/></svg>')
    subprocess.run(["rsvg-convert", "-z", "2", f"{OUT}-m{i}.svg", "-o", f"{OUT}-m{i}.png"], check=True)
    m = np.asarray(Image.open(f"{OUT}-m{i}.png").convert("RGBA"))[..., 3].astype(float) / 255
    rows = m.sum(1); ys = np.where(rows > 0)[0]; xs = np.where(m.sum(0) > 0)[0]
    top, bot = ys.min() / 2, (ys.max() + 1) / 2; left, right = xs.min() / 2, (xs.max() + 1) / 2
    ratio = (bot - top) / (right - left)
    if ratio > 2.6 or ratio < 0.38: print(f"{c['name']} is too long and thin to fill clearly (h/w {ratio:.2f}) - pick another pair"); sys.exit(5)
    # centre the drawn outline inside its box (fitSize leaves slack on one axis)
    dx = BXS[i] + (BW - (right - left)) / 2 - left; dy = BY + (BH - (bot - top)) / 2 - top
    maps.append(dict(P=P, cum_down=np.cumsum(rows) / rows.sum(), top=top, bot=bot, dx=dx, dy=dy))
def cut_from_top(mp, share):                  # y (box coords) where the area ABOVE it is `share` of the country
    return np.searchsorted(mp["cum_down"], share) / 2
def frame(level=1.0):
    o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', "<defs>"]
    for i, mp in enumerate(maps): o.append(f'<clipPath id="c{i}"><path d="{mp["P"]}" transform="translate({mp["dx"]:.2f},{mp["dy"]:.2f})"/></clipPath>')
    o.append("</defs>"); chk = []
    for i, (mp, c) in enumerate(zip(maps, C)):
        X0 = BXS[i] - 20; o.append(f'<g clip-path="url(#c{i})">')
        if MODE == "fill":
            col = c.get("col", ["#3670D0", "#E58A2E"][i])
            o.append(f'<rect x="{X0}" y="{BY - 20}" width="{BW + 40}" height="{BH + 40}" fill="{col}" fill-opacity="0.18"/>')
            share = c["pct"] / 100 * level; yc = cut_from_top(mp, 1 - share) if share > 0 else mp["bot"]
            o.append(f'<rect x="{X0}" y="{mp["dy"] + yc:.2f}" width="{BW + 40}" height="{BH:.2f}" fill="{col}"/>')
            if share > 0 and share < 1: o.append(f'<line x1="{X0}" y1="{mp["dy"] + yc:.2f}" x2="{X0 + BW + 40}" y2="{mp["dy"] + yc:.2f}" stroke="{INK}" stroke-width="2.5"/>')
            chk.append(round(100 * (1 - float(mp["cum_down"][min(int(yc * 2), len(mp["cum_down"]) - 1)])), 1))
        else:
            acc = 0; y0 = mp["top"]
            for k, (pt, pc) in enumerate(zip(D["parts"], c["pcts"])):
                acc += pc / 100 * level; y1 = cut_from_top(mp, min(acc, 1))
                o.append(f'<rect x="{X0}" y="{mp["dy"] + y0:.2f}" width="{BW + 40}" height="{y1 - y0 + 0.6:.2f}" fill="{pt["col"]}"/>')
                if k < len(D["parts"]) - 1: o.append(f'<line x1="{X0}" y1="{mp["dy"] + y1:.2f}" x2="{X0 + BW + 40}" y2="{mp["dy"] + y1:.2f}" stroke="{BG}" stroke-width="3"/>')
                y0 = y1
        o.append("</g>")
        o.append(f'<path d="{mp["P"]}" transform="translate({mp["dx"]:.2f},{mp["dy"]:.2f})" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        cx = BXS[i] + BW / 2
        if MODE == "fill":
            v = c["pct"] * level
            o.append(f'<text x="{cx}" y="{BY + BH + 92}" font-family="{F}" font-weight="700" font-size="88" fill="{col}" text-anchor="middle">{v:.{1 if c["pct"] % 1 else 0}f}%</text>')
            o.append(f'<text x="{cx}" y="{BY + BH + 136}" font-family="{F}" font-weight="700" font-size="34" fill="{INK}" text-anchor="middle">{E_(c["label"])}</text>')
            if D.get("unit_label"): o.append(f'<text x="{cx}" y="{BY + BH + 172}" font-family="{F}" font-weight="400" font-size="22" fill="{GREY}" text-anchor="middle">{E_(D["unit_label"])}</text>')
        else:
            o.append(f'<text x="{cx}" y="{BY + BH + 50}" font-family="{F}" font-weight="700" font-size="36" fill="{INK}" text-anchor="middle">{E_(c["label"])}</text>')
            for k, (pt, pc) in enumerate(zip(D["parts"], c["pcts"])):
                yy = BY + BH + 92 + k * 34
                o.append(f'<rect x="{cx - 150}" y="{yy - 19}" width="20" height="20" fill="{pt["col"]}"/>')
                o.append(f'<text x="{cx - 120}" y="{yy}" font-family="{F}" font-weight="700" font-size="24" fill="{INK}">{pc:g}%</text>')
                o.append(f'<text x="{cx - 40}" y="{yy}" font-family="{F}" font-weight="400" font-size="23" fill="#333">{E_(pt["name"])}</text>')
    _fd = os.path.join(HERE, "assets", "fonts", "family", F.replace(" ", ""), "Bold.ttf"); TS = 72
    if os.path.exists(_fd):
        while TS > 46 and max(ImageFont.truetype(_fd, TS).getlength(t) for t in D["title"]) > W - 2 * 66: TS -= 2
    o.append(f'<text x="66" y="118" font-family="{F}" font-weight="700" font-size="{TS}" fill="{INK}">{E_(D["title"][0])}</text>')
    o.append(f'<text x="66" y="{118 + TS * 1.1:.0f}" font-family="{F}" font-weight="700" font-size="{TS}" fill="{INK}">{E_(D["title"][1])}</text>')
    o.append(f'<text x="66" y="{118 + TS * 1.1 + 58:.0f}" font-family="{F}" font-weight="400" font-size="27" fill="#444">{E_(D["sub"])}</text>')
    vy = BY + BH + (222 if MODE == "fill" else 92 + 34 * len(D.get("parts", [])) + 30)
    if D.get("verdict"): o.append(f'<text x="{W/2}" y="{min(vy, 1215)}" font-family="{F}" font-weight="700" font-size="28" fill="{INK}" text-anchor="middle">{E_(D["verdict"])}</text>')
    o.append(f'<text x="66" y="1262" font-family="{F}" font-weight="400" font-size="17" fill="{GREY}">Maps drawn the same size, not to scale</text>')
    if os.environ.get("TE_FOOTER"):   # one of the four fixed footers (user 8 Dec 2026, te_footer.py)
        from te_footer import footer as _tef
        o.append(_tef(os.environ["TE_FOOTER"], 66, 1014, 1298, D["source"], h=50, size=18, muted="#555", font=F, bleed_right=1080)[0])
    else:
        o.append(f'<text x="66" y="1292" font-family="{F}" font-weight="400" font-size="18" fill="#555">{E_(D["source"])}</text>')
        o.append(logo(1014, 1238, 58))
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}">' + "".join(o) + "</svg>", chk
svg, chk = frame(1.0); open(f"{OUT}.svg", "w").write(svg)
subprocess.run(["rsvg-convert", f"{OUT}.svg", "-o", f"{OUT}.png"], check=True)
if D.get("paper"):
    from paperize import paperize; paperize(Image.open(f"{OUT}.png")).save(f"{OUT}.png")
print("ok", f"{OUT}.png", "| filled share of each map's area %:" if MODE == "fill" else "", chk)
if ANIM:                                       # TikTok: 0.6 s empty, 3 s smooth fill (ease in-out), hold to 8 s; 1080x1920 with the 4:5 picture centred
    fd = f"{OUT}-frames"; os.makedirs(fd, exist_ok=True); n = 30 * 8
    for f in range(n):
        t = min(max((f / 30 - 0.6) / 3.0, 0), 1); lv = t * t * (3 - 2 * t)
        if f > 0 and t in (0, 1) and os.path.exists(f"{fd}/{f-1:04d}.png"): shutil.copy(f"{fd}/{f-1:04d}.png", f"{fd}/{f:04d}.png"); continue
        s, _ = frame(lv); open(f"{fd}/_.svg", "w").write(s)
        subprocess.run(["rsvg-convert", f"{fd}/_.svg", "-o", f"{fd}/{f:04d}.png"], check=True)
    pad = BG.lstrip("#")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", f"{fd}/%04d.png", "-vf", f"pad=1080:1920:0:285:0x{pad},format=yuv420p",
                    "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", f"{OUT}-tiktok.tmp.mp4"], check=True)
    os.replace(f"{OUT}-tiktok.tmp.mp4", f"{OUT}-tiktok.mp4"); shutil.rmtree(fd); print("ok", f"{OUT}-tiktok.mp4")
