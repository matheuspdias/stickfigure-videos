"""Contas do vídeo salario-minimo-2027. Fontes: MPO confirmou R$ 1.743 a partir de 01/01/2027 (11/12/2026);
cálculo = 1.621 x (1 + INPC 4,89%) x (1 + 2,5%) = 1.742,77 -> 1.743. INSS 7,5% na 1ª faixa (até 1 mínimo).
1º salário com o valor novo: o de janeiro, pago até o 5º dia útil de fevereiro (05/02/2027, sexta)."""
old, new, inpc = 1621, 1743, 0.0489
print("aumento bruto", new - old)                                   # 122
print("líquido 2026", round(old * 0.925, 2), "2027", round(new * 0.925, 2), "dif", round((new - old) * 0.925, 2))  # ~113
print("só inflação", round(old * inpc, 2), "| ganho real", round(new - old * (1 + inpc), 2))  # ~79 / ~43
print("DAS MEI (5% do mínimo)", round(old * .05, 2), "->", round(new * .05, 2))
