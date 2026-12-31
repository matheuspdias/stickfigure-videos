"""Contas do vídeo guardando-e-devendo-cartao. R$ 4.000 guardados e R$ 3.000 no rotativo.
BC, novembro/2026 (divulgado em 28/12/2026): rotativo 452,4% a.a.; parcelado do cartão 190,0% a.a. CDI 13,65% a.a., IR de 17,5%. Sem IOF e multa.
Rotativo só vale 30 dias (depois, parcelamento); juros e encargos limitados a 100% da dívida (Lei 14.690/2023)."""
cdi = 1.1365 ** (1 / 12) - 1; r = 5.524 ** (1 / 12) - 1; p = 2.90 ** (1 / 12) - 1
a, b = 4000 * cdi * .825, 3000 * r
print("rende", a, "| rotativo", r, b, "| perde", b - a, "| parcelado a.m.", p)
