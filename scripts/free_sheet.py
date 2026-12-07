#!/usr/bin/env python3
"""Sheet for the SIX no-rules STYLE EXPERIMENTS (user 5 Dec 2026, raised from three to six on 6 Dec 2026). Labelled U, V, W, X, Y, Z so they
never clash with the look options A-C.
  python3 free_sheet.py OUT.png U.png "idea it tests (where from)" V.png "idea" ... (up to six) [--log playbook/league/style_log.jsonl --series <id>]
Drafts: 4:5 portrait (1080x1350) to 4:3 landscape (1080x810) only (feedback.md 7 Dec 2026 20:25); never 9:16, never 1.91:1.
Each is fitted into its tile without cropping, and its size is written under it. With --log, each idea is appended (date, series, letter, idea)
so the next runs can avoid repeating it (read the series' recent lines before choosing ideas)."""
import sys, json, datetime
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]
def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
LOG, SERIES, LETTERS, HEAD = opt("--log"), opt("--series"), opt("--letters"), opt("--heading")
for k in ("--log", "--series", "--letters", "--heading"):
    if k in a: i = a.index(k); del a[i:i + 2]
out = a[0]; items = list(zip(a[1::2], a[2::2]))[:9]; LET0 = LETTERS; LET = "RSTUVWXYZ"[9 - len(items):] if len(items) <= 6 else "RSTUVWXYZ"   # 6 Dec 02:31: up to NINE, R-Z (R-T = still-for-Facebook research, U-Z = chart-type styles)
if LET0: LET = LET0                                                    # e.g. --letters JKLM for the four Instagram-inspired drafts (6 Dec 12:30)
TW, TH = 600, 1067; ui = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s)
cols = min(3, len(items)); rows = (len(items) + 2) // 3
sheet = Image.new("RGB", (cols * (TW + 30) + 30, 64 + rows * (TH + 140)), (34, 34, 34)); d = ImageDraw.Draw(sheet)
d.text((30, 18), (HEAD or "NO-RULES STYLE EXPERIMENTS") + f"  -  reply {LET[0]}-{LET[len(items) - 1]} to post one instead", font=ui(26), fill=(240, 195, 58))
for i, ((path, note), L) in enumerate(zip(items, LET)):
    x = 30 + (i % 3) * (TW + 30); y = 64 + (i // 3) * (TH + 140)
    im = Image.open(path).convert("RGB"); size = f"{im.width}x{im.height}"
    if im.height / im.width > 1.26 or im.width / im.height > 1.34:            # user 6 Dec 12:25 + 7 Dec 2026 20:20: 4:5 portrait to 4:3 landscape only
        print(f"REFUSED {path}: {size} is outside the allowed shapes (4:3 landscape 1080x810 to 4:5 portrait 1080x1350)"); sys.exit(4)
    im.thumbnail((TW, TH), Image.LANCZOS)
    d.rectangle((x, y, x + TW, y + TH), fill=(48, 48, 48)); sheet.paste(im, (x + (TW - im.width) // 2, y + (TH - im.height) // 2))
    d.ellipse((x, y + TH + 12, x + 50, y + TH + 62), fill=(240, 195, 58)); d.text((x + 25, y + TH + 37), L, font=ui(28), fill=(17, 17, 17), anchor="mm")
    words = (note + f"  [{size}]").split(); line = ""; ly = y + TH + 14
    for w in words:
        if d.textlength(line + " " + w, font=ui(18)) > TW - 70: d.text((x + 62, ly), line.strip(), font=ui(18), fill=(230, 230, 230)); ly += 24; line = ""
        line += " " + w
    d.text((x + 62, ly), line.strip(), font=ui(18), fill=(230, 230, 230))
    if LOG: open(LOG, "a").write(json.dumps({"date": datetime.date.today().isoformat(), "series": SERIES, "letter": L, "idea": note, "size": size}) + "\n")
sheet.save(out); print("ok", out, len(items), "drafts")
