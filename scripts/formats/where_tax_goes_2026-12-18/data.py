"""HM Treasury, Budget 2026 (28 Oct 2026), Annex C charts C.1 and C.2, forecast 2027-28, GBP bn; totals checked against OBR Oct 2026 detailed tables."""
REC, TME, BOR = 1392.02, 1504.01, 111.98          # OBR aggregates tables 6.1 / 6.5
assert abs(REC + BOR - TME) < .05
OUT11 = [("Pensions and benefits", 430), ("Health", 309), ("Debt interest", 155), ("Education", 153), ("Defence", 98), ("Transport", 69),
         ("Police and courts", 65), ("Social care", 60), ("Industry and jobs", 56), ("Housing and environment", 53), ("Other", 58)]
IN9 = [("Income tax", 392.2), ("VAT", 229.0), ("National Insurance", 220.8), ("Company tax", 114.5), ("Council tax", 56.8), ("Fuel, alcohol, tobacco", 46.1),
       ("Business rates", 36.9), ("Other taxes", 152.3), ("Not from tax", 143.3)]
P = lambda v: round(v / REC * 100)
assert sum(P(v) for _, v in OUT11) == 108 and abs(sum(v for _, v in IN9) - REC) < 1 and abs(sum(v for _, v in OUT11) - TME) < 3 and P(BOR) == 8
OUT6 = [("Pensions and benefits", 430), ("Health", 309), ("Debt interest", 155), ("Education", 153), ("Defence", 98), ("Everything else", 361)]
assert [P(v) for _, v in OUT6] == [31, 22, 11, 11, 7, 26] and sum(v for _, v in OUT11[5:]) == 361
IN5 = [("Income tax", 392.2), ("VAT", 229.0), ("National Insurance", 220.8), ("Other taxes", 114.5 + 56.8 + 46.1 + 36.9 + 152.3), ("Not from tax", 143.3), ("Borrowed", BOR)]
if __name__ == "__main__": print([(n, P(v)) for n, v in OUT11], [(n, P(v)) for n, v in IN9], [(n, P(v)) for n, v in IN5], sum(P(v) for _, v in IN5))
