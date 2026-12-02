"""Contas do vídeo ganhar-mais-nao-enriquece (Ana x Bruno, aumento que some)."""
taxa = 0.008  # ~0,8% ao mês líquido (CDB ~100% do CDI, já tirando IR), conservador
meses = 60
aporte = 300
fv = aporte * ((1 + taxa) ** meses - 1) / taxa
print("Ana guarda 300/mês por 5 anos:", round(fv), "| só aportado:", aporte * meses)
aumento = 6000 - 3000
gastos = {"carro (parcela)": 1400, "aluguel maior": 900, "delivery e assinaturas": 700}
print("gastos novos do Bruno:", sum(gastos.values()), "= aumento", aumento)
print("metade do aumento investida (1500/mês, 5 anos):", round(1500 * ((1 + taxa) ** meses - 1) / taxa))
