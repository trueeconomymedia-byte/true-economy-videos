"""User 17 Dec: headline (and the picture's subtitle) left-aligned, thin black dash (v3) above it. v3.py in.svg out.svg picture|video"""
import sys,re
s=open(sys.argv[1]).read();vid=sys.argv[3]=='video';dy=26 if vid else 16
pat=r'<text x="540\.0" y="([\d.]+)"([^>]*?)text-anchor="middle"';ys=[float(m.group(1)) for m in re.finditer(pat,s)]
assert len(ys)==(2 if vid else 3),ys
s=re.sub(pat,lambda m:f'<text x="64.0" y="{float(m.group(1))+dy:.1f}"{m.group(2)}text-anchor="start"',s)
size=60;top=ys[0]+dy-size*.7          # top of the capitals
s=s.replace('</svg>',f'<rect x="64" y="{top-30:.1f}" width="96" height="4" fill="#111111"/></svg>')
open(sys.argv[2],'w').write(s);print(ys,top-35)
