# 2ª parcela do 13º 2026: INSS do 13º inteiro sai na 2ª parcela; IR isento até R$ 5 mil/mês (Lei 15.270/2025).
# Prazo: 20/12/2026 cai num domingo -> pagar até sexta, 18/12.
FAIXAS = [(1621.00, 0.075), (2902.84, 0.09), (4354.27, 0.12), (8475.55, 0.14)]
def inss(s):
    t, ant = 0, 0
    for lim, a in FAIXAS:
        if s > ant: t += (min(s, lim) - ant) * a
        ant = lim
    return t
for s in (1621, 2000, 3000):
    print(s, "1ª", s / 2, "INSS", round(inss(s), 2), "2ª", round(s / 2 - inss(s), 2))
