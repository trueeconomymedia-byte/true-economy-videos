"""US vs UK health, Premier League 30 Dec 2026.
Health spending, share of GDP, 2024: OECD Health at a Glance 2025 country notes (13 Nov 2025; OECD Health Statistics 2025):
  US 17.2% (= Peterson-KFF Health System Tracker 2024: 17.2%), UK 11.1% (= ONS UK Health Accounts 2024 and 2025, 29 Apr 2026: 11.1% in 2024;
  World Bank WDI SH.XPD.CHEX.GD.ZS 2024 11.13). OECD average 9.3%.
Life expectancy at birth, 2023: OECD Health at a Glance 2025: US 78.4 ("2.7 years below the OECD average"; = CDC NCHS Data Brief 521: 78.4 in 2023;
  World Bank WDI 78.385), UK 81.0 ("81 years, 0.1 years below the OECD average", OECD average 81.1 in 2023 per the Health at a Glance
  life expectancy chapter; Health Foundation evidence hub on OECD data: men 79.0, women ~82.9 in 2023; World Bank WDI 81.24 = same within 0.3)."""
SPEND = {"US": 17.2, "UK": 11.1, "OECD": 9.3}
LIFE = {"US": 78.4, "UK": 81.0, "OECD": 81.1}
SPEND_GAP = round(SPEND["US"] - SPEND["UK"], 1)
LIFE_GAP = round(LIFE["UK"] - LIFE["US"], 1)
RATIO = round(SPEND["US"] / SPEND["UK"], 2)
assert abs(LIFE["OECD"] - 2.7 - LIFE["US"]) < 1e-9 and abs(LIFE["OECD"] - 0.1 - LIFE["UK"]) < 1e-9
if __name__ == "__main__": print("spend gap pts", SPEND_GAP, "ratio", RATIO, "life gap yrs", LIFE_GAP)
# Avoidable deaths per 100,000 (age-standardised, preventable + treatable), latest year: US 312 (2022), UK 227 (2021).
#   OECD Health at a Glance 2025 country notes: US preventable 217 + treatable 95 = 312; UK 156 + 71 = 227.
#   = Commonwealth Fund "U.S. Health Care from a Global Perspective, 2026" exhibits: US 312 (2022), UK 227 (2021).
AVOID = {"US": 312, "UK": 227}
assert 217 + 95 == AVOID["US"] and 156 + 71 == AVOID["UK"]
# WHO PAYS (WHO Global Health Expenditure Database via World Bank WDI, updated 16 Dec 2026, data/fetched/us_vs_uk-2026-12-30b), 2023:
#   government (domestic general government) % of GDP: US 9.01, UK 8.99; government share of current health spending US 53.95%, UK 81.77%;
#   private share US 46.05%, UK 18.22% (out-of-pocket US 10.93%, UK 14.63% of spending). Total = 9.01/0.5395 = 16.70 (WDI CHE 16.69), UK 10.99.
#   UK check: ONS UK Health Accounts (government ~81% of 2024 spending: £269bn of ~£332bn); OECD HaaG 2025 (UK government schemes 80%+).
#   US check: OECD HaaG 2025 classifies differently (government programmes 28% + compulsory schemes, a mix of public and ACA private insurance, 55%);
#   CMS NHE counts by sponsor (federal 31-32%, households 27%): label the split as WHO's, 2023.
WHO23 = {"US": {"gov": 9.01, "priv": round(9.01 / 0.5395 * 0.4605, 2)}, "UK": {"gov": 8.99, "priv": round(8.99 / 0.8177 * 0.1822, 2)}}
for k in WHO23: WHO23[k]["tot"] = round(WHO23[k]["gov"] + WHO23[k]["priv"], 2)
