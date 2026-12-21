import json, sys, subprocess; from data import ROWS
rows = [dict(code=i, name=n, value=round(v, -2), label=f"£{round(v, -2):,.0f}") for v, c, n, i in ROWS]; assert len(rows) == 29 and [r["name"] for r in rows].index("United Kingdom") == 11
json.dump(dict(title=["Average full-time pay by country"], sub="Yearly pay before tax in 2025, in pounds, adjusted for prices in each country", source="Source: OECD, 2025, countries with over 2.5m people; our conversion to pounds", ask="Where does your country rank?", family="blue", rows=rows), open("data.json", "w"), indent=1, ensure_ascii=False)
