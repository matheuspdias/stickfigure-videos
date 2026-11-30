# 10 mil guardados não é coisa de rico (remodelagem de vídeo fora da curva: @mentedagrandeza_, ~690 mil views, 15,8 mil seguidores)
# Empréstimo pessoal não consignado: média BC ~6,42% a.m. (jul/2026). CDI ~13,65% a.a.; R$ 10 mil em CDB 100% CDI ~R$ 1.126 líquidos/ano.
emerg = 2500 + 1500
i = 0.064
parc = emerg * i / (1 - (1 + i) ** -12)
tot = parc * 12
print(f"Lucas: parcela {parc:.0f}, total {tot:.0f}, juros {tot-emerg:.0f}")
avista = 3800
r = 0.0094  # ~11,3% a.a. líquido
saldo = 10000; rend = 0
for m in range(12):
    if m == 6: saldo -= avista
    j = saldo * r; rend += j; saldo += j
print(f"Bruno: paga {avista}, reserva rende {rend:.0f} no ano; custo líquido {avista-rend:.0f}; diferença {tot-(avista-rend):.0f}")
r2 = 0.009
for p in (200, 300, 500):
    s, n = 0, 0
    while s < 10000:
        s = s * (1 + r2) + p; n += 1
    print(f"guardando {p}/mês: {n} meses")
