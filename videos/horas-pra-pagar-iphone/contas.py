# Quantas horas de trabalho pra pagar um iPhone 18 Pro (nov/2026)
# iPhone 18 Pro 256 GB: R$ 11.999 no Brasil, US$ 1.199 nos EUA (preços oficiais Apple, set/2026)
# Salário mínimo 2026: R$ 1.621 (220 h/mês CLT). Rendimento médio IBGE 2º tri 2026: R$ 3.738.
# Mínimo federal dos EUA: US$ 7,25/h (muitos estados pagam mais).
P_BR, P_US = 11999, 1199
for nome, sal in (("mínimo", 1621), ("média", 3738)):
    h = sal / 220
    horas = P_BR / h
    print(f"{nome}: R$ {h:.2f}/h -> {horas:.0f} h = {P_BR/sal:.1f} salários")
h_us = P_US / 7.25
print(f"EUA mínimo federal: {h_us:.0f} h ({h_us/40:.1f} semanas de 40 h)")
print(f"razão: {(P_BR/(1621/220))/h_us:.1f}x")
