"""Contas do vídeo guardar-300-por-mes. R$ 300 no começo de cada mês, a partir de jan/2027.
Ano 1: CDB 100% do CDI (13,65% a.a.), IR regressivo por aporte, resgate em 31/12. Depois: 10% a.a. líquido (conservador). Sem descontar a inflação."""
cdi = 0.1365; tot = 0
for m in range(12):
    d = 365 - m * 30.4
    g = 300 * ((1 + cdi) ** (d / 365) - 1)
    ir = .225 if d <= 180 else .20 if d <= 360 else .175
    tot += 300 + g * (1 - ir)
print("fim de 2027 líquido", tot, "juros", tot - 3600)
i = 1.10 ** (1 / 12) - 1; s = 0
for a in range(1, 16):
    ini = s
    for _ in range(12): s = (s + 300) * (1 + i)
    print(a, round(s), "depositado", 3600 * a, "juros", round(s - 3600 * a), "| juros no ano", round(s - ini - 3600))
