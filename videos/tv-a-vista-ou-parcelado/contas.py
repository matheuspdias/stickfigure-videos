"""Contas do vídeo tv-a-vista-ou-parcelado (TV de R$ 3.000, três jeitos de pagar)."""
preco = 3000
pix = preco * 0.90                      # 10% de desconto no Pix
parc = preco / 10                       # 10x "sem juros"


def taxa_implicita(pv, pmt, n):
    lo, hi = 0.0, 0.2
    for _ in range(100):
        i = (lo + hi) / 2
        v = pmt * (1 - (1 + i) ** -n) / i
        lo, hi = (i, hi) if v > pv else (lo, i)
    return i


i10 = taxa_implicita(pix, parc, 10)
print("Pix:", pix, "| 10x de", parc, "| juro escondido no 'sem juros': %.2f%% ao mês" % (i10 * 100))
# crediário da loja: 18x com 4,5% ao mês sobre o preço cheio
j, n = 0.045, 18
pmt = preco * j / (1 - (1 + j) ** -n)
print("crediário 18x de %.2f = total %.0f (a mais que o Pix: %.0f)" % (pmt, pmt * n, pmt * n - pix))
# deixar o dinheiro rendendo 0,8% ao mês e pagar as 10 parcelas
s = preco
for m in range(10):
    s = s * 1.008 - parc
print("deixando 3000 rendendo e pagando 10x: sobra %.0f (vs economia do Pix: %.0f)" % (s, preco - pix))
print("juntar 300/mês rendendo até 2700: meses =", next(m for m in range(1, 20) if 300 * ((1.008 ** m - 1) / 0.008) >= pix))
