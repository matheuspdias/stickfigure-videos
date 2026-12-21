"""Contas do vídeo pis-2027 (abono salarial pago em 2027, ano-base 2025).
Limite: média de até R$ 2.873,87/mês em 2025 (antes: 2 mínimos; agora só corrigido pelo INPC, EC de 2024).
2 mínimos em 2025 = 2 x 1.518 = 3.036. Valor: até 1 mínimo de 2027 (R$ 1.743, decreto previsto até o Natal),
1/12 por mês trabalhado. Pagamento previsto a partir de 15/02/2027, pelo mês de aniversário (calendário oficial
ainda não publicado em 21/12/2026). Meta: até 2035, só quem ganha até 1,5 mínimo."""
lim, dois = 2873.87, 2 * 1518
print("faixa que perdeu:", lim, "a", dois)
print("por mês trabalhado:", round(1743 / 12, 2))   # 145,25
