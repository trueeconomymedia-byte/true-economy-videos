import openpyxl,shutil,csv,json
B='/tmp/tev/data/fetched/rankflags-2026-12-18'
shutil.copy(B+'/01-ca5dq3','/tmp/a.xlsx');shutil.copy(B+'/02-yj83ds','/tmp/b.xlsx')
ws=openpyxl.load_workbook('/tmp/a.xlsx',data_only=True)['g6-15']
D={};on=False
for r in ws.iter_rows(values_only=True):
  c=[x for x in r if x is not None]
  if len(c)>=7 and isinstance(c[1],float): D[c[0]]=[float(x) for x in c[1:7]]
for k in['OECD','Brazil','South Africa','India','Argentina','EU27']:D.pop(k,None)
assert len(D)==38,len(D)
ISO=dict(zip(['Costa Rica','Slovenia','France','Luxembourg','Belgium','Spain','Austria','Italy','Canada','Greece','Finland','Australia','Poland','Norway','Switzerland','Colombia','Portugal','Slovak Republic','United Kingdom','Japan','Denmark','Türkiye','Germany','Sweden','Czechia','Netherlands','Israel','Hungary','Ireland','Lithuania','Latvia','Iceland','Chile','New Zealand','United States','Korea','Estonia','Mexico'],
'CRI SVN FRA LUX BEL ESP AUT ITA CAN GRC FIN AUS POL NOR CHE COL PRT SVK GBR JPN DNK TUR DEU SWE CZE NLD ISR HUN IRL LTU LVA ISL CHL NZL USA KOR EST MEX'.split()))
I2=dict(zip(ISO.values(),'cr si fr lu be es at it ca gr fi au pl no ch co pt sk gb jp dk tr de se cz nl il hu ie lt lv is cl nz us kr ee mx'.split()))
pop={p['countryiso3code']:p['value'] for p in json.load(open(B+'b/02-SP.POP.TOTL'))[1]}
big=sorted(D,key=lambda c:-pop[ISO[c]]);print('smallest',[(c,round(pop[ISO[c]]/1e6,2)) for c in big[27:]])
# eurostat
import glob
eu={}
for r in csv.DictReader(open(glob.glob(B+'b/01*')[0])):
  if r['TIME_PERIOD']=='2024' and r['OBS_VALUE']: eu[(r['geo'],r['sex'],int(r['age'][1:]))]=float(r['OBS_VALUE'])
who={}
for yr,f in((2019,'03'),(2021,'04')):
  for v in json.load(open(glob.glob(B+f'b/{f}*')[0]))['value']: who[(v['SpatialDim'],v['Dim1'],v['Dim2'],yr)]=v['NumericValue']
def interp(f,x,lo,st):
  a=int((x-lo)//st)*st+lo;return f(a)+(f(a+st)-f(a))*(x-a)/st
rows=[]
for c in D:
  m,em,_,w,ew,_=D[c];i=ISO[c];g={'gr':'EL'}.get(I2[i],I2[i].upper())
  def chk(x,s):
    try: e=interp(lambda a:eu[(g,s,a)],x,60,1);src='Eurostat24'
    except KeyError:
      S='SEX_MLE' if s=='M' else 'SEX_FMLE'
      key=lambda a:f'AGEGROUP_YEARS{a:02d}-{a+4}'
      e=interp(lambda a:who[(i,S,key(a),2019)],x,55,5);src='WHO19'
    return e,src
  cm,s1=chk(m,'M');cw,s2=chk(w,'F')
  rows.append((round((em+ew)/2,1),c,(em+ew)/2,em,ew,cm,cw,s1,c in big[:30]))
rows.sort(key=lambda r:-r[2])
for r in rows: print(f"{r[0]:5} {r[1]:16} avg {r[2]:.3f} M {r[3]:.2f}/{r[5]:.2f} W {r[4]:.2f}/{r[6]:.2f} diff {r[2]-(r[5]+r[6])/2:+.2f} {r[7]} {'*' if r[8] else 'OUT'}")
json.dump([[r[0],r[1],I2[ISO[r[1]]],r[3],r[4],D[r[1]][0],D[r[1]][3],r[8]] for r in rows],open('/tmp/rows.json','w'))
