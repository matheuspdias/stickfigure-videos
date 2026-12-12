"""Contas do vídeo habitos-de-pobreza (custo por ano de 4 hábitos; valores ilustrativos redondos).
Remodelagem de @cash.metality ("hábitos de POBRESA", 895 mil views com 40,6 mil seguidores)."""
h = {"delivery 3x por semana (R$ 45)": 45 * 3 * 52,
     "rolê toda sexta pra acompanhar a turma (R$ 100)": 100 * 52,
     "celular novo todo ano em vez de a cada 3 (R$ 3.000)": 3000 - 1000,
     "assinaturas paradas (R$ 80/mês)": 80 * 12}
for k, v in h.items():
    print(k, v)
tot = sum(h.values())
im = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
print("total/ano", tot, "| por mês", round(tot / 12), "| investindo 10 anos: %.0f" % (tot / 12 * ((1 + im) ** 120 - 1) / im))
print("celular 3h/dia:", 3 * 365, "horas por ano")
