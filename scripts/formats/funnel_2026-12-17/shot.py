"""Draw an SVG picture in Chromium (exact label alignment at any size): shot.py in.svg out.png width height"""
import sys
from PIL import Image
from playwright.sync_api import sync_playwright
src,out,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
svg=open(src).read()
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=1080,height=1350),device_scale_factor=3)
    pg.set_content('<style>body{margin:0}svg{display:block}</style>'+svg);pg.wait_for_timeout(400);pg.screenshot(path='/tmp/shot3.png');b.close()
Image.open('/tmp/shot3.png').convert('RGB').resize((w,h),Image.LANCZOS).save(out)
