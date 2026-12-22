from playwright.sync_api import sync_playwright
O='/mnt/user-data/outputs/'
def r(svg,out,W,H,ox,oy,dx=44):
    s=open(O+svg).read().replace('<g id="logo">',f'<g id="logo" transform="translate({dx} 0)">',1)
    s=s.replace('<svg ','<svg style="overflow:visible;position:absolute;left:%dpx;top:%dpx;width:948px;height:1300px" '%(ox,oy),1)
    open('/tmp/s1/r.html','w').write(f'<body style="margin:0;background:#fff">{s}</body>')
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':W,'height':H});pg.goto('file:///tmp/s1/r.html');pg.wait_for_timeout(500);pg.screenshot(path=O+out);b.close()


if __name__=="__main__":
    import sys; slug=sys.argv[1]   # slug in /mnt/user-data/outputs, e.g. stock-today-new
    r(slug+'-feed.svg',slug+'-facebook.png',1080,1350,66,25)
    r(slug+'-tt.svg',slug+'-tiktok.png',1080,1920,66,300)
