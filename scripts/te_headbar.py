#!/usr/bin/env python3
"""True Economy HEADLINE BAR (user approved 16 Dec 2026, "let's remember this for future posts and their variations and no rules variations").
A small solid INK mark beside or above the headline. Eight approved shapes on a 1080-wide card (scale with the card width):

  ONE-LINE headline : top_thick | top_thin                                   (a short dash ABOVE the headline, never a vertical bar)
  TWO-LINE headline : top_thick | top_thin | left_thick_34 | left_thick_44 | left_thin_34 | left_thin_44

  top dash  : 96 wide, 9 (thick) or 4 (thin) tall, flush with the left text margin, 26 px above the headline's first line.
  left bar  : 12 (thick) or 5 (thin) wide, on the left text margin, as tall as BOTH headline lines; the headline AND its subtitle start
              34 or 44 px to the right of the bar. Word the headline so it still fits the narrower width.
Always ink (#111111 on light cards, the card's ink colour otherwise). Never coloured, never on a three-line headline, never together
with a headline band / article-card header (those keep their own header design).

  python3 te_headbar.py pick <series> <lines 1|2> [YYYY-MM-DD]     -> one shape (changes per series per day), or
  python3 te_headbar.py list <lines>                               -> every shape allowed for that headline
  from te_headbar import pick, spec, svg
"""
import sys, datetime, zlib
SHAPES = {"top_thick": dict(kind="top", w=96, t=9, gap=26), "top_thin": dict(kind="top", w=96, t=4, gap=26),
          "left_thick_34": dict(kind="left", t=12, gap=34), "left_thick_44": dict(kind="left", t=12, gap=44),
          "left_thin_34": dict(kind="left", t=5, gap=34), "left_thin_44": dict(kind="left", t=5, gap=44)}
def allowed(lines): return ["top_thick", "top_thin"] if int(lines) <= 1 else list(SHAPES)
def pick(series, lines, date=None, salt=""):
    d = datetime.date.fromisoformat(date) if date else datetime.date.today(); a = allowed(lines)
    return a[(d.toordinal() * 5 + zlib.crc32(("bar" + series + salt).encode())) % len(a)]
def spec(shape, card_w=1080): k = card_w / 1080; return {n: (round(v * k, 1) if isinstance(v, (int, float)) else v) for n, v in SHAPES[shape].items()}
def svg(shape, x, y_top, y_bottom=None, card_w=1080, ink="#111111"):
    """SVG rect for the mark. top: y_top = top of the dash (the headline starts spec.t + spec.gap below it).
    left: y_top / y_bottom = top of line one and bottom of line two; the text starts at x + spec.t + spec.gap."""
    s = spec(shape, card_w)
    if s["kind"] == "top": return '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (x, y_top, s["w"], s["t"], ink)
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (x, y_top, s["t"], round(y_bottom - y_top, 1), ink)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["pick"]: sh = pick(a[1], a[2], a[3] if len(a) > 3 else None); print(sh); print(spec(sh))
    elif a[:1] == ["list"]: [print(s, spec(s)) for s in allowed(a[1])]
    else: print(__doc__)
