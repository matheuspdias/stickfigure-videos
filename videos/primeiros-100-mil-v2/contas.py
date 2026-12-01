# Remodelagem vertical nativa do corte "Quanto tempo leva pra juntar R$ 100 mil? (Parte 1 de 4)", ~700 mil views no TikTok.
# Juros atualizados: CDI ~13,65% a.a. em nov/2026; CDB 100% do CDI rende ~11,3% líquido a.a. (~0,9% ao mês).
r = 0.009
s = 0; m = 0; marks = []; vir = None; ano1 = None
while s < 1_000_000:
    m += 1; s = s * (1 + r) + 1000
    if m == 12: ano1 = s
    if vir is None and s * r >= 1000: vir = (m, s)
    while len(marks) < 5 and s >= 100000 * (len(marks) + 1): marks.append(m)
blocos = [marks[0]] + [marks[i] - marks[i - 1] for i in range(1, 5)]
print("meses por bloco de 100 mil:", blocos)
print(f"juros no 1º ano: {ano1-12000:.0f}; 100 mil rendem {100000*r:.0f}/mês")
print(f"virada: mês {vir[0]} ({vir[0]/12:.1f} anos), patrimônio {vir[1]:.0f}")
print(f"1 milhão: mês {m} ({m/12:.1f} anos); do bolso {m*1000}; juros {1_000_000-m*1000} ({(1_000_000-m*1000)/1e6:.0%})")
