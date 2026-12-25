import json
kits=json.load(open('/tmp/tev/playbook/league/kits.json'))
kits=kits.get("kits",kits) if isinstance(kits,dict) else kits
KD={k["id"]:k for k in kits}
SUB={"Merriweather":"Domine","Libre Baskerville":"Libre Caslon Text","Young Serif":"Fraunces"}
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def mix(a,b,t): a,b=hx(a),hx(b); return "#%02X%02X%02X"%tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))
def kit(kid,**kw):
    import sys; sys.path.insert(0,'/tmp/tev/scripts'); import te_palette as tp
    k=tp.house_kit(KD[kid],kid); tf,twt=k["fonts"]["title"]; bf=k["fonts"]["body"][0]
    fam=min(tp.FAMILIES.items(),key=lambda ft:min(tp.dist(k["main"],c) for c in ft[1]))[1]
    lt,mn,dk=fam; stops=[lt,mix(lt,mn,0.5),mn,mix(mn,dk,0.5),dk]
    fix=lambda c,d: c if tp.on_palette(c) else d
    kw.pop("two",None)
    s=dict(bg=k["bg"],ink=fix(k["ink"],tp.INK),muted=fix(k["muted"],tp.GREY),land=mix(k["bg"],k["rest"],0.55),grid=fix(k.get("grid","#DDD"),tp.LINE),stripe=mix(k["bg"],k["rest"],0.25),
           tf=SUB.get(tf,tf),tw=twt,bf=SUB.get(bf,bf),stops=stops,radius=k.get("radius",0),bar_h=min(26,k.get("bar_h",22)))
    s.update(kw); return s
T2=["Romania still has the EU's","highest inflation"]
Q=["Where are prices rising","fastest in the EU?"]
ONE=["Romania still has the EU's highest inflation"]
specs={
 "R":kit("consultant-blue",layout="mapbig",size="1080x1080",title=Q,logo="full",footer="divider",dash="thin"),
 "S":kit("slab-cream",layout="split",size="1080x1200",title=["Eleven EU countries are above","the 3.7% average"],logo="text"),
 "T":kit("apricot-page",layout="columns",size="1080x864",title=ONE,avg=True,logo="none",ts=44),
 "U":kit("puce-teal",layout="twocol",size="1080x864",title=ONE,avg=True,logo="full",footer="logo_underline",ts=42),
 "V":kit("vivid-brief",layout="dots",size="1080x1350",title=Q,avg=True,logo="text",dash="thick"),
 "W":kit("mint-ledger",layout="table",size="1080x1200",title=T2,logo="none"),
 "X":kit("sky-paper",layout="bubbles",size="1080x1350",title=Q,logo="full",footer="rule_above"),
 "Y":kit("lavender-note",layout="maptop",size="1080x1080",title=ONE,logo="text",ts=40),
 "Z":kit("quiet-broadsheet",layout="classic",size="1080x1350",title=T2,logo="none",avg=True),
 "J":kit("butter-ink",layout="bubbles",title=T2,logo="full",footer="logo_underline_bleed"),
 "K":kit("red-rule",layout="classic",title=T2,avg=True,logo="text",dash="thin"),
 "L":kit("marker-navy",layout="split",title=["Eleven EU countries are above","the 3.7% average"],logo="none"),
 "M":kit("salmon-ledger",layout="columns",title=T2,avg=True,logo="full",footer="rule_above"),
}
names={"R":"consultant-blue","S":"slab-cream","T":"apricot-page","U":"puce-teal","V":"vivid-brief","W":"mint-ledger","X":"sky-paper","Y":"lavender-note","Z":"quiet-broadsheet","J":"butter-ink","K":"red-rule","L":"marker-navy","M":"salmon-ledger"}
for L,s in specs.items(): s["kitname"]=KD[names[L]]["name"]; json.dump(s,open(f'd/{L}.json','w'))
# A-F house looks (tuned palette, approved headline fonts)
house={
 "A":{"layout":"classic","size":"1080x1150","notitle":True,"logo":"full","footer":"divider","keepsub":True},
 "B":{"layout":"twocol","size":"1080x820","notitle":True,"avg":True,"logo":"none","bg":"#FAF7F0"},
 "C":{"layout":"columns","size":"1080x1080","chartfirst":True,"tf":"Gloock","tw":400,"title":ONE,"logo":"full","logopos":"tl","m":80,"avg":True},
 "D":{"layout":"twocol","size":"1080x864","title":ONE,"tf":"DM Serif Display","tw":400,"ts":44,"logo":"text","bg":"#FFFFFF","m":72},
 "E":{"layout":"mapbig","size":"1080x1350","tf":"Libre Caslon Text","tw":700,"title":Q,"logo":"none","bg":"#FDFBF6","dash":"thick"},
 "F":{"layout":"table","size":"1080x860","notitle":True,"logo":"none","footer":"logo_underline","bg":"#FFFFFF"},
}
for L,s in house.items(): json.dump(s,open(f'd/{L}.json','w'))
print("ok")
