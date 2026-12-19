import openpyxl,shutil,json
w=openpyxl.load_workbook('/tmp/w/v.xlsx',read_only=True,data_only=True)
def ser(n):
    d={}
    for r in w[n].iter_rows(values_only=True):
        if isinstance(r[0],int) and isinstance(r[1],(int,float)): d[r[0]]=int(r[1])
    return d
B,D=ser('2'),ser('3')
shutil.copy('/tmp/w/02-statistical-tables-of-vital-events-25-all-chapters.xlsx','x.xlsx'); s=openpyxl.load_workbook('x.xlsx',data_only=True)['Table_1.01b']
rows=list(s.iter_rows(values_only=True)); h=[str(x) for x in rows[5]]; i=[k for k,x in enumerate(h) if x.startswith('Deaths') or x=='All deaths']; print([ (k,x[:30]) for k,x in enumerate(h) if 'eath' in x][:6])
SD={r[0]:r[i[0]] for r in rows if isinstance(r[0],int)}; print({y:SD[y] for y in range(2019,2026)})
EWB={2022:605479,2023:591072,2024:594677,2025:585396}; SB={2022:46959,2023:45935,2024:45763,2025:45067}; NB={2022:20837,2023:19962,2024:19416,2025:19062}
EWD={2022:577160,2023:581363,2024:568613,2025:570988}; ND={2022:17159,2023:17254,2024:18050,2025:17755}
for y in EWB: B[y]=EWB[y]+SB[y]+NB[y]; D[y]=EWD[y]+SD[y]+ND[y]
print(min(B),min(D)); print('deaths>births',[y for y in sorted(B) if y in D and D[y]>B[y]])
for y in (1947,1950,1964,1975,1976,1977,2000,2011,2012,2019,2020,2021,2022,2023,2024,2025): print(y,B[y],D.get(y),B[y]-D[y])
shutil.copy('01-file','x.xlsx'); p=openpyxl.load_workbook('x.xlsx',data_only=True)['PERSONS']; R=list(p.iter_rows(values_only=True))
for r in R[:8]: print([str(x)[:40] for x in r[:6]])
yr=next(r for r in R if any(str(x).strip()=='2025' or 'id-2025' in str(x) or x==2025 or '2025' in str(x) for x in r[1:6]))
print(yr[:6],yr[-3:]); lab=[str(x) for x in yr]
import re
pb={};pd={}
for r in R:
    for nm,dd in(('Births',pb),('Deaths',pd)):
        if r[0]==nm:
            for l,v in zip(lab,r):
                m=re.findall(r'20\d\d|21\d\d',l)
                if m and isinstance(v,(int,float)): dd[int(m[-1])]=round(v*1000)
print({y:(pb[y],pd[y]) for y in (2025,2026,2027,2030,2040,2049,2050)})
json.dump({"births":{str(y):B[y] for y in sorted(B) if y>=1945},"deaths":{str(y):D[y] for y in sorted(D) if y>=1945},"proj_births":{str(y):pb[y] for y in range(2026,2051)},"proj_deaths":{str(y):pd[y] for y in range(2026,2051)}},open('data.json','w'),indent=1)
import csv
f='/tmp/tev/data/fetched/crossing-2026-12-19/'
U=[{int(r['year']):r for r in csv.DictReader(open(f+n)) if r['code']=='GBR'} for n in('07-number-of-births-per-year.csv','08-number-of-deaths-per-year.csv')]
bad=[]
for y in range(1950,2024):
    a=int(list(U[0][y].values())[3]);b=int(list(U[1][y].values())[3])
    bad.append((abs(a/B[y]-1),y,'b'));bad.append((abs(b/D[y]-1),y,'d'))
print(sorted(bad)[-8:])
