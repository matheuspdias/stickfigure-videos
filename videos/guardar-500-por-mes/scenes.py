"""E se você guardasse R$ 500 por mês? Só TikTok: vertical 1080x1920, ~66 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@chicoinvestidor_, "E se você guardasse R$ 500 por mês?", 244 mil views com 1.911 seguidores).
Lucas (laranja), 25 anos, R$ 500/mês até os 60. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(6.87, "tum"), (22.6, "soft_ding"), (24.73, "tum"), (47.62, "tum")]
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


def lucas(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def nome(c, x, s="LUCAS"):
    text(c, s, x, FY + 60, 46, MARKER, ORANGE)


BARRAS = [(12.03, "5 anos", 38312, "38 mil"), (15.06, "10 anos", 100109, "100 mil"),
          (17.37, "20 anos", 360566, "360 mil"), (20.41, "35 anos", 1712930, "1,7 mi")]
BASE_Y = 1000
ALT_MAX = 560


def barra(c, t, i, t0, rot, v, lab):
    if t < t0:
        return
    x = 170 + i * 180
    h = ALT_MAX * (v / 1712930) ** 0.5 * ease_io(prog(t, t0, 0.7))
    col = GREEN if i == 3 else NAVY
    rrect(c, x - 60, BASE_Y - h, 120, h, 10); fs(c, col, 0)
    text(c, rot, x, BASE_Y + 50, 38, HAND, DGRAY)
    if t > t0 + 0.6:
        text(c, lab, x, BASE_Y - h - 40, 46 if i < 3 else 58, MARKER, col)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 7.9  gancho (tempo NOVO, sem warp)
    floor(c)
    show(c, t, -1.0, CX, 250, M("E SE VOCÊ GUARDASSE", 62, NAVY), anim="stamp")
    contador(c, t, 0.0, 1.9, 0, 500, CX, 400, 130, GREEN)
    show(c, t, 2.13, CX, 500, T("por mês", 56, DGRAY), anim="up")
    show(c, t, 2.86, CX, 600, lambda c: hl(c, "dos 25 aos 60 anos?", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, 5.33, CX, 740, M("QUANTO IA TER?", 76, ORANGE), anim="stamp")
    show(c, t, 6.87, CX, 860, lambda c: hl(c, "faz a conta comigo", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    show(c, t, 1.8, 720, 1160, sc(piggy, GOLD, s=0.7), anim="pop")
    lucas(c, t, 280, 0.52, [(0, "stand"), (2.1, "thumb"), (5.3, "think")], [(0, "neutral"), (2.1, "happy"), (5.3, "think")], look=0.4)
    nome(c, 280, "VOCÊ")


def s02(c, t):  # 8.0 - 26.2  o crescimento
    show(c, t, 8.1, CX, 250, lambda c: ribbon(c, "R$ 500/MÊS RENDENDO", NAVY, 54), anim="stamp")
    line(c, 70, BASE_Y, 900, BASE_Y, 4, INK)
    for i, b in enumerate(BARRAS):
        barra(c, t, i, *b)
    show(c, t, 23.4, CX, 1170, lambda c: hl(c, "R$ 1.700.000 aos 60", 0, 0, 64, LGREEN, GREEN), anim="stamp")


def s03(c, t):  # 26.2 - 40.5  calma: inflação e juros
    floor(c)
    show(c, t, 26.34, CX, 250, M("MAS CALMA", 76, RED), anim="stamp")
    show(c, t, 27.6, CX, 370, T("35 anos de inflação no meio", 50, DGRAY), anim="up")
    show(c, t, 31.0, CX, 470, T("em dinheiro de hoje:", 50, INK), anim="up")
    show(c, t, 32.6, CX, 580, MM("~R$ 500 mil", 100, GREEN), anim="stamp")
    show(c, t, 35.75, 150, 760, L("do bolso:", 52, DGRAY), anim="left", d=0.3)
    show(c, t, 36.9, 880, 760, lambda c: text(c, "R$ 210 mil", 0, 0, 62, MARKER, NAVY, align="r"), anim="stamp")
    show(c, t, 38.73, 150, 870, L("o resto:", 52, DGRAY), anim="left", d=0.3)
    show(c, t, 39.6, 880, 870, lambda c: hl(c, "JUROS", 0, 0, 62, LGREEN, GREEN), anim="stamp")
    hero(c, t, 820, FY, 0.42, [(0, "present_l"), (38.7, "finger_up")], [(0, "neutral"), (38.7, "confident")], look=-0.5)


def s04(c, t):  # 40.5 - 53.3  começar aos 35
    floor(c)
    show(c, t, 40.64, CX, 250, lambda c: ribbon(c, "E SE COMEÇAR AOS 35?", ORANGE, 52), anim="stamp")
    show(c, t, 41.5, 290, 400, MM("aos 25", 60, NAVY), anim="stamp")
    show(c, t, 41.7, 290, 490, MM("R$ 500 mil", 64, GREEN), anim="stamp")
    show(c, t, 42.8, 750, 400, MM("aos 35", 60, NAVY), anim="stamp")
    if t > 45.3:
        contador(c, t, 45.4, 1.2, 0, 270, 750, 490, 64, ORANGE, fmt=lambda v: "R$ %d mil" % round(v))
    show(c, t, 47.4, CX, 580, T("(em dinheiro de hoje)", 40, DGRAY), anim="up")
    show(c, t, 48.7, CX, 690, lambda c: hl(c, "quase a metade", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, 50.09, CX, 830, M("10 ANOS DE ATRASO", 64, RED), anim="stamp")
    show(c, t, 51.3, CX, 930, lambda c: hl(c, "- R$ 226 mil", 0, 0, 72, PINKISH, RED), anim="stamp")
    lucas(c, t, 860, 0.4, [(0, "think_l"), (50.1, "head")], [(0, "think"), (50.1, "shocked")])


def s05(c, t):  # 53.3 - 62.8  a lição
    floor(c)
    show(c, t, 53.42, CX, 330, M("O VALOR AJUDA", 76, NAVY), anim="stamp")
    show(c, t, 54.7, CX, 440, T("mas o que mais pesa é", 52, DGRAY), anim="up")
    show(c, t, 56.19, CX, 560, lambda c: hl(c, "O TEMPO", 0, 0, 100, LYELLOW), anim="stamp")
    show(c, t, 57.8, CX, 720, T("começa hoje com o que der:", 50, INK), anim="up")
    show(c, t, 60.0, CX, 830, MM("nem que seja R$ 50", 70, GREEN), anim="stamp")
    show(c, t, 61.3, CX, 930, T("e aumenta quando puder", 48, DGRAY), anim="up")
    show(c, t, 60.0, 260, 1170, sc(piggy, GOLD, s=0.6), anim="pop")
    lucas(c, t, 820, 0.45, [(0, "stand"), (56.2, "finger_up"), (60.0, "thumb")], [(0, "neutral"), (56.2, "confident"), (60.0, "happy")])


def s06(c, t):  # 62.8 - fim
    floor(c)
    show(c, t, 62.96, CX, 330, M("QUANTO VOCÊ", 92, NAVY), anim="stamp")
    show(c, t, 63.5, CX, 440, M("CONSEGUE GUARDAR", 76, NAVY), anim="stamp")
    show(c, t, 64.24, CX, 550, M("POR MÊS?", 92, GREEN), anim="stamp")
    show(c, t, 65.01, CX, 710, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    show(c, t, 63.0, 720, 1170, sc(piggy, GOLD, s=0.7), anim="pop")
    lucas(c, t, 260, 0.55, [(0, "thumb")], [(0, "grin")], look=0.4); nome(c, 260, "VOCÊ")


import numpy as _np
# tempos das cenas s02+ foram escritos para a narração v2; mapeia narração v3 -> v2 por âncoras
_NEW = [7.9, 8.11, 11.55, 14.54, 16.72, 19.78, 24.73, 28.98, 32.05, 36.53, 38.73, 47.62, 51.12, 55.11, 60.96, 63.01, 70.0]
_OLD = [8.0, 8.15, 12.03, 15.06, 17.37, 20.41, 26.34, 31.01, 34.04, 38.73, 40.64, 50.09, 53.42, 57.12, 62.96, 65.01, 72.0]


def _w(fn):
    return lambda c, t: fn(c, float(_np.interp(t, _NEW, _OLD)))


def _n(t_old):
    return float(_np.interp(t_old, _OLD, _NEW))


SCENES = [(0.0, 7.9, s01)] + [(_n(a), (_n(b) if b < 900 else 999.0), _w(f)) for a, b, f in (
    (8.0, 26.2, s02), (26.2, 40.5, s03), (40.5, 53.3, s04), (53.3, 62.8, s05), (62.8, 999.0, s06))]
