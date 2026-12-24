"""make_post.py card (TE_CARD_H=1216) -> 1080x1350 picture, even 68 px border, simple footer (source + TE logo). picture.py OUT_PREFIX"""
import re, subprocess, sys
sys.path.insert(0, "/tmp/tev/scripts"); import te_logo
FOOT = ('<text x="68" y="1280" font-family="Liberation Serif" font-style="italic" font-size="17" fill="#5A554B">Source: company annual results for 2025 · converted at 2025 average exchange rates (US Federal Reserve)</text>'
        + te_logo.logo(1012, 1240, 42))
s = open("/tmp/w/toy-makers-simple.svg").read(); m = re.search(r'<svg[^>]*>', s); k = 944/948
open("/tmp/w/pic.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1080 1350" width="1080" height="1350"><rect width="1080" height="1350" fill="#FAF8F0"/><g transform="translate(68 {(1350-1216*k)/2:.2f}) scale({k:.5f})">{s[m.end():s.rindex("</svg>")]}</g>{FOOT}</svg>')
subprocess.run(["rsvg-convert", "-h", "2048", "-w", "1638", "/tmp/w/pic.svg", "-o", sys.argv[1] + "-fb.png"]); subprocess.run(["rsvg-convert", "-w", "1080", "/tmp/w/pic.svg", "-o", sys.argv[1] + "-ig.png"])
