"""Contas do vídeo mudar-de-cidade-1500 (comentário de wilmaribeiro88). INSS 2026; IR zero até R$ 5 mil. Custos são exemplos."""
def liq(s):
    t = a = 0
    for lim, al in ((1621, .075), (2902.84, .09), (4354.27, .12), (8475.55, .14)):
        t += max(0, min(s, lim) - a) * al; a = lim
    return s - t
d = liq(4500) - liq(3000); g = 700 + 200 + 250
print("aumento líquido", d, "| gasto a mais", g, "| sobra", d - g, "| meses pra pagar 4.000:", 4000 / (d - g))
