"""make_post.py card (TE_CARD_H=1212) -> Facebook 1638x2048 and Instagram-size 1080x1350 picture with an even 56 px border. picture.py CARD-feed.svg OUT_PREFIX"""
import re, subprocess, sys
s = open(sys.argv[1]).read(); m = re.search(r'<svg[^>]*>', s); B = 56; k = (1080 - 2 * B) / 948
open("/tmp/pic.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1080 1350" width="1080" height="1350"><rect width="1080" height="1350" fill="#FAF8F0"/><g transform="translate({B} {(1350-1212*k)/2:.2f}) scale({k:.5f})">{s[m.end():s.rindex("</svg>")]}</g></svg>')
subprocess.run(["rsvg-convert", "-h", "2048", "-w", "1638", "/tmp/pic.svg", "-o", sys.argv[2] + "-fb.png"])
