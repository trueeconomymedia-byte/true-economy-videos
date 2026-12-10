import sys; sys.path.insert(0, "/tmp/drafts")
from build import *
M = 64
# R apricot-page 4:5 ranked bars + bracket annotation, full logo
d = D("apricot-page", 1080, 1350); y = d.header("Six of the 10 most valuable", "football clubs are English", "Club value, US dollars, May 2026"); d.key(M, y + 10)
fy = d.footer("full"); p = hbars(d, y + 50, fy - 90, bracket=True)
d.t(d.W - M - 22, fy - 40, "The six English clubs: $31.5bn together", 22, d.nf, d.k["main"], "end"); d.save("R")
# S salmon-ledger 5:4 columns, words logo
d = D("salmon-ledger", 1080, 864); y = d.header("Six of football's 10 most", "valuable clubs are English", "Club value, US dollars · Forbes, May 2026"); d.key(M, y + 6)
fy = d.footer("words"); cols(d, M, d.W - M, y + 40, fy - 10, 18); d.save("S")
# T puce-teal square circles, no logo
d = D("puce-teal", 1080, 1080); y = d.header("Six of football's 10 most", "valuable clubs are English", "Circle area = club value, US dollars, May 2026"); d.key(M, y + 6)
fy = d.footer("none"); circles(d, M, d.W - M, y + 40, fy - 20); d.save("T")
# U vivid-brief 9:10 dot plot, full
d = D("vivid-brief", 1080, 1200); y = d.header("Six of the 10 most valuable", "football clubs are English", "Club value, US dollars · Forbes, May 2026"); d.key(M, y + 6)
fy = d.footer("full"); dots(d, y + 80, fy - 30); d.save("U")
# V open-data 4:5 grouped by country, words
d = D("open-data", 1080, 1350); y = d.header("England has six of the 10", "most valuable football clubs", "Top 10 clubs by value, grouped by country · US dollars, May 2026")
fy = d.footer("words"); bycountry(d, y + 30, fy - 30); d.save("V")
# W mint-ledger square stacked total + list, none
d = D("mint-ledger", 1080, 1080); y = d.header("Half the value of the top 10", "clubs sits in England", "Combined value of the world's 10 most valuable clubs, US dollars, May 2026")
tot = stacked_total(d, y + 30); d.t(M, y + 260, f"All 10 clubs: ${tot:g}bn. The six English clubs: $31.5bn ({31.5/tot*100:.1f}%)", 24, d.nf)
fy = d.footer("none")
yy = y + 320; pitch = (fy - 30 - yy) / 5
for i, (nm, v, cc) in enumerate(CLUBS):
    cx = M + (i // 5) * 480; cy = yy + (i % 5) * pitch + 30
    d.r(cx, cy - 18, 18, 18, {"EN": d.k["main"], "ES": d.k["second"], "FR": d.k["third"], "DE": d.k["rest"]}[cc], 0); d.t(cx + 30, cy, f"{i+1}. {nm}  {money(v)}", 22, d.bf)
d.save("W")
# X sky-paper 5:4 area-true squares, full
d = D("sky-paper", 1080, 864); y = d.header("Six of football's 10 most", "valuable clubs are English", "Square area = club value, US dollars · Forbes, May 2026"); d.key(M, y + 6)
fy = d.footer("full"); squares(d, M, d.W - M, fy - 70, 150); d.save("X")
# Y lavender-note 4:5 rounded bars, labels beside, words
d = D("lavender-note", 1080, 1350); y = d.header("Six of football's 10 most", "valuable clubs are English", "Club value, US dollars · Forbes, May 2026"); d.key(M, y + 10)
fy = d.footer("words"); hbars(d, y + 50, fy - 40); d.save("Y")
# Z terracotta-sage square, big 6 of 10 + compact bars, none
d = D("terracotta-sage", 1080, 1080); y = d.header("Football's most valuable clubs", None, "Top 10 by value, US dollars · Forbes, May 2026")
d.t(M, y + 120, "6 of 10", 120, d.tf, d.k["main"]); d.t(M + tw("6 of 10", *d.tf, 120) + 24, y + 120, "are English clubs, worth $31.5bn together", 24, d.bf, d.k["muted"])
fy = d.footer("none"); hbars(d, y + 170, fy - 30, labw=260); d.save("Z")
# J-M 1080x1350 remixes of the posted card
d = D("quiet-broadsheet", 1080, 1350); y = d.header("Six of football's 10 most", "valuable clubs are English", "Club value (equity plus net debt), US dollars · Forbes, May 2026"); d.key(M, y + 10)
fy = d.footer("full"); hbars(d, y + 50, fy - 80, thin=True); d.t(M, fy - 30, "Together the six English clubs are worth $31.5bn", 24, d.nf); d.save("J")
d = D("butter-ink", 1080, 1350); y = d.header("Six of football's 10 most", "valuable clubs are English", "Club value (equity plus net debt), US dollars · Forbes, May 2026"); d.key(M, y + 10)
fy = d.footer("words"); hbars(d, y + 50, fy - 80, bracket=True); d.t(M, fy - 30, "Together the six English clubs are worth $31.5bn", 24, d.nf); d.save("K")
d = D("red-rule", 1080, 1350); y = d.header("Six of football's 10 most", "valuable clubs are English", "Club value (equity plus net debt), US dollars · Forbes, May 2026"); d.key(M, y + 10)
fy = d.footer("none"); dots(d, y + 90, fy - 80); d.t(M, fy - 30, "Together the six English clubs are worth $31.5bn", 24, d.nf); d.save("L")
d = D("marker-navy", 1080, 1350); y = d.header("Six of football's 10 most", "valuable clubs are English", "Club value (equity plus net debt), US dollars · Forbes, May 2026"); d.key(M, y + 10)
fy = d.footer("full"); cols(d, M, d.W - M, y + 60, fy - 80, 19); d.t(M, fy - 30, "Together the six English clubs are worth $31.5bn", 24, d.nf); d.save("M")
