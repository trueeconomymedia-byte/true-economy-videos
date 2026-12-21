import json
def sim(r,floor=5,pay=None,B=1000.):
    b=B;n=0;I=0;first=None;half=None;rows=[]
    while b>0.005 and n<2000:
        i=round(b*r,2); p=max(floor,round(i+0.01*b,2)) if pay is None else pay
        p=min(p,round(b+i,2)); 
        if n==0:first=(i,p)
        b=round(b+i-p,2);I+=i;n+=1;rows.append((n,i,p,b))
    return n,round(I,2),first,rows
if __name__=='__main__':
    for apr in(.29,.39,.49):
        m=(1+apr)**(1/12)-1;x=sim(m);print('clearscore check',apr,x[0]/12,x[1],[ (f,sim(m,f)[0]/12,sim(m,f)[1]) for f in(10,25)])
    for lab,m in(('nominal/12',.2148/12),('eff',1.2148**(1/12)-1)):
        a=sim(m);print(lab,a[:3],a[0]/12, 'yr1 end',a[3][11],'yr5',a[3][59],'yr10',a[3][119]);
        for p in(a[2][1],28,30,50): z=sim(m,pay=p);print('  fixed',p,z[0],z[0]/12,z[1])
        print('floor25',sim(m,25)[:2])
