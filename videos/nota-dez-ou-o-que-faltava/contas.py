"""Contas do vídeo nota-dez-ou-o-que-faltava (exemplo ilustrativo, valores redondos).
Bruno (nota dez): entra numa empresa aos 22 com R$ 4.000; ~2% acima da inflação por ano -> aos 30.
Lucas (o que faltava): perde R$ 8 mil e R$ 12 mil em duas tentativas; aos 30 tira R$ 9.000/mês do próprio negócio."""
b = 4000 * 1.02 ** 8
print("Bruno aos 30: R$ %.0f/mês (em dinheiro de hoje)" % b)
print("Lucas: prejuízo total", 8000 + 12000, "| aos 30 tira 9000/mês; diferença %.0f/mês" % (9000 - b))
