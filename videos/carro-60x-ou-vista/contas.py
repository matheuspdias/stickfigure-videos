"""Mesma parcela, dois finais. Financiamento: 2,03% a.m. (média BC, nov/2026), sem entrada, 60x, sem IOF/tarifas.
Investimento: CDB 100% do CDI a 13,65% a.a. (dez/2026), IR regressivo por aporte. Preço do carro parado."""
P, i, n = 60000, .0203, 60
pmt = P * i / (1 - (1 + i) ** -n)
r = 1.1365 ** (1 / 12) - 1
def net(k):
    s = 0
    for m in range(k):
        d = m * 30; ir = .225 if d <= 180 else .2 if d <= 360 else .175 if d <= 720 else .15
        s += pmt + pmt * ((1 + r) ** m - 1) * (1 - ir)
    return s
if __name__ == "__main__":
    print("parcela", round(pmt, 2), "total", round(pmt * n), "juros", round(pmt * n - P))
    mes = next(k for k in range(1, 61) if net(k) >= P)
    print("compra no mês", mes, round(net(mes)), "| sobra no mês 60:", round(net(mes) - P + net(60 - mes)))
    print("meio-termo: financia 30 mil, parcela", round(pmt / 2), "juros", round((pmt * n - P) / 2))
