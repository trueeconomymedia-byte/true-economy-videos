"""Petrol pump prices, all taxes included, Monday 7 December 2026 (official weekly surveys) -> US$ for 50 litres."""
EURUSD, EURGBP, EURJPY = 1.0865, 0.83670, 174.31          # ECB reference rates, 7 Dec 2026
L_GAL = 3.785411784
EU = {"Netherlands": 2138.0, "France": 1960.41, "Germany": 1933.0, "Italy": 1895.26, "Spain": 1462.66, "Poland": 1327.944}   # EC Weekly Oil Bulletin, Euro-super 95, EUR/1000 l
L = {k: v / 1000 * EURUSD for k, v in EU.items()}
L["UK"] = 153.62 / 100 / EURGBP * EURUSD                 # DESNZ weekly road fuel prices, ULSP
L["Japan"] = 171.8 / EURJPY * EURUSD                     # METI/ANRE weekly survey, regular
L["US"] = 3.464 / L_GAL                                  # EIA weekly, regular all formulations, $/gal
CODE = {"Netherlands": "NL", "France": "FR", "Germany": "DE", "Italy": "IT", "Spain": "ES", "Poland": "PL", "UK": "UK", "Japan": "JP", "US": "US"}
ROWS = sorted([(n, v, v * 50, CODE[n]) for n, v in L.items()], key=lambda r: -r[1])
RATIO = ROWS[0][1] / L["US"]
GPP = {"Netherlands": 2.292, "France": 2.041, "Germany": 2.000, "Italy": 2.024, "UK": 1.934, "Spain": 1.549, "Poland": 1.420, "Japan": 1.072, "US": 0.982}  # globalpetrolprices.com, 14 Dec 2026, octane-95
if __name__ == "__main__":
    for n, v, t, c in ROWS: print(f"{n:12s} ${v:.3f}/l  50 l = ${t:.2f}  GPP 14 Dec {GPP[n]:.3f} ({GPP[n]/v-1:+.1%})")
    print("ratio", RATIO, "gap", ROWS[0][2] - ROWS[-1][2], "13.2 gal", 50 / L_GAL, "UK in GBP", 153.62 * .5)
