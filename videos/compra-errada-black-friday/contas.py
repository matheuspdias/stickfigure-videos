# Compra errada na Black Friday (nov/2026). Termo de busca (lacuna TikTok): "como lidar com compra errada" (113 mi)
# Regra: art. 49 do CDC, 7 dias corridos a partir do recebimento, só compra fora do estabelecimento
# (internet, telefone, app). Devolução integral, inclusive frete; loja avisa o cartão para estornar.
# Loja física: sem direito de arrependimento; troca só por defeito ou política da loja.
preco, n = 3000, 12
parc = preco / n
usado = 2100            # celular seminovo ~70% do preço
perda = preco - usado
hora_min = 1621 / 220
print(f"parcela {parc:.0f}; Bruno vende por {usado}, perde {perda} = {perda/hora_min:.0f} h de quem ganha o mínimo")
