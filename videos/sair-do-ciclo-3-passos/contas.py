"""Contas do vídeo sair-do-ciclo-3-passos (checklist salvável, salário de R$ 3.000).
10% = R$ 300 por mês num CDB 100% CDI líquido (~0,92% a.m., Selic 13,75%)."""
im = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
s = 0
for m in range(1, 11):
    s = s * (1 + im) + 300
print("10 meses: R$ %.0f (aportado 3000)" % s)
