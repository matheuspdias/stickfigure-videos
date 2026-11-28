"""Contas do checklist-fatura-black-friday (conferidas em 28/11/2026)."""
fone, air, cel, gar = 300 / 3, 600 / 6, 2000 / 10, 200 / 10
total = fone + air + cel
print("por mês:", total, "| sem garantia:", total - gar)  # 400 -> 380
# 1ª parcela em dez/2026: fone dez-fev, air fryer dez-mai, celular dez-set
print("a partir de março:", air + cel - gar, "| a partir de junho:", cel - gar)  # 280, 180
# rotativo: 451,7% a.a. (BC, set/2026) -> ao mês
i = (1 + 4.517) ** (1 / 12) - 1
print("rotativo ao mês: %.1f%%" % (i * 100), "| R$ 1.000 em 30 dias:", round(1000 * (1 + i)))  # ~15%, ~1.150
# CDC art. 49: arrependimento em 7 dias da compra fora do estabelecimento (conta do recebimento)
# Serasa Experian (29/10/2026): +66% dos propensos a comprar na Black Friday preferem crédito parcelado
