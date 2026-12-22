"""Average full-time pay 2025: OECD average annual wages (national-accounts mean per full-time equivalent employee), US$ PPP, restated at UK prices in pounds:
value_usd_ppp x (UK pay in GBP / UK pay in US$ PPP). OECD countries with a 2025 figure and more than 2.5m people (World Bank, 2025)."""
import csv, json, os
F = "/tmp/tev/data/fetched/rankflags-2026-12-21/"
R = list(csv.DictReader(open(F + "01-all", encoding="utf-8-sig"))); g = lambda u, p, y="2025": {r["REF_AREA"]: float(r["OBS_VALUE"]) for r in R if r["UNIT_MEASURE"] == u and r["PRICE_BASE"] == p and r["TIME_PERIOD"] == y}
USD = g("USD_PPP", "Q"); NAME = {r["REF_AREA"]: r["Reference area"] for r in R}
NCU = {r["REF_AREA"]: (float(r["OBS_VALUE"]), r["UNIT_MEASURE"]) for r in R if r["PRICE_BASE"] == "V" and r["TIME_PERIOD"] == "2025"}
POP = {x["countryiso3code"]: x["value"] for x in json.load(open(F + "03-SP.POP.TOTL"))[1]}
ISO = {x["countryiso3code"]: x["country"]["id"].lower() for x in json.load(open(F + "03-SP.POP.TOTL"))[1]}
K = NCU["GBR"][0] / USD["GBR"]
OUT = [c for c in USD if len(c) == 3 and c in POP and POP[c] and POP[c] <= 2.5e6]
SHORT = {"Türkiye": "Turkey", "Korea": "South Korea", "Slovak Republic": "Slovakia", "Czechia": "Czech Republic"}
ROWS = sorted([(USD[c] * K, c, SHORT.get(NAME[c], NAME[c]), ISO[c]) for c in USD if c in POP and POP[c] and POP[c] > 2.5e6], reverse=True)
if __name__ == "__main__":
    print("K", K, NCU["GBR"], USD["GBR"], "left out", [(c, round(USD[c] * K)) for c in OUT], [c for c in USD if c not in POP])
    E = {(r["geo"], r["unit"]): float(r["OBS_VALUE"]) for r in csv.DictReader(open(F + "02-file", encoding="utf-8-sig")) if r["TIME_PERIOD"] == "2025"}
    P = {(x["countryiso3code"], x["date"]): x["value"] for x in json.load(open(F + "04-PA.NUS.PRVT.PP"))[1]}
    for v, c, n, i in ROWS:
        e = E.get(({"gr": "EL"}.get(i, i.upper()), "NAC")); w = P.get((c, "2025")) or 0
        print(len([r for r in ROWS if r[0] > v]) + 1, n, i, round(v), "| NCU", NCU.get(c), "ES", e, f"{NCU[c][0]/e-1:+.1%}" if e and c in NCU else "", "| implied PPP", round(NCU[c][0] / USD[c], 3) if c in NCU else None, "WB", w and round(w, 3))
