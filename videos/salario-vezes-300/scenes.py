"""Pega o seu salário e multiplica por 300. Só TikTok: vertical 1080x1920, ~75,4 s, ESTILO CADERNO, com O Consultor.
Remodelagem de vídeo fora da curva (econormalizando, "multiplica por 93", 10,6 mil curtidas e 6,6 mil salvamentos).
5 contas com o salário líquido de R$ 3.000. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(2.26, "tum"), (15.4, "soft_ding"), (52.7, "tum"), (70.4, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=reais):
    v = v0 if t < t0 else v0 + (v1 - v0) * ease_io(prog(t, t0, d))
    text(c, fmt(v), x, y, size, MARKER, col)


def chip(c):
    """o salário num cartão, centrado em (0,0)"""
    rrect(c, -190, -60, 380, 120, 20); fs(c, LGREEN, 6)
    text(c, "R$ 3.000", 0, 4, 76, MARKER, GREEN)


def conta(c, t, t0, num, op, op_t):
    """cabeçalho de cada conta: número da conta + salário + operação"""
    show(c, t, t0, CX, 250, lambda c: ribbon(c, "%dª CONTA" % num, NAVY, 60), anim="stamp")
    show(c, t, t0 + 0.1, 330, 430, sc(chip, s=0.8), anim="pop")
    show(c, t, op_t, 720, 430, MM(op, 110, GOLD), anim="stamp")


def hero_r(c, t, poses, exprs):
    hero(c, t, 870, FY, 0.42, poses, exprs, look=-0.6)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 10.6  gancho: o salário x 300
    floor(c)
    show(c, t, -1.0, CX, 230, M("PEGA O SEU SALÁRIO", 66, NAVY), anim="stamp")
    show(c, t, -1.0, 330, 420, sc(chip, s=0.9), anim="pop")
    show(c, t, 0.3, 720, 420, MM("× 300", 120, GOLD), anim="stamp")
    show(c, t, 2.26, CX, 600, MM("= R$ ???", 110, RED), anim="stamp")
    show(c, t, 3.3, CX, 740, T("é o que você precisa ter investido", 46, DGRAY), anim="up")
    show(c, t, 5.6, CX, 830, lambda c: hl(c, "pra nunca mais depender do trabalho", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    show(c, t, 8.06, CX, 970, lambda c: hl(c, "mas antes: + 4 contas", 0, 0, 56, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (2.26, "head"), (8.06, "finger_up")], [(0, "neutral"), (2.26, "shocked"), (8.06, "confident")])


def s02(c, t):  # 10.6 - 13.5  o exemplo
    floor(c)
    show(c, t, 10.7, CX, 400, T("exemplo:", 60, DGRAY), anim="up")
    show(c, t, 11.2, CX, 560, sc(chip, s=1.3), anim="pop")
    show(c, t, 12.9, CX, 720, MM("líquido", 70, NAVY), anim="stamp")
    hero_r(c, t, [(0, "present_l")], [(0, "neutral")])


def s03(c, t):  # 13.5 - 20.1  x 6: reserva de emergência
    floor(c)
    conta(c, t, 13.55, 1, "× 6", 14.3)
    if t > 15.2:
        contador(c, t, 15.4, 0.8, 3000, 18000, CX, 640, 120, GREEN)
    show(c, t, 16.4, CX, 780, lambda c: hl(c, "reserva de emergência", 0, 0, 58, LYELLOW), anim="stamp")
    show(c, t, 18.1, CX, 880, T("6 meses de vida sem salário", 50, DGRAY), anim="up")
    hero_r(c, t, [(0, "present_l"), (16.4, "thumb")], [(0, "neutral"), (16.4, "happy")])


def s04(c, t):  # 20.1 - 30.9  x 0,2: quanto guardar
    floor(c)
    conta(c, t, 20.15, 2, "× 0,2", 21.0)
    show(c, t, 22.8, CX, 640, MM("R$ 600/mês", 110, GREEN), anim="stamp")
    show(c, t, 24.3, CX, 770, lambda c: hl(c, "é quanto guardar", 0, 0, 58, LYELLOW), anim="stamp")
    show(c, t, 26.9, 300, 960, sc(calendar, "27", NAVY, 80), anim="pop")
    show(c, t, 27.9, 400, 930, L("reserva pronta em", 44, DGRAY), anim="up")
    show(c, t, 29.1, 400, 1000, L("~2 anos e 3 meses", 54, NAVY, MARKER), anim="left", d=0.3)
    hero_r(c, t, [(0, "present_l")], [(0, "neutral")])


def s05(c, t):  # 30.9 - 41.5  / 2: gastos fixos
    floor(c)
    conta(c, t, 30.95, 3, "÷ 2", 31.7)
    show(c, t, 32.9, CX, 640, MM("R$ 1.500", 120, NAVY), anim="stamp")
    show(c, t, 34.3, CX, 770, lambda c: hl(c, "máximo pros gastos fixos", 0, 0, 54, LYELLOW), anim="stamp")
    for i, (t0, s) in enumerate(((36.3, "aluguel"), (37.1, "luz"), (37.8, "água"), (38.5, "internet"))):
        show(c, t, t0, 170 + i * 175, 880, T(s, 44, DGRAY), anim="up")
    show(c, t, 39.4, CX, 1000, lambda c: hl(c, "passou disso, o mês aperta", 0, 0, 50, PINKISH, RED), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (39.4, "head")], [(0, "neutral"), (39.4, "worried")])


def s06(c, t):  # 41.5 - 51.5  / 220: sua hora
    floor(c)
    conta(c, t, 41.55, 4, "÷ 220", 42.3)
    show(c, t, 44.0, CX, 640, MM("R$ 13,64", 120, NAVY), anim="stamp")
    show(c, t, 46.2, CX, 770, lambda c: hl(c, "é quanto vale a sua hora", 0, 0, 54, LYELLOW), anim="stamp")
    show(c, t, 47.8, 260, 960, sc(clock, t), anim="pop")
    show(c, t, 48.1, 380, 920, L("compra de R$ 100", 48, INK), anim="up")
    show(c, t, 49.6, 380, 1000, L("= 7 horas da sua vida", 54, RED, MARKER), anim="left", d=0.3)
    hero_r(c, t, [(0, "present_l"), (49.6, "head")], [(0, "neutral"), (49.6, "shocked")])


def s07(c, t):  # 51.5 - 62.7  x 300 e o rendimento
    floor(c)
    show(c, t, 51.55, CX, 250, lambda c: ribbon(c, "E O × 300?", GOLD, 60), anim="stamp")
    show(c, t, 51.6, 330, 430, sc(chip, s=0.8), anim="pop")
    show(c, t, 51.7, 720, 430, MM("× 300", 110, GOLD), anim="stamp")
    if t > 52.5:
        contador(c, t, 52.7, 1.0, 3000, 900000, CX, 620, 110, GREEN)
    show(c, t, 54.2, CX, 760, T("CDB rende ~0,9% ao mês, sem imposto", 44, DGRAY), anim="up")
    show(c, t, 59.1, 140, 880, L("com R$ 333 mil,", 52, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 60.8, 140, 960, L("o rendimento já paga R$ 3 mil", 48, GREEN, MARKER), anim="left", d=0.3)
    hero_r(c, t, [(0, "present_l"), (61.5, "think")], [(0, "neutral"), (61.5, "think")])


def s08(c, t):  # 62.7 - 72.7  a inflação e a regra dos 4%
    floor(c)
    show(c, t, 62.75, CX, 250, lambda c: ribbon(c, "MAS A INFLAÇÃO COME", RED, 56), anim="stamp")
    if t > 63.5:
        k = ease_out(prog(t, 63.5, 1.5))
        v = 3000 / 1.05 ** (10 * k)
        text(c, "R$ 3.000 de hoje", CX, 420, 54, MARKER, NAVY)
        text(c, "valem " + reais(v) + " em 10 anos", CX, 500, 46, HAND, RED)
    show(c, t, 65.1, CX, 640, T("pra durar pra sempre:", 52, INK), anim="up")
    show(c, t, 67.4, CX, 760, lambda c: hl(c, "tirar só 4% ao ano", 0, 0, 66, LYELLOW), anim="stamp")
    show(c, t, 70.4, CX, 900, MM("= 300 × o salário", 90, GREEN), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (67.4, "finger_up")], [(0, "worried"), (67.4, "confident")])


def s09(c, t):  # 72.7 - fim
    floor(c)
    show(c, t, 72.8, CX, 260, M("QUAL NÚMERO TE PEGOU?", 66, NAVY), anim="stamp")
    linhas = (("× 6", "R$ 18 mil", "reserva"), ("× 0,2", "R$ 600", "guardar"), ("÷ 2", "R$ 1.500", "fixos"), ("÷ 220", "R$ 13,64", "sua hora"), ("× 300", "R$ 900 mil", "liberdade"))
    for i, (a, b, d) in enumerate(linhas):
        y = 390 + i * 95
        show(c, t, 72.9 + i * 0.15, 150, y, L(a, 54, GOLD, MARKER), anim="left", d=0.2)
        show(c, t, 73.0 + i * 0.15, 380, y, L(b, 54, NAVY, MARKER), anim="left", d=0.2)
        show(c, t, 73.1 + i * 0.15, 730, y, L(d, 42, DGRAY), anim="left", d=0.2)
    show(c, t, 74.42, CX, 950, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "thumb")], [(0, "grin")])


SCENES = [
    (0.0, 10.6, s01), (10.6, 13.5, s02), (13.5, 20.1, s03), (20.1, 30.9, s04), (30.9, 41.5, s05),
    (41.5, 51.5, s06), (51.5, 62.7, s07), (62.7, 72.7, s08), (72.7, 999.0, s09),
]
