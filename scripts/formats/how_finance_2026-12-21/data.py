"""GBP1,000 on a UK credit card at 21.48% (Bank of England effective rate on interest-charging cards, Oct 2026; simple annualised rate, so /12 a month).
Minimum payment = interest + 1% of the balance, at least GBP5 (Santander, HSBC, MoneySavingExpert). No new spending, no fees.
Model check: the same code reproduces ClearScore's published GBP1,000 examples to the pound (29%/39%/49% APR: 1,915 / 2,525 / 3,101; GBP25 floor 1,494)."""
from sim import sim
for apr, want in ((.29, 1915), (.39, 2525), (.49, 3101)): assert round(sim((1 + apr) ** (1 / 12) - 1)[1]) == want
R = .2148 / 12
MIN = sim(R); FIX = sim(R, pay=28.0)
assert MIN[2] == (17.9, 27.9) and MIN[0] == 229 and round(MIN[1]) == 1579 and FIX[0] == 58 and round(FIX[1]) == 609
I1, P1, D1 = 17.9, 27.9, 10.0
IM, IF, TM, TF = MIN[1], FIX[1], 1000 + MIN[1], 1000 + FIX[1]
BAL = [1000.] + [r[3] for r in MIN[3]]; BALF = [1000.] + [r[3] for r in FIX[3]]; PAY = [r[2] for r in MIN[3]]; INT = [r[1] for r in MIN[3]]
if __name__ == "__main__":
    print(MIN[:3], FIX[:3], [(y, round(BAL[y * 12]), PAY[min(y * 12, 228)]) for y in range(0, 20)], [(y, round(BALF[min(y*12,58)])) for y in range(0, 6)])
    print("months interest > debt part:", sum(1 for r in MIN[3] if r[1] > r[2] - r[1]))
