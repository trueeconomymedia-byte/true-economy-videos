#!/usr/bin/env python3
"""Who gets what, still picture (look of the user's 8 Dec 2026 v9 pick). Who pays US federal income tax, IRS SOI tax year 2023.
flow(W,H,...) returns an SVG string. Left = share of households, right = share of stocks, both on ONE scale (100 units = chart height)."""
import sys; sys.path.insert(0,'/tmp/tev/scripts')
from te_footer import footer
from te_logo import logo
G=[("Top 1%",1,38),("Upper 9%",9,32),("Middle 15%",15,16),("Bottom 75%",75,14)]
SRC="Source: IRS Statistics of Income, tax year 2023 · federal income tax, returns excl. dependents · rounded"
def esc(t): return t.replace("&","&amp;")
def tx(x,y,t,s,f,c,w=500,a="start",it=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}"{" font-style=\"italic\"" if it else ""}>{esc(t)}</text>'
def mix(c,k,bg="#FFFFFF"):
    if c in("#9F130E","#D94437"): return "#EFA9A3"                          # palette light red, never an in-between rose
    h=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
    return "#"+"".join(f"{round(a*k+b*(1-k)):02X}" for a,b in zip(h(c),h(bg)))
def ribbons(x0,x1,y0,h,cols,bg,tint=.5,node=22,gap=6,order=G):
    """gaps are added equally to both sides so node heights stay true to one scale"""
    u=(h-gap*(len(order)-1))/100; o=[];yl=yr=y0;pos=[]
    for (n,a,b),c in zip(order,cols):
        la,lb=a*u,b*u;xa,xb=x0+node,x1-node;m=(xa+xb)/2
        o.append(f'<path d="M{xa},{yl:.1f}C{m},{yl:.1f} {m},{yr:.1f} {xb},{yr:.1f}V{yr+lb:.1f}C{m},{yr+lb:.1f} {m},{yl+la:.1f} {xa},{yl+la:.1f}Z" fill="{mix(c,tint,bg)}"/>')
        o.append(f'<rect x="{x0}" y="{yl:.1f}" width="{node}" height="{la:.1f}" fill="{c}"/><rect x="{x1-node}" y="{yr:.1f}" width="{node}" height="{lb:.1f}" fill="{c}"/>')
        pos.append((yl+la/2,yr+lb/2)); yl+=la+gap; yr+=lb+gap
    return "".join(o),pos
def svg(W,H,bg,body): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'
def main_picture(W=1080,H=1350,B=70,bg="#FFFFFF",cols=("#E8B83A","#2E8F6C","#3A6FC4","#D94437"),tcols=("#B48A0E","#0B6348","#17458F","#9F130E"),
                 title=("The top 1% pay more income tax","than the bottom 90% combined"),sub="Share of US federal income tax paid, by income group, 2023",font="PT Serif",body="Inter",foot="logo_underline_bleed",ts=56,bar=None):
    import te_headbar as hb
    sp=hb.spec(bar) if bar else None; X=B+(sp["t"]+sp["gap"] if sp else 0)
    o=[tx(X,B+ts*.76+i*ts*1.1,t,ts,font,"#111111",700) for i,t in enumerate(title)]
    y=B+ts*.76+(len(title)-1)*ts*1.1+46; o.append(tx(X,y,sub,25,body,"#5A554B",500))
    if bar: o.append(hb.svg(bar,B,B+2,B+ts*.76+ts*1.1+ts*.2))
    f,top=footer(foot,B,W-B,H-B,SRC,font=body,size=15,bleed_right=W); 
    hy=y+56; o.append(tx(B+150,hy,"100% of tax returns",20,body,"#5A554B",600)); o.append(tx(W-B-167,hy,"100% of income tax",20,body,"#5A554B",600,"end"))
    y0=hy+18; h=top-66-y0
    r,p=ribbons(B+150,W-B-162,y0,h,cols,bg); o.append(r)
    for (n,a,b),(l,q),c in zip(G,p,tcols):
        o.append(tx(B+137,l+8 if a>1 else l+8,n,22,body,c,700,"end")); o.append(tx(W-B-148,q+14,f"{b}%",40,body,c,700))
    return svg(W,H,bg,"".join(o)+f)
if __name__=="__main__": open(sys.argv[1],"w").write(main_picture(bar=sys.argv[2] if len(sys.argv)>2 else None))
