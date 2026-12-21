"""Contas do vídeo trabalhar-no-natal. Feriados nacionais: 25/12 e 01/01 (Lei 662/1949); 24 e 31/12 são dias comuns
no setor privado. Feriado trabalhado sem folga compensatória: em dobro, sem prejuízo do dia que já está no salário
mensal (Lei 605/1949, Súmula 146 do TST). 12x36: art. 59-A da CLT considera o feriado compensado, mas há
entendimento contrário (Súmula 444) e convenções melhores -> no vídeo, "em geral" + "confere a convenção"."""
dia = 3000 / 30
print("dia", dia, "| 1 feriado: +", 2 * dia, "| 2 feriados: +", 4 * dia, "| fevereiro/janeiro: 3.000 ->", 3000 + 2 * dia)
mini = 1621 / 30
print("mínimo: dia", round(mini, 2), "| 1 feriado: +", round(2 * mini, 2))   # 54,03 / 108,07
