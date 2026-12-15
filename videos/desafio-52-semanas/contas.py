"""Contas do vídeo desafio-52-semanas (remodel de @habito.financeiro "juntar R$ 7.000 em 2027").
Semana n guarda 5*n. CDB 100% CDI líquido ~11,6% a.a. (CDI 13,65%, IR 15%), capitalização semanal."""
r = 1.1160 ** (1 / 52) - 1
a = [5 * n for n in range(1, 53)]
def fv(seq):
    s = 0
    for d in seq:
        s = s * (1 + r) + d
    return s
print("total aportado", sum(a))          # 6890
print("janeiro (4 sem)", sum(a[:4]))     # 50
print("semana 26", a[25])                # 130
print("normal", round(fv(a)))            # ~7144
print("ao contrário", round(fv(a[::-1])))  # ~7405
