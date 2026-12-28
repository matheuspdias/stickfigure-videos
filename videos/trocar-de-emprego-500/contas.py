"""Contas do vídeo trocar-de-emprego-500. INSS 2026; IR zero até R$ 5 mil. Vale de R$ 700 é exemplo."""
def inss(s):
    t = a = 0
    for lim, al in ((1621, .075), (2902.84, .09), (4354.27, .12), (8475.55, .14)):
        t += max(0, min(s, lim) - a) * al; a = lim
    return t
liq = lambda s: s - inss(s)
print("atual", liq(3000), "+700 =", liq(3000) + 700, "| novo", liq(3500), "| aumento líquido", liq(3500) - liq(3000), "| diferença", liq(3500) - liq(3000) - 700)
print("empate: 3.800 ->", liq(3800))
print("no ano, com 13º e terço de férias a mais:", 12 * (liq(3500) - liq(3000) - 700) + 440 + 440 / 3, "-> não citar 3.120")
