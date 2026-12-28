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
