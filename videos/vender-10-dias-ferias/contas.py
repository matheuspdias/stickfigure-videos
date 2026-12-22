"""Contas do vídeo vender-10-dias-ferias. Salário R$ 3.000, valores brutos. CLT art. 143: até 1/3 das férias; pedido até
15 dias antes do término do período aquisitivo; no prazo, a empresa não pode recusar; e não pode obrigar."""
s = 3000; d = s / 30
f30 = s * 4 / 3
f20, ab = 20 * d * 4 / 3, 10 * d * 4 / 3
print("30 dias:", f30, "| 20 dias:", round(f20, 2), "+ vendidos:", round(ab, 2), "=", round(f20 + ab, 2))
print("salário dos 10 dias trabalhados:", 10 * d, "| total vendendo:", round(f20 + ab + 10 * d, 2), "| diferença:", 10 * d)
