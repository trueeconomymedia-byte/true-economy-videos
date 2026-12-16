#!/usr/bin/env python3
"""A-F looks, R-Z style experiments, J-M remixes for the 16 Dec 2026 post. Exact: 1/11/37/51 % of stocks for 50/40/9/1 % of households."""
import sys,json,subprocess,math,os
sys.path.insert(0,'/tmp/tev/scripts'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont
from te_footer import footer
from te_logo import logo,lockup,lockup_width
import te_headbar as hb
OUT='/tmp/dr/'
G=[("Top 1%",1,51),("Upper 9%",9,37),("Middle 40%",40,11),("Bottom 50%",50,1)]
D=["$32.9tn","$24.0tn","$7.4tn","$0.4tn"]
SRC="Source: Federal Reserve, Q2 2026 · held by US households, excl. 401(k)s · rounded"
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
    def __init__(s,name,W,H,bg,ink,muted,cols,tf,bf,B=64,foot="rule_above",letter=""):
        s.n=name;s.W=W;s.H=H;s.bg=bg;s.ink=ink;s.mu=muted;s.c=cols;s.tf,s.tw=tf;s.bf=bf;s.B=B;s.o=[];s.foot=foot
        if foot:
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
        if heads: s.add(T(x+ll,y+14,"US households",19,s.bf,s.mu,600),T(x+w-rl,y+14,"Their stocks",19,s.bf,s.mu,600,"end")); y+=28;h-=28
        x0=x+ll;x1=x+w-rl;u=(h-3*gap)/100;yl=yr=y
        for (n,a,b),c in zip(G,s.c):
            la,lb=a*u,b*u;xa,xb=x0+node,x1-node;m=(xa+xb)/2;lt=LIGHT.get(c,c)
            if straight: p=f'M{xa},{yl:.1f}L{xb},{yr:.1f}V{yr+lb:.1f}L{xa},{yl+la:.1f}Z'
            else: p=f'M{xa},{yl:.1f}C{m},{yl:.1f} {m},{yr:.1f} {xb},{yr:.1f}V{yr+lb:.1f}C{m},{yr+lb:.1f} {m},{yl+la:.1f} {xa},{yl+la:.1f}Z'
            s.add(f'<path d="{p}" fill="{lt}"/>',R(x0,yl,node,la,c),R(x1-node,yr,node,lb,c))
            t=tc(c,s.ink); s.add(T(x0-12,yl+la/2+fs*.36,n,fs,s.bf,t,700,"end"),T(x1+12,yr+lb/2+ns*.36+(12 if b==1 else -4 if b==11 else 0),f"{b}%",ns,s.bf,t,700))
            yl+=la+gap;yr+=lb+gap
    def save(s):
        open(OUT+s.n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}"><rect width="{s.W}" height="{s.H}" fill="{s.bg}"/>{"".join(s.o)}</svg>')
        subprocess.run(["rsvg-convert","-w",str(s.W),OUT+s.n+'.svg',"-o",OUT+s.n+'.png'],check=True)
H2=["The top 1% own more stock","than the other 99%"]; SUB="Stocks and funds owned by US households, by wealth group"
P4=["#E8B83A","#9F130E","#3A6FC4","#A3978A"]
def house(n,W,H,bg,cols,tf,bf="Inter",foot="divider",B=64): return C(n,W,H,bg,"#111111","#5A554B",cols,tf,bf,B,foot)
def A():   # chart first, square
    c=house("A",1080,1080,"#FBF9F0",["#D94437","#1F2F63","#3A6FC4","#A3978A"],("Gloock",400),foot=None,B=72)
    t="Who owns America's stocks?";z=96
    while fw(t,z,"Gloock",400)>936: z-=1
    yb=1080-72-16; c.add(T(72,yb,SRC,15,c.bf,c.mu)); c.add(T(72,yb-64,SUB+", Q2 2026",24,c.bf,c.mu),T(72,yb-64-44,t,z,"Gloock",c.ink,400))
    c.add(lockup(1080-40,40,42)); c.flow(72,100,936,yb-64-44-z-70-96); c.save()
def B_():  # full-width centred, 5:4 white
    c=house("B",1080,864,"#FFFFFF",["#17458F","#3A6FC4","#2E8F6C","#A3978A"],("DM Serif Display",400),"Libre Franklin","logo_underline")
    y=c.head(["Who owns America's stocks?"],SUB,112,None,True); c.flow(64,y,952,c.bot-y,ns=38); c.save()
def bare(n,cols,bg,H=800,logo_=True):
    c=house(n,1080,H,bg,cols,("PT Serif",700),"Libre Franklin","rule_above" if logo_ else None,B=40)
    c.add(T(40,62,SUB,25,c.bf,c.mu)); 
    if not logo_: c.add(T(40,H-44,SRC,15,c.bf,c.mu))
    c.flow(40,92,1000,(c.bot if logo_ else H-92)-92); c.save()
def C_(): bare("C-chart",["#E8B83A","#1F2F63","#3A6FC4","#A3978A"],"#FBF9F0",860); subprocess.run(["python3","/tmp/tev/scripts/header_band.py",OUT+"C-chart.png",OUT+"C.png","--title","The top 1% own more stock than the other 99%","--theme","dark","--pos","top","--corners","round"],check=True)
def D_(): bare("D-chart",["#9F130E","#D94437","#3A6FC4","#A3978A"],"#FBF9F0",800,False); subprocess.run(["python3","/tmp/tev/scripts/article_card.py",OUT+"D-chart.png",OUT+"D.png","--theme","light","--pos","top","--kicker","Stock ownership","--title","Half the stock, one in a hundred households","--stand","The wealthiest 1% of US households hold 51% of the stocks and funds that households own. The bottom half hold about 1%."],check=True)
def E_():
    c=house("E",1080,1200,"#FBF9F0",["#1F2F63","#2E8F6C","#E8B83A","#A3978A"],("Frank Ruhl Libre",700),"Work Sans","logo_underline_bleed")
    y=c.head(H2,SUB,66,"left_thick_34"); c.flow(64,y,952,c.bot-y,node=34,gap=10); c.save()
def F_():  # two columns, second-choice chart
    c=house("F",1080,1350,"#FFFFFF",["#D94437","#17458F","#3A6FC4","#A3978A"],("Libre Caslon Text",700),"Inter","rule_above")
    y=c.head(["Two ways to split America"],"US households by wealth, and the stocks and funds they own",70,"top_thin")
    cols2(c,64,y,952,c.bot-y); c.save()
def cols2(c,x,y,w,h):
    bw=250;xa=x+150;xb=x+w-130-bw;c.add(T(xa,y+16,"US households",22,c.bf,c.ink,700),T(xb,y+16,"Their stocks",22,c.bf,c.ink,700));y+=34;h-=34
    u=h/100;yl=yr=y
    for (n,a,b),k in zip(G,c.c):
        c.add(R(xa,yl,bw,a*u-2,k),R(xb,yr,bw,b*u-2,k),L(xa+bw+6,yl,xb-6,yr,"#A3978A",1.5,"3 6"))
        t=tc(k,c.ink);c.add(T(xa-14,yl+a*u/2+8,n,22,c.bf,t,700,"end"),T(xb+bw+14,yr+b*u/2+15,f"{b}%",42,c.bf,t,700)); yl+=a*u;yr+=b*u
    c.add(L(xa+bw+6,y+h,xb-6,y+h,"#A3978A",1.5,"3 6"))
KITS=[json.loads(l) for l in open('/tmp/kits.out') if l.startswith('{')]
def kit(i,n,W,H,foot,B=64):
    k=KITS[i]; return C(n,W,H,k["bg"],k["ink"],k["muted"],[k["main"],k["second"],k["third"],k["rest"]],tuple(k["fonts"]["title"]),k["fonts"]["body"][0],B,foot)
def Rr(): # skyscraper: width=households, area=stock share
    c=kit(0,"R",1080,1080,"logo_underline");y=c.head(["The stock skyline"],"Width = share of US households. Area = share of the stocks they own.",64,"top_thick")
    W=952;base=c.bot-62;h=base-y-10;u=h/51;x=1016   # height = share/width
    for (n,a,b),k in zip(G,c.c):
        w=a*W/100;x-=w;ht=b/a*u;c.add(R(x,base-ht,w-(2 if a>1 else 0),ht,k)); 
        if n=="Top 1%": c.add(T(x-18,base-ht+46,"Top 1%",30,c.bf,tc(k,c.ink),700,"end"),T(x-18,base-ht+112,"51%",64,c.bf,tc(k,c.ink),700,"end"),T(x-18,base-ht+146,"of the stocks",22,c.bf,c.mu,500,"end"))
        else: c.add(T(x+w/2,base-ht-14,f"{b}%",34,c.bf,tc(k,c.ink),700,"middle"),T(x+w/2,base+30,n,20,c.bf,c.ink,600,"middle"))
    c.add(R(64,base,952,2.5,c.ink));c.save()
def Ss(): # 88 to 1
    c=kit(1,"S",1080,940,"divider");y=c.head(["For every $1 of stock the bottom half own,","the top 1% own $88"],"US households, stocks and funds, Q2 2026. One square = one dollar.",50,"left_thin_34")
    g=8;cols=11;sz=(952-200-10*g)/11;x=1016-(cols*(sz+g)-g);y+=40
    for i in range(88): c.add(R(x+(i%cols)*(sz+g),y+(i//cols)*(sz+g),sz,sz,c.c[0]))
    c.add(R(64,y,sz,sz,c.c[1]),T(64,y-14,"Bottom 50%",22,c.bf,c.c[1],700),T(x,y-14,"Top 1%",22,c.bf,c.c[0],700),T(64,y+sz+36,"$374bn",26,c.bf,c.ink,700),T(64,y+sz+62,"in total",18,c.bf,c.mu))
    c.add(T(64,y+sz+130,"$32.9tn",26,c.bf,c.ink,700),T(64,y+sz+156,"for the top 1%",18,c.bf,c.mu));c.save()
def Tt(): # Lorenz
    c=kit(2,"T",1080,864,"rule_above");y=c.head(["Line up every household, poorest first"],"Running share of the stocks owned as you walk from the poorest US household to the richest",60)
    x0,x1=150,820;y0=c.bot-46;h=y0-y-6;X=lambda p:x0+(x1-x0)*p/100;Y=lambda p:y0-h*p/100
    for v in (0,25,50,75,100): c.add(L(x0,Y(v),x1,Y(v),"#D5CDBD",1.5),T(x0-12,Y(v)+6,f"{v}%",18,c.bf,c.mu,500,"end"))
    pts=[(0,0),(50,1),(90,12),(99,49),(100,100)]
    c.add(L(X(0),Y(0),X(100),Y(100),c.mu,2,"4 7"),T(X(44),Y(52),"if shared equally",18,c.bf,c.mu,500,"end"))
    c.add('<polygon points="'+" ".join(f"{X(a):.1f},{Y(b):.1f}" for a,b in pts)+f'" fill="{LIGHT[c.c[1]]}" opacity="1"/>','<polyline points="'+" ".join(f"{X(a):.1f},{Y(b):.1f}" for a,b in pts)+f'" fill="none" stroke="{c.c[1]}" stroke-width="5" stroke-linejoin="round"/>')
    for a,b in pts[1:]: c.add(f'<circle cx="{X(a)}" cy="{Y(b)}" r="8" fill="{c.c[0] if a==100 else c.c[1]}"/>')
    c.add(T(X(50),Y(1)-16,"1%",26,c.bf,c.ink,700,"middle"),T(X(90)-14,Y(12)-10,"12%",26,c.bf,c.ink,700,"end"),T(X(99)+18,Y(49)+4,"First 99% own",20,c.bf,c.ink,600),T(X(99)+18,Y(49)+36,"49%",30,c.bf,c.c[1],700),T(X(100)+18,Y(100)+20,"Top 1% adds",20,c.bf,c.ink,600),T(X(100)+18,Y(100)+54,"51%",34,c.bf,"#A65A0A",700))
    for v,t in ((0,"Poorest"),(50,"50%"),(90,"90%"),(100,"Richest")): c.add(T(X(v),y0+30,t,18,c.bf,c.mu,500,"middle"))
    c.save()
def arc(cx,cy,r0,r1,a0,a1):
    p=lambda r,a:(cx+r*math.cos(a),cy-r*math.sin(a));l=1 if abs(a0-a1)>math.pi else 0
    a,b,d,e=p(r1,a0),p(r1,a1),p(r0,a1),p(r0,a0);return f'M{a[0]:.1f},{a[1]:.1f}A{r1},{r1} 0 {l} 1 {b[0]:.1f},{b[1]:.1f}L{d[0]:.1f},{d[1]:.1f}A{r0},{r0} 0 {l} 0 {e[0]:.1f},{e[1]:.1f}Z'
def U_(): # two nested half rings
    c=kit(3,"U",1080,864,"divider");y=c.head(["The top 1% take half the ring"],"Inner ring: US households. Outer ring: the stocks and funds they own.",58,"top_thin")
    cx=540;cy=c.bot-34;R1=min(cy-y-30,385)
    for r0,r1,i in ((R1*.45,R1*.66,1),(R1*.70,R1,2)):
        a=math.pi
        for g,k in reversed(list(zip(G,c.c))):
            b=a-g[i]/100*math.pi; c.add(f'<path d="{arc(cx,cy,r0,r1,a,b)}" fill="{k}" stroke="{c.bg}" stroke-width="3"/>');m=(a+b)/2
            if i==2 and g[2]>1: c.add(T(cx+(r0+r1)/2*math.cos(m),cy-(r0+r1)/2*math.sin(m)+14,f"{g[2]}%",40 if g[2]>20 else 30,c.bf,"#FFFFFF",700,"middle"))
            if i==2: 
                q=r1+16;an="end" if math.cos(m)<-.15 else "start" if math.cos(m)>.15 else "middle"
                if g[2]>1: c.add(T(cx+q*math.cos(m),cy-q*math.sin(m)+4,g[0],21,c.bf,tc(k,c.ink),700,an))
                else: c.add(T(cx-R1,cy+26,"Bottom 50%: 1%",21,c.bf,c.ink,700))
            a=b
    c.add(T(cx,cy-50,"Households inside,",20,c.bf,c.mu,500,"middle"),T(cx,cy-24,"stocks outside",20,c.bf,c.mu,500,"middle"));c.save()
def Vv(): # 51 v 49 columns
    c=kit(4,"V",1080,1200,"rule_above");y=c.head(["One per cent on one side,","everyone else on the other"],SUB+", % of total",62,"left_thick_44")
    base=c.bot-74;h=base-y-64;u=h/51;bw=300;xa=110;xb=520
    c.add(R(xa,base-51*u,bw,51*u,c.c[0]),T(xa+bw/2,base-51*u-18,"51%",60,c.bf,c.c[0],700,"middle"),T(xb+bw/2,base-49*u-18,"49%",60,c.bf,c.ink,700,"middle"))
    yy=base
    for (n,a,b),k in list(zip(G,c.c))[:0:-1]:
        yy-=b*u;c.add(R(xb,yy,bw,b*u-(2 if b>1 else 0),k))
        if b>1: c.add(T(xb+bw/2,yy+b*u/2+9,f"{n}: {b}%",26,c.bf,"#FFFFFF",700,"middle"))
        else: c.add(T(xb+bw+14,yy+b*u/2+1,"Bottom 50%: 1%",21,c.bf,c.ink,700))
    c.add(R(64,base,952,2.5,c.ink),T(xa+bw/2,base+40,"Top 1% of households",26,c.bf,c.ink,700,"middle"),T(xb+bw/2,base+40,"The other 99%",26,c.bf,c.ink,700,"middle"));c.save()
def Ww(): # waterfall
    c=kit(5,"W",1080,810,"logo_underline");y=c.head(["Building up all of America's stocks"],"Each group's share of the stocks and funds US households own",60,"top_thick")
    base=c.bot-44;h=base-y-34;u=h/100;cum=0;bw=150;st=(952-bw)/4
    its=list(reversed(list(zip(G,c.c))))
    for i,((n,a,b),k) in enumerate(its):
        x=64+i*st;top=base-(cum+b)*u;c.add(R(x,top,bw,b*u,k),T(x+bw/2,top-12,f"{b}%" if i==0 else f"+{b}%",32,c.bf,tc(k,c.ink),700,"middle"),T(x+bw/2,base+32,n,20,c.bf,c.ink,600,"middle"))
        c.add(L(x+bw,top,x+st,top,c.mu,1.5,"3 5"));cum+=b
    x=64+4*st;c.add(R(x,base-100*u,bw,100*u,"#A3978A"),T(x+bw/2,base-100*u-12,"100%",32,c.bf,c.ink,700,"middle"),T(x+bw/2,base+32,"All stocks",20,c.bf,c.ink,600,"middle"),R(64,base,952,2.5,c.ink));c.save()
def Xx(): # dollars
    c=kit(6,"X",1080,810,"rule_above");y=c.head(["Who holds the $64.6 trillion?"],"Stocks and funds owned by US households, by wealth group, trillions of dollars",66)
    h=(c.bot-y)/4;v=[32.9,24.0,7.4,.4]
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        yy=y+i*h;w=v[i]/32.9*620;c.add(T(64,yy+h/2+8,n,25,c.bf,c.ink,700),R(236,yy+14,w,h-28,k if i<3 else "#A3978A"),T(236+w+14,yy+h/2+3,D[i],32,c.bf,c.ink,700),T(236+w+14,yy+h/2+30,f"{b}%",20,c.bf,c.mu,600))
    c.save()
def Yy(): # donut
    c=kit(7,"Y",1080,1080,"divider");y=c.head(["Half of it belongs to the top 1%"],SUB,60,"top_thin")
    Rr=(c.bot-y)/2-48;cx=540;cy=y+Rr+62;a=math.pi/2
    for (n,x,b),k in zip(G,c.c):
        e=a-b/100*2*math.pi;k2=k if b>1 else "#A3978A";c.add(f'<path d="{arc(cx,cy,Rr*.58,Rr,a,e)}" fill="{k2}" stroke="{c.bg}" stroke-width="4"/>');m=(a+e)/2;q=Rr+22;cs=math.cos(m);an="start" if cs>0 else "end"
        X,Y=cx+q*cs,cy-q*math.sin(m)
        if b==1: X+=30;Y-=4;an='middle'
        if b==11: X-=10;Y-=34
        if b>1: c.add(T(X,Y,n,24,c.bf,tc(k,c.ink),700,an),T(X,Y+38,f"{b}%",38,c.bf,tc(k,c.ink),700,an))
        else: c.add(T(X,Y,n+": 1%",22,c.bf,c.ink,700,an))
        a=e
    c.add(T(cx,cy-4,"$64.6tn",54,c.bf,c.ink,700,"middle"),T(cx,cy+32,"held by US households",20,c.bf,c.mu,500,"middle"));c.save()
def Zz(): # upright and inverted pyramids
    c=kit(8,"Z",1080,864,"logo_underline_bleed");y=c.head(["The pyramid turns upside down"],"US households by wealth group, and the stocks and funds they own",62,"top_thick")
    h=(c.bot-y-34)/4;cs=(340,790);u=390/51
    c.add(T(cs[0],y+14,"Share of households",21,c.bf,c.ink,700,"middle"),T(cs[1],y+14,"Share of stocks",21,c.bf,c.ink,700,"middle"));y+=30
    for i,((n,a,b),k) in enumerate(zip(G,c.c)):
        k=k if i<3 else "#A3978A";yy=y+i*h;c.add(T(64,yy+h/2+4,n,20,c.bf,c.ink,700))
        for cx,v in zip(cs,(a,b)):
            w=v*u*(.74 if 0 else .72);c.add(R(cx-w/2,yy+4,w,h-8,k))
            if v>9: c.add(T(cx,yy+h/2+10,f"{v}%",30,c.bf,"#111111" if k=="#E8B83A" else "#FFFFFF",700,"middle"))
            else: c.add(T(cx+w/2+10,yy+h/2+10,f"{v}%",28,c.bf,c.ink,700))
    c.save()
def J(): # straight bands, big labels inside
    c=kit(9,"J",1080,1350,"rule_above");y=c.head(H2,SUB,64,"left_thick_34");c.c[3]="#A3978A";c.flow(64,y,952,c.bot-y,straight=True,node=44,gap=8,ns=46);c.save()
def K(): # paired columns
    c=kit(10,"K",1080,1350,"divider");y=c.head(["Share of households","vs share of stocks"],"US households by wealth group, and the stocks and funds they own",72,"top_thick")
    c.add(R(64,y,20,20,"#A3978A"),T(94,y+17,"Share of households",21,c.bf,c.ink,600),R(330,y,20,20,c.c[0]),T(360,y+17,"Share of stocks",21,c.bf,c.ink,600));y+=70
    base=c.bot-44;u=(base-y-20)/51;st=952/4
    for i,(n,a,b) in enumerate(reversed(G)):
        x=64+i*st+14;bw=96
        for j,(v,k) in enumerate(((a,"#A3978A"),(b,c.c[0]))): c.add(R(x+j*(bw+6),base-v*u,bw,v*u,k),T(x+j*(bw+6)+bw/2,base-v*u-12,f"{v}%",32,c.bf,c.ink if j==0 else c.c[0],700,"middle"))
        c.add(T(x+bw+3,base+34,n,22,c.bf,c.ink,700,"middle"))
    c.add(R(64,base,952,2.5,c.ink));c.save()
def LL(): # cumulative steps
    c=kit(11,"L",1080,1350,"logo_underline");y=c.head(["99% of households still","own less than half"],"Running total of the stocks US households own, adding wealth groups from the bottom",66)
    rows=[("Bottom 50%",50,[1]),("Bottom 90%",90,[1,11]),("Bottom 99%",99,[1,11,37]),("Everyone",100,[1,11,37,51])];cc=["#A3978A",c.c[2],c.c[1],c.c[0]];h=(c.bot-y-40)/4;x0=230;w=640;y+=36
    for v in(50,100): c.add(L(x0+w*v/100,y,x0+w*v/100,y+4*h-10,"#A3978A",1.5,"4 6"),T(x0+w*v/100,y-12,"half" if v==50 else "all",19,c.bf,c.mu,600,"middle"))
    for i,(n,_,p) in enumerate(rows):
        yy=y+i*h+20;x=x0
        for q,k in zip(p,cc): c.add(R(x,yy,q/100*w,h-50,k));x+=q/100*w
        c.add(T(64,yy+(h-50)/2+8,n,24,c.bf,c.ink,700),R(x+6,yy+(h-50)/2-26,88,52,c.bg),T(x+12,yy+(h-50)/2+13,f"{sum(p)}%",38,c.bf,c.ink if i<3 else c.c[0],700))
    yy=y+3*h+20
    for X,t in ((x0+w*.305,"Upper 9%"),(x0+w*.745,"Top 1%: 51%")): c.add(T(X,yy+(h-50)/2+8,t if t[0]=="T" else "Upper 9%",21,c.bf,"#FFFFFF",700,"middle"))
    c.add(T(x0+w*.065,yy+(h-50)+24,"Middle 40%",17,c.bf,c.ink,600,"middle"));c.save()
def M(): # highlight only the top 1%
    c=kit(12,"M",1080,1350,"divider");y=c.head(["Follow the 1%"],"What share of US households' stocks and funds each wealth group owns",92,"top_thin");c.c=[c.c[0],"#A3978A","#A3978A","#A3978A"];c.flow(64,y,952,c.bot-y,node=26,gap=10,ns=48);c.save()
if __name__=="__main__":
    for f in (A,B_,C_,D_,E_,F_,Rr,Ss,Tt,U_,Vv,Ww,Xx,Yy,Zz,J,K,LL,M):
        if len(sys.argv)<2 or f.__name__[0] in sys.argv[1]: f()
