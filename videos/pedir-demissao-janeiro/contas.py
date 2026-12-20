"""Contas do vídeo pedir-demissao-janeiro. Salário R$ 3.000, pede demissão em 15/01/2027, período aquisitivo
iniciado em 15/07/2026 (sem férias vencidas). Valores brutos (antes de INSS/IR).
CLT art. 487 §2: empregado que não cumpre o aviso pode ter descontado o salário do período.
Pedido de demissão: sem saque do FGTS, sem multa de 40%, sem seguro-desemprego.
Acordo (art. 484-A): metade do aviso indenizado, multa de 20%, saque de 80% do FGTS, sem seguro."""
s = 3000
saldo = s / 30 * 15                 # 1.500
dec = s / 12 * 1                    # 250 (15 dias de janeiro contam 1/12)
fer = s / 12 * 6 * 4 / 3            # 2.000 (6/12 + 1/3)
tot = saldo + dec + fer
print("sem cumprir:", saldo, dec, fer, "total", tot, "- aviso", s, "=", tot - s)   # 3.750 - 3.000 = 750
# cumprindo: sai 14/02 -> saldo 14 dias + 13º 1/12 (jan) + férias 7/12 + 1/3; e recebe o salário de janeiro
resc = s / 30 * 14 + s / 12 + s / 12 * 7 * 4 / 3
print("cumprindo: rescisão", round(resc, 2), "+ salário de janeiro", s)            # ~3.983
