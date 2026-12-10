"""Contas do vídeo ninguem-quer-pagar-o-preco (roteiro do Matheus, estilo escuro).
CDB 100% do CDI líquido ~0,92% a.m. (Selic 13,75%). Habilidade: R$ 50/h, 2 h por dia útil, 22 dias."""
im = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
s = m = 0
while s < 100000:
    s = s * (1 + im) + 1500; m += 1
print("R$ 1.500/mês até 100 mil: %d meses = %d anos e %d meses" % (m, m // 12, m % 12))
print("habilidade: R$", 50 * 2 * 22, "por mês")
