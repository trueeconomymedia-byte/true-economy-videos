#!/usr/bin/env python3
"""The FOUR fixed True Economy footers (user, 8 Dec 2026: "these are the 4 variations that should be fixed from now on to all posts and
even no-rules generations"). Every footer = ONE short source line + the TE lockup logo (te_logo.lockup), arranged one of four ways:
  rule_above            a thin ink line across the full content width just ABOVE the row; source left, logo right under it
  divider               source left; logo right with a thin upright divider just left of it
  logo_underline        source left; a line under the logo only (from the left of the TE to the end of "Economy")
  logo_underline_bleed  as logo_underline, but the line carries on to the right past the border and off the edge of the picture
Reference pictures: scripts/formats/halffan_2026-12-08/F2b.json, F6b.json, F8.json, F9.json (builder halffan_tenure_2026-12-08.py).

  from te_footer import footer, pick
  svg, top = footer(variant, left, right, bottom, source_text, h=43, size=15, ink="#141414", muted="#5A554B",
                    font="DM Sans", italic=False, bleed_right=None, dark=False)
      left/right = content edges (the border), bottom = lowest y the footer may use (the bottom border), h = logo word-block height,
      bleed_right = x of the picture's right EDGE (for logo_underline_bleed). Returns the SVG and the y above which the chart must stay.
  pick(series, date=None) -> one of the four, rotating day by day per series (deterministic, so every file of a post gets the same one).
  python3 te_footer.py pick <series> [YYYY-MM-DD]
Keep the source to ONE line (the full source goes in the caption)."""
import os, sys, datetime, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
VARIANTS = ["rule_above", "divider", "logo_underline", "logo_underline_bleed"]
def pick(series, date=None):
    if os.environ.get("TE_FOOTER") in VARIANTS: return os.environ["TE_FOOTER"]
    d = datetime.date.fromisoformat(date) if date else datetime.date.today()
    return VARIANTS[(d.toordinal() + zlib.crc32(series.encode())) % 4]
def _esc(t): return t.replace("&", "&amp;").replace("<", "&lt;")
def _fit(t, size, maxw, font):
    try:
        from PIL import ImageFont
        import subprocess
        p = subprocess.run(["fc-match", "-f", "%{file}", f"{font}:weight=80"], capture_output=True, text=True).stdout
        f = ImageFont.truetype(p, 100)
        while size > 9 and f.getlength(t) * size / 100 > maxw: size -= 0.5
    except Exception: pass
    return size
def footer(variant, left, right, bottom, src, h=43, size=15, ink="#141414", muted="#5A554B", font="DM Sans", italic=False,
           bleed_right=None, dark=False):
    import te_logo as tl
    if variant not in VARIANTS: variant = "rule_above"
    LW = tl.lockup_width(h); out = []; sty = ' font-style="italic"' if italic else ""
    def text(x, y, anchor="start", maxw=None):
        sz = _fit(src, size, maxw or (right - left - LW - 30), font)
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-weight="500" font-size="{sz:.1f}" fill="{muted}" text-anchor="{anchor}"{sty}>{_esc(src)}</text>')
    if variant == "rule_above":
        top = bottom - h; ry = top - 0.0675 * h - 10
        out.append(f'<rect x="{left:.1f}" y="{ry:.1f}" width="{right - left:.1f}" height="2.4" fill="{ink}"/>')
        out.append(tl.lockup(right, top, h, dark)); text(left, top + 1.68 * h / 1.95); ctop = ry
    elif variant == "divider":
        top = bottom - h; dx = right - LW - 22
        out.append(f'<rect x="{dx:.1f}" y="{top - 0.08 * h:.1f}" width="2" height="{h * 1.05:.1f}" fill="{ink}"/>')
        out.append(tl.lockup(right, top, h, dark)); text(left, top + 0.55 * h, maxw=dx - 30 - left); ctop = top - 0.08 * h
    else:
        top = bottom - h - 12; ly = top + h + 9; x1 = (bleed_right if bleed_right else right + 200) if variant == "logo_underline_bleed" else right
        out.append(tl.lockup(right, top, h, dark))
        out.append(f'<rect x="{right - LW:.1f}" y="{ly:.1f}" width="{x1 - (right - LW):.1f}" height="2.4" fill="{ink}"/>')
        text(left, top + 1.68 * h / 1.95); ctop = top - 0.0675 * h
    return '<g id="te_footer">' + "".join(out) + "</g>", ctop
if __name__ == "__main__" and len(sys.argv) >= 3 and sys.argv[1] == "pick":
    print(pick(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None))
