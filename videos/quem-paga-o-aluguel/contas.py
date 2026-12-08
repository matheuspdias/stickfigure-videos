"""Contas do vídeo quem-paga-o-aluguel (ele R$ 5 mil, ela R$ 2 mil, aluguel R$ 1.800)."""
ele, ela, alug = 5000, 2000, 1800
print("meio a meio: cada", alug / 2, "| sobra ele", ele - alug / 2, "ela", ela - alug / 2,
      "| %% do salário: ele %.0f%% ela %.0f%%" % (100 * alug / 2 / ele, 100 * alug / 2 / ela))
pe = alug * ele / (ele + ela); pa = alug - pe
print("proporcional: ele %.0f ela %.0f | sobra ele %.0f ela %.0f | %% %.1f" % (pe, pa, ele - pe, ela - pa, 100 * alug / (ele + ela)))
print("ele paga tudo: sobra ele", ele - alug, "ela", ela)
