# Morar com os pais até os 30 x sair aos 22 (nov/2026)
# Aluguel de apê de 40 m² ~R$ 2.039 (FipeZAP ~R$ 51/m², Gazeta do Povo abr/2026); contas ~R$ 400.
alug, contas = 2000, 400
ajuda = 600
meses = 8 * 12
lucas_gasto = (alug + contas) * meses
guarda = alug + contas - ajuda
i = 0.0085   # ~10,7% a.a. líquido
fv = guarda * ((1 + i) ** meses - 1) / i
print(f"Lucas gasta {alug+contas}/mês -> {lucas_gasto} em 8 anos")
print(f"Bruno guarda {guarda}/mês -> {fv:.0f} aos 30 (aportes {guarda*meses})")
