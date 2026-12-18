"""Worldpanel by Numerator, 8 Dec 2026: % of grocery sales in Great Britain, 12 weeks to 29 Nov 2026 vs 12 weeks to 30 Nov 2025 (table via Reuters)."""
ROWS = [("Tesco", 28.0, 28.1), ("Sainsbury's", 15.7, 15.9), ("Asda", 11.2, 11.4), ("Aldi", 10.4, 10.5), ("Lidl", 8.5, 8.1),
        ("Morrisons", 8.3, 8.3), ("Co-op", 5.2, 5.2), ("Waitrose", 4.4, 4.4), ("Ocado", 2.4, 2.1), ("Iceland", 2.2, 2.3)]
assert ROWS == sorted(ROWS, key=lambda r: -r[1]) and {n for n, a, b in ROWS if a > b} == {"Lidl", "Ocado"}
CH = {n: round(a - b, 1) for n, a, b in ROWS}
def chg(n): d = CH[n]; return "same" if d == 0 else f"{'+' if d > 0 else '−'}{abs(d):.1f}"
# Second source: NIQ Total Till, 12 weeks to 28 Nov 2026 vs 29 Nov 2025 (wider basket, so every share is a little lower; M&S 4.6 vs 4.2)
NIQ = {"Tesco": (26.6, 26.5), "Sainsbury's": (14.5, 14.8), "Asda": (10.4, 10.7), "Aldi": (9.7, 9.9), "Lidl": (7.9, 7.5), "Morrisons": (8.2, 8.3),
       "Co-op": (4.4, 4.5), "Waitrose": (3.7, 3.8), "Ocado": (2.2, 1.9), "Iceland": (2.3, 2.3)}
assert all(abs(a - NIQ[n][0]) <= 1.5 for n, a, b in ROWS)
for n_ in ("Lidl", "Ocado"): assert round(NIQ[n_][0] - NIQ[n_][1], 1) == CH[n_]          # both panels: +0.4 and +0.3
assert sorted(NIQ, key=lambda n: NIQ[n][1] - NIQ[n][0])[:2] == ["Lidl", "Ocado"]          # biggest gainers of these ten in both
TOTAL = round(sum(a for _, a, _ in ROWS), 1); OTHERS = round(100 - TOTAL, 1)
if __name__ == "__main__": print(TOTAL, OTHERS, CH)
