"""Vector 4:5 picture from a te_lib card built with TE_CARD_H=H: equal border B, no gap squeezing. picture.py IN.svg OUT.png B H [bg] [long]"""
import sys,re,subprocess
i,o,B,H=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); bg=sys.argv[5] if len(sys.argv)>5 else "#FAF8F0"; PH=int(sys.argv[6]) if len(sys.argv)>6 else 1350
s=open(i).read(); m=re.search(r'<svg[^>]*>',s); print(m.group(0)); inner=s[m.end():s.rindex('</svg>')]
k=(1080-2*B)/948
open('/tmp/_p.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1080 {PH}"><rect width="1080" height="{PH}" fill="{bg}"/><g transform="translate({B} {(PH-H*k)/2:.2f}) scale({k:.5f})">{inner}</g></svg>')
subprocess.run(["rsvg-convert","-w",str(round(1080*2048/PH)) if PH>=1080 else "2048","/tmp/_p.svg","-o",o],check=True)
