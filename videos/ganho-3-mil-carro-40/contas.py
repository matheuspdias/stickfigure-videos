"""Contas do vídeo ganho-3-mil-carro-40. Juro médio de veículos PF: 1,96% a.m. (Banco Central, set/2026).
Custos mensais são exemplos: gasolina 500, seguro 200, IPVA 4% (SP) / 12, oficina 150. IOF e tarifas fora."""
i, n, pv, liq = 0.0196, 48, 32000, 2751.4
p = pv * i / (1 - (1 + i) ** -n)
tot = p + 500 + 200 + 1600 / 12 + 150
print("parcela", p, "| sobra só com a parcela", liq - p, "| custo", tot, tot / liq, "| sobra", liq - tot, "| preço final", 8000 + p * n)
b = 500 + 120 + 600 / 12 + 200
print("carro de 15 mil à vista:", b, b / liq)
