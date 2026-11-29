# Como calcular o valor da conta de luz (lacuna do Search Insights, Educação: "como calcular o valor da conta", 4,2 mi)
# Tarifa: Aneel projeta B1 residencial ~R$ 851/MWh sem tributos em dez/2026; com ICMS/PIS/COFINS fica perto de R$ 1,00/kWh (média, varia por estado).
# Ar 12.000 BTU convencional ~1,2 kW; inverter ~0,7 kW em média depois de atingir a temperatura (estimativas típicas).
TAR = 1.00
def kwh(kw, h, dias=30): return kw * h * dias
conv = kwh(1.2, 8); inv = kwh(0.7, 8)
print(f"convencional {conv:.0f} kWh = R$ {conv*TAR:.0f}/mês; inverter {inv:.0f} kWh = R$ {inv*TAR:.0f}/mês; diferença ano R$ {(conv-inv)*12*TAR:.0f}")
chuveiro = 5.5 * (10/60) * 4 * 30
print(f"chuveiro 5.500 W, 10 min, 4 pessoas: {chuveiro:.0f} kWh = R$ {chuveiro*TAR:.0f}; geladeira ~40 kWh = R$ 40")
