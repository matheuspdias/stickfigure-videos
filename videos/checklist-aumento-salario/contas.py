# INSS 2026 (Portaria Interministerial MPS/MF 13/2026): 7,5% ate 1.621,00; 9% ate 2.902,84; 12% ate 4.354,27; 14% ate 8.475,55
F=[(1621.00,.075),(2902.84,.09),(4354.27,.12),(8475.55,.14)]
def inss(s):
    v=0;ant=0
    for teto,a in F:
        if s>ant: v+=(min(s,teto)-ant)*a
        ant=teto
    return v
for s in (3000,3500): print(s, round(inss(s),2), round(s-inss(s),2))
liq=(3500-inss(3500))-(3000-inss(3000)); print('aumento liquido',round(liq,2))   # 440
print('FGTS +', 500*.08)          # 40
print('metade', liq/2, 'ano', liq/2*12)  # 220 / 2640
print('celular 2600/12', round(2600/12,2))
