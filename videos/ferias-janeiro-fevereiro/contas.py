"""Contas do vídeo ferias-janeiro-fevereiro (versão 2027 do ferias-mes-seguinte, 156 mil views).
Salário R$ 3.000, férias de 30 dias em janeiro (pagas até 2 dias antes, ~30/12). INSS 2026 progressivo, IR zero até R$ 5 mil."""
def inss(s):
    faixas = [(1621.00, .075), (2902.84, .09), (4354.27, .12), (8475.55, .14)]
    t = a = 0
    for lim, al in faixas:
        if s > a:
            t += (min(s, lim) - a) * al
        a = lim
    return t
ferias = 3000 + 1000
print("férias bruto", ferias, "INSS", round(inss(ferias), 2), "líquido", round(ferias - inss(ferias), 2))  # 3.631
sal = 3000 - inss(3000)
print("salário de dezembro líquido", round(sal, 2))  # 2.751
print("total em ~1 semana", round(ferias - inss(ferias) + sal))  # ~6.383
print("fevereiro (salário de janeiro): ~0 (1 dia trabalhado se as férias forem de 1 a 30/01)")
