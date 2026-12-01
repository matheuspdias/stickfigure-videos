# Remodelagem: "POV: Você largou a CLT pra virar motoboy de farmácia e faturou R$ 4.368 no primeiro mês" (O Conselheiro Oculto, 19,4 mil curtidas)
sal = 2000
inss = 1621 * 0.075 + (sal - 1621) * 0.09      # tabela 2026
vt = 0.06 * sal
liq = sal - inss - vt
escond = sal / 12 + sal / 3 / 12 + 0.08 * sal * (13 + 1 / 3) / 12   # 13º + terço de férias + FGTS, por mês
print(f"CLT: INSS {inss:.0f}, VT {vt:.0f}, líquido {liq:.0f}, benefícios/mês {escond:.0f}, total {liq+escond:.0f}")
fat = 4368
km = 150 * 26
gas = km / 40 * 6.47
manut = 0.10 * km
mei = 82
cel = 60
sobra = fat - gas - manut - mei - cel
print(f"Moto: {km} km, gasolina {gas:.0f}, manutenção {manut:.0f}, MEI {mei}, celular {cel}, sobra {sobra:.0f}; diferença {sobra-(liq+escond):.0f}")
