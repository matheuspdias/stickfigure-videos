"""Contas do pix-parcelado-quanto-custa (pesquisadas em 28/11/2026).
Fontes: Diário do Comércio/Folhapress 09/03/2026 (Inter e C6 a partir de 3,99% a.m.; BC desistiu de regular em dez/2025 e vetou o nome
"Pix parcelado"; IOF incide); Serasa citando Agência Brasil (juros ~5% a.m., CET ~8% a.m.); rotativo 451,7% a.a. (BC set/2026)."""


def pmt(p, i, n):
    return p * i / (1 - (1 + i) ** -n)


for p, i in [(1000, .04), (1000, .05), (1000, .08), (900, .05)]:
    x = pmt(p, i, 12)
    print(p, i, round(x, 2), round(12 * x, 2))
# 1000 4% -> 106,55 / 1.278,63 ; 5% -> 112,83 / 1.353,90 ; 8% -> 132,70 / 1.592,34 ; 900 a 5% -> 101,54 / 1.218,51
# cartão 12x sem juros: 1.000 (83,33/mês) -> desconto de 10% no Pix parcelado custa 218,51 a mais
print("rotativo ao mês: %.1f%%" % (((1 + 4.517) ** (1 / 12) - 1) * 100))
