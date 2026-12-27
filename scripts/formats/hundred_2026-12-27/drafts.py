#!/usr/bin/env python3
"""A-F looks, R-Z style experiments, J-M remixes for the 27 Dec 2026 Premier post (who earns the world's income, WID 2024 via OWID).
Exact shares 20.67/32.92/38.43/7.97 % of world pre-tax income for the top 1/upper 9/middle 40/bottom 50 % of adults; shown rounded 21/33/38/8."""
import sys,json,subprocess,math,os
sys.path.insert(0,'/tmp/tev/scripts'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont
from te_footer import footer
from te_logo import logo,lockup,lockup_width
import te_headbar as hb
OUT='/tmp/dr/'
G=[("Top 1%",1,21),("Upper 9%",9,33),("Middle 40%",40,38),("Bottom 50%",50,8)]
SH=[20.67,32.92,38.43,7.97]
RAT=[s/p for s,p in zip(SH,(1,9,40,50))]
SRC="Source: World Inequality Database (via Our World in Data), 2024 · income before tax, all adults · rounded"
LIGHT={"#3A6FC4":"#B5CBE6","#17458F":"#B5CBE6","#D94437":"#EFA9A3","#9F130E":"#EFA9A3","#2E8F6C":"#B5D9CB","#0B6348":"#B5D9CB","#E8B83A":"#F5E3B5","#1F2F63":"#C3CFEC","#0D1A45":"#C3CFEC","#9C4A8C":"#E8C3E0","#DD7F2E":"#EFC9AB","#A3978A":"#D9CFBF","#D9CFBF":"#E9E2D6"}
TXT={"#E8B83A":"#B48A0E","#D9CFBF":None,"#A3978A":None,"#DD7F2E":"#A65A0A"}
def esc(t): return t.replace("&","&amp;")
def T(x,y,t,s,f,c,w=500,a="start",it=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{s:.1f}" font-weight="{w}" fill="{c}" text-anchor="{a}"{" font-style=\"italic\"" if it else ""}>{esc(t)}</text>'
def R(x,y,w,h,c,ex=""): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"{ex}/>'
def L(x1,y1,x2,y2,c,w=1.5,d=""): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray=\"{d}\"" if d else ""}/>'
def fw(t,s,fam,wt):
    p=subprocess.run(["fc-match","-f","%{file}",f"{fam}:weight={200 if wt>=700 else 80}"],capture_output=True,text=True).stdout
    return ImageFont.truetype(p,100).getlength(t)*s/100*1.03
def tc(c,ink): return TXT.get(c,c) or ink
class C:
    def __init__(s,name,W,H,bg,ink,muted,cols,tf,bf,B=64,foot="rule_above",letter="",ls="full"):
        s.n=name;s.W=W;s.H=H;s.bg=bg;s.ink=ink;s.mu=muted;s.c=cols;s.tf,s.tw=tf;s.bf=bf;s.B=B;s.o=[];s.foot=foot;s.ls=ls
        if foot and ls!="full":   # logo variants (feedback 8 Dec 13:30): words only / no logo, rule_above layout
            top=H-B+14-40; ry=top-12.7
            s.o.append(R(B,ry,W-2*B,2.4,ink)); s.o.append(T(B,top+34,SRC,15,bf,muted))
            if ls=="text": s.o.append(logo(W-B,top-3,46,mark=False))
            s.bot=ry-34
        elif foot:
            f,s.bot=footer(foot,B,W-B,H-B+14,SRC,h=40,font=bf,size=15,ink=ink,muted=muted,bleed_right=W);s.o.append(f);s.bot-=46
        else: s.bot=H-B
    def add(s,*a): s.o+=a
    def head(s,lines,sub,size=60,bar=None,center=False):
        B=s.B;x=B;sp=hb.spec(bar) if bar else None
        if sp and sp["kind"]=="left": x=B+sp["t"]+sp["gap"]
        while max(fw(l,size,s.tf,s.tw) for l in lines)>s.W-B-x: size-=1
        y0=B
        if sp and sp["kind"]=="top": s.add(hb.svg(bar,B,B,ink=s.ink)); y0=B+sp["t"]+sp["gap"]
        y=y0+size*.74; a="middle" if center else "start"; X=s.W/2 if center else x
        for i,l in enumerate(lines): s.add(T(X,y+i*size*1.1,l,size,s.tf,s.ink,s.tw,a))
        yb=y+(len(lines)-1)*size*1.1
        if sp and sp["kind"]=="left": s.add(hb.svg(bar,B,y0-2,yb+size*.2,ink=s.ink))
        ss=25
        while sub and fw(sub,ss,s.bf,500)>s.W-B-x: ss-=.5
        if sub: s.add(T(X,yb+46,sub,ss,s.bf,s.mu,500,a)); yb+=46
        s.top=yb+34; return s.top
    def flow(s,x,y,w,h,ll=140,rl=110,fs=22,ns=42,node=20,gap=6,straight=False,inside=False,heads=True,lcol=None):
        if heads: s.add(T(x+ll,y+14,"World's adults",19,s.bf,s.mu,600),T(x+w-rl,y+14,"Share of income",19,s.bf,s.mu,600,"end")); y+=28;h-=28
        x0=x+ll;x1=x+w-rl;u=(h-3*gap)/100;yl=yr=y
        for (n,a,b),c in zip(G,s.c):
            la,lb=a*u,b*u;xa,xb=x0+node,x1-node;m=(xa+xb)/2;lt=LIGHT.get(c,c)
            if straight: p=f'M{xa},{yl:.1f}L{xb},{yr:.1f}V{yr+lb:.1f}L{xa},{yl+la:.1f}Z'
            else: p=f'M{xa},{yl:.1f}C{m},{yl:.1f} {m},{yr:.1f} {xb},{yr:.1f}V{yr+lb:.1f}C{m},{yr+lb:.1f} {m},{yl+la:.1f} {xa},{yl+la:.1f}Z'
            s.add(f'<path d="{p}" fill="{lt}"/>',R(x0,yl,node,la,c),R(x1-node,yr,node,lb,c))
            t=tc(c,s.ink); s.add(T(x0-12,yl+la/2+fs*.36+(-9 if a==1 and gap<3 else 8 if a==9 and gap<3 else 0),n,fs,s.bf,t,700,"end"),T(x1+12,yr+lb/2+ns*.36+0,f"{b}%",ns,s.bf,t,700))
            yl+=la+gap;yr+=lb+gap
    def save(s):
        open(OUT+s.n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}"><rect width="{s.W}" height="{s.H}" fill="{s.bg}"/>{"".join(s.o)}</svg>')
        subprocess.run(["rsvg-convert","-w",str(s.W),OUT+s.n+'.svg',"-o",OUT+s.n+'.png'],check=True)
SUB="Share of world income before tax, by income group of adults, 2024"
H2=["The top 1% earn more than twice","as much as the bottom 50%"]
HS=["Who earns the world's income?"]
CH=["#E8B83A","#2E8F6C","#3A6FC4","#D94437"]   # house: gold reveal, green upper, blue middle, red squeezed (locked meanings)
def house(n,W,H,bg,cols,tf,bf="Inter",foot="divider",B=64,ls="full"): return C(n,W,H,bg,"#111111","#5A554B",cols,tf,bf,B,foot,ls=ls)
# ---------------- A-F (house palette, approved headline fonts, built layout variations) ----------------
def A():   # chart first, square, centred text, logo top right
    c=house("A",1080,1080,"#FBF9F0",CH,("Gloock",400),foot=None,B=84)
    t="Who earns the world's income?";z=80
    while fw(t,z,"Gloock",400)>912: z-=1
    yb=1080-84-28; c.add(T(84,yb,SRC,15,c.bf,c.mu)); c.add(T(540,yb-64,SUB,24,c.bf,c.mu,500,"middle"),T(540,yb-64-44,t,z,"Gloock",c.ink,400,"middle"))
    c.add(lockup(1080-40,40,42)); c.flow(84,110,912,yb-64-44-z-70-110); c.save()
def B_():  # full-width headline, left, 5:4 white, words-only logo
    c=house("B",1080,864,"#FFFFFF",CH,("DM Serif Display",400),"Libre Franklin","rule_above",B=72,ls="text")
    y=c.head(["Who earns the world's income?"],SUB,96,None,False); c.flow(72,y,936,c.bot-y,ns=36,fs=20); c.save()
def bare(n,cols,bg,H=800,logo_=True,W=1080):
    c=house(n,W,H,bg,cols,("PT Serif",700),"Libre Franklin","rule_above" if logo_ else None,B=40)
    c.add(T(40,62,SUB,25,c.bf,c.mu))
    if not logo_: c.add(T(40,H-44,SRC,15,c.bf,c.mu))
    c.flow(40,92,W-80,(c.bot if logo_ else H-92)-92); c.save()
def C_(): bare("C-chart",CH,"#FBF9F0",880); subprocess.run(["python3","/tmp/tev/scripts/header_band.py",OUT+"C-chart.png",OUT+"C.png","--title","The top 1% earn more than twice as much as the bottom 50%","--theme","light","--pos","bottom","--corners","square"],check=True)
def D_(): bare("D-chart",CH,"#FBF9F0",800,False); subprocess.run(["python3","/tmp/tev/scripts/article_card.py",OUT+"D-chart.png",OUT+"D.png","--theme","dark","--pos","bottom","--kicker","World income","--title","One adult in a hundred, 21% of the income","--stand","The richest 1% of the world's adults received 21% of all income before tax in 2024. The poorest half got 8%."],check=True)
def E_():  # top dash, 9:10, navy/plum for the two unlocked groups, no logo
    c=house("E",1080,1200,"#FBF9F0",["#E8B83A","#1F2F63","#9C4A8C","#D94437"],("Libre Caslon Text",700),"Work Sans","rule_above",ls="none")
    y=c.head(H2,SUB,54,"top_thick"); c.flow(64,y,952,c.bot-y,node=30,gap=10); c.save()
def F_():  # second-choice chart: paired horizontal bars, share of adults vs share of income
    c=house("F",1080,1350,"#FFFFFF",CH,("Liberation Serif",700),"Inter","logo_underline")
    y=c.head(["Share of adults","vs share of income"],SUB,70,"left_thin_44")
    c.add(R(64,y,22,22,"#D9CFBF"),T(96,y+18,"Share of adults",21,c.bf,c.ink,600),R(330,y,22,22,"#111111"),T(362,y+18,"Share of income (group colour)",21,c.bf,c.ink,600)); y+=64
    h=(c.bot-y)/4; x0=270; u=(1016-200-x0)/50
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=y+i*h; c.add(T(64,yy+h/2+8,n,26,c.bf,tc(k,c.ink),700))
        c.add(R(x0,yy+h*.18,a*u,h*.26,"#D9CFBF"),T(x0+a*u+10,yy+h*.18+h*.13+7,f"{a}% of adults",20,c.bf,c.mu,600))
        c.add(R(x0,yy+h*.50,b*u,h*.26,k),T(x0+b*u+10,yy+h*.50+h*.13+9,f"{b}% of income",24,c.bf,tc(k,c.ink),700))
    c.save()
KITS=[json.loads(l) for l in open('/tmp/kits.out') if l.startswith('{')]
def kit(i,n,W,H,foot,B=64,ls="full"):
    k=KITS[i]; return C(n,W,H,k["bg"],k["ink"],k["muted"],[k["main"],k["second"],k["third"],k["rest"]],tuple(k["fonts"]["title"]),k["fonts"]["body"][0],B,foot,ls=ls)
# ---------------- R-Z style experiments (one approved kit each) ----------------
def Rr(): # times their headcount: share of tax / share of returns
    c=kit(0,"R",1080,864,"logo_underline");y=c.head(["Income for every 1% of adults"],"Each group's share of world income divided by its share of adults, 2024",58,"top_thick")
    v=[s/p for s,p in zip(SH,(1,9,40,50))]; h=(c.bot-y-10)/4; x0=250; u=(1016-150-x0)/v[0]
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=y+i*h+8; w=max(4,v[i]*u); c.add(T(64,yy+h/2+4,n,24,c.bf,c.ink,700),R(x0,yy+10,w,h-34,k if i<3 else "#A3978A"))
        c.add(T(x0+w+12,yy+h/2+2,f"{v[i]:.1f}x" if v[i]>=1 else f"{v[i]:.2f}x",34,c.bf,c.ink,700),T(x0+w+12,yy+h/2+26,f"{b}% of income, {a}% of adults",17,c.bf,c.mu,500))
    c.add(L(x0+u,y,x0+u,c.bot-6,c.mu,1.5,"3 6"),T(x0+u+6,y+2,"1x = an equal share",16,c.bf,c.mu,500));c.save()
def circ(cx,cy,r,col): return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}"/>'
def Ss(): # proportional circles of income share (Statista principle: proportional circles + clear legend)
    c=kit(1,"S",1080,1080,"divider",ls="text");y=c.head(["The world's income, by who gets it"],"Share of world income before tax, 2024, circle area = share",56)
    rmax=128; rs=[rmax*math.sqrt(v/max(SH)) for v in SH]; cx=[64+rs[0],0,0,0]
    cy=y+(c.bot-y-230)/2; cx[1]=cx[0]+rs[0]+rs[1]+40; cx[2]=cx[1]+rs[1]+rs[2]+40; cx[3]=cx[2]+rs[2]+rs[3]+40
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=cy+rmax-rs[i]; c.add(circ(cx[i],yy,rs[i],k))
        c.add(T(cx[i],cy+rmax+44,n,24,c.bf,c.ink,700,"middle"),T(cx[i],cy+rmax+80,f"{b}%",30,c.bf,c.ink,700,"middle"),T(cx[i],cy+rmax+108,"of income",18,c.bf,c.mu,500,"middle"))
    c.add(T(64,cy+rmax+170,"Top 1% = one adult in a hundred. Bottom 50% = half of all adults.",20,c.bf,c.mu,500));c.save()
def Tt(): # butterfly: returns left, tax right (Cato: share of income vs share of tax)
    c=kit(2,"T",1080,1350,"rule_above",ls="none");y=c.head(["Who has what share"],"World, 2024: share of adults (left) and share of income before tax (right)",66,"left_thick_34")
    mid=540;u=(540-64-90)/50;h=(c.bot-y-50)/4
    c.add(T(mid-20,y+20,"Share of adults",22,c.bf,c.mu,600,"end"),T(mid+20,y+20,"Share of income",22,c.bf,c.mu,600));y+=50
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=y+i*h; c.add(T(mid,yy+30,n,24,c.bf,c.ink,700,"middle"))
        bh=h-80; c.add(R(mid-8-a*u,yy+46,a*u,bh,"#D9CFBF"),R(mid+8,yy+46,b*u,bh,k))
        c.add(T(mid-16-a*u,yy+46+bh/2+12,f"{a}%",34,c.bf,c.ink,700,"end"),T(mid+16+b*u,yy+46+bh/2+12,f"{b}%",34,c.bf,c.ink,700))
    c.save()
def U_(): # dumbbell: share of returns to share of tax
    c=kit(3,"U",1080,864,"logo_underline_bleed");y=c.head(["From headcount to income"],"Each group's share of the world's adults (grey dot) and of income (colour dot), 2024",58,"top_thin")
    x0=250;x1=1000;X=lambda v:x0+(x1-x0)*v/60;h=(c.bot-y-56)/4
    for v in (0,20,40,60): c.add(L(X(v),y,X(v),c.bot-40,"#D5CDBD",1.5),T(X(v),c.bot-14,f"{v}%",18,c.bf,c.mu,500,"middle"))
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=y+i*h+h/2; c.add(T(64,yy+8,n,24,c.bf,c.ink,700),L(X(a),yy,X(b),yy,k,6),circ(X(a),yy,12,"#A3978A"),circ(X(b),yy,15,k))
        lo,hi=(a,b) if a<b else (b,a); c.add(T(X(b),yy-26,f"{b}% of income",20,c.bf,c.ink,700,"middle"),T(X(a),yy+42,f"{a}% of adults",17,c.bf,c.mu,500,"middle"))
    c.save()
def treemap(x,y,w,h,vals):
    out=[];tot=sum(vals);rest=list(vals)
    # slice and dice: biggest takes a column, then alternate
    rects=[];horiz=True
    for i,v in enumerate(vals):
        f=v/sum(vals[i:])
        if i==len(vals)-1: rects.append((x,y,w,h));break
        if horiz: rw=w*f; rects.append((x,y,rw,h)); x+=rw; w-=rw
        else: rh=h*f; rects.append((x,y,w,rh)); y+=rh; h-=rh
        horiz=not horiz
    return rects
def Vv(): # treemap of the tax
    c=kit(4,"V",1080,1080,"rule_above",ls="text");y=c.head(["The world's income, in four blocks"],"World income before tax, 2024, block area = share of the total",50)
    rs=treemap(64,y,952,c.bot-y-10,SH)
    for (x,yy,w,h),(n,a,b),k,d in zip(rs,G,c.c,G):
        c.add(R(x+3,yy+3,w-6,h-6,k)); tcol="#111111" if k in("#E8B83A","#D9CFBF","#F5E3B5") else "#FFFFFF"
        c.add(T(x+22,yy+48,n,26,c.bf,tcol,700),T(x+22,yy+96,f"{b}%",44,c.bf,tcol,700),T(x+22,yy+128,f"{d[1]}% of adults",22,c.bf,tcol,500))
    c.save()
def Ww(): # alluvial, no gaps (freerangestats: removing gaps makes each side read like a stacked bar)
    c=kit(5,"W",1080,810,"logo_underline",ls="none");y=c.head(["Who earns the world's income"],"Share of the world's adults (left) and of income before tax (right), 2024",54)
    c.flow(64,y,952,c.bot-y,gap=0,node=60,ns=34,fs=20,straight=True);c.save()
def Xx(): # two 100% bars: the adults, then the income (stacked-bar comparison)
    c=kit(6,"X",1080,1200,"rule_above");y=c.head(["Same people,","very different shares"],"The world's adults (top bar) and world income before tax (bottom bar), 2024",62,"left_thin_34")
    bw=952;bh=150;cols=[k if n!="Bottom 50%" else "#A3978A" for (n,a,b),k in zip(G,c.c)]
    for row,(lab,idx) in enumerate((("Share of adults",1),("Share of income",2))):
        yy=y+30+row*((c.bot-y-30)/2); c.add(T(64,yy+20,lab,24,c.bf,c.mu,600)); x=64
        for g,k in zip(reversed(G),reversed(cols)):
            w=bw*g[idx]/100; c.add(R(x,yy+40,max(w-3,2),bh,k))
            if w>=150: c.add(T(x+10,yy+40+bh+34,g[0],19,c.bf,c.ink,700),T(x+10,yy+40+bh+62,f"{g[idx]}%",24,c.bf,c.ink,700))
            x+=w
        c.add(T(64,yy+40+bh+100,"  ·  ".join(f"{g[0]} {g[idx]}%" for g in reversed(G)),19,c.bf,c.mu,500))
    c.save()
def Yy(): # big number hero (Lemonly: one key number large)
    c=kit(7,"Y",1080,1080,"divider",ls="text");y=c.head(["One adult in a hundred"],"Richest 1% of the world's adults, share of income before tax, 2024",56)
    c.add(T(64,y+250,"21%",300,c.tf,c.c[0],c.tw))
    c.add(T(64,y+310,"of all income, more than twice the poorest half of adults (8%)",22,c.bf,c.ink,600))
    by=y+370;bw=952;x=64
    for (n,a,b),k in zip(G,c.c):
        w=bw*b/100;c.add(R(x,by,w-3,60,k if n!="Bottom 50%" else "#A3978A"),T(x+10,by+100,n,19,c.bf,c.ink,700),T(x+10,by+128,f"{b}%",22,c.bf,c.mu,600));x+=w
    c.save()
def Zz(): # unit chart: 100 returns, each square a return, tax share written per group
    c=kit(8,"Z",1080,1350,"logo_underline_bleed",ls="none");y=c.head(["If the world had 100 adults"],"Each square is 1% of the world's adults, coloured by income group. Share of income before tax, 2024",58,"top_thick")
    sz=60;g=10;x0=64;cols=10;yy=y+20;i=0
    order=list(reversed(list(zip(G,c.c))))
    for (n,a,b),k in order:
        for j in range(a): c.add(R(x0+(i%cols)*(sz+g),yy+(i//cols)*(sz+g),sz,sz,k if n!="Bottom 50%" else "#A3978A")); i+=1
    lx=x0+cols*(sz+g)+20; ly=yy
    for (n,a,b),k in zip(G,c.c):
        c.add(R(lx,ly,24,24,k if n!="Bottom 50%" else "#A3978A"),T(lx+34,ly+21,n,22,c.bf,c.ink,700),T(lx+34,ly+60,f"get {b}%",34,c.bf,c.ink,700),T(lx+34,ly+86,"of income",17,c.bf,c.mu,500)); ly+=140
    c.save()
# ---------------- J-M remixes of today's post (1080x1350, same information) ----------------
def vflow(c,x,y,w,h,order,gap=8,node=24):
    u=(w-gap*3)/100;xa=xb=x;yt=y+40;yb=y+h-60;out=[]
    c.add(T(x,y+20,"World's adults",20,c.bf,c.mu,600),T(x+w,y+20,"Middle 40% · Upper 9% · Top 1%",20,c.bf,c.ink,700,"end"),T(x+w,y+h+22,"Share of income",20,c.bf,c.mu,600,"end"))
    for (n,a,b),k in order:
        la,lb=a*u,b*u;m=(yt+node+yb-node)/2;lt=LIGHT.get(k,k)
        c.add(f'<path d="M{xa:.1f},{yt+node}C{xa:.1f},{m} {xb:.1f},{m} {xb:.1f},{yb-node}H{xb+lb:.1f}C{xb+lb:.1f},{m} {xa+la:.1f},{m} {xa+la:.1f},{yt+node}Z" fill="{lt}"/>',R(xa,yt,la,node,k),R(xb,yb-node,lb,node,k))
        if a>=50: c.add(T(xa+la/2,yt-10,n,20,c.bf,tc(k,c.ink),700,"middle"))
        c.add(T(xb+lb/2,yb+44,f"{b}%",40,c.bf,tc(k,c.ink),700,"middle")); xa+=la+gap;xb+=lb+gap
    return order
def J():
    c=kit(9,"J",1080,1350,"rule_above");y=c.head(H2,SUB,52,"left_thick_44");cols=c.c[:3]+["#A3978A"]
    order=list(zip(reversed(G),[cols[3],cols[2],cols[1],cols[0]]));vflow(c,64,y+10,952,c.bot-y-50,order)
    c.save()
def K(): # league-table rows with mini bars
    c=kit(10,"K",1080,1350,"divider",ls="text");y=c.head(["Who earns the","world's income?"],SUB,72,"top_thin")
    c.add(T(64,y+20,"Group",20,c.bf,c.mu,600),T(330,y+20,"Share of adults",20,c.bf,c.mu,600),T(700,y+20,"Share of income",20,c.bf,c.mu,600));y+=40
    h=(c.bot-y)/4;u=260/50
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=y+i*h;c.add(L(64,yy,1016,yy,"#D5CDBD",1.5),T(64,yy+h/2+10,n,30,c.bf,c.ink,700))
        c.add(R(330,yy+h/2-16,a*u,32,"#A3978A"),T(330+a*u+10,yy+h/2+10,f"{a}%",28,c.bf,c.ink,700))
        c.add(R(700,yy+h/2-16,b*u,32,k),T(700+b*u+10,yy+h/2+10,f"{b}%",28,c.bf,c.ink,700))
    c.save()
def LL(): # gap bars: share of tax minus share of returns, true scale
    c=kit(11,"L",1080,1350,"logo_underline",ls="none");y=c.head(["More, or less, than","their headcount"],"Share of world income minus share of adults, percentage points, 2024",64)
    z=600;u=(z-64-160)/42;h=(c.bot-y-20)/4
    c.add(L(z,y,z,c.bot-10,c.ink,2.5))
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=y+i*h+h/2+20;d=SH[i]-(1,9,40,50)[i];w=abs(d)*u
        c.add(T(64,yy-58,n,26,c.bf,c.ink,700),T(64+fw(n,26,c.bf,700)+12,yy-58,f"{a}% of adults, {b}% of income",18,c.bf,c.mu,500))
        if d>=0: c.add(R(z,yy-28,max(w,3),56,k),T(z+max(w,3)+12,yy+10,f"+{d:.0f} pts" if d>=1 else f"+{d:.1f} pts",30,c.bf,c.ink,700))
        else: c.add(R(z-w,yy-28,w,56,k),T(z-w-12,yy+10,f"{d:.0f} pts",30,c.bf,c.ink,700,"end"))
    c.save()
def M(): # flow reversed: bottom 75% on top, labels carry dollars
    c=kit(12,"M",1080,1350,"rule_above");y=c.head(["Who gets the world's","income?"],SUB,60,"top_thick")
    global G
    G0=G; G=list(reversed(G0)); cols=list(reversed(c.c[:3]+["#A3978A"])); c.c=cols
    c.flow(64,y,952,c.bot-y-40,node=26,gap=10,ns=40,rl=140)
    G=G0; c.save()
def B2(W=1080,H=864,out="B2"):  # user 22 Dec: B, better balanced and spaced, thick dash above the headline
    c=house(out,W,H,"#FFFFFF",CH,("DM Serif Display",400),"Libre Franklin",None,B=72)
    B=72; sp=hb.spec("top_thick"); c.add(hb.svg("top_thick",B,B,ink=c.ink))
    t="Who earns the world's income?"; z=78
    while fw(t,z,"DM Serif Display",400)>W-2*B: z-=1
    y=B+sp["t"]+sp["gap"]+z*.74; c.add(T(B,y,t,z,"DM Serif Display",c.ink,400))
    y+=46; c.add(T(B,y,SUB,24,c.bf,c.mu,500))
    # footer: rule, source left, words-only logo right, source baseline level with the logo's last line
    fb=H-B; lh=44; ry=fb-lh-22
    c.add(R(B,ry,W-2*B,2.4,c.ink),logo(W-B,fb-lh,lh,mark=False),T(B,fb-6,SRC,15,c.bf,c.mu))
    top=y+60; bot=ry-40; lab=150; x0=B+lab; x1=W-B-lab
    c.add(T(x0,top,"World's adults",19,c.bf,c.mu,600),T(x1,top,"Share of income",19,c.bf,c.mu,600,"end"))
    y0=top+20; h=bot-y0; gap=7; node=20; u=(h-gap*3)/100; yl=yr=y0
    for (n,a,b),k in zip(G,c.c):
        la,lb=a*u,b*u; xa,xb=x0+node,x1-node; m=(xa+xb)/2; lt=LIGHT.get(k,k)
        c.add(f'<path d="M{xa},{yl:.1f}C{m},{yl:.1f} {m},{yr:.1f} {xb},{yr:.1f}V{yr+lb:.1f}C{m},{yr+lb:.1f} {m},{yl+la:.1f} {xa},{yl+la:.1f}Z" fill="{lt}"/>',R(x0,yl,node,la,k),R(x1-node,yr,node,lb,k))
        t2=tc(k,c.ink); ly=yl+la/2+8+(-4 if a==1 else 4 if a==9 else 0)
        c.add(T(x0-14,ly,n,22,c.bf,t2,700,"end"),T(x1+14,yr+lb/2+15,f"{b}%",42,c.bf,t2,700))
        yl+=la+gap; yr+=lb+gap
    c.save()
def M2(): # user 27 Dec: M, but top 1% at the top and bottom 50% at the bottom
    c=kit(12,"M2",1080,1350,"rule_above");y=c.head(["Who gets the world's","income?"],SUB,60,"top_thick")
    c.c=c.c[:3]+["#A3978A"]
    c.flow(64,y,952,c.bot-y-40,node=26,gap=10,ns=40,rl=140)
    c.save()
