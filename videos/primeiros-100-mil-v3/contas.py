"""Contas do vídeo primeiros-100-mil-v3 (remodelagem do nosso vídeo de 748 mil views, com taxas de dez/2026).
Selic 13,75% (Copom 04/11/2026) -> CDI ~13,65%; CDB 100% CDI com IR 15% -> ~11,6% a.a. líquido (~0,92% a.m.).
Inflação: IPCA 12 meses 4,63% (out/2026) -> 4,6% a.a. Juro real ~6,7% a.a."""
cdi, ir, inf = 0.1365, 0.15, 0.046
liq = cdi * (1 - ir)
im = (1 + liq) ** (1 / 12) - 1
print("líquido %.2f%% a.a. = %.3f%% a.m." % (liq * 100, im * 100))
s = m = 0
s12 = None
prev = 0
for alvo in (100e3, 200e3, 300e3, 1e6):
    while s < alvo:
        s = s * (1 + im) + 1000; m += 1
        if m == 12: s12 = s
    print("%7d: mês %d (%d a %d m), +%d meses | hoje vale %.0f | aportado %d" % (alvo, m, m // 12, m % 12, m - prev, alvo / (1 + inf) ** (m / 12), 1000 * m))
    prev = m
print("fim do 1º ano: %.0f (juros %.0f)" % (s12, s12 - 12000))
print("1º mês rende %.2f | 2º mês rende %.2f" % (1000 * im, (1000 * (1 + im) + 1000) * im))
print("100 mil rendem/mês: %.0f | virada (juros = 1000): %.0f" % (100e3 * im, 1000 / im))
s = m = 0
while s * im < 1000: s = s * (1 + im) + 1000; m += 1
print("virada no mês", m, "(%d a %d m)" % (m // 12, m % 12))
r = (1 + liq) / (1 + inf) - 1; rm = (1 + r) ** (1 / 12) - 1
s = m = 0
while s < 1e6: s = s * (1 + rm) + 1000; m += 1
print("juro real %.2f%% a.a. | milhão de verdade (aporte corrigido): mês %d (%d a %d m)" % (r * 100, m, m // 12, m % 12))
