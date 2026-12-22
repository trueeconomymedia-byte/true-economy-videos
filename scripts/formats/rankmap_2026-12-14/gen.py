import json
kits=json.load(open('/tmp/tev/playbook/league/kits.json'))
kits=kits.get("kits",kits) if isinstance(kits,dict) else kits
KD={k["id"]:k for k in kits}
SUB={"Merriweather":"Domine","Libre Baskerville":"Libre Caslon Text","Young Serif":"Fraunces"}
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def mix(a,b,t): a,b=hx(a),hx(b); return "#%02X%02X%02X"%tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))
def kit(kid,**kw):
    k=KD[kid]; tf,twt=k["fonts"]["title"]; bf=k["fonts"]["body"][0]
    lo=mix(k["bg"],k["rest"],0.9)
    kw.pop("two",None); stops=[mix(k["rest"],k["main"],t) for t in (0.0,0.25,0.5,0.75,1.0)]
    s=dict(bg=k["bg"],ink=k["ink"],muted=k["muted"],land=mix(k["bg"],k["rest"],0.55),grid=k.get("grid","#DDD"),stripe=mix(k["bg"],k["grid"],0.5),
           tf=SUB.get(tf,tf),tw=twt,bf=SUB.get(bf,bf),stops=stops,radius=k.get("radius",0),bar_h=min(26,k.get("bar_h",22)))
    s.update(kw); return s
T2=["Finland now has the EU's","highest unemployment rate"]
Q=["Where is unemployment","highest in the EU?"]
specs={
 "R":kit("quiet-broadsheet",layout="mapbig",size="1080x1080",title=Q,logo="full",footer="divider"),
 "S":kit("butter-ink",layout="split",size="1080x1080",title=["Finland and Spain lead","the EU for unemployment"],logo="text",two=True),
 "T":kit("red-rule",layout="columns",size="1080x864",title=["Finland now has the EU's highest unemployment rate"],avg=True,logo="none",ts=44),
 "U":kit("marker-navy",layout="twocol",size="1080x810",title=["Finland now has the EU's highest unemployment rate"],avg=True,logo="full",footer="logo_underline",ts=42,two=True),
 "V":kit("lab-clean",layout="dots",size="1080x1350",title=Q,avg=True,logo="text"),
 "W":kit("teal-mustard",layout="table",size="1080x1200",title=T2,logo="none"),
 "X":kit("research-report",layout="bubbles",size="1080x1350",title=Q,logo="full",footer="rule_above"),
 "Y":kit("civic-bright",layout="maptop",size="1080x1080",title=["Finland now has the EU's highest unemployment rate"],logo="text",ts=40,two=True),
 "Z":kit("stat-sheet",layout="classic",size="1080x1350",title=T2,logo="none",avg=True),
 "J":kit("consultant-blue",layout="bubbles",title=T2,logo="none"),
 "K":kit("salmon-ledger",layout="classic",title=T2,avg=True,logo="full",footer="logo_underline_bleed",two=True),
 "L":kit("slab-cream",layout="split",title=T2,logo="text"),
 "M":kit("apricot-page",layout="columns",title=T2,avg=True,logo="none",two=True),
}
names={"R":"quiet-broadsheet","S":"butter-ink","T":"red-rule","U":"marker-navy","V":"lab-clean","W":"teal-mustard","X":"research-report","Y":"civic-bright","Z":"stat-sheet","J":"consultant-blue","K":"salmon-ledger","L":"slab-cream","M":"apricot-page"}
for L,s in specs.items(): s["kitname"]=KD[names[L]]["name"]; json.dump(s,open(f'd/{L}.json','w'))
print("ok")
