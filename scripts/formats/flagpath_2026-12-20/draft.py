"""A-F looks, R-Z experiments and J-M remixes for the 20 Dec 2026 Flag path exporters post. python3 draft.py [letters]
Reuses the helpers of the 18 Dec rankflags and 19 Dec flagscale draft builders."""
import sys, os, json, math
H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,"/tmp/tev/scripts"); sys.path.insert(0,H0+"/../rankflags_2026-12-18")
KF="/tmp/kits.json"; open(KF,"w").write(open(H0+"/kits.json").read())
import draft as D0
from te_flags import flag
mix,hx=D0.mix,D0.hx; D0.KITS[:]=[json.loads(l) for l in open(KF)]
_w0=D0.C.w; D0.C.w=lambda s,t,z,wt=500:_w0(s,t,z,wt)*(1 if s.bf=="Inter" else 1.07)
T=26275
R=[dict(c=r["code"],n=r["name"],v=r["value"],p=r["prev"],f=r["fact"].replace("Top export: ","").replace("Top: ",""),l=r["label"],rk=i+1) for i,r in enumerate(json.load(open(H0+"/data.json"))["rows"])]
REST=T-sum(r["v"] for r in R); G={"microchips":"Microchips","cars":"Cars","oil":"Oil"}
SRC="Source: WTO; UN Comtrade; Eurostat; national customs data"; SW="Source: World Trade Organization, October 2026"
TL="The world’s 20 biggest exporters"; SS="Goods exports in 2025, with each one’s top export. Follow the arrows."
cap=lambda t:t[0].upper()+t[1:]
def tc(s,c): return "#FFFFFF" if sum(hx(c))/3<140 else s.ink
def fit(s,t,z,m,wt=600): return min(z,m/s.w(t,1,wt))
def gc(s,r): return {"microchips":s.hi,"cars":s.q["lo"],"oil":s.q.get("third","#2E8F6C")}.get(r["f"],"#D9CFBF")
def f_path(s,y0,y1):
    n=s.q.get("cols",5); nr=math.ceil(20/n); cw=(s.Rr-s.L)/n; ch=(y1-y0)/nr; full=s.q.get("full"); z=s.q.get("fz",19); tx=z*4.0 if not s.q.get("nofact") else z*2.75
    FW=min(cw*(.72 if n>5 else .64),(ch-tx-14)/.75); FH=FW*.75; S=f'fill="none" stroke="{s.ink}" stroke-width="3" stroke-linecap="round" stroke-dasharray="0.1 8"'
    ar=lambda x,y,d:s.o.append(f'<polygon points="{x:.1f},{y:.1f} {x-d*12:.1f},{y-6.5:.1f} {x-d*12:.1f},{y+6.5:.1f}" fill="{s.ink}"/>'); P=[]
    for i in range(20):
        k,j=divmod(i,n); c=j if k%2==0 else n-1-j; P.append((s.L+(c+.5)*cw,y0+k*ch+FH/2,1 if k%2==0 else -1))
    for (x,y,d),(x2,y2,_) in zip(P,P[1:]):
        a=x+d*(FW/2+8)
        if abs(y-y2)<1: b=x2-d*(FW/2+6); s.o.append(f'<path d="M{a:.1f},{y:.1f}L{b-d*12:.1f},{y:.1f}" {S}/>'); ar(b,y,d)
        else: q=min(58,s.W-20-a if d>0 else a-20)*1.25; s.o.append(f'<path d="M{a:.1f},{y:.1f}C{a+d*q:.1f},{y:.1f} {a+d*q:.1f},{y2:.1f} {a+d*16:.1f},{y2:.1f}" {S}/>'); ar(a,y2,-d)
    for r,(x,y,d) in zip(R,P):
        b=y+FH/2; s.fl(r["c"],x-FW/2,y-FH/2,FW,FH); nz=fit(s,r["n"],z,cw-z*1.9-6); w=s.w(r["n"],nz,600)+z*1.65; x0=x-w/2; s.ci(x0+z*.62,b+z,round(z*.62,1),s.ink); s.t(x0+z*.62,b+z*1.25,str(r["rk"]),z*.7,s.bg,700,"middle")
        s.t(x0+z*1.65,b+z*1.36,r["n"],nz,wt=600); s.t(x,b+z*2.65,r["l"],z*1.2,wt=700,a="middle")
        if not s.q.get("nofact"): t=("Top export: " if full else "")+r["f"]; t=t if full else cap(t); t="Top: oil and gold" if full and r["c"]=="ae" else t; s.t(x,b+z*3.65,t,fit(s,t,z*.82,cw-4,500),s.mu,500,"middle")
def f_bars(s,y0,y1):
    rh=(y1-y0)/20; fs=min(24,rh*.48); fw=min(52,rh*.92); X=s.L+fw+14+max(s.w(r["n"],fs,600) for r in R)+16; XM=s.Rr-s.w("$3.77tn",fs,700)-12; m=s.q.get("mode")
    for i,r in enumerate(R):
        cy=y0+(i+.5)*rh; s.fl(r["c"],s.L,cy-fw*.375,fw); s.t(s.L+fw+14,cy+fs*.36,r["n"],fs,wt=600); w=(XM-X)*r["v"]/R[0]["v"]; c=gc(s,r) if m=="group" else (s.hi if (i==0 if m=="top" else r["c"]=="gb") else s.q["lo"])
        if m=="lolli": s.l(X,cy,X+w,cy,c,4); s.ci(X+w,cy,rh*.2,c); w+=rh*.2
        else: s.r(X,cy-rh*.34,w,rh*.68,c,min(s.q.get("radius",0),6))
        s.t(X+w+10,cy+fs*.36,r["l"],fs,wt=700); zz=fs*.86
        if s.q.get("fact",True): s.t(X+w+10+s.w(r["l"],fs,700)+14,cy+fs*.36,cap(r["f"]),zz,s.mu,500) if i else s.t(X+14,cy-7 if m=="lolli" else cy+fs*.34,cap(r["f"]),zz*.9 if m=="lolli" else zz,s.mu if m=="lolli" else tc(s,c),500)
    if m=="group":
        yy=y1-rh*6.6; xx=s.Rr-215
        for nme,c in [("Microchips",s.hi),("Cars",s.q["lo"]),("Oil",s.q.get("third")),("Something else","#D9CFBF")]: s.r(xx,yy,24,24,c); s.t(xx+36,yy+19,nme,21,wt=600); yy+=38
def f_cols(s,y0,y1):
    cw=(s.Rr-s.L)/20; fh=cw*.82*.75; base=y1-fh-30; top=y0+30
    for i,r in enumerate(R):
        x=s.L+i*cw; h=(base-top)*r["v"]/R[0]["v"]; s.r(x+cw*.1,base-h,cw*.8,h,s.hi if i==0 else s.q["lo"]); t=r["l"].replace("$","") if i>2 else r["l"]; s.t(x+cw/2,base-h-9,f'{r["v"]:,.0f}',18,wt=700,a="middle"); s.fl(r["c"],x+cw*.09,base+8,cw*.82)
        nm={"United States":"US","United Kingdom":"UK","Netherlands":"Neth.","South Korea":"S. Korea","Switzerland":"Switz.","Hong Kong":"H. Kong"}.get(r["n"],r["n"]); s.t(x+cw/2,y1-2,nm,fit(s,nm,13.5,cw-3,600),wt=600,a="middle")
    s.l(s.L,base,s.Rr,base,s.ink,2.5)
def squar(ar,x,y,w,h,out):
    if not ar: return
    side=min(w,h); worst=lambda row:max(max(side*side*a/sum(row)**2,sum(row)**2/(side*side*a)) for a in row); row=[ar[0]]; i=1
    while i<len(ar) and worst(row+[ar[i]])<=worst(row): row.append(ar[i]); i+=1
    S=sum(row)
    if w>=h:
        cw=S/h; yy=y
        for a in row: out.append((x,yy,cw,a/cw)); yy+=a/cw
        squar(ar[i:],x+cw,y,w-cw,h,out)
    else:
        rh=S/w; xx=x
        for a in row: out.append((xx,y,a/rh,rh)); xx+=a/rh
        squar(ar[i:],x,y+rh,w,h-rh,out)
def legend(s,x,y,z=20):
    for n,c in [("Microchips",s.hi),("Cars",s.q["lo"]),("Oil",s.q["third"]),("Something else","#D9CFBF")]: s.r(x,y,z*1.1,z*1.1,c); s.t(x+z*1.6,y+z*.92,n,z,wt=600); x+=z*1.6+s.w(n,z,600)+34
def f_tree(s,y0,y1):
    legend(s,s.L,y0+2); y0+=44; out=[]; W,H=s.Rr-s.L,y1-y0; tot=sum(r["v"] for r in R); squar([r["v"]/tot*W*H for r in R],s.L,y0,W,H,out)
    for r,(x,y,w,h) in zip(R,out):
        c=gc(s,r); s.r(x+2,y+2,w-4,h-4,c,s.q.get("radius",0)); k=tc(s,c); z=min(34,math.sqrt(w*h)*.12); z=fit(s,r["n"],z,w-24,700); s.t(x+12,y+10+z,r["n"],z,k,700); s.t(x+12,y+10+z*2.2,r["l"],z,k,600); ft=cap(r["f"]); s.t(x+12,y+10+z*3.3,ft,fit(s,ft,z*.85,w-22,500),k,500)
        fw=min(60,w*.36); 
        if h>z*3.6+fw*.75+26: s.fl(r["c"],x+12,y+h-12-fw*.75,fw)
def f_groups(s,y0,y1):
    """flags sorted into columns by top export"""
    cols=[("Microchips",[r for r in R if r["f"]=="microchips"]),("Cars",[r for r in R if r["f"]=="cars"]),("Oil",[r for r in R if r["f"]=="oil"]),("Gold",[r for r in R if r["f"]=="gold"]),("Something else",[r for r in R if r["f"] not in ("microchips","cars","oil","gold")])]
    oth=cols.pop()[1]; n=4; cw=(s.Rr-s.L)/n; split=y0+(y1-y0)*.66; ch=(split-y0-50)/4; cs=[s.hi,s.q["lo"],s.q["third"],"#E8B83A"]
    for i,(nm,rs) in enumerate(cols):
        x=s.L+i*cw; s.r(x+6,y0,cw-12,40,cs[i],min(4,s.q.get("radius",0))); s.t(x+cw/2,y0+28,nm,22,tc(s,cs[i]),700,"middle")
        for j,r in enumerate(rs):
            y=y0+56+j*ch; fw=min(cw*.5,(ch-44)/.75); s.fl(r["c"],x+(cw-fw)/2,y,fw); s.t(x+cw/2,y+fw*.75+23,f'{r["n"]} {r["l"]}',fit(s,r["n"]+" "+r["l"],18,cw-8,600),wt=600,a="middle")
    s.t(s.L+6,split+26,"Something else",22,wt=700); s.l(s.L+6,split+38,s.Rr-6,split+38,s.q["grid"],2); m=len(oth); cw=(s.Rr-s.L)/m
    for i,r in enumerate(oth):
        x=s.L+i*cw; fw=min(cw*.66,(y1-split-118)/.75); y=split+56; s.fl(r["c"],x+(cw-fw)/2,y,fw); s.t(x+cw/2,y+fw*.75+23,r["n"],fit(s,r["n"],18,cw-6,600),wt=600,a="middle"); s.t(x+cw/2,y+fw*.75+44,cap(r["f"]),fit(s,cap(r["f"]),16,cw-6,500),s.mu,500,"middle")
def f_growth(s,y0,y1):
    Q=sorted(R,key=lambda r:-(r["v"]/r["p"])); rh=(y1-y0)/20; fw=min(46,rh*.92); z=min(22,rh*.5); X=s.L+fw+14+165+50; un=(s.Rr-X-80)/36
    for i,r in enumerate(Q):
        g=(r["v"]/r["p"]-1)*100; cy=y0+(i+.5)*rh; s.fl(r["c"],s.L,cy-fw*.375,fw); s.t(s.L+fw+14,cy+z*.36,r["n"],z,wt=600); w=abs(g)*un; c="#2E8F6C" if g>=0 else "#D94437"; s.r(X if g>=0 else X-w,cy-rh*.32,max(w,1.5),rh*.64,c); t=("+" if round(g)>0 else "−" if round(g)<0 else "")+f"{abs(g):.0f}%"; s.t(X+max(w,0)+10 if g>=0 else X+10,cy+z*.36,t,z,wt=700)
    s.l(X,y0,X,y1,s.ink,2)
def f_stairs(s,y0,y1):
    A=R[:10]+[dict(c=None,n="Next 10",v=sum(r["v"] for r in R[10:]),rk=11)]; n=11; cw=(s.Rr-s.L)/n; base=y1-72; H=base-y0-26; k=H/75; cum=0
    for p in (25,50,75): yy=base-k*p; s.l(s.L,yy,s.Rr,yy,s.q["grid"],1.3); s.t(s.L,yy-7,f"{p}%",16,s.mu)
    for i,r in enumerate(A):
        p=r["v"]/T*100; x=s.L+i*cw; y=base-k*(cum+p); s.r(x+4,y,cw-8,k*p,"#A3978A" if i==10 else s.hi if i==0 else s.q["lo"]); cum+=p; s.t(x+cw/2,y-9,f"{p:.0f}%",20,wt=700,a="middle")
        if i<10: s.l(x+cw-4,y,x+cw+4,y,s.mu,1.5); s.fl(r["c"],x+cw*.17,base+9,cw*.66)
        s.t(x+cw/2,y1-2,r["n"],fit(s,r["n"],16,cw-4),wt=600,a="middle")
    s.l(s.L,base,s.Rr,base,s.ink,2)
def f_hundred(s,y0,y1):
    vs=[r["v"]/T*100 for r in R]+[REST/T*100]; n=[int(v) for v in vs]; o=sorted(range(21),key=lambda i:n[i]-vs[i])
    for i in o[:100-sum(n)]: n[i]+=1
    print("hundred",n,sum(n)); seq=[i for i,k in enumerate(n) for _ in range(k)]; g=6; kw=235; W=s.Rr-s.L-kw; ch=(y1-y0+g)/10-g; c=min((W+g)/10-g,ch*1.1); ch=min(ch,c*1.2)
    for j,i in enumerate(seq):
        x=s.L+(j%10)*(c+g); y=y0+(j//10)*(ch+g)
        s.o.append(flag(R[i]["c"],x,y,c,ch,"h%d"%j,"xMinYMid" if R[i]["c"] in ("cn","us","tw","sg") else "xMidYMid",3)) if i<20 else s.r(x,y,c,ch,"#D9CFBF",3)
    X=s.L+10*(c+g)+16; rh=(ch*10+g*9)/21
    for i in range(21): cy=y0+(i+.5)*rh; s.t(X+36,cy+7,str(n[i]),21,wt=700,a="end"); s.t(X+48,cy+7,R[i]["n"] if i<20 else "Everyone else",19,wt=600)
def f_two(s,y0,y1):
    m=s.W/2; g=26; rh=(y1-y0)/10; fw=min(66,rh*.95)
    for i,r in enumerate(R):
        x0,x1=(s.L,m-g) if i<10 else (m+g,s.Rr); cy=y0+(i%10+.5)*rh; s.t(x0+26,cy+7,str(r["rk"]),19,s.mu,700,"end"); s.fl(r["c"],x0+38,cy-fw*.375,fw); s.t(x0+50+fw,cy-2,r["n"],22,wt=700); s.t(x0+50+fw,cy+20,cap(r["f"]),16.5,s.mu,500); s.t(x1,cy+8,r["l"],24,wt=700,a="end")
        if i%10: s.l(x0,cy-rh/2,x1,cy-rh/2,s.q["grid"],1)
    s.l(m,y0,m,y1,s.q["grid"],1.5)
def f_dots(s,y0,y1):
    """area-true circles in rows of five"""
    cw=(s.Rr-s.L)/5; rh=[.36,.235,.21,.195]; k=min(cw*.49,(y1-y0)*.36/2-28)/math.sqrt(R[0]["v"]); y=y0
    for q in range(4):
        h=(y1-y0)*rh[q]; row=R[q*5:q*5+5]; mr=k*math.sqrt(row[0]["v"])
        for j,r in enumerate(row):
            rr=k*math.sqrt(r["v"]); x=s.L+(j+.5)*cw; cy=y+h-52-rr; i=q*5+j
            s.o.append(f'<clipPath id="q{i}"><circle cx="{x:.1f}" cy="{cy:.1f}" r="{rr:.1f}"/></clipPath><g clip-path="url(#q{i})">'+flag(r["c"],x-rr*(1.02 if r["c"] in ("cn","tw","sg") else 1.34),cy-rr,rr*2.68,rr*2,"z%d"%i,"xMidYMid",0)+f'</g><circle cx="{x:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="none" stroke="{s.ink}" stroke-width="1.5"/>'); s.t(x,y+h-27,r["n"],fit(s,r["n"],18,cw-6),wt=600,a="middle"); s.t(x,y+h-6,r["l"],18,wt=700,a="middle")
        y+=h
def f_region(s,y0,y1):
    RG=[("Asia",["cn","hk","jp","kr","tw","sg","vn","in"]),("Europe",["de","nl","it","fr","be","gb","ch","es"]),("North America",["us","mx","ca"]),("Middle East",["ae"])]; X={r["c"]:r for r in R}; S=[sum(X[c]["v"] for c in cs) for _,cs in RG]; base=y1-40; k=(base-y0-40)/max(S); cw=(s.Rr-s.L)/4
    for i,((nm,cs),t) in enumerate(zip(RG,S)):
        x=s.L+i*cw+10; w=cw-20; y=base; c=[s.hi,s.q["lo"],s.q["third"],"#D9CFBF"][i]
        for a in cs:
            r=X[a]; h=k*r["v"]; y-=h; s.r(x,y+1.2,w,h-2.4,c); z=min(19,h*.62); fw=min(34,h*.85*1.33); s.fl(a,x+8,y+h/2-fw*.375,fw); s.t(x+16+fw,y+h/2+z*.36,r["n"]+" "+r["l"],fit(s,r["n"]+" "+r["l"],z,w-fw-24),tc(s,c),600)
        s.t(x+w/2,y-12,f"${t/1000:.1f}tn",30,wt=700,a="middle"); s.t(x+w/2,y1-8,nm,22,wt=700,a="middle")
    s.l(s.L,base,s.Rr,base,s.ink,2)
def f_table(s,y0,y1):
    rh=(y1-y0-44)/20; yt=y0+44; cx=[s.L+545,s.L+670,s.L+715]; s.t(cx[0],y0+26,"Exports",19,s.mu,600,"end"); s.t(cx[1],y0+26,"On 2024",19,s.mu,600,"end"); s.t(cx[2],y0+26,"Top export",19,s.mu,600); s.l(s.L,yt-6,s.Rr,yt-6,s.ink,2.5)
    for i,r in enumerate(R):
        cy=yt+(i+.5)*rh; g=(r["v"]/r["p"]-1)*100; s.t(s.L+28,cy+8,str(r["rk"]),20,s.mu,600,"end"); fw=min(48,rh*.95); s.fl(r["c"],s.L+44,cy-fw*.375,fw); s.t(s.L+106,cy+8,r["n"],23,wt=700); s.t(cx[0],cy+8,r["l"],24,wt=700,a="end"); gg=round(g); s.t(cx[1],cy+8,"0%" if not gg else ("+" if gg>0 else "−")+f"{abs(gg)}%",21,"#2E8F6C" if gg>0 else "#D94437" if gg<0 else s.mu,700,"end"); s.t(cx[2],cy+8,cap(r["f"]),21,s.ink,500); s.l(s.L,cy+rh/2,s.Rr,cy+rh/2,s.q["grid"],1)
F={n[2:]:f for n,f in globals().items() if n.startswith("f_")}; D0.F.clear(); D0.F.update(F); D0.SRC=SRC
def K(i,form,W,H,B,**kw): return D0.K(i,form,W,H,B,**{**dict(title=[TL],sub="Goods exports in 2025, with each one’s top export",third=D0.KITS[i]["third"]),**kw})
def A(form,W,H,B,tf,bf="Inter",**kw): return D0.A(form,W,H,B,tf,bf,**{**dict(title=[TL],sub=SS),**kw})
SP={
 "A":A("path",1080,1080,66,["DM Serif Display",400],cf=150,bg="#FFFFFF",cols=5,fz=17),
 "B":A("path",1080,1200,60,["Gloock",400],"DM Sans",logo="text",centre=True,bar="top_thin",bg="#FFFFFF",full=True,fz=18),
 "C":A("path",1080,810,40,["PT Serif",700],"Libre Franklin",title=[],cols=7,z=2,fz=16.5),
 "D":A("path",1080,860,44,["PT Serif",700],"Libre Franklin",title=[],logo="none",z=2,fz=17),
 "E":A("path",1080,864,54,["Libre Caslon Text",700],"DM Sans",cols=7,logo="none",bar="top_thick",ts=58,fz=16),
 "F":A("bars",1080,1350,60,["Liberation Serif",700],"Libre Franklin",title=["China sells the world more","goods than any other country"],bar="left_thick_44",footer="rule_above",mode="top",lo="#3A6FC4",ts=60,sub="Goods exports in 2025, with each one’s top export"),
 "R":K(0,"tree",1080,1200,56,ink="#1F2F63",sub="Box size = goods exports in 2025, colour = top export"),
 "S":K(1,"groups",1080,1080,52,title=["What the biggest exporters sell most of"],logo="text",sub="Top export of the 20 biggest goods exporters, with their total exports, 2025",bar="top_thin"),
 "T":K(2,"cols",1080,810,46,footer="divider",ts=64,sub="Goods exports in 2025, billion US dollars",src=SW),
 "U":K(3,"growth",1080,1200,60,title=["Whose exports grew fastest?"],sub="Change in goods exports, 2025 compared with 2024, 20 biggest exporters",logo="none",src=SW),
 "V":K(4,"stairs",1080,810,50,title=["Twenty exporters, 70% of world exports"],sub="Share of the world’s goods exports, adding up from left to right, 2025",logo="text",ts=60,bar="top_thin",src=SW),
 "W":K(5,"hundred",1080,1080,56,title=["If the world exported $100 of goods"],sub="Where the $100 would come from, 2025, rounded to whole dollars",logo="none",src=SW),
 "X":K(6,"two",1080,864,50,ts=62,footer="logo_underline"),
 "Y":K(7,"dots",1080,1080,54,sub="Circle area = goods exports in 2025",bar="top_thick",logo="text",src=SW),
 "Z":K(8,"region",1080,1080,58,title=["Where the biggest exporters are"],sub="Goods exports in 2025, the world’s 20 biggest exporters by region",logo="none",src=SW),
 "J":K(9,"table",1080,1350,60,sub="Goods exports in 2025, change on 2024 and top export",footer="rule_above",bar="top_thick"),
 "K":K(10,"path",1080,1350,56,cols=4,fz=21,logo="text",sub=SS),
 "L":K(11,"bars",1080,1350,60,mode="lolli",logo="none",bar="top_thin",title=["Who exports the most?"],sub="Goods exports in 2025, with each one’s top export. UK highlighted."),
 "M":K(12,"bars",1080,1350,60,mode="group",title=["Chips, cars and oil lead for 12","of the 20 biggest exporters"],bar="left_thin_44",ts=58,footer="logo_underline_bleed",sub="Goods exports in 2025, bars coloured by top export"),
}
if __name__=="__main__":
    for l in (sys.argv[1:] or SP): D0.build(l,SP[l])
