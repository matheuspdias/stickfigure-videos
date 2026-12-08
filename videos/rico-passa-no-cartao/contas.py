"""Contas do vídeo rico-passa-no-cartao (R$ 5 mil por mês no débito x no crédito pagando a fatura inteira).
Rotativo: 428,3% ao ano (BC, mar/2026). Lei 14.690/2023: juros e encargos do rotativo limitados a 100% da dívida."""
gasto = 5000
rende = gasto * 0.008          # ~1 mês a mais rendendo a ~0,8% (líquido)
cash = gasto * 0.01            # 1% de cashback
print("rendendo: %.0f/mês %.0f/ano | cashback: %.0f/mês %.0f/ano | total ano %.0f" % (rende, rende * 12, cash, cash * 12, (rende + cash) * 12))
am = (1 + 4.283) ** (1 / 12) - 1
print("rotativo ao mês: %.1f%% | 5000 em 1 mês vira %.0f (juros %.0f)" % (am * 100, gasto * (1 + am), gasto * am))
print("teto legal: dívida máxima", gasto * 2)
