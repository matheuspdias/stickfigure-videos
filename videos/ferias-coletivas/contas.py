"""Contas do vídeo ferias-coletivas (resposta aos comentários de Joana/Vanessa no ferias-janeiro-fevereiro).
Exemplo: salário R$ 3.000 (diária 100), empresa parada de 19/12 a 04/01 = 17 dias (13 em dezembro, 4 em janeiro).
Valores brutos. CLT arts. 139-141: férias coletivas pagas até 2 dias antes; quem tem menos de 12 meses tira
proporcional, e os dias que sobrarem viram licença remunerada (não pode descontar)."""
d = 3000 / 30
ferias = 17 * d * 4 / 3
print("férias 17 dias + 1/3:", round(ferias, 2))          # 2266,67
print("salário de dezembro (18 dias):", 18 * d)           # 1800
print("salário de janeiro (27 dias):", 27 * d)            # 2700
print("normal no período:", 3000 * 2, "| recebido:", round(ferias + 1800 + 2700, 2))  # 6000 x 6766,67
