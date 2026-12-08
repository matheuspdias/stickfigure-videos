"""Contas do vídeo quanto-custa-um-bebe (primeiro ano, valores médios de referência).
Fontes: B3 Bora Investir (leite ~R$ 400/mês no 1º ano; farmácia ~R$ 150/mês; 6 a 12 fraldas/dia),
Icatu (fraldas ~R$ 200-300/mês), Neon/Just Real Moms (1º ano ~R$ 16 mil)."""
mes = {"fraldas (8/dia x 30 x ~R$ 1)": 240, "leite em fórmula": 400, "farmácia e higiene": 150, "roupas (perde tudo rápido)": 100}
m = sum(mes.values())
enxoval = 3000  # berço, carrinho, bebê conforto, banheira
print("por mês:", m, "| 12 meses:", m * 12, "| + enxoval", enxoval, "=", m * 12 + enxoval)
print("amamentando (sem fórmula):", m - 400, "/mês")
print("fraldas no 1º ano:", 8 * 365)
