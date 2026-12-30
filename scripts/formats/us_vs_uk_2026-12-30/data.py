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
