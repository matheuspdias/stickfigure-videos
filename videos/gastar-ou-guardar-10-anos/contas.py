"""Contas do vídeo gastar-ou-guardar-10-anos (comentário no guardar-300-por-mes). R$ 300 por mês, 10 anos, 10% a.a. líquido (estimativa),
depósito no começo do mês, sem descontar a inflação. IBGE, Tábua de Mortalidade 2025: aos 40 anos, expectativa de mais 40 anos."""
i = 1.10 ** (1 / 12) - 1
def fv(p):
    s = 0
    for _ in range(120): s = (s + p) * (1 + i)
    return s
print("gasta tudo:", 300 * 120, "| guarda tudo:", fv(300), "| metade: gastou", 150 * 120, "e tem", fv(150))
