"""Contas do vídeo vender-30-dias-ferias. Salário R$ 3.000, valores brutos.
CLT art. 143 (só 1/3 vira abono) e art. 137 (dobro); TRT-MG 2ª Turma (26/04/2012): passar do limite torna a conversão nula, com dobro;
TST 6ª Turma (Fundac): trabalhar nas férias gera dobro + 1/3. Prazo: 2 anos após a saída (CF art. 7 XXIX; CLT art. 149)."""
s = 3000; f = s * 4 / 3
print("vende 10:", f + s / 3, "| trabalha os 30, por fora:", f + s, "| se a Justiça mandar pagar de novo:", f + s + f, "| diferença:", f)
