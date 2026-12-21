"""picture.py CARD-feed.svg (built with TE_CARD_H=1212) OUT_PREFIX -> even 56 px border, Facebook 1638x2048, Instagram 1080x1350"""
import re, subprocess, sys
s = open(sys.argv[1]).read(); m = re.search(r'<svg[^>]*>', s); B = 56; k = (1080 - 2 * B) / 948
open("/tmp/w/picfull.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1080 1350" width="1080" height="1350"><rect width="1080" height="1350" fill="#FBF9F0"/><g transform="translate({B} {(1350-1212*k)/2:.2f}) scale({k:.5f})">{s[m.end():s.rindex("</svg>")]}</g></svg>')
subprocess.run(["rsvg-convert", "-w", "1638", "-h", "2048", "/tmp/w/picfull.svg", "-o", sys.argv[2] + "-fb.png"], check=True)
subprocess.run(["rsvg-convert", "-w", "1080", "/tmp/w/picfull.svg", "-o", sys.argv[2] + "-ig.png"], check=True)
