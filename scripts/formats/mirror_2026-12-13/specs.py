import json, subprocess
K={k["id"]:k for k in json.load(open("/tmp/tev/playbook/league/kits.json"))["kits"]}
SUB={"Libre Baskerville":"Libre Caslon Text","Merriweather":"Frank Ruhl Libre","Young Serif":"DM Serif Display","Spectral":"Newsreader"}
def kit(id):
    k=K[id]; tf,tw=k["fonts"]["title"]; bf=k["fonts"]["body"][0]
    note=""
    if tf in SUB: note=f" ({tf} not installed: {SUB[tf]})"; tf=SUB[tf]
    return dict(bg=k["bg"],ink=k["ink"],muted=k["muted"],grid=k["grid"],main=k["main"],second=k["second"],third=k["third"],rest=k["rest"],accent=k["accent"],
                tfont=tf,tw=tw,bfont=bf,header=k.get("header","plain"),tsize=min(k.get("title_size",56),56)), k["name"]+note
D=[
 ("R","butter-ink",dict(form="split",size=[1080,1080],logo="full",footer="rule_above",cin="#5C82D9",cout="#E0432B",crest="#D9CFA8",title="Every month the US borrowed more to cover its spending",tsize=46),"money out split into the part money in covered and the part borrowed (USAFacts money-in/money-out Sankey: revenue + borrowing = spending)"),
 ("S","red-rule",dict(form="lines",size=[1080,864],logo="text",footer="divider",cin="#006BA2",cout="#DB444B",gapfill="#F2D4D5",title="US spending ran $4.4tn ahead of money in",tsize=48,margin=56),"two running-total lines from zero, gap shaded (Penn Wharton real-time budget tracker: cumulative fiscal-year-to-date lines)"),
 ("T","marker-navy",dict(form="hbars",size=[1080,1350],logo="none",footer="rule_above",cin="#4D8FD6",cout="#C70000",title="26 months of US money out vs in",tsize=52),"mirror turned sideways: one row per month, money out left, money in right (FT Visual Vocabulary: diverging bars)"),
 ("U","lab-clean",dict(form="monthly",size=[1080,810],logo="full",logo_pos="tr",footer="rule_above",cin="#0072B2",cout="#D55E00",title="US money in and out, month by month",sub="Each month's federal receipts and outlays, October 2024 to November 2026",tsize=44,margin=50,rpad=150),"each month's own flows instead of running totals, totals at the side (Datawrapper weekly chart: monthly diverging columns)"),
 ("V","teal-mustard",dict(form="fy",size=[1080,1080],logo="text",footer="logo_underline",cin="#254251",cout="#E8702A",title="Money in vs money out, fiscal year by fiscal year",sub="US federal receipts and outlays by fiscal year (October to September), plus October-November 2026",tsize=46,lpad=70,rpad=40),"the same months added up by fiscal year, gap under each pair (Datawrapper 'U.S. spent $1.8 trillion more in FY 2024 than it made')"),
 ("W","research-report",dict(form="mirror_area",size=[1080,864],logo="none",footer="rule_above",cin="#436983",cout="#7A2E3B",title="Washington's two piles: money in and out",tsize=44,margin=52),"stepped areas instead of columns, one continuous shape per pile (Our World in Data stacked areas)"),
 ("X","civic-bright",dict(form="ratio",size=[1080,1200],logo="full",footer="divider",cin="#1696D2",cout="#000000",numfont="Lato",title="How much more Washington spends than it collects",tsize=46),"one huge ratio as the hero above the chart (Visual Capitalist / Voronoi headline-number posts)"),
 ("Y","stat-sheet",dict(form="gap",size=[1080,1350],logo="text",footer="rule_above",cout="#FF2700",cdip="#008FD5",title="The gap between US spending and money in hit $4.4tn",tsize=48,tchars=34,sub="Running total of US federal outlays minus receipts, October 2024 to November 2026"),"only the gap itself, as a running total, April dips in blue (FiveThirtyEight running-tally charts)"),
 ("Z","consultant-blue",dict(form="overlay",size=[1080,1350],logo="none",footer="rule_above",cin="#00A9F4",cout="#051C2C",title="Spending kept climbing past what the US collected",tsize=52),"both piles up from one baseline, money in drawn in front so the overhang is the gap (McKinsey overlapping-bar charts)"),
 ("J","salmon-ledger",dict(form="overlay",size=[1080,1350],logo="full",footer="logo_underline_bleed",cin="#0F5499",cout="#990F3D",title="Washington spent $4.4tn more than it collected in 26 months",tsize=50),"remix: the default post's two piles stacked on one baseline, overhang = borrowing (FT running-total bars, via Instagram roundups of @financialtimes charts)"),
 ("K","slab-cream",dict(form="mirror",size=[1080,1350],logo="text",footer="divider",cin="#2A9D8F",cout="#E0492F",title="Washington spent $4.4tn more than it collected in 26 months",tsize=50,colnum=True),"remix: the default mirror with totals in the pile colours, slab headline (Vox explainer charts, via Instagram roundups)"),
 ("L","apricot-page",dict(form="lines",size=[1080,1350],logo="none",footer="rule_above",cin="#1B4DCE",cout="#DB5A2B",gapfill="#F6D3B8",title="Washington spent $4.4tn more than it collected in 26 months",tsize=50),"remix: running totals as two lines with the gap shaded (Semafor-style newsletter charts shared on Instagram)"),
 ("M","puce-teal",dict(form="split",size=[1080,1350],logo="full",footer="rule_above",cin="#3AA6B5",cout="#A62B62",crest="#C8C8C4",title="Washington spent $4.4tn more than it collected in 26 months",tsize=50),"remix: mirror with money out split into covered and borrowed (Telegraph graphics, via Instagram infographic roundups)"),
]
caps=[]
for L,kid,extra,idea in D:
    s,kn=kit(kid); s.update(extra); json.dump(s,open(f"spec_{L}.json","w"))
    subprocess.run(["python3","/tmp/mir/draw.py",f"spec_{L}.json",f"d_{L}.png"],check=True)
    caps.append((L,f"{idea} · kit: {kn}"))
json.dump(caps,open("caps.json","w"))
