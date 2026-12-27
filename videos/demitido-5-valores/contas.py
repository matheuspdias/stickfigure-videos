"""Contas do vídeo demitido-5-valores. Salário R$ 3.000, valores brutos. Entrou em 16/01/2025, demitido sem justa causa em 15/01/2027,
aviso indenizado, férias do 1º ano já tiradas e as do 2º não. Lei 12.506/2011 (3 dias por ano), OJ 82 SDI-1 (aviso projeta),
CLT art. 477 §6 e §8 (10 dias; multa de 1 salário), Lei 8.036 art. 18 (40%)."""
from datetime import date, timedelta
s = 3000; d = s / 30
fim = date(2027, 1, 15); av = 30 + 3 * 2; proj = fim + timedelta(days=av)
saldo = 15 * d; aviso = av * d; dec = 2 * s / 12; venc = s * 4 / 3; prop = s / 12 * 4 / 3; multa = 6000 * 0.4
print("projeção", proj, "| saldo", saldo, "| aviso", aviso, "| 13º 2/12", dec, "| férias", venc, "+", round(prop, 2), "| multa", multa)
print("total", round(saldo + aviso + dec + venc + prop + multa, 2))
print("FGTS depositado em 2 anos (24 salários + 2 13ºs + terço):", 0.08 * (24 * s + 2 * s + s / 3), "-> no vídeo, 'se depositou 6 mil'")
