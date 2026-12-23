#!/usr/bin/env python3
"""A-F looks, R-Z style experiments, J-M remixes: Nike Q2 FY2027 (quarter to 30 Nov 2026, released 17 Dec 2026), GAAP, $m.
Revenue 11,023 -> cost of sales 6,524 -> gross profit 4,499 -> demand creation 1,150 -> 3,349 -> operating overhead 2,529 -> operating
income 820 -> interest 2 + other 25 + tax 250 = 277 -> net income 543. Shoes 6,738, clothing 3,561, equipment 514, Converse 218, other 6-14."""
import sys,os,math,importlib.util,subprocess
from decimal import Decimal,ROUND_HALF_UP
sys.path.insert(0,'/tmp/tev/scripts')
sp=importlib.util.spec_from_file_location('base','/tmp/tev/scripts/formats/hundred_2026-12-16/drafts.py');b=importlib.util.module_from_spec(sp);sp.loader.exec_module(b)
from te_logo import logo,lockup
T,R,L,fw=b.T,b.R,b.L,b.fw; LT=dict(b.LIGHT); LT["#B48A0E"]="#F5E3B5"; LT["#111111"]="#A3978A"; LT["#0B6348"]="#B5D9CB"
OUT='/tmp/dr/'; os.makedirs(OUT,exist_ok=True)
SRC="Source: Nike Q2 FY2027 results, 17 Dec 2026 · quarter to 30 Nov 2026 · GAAP"; b.SRC=SRC
TOT=11023; V=[6524,1150,2529,277]; KEEP=543; LV=[11023,4499,3349,820,543]
N=["Making and shipping","Marketing","Staff, shops, offices","Tax, interest, other"]
ST=["Revenue","Gross profit","After marketing","Operating profit","Profit kept"]
SEG=[("Shoes",6738),("Clothing and other",4285)]
CENTS=[59,10,23,3,5]   # 59.19, 10.43, 22.94, 2.51, 4.93 -> whole cents adding to 100
SUB="Nike's sales to profit, the quarter to 30 Nov 2026"
def g(v):
    if v>=1000: return "$"+str((Decimal(v)/1000).quantize(Decimal("0.1"),ROUND_HALF_UP))+"bn"
    return f"${v}m"
cpd=lambda v:f"{round(v/TOT*100)}¢ per $1"
on=lambda k:"#111111" if k in("#E8B83A","#DD7F2E","#D9CFBF","#F5E3B5","#B5CBE6") else "#FFFFFF"
def tx(k,ink): return b.TXT.get(k,k) or ink
def mk(n,W,H,bg,ink,mu,cols,tf,bf,B,foot,lg="full"):
    c=b.C(n,W,H,bg,ink,mu,cols,tuple(tf),bf,B,foot if lg=="full" else None)
    if lg!="full":
        c.add(T(B,H-B+2,SRC,15,bf,mu))
        if lg=="words": c.add(logo(W-B,H-B-34,38,mark=False))
        c.bot=H-B-66
    return c
def kit(i,n,W,H,foot,lg="full",B=64):
    k=b.KITS[i]; return mk(n,W,H,k["bg"],k["ink"],k["muted"],[k["main"],k["second"],k["third"],k["rest"]],k["fonts"]["title"],k["fonts"]["body"][0],B,foot,lg)
def house(n,W,H,bg,cols,tf,bf="Inter",foot="divider",lg="full",B=64): return mk(n,W,H,bg,"#111111","#5A554B",cols,tf,bf,B,foot,lg)
def rib(a0,a1,y0,b0,b1,y1,f):
    m=(y0+y1)/2; return f'<path d="M{a0:.1f},{y0:.1f}C{a0:.1f},{m:.1f} {b0:.1f},{m:.1f} {b0:.1f},{y1:.1f}L{b1:.1f},{y1:.1f}C{b1:.1f},{m:.1f} {a1:.1f},{m:.1f} {a1:.1f},{y0:.1f}Z" fill="{f}"/>'
def hrib(x0,a0,a1,x1,b0,b1,f):
    m=(x0+x1)/2; return f'<path d="M{x0:.1f},{a0:.1f}C{m:.1f},{a0:.1f} {m:.1f},{b0:.1f} {x1:.1f},{b0:.1f}L{x1:.1f},{b1:.1f}C{m:.1f},{b1:.1f} {m:.1f},{a1:.1f} {x0:.1f},{a1:.1f}Z" fill="{f}"/>'
def vf(c,x,y,w,h,s=1.0,mouth=True):      # the series' vertical funnel; cols: [column, cost, profit]
    ca,cr,cp=c.c[:3]; X=x+250*s; WM=w*.50; k=WM/TOT; bar=12; RX=x+w*.62
    if mouth:
        mh=min(150,h*.16); u=w/TOT; p=x; q=X
        for nm,v in SEG:
            c.add(rib(p+(2 if p>x else 0),p+v*u-(2 if p==x else 0),y+34+bar,q,q+v*k,y+34+mh,LT[ca]),R(p+(2 if p>x else 0),y+34,v*u-2,bar,ca),T(p+(2 if p>x else 0),y+22,g(v),28*s,c.bf,tx(ca,c.ink),700),T(p+(2 if p>x else 0)+fw(g(v),28*s,c.bf,700)+12,y+22,nm,20*s,c.bf,c.ink,600)); p+=v*u;q+=v*k
        y+=34+mh;h-=34+mh
    left=TOT;dy=(h-72*s-bar)/4
    for i in range(5):
        yy=y+i*dy; col=cp if i==4 else ca
        c.add(R(X,yy,left*k,bar,col),T(X-14,yy+20*s,g(left),38*s,c.bf,tx(col,c.ink),700,"end"),T(X-14,yy+46*s,ST[i],19*s,c.bf,c.ink,600,"end"))
        if i: c.add(T(X-14,yy+68*s,cpd(left),16.5*s,c.bf,c.mu,500,"end"))
        if i<4:
            nx=left-V[i]; c.add(R(X,yy+bar,nx*k,dy-bar,LT[cp] if i==3 else LT[ca])); ey=yy+dy*.72
            c.add(rib(X+nx*k,X+left*k,yy+bar,RX,RX+V[i]*k,ey,LT[cr]),R(RX,ey,max(V[i]*k,4),bar,cr),T(RX,ey+bar+36*s,"−"+g(V[i]),36*s,c.bf,tx(cr,c.ink),700),T(RX,ey+bar+60*s,N[i],19*s,c.bf,c.ink,600)); left=nx
def hf(c,x,y,w,h,s=1.0):               # rebuilt left to right
    ca,cr,cp=c.c[:3]; HM=(h-190*s)/1.18; k=HM/TOT; bar=12; y+=64*s; st=(w-150*s)/4; left=TOT; by=y+HM*.62+46
    for i in range(5):
        X=x+i*st; col=cp if i==4 else ca
        c.add(R(X,y,bar,max(left*k,3),col),T(X,y-36*s,g(left),34*s,c.bf,tx(col,c.ink),700),T(X,y-13*s,ST[i],17.5*s,c.bf,c.ink,600))
        if i<4:
            nx=left-V[i]; c.add(R(X+bar,y,st-bar,max(nx*k,2),LT[cp] if i==3 else LT[ca])); ex=X+st*.66; e0=by
            c.add(hrib(X+bar,y+nx*k,y+left*k,ex,e0,e0+V[i]*k,LT[cr]),R(ex,e0,bar,max(V[i]*k,3),cr))
            ly=e0+V[i]*k+38*s
            c.add(T(ex+bar,ly,"−"+g(V[i]),32*s,c.bf,tx(cr,c.ink),700,"middle"),T(ex+bar,ly+24*s,N[i],16.5*s,c.bf,c.ink,600,"middle")); left=nx
def wf(c,y,base,cols,names2=True):      # waterfall columns from zero
    k=(base-y)/TOT;bw=118;st=(952-bw)/5;left=TOT
    c.add(R(64,y,bw,base-y,cols[0]),T(64+bw/2,y-14,g(TOT),32,c.bf,tx(cols[0],c.ink),700,"middle"),T(64+bw/2,base+30,"Revenue",18,c.bf,c.ink,600,"middle"))
    nm=[["Making and","shipping"],["Marketing"],["Staff, shops,","offices"],["Tax, interest,","other"]]
    for i in range(4):
        x=64+(i+1)*st;t=base-left*k;c.add(L(x-st+bw,t,x,t,c.mu,1.5,"3 5"),R(x,t,bw,max(V[i]*k,3),cols[1]),T(x+bw/2,t-14,"−"+g(V[i]),30,c.bf,tx(cols[1],c.ink),700,"middle"));left-=V[i]
        for j,q in enumerate(nm[i]): c.add(T(x+bw/2,base+30+j*22,q,17.5,c.bf,c.ink,600,"middle"))
    x=64+5*st;t=base-KEEP*k;c.add(L(x-st+bw,t,x,t,c.mu,1.5,"3 5"),R(x,t,bw,KEEP*k,cols[2]),T(x+bw/2,t-14,"$543m",36,c.bf,tx(cols[2],c.ink),700,"middle"),T(x+bw/2,base+30,"Profit",18,c.bf,c.ink,600,"middle"),T(x+bw/2,base+52,"kept, 5¢",18,c.bf,c.ink,600,"middle"),R(64,base,952,2.5,c.ink))
# ---------- A-F: house palette, approved headline fonts, layout variations ----------
def A():   # chart first, square, left to right
    c=house("A",1080,1080,"#FBF9F0",["#1F2F63","#D94437","#E8B83A"],("Gloock",400),"Inter",None,B=72)
    t="How much of every $1 did Nike keep?";z=96
    while fw(t,z,c.tf,400)>936: z-=1
    yb=1080-72-16;c.add(T(72,yb,SRC,15,c.bf,c.mu),T(72,yb-64,SUB,23,c.bf,c.mu),T(72,yb-108,t,z,c.tf,c.ink,400),lockup(1040,40,40));hf(c,72,104,936,yb-108-z-60-104,1.05);c.save()
def B_():  # full-width centred headline, 5:4 white, words-only logo
    c=house("B",1080,864,"#FFFFFF",["#3A6FC4","#D94437","#2E8F6C"],("Libre Caslon Text",700),"Libre Franklin","logo_underline","words")
    y=c.head(["Nike kept 5¢ of every $1"],SUB,112,None,True);hf(c,64,y,952,c.bot+30-y);c.save()
def bare(n,cols,bg,H,lg,bf="Libre Franklin"):
    c=house(n,1080,H,bg,cols,("PT Serif",700),bf,"rule_above",lg,B=40);c.add(T(40,60,SUB,25,c.bf,c.mu));vf(c,40,86,1000,c.bot+26-86,1.0);c.save()
def Cc(): bare("C-chart",["#17458F","#9F130E","#B48A0E"],"#FBF9F0",1010,"full");subprocess.run(["python3","/tmp/tev/scripts/header_band.py",OUT+"C-chart.png",OUT+"C.png","--title","Nike kept $543m of $11.0bn in sales","--theme","dark","--pos","bottom","--corners","round"],check=True)
def D_(): bare("D-chart",["#3A6FC4","#DD7F2E","#2E8F6C"],"#FFFFFF",830,"none");subprocess.run(["python3","/tmp/tev/scripts/article_card.py",OUT+"D-chart.png",OUT+"D.png","--theme","light","--pos","top","--kicker","Nike earnings","--title","5¢ in every $1 became profit","--stand","More than half of Nike's sales went on making and shipping its products. Marketing and running costs took most of the rest."],check=True)
def E_():
    c=house("E",1080,1350,"#FBF9F0",["#1F2F63","#D94437","#E8B83A"],("Frank Ruhl Libre",700),"Work Sans","divider","none")
    y=c.head(["Nike made $11.0bn.","It kept $543m"],SUB,70,"left_thin_34");vf(c,64,y+8,952,c.bot+40-y,1.06);c.save()
def F_():   # second-choice chart: waterfall
    c=house("F",1080,1080,"#FFFFFF",["#17458F","#D94437","#2E8F6C"],("DM Serif Display",400),"Inter","logo_underline_bleed")
    y=c.head(["From $11.0bn to $543m"],SUB,96,"top_thin");wf(c,y+40,c.bot-60,c.c);c.save()
# ---------- R-Z: kits ----------
def Rr():  # 100 cents
    c=kit(0,"R",1080,1080,"logo_underline");y=c.head(["Nike's dollar, cent by cent"],"Where each $1 of sales went, quarter to 30 Nov 2026 (rounded to whole cents)",60,"top_thick")
    K=[c.c[0],c.c[2],"#1F2F63","#A3978A",c.c[1]];q=[k for n_,k in zip(CENTS,K) for _ in range(n_)];sz=(560)/10;x0=64;y0=y+20
    for i,k in enumerate(q): c.add(R(x0+(i%10)*sz,y0+(i//10)*sz,sz-6,sz-6,k,' rx="4"'))
    lx=x0+10*sz+40;yy=y0+20
    for n_,k,t in zip(CENTS,K,N+["Profit kept"]):
        c.add(R(lx,yy,26,26,k,' rx="4"'),T(lx+40,yy+24,f"{n_}¢",34,c.bf,tx(k,c.ink),700),T(lx+40,yy+52,t,20,c.bf,c.ink,600));yy+=104
    c.save()
def Ss():  # mekko: what came in vs where it went
    c=kit(1,"S",1080,1200,"divider","words");y=c.head(["What came in, where it went"],"Nike's $11.0bn of sales in the quarter to 30 Nov 2026, in and out",60,"top_thin")
    y+=20;h=c.bot-10-y;u=h/TOT;x1,x2,w=64,560,300
    IN=[("Shoes",6738,c.c[1]),("Clothing",3561,c.c[2]),("Other",724,"#A3978A")];OUTS=list(zip(N+["Profit kept"],V+[KEEP],[c.c[0],"#DD7F2E" if c.c[0]!="#DD7F2E" else "#9C4A8C","#9C4A8C" if c.c[0]!="#9C4A8C" else "#1F2F63","#A3978A","#2E8F6C"]))
    c.add(T(x1,y-4,"In",22,c.bf,c.mu,600),T(x2,y-4,"Out",22,c.bf,c.mu,600));yy=y+10
    for n_,v,k in IN:
        hh=v*u-4;c.add(R(x1,yy,w-90,hh,k));c.add(T(x1+16,yy+34,g(v),30,c.bf,on(k),700)) if hh>50 else None;c.add(T(x1+w-80,yy+hh/2+7,n_ if hh>50 else n_+" "+g(v),18,c.bf,c.ink,600)) ;yy+=v*u
    yy=y+10
    for n_,v,k in OUTS:
        hh=max(v*u-4,3);c.add(R(x2,yy,w-90,hh,k))
        if hh>50: c.add(T(x2+16,yy+34,g(v),30,c.bf,on(k),700),T(x2+w-80,yy+hh/2+7,n_,18,c.bf,c.ink,600))
        else: c.add(T(x2+w-80,yy+hh/2+7,f"{n_} {g(v)}",18,c.bf,c.ink,600))
        yy+=v*u
    c.save()
def Tt():  # ranked costs as % of sales
    c=kit(2,"T",1080,810,"rule_above","none");y=c.head(["Where Nike's sales went"],"Each part as cents of every $1 of sales, quarter to 30 Nov 2026",62)
    rows=sorted(zip(N+["Profit kept"],V+[KEEP]),key=lambda r:-r[1]);rh=(c.bot+20-y)/5
    for i,(n_,v) in enumerate(rows):
        yy=y+i*rh;w=v/6524*520;k=c.c[1] if n_=="Profit kept" else c.c[0];c.add(T(64,yy+rh/2+8,n_,23,c.bf,c.ink,600),R(330,yy+10,w,rh-20,k),T(330+w+14,yy+rh/2+12,f"{v/TOT*100:.0f}¢  {g(v)}",28,c.bf,tx(k,c.ink),700))
    c.add(L(330,y,330,c.bot+20,c.ink,2.5));c.save()
def U_():  # earnings Sankey left to right, profit green
    c=kit(3,"U",1080,864,"divider");c.c=[c.c[1],c.c[0],"#2E8F6C"];y=c.head(["Nike's quarter, from sales to profit"],SUB,58,"top_thick");hf(c,64,y,952,c.bot+30-y);c.save()
def Vv():  # horizontal waterfall bars
    c=kit(4,"V",1080,1080,"rule_above","none");y=c.head(["Step by step, $11.0bn","becomes $543m"],SUB,60,"left_thin_44")
    rows=[("Revenue",0,TOT,c.c[0])];left=TOT
    for n_,v in zip(N,V): rows.append((n_,left-v,left,c.c[1]));left-=v
    rows.append(("Profit kept",0,KEEP,c.c[2]));rh=(c.bot+10-y)/6;u=560/TOT;x0=360
    for i,(n_,a,z,k) in enumerate(rows):
        yy=y+i*rh;c.add(T(64,yy+rh/2+8,n_,22,c.bf,c.ink,600),R(x0+a*u,yy+12,max((z-a)*u,3),rh-24,k))
        lab=g(z-a) if i in(0,5) else "−"+g(z-a);inside=(i==0)
        if inside: c.add(T(x0+z*u-16,yy+rh/2+11,lab,28,c.bf,on(k),700,"end"))
        else: c.add(T(x0+z*u+12 if i==5 or z*u<480 else x0+a*u-12,yy+rh/2+11,lab,28,c.bf,tx(k,c.ink),700,"start" if i==5 or z*u<480 else "end"))
        if 0<i<5: c.add(L(x0+a*u,yy+rh-12,x0+a*u,yy+rh+12,c.mu,1.5,"3 4"))
    c.save()
def Ww():  # area-true circles
    c=kit(5,"W",1080,810,"logo_underline","words");y=c.head(["How big is each slice of Nike's sales?"],"Area of each circle = dollars, quarter to 30 Nov 2026",54,"top_thin")
    vals=V+[KEEP];r=[math.sqrt(v) for v in vals];gap=30;u=(952-4*gap)/(2*sum(r));u=min(u,(c.bot-60-y-40)/(2*r[0]));base=c.bot-44;tot=2*sum(r)*u+4*gap;x=540-tot/2;K=[c.c[0],c.c[1],c.c[2],"#A3978A","#2E8F6C"]
    S=[["Making and","shipping"],["Marketing"],["Staff, shops,","offices"],["Tax, interest,","other"],["Profit","kept"]]
    for v,q,k,n_ in zip(vals,r,K,S):
        z=q*u;cxx=x+z;c.add(f'<circle cx="{cxx:.1f}" cy="{base-z:.1f}" r="{z:.1f}" fill="{k}"/>',T(cxx,base-2*z-14,g(v),40 if v>5000 else 28,c.bf,c.ink,700,"middle"))
        for j,s in enumerate(n_): c.add(T(cxx,base+30+22*j,s,18,c.bf,c.ink,600,"middle"))
        x+=2*z+gap
    c.add(R(64,base,952,2.5,c.ink));c.save()
def Xx():  # per $100 of sales, one tall stacked bar
    c=kit(6,"X",1080,1200,"rule_above");y=c.head(["For every $100 Nike sold"],"Average split of each $100 of sales, quarter to 30 Nov 2026",64)
    P=[(59.19,N[0]),(10.43,N[1]),(22.94,N[2]),(2.51,N[3]),(4.93,"Profit kept")];K=[c.c[0],c.c[1],c.c[2],"#A3978A","#2E8F6C"];h=c.bot-y-10;u=h/100;yy=y+5;ly=[];last=-1e9
    for (v,n_) in P:
        m=max(yy+v*u/2,last+56);ly.append((yy+v*u/2,m));last=m;yy+=v*u
    yy=y+5
    for ((v,n_),k),(mid,lab) in zip(zip(P,K),ly):
        hh=v*u;c.add(R(64,yy,300,hh-3,k));c.add(f'<path d="M370,{mid:.1f}L395,{mid:.1f}L420,{lab:.1f}" fill="none" stroke="{c.mu}" stroke-width="1.5"/>')
        c.add(T(436,lab+12,f"${v:.2f}",40,c.bf,tx(k,c.ink),700),T(436+fw(f"${v:.2f}",40,c.bf,700)+16,lab+10,n_,24,c.bf,c.ink,600));yy+=v*u
    c.save()
def Yy():  # till receipt
    c=kit(7,"Y",1080,1080,"divider");y=c.head(["Nike's quarter as a receipt"],"Three months to 30 Nov 2026, US dollars",64,"top_thick")
    x0,x1=200,880;c.add(R(x0-30,y,x1-x0+60,c.bot-y-10,"#FFFFFF"),L(x0-30,y,x1+30,y,c.mu,2,"6 6"));yy=y+70;f=c.bf
    def row(a,v,col=None,big=False,dash=False):
        nonlocal yy
        if dash: c.add(L(x0,yy-34,x1,yy-34,c.mu,1.5,"4 6"))
        z=34 if big else 27;c.add(T(x0,yy,a,z,f,col or c.ink,700 if big else 500),T(x1,yy,v,z,f,col or c.ink,700,"end"));yy+=62 if big else 54
    row("Shoes",g(6738));row("Clothing",g(3561));row("Equipment, Converse, other",g(724));row("Sales",g(TOT),big=True,dash=True)
    for n_,v in zip(N,V): row(n_.replace(", "," & ",1) if False else n_,"−"+g(v),c.c[0])
    row("Profit kept",g(KEEP),c.c[1],big=True,dash=True);row("Per $1 of sales","5¢",c.mu)
    c.save()
def Zz():  # classic vertical funnel in kit
    c=kit(8,"Z",1080,1350,"logo_underline_bleed","words");c.c=[c.c[1],c.c[0],"#2E8F6C"];y=c.head(["How much of every $1","did Nike keep?"],SUB,70,"left_thick_44");vf(c,64,y+8,952,c.bot+40-y,1.04);c.save()
# ---------- J-M: remixes of the default post, 1080x1350 ----------
def J():   # centred funnel, level sections
    c=kit(9,"J",1080,1350,"rule_above");y=c.head(["Down to the last $543m"],"What was left of Nike's $11.0bn of sales after each cost, quarter to 30 Nov 2026",80,"top_thick")
    c.add(T(64,y+6,"Shoes $6.7bn · clothing and other $4.3bn",20,c.bf,c.mu,600));y+=30
    h=(c.bot+30-y)/5;u=440/TOT;cx=600;K=[c.c[1]]*4+["#2E8F6C"]
    for i,v in enumerate(LV):
        yy=y+i*h;w=max(v*u,6);n2=LV[i+1]*u if i<4 else w
        c.add(R(cx-w/2,yy,w,h*.55,K[i]))
        if i<4: c.add(f'<path d="M{cx-w/2:.1f},{yy+h*.55:.1f}C{cx-w/2:.1f},{yy+h*.8:.1f} {cx-n2/2:.1f},{yy+h*.75:.1f} {cx-n2/2:.1f},{yy+h:.1f}L{cx+n2/2:.1f},{yy+h:.1f}C{cx+n2/2:.1f},{yy+h*.75:.1f} {cx+w/2:.1f},{yy+h*.8:.1f} {cx+w/2:.1f},{yy+h*.55:.1f}Z" fill="{LT.get(K[i],"#D9CFBF")}"/>')
        c.add(T(64,yy+h*.24,g(v),40,c.bf,tx(K[i],c.ink),700),T(64,yy+h*.24+28,ST[i],20,c.bf,c.ink,600),T(64,yy+h*.24+52,cpd(v) if i else "$1.00",18,c.bf,c.mu))
        if i<4: c.add(T(1016,yy+h*.72,"−"+g(V[i]),32,c.bf,c.ink,700,"end"),T(1016,yy+h*.72+26,N[i],19,c.bf,c.mu,600,"end"))
    c.save()
def K_():  # fan-out flow top to bottom
    c=kit(10,"K",1080,1350,"divider","none");y=c.head(["One quarter, five destinations"],SUB,76,"top_thin")
    u=500/TOT;x=290;K=[c.c[0],c.c[1],"#9C4A8C","#A3978A","#2E8F6C"];yb=y+120
    c.add(T(290,y+22,"Shoes $6.7bn",20,c.bf,c.ink,600),T(790,y+22,"Clothing and other $4.3bn",20,c.bf,c.ink,600,"end"),T(540,y+74,"$11.0bn of sales",40,c.bf,c.ink,700,"middle"),R(x,yb,500,14,c.ink));e=c.bot-80
    vals=V+[KEEP];gp=(952-500)/4;ex=64;S=[["Making and","shipping"],["Marketing"],["Staff, shops,","offices"],["Tax, interest,","other"],["Profit","kept"]]
    for i,(v,k) in enumerate(zip(vals,K)):
        w=v*u;c.add(rib(x,x+w-1.5,yb+14,ex,ex+w,e-60,LT.get(k,"#D9CFBF")),R(ex,e-60,max(w,4),14,k));X=min(max(ex+w/2,110),970)
        c.add(T(X,e-10,g(v),38 if v>5000 else 28,c.bf,tx(k,c.ink),700,"middle"),T(X,e+16,cpd(v),16,c.bf,c.mu,600,"middle"),*[T(X,e+40+21*j,s,18,c.bf,c.ink,600,"middle") for j,s in enumerate(S[i])]);x+=w;ex+=w+gp
    c.save()
def LL():  # waterfall with subtotals
    c=kit(11,"L",1080,1350,"logo_underline");y=c.head(["Every cost, every subtotal"],SUB,70,"left_thick_34")
    vals=[("Revenue",TOT,0,"t"),("Making and shipping",V[0],LV[1],"c"),("Gross profit",LV[1],0,"t"),("Marketing",V[1],LV[2],"c"),("Staff, shops, offices",V[2],LV[3],"c"),("Operating profit",LV[3],0,"t"),("Tax, interest, other",V[3],KEEP,"c"),("Profit kept",KEEP,0,"k")]
    base=c.bot-90;top=y+50;k=(base-top)/TOT;bw=86;st=(952-bw)/7
    for i,(n_,v,lo,t) in enumerate(vals):
        x=64+i*st;col={"t":c.c[1],"c":c.c[0],"k":"#E8B83A"}[t];yt=base-(lo+v)*k
        c.add(R(x,yt,bw,max(v*k,3),col),T(x+bw/2,yt-12,("−" if t=="c" else "")+g(v),22,c.bf,tx(col,c.ink),700,"middle"))
        ws=n_.split(" ");l1=" ".join(ws[:len(ws)//2+len(ws)%2]);l2=" ".join(ws[len(ws)//2+len(ws)%2:])
        c.add(T(x+bw/2,base+28,l1,16,c.bf,c.ink,600,"middle"),T(x+bw/2,base+48,l2,16,c.bf,c.ink,600,"middle"))
        if t!="c" and i: c.add(T(x+bw/2,base+70,cpd(v),15,c.bf,c.mu,500,"middle"))
    c.add(R(64,base,952,2.5,c.ink));c.save()
def M():   # funnel with costs leaving left and right in turn
    c=kit(12,"M",1080,1350,"divider","words");y=c.head(["Watch Nike's dollar drain away"],SUB,74,"top_thick")
    cc=c.c;k=420/TOT;X=330;h=(c.bot-60-y)/4.4;yy=y;lo=X;hi=X+420
    c.add(T(540,yy+30,"Shoes $6.7bn + clothing and other $4.3bn",20,c.bf,c.mu,600,"middle"),T(540,yy+72,"$11.0bn of sales",34,c.bf,c.ink,700,"middle"));yy+=90;c.add(R(lo,yy,420,12,cc[1]));yy+=12;left=TOT
    for i in range(4):
        w=V[i]*k;e=yy+h*.72;sd=-1 if i%2 else 1
        if sd>0: nlo,nhi=lo,hi-w;a0,a1=nhi,hi;b0=1016-max(w,4) if i==0 else 800
        else: nlo,nhi=lo+w,hi;a0,a1=lo,nlo;b0=150
        c.add(R(nlo,yy,nhi-nlo,h,LT.get(cc[1],"#D9CFBF")),rib(a0,a1,yy,b0,b0+max(w,4),e,LT.get(cc[0],"#D9CFBF")),R(b0,e,max(w,4),12,cc[0]))
        tx0,an=(1016,"end") if sd>0 else (64,"start")
        c.add(T(tx0,e+46,"−"+g(V[i]),36,c.bf,tx(cc[0],c.ink),700,an),T(tx0,e+72,N[i],20,c.bf,c.ink,600,an));lo,hi=nlo,nhi;yy+=h;left-=V[i]
        if i<3: c.add(R(lo,yy-5,hi-lo,10,cc[1]),T((lo+hi)/2,yy-18,g(left),26 if hi-lo>80 else 20,c.bf,tx(cc[1],c.ink),700,"middle"))
    c.add(R(lo,yy-2,max(hi-lo,6),12,"#2E8F6C"),T(hi+18,yy-10,"$543m kept",40,c.bf,"#0B6348",700),T(hi+18,yy+20,"5¢ of every $1",20,c.bf,c.ink,600));c.save()
if __name__=="__main__":
    for f in (A,B_,Cc,D_,E_,F_,Rr,Ss,Tt,U_,Vv,Ww,Xx,Yy,Zz,J,K_,LL,M):
        if len(sys.argv)<2 or f.__name__[0] in sys.argv[1]:
            try: f()
            except Exception as e: print("FAIL",f.__name__,e)
