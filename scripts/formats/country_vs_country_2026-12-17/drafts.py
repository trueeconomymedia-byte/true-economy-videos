import sys,os,subprocess,json,html,math
SR="/tmp/tev/scripts"; sys.path.insert(0,SR)
import te_footer,te_logo,te_headbar
from PIL import ImageFont
sys.argv=["m","/tmp/work/data.json","/tmp/work/dm"]
os.environ.pop("TE_FOOTER",None)
g={"__file__":SR+"/make_mapvs.py","__name__":"x"}; exec(compile(open(SR+"/make_mapvs.py").read(),"m","exec"),g)
MP=g["maps"];cut=g["cut_from_top"];BXS=g["BXS"];BY=g["BY"]
V=[61.2,31.1]; NM=["UK","Italy"]; SRC="Source: OECD, Education at a Glance 2026"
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
def two(p,y0,y1,cols,numf,labsize=76,note=True,wt=700,sub="of 25 to 34-year-olds"):
    """two maps with numbers below, centred in y0..y1"""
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
CREAM="#FAF7F0";INK="#141414";MU="#5A554B";NAVY,GRN,BLU,ORG,PLUM="#1F2F63","#2E8F6C","#3A6FC4","#DD7F2E","#9C4A8C"
T1="The UK has nearly double Italy’s"; T2="share of young graduates"; SUB="Share of 25 to 34-year-olds with a higher education qualification, 2025"
BT=("Bitter",700)
SH="Young graduates: UK vs Italy"
# ---------- A-F
def A():   # chart first, square
    p=P(1080,1080,CREAM,INK,MU,BT,"Bitter",76); 
    top=p.H-76; p.t(76,top,SRC,18,wt=500,fill=MU)
    p.t(76,top-62,SUB,27,fill="#444",mx=928)
    sz=100
    while tw(SH,sz,"Bitter",700)>928: sz-=1
    p.t(76,top-62-48,SH,sz,wt=700)
    two(p,40,top-62-48-sz*.8-46,[NAVY,GRN],"Bitter",70,sub=None)
    p.a(te_logo.logo(1040,40,50)); p.save("A")
def B0():
    p=P(1080,900,CREAM,INK,MU,BT,"Bitter",60); p.t(60,86,SUB,27,fill="#444",mx=960); f=p.foot("logo_underline"); two(p,120,f-20,[BLU,ORG],"Bitter",76); p.save("Bc")
def C0(bg,n):
    p=P(1080,740,bg,INK,MU,BT,"Bitter",60); p.t(60,78,SUB,26,fill="#444",mx=960); two(p,106,664,[NAVY,GRN] if n=="Cc" else [BLU,"#E8B83A"],"Bitter",72); p.t(60,706,SRC,18,wt=500,fill=MU); p.save(n)
def D():
    p=P(1080,1200,"#FFFFFF",INK,MU,BT,"Bitter",76); y=p.head([SH],SUB,bar="top_thick"); f=p.foot("rule_above")
    p.t(540,f-30,"Nearly twice the share: 61 in every 100 against 31 in every 100",27,wt=700,an="middle",mx=920)
    two(p,y+14,f-72,[PLUM,BLU],"Bitter",84); p.save("D")
def Ee():
    p=P(1080,1350,CREAM,INK,MU,BT,"Bitter",70); y=p.head([T1,T2],SUB,bar="left_thick_44"); f=p.foot(style="words"); two(p,y+16,f-30,[BLU,GRN],"Bitter",92); p.save("E")
def waffle(p,x,y,s,pct,col,rest,gap=.14,rx=0,ink=None):
    c=s/10
    for n in range(100):
        r=9-n//10;q=n%10; X=x+q*c;Y=y+r*c;w=c*(1-gap); part=max(0,min(1,pct-n))
        p.r(X,Y,w,w,rest,rx)
        if part>0: p.r(X,Y,w*part,w,col,rx if part==1 else 0)
def Fw():  # second-choice chart: 100 squares
    p=P(1080,1080,"#FDFBF6",INK,MU,BT,"Bitter",76); y=p.head([T1,T2],SUB,bar="top_thin",sz=80); f=p.foot(style="none")
    s=430; y0=y+46
    for i,(x,c) in enumerate([(76,NAVY),(574,GRN)]):
        waffle(p,x,y0,s,V[i],c,"#D9CFBF"); p.t(x,y0+s+74,f"{V[i]}%",76,wt=700,fill=c); p.t(x+430-6,y0+s+74,NM[i],38,wt=700,an="end")
    p.t(76,f-22,"Each square is 1 in every 100 people aged 25 to 34",22,fill=MU); p.save("F")
# ---------- kits
def kp(name,W,H,M=72):
    k=K[name]; tf=tuple(k["fonts"]["title"]); return P(W,H,k["bg"],k["ink"],k["muted"],tf,k["fonts"]["body"][0],M),k
def R():
    p,k=kp("Lavender note",1080,1080); c=[k["main"],k["third"]]; y=p.head([T1,T2],SUB,sz=78); f=p.foot("divider"); s=440;y0=y+52
    for i,x in enumerate((72,568)):
        waffle(p,x,y0,s,V[i],c[i],k["rest"],rx=6); p.t(x,y0+s+66,f"{V[i]}%",66,wt=700,fill=c[i]); p.t(x+434,y0+s+64,NM[i],34,wt=700,an="end")
    p.t(72,f-20,"1 square = 1 in every 100 people aged 25 to 34",21,fill=p.mu); p.save("R")
def person(p,x,y,h,col):
    r=h*.15; p.a(f'<circle cx="{x:.1f}" cy="{y+r:.1f}" r="{r:.1f}" fill="{col}"/>'); w=h*.42
    p.a(f'<path d="M{x-w/2:.1f},{y+h:.1f} V{y+h*.56:.1f} a{w/2:.1f},{w/2:.1f} 0 0 1 {w:.1f},0 V{y+h:.1f} Z" fill="{col}"/>')
def S():
    p,k=kp("Terracotta and pine",1080,1200); c=[k["third"],k["second"]]; y=p.head(["Out of 100 young adults,","how many are graduates?"],SUB,sz=80,bar="left_thin_44"); f=p.foot(style="words")
    rowh=(f-y-60)/2
    for i in (0,1):
        yy=y+34+i*rowh; N=[61,31][i]
        p.t(72,yy+74,str(N),104,wt=700,fill=c[i]); p.t(72,yy+116,NM[i],36,wt=700); p.t(72,yy+148,"in every 100",22,fill=p.mu)
        ih=(rowh-40)/5
        for n in range(100): person(p,306+(n%20)*36.4,yy+(n//20)*ih,ih*.84,c[i] if n<N else k["rest"])
    p.save("S")
def cap(p,cx,cy,w,col,ink):
    h=w*.22
    p.a(f'<path d="M{cx-w*.27},{cy+h*.45} V{cy+h*1.75} Q{cx},{cy+h*2.6} {cx+w*.27},{cy+h*1.75} V{cy+h*.45} Z" fill="{col}"/><path d="M{cx},{cy-h} L{cx+w/2},{cy} L{cx},{cy+h} L{cx-w/2},{cy} Z" fill="{col}" stroke="{ink}" stroke-width="3"/><path d="M{cx},{cy} L{cx+w*.4},{cy+h*.3} V{cy+h*1.9}" fill="none" stroke="{ink}" stroke-width="3"/><circle cx="{cx+w*.4}" cy="{cy+h*2}" r="{w*.035}" fill="{ink}"/>')
def Tt():
    p,k=kp("Quiet broadsheet",1080,864); c=[k["second"],k["main"]]; y=p.head([SH],SUB,sz=80,bar="top_thin"); f=p.foot("logo_underline",h=42)
    rh=(f-y-76)/2
    for i in (0,1):
        yy=y+46+i*rh; p.t(72,yy+26,NM[i],32,wt=700); p.t(1008,yy+26,f"{V[i]}%",42,wt=600,fill=c[i],an="end")
        for n in range(10):
            cx=118+n*93.8; cy=yy+76; part=max(0,min(1,V[i]/10-n)); cap(p,cx,cy,84,k["rest"],p.bg)
            if part>0:
                p.n+=1; p.a(f'<defs><clipPath id="z{p.n}"><rect x="{cx-44}" y="{cy-40}" width="{88*part}" height="110"/></clipPath></defs><g clip-path="url(#z{p.n})">'); cap(p,cx,cy,84,c[i],p.bg); p.a('</g>')
    p.t(72,f-14,"1 cap = 10 in every 100 people aged 25 to 34; part-filled caps show the remainder",20,fill=p.mu); p.save("T")
def U():
    p,k=kp("Butter and ink",1080,864); c=[k["second"],k["main"]]; y=p.head([T1,T2],SUB,sz=76); f=p.foot(style="none")
    rh=(f-y-70)/2
    for i in (0,1):
        yy=y+34+i*rh; p.t(72,yy+32,NM[i],34,wt=700); p.t(1008,yy+32,"100%",20,fill=p.mu,an="end"); bh=rh-70
        p.r(72,yy+48,936,bh,k["rest"]); w=936*V[i]/100; p.r(72,yy+48,w,bh,c[i]); p.t(72+w-20,yy+48+bh/2+22,f"{V[i]}%",62,wt=700,fill="#FFFFFF",an="end")
    p.t(72,f-20,"Full bar = everyone aged 25 to 34 in the country",21,fill=p.mu); p.save("U")
def ring(p,cx,cy,r,w,pct,col,rest):
    p.a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{rest}" stroke-width="{w}"/>'); a=2*math.pi*pct/100; x,y=cx+r*math.sin(a),cy-r*math.cos(a)
    p.a(f'<path d="M{cx},{cy-r} A{r},{r} 0 {1 if pct>50 else 0} 1 {x:.2f},{y:.2f}" fill="none" stroke="{col}" stroke-width="{w}"/>')
def Vv():
    p,k=kp("Red rule",1080,1080); c=[k["second"],k["third"]]; y=p.head([T1,T2],SUB,sz=76,y=78,rule=k["main"]); f=p.foot("rule_above")
    cy=(y+f)/2+6
    for i,cx in enumerate((296,784)):
        ring(p,cx,cy,172,72,V[i],c[i],k["rest"]); p.t(cx,cy+8,f"{V[i]}%",66,wt=700,fill=c[i],an="middle"); p.t(cx,cy+50,NM[i],34,wt=700,an="middle")
    p.t(540,f-22,"Full ring = everyone aged 25 to 34 in the country",21,fill=p.mu,an="middle"); p.save("V")
G={"UK":(57.5,64.7),"Italy":(24.7,37.8)}
def Ww():
    p,k=kp("Marker and navy",1080,810); c=[k["second"],k["main"]]; y=p.head(["Women lead in both, but the UK is far ahead"],SUB,sz=80,bar="top_thick"); f=p.foot(style="words",h=42)
    X=lambda v:190+v/80*700; b=f-58
    for v in (0,20,40,60,80): p.r(X(v)-.8,y+24,1.6,b-y-24,"#D5CDBD"); p.t(X(v),b+26,f"{v}%",20,fill=p.mu,an="middle")
    for i in (0,1):
        cy=y+24+(b-y-24)*(.33+.40*i); m,w=G[NM[i]]; p.t(72,cy+12,NM[i],36,wt=700); p.r(X(m),cy-6,X(w)-X(m),12,c[i],0,'fill-opacity="0.35"')
        for v,l,an,dx in ((m,"Men","end",-26),(w,"Women","start",26)):
            p.a(f'<circle cx="{X(v)}" cy="{cy}" r="17" fill="{c[i] if l=="Women" else p.bg}" stroke="{c[i]}" stroke-width="6"/>'); p.t(X(v)+dx,cy+9,f"{l} {v}%",26,wt=700,an=an,fill=c[i])
        mx=X(V[i]); p.r(mx-2,cy-34,4,24,p.ink); p.t(mx,cy-44,f"All {V[i]}%",26,wt=700,an="middle")
    p.save("W")
def Xx():
    p,k=kp("Lab clean",1080,864); c=[k["second"],k["third"]]; y=p.head([SH],SUB,sz=80); f=p.foot("logo_underline_bleed",h=42); sc=.64; hh=600*sc; yt=y+14+(f-y-64-hh)/2
    for i in (0,1):
        x0=(36,548)[i]; p.map(i,x0+225*sc,yt+300*sc,sc,c[i]); tx=x0+(392,452)[i]*sc+14
        p.t(tx,yt+hh*.46,f"{V[i]}%",56,wt=600,fill=c[i]); p.t(tx,yt+hh*.46+40,NM[i],32,wt=600); 
    p.t(72,f-14,"Maps are filled to each national share, not by region. Same size, not to scale",18,fill=p.mu); p.save("X")
def Yy():
    p,k=kp("Teal and mustard",1080,1200); c=[k["second"],k["main"]]; y=p.head([T1,T2],SUB,sz=76,bar="left_thick_34"); f=p.foot(style="none"); t=y+40;b=f-76;H=b-t
    for v in (0,25,50,75,100): yy=b-H*v/100; p.r(130,yy-.8,878,1.6,"#D5CDBD"); p.t(118,yy+7,f"{v}%",21,fill=p.mu,an="end")
    for i,x in enumerate((240,630)):
        p.r(x,t,270,H,k["rest"],0,'fill-opacity="0.55"'); h=H*V[i]/100; p.r(x,b-h,270,h,c[i]); p.t(x+135,b-h+76,f"{V[i]}%",70,wt=700,fill="#FFFFFF",an="middle"); p.t(x+135,b+44,NM[i],34,wt=700,an="middle")
        p.t(x+135,t+40,"No higher education",22,fill=p.ink,an="middle"); p.t(x+135,t+68,"qualification",22,fill=p.ink,an="middle")
    p.save("Y")
def Zz():
    p,k=kp("Research report",1080,1080); c=[k["second"],k["main"]]; y=p.head(["How much of a generation","finished higher education?"],SUB,sz=76); f=p.foot("divider"); s=440;y0=y+54
    for i,x in enumerate((72,568)):
        p.r(x,y0,s,s,k["rest"]); q=s*math.sqrt(V[i]/100); p.r(x,y0+s-q,q,q,c[i]); p.t(x+22,y0+s-26,f"{V[i]}%",64,wt=700,fill="#FFFFFF"); p.t(x,y0+s+46,NM[i],34,wt=700)
    p.t(72,f-20,"Large square = everyone aged 25 to 34. Areas are to scale",21,fill=p.mu); p.save("Z")
def mw(p,y,c,k,h=34,x0=72,x1=1008):
    """men and women bars on one scale"""
    w=(x1-x0-60)/2
    for i in (0,1):
        x=x0+i*(w+60); 
        for j,l in enumerate(("Women","Men")):
            v=G[NM[i]][1-j]; yy=y+j*(h+16); p.t(x,yy+h*.72,l,23,wt=500); bx=x+96;bw=w-96-84; p.r(bx,yy,bw,h,k["rest"],0,'fill-opacity="0.55"'); p.r(bx,yy,bw*v/100,h,c[i]); p.t(x+w,yy+h*.75,f"{v}%",25,wt=700,an="end",fill=c[i])
def J():
    p,k=kp("Civic bright",1080,1350); c=[k["second"],k["main"]]; y=p.head([T1,T2],SUB,sz=76,bar="top_thick"); f=p.foot("rule_above"); two(p,y+10,f-190,c,p.bf,78,sub=None); mw(p,f-124,c,k); p.save("J")
def Kk():
    p,k=kp("Stat sheet",1080,1350); c=[k["second"],k["third"]]; y=p.head([SH],SUB,sz=80); f=p.foot(style="words"); hh=(f-y-70)/2; sc=hh/600
    for i in (0,1):
        yy=y+14+i*(hh+12); p.map(i,72+225*sc+20,yy+300*sc,sc,c[i]); tx=560
        p.t(tx,yy+hh*.38,NM[i],44,wt=700); p.t(tx,yy+hh*.38+122,f"{V[i]}%",128,wt=700,fill=c[i],mx=448); p.t(tx,yy+hh*.38+164,"of 25 to 34-year-olds",26,fill=p.mu)
        m,w=G[NM[i]]; p.t(tx,yy+hh*.38+204,f"Women {w}%, men {m}%",26,wt=500)
    p.t(72,f-16,"Maps are filled to each national share, not by region. Same size, not to scale",18,fill=p.mu); p.save("K")
def Ll():
    p,k=kp("Consultant blue",1080,1350); c=[k["second"],k["third"]]; y=p.head([T1,T2],SUB,sz=76,bar="left_thin_34"); f=p.foot("logo_underline"); two(p,y+10,f-210,c,p.bf,78,sub=None)
    for i in (0,1):
        yy=f-180+i*72; p.t(72,yy+36,NM[i],28,wt=700); p.r(170,yy,838,52,k["rest"],0,'fill-opacity="0.6"'); p.r(170,yy,838*V[i]/100,52,c[i]); p.t(190,yy+36,f"{V[i]}% graduates",26,wt=700,fill="#FFFFFF"); p.t(992,yy+36,f"{100-V[i]:.1f}% not",26,wt=500,an="end")
    p.save("L")
def Mm():
    p,k=kp("Salmon ledger",1080,1350); c=[k["second"],k["third"]]; y=p.head([SH],SUB,sz=80); f=p.foot(style="none"); 
    s=330; two(p,y+6,f-s-70,c,p.bf,70,sub=None)
    for i,cx in enumerate((306,774)): waffle(p,cx-s/2,f-s-40,s,V[i],c[i],k["rest"])
    p.t(540,f-16,"1 square = 1 in every 100 people aged 25 to 34",20,fill=p.mu,an="middle"); p.save("M")
B0();C0(CREAM,"Cc");C0("#FFFFFF","Fc")
for q in (A,D,Ee,Fw,R,S,Tt,U,Vv,Ww,Xx,Yy,Zz,J,Kk,Ll,Mm): q()
