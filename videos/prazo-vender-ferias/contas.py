"""Contas do vídeo prazo-vender-ferias (resposta ao Tiago no vender-10-dias-ferias).
CLT art. 143 §1: abono requerido até 15 dias antes do término do período aquisitivo; §2: em férias coletivas, depende de
acordo coletivo. Abono sem INSS nem IR."""
from datetime import date, timedelta
for adm in (date(2026, 3, 10),):
    fim = date(adm.year + 1, adm.month, adm.day) - timedelta(days=1)
    print("admissão", adm, "| fim do período", fim, "| pedir até", fim - timedelta(days=15))
print("10 dias vendidos:", round(3000 / 30 * 10 * 4 / 3, 2))
