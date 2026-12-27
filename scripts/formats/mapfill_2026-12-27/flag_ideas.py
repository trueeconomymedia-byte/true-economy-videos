#!/usr/bin/env python3
"""27 Dec 2026: five ways to bring the Japanese flag into the saved v3 picture (samples for the user). usage: flag_ideas.py V3.svg OUTDIR"""
import sys, re, subprocess
from PIL import ImageFont
S, O = sys.argv[1:3]; s0 = open(S).read()
RED, LINE, WHITE = "#D94437", "#D5CDBD", "#FFFFFF"
F = ImageFont.truetype("/home/claude/true-economy-videos/scripts/assets/fonts/headline/LiberationSerif-Bold.ttf", 84)
TW = F.getlength("Japan\u2019s population by age"); CAP = -F.getbbox("J", anchor="ls")[1]
def flag(x, y, h, border=1.6):   # 3:2 flag, disc diameter 3/5 of the height (official proportions)
    w = h * 1.5; return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{WHITE}" stroke="{LINE}" stroke-width="{border}"/><circle cx="{x + w / 2:.1f}" cy="{y + h / 2:.1f}" r="{h * .3:.1f}" fill="{RED}"/>'
DASH = '<rect x="66" y="66" width="96.0" height="4.0" fill="#111111"/>'; assert DASH in s0
out = {}
# 1 flag at the end of the headline
F1 = ImageFont.truetype(F.path, 74); TW1 = F1.getlength("Japan\u2019s population by age"); CAP1 = -F1.getbbox("J", anchor="ls")[1]
s = s0.replace('font-size="84" fill="#111111">Japan', 'font-size="74" fill="#111111">Japan').replace('<text x="66" y="151.0"', '<text x="66" y="146.0"')
out["1"] = s.replace("</svg>", flag(66 + TW1 + 24, 146 - CAP1, CAP1) + "</svg>")
# 2 a small flag replaces the dash above the headline
out["2"] = s0.replace(DASH, flag(66, 44, 30))
# 3 a soft rising-sun disc behind the map
bg = re.search(r'<rect width="1080" height="1350" fill="([^"]+)"/>', s0)[0]
out["3"] = s0.replace(bg, bg + '<circle cx="330" cy="700" r="300" fill="#F6E2DC"/>', 1)
# 4 flag header: white page, red disc centred above a centred headline and subheading
s = s0.replace(bg, '<rect width="1080" height="1350" fill="#FFFFFF"/>').replace(DASH, f'<circle cx="540" cy="62" r="24" fill="{RED}"/>')
s = re.sub(r'<text x="66" y="151.0"([^>]*)>', r'<text x="540" y="178.0" text-anchor="middle"\1>', s)
s = re.sub(r'<text x="66" y="(\d+)"([^>]*)>(Share of people)', lambda m: f'<text x="540" y="{int(m[1]) + 27}" text-anchor="middle"{m[2]}>{m[3]}', s)
out["4"] = s.replace('stroke="#FAF7F0"', 'stroke="#FFFFFF"')
# 5 a flag on a pin planted at Tokyo
px, py = 471, 812
out["5"] = s0.replace("</svg>", f'<line x1="{px}" y1="{py}" x2="{px}" y2="{py - 78}" stroke="#111111" stroke-width="3"/><circle cx="{px}" cy="{py}" r="5" fill="#111111"/>' + flag(px - 57, py - 78, 38) + f'<text x="{px - 10}" y="{py + 26}" font-family="DM Sans" font-weight="500" font-size="20" fill="#333" text-anchor="end">Tokyo</text></svg>')
for k, v in out.items():
    open(f"{O}/idea{k}.svg", "w").write(v); subprocess.run(["rsvg-convert", f"{O}/idea{k}.svg", "-o", f"{O}/idea{k}.png"], check=True)
print("ok", list(out))
