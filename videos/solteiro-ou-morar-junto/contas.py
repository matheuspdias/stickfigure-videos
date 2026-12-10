"""Contas do vídeo solteiro-ou-morar-junto (contas fixas de R$ 2.000: aluguel, luz, internet, mercado básico).
Rendimento: CDB 100% do CDI líquido ~0,92% a.m. (Selic 13,75%)."""
fixas = 2000
eco = fixas / 2
im = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
print("solteiro paga", fixas, "| casal paga cada", eco, "| economia/mês", eco, "| ano", eco * 12)
fv = eco * ((1 + im) ** 60 - 1) / im
print("economia investida 5 anos: %.0f (aportado %d)" % (fv, eco * 60))
