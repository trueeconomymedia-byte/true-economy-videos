#!/usr/bin/env python3
"""True Economy HEADLINE fonts (user, 8 Dec 2026): the default is the Times-style serif (Liberation Serif Bold), plus (9 Dec) DM Serif Display, Gloock,
Frank Ruhl Libre and Libre Caslon Text, picked at random.
Headline (main title) ONLY; every other text keeps its font. A series with its own approved font (looks.json series.<id>.font) keeps it.
  from te_headline import pick ; path, family = pick(series)        (deterministic per series per day, so every file of a post matches)
  python3 te_headline.py pick <series> [YYYY-MM-DD]
Files: scripts/assets/fonts/headline/. Hand-built SVG builders name the family, so install them first:
  mkdir -p ~/.fonts/headline && cp /tmp/tev/scripts/assets/fonts/headline/*.ttf ~/.fonts/headline/ && fc-cache -f"""
import os, sys, datetime, zlib
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fonts", "headline")
FONTS = [("LiberationSerif-Bold.ttf", "Liberation Serif"), ("DMSerifDisplay-Regular.ttf", "DM Serif Display"),
         ("Gloock-Regular.ttf", "Gloock"), ("FrankRuhlLibre-Bold.ttf", "Frank Ruhl Libre"), ("LibreCaslonText-Bold.ttf", "Libre Caslon Text")]
# user 9 Dec 2026 12:56: approved set = Times-style + DM Serif Display + Gloock + Frank Ruhl Libre + Libre Caslon, picked at random per
# post for the headlines of every look/variation EXCEPT the headline band (Libre Franklin, clear writing). STIX Two Text and PT Serif dropped.
def pick(series, date=None):
    if os.environ.get("TE_HEADLINE") in [f[1] for f in FONTS]:
        f = [x for x in FONTS if x[1] == os.environ["TE_HEADLINE"]][0]; return os.path.join(D, f[0]), f[1]
    d = datetime.date.fromisoformat(date) if date else datetime.date.today()
    f = FONTS[(d.toordinal() * 3 + zlib.crc32(("h" + series).encode())) % len(FONTS)]
    return os.path.join(D, f[0]), f[1]
if __name__ == "__main__" and len(sys.argv) >= 3 and sys.argv[1] == "pick":
    p, fam = pick(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None); print(p); print(fam)
