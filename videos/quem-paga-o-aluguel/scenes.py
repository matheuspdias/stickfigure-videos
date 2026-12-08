"""Quem paga o aluguel? Só TikTok: vertical 1080x1920, ~66 s, ESTILO CADERNO.
Remodelagem de vídeo do @uborgeess ("Ele ganha R$ 5 mil, ela ganha R$ 2 mil. Quem paga o aluguel?").
Ele (verde) R$ 5.000, ela (rosa) R$ 2.000, aluguel R$ 1.800. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
XL, XR = 280, 760
PINKD = (0.85, 0.30, 0.52)
PINKISH = (1, 0.8, 0.76)

SFX = [(5.16, "tum"), (14.93, "tum"), (32.01, "soft_ding"), (47.75, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=reais):
    v = v0 if t < t0 else v0 + (v1 - v0) * ease_io(prog(t, t0, d))
    text(c, fmt(v), x, y, size, MARKER, col)


def ele(c, t, s, poses, exprs, x=XR, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", look=-0.3, **kw)


def ela(c, t, s, poses, exprs, x=XL, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=PINK, fid=4, hair="long", look=0.3, **kw)


def nomes(c):
    text(c, "ELA", XL, FY + 60, 46, MARKER, PINKD)
    text(c, "ELE", XR, FY + 60, 46, MARKER, GREEN)


def cabec(c):
    text(c, "ELA", XL, 380, 56, MARKER, PINKD); text(c, "R$ 2.000", XL, 440, 42, HAND, DGRAY)
    text(c, "ELE", XR, 380, 56, MARKER, GREEN); text(c, "R$ 5.000", XR, 440, 42, HAND, DGRAY)
    line(c, CX, 360, CX, 1000, 3, LGRAY)


def linha(c, t, t0, y, rot, vl, vr, col, size=62):
    show(c, t, t0, CX, y - 55, T(rot, 38, DGRAY), anim="up")
    show(c, t, t0 + 0.1, XL, y, MM(vl, size, col), anim="stamp")
    show(c, t, t0 + 0.4, XR, y, MM(vr, size, col), anim="stamp")


# ======================================================================= CENAS
def s01(c, t):  # 0 - 6.9  gancho
    floor(c)
    contador(c, t, 0.0, 1.3, 0, 5000, XR, 330, 80, GREEN)
    if t > 1.6:
        contador(c, t, 1.75, 0.9, 0, 2000, XL, 330, 80, PINKD)
    show(c, t, 3.2, CX, 500, M("ALUGUEL: R$ 1.800", 70, NAVY), anim="stamp")
    show(c, t, 3.4, CX, 700, sc(house, s=1.5, col=LYELLOW), anim="pop")
    show(c, t, 5.16, CX, 900, lambda c: hl(c, "QUEM PAGA?", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 5.89, CX, 1010, lambda c: hl(c, "faz a conta comigo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    ela(c, t, 0.45, [(0, "stand"), (5.16, "think")], [(0, "neutral"), (5.16, "think")])
    ele(c, t, 0.45, [(0, "stand"), (5.16, "shrug")], [(0, "neutral"), (5.16, "worried")])
    nomes(c)


def s02(c, t):  # 6.9 - 20.9  meio a meio
    show(c, t, 6.96, CX, 250, lambda c: ribbon(c, "1. MEIO A MEIO", NAVY, 58), anim="stamp")
    cabec(c)
    linha(c, t, 8.66, 590, "cada um paga", "R$ 900", "R$ 900", RED)
    show(c, t, 10.03, CX, 680, lambda c: hl(c, "parece justo, né?", 0, 0, 44, LYELLOW), anim="stamp") if t < 11.8 else None
    linha(c, t, 12.41, 800, "sobra", "R$ 1.100", "R$ 4.100", GREEN)
    show(c, t, 16.2, CX, 920, T("o aluguel come", 40, DGRAY), anim="up")
    show(c, t, 18.81, XL, 1000, lambda c: hl(c, "45% do salário", 0, 0, 46, PINKISH, RED), anim="stamp")
    show(c, t, 16.76, XR, 1000, MM("18%", 56, NAVY), anim="stamp")


def s03(c, t):  # 20.9 - 39.4  proporcional
    show(c, t, 20.94, CX, 250, lambda c: ribbon(c, "2. PROPORCIONAL", NAVY, 58), anim="stamp")
    cabec(c)
    show(c, t, 23.61, CX, 520, T("ganha mais, paga mais", 46, INK), anim="up") if t < 25.6 else None
    linha(c, t, 25.66, 590, "cada um paga", "R$ 514", "R$ 1.286", RED)
    show(c, t, 30.01, CX, 720, T("os dois gastam a mesma fatia:", 42, DGRAY), anim="up")
    show(c, t, 32.01, CX, 810, lambda c: hl(c, "~26% do salário", 0, 0, 62, LYELLOW), anim="stamp")
    linha(c, t, 34.98, 980, "sobra", "~R$ 1.490", "R$ 3.714", GREEN)


def s04(c, t):  # 39.4 - 45.9  quem ganha mais paga tudo
    show(c, t, 39.45, CX, 250, lambda c: ribbon(c, "3. QUEM GANHA MAIS PAGA", NAVY, 50), anim="stamp")
    cabec(c)
    linha(c, t, 40.48, 590, "paga", "R$ 0", "R$ 1.800", RED)
    linha(c, t, 41.97, 800, "sobra", "R$ 2.000", "R$ 3.200", GREEN)


def s05(c, t):  # 45.9 - 54.3  combinado
    floor(c)
    show(c, t, 45.95, CX, 300, M("NÃO EXISTE", 80, NAVY), anim="stamp")
    show(c, t, 46.5, CX, 400, M("RESPOSTA CERTA", 76, NAVY), anim="stamp")
    show(c, t, 47.75, CX, 540, lambda c: hl(c, "EXISTE COMBINADO", 0, 0, 72, LYELLOW), anim="stamp")
    show(c, t, 49.11, CX, 690, T("a mesma regra vale pra", 48, DGRAY), anim="up")
    show(c, t, 51.76, CX, 790, MM("mercado, luz, internet", 62, INK), anim="stamp")
    ela(c, t, 0.45, [(0, "think")], [(0, "think")])
    ele(c, t, 0.45, [(0, "think_l")], [(0, "think")])
    nomes(c)


def s06(c, t):  # 54.3 - 60.2  conversar antes
    floor(c)
    show(c, t, 54.42, CX, 300, M("O MAIS IMPORTANTE", 64, NAVY), anim="stamp")
    show(c, t, 55.7, CX, 430, lambda c: hl(c, "conversar ANTES do contrato", 0, 0, 56, LGREEN, GREEN), anim="stamp")
    show(c, t, 58.56, CX, 560, lambda c: hl(c, "não depois da 1ª briga", 0, 0, 56, PINKISH, RED), anim="stamp")
    show(c, t, 55.0, CX, 820, sc(house, s=1.3, col=LYELLOW), anim="pop")
    ela(c, t, 0.45, [(0, "present")], [(0, "happy")])
    ele(c, t, 0.45, [(0, "present_l")], [(0, "happy")])
    nomes(c)


def s07(c, t):  # 60.2 - fim
    floor(c)
    show(c, t, 60.31, CX, 300, M("NA SUA CASA,", 82, NAVY), anim="stamp")
    show(c, t, 61.29, CX, 410, M("COMO DIVIDE?", 92, PINKD), anim="stamp")
    show(c, t, 62.23, CX, 540, T("meio a meio · proporcional · um paga tudo", 40, DGRAY), anim="up")
    show(c, t, 65.05, CX, 680, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    ela(c, t, 0.45, [(0, "point_l")], [(0, "grin")])
    ele(c, t, 0.45, [(0, "shrug")], [(0, "grin")])
    nomes(c)


SCENES = [
    (0.0, 6.9, s01), (6.9, 20.9, s02), (20.9, 39.4, s03), (39.4, 45.9, s04),
    (45.9, 54.3, s05), (54.3, 60.2, s06), (60.2, 999.0, s07),
]
