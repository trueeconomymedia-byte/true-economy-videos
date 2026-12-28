"""World's most valuable brands 2026 (Interbrand Best Global Brands 2026, published 28-29 Oct 2026), brand value US$bn.
Top 10 values: medianews4u 29 Oct 2026 = Bloomberg Linea 29 Oct 2026 (identical, all ten); top five also chainstoreage 28 Oct 2026.
Total of the 100 brands $3.87tn (chainstoreage, up from $3.58tn in 2025); medianews4u: '$3.9 trillion', '8.1% increase' (3.87/3.58 = +8.1%)."""
ROWS = [("Apple", 514.6), ("Microsoft", 443.7), ("Google", 389.3), ("Amazon", 351.8), ("Samsung", 105.2),
        ("Nvidia", 74.0), ("Instagram", 65.5), ("Coca-Cola", 60.3), ("Toyota", 59.5), ("YouTube", 58.9)]
TOTAL = 3870.0
TOP4 = round(sum(v for _, v in ROWS[:4]), 1); TOP10 = round(sum(v for _, v in ROWS), 1); OTHER = round(TOTAL - TOP10, 1)
SHARE4 = round(TOP4 / TOTAL * 100, 1)
assert ROWS == sorted(ROWS, key=lambda r: -r[1])
if __name__ == "__main__": print("top4", TOP4, "top10", TOP10, "other90", OTHER, "share4 %", SHARE4, "share10 %", round(TOP10 / TOTAL * 100, 1), "growth", round((3.87 / 3.58 - 1) * 100, 1))

# v2 (user chat 28 Dec: "by color of the company ... and there needs to be more"): top 25. Ranks 11-25: IBTimes AU 10 Dec 2026 = Showmetech 11 Nov 2026 (identical).
ROWS25 = ROWS + [("Cisco", 57.0), ("McDonald’s", 55.5), ("Oracle", 45.5), ("Facebook", 45.3), ("Hermès", 45.2), ("Louis Vuitton", 45.1),
         ("SAP", 44.6), ("IBM", 43.8), ("Adobe", 41.7), ("Mercedes-Benz", 40.8), ("Disney", 40.4), ("BMW", 38.4), ("Netflix", 34.1),
         ("Chanel", 32.9), ("J.P. Morgan", 31.1)]
TOP25 = round(sum(v for _, v in ROWS25), 1); OTHER75 = round(TOTAL - TOP25, 1)
assert ROWS25 == sorted(ROWS25, key=lambda r: -r[1])
