import sys,os,subprocess,json,html,math
SR="/tmp/tev/scripts"; sys.path.insert(0,SR)
import te_footer,te_logo,te_headbar
from PIL import ImageFont
sys.argv=["m","/tmp/work/data.json","/tmp/work/dm"]
os.environ.pop("TE_FOOTER",None)
g={"__file__":SR+"/make_mapvs.py","__name__":"x"}; exec(compile(open(SR+"/make_mapvs.py").read(),"m","exec"),g)
MP=g["maps"];cut=g["cut_from_top"];BXS=g["BXS"];BY=g["BY"]
V=[72.3,53.8]; NM=["UK","Italy"]; SRC="Source: OECD labour statistics, 2025 averages; ONS; Istat"
OD="/tmp/work/d"; os.makedirs(OD,exist_ok=True)
E=lambda t:html.escape(str(t),quote=False)
_f={}
def fnt(fam,wt):
    if (fam,wt) not in _f:
        p=subprocess.run(["fc-match","-f","%{file}",f"{fam}:weight={200 if wt>=600 else 80}"],capture_output=True,text=True).stdout
        f=ImageFont.truetype(p,100)
        try:f.set_variation_by_axes([wt] if len(f.get_variation_axes())==1 else [14,wt])
        except Exception:pass
        _f[(fam,wt)]=f
    return _f[(fam,wt)]
def tw(s,sz,fam,wt):return fnt(fam,wt).getlength(s)*sz/100
class P:
    def __init__(s,W,H,bg,ink,muted,tf,bf,M=72):
        s.W,s.H,s.bg,s.ink,s.mu,s.tf,s.bf,s.M=W,H,bg,ink,muted,tf,bf,M; s.o=[f'<rect width="{W}" height="{H}" fill="{bg}"/>']; s.n=0
    def a(s,x):s.o.append(x)
    def t(s,x,y,txt,sz,fam=None,wt=400,fill=None,an="start",mx=None,it=False):
        fam=fam or s.bf
        if mx:
            while tw(txt,sz,fam,wt)>mx and sz>8: sz-=.5
        s.a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{sz}" fill="{fill or s.ink}" text-anchor="{an}"{" font-style=%sitalic%s"%(chr(34),chr(34)) if it else ""}>{E(txt)}</text>'); return sz
    def r(s,x,y,w,h,f,rx=0,ex=""):s.a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" rx="{rx}" {ex}/>')
    def head(s,lines,sub,sz=96,bar=None,y=None,rule=None,center=False):
        M=s.M;x=M;y=y or M; W=s.W-2*M
        if rule: s.r(0,0,s.W,10,rule); s.r(M,10,70,22,rule)
        sp=te_headbar.SHAPES.get(bar) if bar else None
        if sp and sp["kind"]=="left": x+=sp["t"]+sp["gap"]; W-=sp["t"]+sp["gap"]
        if sp and sp["kind"]=="top": s.r(x if not center else s.W/2-48,y,96,sp["t"],s.ink); y+=sp["t"]+sp["gap"]
        wt=700 if s.tf[1]>=600 else 400
        while max(tw(l,sz,s.tf[0],wt) for l in lines)>W: sz-=1
        y0=y; 
        for i,l in enumerate(lines): s.t(s.W/2 if center else x,y+sz*.74+i*sz*1.1,l,sz,s.tf[0],wt,an="middle" if center else "start")
        yb=y+sz*.74+(len(lines)-1)*sz*1.1
        if sp and sp["kind"]=="left": s.r(M,y0,sp["t"],yb-y0+sz*.04,s.ink)
        ys=yb+sz*.28+34
        if sub: s.t(s.W/2 if center else x,ys,sub,27,wt=400,fill=s.mu,an="middle" if center else "start",mx=W); return ys+14
        return yb+sz*.25
    def foot(s,var="rule_above",style="full",src=SRC,h=46):
        M=s.M;b=s.H-min(M,56)
        if style=="full":
            x,top=te_footer.footer(var,M,s.W-M,b,src,h=h,size=19,ink=s.ink,muted=s.mu,font=s.bf,bleed_right=s.W); s.a(x); return top
        top=b-h; s.r(M,top-12,s.W-2*M,2.4,s.ink)
        s.t(M,top+.86*h,src,19,wt=500,fill=s.mu)
        if style=="words": s.a(te_logo.logo(s.W-M,top,h*1.05,mark=False))
        return top-12
    def map(s,i,cx,cy,sc,col,tint=None,ow=1.6,pct=None):
        s.n+=1;m=MP[i];k=f"k{s.n}";pct=V[i] if pct is None else pct
        tr=f'translate({cx-225*sc:.2f},{cy-300*sc:.2f}) scale({sc:.4f}) translate({m["dx"]-BXS[i]:.2f},{m["dy"]-BY:.2f})'
        yc=cut(m,1-pct/100)
        s.a(f'<g transform="{tr}"><defs><clipPath id="{k}"><path d="{m["P"]}"/></clipPath></defs><g clip-path="url(#{k})"><rect x="-40" y="-40" width="560" height="720" fill="{tint or col}" fill-opacity="{1 if tint else .18}"/><rect x="-40" y="{yc}" width="560" height="720" fill="{col}"/><rect x="-40" y="{yc-1.2}" width="560" height="2.4" fill="{s.ink}"/></g><path d="{m["P"]}" fill="none" stroke="{s.ink}" stroke-width="{ow/sc:.2f}"/></g>')
    def save(s,n):
        p=f"{OD}/{n}.svg"; open(p,"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{s.W}" height="{s.H}">'+"".join(s.o)+"</svg>"); subprocess.run(["rsvg-convert",p,"-o",f"{OD}/{n}.png"],check=True)

YRS=[2020,2021,2022,2023,2024,2025]
SER={"UK":[71.7,71.8,71.9,71.8,71.9,72.3],"Italy":[48.4,49.4,51.1,52.5,53.3,53.8]}
SEC={"UK":(72.3,71.7),"Italy":(53.8,48.4)}   # 2025, 2020
def two(p,y0,y1,cols,numf,labsize=76,note=True,wt=700,sub="of women aged 15 to 64 in work"):
    lab=labsize*1.0+42+(30 if sub else 0); nt=34 if note else 0
    hh=y1-y0-lab-nt-24; sc=min(hh/600,(p.W-2*p.M)/2/455); blk=600*sc+lab+nt+12; y=y0+(y1-y0-blk)/2
    for i in (0,1):
        cx=p.W/2+(-1,1)[i]*(p.W-2*p.M)/4
        p.map(i,cx,y+300*sc,sc,cols[i]); b=y+600*sc+labsize*.85+12
        p.t(cx,b,f"{V[i]}%",labsize,numf,wt,cols[i],"middle"); p.t(cx,b+38,NM[i],32,p.bf,700,an="middle")
        if sub:p.t(cx,b+68,sub,21,fill=p.mu,an="middle")
    if note:p.t(p.W/2,y+blk,"Maps are filled to each national share, not by region. Same size, not to scale",18,fill=p.mu,an="middle")
K={}
for l in open('/tmp/work/kits.txt'):
    if l.startswith('{'): k=json.loads(l);K[k["name"]]=k
CREAM="#FAF7F0";INK="#141414";MU="#5A554B";RED,BLU,NAVY,GRN,GOLD,PLUM,ORG="#D94437","#3A6FC4","#1F2F63","#2E8F6C","#E8B83A","#9C4A8C","#DD7F2E"
T1="More than 7 in 10 UK women have"; T2="a job, in Italy it is just over half"; SUB="Employment rate of women aged 15 to 64, 2025"
SH="Women in work: UK vs Italy"
BT=("Bitter",700)
def fmt(v): return f"{v:.1f}%"
def A():
    p=P(1080,1080,CREAM,INK,MU,BT,"Bitter",80); top=p.H-80; p.t(80,top,SRC,18,wt=500,fill=MU)
    p.t(540,top-62,SUB,27,fill="#444",an="middle",mx=920); sz=96
    while tw(SH,sz,"Bitter",700)>920: sz-=1
    p.t(540,top-62-48,SH,sz,wt=700,an="middle"); two(p,40,top-62-48-sz*.8-46,[NAVY,GRN],"Bitter",70,sub=None)
    p.a(te_logo.logo(1040,40,50)); p.save("A")
def Bc():
    p=P(1080,900,"#FFFFFF",INK,MU,BT,"Bitter",60); p.t(60,86,SUB,27,fill="#444",mx=960); f=p.foot("divider"); two(p,120,f-20,[NAVY,GRN],"Bitter",76); p.save("Bc")
def Cc():
    p=P(1080,740,CREAM,INK,MU,BT,"Bitter",60); p.t(60,78,SUB,26,fill="#444",mx=960); two(p,106,664,[NAVY,GRN],"Bitter",72); p.t(60,706,SRC,18,wt=500,fill=MU); p.save("Cc")
def D():
    p=P(1080,1200,"#FFFFFF",INK,MU,BT,"Bitter",76); y=p.head([SH],SUB,bar="top_thin"); f=p.foot("logo_underline")
    p.t(540,f-30,"72 in every 100 women in the UK, 54 in Italy",27,wt=700,an="middle",mx=920)
    two(p,y+14,f-72,[BLU,GRN],"Bitter",84); p.save("D")
def Ee():
    p=P(1080,1350,CREAM,INK,MU,BT,"Bitter",70); y=p.head([T1,T2],SUB,bar="left_thin_34"); f=p.foot(style="words"); two(p,y+16,f-30,[NAVY,GRN],"Bitter",92); p.save("E")
def waffle(p,x,y,s,pct,col,rest,gap=.14,rx=0):
    c=s/10
    for n in range(100):
        r=9-n//10;q=n%10; X=x+q*c;Y=y+r*c;w=c*(1-gap); part=max(0,min(1,pct-n))
        p.r(X,Y,w,w,rest,rx)
        if part>0: p.r(X,Y,w*part,w,col,rx if part==1 else 0)
def Fw():
    p=P(1080,1080,"#FDFBF6",INK,MU,BT,"Bitter",76); y=p.head([SH],SUB,bar="top_thick",sz=84); f=p.foot(style="none"); s=430; y0=y+50
    for i,(x,c) in enumerate([(76,NAVY),(574,GRN)]):
        waffle(p,x,y0,s,V[i],c,"#D9CFBF"); p.t(x,y0+s+74,fmt(V[i]),76,wt=700,fill=c); p.t(x+424,y0+s+74,NM[i],38,wt=700,an="end")
    p.t(76,f-22,"Each square is 1 in every 100 women aged 15 to 64",22,fill=MU); p.save("F")
def kp(name,W,H,M=72):
    k=K[name]; tf=tuple(k["fonts"]["title"]); return P(W,H,k["bg"],k["ink"],k["muted"],tf,k["fonts"]["body"][0],M),k
def R():   # butterfly 2020 vs 2025
    p,k=kp("Mint ledger",1080,1080); c=[k["third"],k["second"]]; y=p.head(["Italy is catching up,","but slowly"],"Employment rate of women aged 15 to 64, 2020 and 2025",sz=78,bar="left_thick_44"); f=p.foot("rule_above")
    cx=540; S=5.0; rows=[("2020",1),("2025",0)]
    p.t(cx-30,y+56,"UK",34,wt=700,fill=c[0],an="end"); p.t(cx+30,y+56,"Italy",34,wt=700,fill=c[1])
    rh=(f-y-150)/2
    for j,(lab,ix) in enumerate(rows):
        yy=y+96+j*rh; p.t(cx,yy+22,lab,26,wt=700,an="middle"); bh=rh-80
        for i in (0,1):
            v=SEC[NM[i]][ix]; w=v*S
            x=cx-8-w if i==0 else cx+8; p.r(x,yy+40,w,bh,c[i])
            p.t(x+w-14 if i==0 else x+14,yy+40+bh/2+12,fmt(v),34,wt=700,fill="#FFFFFF",an="end" if i==0 else "start")
    p.t(72,f-20,"Bars on one scale, from zero",20,fill=p.mu); p.save("R")
def S():   # dumbbell 2020 -> 2025
    p,k=kp("Sky paper",1080,864); c=[k["main"],k["second"]]; y=p.head(["Italy gained 5.4 points, the UK 0.6"],"Employment rate of women aged 15 to 64, 2020 to 2025",sz=66,bar="top_thin"); f=p.foot("logo_underline",h=42)
    X=lambda v:200+(v-40)/40*780; b=f-60
    for v in (40,50,60,70,80): p.r(X(v)-.8,y+30,1.6,b-y-30,"#D9DCDF"); p.t(X(v),b+28,f"{v}%",20,fill=p.mu,an="middle")
    for i in (0,1):
        cy=y+30+(b-y-30)*(.3+.42*i); a5,a0=SEC[NM[i]]; p.t(72,cy+12,NM[i],38,wt=700,fill=c[i]); p.r(X(a0),cy-5,X(a5)-X(a0),10,c[i],0,'fill-opacity="0.35"')
        for v,l,dy,fill,an,dx in ((a0,"2020",-30,p.bg,"end",10),(a5,"2025",52,c[i],"start",-10)):
            p.a(f'<circle cx="{X(v):.1f}" cy="{cy}" r="15" fill="{fill}" stroke="{c[i]}" stroke-width="6"/>'); p.t(X(v)+dx,cy+dy,f"{l} {fmt(v)}",23,wt=600,an=an,fill=c[i])
    p.t(1008,y+22,"Axis starts at 40%",18,fill=p.mu,an="end"); p.save("S")
def T():   # six-year lines
    p,k=kp("Lavender note",1080,1080); c=[k["main"],k["second"]]; y=p.head(["Six years of women in work"],"Employment rate of women aged 15 to 64, 2020-2025",sz=76); f=p.foot(style="words")
    x0,x1=150,860; t=y+60; b=f-80; Yv=lambda v:b-(b-t)*v/80; Xv=lambda j:x0+(x1-x0)*j/5
    for v in (0,20,40,60,80): p.r(x0,Yv(v)-.8,x1-x0,1.6,"#E2DCEA"); p.t(x0-14,Yv(v)+7,f"{v}%",20,fill=p.mu,an="end")
    for j,yr in enumerate(YRS): p.t(Xv(j),b+32,str(yr),21,fill=p.mu,an="middle")
    for i in (0,1):
        s=SER[NM[i]]; d="M"+" L".join(f"{Xv(j):.1f},{Yv(v):.1f}" for j,v in enumerate(s)); p.a(f'<path d="{d}" fill="none" stroke="{c[i]}" stroke-width="6"/>')
        for j,v in enumerate(s): p.a(f'<circle cx="{Xv(j):.1f}" cy="{Yv(v):.1f}" r="7" fill="{c[i]}"/>')
        p.t(x1+18,Yv(s[-1])-4,NM[i],26,wt=700,fill=c[i]); p.t(x1+18,Yv(s[-1])+26,fmt(s[-1]),24,wt=500)
        p.t(x0-4,Yv(s[0])-18,fmt(s[0]),20,fill=p.mu)
    p.save("T")
def U():   # grouped columns
    p,k=kp("Butter and ink",1080,864); c=[k["main"],k["second"]]; y=p.head([SH],"Employment rate of women aged 15 to 64, 2020 and 2025",sz=76); f=p.foot("divider",h=42); t=y+60;b=f-76;H=b-t
    for v in (0,40,80): yy=b-H*v/80; p.r(130,yy-.8,878,1.6,"#DADDE0"); p.t(118,yy+7,f"{v}%",21,fill=p.mu,an="end")
    for j,(lab,ix) in enumerate((("2020",1),("2025",0))):
        gx=230+j*400
        for i in (0,1):
            v=SEC[NM[i]][ix]; h=H*v/80; x=gx+i*140; p.r(x,b-h,124,h,c[i]); p.t(x+62,b-h-12,fmt(v),26,wt=700,fill=c[i],an="middle")
        p.t(gx+132,b+34,lab,24,wt=600,an="middle")
    p.r(760,y+6,20,20,c[0]); p.t(788,y+24,"UK",22,wt=700); p.r(860,y+6,20,20,c[1]); p.t(888,y+24,"Italy",22,wt=700)
    p.save("U")
def Vv():  # the gap as hero
    p,k=kp("Red rule",1080,1080); c=[k["main"],k["second"]]; y=p.head(["How far behind is Italy?"],SUB,sz=76,y=78,rule=k["accent"]); f=p.foot("rule_above")
    p.t(540,y+230,"18.5",230,wt=700,fill=c[1],an="middle"); p.t(540,y+290,"percentage points: 72.3% minus 53.8%",30,fill=p.mu,an="middle")
    for i in (0,1):
        yy=y+360+i*110; p.t(72,yy+40,NM[i],34,wt=700); bw=(1008-200)*V[i]/100; p.r(180,yy+8,bw,52,c[i]); p.t(180+bw+14,yy+46,fmt(V[i]),32,wt=700,fill=c[i])
    p.t(72,f-20,"Bars on one scale, full width = 100%",20,fill=p.mu); p.save("V")
def gauge(p,cx,cy,r,w,pct,col,rest):
    a0=math.pi; a=math.pi*(1-pct/100)
    def pt(t,rr): return cx+rr*math.cos(t), cy-rr*math.sin(t)
    x0,y0=pt(a0,r); x1,y1=pt(0,r); p.a(f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="{rest}" stroke-width="{w}"/>')
    xa,ya=pt(a,r); p.a(f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {xa:.1f},{ya:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>')
def W():
    p,k=kp("Marker and navy",1080,864); c=[k["main"],k["second"]]; y=p.head([SH],SUB,sz=78,bar="top_thick"); f=p.foot(style="none"); cy=f-150
    for i,cx in enumerate((292,788)):
        gauge(p,cx,cy,200,64,V[i],c[i],k["rest"]); p.t(cx,cy-20,fmt(V[i]),68,wt=700,fill=c[i],an="middle"); p.t(cx,cy+46,NM[i],34,wt=700,an="middle")
    p.t(72,f-16,"Full half-circle = all women aged 15 to 64",18,fill=p.mu); p.save("W")
def X():
    p,k=kp("Salmon ledger",1080,864); c=[k["main"],k["second"]]; y=p.head([SH],"Employment rate of women aged 15 to 64",sz=76); f=p.foot("rule_above",h=42); rh=(f-y-50)/2
    for i in (0,1):
        yy=y+20+i*rh; sc=min((rh-30)/600,.5); p.map(i,72+225*sc,yy+rh/2-10,sc,c[i],pct=V[i])
        tx=330; p.t(tx,yy+52,NM[i],34,wt=700)
        for j,(lab,v) in enumerate((("2020",SEC[NM[i]][1]),("2025",SEC[NM[i]][0]))):
            by=yy+84+j*58; p.t(tx,by+30,lab,22,wt=500); bw=(1008-tx-110-90)*v/100; p.r(tx+110,by+6,bw,34,c[i],0,'fill-opacity="%s"'%(".55" if j==0 else "1")); p.t(tx+110+bw+10,by+32,fmt(v),24,wt=700)
    p.t(72,f-14,"Bars on one scale. Maps filled to the 2025 national share, not by region",18,fill=p.mu); p.save("X")
def Y():   # year-by-year columns small multiples
    p,k=kp("Open data",1080,1200); c=[k["main"],k["second"]]; y=p.head(["The UK stood still,","Italy climbed every year"],"Employment rate of women aged 15 to 64, 2020-2025",sz=74,bar="left_thick_34"); f=p.foot(style="words")
    ph=(f-y-110)/2
    for i in (0,1):
        t=y+40+i*(ph+30); b=t+ph-40; H=b-t-30; p.t(72,t+24,NM[i],30,wt=700,fill=c[i])
        for j,v in enumerate(SER[NM[i]]):
            x=140+j*140; h=H*v/80; p.r(x,b-h,100,h,c[i]); p.t(x+50,b-h-10,fmt(v),22,wt=600,an="middle"); p.t(x+50,b+28,str(YRS[j]),20,fill=p.mu,an="middle")
    p.t(72,f-20,"Both panels on the same scale, from zero",20,fill=p.mu); p.save("Y")
def Z():
    p,k=kp("Terracotta and pine",1080,810); c=[k["second"],k["third"]]; y=p.head([SH],SUB,sz=76,bar="top_thin"); f=p.foot("divider",h=42); rh=(f-y-60)/2
    for i in (0,1):
        yy=y+30+i*rh; p.t(72,yy+30,NM[i],34,wt=700); bh=rh-70; p.r(72,yy+44,936,bh,k["rest"]); w=936*V[i]/100; p.r(72,yy+44,w,bh,c[i])
        p.t(72+w-16,yy+44+bh/2+12,f"{fmt(V[i])} in work",30,wt=700,fill="#FFFFFF",an="end"); p.t(1008-16,yy+44+bh/2+12,f"{100-V[i]:.1f}% not",26,wt=500,an="end")
    p.save("Z")
def J():
    p,k=kp("Lab clean",1080,1350); c=[k["second"],k["third"]]; y=p.head([T1,T2],SUB,sz=72,bar="top_thick"); f=p.foot("rule_above"); two(p,y+10,f-200,c,p.bf,78,sub=None)
    for i in (0,1):
        x=72+i*498; w=438
        for j,(lab,v) in enumerate((("2020",SEC[NM[i]][1]),("2025",SEC[NM[i]][0]))):
            yy=f-150+j*54; p.t(x,yy+28,f"{NM[i]} {lab}",21,wt=600); bx=x+150; bw=w-150-80; p.r(bx,yy+4,bw,32,k["rest"],0,'fill-opacity="0.55"'); p.r(bx,yy+4,bw*v/100,32,c[i]); p.t(x+w,yy+29,fmt(v),23,wt=700,an="end",fill=c[i])
    p.save("J")
def Kk():
    p,k=kp("Teal and mustard",1080,1350); c=[k["second"],k["main"]]; y=p.head([SH],SUB,sz=80); f=p.foot(style="words"); hh=(f-y-70)/2; sc=min(hh/600,.62)
    for i in (0,1):
        yy=y+14+i*(hh+12); p.map(i,72+225*sc+10,yy+hh/2,sc,c[i]); tx=560
        p.t(tx,yy+hh*.34,NM[i],44,wt=700); p.t(tx,yy+hh*.34+122,fmt(V[i]),128,wt=700,fill=c[i],mx=448); p.t(tx,yy+hh*.34+164,"of women aged 15 to 64 in work",24,fill=p.mu)
        p.t(tx,yy+hh*.34+204,f"{SEC[NM[i]][1]}% in 2020",26,wt=500)
    p.t(72,f-16,"Maps are filled to each national share, not by region. Same size, not to scale",18,fill=p.mu); p.save("K")
def Ll():
    p,k=kp("Research report",1080,1350); c=[k["main"],k["second"]]; y=p.head([T1,T2],SUB,sz=72,bar="left_thin_44"); f=p.foot(style="none"); two(p,y+10,f-210,c,p.bf,78,sub=None)
    for i in (0,1):
        yy=f-180+i*72; p.t(72,yy+36,NM[i],28,wt=700); p.r(170,yy,838,52,k["rest"],0,'fill-opacity="0.6"'); p.r(170,yy,838*V[i]/100,52,c[i]); p.t(170+838*V[i]/100-14,yy+36,fmt(V[i])+" in work",24,wt=700,fill="#FFFFFF",an="end"); p.t(992,yy+36,f"{100-V[i]:.1f}% not",24,wt=500,an="end")
    p.save("L")
def Mm():
    p,k=kp("Civic bright",1080,1350); c=[k["main"],k["second"]]; y=p.head([SH],SUB,sz=80,y=78,rule=k["accent"]); f=p.foot("logo_underline"); s=330; two(p,y+6,f-s-70,c,p.bf,70,sub=None)
    for i,cx in enumerate((306,774)): waffle(p,cx-s/2,f-s-40,s,V[i],c[i],k["rest"])
    p.t(540,f-12,"1 square = 1 in every 100 women aged 15 to 64",19,fill=p.mu,an="middle"); p.save("M")
import traceback
for q in (A,Bc,Cc,D,Ee,Fw,R,S,T,U,Vv,W,X,Y,Z,J,Kk,Ll,Mm):
    try: q()
    except Exception as e: print("FAIL",q.__name__,e); traceback.print_exc()
