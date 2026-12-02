# Remodelagem: "3 jeitos de juntar dinheiro mesmo ganhando salário mínimo" (Red, 43,7 mil curtidas)
sal = 1621; inss = sal * 0.075; liq = sal - inss
dez = round(liq * 0.10 / 10) * 10      # 10% no dia que cai
extra = 300
r = 0.009
fv = (dez + extra) * ((1 + r) ** 12 - 1) / r
meio13 = round(liq / 2 / 10) * 10
meioterco = round(liq / 3 / 2 / 10) * 10
print(f"líquido {liq:.2f}; 10% = {dez}; extra {extra}; 12 meses rendendo: {fv:.0f}; metade 13º {meio13}; metade 1/3 férias {meioterco}; total {fv+meio13+meioterco:.0f}")
print(f"só os 10%: {dez*((1+r)**12-1)/r:.0f}")
