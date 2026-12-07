"""Contas do vídeo sociedade-com-amigo (marmita com R$ 3 mil de cada um)."""
cada = 3000
total = 2 * cada
equip = {"freezer": 2200, "panelas e fogão industrial": 1300}
estoque = 1500
divulg = 1000
print("investimento:", sum(equip.values()), "+ estoque", estoque, "+ divulgação", divulg, "=", sum(equip.values()) + estoque + divulg, "de", total)
preco, custo, por_dia, dias = 20, 9, 15, 22
lucro = (preco - custo) * por_dia * dias
print("lucro por marmita", preco - custo, "| mês", lucro)
fica = 0.2 * lucro
print("20% fica no negócio:", round(fica), "| cada sócio:", round((lucro - fica) / 2))
print("sozinho com 3000: só equipamento, sobra", cada - sum(equip.values()))
