"""Contas do vídeo guardar-500-por-mes (Lucas, 25 anos, R$ 500/mês até os 60)."""
aporte = 500
nom = 0.008                       # ~0,8% ao mês líquido (renda fixa, já sem IR)
real = 1.045 ** (1 / 12) - 1      # ~4,5% ao ano acima da inflação


def fv(i, anos):
    n = 12 * anos
    return aporte * ((1 + i) ** n - 1) / i


for a in (5, 10, 20, 35):
    print(a, "anos: nominal", round(fv(nom, a)), "| em dinheiro de hoje", round(fv(real, a)))
print("do bolso em 35 anos:", aporte * 12 * 35)
print("começando aos 35 (25 anos): hoje", round(fv(real, 25)), "nominal", round(fv(nom, 25)))
