"""Contas do vídeo bola-de-neve-500 (R$ 500/mês em fundo imobiliário de cota R$ 10 pagando ~R$ 0,10/mês, tudo reinvestido).
Simplificação: cota parada em R$ 10, rendimento constante de 1% ao mês, aporte no começo do mês, rendimento no fim."""
import math
cota, rend = 10.0, 0.10
cotas = 0.0
marcos = {}
for m in range(1, 200):
    cotas += 500 / cota
    div = cotas * rend
    if m in (1, 2, 3, 12, 60, 120):
        print("mês %d: %.0f cotas, recebe R$ %.2f" % (m, cotas, div))
    for nome, alvo in (("internet 100", 100), ("luz 200", 200), ("mercado 800", 800), ("mínimo 1621", 1621)):
        if nome not in marcos and div >= alvo:
            marcos[nome] = m
    cotas += div / cota
for k, m in marcos.items():
    print(k, "no mês", m, "= %d anos e %d meses" % (m // 12, m % 12))
print("aportado até o mínimo:", 500 * marcos["mínimo 1621"])
