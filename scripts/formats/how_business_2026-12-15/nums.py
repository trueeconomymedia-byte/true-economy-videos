# Cinemark US segment, quarter to 30 Sep 2026 (8-K + 10-Q), $m and per visitor
adm, conc, other = 417.3, 323.8, 76.4; film, supplies = 250.9, 59.0; staff, rent, util = 92.7, 63.4, 108.9; att = 37.4
TK, SN = 11.16, 8.66
fk = film / adm; sk = supplies / conc
assert round(fk*100,1) == 60.1 and round(sk*100,1) == 18.2 and round(adm+conc+other,1) == 817.5
FC = round(TK * fk, 2); SC = round(SN * sk, 2); TL = round(TK - FC, 2); SL = round(SN - SC, 2)
assert abs((adm-film)/att - TL) < .02 and abs((conc-supplies)/att - SL) < .02
PT, PS = round(100*(1-fk)), round(100*(1-sk))
if __name__ == "__main__":
    print(FC, TL, SC, SL, PT, PS, "gap", round(SL-TL,2), "total $m left", adm-film, conc-supplies, "AMC", round((953.5-476.5)/74.917,2), round((589.4-107.1)/74.917,2), "ex costs", (adm+conc+other-film-supplies-staff-rent-util)/att)
