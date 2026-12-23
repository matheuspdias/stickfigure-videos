"""Contas do vídeo demissao-volta-ferias (comentário de jaque.fer1 no pedir-demissao-janeiro). Valores brutos.
Salário R$ 3.000; férias de 04/01 a 02/02/2027 (30 dias, já pagas), volta em 03/02 e pede demissão; período aquisitivo novo
iniciado em 02/01/2027. CLT art. 487 §2: aviso não cumprido pode ser descontado; o aviso só conta depois das férias."""
s = 3000; d = s / 30
a = 4 * d + s / 12 + s / 12 * 4 / 3                 # 3 dias de jan + 1 de fev, 13º 1/12, férias 1/12 + 1/3
b = 34 * d + 2 * s / 12 + 2 * s / 12 * 4 / 3        # + 30 dias de aviso (até 05/03), 13º 2/12, férias 2/12 + 1/3
print("sai no dia:", round(a), "- aviso", s, "= 0 (", round(a - s), ")")   # 983
print("cumpre o aviso:", round(b))                                         # 4.567
