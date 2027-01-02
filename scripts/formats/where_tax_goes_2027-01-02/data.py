"""Australian Government, Final Budget Outcome 2025-26 (Treasury / Finance, 28 Sep 2026), general government sector, accrual, year to
30 June 2026, A$ bn: Table 1.4 revenue, Table 1.5 expenses by function. Check: 2025-26 Consolidated Financial Statements (Department of
Finance, audited 23 Nov 2026, Dec 2026), Note 3F expenses by function and Note 2A taxation revenue: same function lines (social security
and welfare 294,459), total expenses 812,206, total revenue 777,066, individuals tax 376,681, GST 100,575, company tax 149,494."""
CUR, U, YEAR = "$", "¢", "2025-26"
REC, TME = 777.308, 812.117                           # A$ bn: total revenue, total expenses
BOR = round(TME - REC, 3)                             # 34.809 = minus the net operating balance (the deficit)
OUT6 = [("Social security and welfare", 294.383), ("Health", 128.037), ("Payments to states", 107.717), ("Education", 64.584),
        ("Defence", 54.130), ("Everything else", round(TME - 294.383 - 128.037 - 107.717 - 64.584 - 54.130, 3))]
OUT11 = OUT6
TMESUM = sum(v for _, v in OUT6); assert abs(TMESUM - TME) < .01
IN9 = [("Personal income tax", 376.681), ("Company tax", 149.740), ("GST", 100.575), ("Other taxes and income", round(REC - 376.681 - 149.740 - 100.575, 3))]
IN5 = IN9 + [("Borrowed", BOR)]                       # display word for this entry is "deficit" (accrual), never "borrowed"
P = lambda v: round(v / REC * 100)
SPENT = f"{CUR}{TME / REC:.2f}"; BP = P(BOR)
assert [P(v) for _, v in OUT6] == [38, 16, 14, 8, 7, 21] and sum(P(v) for _, v in OUT6) == 104 and BP == 4 and SPENT == "$1.04"
# IN9 cents round to 48+19+13+19 = 99: do not use the money-in split on any picture (forms cols2 / ins)
if __name__ == "__main__": print([(n, P(v)) for n, v in OUT6], [(n, P(v)) for n, v in IN5], SPENT, BP)
SHORT = {"Social security and welfare": "Welfare", "Payments to states": "To states", "Everything else": "Other"}
