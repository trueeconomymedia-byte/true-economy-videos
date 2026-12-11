import sys, base64; sys.path.insert(0,"/tmp/tev/scripts"); sys.path.insert(0,"/tmp")
import te_logo
from PIL import Image
def b64(p): return base64.b64encode(open(p,"rb").read()).decode()
W,H=1080,1350; BG="#FBF9F0"
# E: full-width headline, words-only logo, white bg
im=Image.open("fw.png"); cw=1080-2*72; ch=cw*im.height/im.width
o=[f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
 f'<text x="72" y="128" font-family="Frank Ruhl Libre" font-weight="700" font-size="45" fill="#111111">Which country makes the most solar power?</text>',
 f'<image x="72" y="170" width="{cw}" height="{ch:.0f}" href="data:image/png;base64,{b64("fw.png")}"/>',
 te_logo.logo(W-72, H-72-52, 52, mark=False)]
open("E.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">'+"".join(o)+"</svg>")
print("E chart bottom", 170+ch)
# F: chart first, one-line headline + subheading + source at bottom, no logo, border 80
im=Image.open("cf.png"); B=80; cw=W-2*B; ch=cw*im.height/im.width
o=[f'<rect width="{W}" height="{H}" fill="#FCFBF6"/>',
 f'<image x="{B}" y="{B}" width="{cw}" height="{ch:.0f}" href="data:image/png;base64,{b64("cf.png")}"/>',
 f'<text x="{B}" y="{H-B-112}" font-family="DM Serif Display" font-size="44" fill="#111111">Which country makes the most solar power?</text>',
 f'<text x="{B}" y="{H-B-70}" font-family="Liberation Serif" font-style="italic" font-size="24" fill="#5A554B">Solar electricity, terawatt-hours a year · 10 biggest producers · 2015 vs 2025</text>',
 f'<text x="{B}" y="{H-B-6}" font-family="Liberation Serif" font-style="italic" font-size="16" fill="#5A554B">Source: Our World in Data (Ember, Energy Institute) · checked with China NEA and US EIA</text>']
open("F.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">'+"".join(o)+"</svg>")
print("F chart bottom", B+ch, "text top", H-B-112-50)
