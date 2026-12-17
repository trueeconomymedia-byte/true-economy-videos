#!/usr/bin/env python3
"""A-F looks, R-Z style experiments, J-M remixes: UK energy bill, price cap Jan-Mar 2027 (Ofgem Annex 9 model, direct debit, typical use)."""
import sys,os,math,importlib.util,subprocess
sys.path.insert(0,'/tmp/tev/scripts')
sp=importlib.util.spec_from_file_location('base','/tmp/tev/scripts/formats/hundred_2026-12-16/drafts.py');b=importlib.util.module_from_spec(sp);sp.loader.exec_module(b)
from te_logo import logo,lockup
T,R,L,fw,LT=b.T,b.R,b.L,b.fw,b.LIGHT; OUT='/tmp/dr/'; LT=dict(LT); LT["#B48A0E"]="#F5E3B5"; LT["#111111"]="#A3978A"
SRC="Source: Ofgem price cap model, 25 Nov 2026 · dual fuel, direct debit, typical use · rounded"; b.SRC=SRC
V=[1216,417,297,184,52]; TOT=2166
N=["Gas and electricity","Pipes and wires","Running costs","Levies, VAT, other","Supplier profit"]
PREV=[812,417,284,164,46]; GAS=[688,189,149,97,26]; ELE=[528,229,148,87,25]   # rounded parts of £1,149 and £1,017
SUB="Great Britain price cap, January to March 2027, yearly cost at typical use"
g=lambda v:f"£{v:,}"
on=lambda k:"#111111" if k in("#E8B83A","#DD7F2E","#D9CFBF") else "#FFFFFF"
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
ST=["Yearly bill","Left after energy","After pipes, wires","After running costs","Supplier profit"]
def vf(c,x,y,w,h,s=1.0,mouth=True):      # the series' vertical funnel; cols: [column, cost, profit]
    ca,cr,cp=c.c[:3]; X=x+250*s; WM=w*.50; k=WM/TOT; bar=12; RX=x+w*.665
    if mouth:
        mh=min(150,h*.16); u=(w)/TOT; p=x; q=X
        for nm,v in (("Gas",1149),("Electricity",1017)):
            c.add(rib(p+(2 if p>x else 0),p+v*u-(2 if p==x else 0),y+34+bar,q,q+v*k,y+34+mh,LT[ca]),R(p+(2 if p>x else 0),y+34,v*u-2,bar,ca),T(p+(2 if p>x else 0),y+22,g(v),28*s,c.bf,tx(ca,c.ink),700),T(p+fw(g(v),28*s,c.bf,700)+12,y+22,nm,20*s,c.bf,c.ink,600)); p+=v*u;q+=v*k
        y+=34+mh;h-=34+mh
    left=TOT;dy=(h-72*s-bar)/4; amt=V[:4]
    for i in range(5):
        yy=y+i*dy; col=cp if i==4 else ca
        c.add(R(X,yy,left*k,bar,col),T(X-14,yy+20*s,g(left),38*s,c.bf,tx(col,c.ink),700,"end"),T(X-14,yy+46*s,ST[i],19*s,c.bf,c.ink,600,"end"))
        if i: c.add(T(X-14,yy+68*s,f"{round(left/TOT*100)}p per £1",16.5*s,c.bf,c.mu,500,"end"))
        if i<4:
            nx=left-amt[i]; c.add(R(X,yy+bar,nx*k,dy-bar,LT[cp] if i==3 else LT[ca])); ey=yy+dy*.72
            c.add(rib(X+nx*k,X+left*k,yy+bar,RX,RX+amt[i]*k,ey,LT[cr]),R(RX,ey,amt[i]*k,bar,cr),T(RX,ey+bar+36*s,"−"+g(amt[i]),36*s,c.bf,tx(cr,c.ink),700),T(RX,ey+bar+60*s,N[i],19*s,c.bf,c.ink,600)); left=nx
def hf(c,x,y,w,h,s=1.0):               # rebuilt left to right
    ca,cr,cp=c.c[:3]; HM=(h-178*s)/1.18; k=HM/TOT; bar=12; y+=64*s; st=(w-150*s)/4; left=TOT; by=y+HM*.62+46
    for i in range(5):
        X=x+i*st; col=cp if i==4 else ca
        c.add(R(X,y,bar,max(left*k,3),col),T(X,y-36*s,g(left),34*s,c.bf,tx(col,c.ink),700),T(X,y-13*s,ST[i],17.5*s,c.bf,c.ink,600))
        if i<4:
            nx=left-V[i]; c.add(R(X+bar,y,st-bar,max(nx*k,2),LT[cp] if i==3 else LT[ca])); ex=X+st*.66; e0=by
            c.add(hrib(X+bar,y+nx*k,y+left*k,ex,e0,e0+V[i]*k,LT[cr]),R(ex,e0,bar,V[i]*k,cr))
            ly=e0+V[i]*k+38*s
            c.add(T(ex+bar,ly,"−"+g(V[i]),32*s,c.bf,tx(cr,c.ink),700,"middle"),T(ex+bar,ly+24*s,N[i],17.5*s,c.bf,c.ink,600,"middle")); left=nx
def A():
    c=house("A",1080,1080,"#FBF9F0",["#1F2F63","#DD7F2E","#2E8F6C"],("Frank Ruhl Libre",700),"Inter",None,B=72)
    t="Where a £2,166 energy bill goes";z=110
    while fw(t,z,c.tf,700)>936: z-=1
    yb=1080-72-16;c.add(T(72,yb,SRC,15,c.bf,c.mu),T(72,yb-64,SUB,23,c.bf,c.mu),T(72,yb-108,t,z,c.tf,c.ink,700),lockup(1040,40,40));hf(c,72,104,936,yb-108-z-60-104,1.08);c.save()
def B_():
    c=house("B",1080,864,"#FFFFFF",["#3A6FC4","#D94437","#E8B83A"],("Libre Caslon Text",700),"Libre Franklin","logo_underline","words")
    y=c.head(["Where a £2,166 energy bill goes"],SUB,112,None,True);hf(c,64,y,952,c.bot+30-y);c.save()
def bare(n,cols,bg,H,lg,bf="Libre Franklin"):
    c=house(n,1080,H,bg,cols,("PT Serif",700),bf,"rule_above",lg,B=40);c.add(T(40,60,SUB,25,c.bf,c.mu));vf(c,40,86,1000,c.bot+26-86,1.0);c.save()
def Cc(): bare("C-chart",["#17458F","#9F130E","#B48A0E"],"#FBF9F0",1010,"full");subprocess.run(["python3","/tmp/tev/scripts/header_band.py",OUT+"C-chart.png",OUT+"C.png","--title","Your supplier keeps £52 of a £2,166 energy bill","--theme","light","--pos","top","--corners","square"],check=True)
def D_(): bare("D-chart",["#0B6348","#DD7F2E","#9C4A8C"],"#FFFFFF",900,"none");subprocess.run(["python3","/tmp/tev/scripts/article_card.py",OUT+"D-chart.png",OUT+"D.png","--theme","dark","--kicker","Energy bills","--title","2p in every £1 is supplier profit","--stand","More than half of a typical bill pays for the gas and electricity itself. Ofgem’s cap allows suppliers £52 of profit on £2,166."],check=True)
def E_():
    c=house("E",1080,1350,"#FBF9F0",["#3A6FC4","#1F2F63","#2E8F6C"],("DM Serif Display",400),"Work Sans","divider","none")
    y=c.head(["A typical energy bill: £2,166.","The supplier keeps £52"],SUB,70,"left_thick_44");vf(c,64,y+8,952,c.bot+40-y,1.06);c.save()
def F_():   # second-choice chart: waterfall
    c=house("F",1080,1080,"#FFFFFF",["#17458F","#D94437","#2E8F6C"],("Gloock",400),"Inter","rule_above")
    y=c.head(["From £2,166 to £52"],SUB,96,"top_thick");base=c.bot-60;y+=40;k=(base-y)/TOT;bw=122;st=(952-bw)/5;left=TOT
    c.add(R(64,y,bw,base-y,c.c[0]),T(64+bw/2,y-14,"£2,166",32,c.bf,c.c[0],700,"middle"),T(64+bw/2,base+30,"Yearly bill",18,c.bf,c.ink,600,"middle"))
    nm=[["Gas and","electricity"],["Pipes and","wires"],["Running","costs"],["Levies, VAT,","other"]]
    for i in range(4):
        x=64+(i+1)*st;t=base-left*k;c.add(L(x-st+bw,t,x,t,c.mu,1.5,"3 5"),R(x,t,bw,V[i]*k,c.c[1]),T(x+bw/2,t-14,"−"+g(V[i]),32,c.bf,c.c[1],700,"middle"));left-=V[i]
        for j,q in enumerate(nm[i]): c.add(T(x+bw/2,base+30+j*22,q,18,c.bf,c.ink,600,"middle"))
    x=64+5*st;t=base-52*k;c.add(L(x-st+bw,t,x,t,c.mu,1.5,"3 5"),R(x,t,bw,52*k,c.c[2]),T(x+bw/2,t-14,"£52",40,c.bf,c.c[2],700,"middle"),T(x+bw/2,base+30,"Supplier",18,c.bf,c.ink,600,"middle"),T(x+bw/2,base+52,"profit",18,c.bf,c.ink,600,"middle"),R(64,base,952,2.5,c.ink));c.save()
def five(c): return [c.c[0],c.c[1],c.c[2],"#A3978A","#111111" if c.c[0]!="#111111" else "#D94437"]
def Rr():  # year calendar
    c=kit(0,"R",1080,1080,"logo_underline");y=c.head(["Your energy bill as a year"],"If the £2,166 were paid off day by day: the last 9 days are supplier profit",66,"top_thick")
    D=[205,70,50,31,9];K=["#1F2F63","#2E8F6C","#E8B83A","#A3978A","#D94437"];ml=[31,28,31,30,31,30,31,31,30,31,30,31];mn="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    q=[k for n_,k in zip(D,K) for _ in range(n_)];rh=(c.bot-70-y)/12;cw=(952-66)/31;i=0
    for m in range(12):
        c.add(T(64,y+m*rh+rh*.66,mn[m],20,c.bf,c.ink,600))
        for d in range(ml[m]): c.add(R(130+d*cw,y+m*rh+3,cw-4,rh-6,q[i],' rx="3"'));i+=1
    x=64;yy=c.bot-40
    for n_,k,t in zip(D,K,["Energy","Networks","Running costs","Levies, VAT, other","Profit"]):
        s=f"{t}: {n_}";c.add(R(x,yy,20,20,k),T(x+28,yy+17,s,20,c.bf,c.ink,600));x+=28+fw(s,20,c.bf,700)+20
    c.save()
def Ss():  # slope
    c=kit(1,"S",1080,1080,"divider",'words');y=c.head(["Only one part of the bill is soaring"],"Each part of a typical yearly bill, in pounds: cap for Oct to Dec 2026 vs Jan to Mar 2027",60,"top_thin")
    x0,x1=330,740;c.add(T(x0,y+16,"Oct to Dec",21,c.bf,c.mu,600,"middle"),T(x1,y+16,"Jan to Mar",21,c.bf,c.mu,600,"middle"));y0=c.bot-6;Y=lambda v:y0-(y0-y-60)*v/1216
    c.add(L(x0,y+34,x0,y0,"#D5CDBD",2),L(x1,y+34,x1,y0,"#D5CDBD",2))
    K=[c.c[2],"#17458F",c.c[0],"#A3978A","#111111"]
    for a,z,n_,k in zip(PREV,V,N,K): c.add(L(x0,Y(a),x1,Y(z),k,7 if n_==N[0] else 4),f'<circle cx="{x0}" cy="{Y(a):.1f}" r="8" fill="{k}"/><circle cx="{x1}" cy="{Y(z):.1f}" r="8" fill="{k}"/>',T(x0-20,Y(a)+9,g(a),26,c.bf,tx(k,c.ink),700,"end"),T(x1+20,Y(z)+9,g(z),26,c.bf,tx(k,c.ink),700),T(x1+20+fw(g(z),26,c.bf,700)+8,Y(z)+8,n_ if z<1000 else "Gas, electricity",18,c.bf,c.ink,600))
    c.save()
def Tt():  # where the rise comes from
    c=kit(2,"T",1080,810,"rule_above");y=c.head(["Why bills jump £443 in January"],"Change in each part of a typical yearly bill when the new price cap starts",66)
    D=[404,0,13,20,6];rh=(c.bot+20-y)/5
    for i,(d,n_) in enumerate(zip(D,N)):
        yy=y+i*rh;w=d/404*560;k=c.c[0] if i==0 else c.c[1];c.add(T(64,yy+rh/2+8,n_,24,c.bf,c.ink,600),R(310,yy+10,max(w,0),rh-20,k),T(310+w+14,yy+rh/2+12,f"+£{d}" if d else "no change",34 if d else 24,c.bf,tx(k,c.ink) if d else c.mu,700))
    c.add(L(310,y,310,c.bot+20,c.ink,2.5));c.save()
def U_():  # marimekko gas | electricity
    c=kit(3,"U",1080,1080,"divider");y=c.head(["Gas bill, electricity bill, same story"],"Width = size of each bill. Height = share of it. Area = pounds a year",60,"top_thick")
    y+=44;h=c.bot-16-y;W=952;u=W/TOT;x=64;K=[c.c[0],c.c[1],c.c[2],"#A3978A","#111111"]
    for nm,P,t in (("Gas",GAS,1149),("Electricity",ELE,1017)):
        w=t*u-6;yy=y;c.add(T(x,y-16,f"{nm} £{t:,}",27,c.bf,c.ink,700))
        for v,k,n_ in zip(P,K,["The energy itself"]+N[1:]):
            hh=h*v/sum(P);c.add(R(x,yy,w,hh-3,k));o=on(k)
            if hh>40: c.add(T(x+18,yy+hh/2+9,n_,23,c.bf,o,600),T(x+w-18,yy+hh/2+11,g(v),31,c.bf,o,700,"end"))
            else: c.add(T(x+18,yy+hh+24,n_,21,c.bf,c.ink,600),T(x+w-18,yy+hh+25,g(v),25,c.bf,c.ink,700,"end"))
            yy+=hh
        x+=t*u
    c.save()
def Vv():  # back to back
    c=kit(4,"V",1080,810,"rule_above","none");y=c.head(["Gas on the left, electricity on the right"],"What a typical household pays for each in a year, by part of the bill",60,"top_thin")
    cx=540;u=270/688;rh=(c.bot+30-y-34)/5;c.add(T(cx-120,y+16,"Gas £1,149",23,c.bf,tx(c.c[0],c.ink),700,"end"),T(cx+120,y+16,"Electricity £1,017",23,c.bf,tx(c.c[1],c.ink),700));y+=34
    for i in range(5):
        yy=y+i*rh;a,e=GAS[i]*u,ELE[i]*u;c.add(R(cx-120-a,yy+8,a,rh-16,c.c[0]),R(cx+120,yy+8,e,rh-16,c.c[1]),T(cx-132-a,yy+rh/2+10,g(GAS[i]),28,c.bf,c.ink,700,"end"),T(cx+132+e,yy+rh/2+10,g(ELE[i]),28,c.bf,c.ink,700),T(cx,yy+rh/2+7,N[i] if i else "The energy itself",20,c.bf,c.ink,600,"middle"))
    c.save()
def Ww():  # circles, area true
    c=kit(5,"W",1080,810,"logo_underline");y=c.head(["How big is each slice of the bill?"],"Area of each circle = pounds a year in a typical £2,166 bill",62,"top_thin")
    r=[math.sqrt(v) for v in V];gap=34;u=(952-4*gap)/(2*sum(r));u=min(u,(c.bot-60-y-40)/(2*r[0]));base=c.bot-44;tot=2*sum(r)*u+4*gap;x=540-tot/2;K=[c.c[0],c.c[1],c.c[2],"#A3978A","#E8B83A"]
    S=[["Gas and electricity"],["Pipes and","wires"],["Running","costs"],["Levies, VAT,","other"],["Supplier","profit"]]
    for v,q,k,n_ in zip(V,r,K,S):
        z=q*u;cxx=x+z;c.add(f'<circle cx="{cxx:.1f}" cy="{base-z:.1f}" r="{z:.1f}" fill="{k}"/>',T(cxx,base-2*z-14,g(v),44 if v>1000 else 32,c.bf,c.ink,700,"middle"))
        for j,s in enumerate(n_): c.add(T(cxx,base+30+22*j,s,19,c.bf,c.ink,600,"middle"))
        x+=2*z+gap
    c.add(R(64,base,952,2.5,c.ink));c.save()
def Xx():  # payment methods
    c=kit(6,"X",1080,864,"rule_above");y=c.head(["The way you pay changes the bill"],"Typical yearly bill by payment method, January to March 2027 price cap",62)
    P=[("Pay on receipt",2328,[1216,417,458,182,54]),("Direct debit",2166,V),("Prepayment",2108,[1216,413,305,122,52])];K=[c.c[1],c.c[2],c.c[0],"#A3978A","#111111"]
    x=64;yy=y
    for k,t in zip(K,["Energy","Networks","Running costs","Levies, VAT, other","Profit"]): c.add(R(x,yy,20,20,k),T(x+28,yy+17,t,20,c.bf,c.ink,600));x+=28+fw(t,20,c.bf,700)+24
    y+=52;rh=(c.bot+20-y)/3;u=850/2328
    for i,(n_,t,p) in enumerate(P):
        yy=y+i*rh;x=64;c.add(T(64,yy+24,n_,24,c.bf,c.ink,700),T(64+t*u+14,yy+34+(rh-50)/2+11,g(t),31,c.bf,c.ink,700))
        for v,k in zip(p,K):
            c.add(R(x,yy+36,v*u-1.5,rh-54,k))
            if v>100: c.add(T(x+v*u/2,yy+36+(rh-54)/2+8,g(v),21 if v>150 else 17,c.bf,on(k),700,"middle"))
            x+=v*u
    c.save()
def bulb(x,y,s,k): return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})"><path d="M20,0C9,0 1,8 1,19C1,27 6,31 9,36C11,39 11,41 11,44L29,44C29,41 29,39 31,36C34,31 39,27 39,19C39,8 31,0 20,0Z" fill="{k}"/><rect x="12" y="46.5" width="16" height="4.5" rx="2" fill="{k}"/><rect x="14" y="53" width="12" height="4.5" rx="2" fill="{k}"/></g>'
def Yy():  # bulbs
    c=kit(7,"Y",1080,1080,"divider");y=c.head(["One bulb in 42 is profit"],"Each bulb = £52 of a typical £2,166 yearly bill, part bulbs shown as parts",72,"top_thick")
    K=[c.c[0],c.c[1],c.c[2],"#A3978A","#D94437"];rows=[];cw=48;s=1.02;X=340;i=0;y+=10;n=12;rh=64
    tot=sum(math.ceil(v/52/n) for v in V);gapy=(c.bot+10-y-tot*rh)/4
    for v,k,n_ in zip(V,K,N):
        q=v/52;r=math.ceil(q/n);c.add(T(64,y+38,g(v),36,c.bf,tx(k,c.ink),700),T(64,y+64 if r>1 else y+62,n_,20,c.bf,c.ink,600))
        for j in range(math.ceil(q-1e-9)):
            f=min(1,q-j);xx=X+(j%n)*(cw+9);yy=y+(j//n)*rh
            if f>=.999: c.add(bulb(xx,yy,s,k))
            else: i+=1;c.add(f'<clipPath id="k{i}"><rect x="{xx:.1f}" y="{yy:.1f}" width="{40*s*f:.1f}" height="64"/></clipPath><g clip-path="url(#k{i})">{bulb(xx,yy,s,k)}</g>')
        y+=r*rh+gapy
    c.save()
def Zz():  # two quarters ribbon
    c=kit(8,"Z",1080,1200,"logo_underline_bleed");y=c.head(["Energy costs swell,","the rest barely moves"],"Parts of a typical yearly bill under the old and new price caps",74,"left_thin_44")
    c.add(T(64,y+20,"Oct to Dec 2026",21,c.bf,c.mu,600),T(706,y+20,"Jan to Mar 2027",21,c.bf,c.mu,600),T(64,y+58,"£1,723",36,c.bf,c.ink,700),T(706,y+58,"£2,166",36,c.bf,c.ink,700));y+=80
    u=(c.bot-8-y-4*12)/TOT;x0,x1=240,700;K=[c.c[0],c.c[1],c.c[2],"#A3978A","#111111"];bl=y+(TOT*u+48);a=bl-(1723*u+48);z=y
    for p,v,k,n_ in zip(PREV,V,K,N):
        c.add(hrib(x0+16,a,a+p*u,x1-16,z,z+v*u,LT.get(k,"#A3978A")),R(x0,a,16,p*u,k),R(x1-16,z,16,v*u,k),T(x0-14,a+p*u/2+10,g(p),28,c.bf,tx(k,c.ink),700,"end"),T(x1+14,z+v*u/2+10,g(v),28,c.bf,tx(k,c.ink),700),T(x1+14+fw(g(v),28,c.bf,700)+8,z+v*u/2+9,"Gas, electricity" if v>1000 else n_,19,c.bf,c.ink,600));a+=p*u+12;z+=v*u+12
    c.save()
def J():   # centred funnel, level sections
    c=kit(9,"J",1080,1350,"rule_above");y=c.head(["Down to the last £52"],"What is left of a typical £2,166 yearly energy bill after each cost",84,"top_thick")
    lv=[2166,950,533,236,52];h=(c.bot+30-y)/5;u=440/TOT;cx=540;K=["#17458F","#17458F","#17458F","#17458F",c.c[0]];tk=[""]+["−"+g(v) for v in V[:4]]
    for i,v in enumerate(lv):
        yy=y+i*h;w=v*u;n2=lv[i+1]*u if i<4 else w
        c.add(R(cx-w/2,yy,w,h*.55,K[i]))
        if i<4: c.add(f'<path d="M{cx-w/2:.1f},{yy+h*.55:.1f}C{cx-w/2:.1f},{yy+h*.8:.1f} {cx-n2/2:.1f},{yy+h*.75:.1f} {cx-n2/2:.1f},{yy+h:.1f}L{cx+n2/2:.1f},{yy+h:.1f}C{cx+n2/2:.1f},{yy+h*.75:.1f} {cx+w/2:.1f},{yy+h*.8:.1f} {cx+w/2:.1f},{yy+h*.55:.1f}Z" fill="{LT.get(K[i],"#D9CFBF")}"/>')
        c.add(T(64,yy+h*.24,g(v),42,c.bf,tx(K[i],c.ink),700),T(64,yy+h*.24+28,["Yearly bill","Left after energy","After pipes, wires","After running costs","Supplier profit"][i],20,c.bf,c.ink,600),T(64,yy+h*.24+52,f"{round(v/TOT*100)}p per £1" if i else "£1.00",18,c.bf,c.mu))
        if i<4: c.add(T(1016,yy+h*.72,"−"+g(V[i]),34,c.bf,c.ink,700,"end"),T(1016,yy+h*.72+26,N[i],20,c.bf,c.mu,600,"end"))
    c.save()
def K_():  # fan-out flow
    c=kit(10,"K",1080,1350,"divider","words");y=c.head(["One bill, five destinations"],SUB,84,"top_thin")
    u=500/TOT;x=540-250;K=[c.c[0],c.c[1],c.c[2],"#A3978A","#E8B83A"];yb=y+70;c.add(T(540,y+42,"£2,166 a year",42,c.bf,c.ink,700,"middle"),R(x,yb,500,14,c.ink));e=c.bot-70
    gp=(952-500)/4;ex=64
    S=[["Gas and","electricity"],["Pipes","and wires"],["Running","costs"],["Levies,","VAT, other"],["Supplier","profit"]]
    for i,(v,k) in enumerate(zip(V,K)):
        w=v*u;c.add(rib(x,x+w-1.5,yb+14,ex,ex+w,e-60,LT.get(k,"#D9CFBF")),R(ex,e-60,w,14,k));X=ex+w/2;X=min(X,975)
        c.add(T(X,e-10,g(v),40 if v>1000 else 31,c.bf,tx(k,c.ink),700,"middle"),T(X,e+18,f"{round(v/TOT*100) if v!=184 else 8}p per £1",17,c.bf,c.mu,600,"middle"),*[T(X,e+44+22*j,s,19,c.bf,c.ink,600,"middle") for j,s in enumerate(S[i])]);x+=w;ex+=w+gp
    c.save()
def LL():  # gas/electricity split bars
    c=kit(11,"L",1080,1350,"logo_underline",'none');y=c.head(["Every part of the bill,","split by gas and electricity"],SUB,66,"left_thick_34")
    c.add(R(64,y,20,20,c.c[0]),T(92,y+17,"Gas, £1,149",21,c.bf,c.ink,600),R(260,y,20,20,c.c[1]),T(288,y+17,"Electricity, £1,017",21,c.bf,c.ink,600));y+=60;rh=(c.bot+20-y)/5;u=770/1216
    for i,(v,a,e,n_) in enumerate(zip(V,GAS,ELE,N)):
        yy=y+i*rh;bh=rh-84;c.add(T(64,yy+26,n_,26,c.bf,c.ink,700),R(64,yy+42,a*u,bh,c.c[0]),R(64+a*u+2,yy+42,e*u,bh,c.c[1]),T(64+v*u+18,yy+42+bh/2+4,g(v),40,c.bf,c.ink,700),T(64+v*u+18,yy+42+bh/2+30,f"{round(v/TOT*100) if v!=184 else 8}p per £1",18,c.bf,c.mu,600))
        if a>140: c.add(T(64+a*u/2,yy+42+bh/2+10,g(a),26 if a>400 else 21,c.bf,on(c.c[0]),700,"middle"),T(64+a*u+e*u/2,yy+42+bh/2+10,g(e),26 if e>400 else 21,c.bf,on(c.c[1]),700,"middle"))
    c.save()
def M():   # two-sided funnel: big taps
    c=kit(12,"M",1080,1350,"divider");c.c=["#1F2F63","#D94437","#E8B83A"];y=c.head(["Watch the bill drain away"],SUB,84,"top_thick")
    k=420/TOT;X=540-210;left=TOT;h=(c.bot-50-y)/4.35;yy=y;lo=X;hi=X+420
    c.add(T(540,yy+36,"£2,166 yearly bill",36,c.bf,c.ink,700,"middle"));yy+=54;c.add(R(lo,yy,420,12,c.c[0]));yy+=12
    for i in range(4):
        w=V[i]*k;e=yy+h*.72;sd=-1 if i%2 else 1   # costs leave right, then left, in turn
        if sd>0: nlo,nhi=lo,hi-w;a0,a1=nhi,hi;b0=790 if i else 1016-w
        else: nlo,nhi=lo+w,hi;a0,a1=lo,nlo;b0=64+100
        nh=h
        c.add(R(nlo,yy,nhi-nlo,nh,LT["#E8B83A"] if i==3 else LT["#1F2F63"]),rib(a0,a1,yy,b0,b0+w,e,LT["#D94437"]),R(b0,e,w,12,c.c[1]))
        tx0,an=(b0,"start") if i else (1016,"end")
        if sd<0: tx0,an=64,"start"
        c.add(T(tx0,e+48,"−"+g(V[i]),38,c.bf,c.c[1],700,an),T(tx0,e+74,N[i],21,c.bf,c.ink,600,an));lo,hi=nlo,nhi;yy+=nh;left-=V[i]
        if i<3: c.add(R(lo,yy-5,hi-lo,10,c.c[0]),T((lo+hi)/2,yy-18,g(left),28 if hi-lo>80 else 21,c.bf,c.c[0],700,"middle"))
    c.add(R(lo,yy-2,hi-lo,12,"#B48A0E"),T(hi+18,yy-14,"£52",44,c.bf,"#B48A0E",700),T(hi+18,yy+16,"Supplier profit, 2p per £1",21,c.bf,c.ink,600));c.save()
if __name__=="__main__":
    for f in (A,B_,Cc,D_,E_,F_,Rr,Ss,Tt,U_,Vv,Ww,Xx,Yy,Zz,J,K_,LL,M):
        if len(sys.argv)<2 or f.__name__[0] in sys.argv[1]: f()
