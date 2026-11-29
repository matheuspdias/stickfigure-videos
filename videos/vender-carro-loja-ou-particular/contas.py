# Vender o carro pra loja ou pra particular (lacuna do Search Insights, Sugerido: "informações sobre revendas de automóveis", 1,56 mi)
# Loja costuma pagar abaixo da FIPE (revisão, pátio, margem); particular chega perto da FIPE, mas leva tempo e tem risco de golpe.
FIPE = 60000
loja = 0.80 * FIPE
particular = 57000 - 100   # anunciou 58 mil, vendeu 57 mil, ~R$ 100 de anúncio
print(f"Ana (loja): {loja:.0f} ({loja/FIPE:.0%} da FIPE); Bruno (particular): {particular:.0f}; diferença {particular-loja:.0f}")
