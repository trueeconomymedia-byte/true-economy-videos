import sys, os, math
sys.path.insert(0, "/tmp"); sys.path.insert(0, "/tmp/work")
from te_lib import *
from te_lib import H as CH
from nums import *
SLUG = os.environ.get("SLUG", "cinema-snacks-vs-tickets"); OUT = f"/mnt/user-data/outputs/{SLUG}.svg"
G, TA = "#249972", "#CFC8BC"
c = Card()
if os.environ.get("NOTITLE"): c.title(" ", " ")
else: c.title("Cinemark keeps more from your", "snacks than from your ticket")
c.subtitle("Average per visitor at its US cinemas, July to September 2026, before staff, rent and other bills")
def ticket(x, y, s):
    w, h = 1.7*s, s; r = .17*s
    c.path(f"M{x},{y} H{x+w} V{y+h/2-r} A{r},{r} 0 0 0 {x+w},{y+h/2+r} V{y+h} H{x} V{y+h/2+r} A{r},{r} 0 0 0 {x},{y+h/2-r} Z", "#3670D0")
    c.line(x+w*.68, y+h*.14, x+w*.68, y+h*.88, "#FFFFFF", 3, "5 5")
    for k,wd in ((.3,.38),(.5,.3),(.7,.38)): c.rect(x+w*.16, y+h*k-2, w*wd, 4.5, "#FFFFFF")
def popcorn(x, y, s):
    w = .92*s; t = y+.34*s; b = y+s; n = 5
    for px,py,r in ((.16,.28,.15),(.38,.17,.17),(.62,.15,.17),(.84,.27,.15),(.5,.3,.17),(.28,.33,.13),(.73,.33,.13)): c.circle(x+w*px, y+s*py, r*s, "#F0C33A" if (px*100)%4 else "#F7E5B6")
    ins = .13*w
    for i in range(n):
        a0, a1 = i/n, (i+1)/n; X0_ = lambda a: x+w*a; X1_ = lambda a: x+ins+(w-2*ins)*a
        c.polygon([(X0_(a0),t),(X0_(a1),t),(X1_(a1),b),(X1_(a0),b)], "#D94437" if i%2==0 else "#FFFFFF")
y0 = c.top + 40; base = c.bottom - 26; k = (base-y0)/TK
CW = 412; xa, xb = 0, 948-CW
with c.group("body"):
    for x, tot, cost in ((xa,TK,FC),(xb,SN,SC)):
        yt = base-tot*k; ym = yt+cost*k
        c.rect(x, yt, CW, cost*k, TA); c.rect(x, ym, CW, base-ym, G)
    c.rect(0, base-2, 948, 4, INK)
    ticket(xa, y0-68, 50); popcorn(xb, base-SN*k-86, 70)
with c.group("toplabels"):
    c.text(xa+100, y0-28, f"Ticket: ${TK}", 36, INK, "b"); c.text(xb+80, base-SN*k-28, f"Snacks and drinks: ${SN}", fit("b", f"Snacks and drinks: ${SN}", 36, CW-80), INK, "b")
    for x, tot, cost, left, l1 in ((xa,TK,FC,TL,"goes on film costs"),(xb,SN,SC,SL,"goes on buying them in")):
        yt = base-tot*k; m = yt+cost*k/2
        c.text(x+26, m+6 , f"${cost:.2f}", 48, INK, "b"); c.text(x+26, m+42, l1, 29, INK, "sb")
        m = (yt+cost*k+base)/2
        c.text(x+26, m+12, f"${left:.2f}", 84, "#FFFFFF", "b"); c.text(x+26, m+56, "left for the cinema", 34, "#FFFFFF", "sb")
c.footer(f"It keeps {PT}c of each ticket dollar and {PS}c of each snack dollar")
c.source("Source: Cinemark Q3 2026 results and 10-Q filing, US segment")
c.save(OUT, anim={}, logo=not os.environ.get("NOLOGO")); print("ok")
