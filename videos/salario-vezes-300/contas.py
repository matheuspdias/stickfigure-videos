# Remodelagem: "Pega o seu salário e multiplica por 93" (econormalizando, 10,6 mil curtidas, 6,6 mil salvamentos).
# Nossa versão: 5 contas com o salário líquido de R$ 3.000; o x300 é a regra dos 4% ao ano (dura com a inflação).
sal = 3000
r = 0.009
s, n = 0, 0
while s < sal * 6:
    s = s * (1 + r) + sal * 0.2; n += 1
print("reserva x6:", sal * 6, "| guardar x0,2:", sal * 0.2, "-> reserva em", n, "meses")
print("fixos /2:", sal / 2, "| hora /220:", round(sal / 220, 2), "-> R$100 =", round(100 / (sal / 220), 1), "h")
print("rendimento paga o salário:", round(sal / r), "| regra 4% a.a.:", sal * 12 / 0.04, "= x", sal * 12 / 0.04 / sal)
