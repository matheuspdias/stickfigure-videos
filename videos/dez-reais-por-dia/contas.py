"""Contas do vídeo dez-reais-por-dia (remodel de @ninguemteconta02, 199 mil views).
R$ 10/dia = R$ 300/mês num CDB 100% CDI líquido (~0,92% a.m., CDI 13,65%, IR 15%). Inflação 4,6% a.a."""
im = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
s = 0
rend_ano = {}
for m in range(1, 361):
    juros = s * im
    s = s + juros + 300
    rend_ano[(m - 1) // 12 + 1] = rend_ano.get((m - 1) // 12 + 1, 0) + juros
    if m % 12 == 0 and m // 12 in (1, 10, 20, 30):
        print(m // 12, "anos:", round(s), "aportado", 300 * m)
print("juros ano 30:", round(rend_ano[30]), "| juros 10 primeiros anos:", round(sum(rend_ano[y] for y in range(1, 11))))
print("primeiro ano em que juros do ano > aporte do ano (3600):", min(y for y in rend_ano if rend_ano[y] > 3600))
print("30 anos em dinheiro de hoje:", round(s / 1.046 ** 30))
