"""A-F looks, R-Z experiments and J-M remixes for the 19 Dec 2026 Flags to scale coffee post. python3 draft.py [letters]
Reuses the text/title/footer helpers of the 18 Dec rankflags draft builder."""
import sys, os, json, subprocess, math
sys.path.insert(0, "/tmp/tev/scripts"); sys.path.insert(0, "/tmp/tev/scripts/formats/rankflags_2026-12-18")
import draft as D0, te_logo, te_palette as P
from te_flags import flag
OUT = "/tmp/w"; mix, hx = D0.mix, D0.hx
T = 191.577
#      code name value arabica robusta lastyear
R = [("br","Brazil",72.5,49.2,23.3,63.0),("vn","Vietnam",33.2,1.2,32.0,31.7),("co","Colombia",13.4,13.4,0,12.65),("et","Ethiopia",12.1,12.1,0,11.56),("id","Indonesia",11.35,1.35,10.0,12.37),
     ("ug","Uganda",7.16,1.135,6.025,7.095),("in","India",6.17,1.42,4.75,6.62),("hn","Honduras",6.03,6.03,0,5.8),("pe","Peru",4.78,4.78,0,4.764),("mx","Mexico",4.135,3.575,.56,4.08)]
R = [dict(c=a,n=b,v=v,a=x,r=y,p=p,rk=i+1) for i,(a,b,v,x,y,p) in enumerate(R)]
for r in R: assert abs(r["a"]+r["r"]-r["v"]) < 1e-6
REST = T - sum(r["v"] for r in R)
L1 = lambda v: "11.4" if abs(v-11.35)<1e-9 else f"{v:.1f}"
pct = lambda v: f"{v/T*100:.0f}%"
SRC = "Source: USDA, Coffee: World Markets and Trade, December 2026 · 2026/27 forecast"
TL = "Who grows the world’s coffee?"; SS = "Top 10 growers, million 60 kg bags, 2026/27 forecast. Flag area = crop size."
S2 = "Million 60 kg bags and share of the world crop, 2026/27 forecast"
LEFTF = {"cn","us"}
_w0=D0.C.w; D0.C.w=lambda s,t,z,wt=500: _w0(s,t,z,wt)*(1 if s.bf=="Inter" else 1.09)   # variable body fonts measure narrower than they draw when bold
def lum(c): return sum(hx(c))/3
def ramp(c,t):
    """shade along the palette family of c, from c to the family's light"""
    f=D0.FAM.get(c.upper()) or D0.FAM.get(c); st=list(f)[::-1]; st=st[[x.upper() for x in st].index(c.upper()):]; u=t*(len(st)-1); i=min(int(u),len(st)-2); return mix(st[i],st[i+1],u-i)
def tc(c, ink): return "#FFFFFF" if lum(c) < 140 else ink
def squar(ar, x, y, w, h, out):
    if not ar: return
    side=min(w,h); worst=lambda row:max(max(side*side*a/sum(row)**2,sum(row)**2/(side*side*a)) for a in row); row=[ar[0]]; i=1
    while i<len(ar) and worst(row+[ar[i]])<=worst(row): row.append(ar[i]); i+=1
    s=sum(row)
    if w>=h:
        cw=s/h; yy=y
        for a in row: out.append((x,yy,cw,a/cw)); yy+=a/cw
        squar(ar[i:],x+cw,y,w-cw,h,out)
    else:
        rh=s/w; xx=x
        for a in row: out.append((xx,y,a/rh,rh)); xx+=a/rh
        squar(ar[i:],x,y+rh,w,h-rh,out)
def tiles(vals, x, y, w, h):
    best=None
    for q in [i/100 for i in range(55,146,3)]:
        t=[]; squar([v/sum(vals)*w*h*q for v in vals],0,0,w*q,h,t); t=[(a/q,b,c/q,d) for a,b,c,d in t]
        cr=[max(c/d/(4/3),(4/3)/(c/d)) for a,b,c,d in t]; sc=max(cr)+sum(cr)/len(cr)
        if best is None or sc<best[0]: best=(sc,t)
    return [(x+a,y+b,c,d) for a,b,c,d in best[1]]
def chip(s, x, y, w, h, r, big):
    """white name + value label inside the flag, bottom left"""
    if h<215:
        t=f'{r["n"]} {L1(r["v"])}m'+(" · "+pct(r["v"]) if s.q.get("share") else ""); z=min(big,17,(w-28)/s.w(t,1,700)); s.r(x+6,y+h-z*1.7-6,s.w(t,z,700)+16,z*1.7,"#FFFFFF",3); s.t(x+14,y+h-6-z*.55,t,z,"#111111",700); return
    z=big; a=r["n"]; b=L1(r["v"])+"m"
    if s.q.get("share"): b+=" · "+pct(r["v"])
    while z>11 and max(s.w(a,z,700),s.w(b,z,500))+18>w-12: z-=.5
    ww=max(s.w(a,z,700),s.w(b,z,500))+18; hh=z*2.5+8
    s.r(x+6,y+h-hh-6,ww,hh,"#FFFFFF",3); s.t(x+15,y+h-hh-6+z*1.15,a,z,"#111111",700); s.t(x+15,y+h-hh-6+z*2.35,b,z,"#111111",500)
def treemap(s, x, y, w, h, rest=False, num=False, chips=True):
    vals=[r["v"] for r in R]+([REST] if rest else []); g=1.5
    for r,(a,b,c,d) in zip(R+[None],tiles(vals,x,y,w,h)):
        if r is None:
            s.r(a+g,b+g,c-2*g,d-2*g,"#D9CFBF"); z=min(20,(c-20)/s.w("All others",1,700)); s.t(a+12,b+d-14-z*1.2,"All others",z,"#111111",700); s.t(a+12,b+d-14,f"{REST:.1f}m",z,"#111111"); continue
        s.o.append(flag(r["c"],a+g,b+g,c-2*g,d-2*g,"m","xMidYMid",0))
        if num: s.ci(a+24,b+24,15,"#111111","#FFFFFF"); s.t(a+24,b+30,str(r["rk"]),17,"#FFFFFF",700,"middle")
        if chips: chip(s,a+g,b+g,c-2*g,d-2*g,r,min(30,max(16,math.sqrt(c*d)*.075)))
def keylist(s, x0, y0, x1, y1, share=True, nums=True):
    rh=(y1-y0)/len(R); z=min(24,rh*.5)
    for i,r in enumerate(R):
        cy=y0+(i+.5)*rh
        if nums: s.t(x0+z*.9,cy+z*.36,str(r["rk"]),z*.9,s.mu,700,"middle")
        s.t(x0+z*2,cy+z*.36,r["n"],z,wt=600); s.t(x1-(z*2.6 if share else 0),cy+z*.36,L1(r["v"]),z,wt=700,a="end")
        if share: s.t(x1,cy+z*.36,pct(r["v"]),z*.85,s.mu,500,"end")
        if i: s.l(x0,cy-rh/2,x1,cy-rh/2,s.q["grid"],1)
def f_flagmap(s,y0,y1): treemap(s,s.L,y0,s.Rr-s.L,y1-y0,rest=s.q.get("rest",False))
def f_split(s,y0,y1):
    m=s.Rr-285; treemap(s,s.L,y0,m-s.L-26,y1-y0,chips=False,num=True); keylist(s,m,y0,s.Rr,y1)
def f_tiles(s,y0,y1):
    a=s.q["hi"]; b=s.q["lo"]; g=3
    for r,(x,y,w,h) in zip(R+[None],tiles([r["v"] for r in R]+[REST],s.L,y0,s.Rr-s.L,y1-y0)):
        if r is None: c="#D9CFBF"; n,v="All others",REST; code=None
        else:
            c=a if r["rk"]==1 else ramp(b,(r["rk"]-2)/8); n,v,code=r["n"],r["v"],r["c"]
        s.r(x+g,y+g,w-2*g,h-2*g,c,s.q.get("radius",0)); k=tc(c,s.ink); z=min(44,math.sqrt(w*h)*.115,(w-34)/s.w(n,1,700))
        s.t(x+16,y+g+z*1.15,n,z,k,700); s.t(x+16,y+g+z*2.35,f"{L1(v)}m",z,k,500)
        s.t(x+16,y+g+z*3.45,pct(v),z*.8,k,500)
        if code and h>z*3.6+60: fw=min(84,w*.3); s.fl(code,x+16,y+h-g-14-fw*.75,fw)
def f_beans(s,y0,y1):
    """one bean = 1 million bags, part beans cut at the exact decimal"""
    per=25; X=s.L+196; bw=(s.Rr-X-96)/per; rows=[math.ceil(r["v"]/per) for r in R]; n=sum(rows); gap=10; bh=(y1-y0-34-gap*len(R))/n; s.t(s.L,y0+16,"One bean = 1 million bags",18,s.mu,600); y=y0+34; bi=0
    for r,k in zip(R,rows):
        c=s.hi if r["rk"]==1 else s.q["lo"]; h=k*bh; cy=y+h/2; s.fl(r["c"],s.L,cy-15,40,30); s.t(s.L+52,cy+7,r["n"],20,wt=600)
        for j in range(math.ceil(r["v"]-1e-9)):
            f=min(1,r["v"]-j); cx=X+(j%per+.5)*bw; yy=y+(j//per+.5)*bh; rx,ry=bw*.36,min(bh*.43,bw*.5); bi+=1
            s.o.append(f'<clipPath id="b{bi}"><rect x="{cx-rx:.2f}" y="{yy-ry:.2f}" width="{2*rx*f:.2f}" height="{2*ry:.2f}"/></clipPath><g clip-path="url(#b{bi})"><ellipse cx="{cx:.2f}" cy="{yy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{c}"/><path d="M{cx:.2f} {yy-ry:.2f}C{cx+rx*.6:.2f} {yy-ry*.3:.2f} {cx-rx*.6:.2f} {yy+ry*.3:.2f} {cx:.2f} {yy+ry:.2f}" stroke="{s.bg}" stroke-width="1.8" fill="none"/></g>')
        s.t(s.Rr,cy+8,L1(r["v"])+"m",22,wt=700,a="end"); y+=h+gap
def f_circles(s,y0,y1):
    """area-true circles, packed greedily round the biggest one, flags as fill"""
    W=s.Rr-s.L; H=y1-y0; best=None
    import random
    def pack(k,seed):
        rnd=random.Random(seed); P0=[]; rs=[k*math.sqrt(r["v"]) for r in R]; P0.append((rs[0]+rnd.random()*(W*.2),rs[0]+rnd.random()*max(0,H-2*rs[0])*1.0,rs[0]))
        for q in rs[1:]:
            lab=30; c=[]
            for _ in range(900):
                x=rnd.uniform(q,W-q); y=rnd.uniform(q,H-q-lab)
                if all(math.hypot(x-a,y-b)>=q+z+32 and not(abs(x-a)<z+q and 0<(y-b) and math.hypot(x-a,y-b-34)<q+z*0+z-2) for a,b,z in P0) : c.append((sum(math.hypot(x-a,y-b) for a,b,z in P0),x,y))
            if not c: return None
            _,x,y=min(c); P0.append((x,y,q))
        return P0
    k=math.sqrt(W*H*.5/math.pi/sum(r["v"] for r in R)); pk=None
    while pk is None:
        for sd in range(14):
            pk=pack(k,sd)
            if pk: break
        k*=.96
    mx0=min(a-z for a,b,z in pk); mx1=max(a+z for a,b,z in pk); my0=min(b-z for a,b,z in pk); my1=max(b+z for a,b,z in pk)+26; dx=s.L+(W-mx1-mx0)/2; dy=y0+(H-my1-my0)/2
    for i,(r,(a,b,q)) in enumerate(zip(R,pk)):
        x,y=a+dx,b+dy; s.o.append(f'<clipPath id="c{i}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}"/></clipPath><g clip-path="url(#c{i})">'+flag(r["c"],x-q*1.34,y-q,q*2.68,q*2,"z","xMidYMid",0)+f'</g><circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="none" stroke="{s.ink}" stroke-width="1.5"/>')
        z=19 if q<90 else 26; t=f'{r["n"]} {L1(r["v"])}m'; w=s.w(t,z,700)+16; s.r(x-w/2,y+q-z*.9,w,z*1.5,s.bg,4); s.t(x,y+q+z*.2,t,z,wt=700,a="middle")
def f_cup(s,y0,y1):
    """straight-sided mug: height of each layer = share of the world crop"""
    cw=s.q.get("cw",430); x=s.L+20; top=y0+14; bot=y1-30; H=bot-top; y=bot; ly=1e9
    s.o.append(f'<path d="M{x+cw-6} {top+H*.2:.1f}h46a74 74 0 0 1 74 74v{H*.3:.1f}a74 74 0 0 1 -74 74h-46" fill="none" stroke="{s.ink}" stroke-width="20"/>')
    a=[r for r in R]+[dict(c=None,n="All others",v=REST,rk=11)]; lab=[]
    for r in a:
        h=H*r["v"]/T; y-=h; c="#D9CFBF" if r["rk"]==11 else (s.hi if r["rk"]==1 else ramp(s.q["lo"],(r["rk"]-2)/8)); s.r(x,y,cw,h,c); s.l(x,y,x+cw,y,s.bg,2); lab.append([r,y+h/2,c])
        if h>26: s.t(x+cw/2,y+h/2+min(34,h*.4)*.36,pct(r["v"]),min(64 if r["rk"]==1 else 40,h*.62),tc(c,s.ink),700,"middle")
    s.o.append(f'<path d="M{x} {top-12:.1f}V{bot}H{x+cw}V{top-12:.1f}" fill="none" stroke="{s.ink}" stroke-width="12" stroke-linejoin="round"/>')
    LX=x+cw+190; pitch=48; pos=[l[1] for l in lab]
    for i in range(1,len(pos)): pos[i]=min(pos[i],pos[i-1]-pitch)
    if pos[-1]<y0+16:
        pos[-1]=y0+16
        for i in range(len(pos)-2,-1,-1): pos[i]=max(pos[i],pos[i+1]+pitch)
    for (r,cy,c),p in zip(lab,pos):
        s.o.append(f'<path d="M{x+cw+8} {cy:.1f}H{x+cw+16}" stroke="{s.mu}" stroke-width="1.5"/>')
        if r["c"]: s.fl(r["c"],LX,p-15,40,30)
        else: s.r(LX,p-15,40,30,c,3)
        s.t(LX+52,p+7,r["n"],21,wt=600); s.t(s.Rr,p+7,L1(r["v"])+"m",22,wt=700,a="end")
def f_cols(s,y0,y1):
    n=10; cw=(s.Rr-s.L)/n; fh=cw*.72*.75; base=y1-fh-40; top=y0+34
    for i,r in enumerate(R):
        x=s.L+i*cw; h=(base-top)*r["v"]/R[0]["v"]; s.r(x+cw*.14,base-h,cw*.72,h,s.hi if i==0 else s.q["lo"],0); s.t(x+cw/2,base-h-10,L1(r["v"]),23,wt=700,a="middle"); s.fl(r["c"],x+cw*.14,base+9,cw*.72); s.t(x+cw/2,y1-4,r["n"],min(19,(cw-5)/s.w(r["n"],1,600)),wt=600,a="middle")
    s.l(s.L,base,s.Rr,base,s.ink,2.5)
def hb(s,x0,y0,x1,y1,mode="bar",sh=True):
    rh=(y1-y0)/10; fs=min(25,rh*.4); fw=min(58,rh*.8); X=x0+fw+14+max(s.w(r["n"],fs,600) for r in R)+18; XM=x1-s.w("72.5m  38%",fs,700)-12
    for i,r in enumerate(R):
        cy=y0+(i+.5)*rh; s.fl(r["c"],x0,cy-fw*.375,fw); s.t(x0+fw+14,cy+fs*.36,r["n"],fs,wt=600); w=(XM-X)*r["v"]/R[0]["v"]; c=s.hi if i==0 else s.q["lo"]
        if mode=="lolli": s.l(X,cy,X+w,cy,c,5); s.ci(X+w,cy,rh*.2,c); w+=rh*.2
        elif mode=="split":
            wa=(XM-X)*r["a"]/R[0]["v"]; s.r(X,cy-rh*.3,wa,rh*.6,s.hi); s.r(X+wa,cy-rh*.3,w-wa,rh*.6,s.q["lo"])
        else: s.r(X,cy-rh*.33,w,rh*.66,c,min(s.q.get("radius",0),6))
        t=L1(r["v"])+"m"; s.t(X+w+11,cy+fs*.36,t,fs,wt=700)
        if sh: s.t(X+w+11+s.w(t,fs,700)+9,cy+fs*.36,pct(r["v"]),fs*.85,s.mu,500)
def f_bars(s,y0,y1): hb(s,s.L,y0,s.Rr,y1)
def f_lolli(s,y0,y1): hb(s,s.L,y0,s.Rr,y1,"lolli")
def f_types(s,y0,y1):
    s.r(s.L,y0+2,22,22,s.hi); s.t(s.L+32,y0+20,"Arabica",21,wt=600); s.r(s.L+150,y0+2,22,22,s.q["lo"]); s.t(s.L+182,y0+20,"Robusta",21,wt=600); hb(s,s.L,y0+42,s.Rr,y1,"split",False)
def f_next4(s,y0,y1):
    k=(y1-y0-100)/R[0]["v"]; cw=(s.Rr-s.L-60)/2; base=y1-44; xs=[s.L,s.L+cw+60]; y=base-k*72.5
    s.o.append(flag("br",xs[0],y,cw,k*72.5,"n","xMidYMid",0)); s.t(xs[0],y-14,"72.5m",44,wt=700); s.t(xs[0]+cw/2,y1-4,"Brazil",28,wt=700,a="middle"); y=base
    for r in R[1:5]:
        h=k*r["v"]; y-=h; s.o.append(flag(r["c"],xs[1],y+1.5,cw,h-3,"n","xMidYMid",0).replace("xMidYMid slice","none") if r["c"]!="vn" else flag(r["c"],xs[1],y+1.5,cw,h-3,"n","xMidYMid",0)); t=f'{r["n"]} {L1(r["v"])}m'; z=23; s.r(xs[1]+10,y+h/2-20,s.w(t,z,700)+20,40,"#FFFFFF",4); s.t(xs[1]+20,y+h/2+8,t,z,"#111111",700)
    tot=sum(r["v"] for r in R[1:5]); s.t(xs[1],y-14,f"{tot+1e-6:.1f}m",44,wt=700); s.t(xs[1]+cw/2,y1-4,"The next four together",28,wt=700,a="middle"); s.l(s.L,base,s.Rr,base,s.ink,2.5)
def f_donut(s,y0,y1):
    cx=(s.L+s.Rr)/2; cy=(y0+y1)/2; ro=min((y1-y0)/2-46,(s.Rr-s.L)/2-165); ri=ro*.56; a=-math.pi/2
    for r in R+[dict(c=None,n="All others",v=REST,rk=11)]:
        b=a+2*math.pi*r["v"]/T; c="#D9CFBF" if r["rk"]==11 else (s.hi if r["rk"]==1 else ramp(s.q["lo"],(r["rk"]-2)/8)); p=lambda q,t:f"{cx+q*math.cos(t):.2f} {cy+q*math.sin(t):.2f}"
        s.o.append(f'<path d="M{p(ro,a)}A{ro} {ro} 0 {int(b-a>math.pi)} 1 {p(ro,b)}L{p(ri,b)}A{ri} {ri} 0 {int(b-a>math.pi)} 0 {p(ri,a)}Z" fill="{c}" stroke="{s.bg}" stroke-width="3"/>'); m=(a+b)/2; ex=math.cos(m); lx=cx+(ro+16)*ex; ly=cy+(ro+16)*math.sin(m); an="start" if ex>.12 else "end" if ex<-.12 else "middle"; dy=-12 if math.sin(m)<-.9 else 0
        if ex<-.12: ly=min(ly,s.q.get("_ly",1e9)-50); s.q["_ly"]=ly
        s.t(lx,ly+dy+1,r["n"],20,wt=700,a=an); s.t(lx,ly+dy+23,f'{L1(r["v"])}m · {pct(r["v"])}',18,s.mu,500,an); a=b
    s.t(cx,cy+4,"191.6m",ri*.42,wt=700,a="middle"); s.t(cx,cy+38,"bags worldwide",22,s.mu,500,"middle")
def f_stairs(s,y0,y1):
    n=11; cw=(s.Rr-s.L)/n; base=y1-76; H=base-y0-30; k=H/T; cum=0
    for p in (0,50,100): yy=base-H*p/100; s.l(s.L,yy,s.Rr,yy,s.q["grid"],1.3); s.t(s.L,yy-7,f"{p}%" if p else "",16,s.mu,500)
    for i,r in enumerate(R+[dict(c=None,n="All others",v=REST,rk=11)]):
        x=s.L+i*cw; h=k*r["v"]; y=base-k*cum-h; c="#A3978A" if i==10 else (s.hi if i==0 else s.q["lo"]); s.r(x+4,y,cw-8,h,c); s.t(x+cw/2,y-9,pct(r["v"]),20,wt=700,a="middle"); cum+=r["v"]
        if i<10: s.l(x+cw-4,y,x+cw+4,y,s.mu,1.5); s.fl(r["c"],x+cw*.18,base+10,cw*.64)
        s.t(x+cw/2,y1-4,r["n"],min(17,(cw-4)/s.w(r["n"],1,600)),wt=600,a="middle")
    s.l(s.L,base,s.Rr,base,s.ink,2)
def f_table(s,y0,y1):
    rh=(y1-y0-56)/10; yt=y0+56; cx=[s.Rr-452,s.Rr-292,s.Rr-150,s.Rr]; hd=["2025/26","2026/27","Change","World share"]
    for c,h in zip(cx,hd): s.t(c,y0+30,h,20,s.mu,600,"end")
    s.l(s.L,yt-8,s.Rr,yt-8,s.ink,2.5)
    for i,r in enumerate(R):
        cy=yt+(i+.5)*rh; s.fl(r["c"],s.L,cy-24,64,48); s.t(s.L+82,cy+10,r["n"],28,wt=700); ch=(r["v"]/r["p"]-1)*100; col="#2E8F6C" if ch>=.5 else "#D94437" if ch<=-.5 else s.mu
        s.t(cx[0],cy+10,f'{r["p"]+1e-9:.1f}',26,s.mu,500,"end"); s.t(cx[1],cy+10,L1(r["v"]),30,wt=700,a="end"); s.t(cx[2],cy+10,("0%" if abs(ch)<.5 else ("+" if ch>0 else "−")+f"{abs(ch):.0f}%"),26,col,700,"end"); s.t(cx[3],cy+10,pct(r["v"]),26,wt=500,a="end"); s.l(s.L,cy+rh/2,s.Rr,cy+rh/2,s.q["grid"],1.2)
def f_hundred(s,y0,y1):
    """100 cups by largest remainder, flag on each"""
    vs=[r["v"]/T*100 for r in R]+[REST/T*100]; n=[int(v) for v in vs]; o=sorted(range(11),key=lambda i:n[i]-vs[i])
    for i in o[:100-sum(n)]: n[i]+=1
    s.n=n; seq=[i for i,k in enumerate(n) for _ in range(k)]; kw=290; g=7; W=s.Rr-s.L-kw; c=min((W+g)/10-g,((y1-y0+g)/10-g)/1); ch=(y1-y0+g)/10-g; ch=min(ch,c*1.25)
    Y=y0+(y1-y0-(ch*10+g*9))/2
    for j,i in enumerate(seq):
        x=s.L+(j%10)*(c+g); y=Y+(j//10)*(ch+g)
        if i<10: s.o.append(flag(R[i]["c"],x,y,c,ch,"h%d"%j,"xMidYMid",4))
        else: s.r(x,y,c,ch,"#D9CFBF",4)
    X=s.L+10*(c+g)+24; rh=(ch*10+g*9)/11
    for i in range(11):
        cy=Y+(i+.5)*rh; nm=R[i]["n"] if i<10 else "All others"; s.t(X+38,cy+10,str(n[i]),30,wt=700,a="end"); s.t(X+52,cy+9,nm,23,wt=600)
F={n[2:]:f for n,f in globals().items() if n.startswith("f_")}; D0.F.clear(); D0.F.update(F); D0.SRC=SRC; D0.KITS[:]=[json.loads(l) for l in open(os.path.dirname(os.path.abspath(__file__))+"/kits.json") if l[0]=="{"]
def K(i,form,W,H,B,**kw): return D0.K(i,form,W,H,B,**{**dict(title=[TL],sub=S2),**kw})
def A(form,W,H,B,tf,bf="Inter",**kw): return D0.A(form,W,H,B,tf,bf,**{**dict(title=[TL],sub=SS),**kw})
T4=["Brazil grows more coffee","than the next four combined"]
SP={
 "A":A("flagmap",1080,1080,66,["DM Serif Display",400],cf=150,bg="#FFFFFF",share=True),
 "B":A("bars",1080,1200,64,["Gloock",400],"DM Sans",lo="#A65A0A",hi="#2E8F6C",logo="text",centre=True,bar="top_thin",bg="#FFFFFF",sub=S2),
 "C":A("flagmap",1080,800,40,["PT Serif",700],"Libre Franklin",title=[],sub=SS,logo="none",z=2,share=True),
 "D":A("split",1080,810,48,["PT Serif",700],"Libre Franklin",title=[],sub=SS,footer="divider",z=2),
 "E":A("split",1080,864,56,["Libre Caslon Text",700],"DM Sans",logo="none",bar="top_thick",ts=62),
 "F":A("flagmap",1080,1350,64,["Liberation Serif",700],"Libre Franklin",title=["Two countries grow over half","of the world’s coffee"],bar="left_thick_44",footer="rule_above",rest=True,share=True,sub="All coffee grown, million 60 kg bags, 2026/27 forecast. Area = crop size."),
 "R":K(0,"beans",1080,1350,60,sub="Million 60 kg bags, 2026/27 forecast",footer="rule_above"),
 "S":K(1,"circles",1080,1080,54,logo="text",sub="Circle area = size of the crop, million 60 kg bags, 2026/27 forecast",bar="top_thin"),
 "T":K(2,"cup",1080,1200,58,title=["What’s in the world’s coffee cup?"],logo="none"),
 "U":K(3,"cols",1080,864,54,footer="divider",ts=66,sub="Million 60 kg bags, 2026/27 forecast"),
 "V":K(4,"next4",1080,1080,60,title=T4,bar="left_thin_34",ts=58,logo="text",sub="Million 60 kg bags, 2026/27 forecast"),
 "W":K(5,"types",1080,1080,60,title=["Arabica or robusta: who grows which?"],logo="none",sub="Million 60 kg bags, top 10 coffee growers, 2026/27 forecast",bar="top_thick"),
 "X":K(6,"stairs",1080,810,50,footer="logo_underline",ts=62,title=["How ten countries grow 89% of our coffee"],sub="Share of the world crop, adding up from left to right, 2026/27 forecast"),
 "Y":K(7,"donut",1080,1080,56,logo="text"),
 "Z":K(8,"tiles",1080,1200,60,logo="none",cf=150),
 "J":K(9,"table",1080,1350,62,title=["Whose coffee crop is growing?"],sub="Top 10 growers, million 60 kg bags, 2026/27 is a forecast",footer="rule_above",bar="top_thick"),
 "K":K(10,"flagmap",1080,1350,60,rest=True,share=True,sub="Area = share of all the coffee grown, 2026/27 forecast",logo="text"),
 "L":K(11,"hundred",1080,1350,60,title=["If the world grew 100 bags of coffee"],sub="Where they would come from, 2026/27 forecast, rounded to whole bags",logo="none",bar="top_thin"),
 "M":K(12,"lolli",1080,1350,62,title=["38% of the world’s coffee","comes from Brazil"],footer="logo_underline_bleed",bar="left_thin_44",ts=60),
}
if __name__=="__main__":
    for l in (sys.argv[1:] or SP): D0.build(l,SP[l])
