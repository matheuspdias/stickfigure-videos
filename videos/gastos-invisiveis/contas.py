"""Contas do vídeo gastos-invisiveis (dinheiro que some sem perceber)."""
g = {"lanche/café R$ 8 por dia útil (22)": 8 * 22, "delivery 2x por semana (~R$ 45)": 390,
     "assinaturas esquecidas": 60, "corridas curtas de app (8 x R$ 15)": 120, "comprinhas por impulso": 100}
for k, v in g.items():
    print(k, v)
m = sum(g.values())
print("mês:", m, "| ano:", m * 12, "| cortando metade: mês", m / 2, "ano", m / 2 * 12)
