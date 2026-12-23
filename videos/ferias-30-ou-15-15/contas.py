"""Contas do vídeo ferias-30-ou-15-15 (comentário do Eliseu no vender-10-dias-ferias). Salário R$ 3.000, valores brutos.
CLT art. 134 §1: até 3 períodos, com concordância do empregado, um de no mínimo 14 dias e os outros de no mínimo 5;
§3: não pode começar nos 2 dias que antecedem feriado ou repouso semanal."""
s = 3000; d = s / 30
f = lambda n: n * d * 4 / 3
print("30 dias em janeiro:", f(30), "| fevereiro:", 0, "| julho normal:", s, "| soma:", f(30) + 0 + s)
print("15+15: jan", f(15), "| fev", 15 * d, "| jul", f(15), "| ago", 15 * d, "| soma:", 2 * (f(15) + 15 * d))
