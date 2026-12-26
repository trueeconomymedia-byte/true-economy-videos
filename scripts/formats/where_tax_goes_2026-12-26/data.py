"""Government of Canada, Annual Financial Report 2025-26 (Department of Finance, 6 Nov 2026; = Public Accounts of Canada 2026), fiscal year
ended 31 March 2026, actual, C$ bn. Check: EconoTimes 7 Nov 2026 (same totals and lines), Rebel News 11 Nov 2026 (526.4 / 565.7 / 39.3 / 53.5)."""
CUR, U, YEAR = "$", "¢", "2025-26"
REC, TME, BOR = 526.4, 565.7, 39.3
assert abs(REC + BOR - TME) < .05
OUT6 = [("Payments to people", 141.7), ("Running government", 131.0), ("Transfers to provinces", 110.8), ("Other grants and transfers", 110.7),
        ("Debt interest", 53.5), ("Everything else", 13.6 + 4.3)]
OUT11 = OUT6
TMESUM = sum(v for _, v in OUT6); assert abs(TMESUM - TME) < .15
IN9 = [("Personal income tax", 247.7), ("Company tax", 104.2), ("GST", 51.8), ("Other taxes and income", round(REC - 247.7 - 104.2 - 51.8, 1))]
IN5 = IN9 + [("Borrowed", BOR)]
P = lambda v: round(v / REC * 100)
SPENT = f"{CUR}{TME / REC:.2f}"; BP = P(BOR)
assert [P(v) for _, v in OUT6] == [27, 25, 21, 21, 10, 3] and sum(P(v) for _, v in OUT6) == 107 and BP == 7 and SPENT == "$1.07"
assert [P(v) for _, v in IN9] == [47, 20, 10, 23] and sum(P(v) for _, v in IN9) == 100
if __name__ == "__main__": print([(n, P(v)) for n, v in OUT6], [(n, P(v)) for n, v in IN5], SPENT, BP)
SHORT = {"Other grants and transfers": "Grants and transfers", "Everything else": "Other"}
