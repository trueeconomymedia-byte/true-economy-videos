import sys, base64, subprocess
sys.path.insert(0, "/tmp/tev/scripts")
from te_footer import footer
import te_logo as tl
from PIL import Image, ImageFont
BG = "#FAF8F0"; SRC = "Source: Dollar General Q3 2026 results (13 weeks to 30 Oct 2026), GAAP"
im = Image.open("var/body_bare.png"); bw, bh = im.size
b64 = base64.b64encode(open("var/body_bare.png", "rb").read()).decode()
def fit(t, fam, size, maxw, wt=200):
    fp = subprocess.run(["fc-match", "-f", "%{file}", f"{fam}:weight={wt}"], capture_output=True, text=True).stdout
    f = ImageFont.truetype(fp, 100)
    while f.getlength(t) * size / 100 > maxw and size > 30: size -= 1
    return size
def save(name, parts, W, H):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>' + "".join(parts) + "</svg>"
    open(f"var/{name}.svg", "w").write(s); subprocess.run(["rsvg-convert", "-h", "2048" if H >= W else "", f"var/{name}.svg", "-o", f"var/{name}.png"] if False else ["rsvg-convert", "-w", str(round(2048 * W / max(W, H))), f"var/{name}.svg", "-o", f"var/{name}.png"], check=True)
def img(x, y, w): h = w * bh / bw; return f'<image x="{x}" y="{y}" width="{w}" height="{h:.1f}" href="data:image/png;base64,{b64}"/>', h
def T(x, y, t, size, fam, wt=700, fill="#141414", style="", anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{style}>{t.replace("&","&amp;")}</text>'
# V6 chart first (square-ish 1080x1200): chart on top, one-line headline + italic sub + source at the bottom, logo top right
W, H, M = 1080, 1200, 76; p = []
p.append(tl.logo(W - 40, 40, 58)); pi, ph = img(M - 30, 96, W - 2 * M + 60); p.append(pi)
t = "Dollar General kept 3¢ of every $1"; ts = fit(t, "STIX Two Text", 62, W - 2 * M)
p += [T(M, H - M - 104, t, ts, "STIX Two Text"), T(M, H - M - 58, "From $11.1B of sales to $328M of profit · Q3 2026", 24, "Inter", 400, "#5A554B", ' font-style="italic"'), T(M, H - M + 6, SRC, 15, "Inter", 400, "#5A554B")]
save("V6", p, W, H)
# V7 full-width one-line headline, centred text, 1080x1200, Libre Caslon, logo_underline footer
W, H, M = 1080, 1200, 72; p = []
t = "Dollar General kept 3¢ of every $1"; ts = fit(t, "Libre Caslon Text", 70, W - 2 * M)
p += [T(W / 2, M + ts * 0.8, t, ts, "Libre Caslon Text", anchor="middle"), T(W / 2, M + ts * 0.8 + 46, "Where $11.1B of sales went, Q3 2026 (13 weeks to 30 Oct)", 24, "Inter", 400, "#5A554B", ' font-style="italic"', "middle")]
svg, top = footer("logo_underline", M, W - M, H - 40, SRC, h=40, size=15, bleed_right=W); p.append(svg)
y0 = M + ts * 0.8 + 70; avail = top - 20 - y0; w = min(W - 2 * M + 60, avail * bw / bh); pi, ph = img((W - w) / 2, y0, w); p.append(pi)
save("V7", p, W, H)
# V8 classic two-line headline in PT Serif, 4:5, bleed footer
W, H, M = 1080, 1350, 64; p = []
for i, l in enumerate(["How much of every $1 did", "Dollar General keep?"]): p.append(T(M, M + 58 + i * 66, l, 60, "PT Serif"))
p.append(T(M, M + 58 + 66 + 46, "Sales to profit, Q3 2026 (13 weeks to 30 Oct 2026)", 24, "Inter", 400, "#5A554B", ' font-style="italic"'))
svg, top = footer("logo_underline_bleed", M, W - M, H - 36, SRC, h=40, size=15, bleed_right=W); p.append(svg)
y0 = M + 58 + 66 + 76; avail = top - 16 - y0; w = min(W - 2 * M + 60, avail * bw / bh); pi, ph = img((W - w) / 2, y0, w); p.append(pi)
save("V8", p, W, H)
print("ok")
