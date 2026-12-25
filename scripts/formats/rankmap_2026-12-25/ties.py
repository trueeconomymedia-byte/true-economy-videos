import sys,re,json,subprocess
svg,data=sys.argv[1],sys.argv[2]
rows=sorted(json.load(open(data))['rows'],key=lambda r:-r['value'])
comp={};prev=None
for i,r in enumerate(rows):
    rk=i+1 if r['value']!=prev else comp[i]; comp[i+1]=rk; prev=r['value']
s=open(svg).read()
# bar rank numbers (font-size 13, grey) and map rank circles (font-size 12)
def fix(m): return m.group(1)+str(comp[int(m.group(2))])+m.group(3)
s2,n1=re.subn(r'(font-size="13" fill="#5A5A5A">)(\d+)(</text>)',fix,s)
s2,n2=re.subn(r'(font-weight="800" font-size="12" fill="#[0-9A-F]{6}">)(\d+)(</text>)',fix,s2)
open(svg,'w').write(s2); print('ranks fixed',n1,n2,comp)
