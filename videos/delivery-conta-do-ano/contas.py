# exemplo: pedido R$ 50, 3x/semana; taxa de entrega + servico estimada em ~R$ 10 (estimativa, narracao diz "uns")
p=50; n=3; sem=52
print('semana',p*n,'mes',round(p*n*sem/12),'ano',p*n*sem)      # 150 / 650 / 7800
print('pedidos/ano',n*sem,'taxa ano',10*n*sem)                  # 156 / 1560 (salario minimo 2026 = 1621)
print('troca 1 pedido por prato de 15:', (p-15)*sem)            # 1820
