"""Gastos invisíveis: pra onde o dinheiro some. Só TikTok: vertical 1080x1920, ~63,2 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (Red, "Como parar de gastar à toa", 547 mil views com 101 mil seguidores,
19,5 mil salvamentos). Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(3.5, "tum"), (23.56, "tum"), (27.1, "soft_ding"), (56.14, "soft_ding")]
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


def voce(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


GASTOS = [(4.86, 8.36, "lanche/café R$ 8/dia", 176), (10.10, 12.24, "delivery 2x/semana", 390),
          (13.73, 15.95, "assinaturas esquecidas", 60), (16.84, 18.72, "corridas de app", 120),
          (19.75, 21.81, "compras por impulso", 100)]


# ======================================================================= CENAS
def s01(c, t):  # 0 - 4.8  gancho
    floor(c)
    show(c, t, -1.0, CX, 250, M("SEU DINHEIRO SOME?", 68, NAVY), anim="stamp")
    contador(c, t, 0.0, 3.0, 3000, 0, CX, 420, 130, RED)
    show(c, t, 1.9, CX, 560, lambda c: hl(c, "e você nem sabe com o quê", 0, 0, 54, PINKISH, RED), anim="stamp")
    show(c, t, 3.5, CX, 680, lambda c: hl(c, "faz essa conta comigo", 0, 0, 48, LGREEN, GREEN), anim="stamp")
    show(c, t, 0.4, 260, 1180, sc(qmark, 200, ORANGE), anim="pop")
    voce(c, t, 760, 0.5, [(0, "shrug")], [(0, "worried")])


def s02(c, t):  # 4.8 - 22.8  a lista
    floor(c)
    show(c, t, 4.9, CX, 250, lambda c: ribbon(c, "OS GASTOS INVISÍVEIS", NAVY, 54), anim="stamp")
    tot = 0
    for i, (t0, t1, s, v) in enumerate(GASTOS):
        y = 400 + i * 100
        show(c, t, t0, 110, y, L(s, 44, INK, MARKER), anim="left", d=0.3)
        show(c, t, t1, 900, y, lambda c, v=v: text(c, "R$ " + str(v), 0, 0, 54, MARKER, RED, align="r"), anim="stamp")
        if t >= t1:
            tot += v * ease_io(prog(t, t1, 0.6))
    text(c, "no mês: " + reais(tot), CX, 960, 70, MARKER, RED)
    voce(c, t, 860, 0.36, [(0, "think_l"), (19.8, "head")], [(0, "think"), (19.8, "worried")], look=-0.6)


def s03(c, t):  # 22.8 - 32.0  o total
    floor(c)
    show(c, t, 22.92, CX, 300, M("SOMANDO", 64, DGRAY), anim="stamp")
    show(c, t, 23.56, CX, 430, MM("R$ 846/mês", 120, RED), anim="stamp")
    show(c, t, 26.63, CX, 560, T("mais de", 54, DGRAY), anim="up")
    if t > 27.0:
        contador(c, t, 27.1, 1.2, 0, 10152, CX, 690, 130, RED)
    show(c, t, 27.83, CX, 800, T("por ano", 54, DGRAY), anim="up")
    show(c, t, 28.51, CX, 930, lambda c: hl(c, "ninguém sente R$ 8", 0, 0, 54, LYELLOW), anim="stamp")
    show(c, t, 30.09, CX, 1030, lambda c: hl(c, "mas R$ 10 mil, você sente", 0, 0, 54, PINKISH, RED), anim="stamp")
    voce(c, t, 860, 0.36, [(0, "head")], [(0, "shocked")], look=-0.6)


PASSOS = [(33.95, "1", "extrato: o que apareceu 3x+"), (39.92, "2", "cancela assinatura parada"),
          (43.87, "3", "lazer numa conta só dele"), (48.70, "4", "impulso? espera 24 horas")]


def s04(c, t):  # 32.0 - 52.0  os passos
    floor(c)
    show(c, t, 32.05, CX, 250, lambda c: ribbon(c, "5 PASSOS", GOLD, 64), anim="stamp")
    for i, (t0, n, s) in enumerate(PASSOS):
        y = 420 + i * 140
        show(c, t, t0, 110, y, MM(n, 66, GOLD), anim="stamp")
        show(c, t, t0 + 0.3, 170, y, L(s, 50, INK, MARKER), anim="left", d=0.3)
    show(c, t, 47.24, 170, 765, L("acabou, acabou", 40, DGRAY), anim="up")
    hero(c, t, 880, FY, 0.38, [(0, "present_l"), (43.9, "finger_up")], [(0, "neutral"), (43.9, "confident")], look=-0.6)


def s05(c, t):  # 52.0 - 60.2  corta só metade
    floor(c)
    show(c, t, 52.15, 110, 300, MM("5", 80, GOLD), anim="stamp")
    show(c, t, 52.5, 180, 300, L("não precisa cortar tudo", 56, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 54.65, CX, 460, T("cortando só metade:", 54, DGRAY), anim="up")
    if t > 56.0:
        contador(c, t, 56.14, 1.0, 0, 423, CX, 590, 120, GREEN, fmt=lambda v: reais(v) + "/mês")
    show(c, t, 58.36, CX, 730, lambda c: hl(c, "~R$ 5.000 por ano", 0, 0, 72, LGREEN, GREEN), anim="stamp")
    show(c, t, 56.2, 260, 1170, sc(piggy, GOLD, s=0.7), anim="pop")
    voce(c, t, 800, 0.45, [(0, "think_l"), (56.1, "arms_up")], [(0, "think"), (56.1, "grin")])


def s06(c, t):  # 60.2 - fim
    floor(c)
    show(c, t, 60.36, CX, 330, M("QUAL DESSES", 92, NAVY), anim="stamp")
    show(c, t, 60.9, CX, 440, M("MAIS PESA", 92, RED), anim="stamp")
    show(c, t, 61.5, CX, 550, M("NO SEU MÊS?", 86, NAVY), anim="stamp")
    show(c, t, 62.24, CX, 710, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    voce(c, t, 280, 0.55, [(0, "think")], [(0, "think")], look=0.4)
    text(c, "VOCÊ", 280, FY + 60, 46, MARKER, ORANGE)


SCENES = [
    (0.0, 4.8, s01), (4.8, 22.8, s02), (22.8, 32.0, s03), (32.0, 52.0, s04),
    (52.0, 60.2, s05), (60.2, 999.0, s06),
]
