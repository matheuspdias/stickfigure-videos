"""Contas do vídeo decimo-terceiro-cai-hoje (postado sexta 18/12/2026, prazo da 2ª parcela antecipado:
20/12/2026 é domingo). INSS 2026 progressivo sobre o 13º inteiro, descontado só na 2ª parcela.
IR zero até R$ 5 mil em 2026 (Lei 15.270/2025)."""
def inss(s):
    faixas = [(1621.00, .075), (2902.84, .09), (4354.27, .12), (8475.55, .14)]
    t = a = 0
    for lim, al in faixas:
        if s > a:
            t += (min(s, lim) - a) * al
        a = lim
    return t
for s in (1621, 3000, 5000):
    print(s, "1ª", s / 2, "2ª", round(s / 2 - inss(s), 2), "INSS", round(inss(s), 2))
# 1621: 810,50 / 688,92 ; 3000: 1.500 / 1.251,40 ; 5000: 2.500 / 1.998,49
