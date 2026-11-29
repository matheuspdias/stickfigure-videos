"""Quantas horas de trabalho pra pagar um iPhone? Só TikTok: vertical 1080x1920, ~71,7 s, ESTILO CADERNO.
Lucas (laranja) ganha o mínimo, Ana (rosa) ganha a média, Tom (azul) ganha o mínimo federal dos EUA. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)
PINKD = (0.85, 0.30, 0.52)

SFX = [(8.28, "tum"), (22.2, "tum"), (49.2, "soft_ding"), (59.58, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def milhar(v):
    return "{:,}".format(int(round(v))).replace(",", ".")


def reais(v):
    return "R$ " + milhar(v)


def horas(v):
    return milhar(v) + " HORAS"


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=reais):
    v = v0 if t < t0 else v0 + (v1 - v0) * ease_io(prog(t, t0, d))
    text(c, fmt(v), x, y, size, MARKER, col)


def lucas(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def ana(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=PINK, fid=4, hair="long", **kw)


def tom(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=LBLUE, fid=6, hair="spiky", **kw)


def nome(c, x, s, col):
    text(c, s, x, FY + 60, 46, MARKER, col)


def iphone(c):
    phone(c, NAVY)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 11.3  gancho: o preço do iPhone subindo já no quadro 0
    floor(c)
    show(c, t, -1.0, CX, 230, M("QUANTAS HORAS", 70, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 320, lambda c: hl(c, "PRA PAGAR UM IPHONE?", 0, 0, 62, LYELLOW), anim="stamp")
    show(c, t, -1.0, 330, 640, sc(iphone, s=1.5), anim="pop")
    contador(c, t, 0.0, 7.4, 0, 11999, CX, 920, 110, RED)
    show(c, t, 3.7, CX, 1010, T("iPhone 18 Pro", 50, DGRAY), anim="up")
    show(c, t, 8.28, 720, 520, sc(qmark, 150, RED), anim="pop")
    show(c, t, 8.5, 720, 700, MM("CHUTA AÍ", 60, RED), anim="stamp")
    show(c, t, 10.27, CX, 1110, lambda c: hl(c, "faz a conta comigo", 0, 0, 50, LGREEN, GREEN), anim="stamp")
    hero(c, t, 860, FY, 0.45, [(0, "point_l"), (8.28, "think")], [(0, "neutral"), (8.28, "think")], look=-0.6)


def s02(c, t):  # 11.3 - 29.3  quem ganha o mínimo
    floor(c)
    show(c, t, 11.4, CX, 250, lambda c: ribbon(c, "SALÁRIO MÍNIMO", ORANGE, 60), anim="stamp")
    show(c, t, 12.9, 120, 430, L("R$ 1.621/mês", 62, INK, MARKER), anim="left", d=0.3)
    show(c, t, 15.6, 120, 510, L("÷ 220 horas", 54, DGRAY), anim="up")
    show(c, t, 17.8, 340, 600, lambda c: hl(c, "R$ 7,37 por hora", 0, 0, 52, LYELLOW), anim="stamp")
    show(c, t, 20.9, CX, 720, T("pra pagar o iPhone:", 48, DGRAY), anim="up")
    if t > 22.0:
        contador(c, t, 22.2, 2.0, 0, 1630, CX, 830, 96, RED, fmt=horas)
    show(c, t, 25.4, 210, 1010, sc(calendar, "7", RED, 90), anim="pop")
    show(c, t, 25.8, 300, 990, L("+ de 7 meses", 58, RED, MARKER), anim="left", d=0.3)
    show(c, t, 26.8, 300, 1060, L("de salário inteiro", 42, DGRAY), anim="up")
    show(c, t, 27.9, 300, 1120, L("sem gastar com nada", 42, DGRAY), anim="up")
    lucas(c, t, 860, 0.5, [(0, "stand"), (22.2, "head")], [(0, "neutral"), (22.2, "shocked")], look=-0.6)
    if t > 12.9:
        nome(c, 860, "LUCAS", ORANGE)


def s03(c, t):  # 29.3 - 38.8  quem ganha a média
    floor(c)
    show(c, t, 29.4, CX, 250, lambda c: ribbon(c, "MÉDIA DO BRASIL", PINKD, 60), anim="stamp")
    show(c, t, 31.0, 120, 430, L("R$ 3.700/mês", 62, INK, MARKER), anim="left", d=0.3)
    show(c, t, 33.3, 340, 530, lambda c: hl(c, "R$ 17 por hora", 0, 0, 52, LYELLOW), anim="stamp")
    if t > 34.6:
        contador(c, t, 34.8, 1.2, 0, 700, CX, 700, 96, RED, fmt=horas)
    show(c, t, 36.5, 210, 900, sc(calendar, "3", PINKD, 90), anim="pop")
    show(c, t, 36.9, 300, 880, L("+ de 3 meses", 58, PINKD, MARKER), anim="left", d=0.3)
    show(c, t, 37.8, 300, 950, L("de salário", 42, DGRAY), anim="up")
    ana(c, t, 860, 0.5, [(0, "stand"), (34.8, "shrug")], [(0, "neutral"), (34.8, "worried")], look=-0.6)
    nome(c, 860, "ANA", PINKD)


def s04(c, t):  # 38.8 - 56.1  nos Estados Unidos
    floor(c)
    show(c, t, 38.9, CX, 250, lambda c: ribbon(c, "NOS ESTADOS UNIDOS", NAVY, 56), anim="stamp")
    show(c, t, 41.5, 200, 520, sc(iphone, s=0.9), anim="pop")
    show(c, t, 42.4, 330, 470, L("US$ 1.199", 70, INK, MARKER), anim="left", d=0.3)
    show(c, t, 42.8, 330, 545, L("o mesmo iPhone", 42, DGRAY), anim="up")
    show(c, t, 45.4, 330, 640, L("mínimo federal:", 46, DGRAY), anim="up")
    show(c, t, 46.7, 520, 730, lambda c: hl(c, "US$ 7,25 por hora", 0, 0, 52, LYELLOW), anim="stamp")
    if t > 49.0:
        contador(c, t, 49.2, 1.4, 0, 165, CX, 880, 100, GREEN, fmt=horas)
    show(c, t, 51.5, CX, 970, lambda c: hl(c, "menos de 1 mês", 0, 0, 56, LGREEN, GREEN), anim="stamp")
    show(c, t, 53.3, 380, 1080, T("e em muito estado,", 40, DGRAY), anim="up")
    show(c, t, 54.4, 380, 1130, T("o mínimo é maior", 40, DGRAY), anim="up")
    tom(c, t, 860, 0.5, [(0, "stand"), (49.2, "thumb")], [(0, "neutral"), (49.2, "happy")], look=-0.6)
    if t > 41.5:
        nome(c, 860, "EUA", NAVY)


def s05(c, t):  # 56.1 - 62.8  as duas barras de horas
    floor(c)
    show(c, t, 56.2, CX, 250, lambda c: ribbon(c, "QUEM GANHA O MÍNIMO", NAVY, 54), anim="stamp")
    x0, scl = 120, 760 / 1630
    for t0, y, v, col, lab in ((56.6, 480, 1630, RED, "BRASIL"), (57.4, 760, 165, GREEN, "EUA")):
        if t > t0:
            w = v * scl * ease_out(prog(t, t0, 0.9))
            text(c, lab, x0, y - 70, 48, MARKER, col, align="l")
            rrect(c, x0, y - 40, max(w, 4), 80, 12); fs(c, col, 6)
            show(c, t, t0 + 0.9, x0, y + 85, L(horas(v), 50, col, MARKER), anim="up")
    show(c, t, 59.58, CX, 1000, lambda c: hl(c, "QUASE 10x MAIS RÁPIDO", 0, 0, 58, LGREEN, GREEN), anim="stamp")
    lucas(c, t, 270, 0.45, [(0, "stand"), (59.58, "head")], [(0, "neutral"), (59.58, "desperate")], look=0.4)
    tom(c, t, 770, 0.45, [(0, "stand"), (59.58, "arms_up")], [(0, "neutral"), (59.58, "grin")], look=-0.4)


def s06(c, t):  # 62.8 - 67.5  e sem descontar nada
    floor(c)
    show(c, t, 62.9, CX, 250, lambda c: ribbon(c, "E SEM DESCONTAR", RED, 60), anim="stamp")
    for i, (t0, s) in enumerate(((63.98, "INSS"), (65.09, "ALUGUEL"), (65.86, "COMIDA"))):
        y = 440 + i * 140
        show(c, t, t0, 300, y, sc(x_icon, 40), anim="pop")
        show(c, t, t0 + 0.1, 370, y, L(s, 66, INK, MARKER), anim="left", d=0.3)
    show(c, t, 66.71, CX, 900, lambda c: hl(c, "NADA", 0, 0, 100, PINKISH, RED), anim="stamp")
    hero(c, t, 850, FY, 0.45, [(0, "present_l"), (66.71, "head")], [(0, "neutral"), (66.71, "shocked")], look=-0.6)


def s07(c, t):  # 67.5 - fim  pergunta final
    floor(c)
    show(c, t, 67.6, CX, 300, M("QUANTOS MESES", 84, NAVY), anim="stamp")
    show(c, t, 68.6, CX, 400, M("DO SEU SALÁRIO", 76, NAVY), anim="stamp")
    show(c, t, 69.3, CX, 500, M("CUSTA SEU CELULAR?", 70, RED), anim="stamp")
    show(c, t, 70.66, CX, 650, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 67.7, 300, 950, sc(iphone, s=1.0), anim="pop")
    hero(c, t, 700, FY, 0.55, [(0, "present_l"), (70.66, "thumb")], [(0, "neutral"), (70.66, "grin")], look=-0.4)


SCENES = [
    (0.0, 11.3, s01), (11.3, 29.3, s02), (29.3, 38.8, s03), (38.8, 56.1, s04), (56.1, 62.8, s05),
    (62.8, 67.5, s06), (67.5, 999.0, s07),
]
