"""World's biggest toy makers, revenue 2025 (calendar year 2025 for all six). Company results; converted at Federal Reserve G.5A 2025 annual averages (DKK 6.6137, CNY 7.1875 per US$).
Lego: lego.com 10 Mar 2026 'Revenue increased 12% to DKK 83.5 billion' = RTE 10 Mar 2026. Mattel: $5,347.6m (businesswire 10 Feb 2026) = toybook $5.35bn, -1%.
Pop Mart: RMB 37.12bn +184.7% (China Daily 9 Apr 2026) = RTE 25 Mar 2026 (+185%). Hasbro: $4,701.3m vs 4,135.5 (SEC 8-K ex99.1) = Hasbro newsroom, +14%.
Spin Master: $2,112.9m vs 2,263.0 (newswire.ca 5 Mar 2026) = toysnplaythings $2.11bn -6.6%. Funko: $908.2m vs 1,049.85 (SEC 8-K) = toysnplaythings."""
DKK, CNY = 6.6137, 7.1875
RAW = [("Lego", 83.5e3 / DKK, 12), ("Mattel", 5347.6, round((5347.6 / 5379.5 - 1) * 100)), ("Pop Mart", 37.12e3 / CNY, 185),
       ("Hasbro", 4701.3, round((4701.3 / 4135.5 - 1) * 100)), ("Spin Master", 2112.9, round((2112.9 / 2263.0 - 1) * 100)), ("Funko", 908.2, round((908.2 / 1049.85 - 1) * 100))]
ROWS = [(n, round(v / 1000, 2), c) for n, v, c in RAW]
assert ROWS == sorted(ROWS, key=lambda r: -r[1])
LEGO_VS = round(ROWS[0][1] - ROWS[1][1] - ROWS[3][1], 2)
if __name__ == "__main__": print(ROWS, "lego minus mattel+hasbro", LEGO_VS, [round(v) for _, v, _ in RAW])
