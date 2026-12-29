"""render.py IN.svg OUT.png [long side]: convert text to outlines via a PDF (exact positions at every size), then rasterise."""
import sys, subprocess, os
from PIL import Image
s, o = sys.argv[1:3]; lng = int(sys.argv[3]) if len(sys.argv) > 3 else 0
subprocess.run(["rsvg-convert", "-f", "pdf", s, "-o", o + ".pdf"], check=True)
im = Image.open(s.replace(".svg", "_x.png")) if 0 else None
import re
w, h = map(int, re.search(r'width="(\d+)" height="(\d+)"', open(s).read()).groups()); k = (lng / max(w, h)) if lng else 1
subprocess.run(["pdftocairo", "-png", "-singlefile", "-scale-to-x", str(round(w * k) * 2), "-scale-to-y", str(round(h * k) * 2), o + ".pdf", o[:-4]], check=True)
Image.open(o).convert("RGB").resize((round(w * k), round(h * k)), Image.LANCZOS).save(o); os.remove(o + ".pdf")
