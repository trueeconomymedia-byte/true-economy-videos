#!/usr/bin/env python3
"""Sheet for the three NO-RULES drafts (user, 5 Dec 2026). Labels them X, Y, Z so they never clash with the look options A-F.
  python3 free_sheet.py OUT.png X.png "idea it tests" Y.png "idea" Z.png "idea"
Each draft is a 1080x1920 (or any portrait) PNG; the note under it names the finding it is built on."""
import sys
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; out = a[0]; items = list(zip(a[1::2], a[2::2]))[:3]
TW, TH = 600, 1067; ui = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s)
sheet = Image.new("RGB", (len(items) * (TW + 30) + 30, TH + 190), (34, 34, 34)); d = ImageDraw.Draw(sheet)
d.text((30, 18), "NO-RULES DRAFTS  -  reply X, Y or Z to post one instead", font=ui(26), fill=(240, 195, 58))
for i, ((path, note), L) in enumerate(zip(items, "XYZ")):
    x = 30 + i * (TW + 30); y = 64; im = Image.open(path).convert("RGB"); im.thumbnail((TW, TH), Image.LANCZOS)
    sheet.paste(im, (x + (TW - im.width) // 2, y + (TH - im.height) // 2))
    d.ellipse((x, y + TH + 12, x + 50, y + TH + 62), fill=(240, 195, 58)); d.text((x + 25, y + TH + 37), L, font=ui(28), fill=(17, 17, 17), anchor="mm")
    words = note.split(); line = ""; ly = y + TH + 14
    for w in words:
        if d.textlength(line + " " + w, font=ui(18)) > TW - 70: d.text((x + 62, ly), line.strip(), font=ui(18), fill=(230, 230, 230)); ly += 24; line = ""
        line += " " + w
    d.text((x + 62, ly), line.strip(), font=ui(18), fill=(230, 230, 230))
sheet.save(out); print("ok", out)
