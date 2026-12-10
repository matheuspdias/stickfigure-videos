"""Contas do vídeo cdi-ou-dividendos (R$ 10 mil, 1 ano e 10 anos).
CDI: Selic 13,75% -> CDI ~13,65%, IR 15% -> ~11,6% a.a. líquido.
Dividendos: 8% ao ano, isentos para o pequeno investidor (retenção só acima de R$ 50 mil/mês da mesma empresa, Lei 15.270/2025).
Cenários de 10 anos (reinvestindo): cresce 6% ao ano; parada (0%); vai mal (preço -8% ao ano, dividendo cai pela metade)."""
v = 10000
cdi = 0.1365 * 0.85
print("1 ano: CDI %.0f | dividendos %.0f" % (v * cdi, v * 0.08))
print("10 anos CDI: %.0f" % (v * (1 + cdi) ** 10))
print("cresce 6%%: %.0f" % (v * (1.08 * 1.06) ** 10))
print("parada: %.0f" % (v * 1.08 ** 10))
print("vai mal: %.0f" % (v * (1.04 * 0.92) ** 10))
