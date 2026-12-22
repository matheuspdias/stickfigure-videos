"""Contas e fontes do vídeo fgts-preso-2026 (pesquisa de 21/12/2026).
- Saque-aniversário: demitido sem justa causa saca só a multa de 40%; o saldo fica retido (Lei 13.932/2019, Caixa).
- 1ª liberação: demitidos de jan/2020 a fev/2025. 2ª (MP 1.331/2025, publicada em 23/12/2025): demitidos até a publicação.
- 3ª: EM ESTUDO. O ministro Luiz Marinho fará levantamento no início de 2027 e pode propor a Lula (imprensa, 16/12/2026).
  Abrangeria contratos encerrados de jan/2020 a dez/2026. Sem anúncio oficial nem calendário.
- Volta ao saque-rescisão: 1º dia do 25º mês após o pedido: dez/2026 + 25 = 1º/jan/2029."""
dep = 10000
print("multa", dep * .4)
m = 2026 * 12 + 11 + 25
print("volta vale em", m % 12 + 1, m // 12)
