"""Contas do vídeo aluguel-vs-financiamento (formato luta com placar, 4 rounds).
Apê de R$ 300 mil; entrada 25% (R$ 75 mil); financia R$ 225 mil em 30 anos, Price, 10,5% a.a. -> parcela ~R$ 1.979.
Aluguel em SP ~ igual à parcela (Matheus): R$ 2.000 + mesmo condomínio (R$ 500). Inflação 4,6% a.a. reajusta o aluguel
e valoriza o imóvel. Inquilino investe a entrada em CDB 100% CDI líquido (~11,6% a.a.) e tira dali a diferença do aluguel."""
P, ent = 300000, 75000
fin = P - ent
im = 1.105 ** (1 / 12) - 1
n = 360
pmt = fin * im / (1 - (1 + im) ** -n)
inf = 0.046
cdb = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
inv, bal, rent, tot_rent, zero = ent, fin, 2000.0, 0, None
for m in range(1, n + 1):
    inv = inv * (1 + cdb) + (pmt - rent); tot_rent += rent
    if inv <= 0 and zero is None: zero = m
    bal = bal * (1 + im) - pmt
    if m % 12 == 0: rent *= 1 + inf
    if m in (120, 360):
        print("%d anos: aluguel R$ %.0f | comprador patrimônio R$ %.0f" % (m // 12, rent, P * (1 + inf) ** (m / 12) - max(bal, 0)))
print("parcela R$ %.0f | total pago R$ %.0f | juros R$ %.0f" % (pmt, pmt * n, pmt * n - fin))
print("entrada investida acaba no mês %d (%.1f anos) | total de aluguel em 30 anos R$ %.0f" % (zero, zero / 12, tot_rent))
