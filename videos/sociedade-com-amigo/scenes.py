"""Sociedade com amigo: R$ 3 mil de cada. Só TikTok: vertical 1080x1920, ~68,4 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@uborgeess, "Sozinho você vai mais rápido... no dinheiro é o contrário",
568 mil views com 26 mil seguidores em 1 dia). Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(8.23, "tum"), (29.5, "soft_ding"), (37.62, "tum"), (63.82, "soft_ding")]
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
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def amigo(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def nome(c, x, s, col):
    text(c, s, x, FY + 60, 46, MARKER, col)


def marmita(c):
    rrect(c, -70, -40, 140, 80, 12); fs(c, (0.93, 0.93, 0.95), 0)
    line(c, -70, -10, 70, -10, 5, INK)
    rrect(c, -70, -40, 140, 80, 12); c.set_line_width(5); rgb(c, INK); c.stroke()


def freezer(c):
    rrect(c, -120, -90, 240, 180, 14); fs(c, (0.88, 0.94, 0.99), 0)
    rrect(c, -120, -90, 240, 180, 14); c.set_line_width(6); rgb(c, INK); c.stroke()
    line(c, -120, -40, 120, -40, 5, INK); line(c, -40, -70, 40, -70, 8, INK)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 9.3  gancho
    floor(c)
    show(c, t, -1.0, 270, 300, MM("VOCÊ", 60, ORANGE), anim="stamp")
    show(c, t, -1.0, 770, 300, MM("SEU AMIGO", 56, GREEN), anim="stamp")
    contador(c, t, 0.0, 1.6, 0, 3000, 270, 400, 70, NAVY)
    contador(c, t, 0.6, 1.6, 0, 3000, 770, 400, 70, NAVY)
    show(c, t, 3.75, CX, 560, T("sozinho: quase nada", 52, RED), anim="up")
    show(c, t, 6.19, CX, 690, MM("JUNTOS: R$ 6.000", 76, GREEN), anim="stamp")
    show(c, t, 7.17, CX, 800, lambda c: hl(c, "a conta muda", 0, 0, 54, LYELLOW), anim="stamp")
    show(c, t, 8.23, CX, 900, lambda c: hl(c, "faz a conta comigo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    voce(c, t, 270, 0.42, [(0, "stand"), (6.2, "thumb")], [(0, "neutral"), (3.75, "worried"), (6.2, "happy")], look=0.3)
    amigo(c, t, 770, 0.42, [(0, "stand"), (6.2, "thumb")], [(0, "neutral"), (3.75, "worried"), (6.2, "happy")], look=-0.3)


def s02(c, t):  # 9.3 - 22.0  o investimento
    floor(c)
    show(c, t, 9.4, CX, 250, lambda c: ribbon(c, "IDEIA: MARMITA", NAVY, 58), anim="stamp")
    show(c, t, 11.38, 220, 440, sc(freezer, s=0.7), anim="pop")
    show(c, t, 11.8, 360, 420, L("freezer + panelas", 50, INK, MARKER), anim="left", d=0.3)
    show(c, t, 13.26, 360, 490, L("R$ 3.500", 62, RED, MARKER), anim="left", d=0.3)
    show(c, t, 14.75, CX, 620, lambda c: hl(c, "com R$ 3.000: nem começa", 0, 0, 54, PINKISH, RED), anim="stamp")
    show(c, t, 16.93, 150, 760, L("com R$ 6.000:", 52, DGRAY), anim="left", d=0.3)
    show(c, t, 18.0, 180, 840, L("equipamento  R$ 3.500", 48, INK, MARKER), anim="left", d=0.3)
    show(c, t, 19.2, 180, 910, L("estoque  R$ 1.500", 48, INK, MARKER), anim="left", d=0.3)
    show(c, t, 20.5, 180, 980, L("divulgação  R$ 1.000", 48, INK, MARKER), anim="left", d=0.3)
    voce(c, t, 860, 0.38, [(0, "think_l"), (14.75, "shrug"), (17.0, "thumb")], [(0, "think"), (14.75, "sad"), (17.0, "happy")], look=-0.6)


def s03(c, t):  # 22.0 - 32.3  o lucro
    floor(c)
    show(c, t, 22.1, CX, 250, lambda c: ribbon(c, "QUANTO DÁ?", GOLD, 60), anim="stamp")
    show(c, t, 22.3, 200, 430, sc(marmita, s=1.0), anim="pop")
    show(c, t, 23.1, 330, 390, L("vende: R$ 20", 54, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 23.95, 330, 460, L("custa: R$ 9", 54, RED, MARKER), anim="left", d=0.3)
    show(c, t, 25.02, CX, 600, lambda c: hl(c, "R$ 11 de lucro cada", 0, 0, 58, LGREEN, GREEN), anim="stamp")
    show(c, t, 26.47, CX, 720, T("15 por dia x 22 dias", 54, DGRAY), anim="up")
    if t > 29.4:
        contador(c, t, 29.5, 1.6, 0, 3630, CX, 850, 120, GREEN)
    show(c, t, 31.6, CX, 960, T("por mês", 50, DGRAY), anim="up")
    amigo(c, t, 860, 0.38, [(0, "present_l"), (29.5, "arms_up")], [(0, "neutral"), (29.5, "grin")], look=-0.6)


def s04(c, t):  # 32.3 - 37.5  um faz, o outro vende
    floor(c)
    show(c, t, 32.4, CX, 280, M("E TEM MAIS", 76, NAVY), anim="stamp")
    show(c, t, 33.4, 270, 430, MM("cozinha bem", 56, ORANGE), anim="stamp")
    show(c, t, 34.8, 770, 430, MM("sabe vender", 56, GREEN), anim="stamp")
    show(c, t, 36.0, CX, 600, lambda c: hl(c, "um sozinho travava", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, 33.6, 520, 1200, sc(marmita, s=1.0), anim="pop")
    voce(c, t, 270, 0.45, [(0, "stand"), (33.4, "present")], [(0, "neutral"), (33.4, "happy")], look=0.3)
    amigo(c, t, 770, 0.45, [(0, "stand"), (34.8, "point_l")], [(0, "neutral"), (34.8, "confident")], look=-0.3)
    nome(c, 270, "VOCÊ", ORANGE); nome(c, 770, "AMIGO", GREEN)


def s05(c, t):  # 37.5 - 44.6  o alerta
    floor(c)
    show(c, t, 37.62, CX, 330, M("SOCIEDADE SEM REGRA", 64, RED), anim="stamp")
    show(c, t, 38.99, CX, 440, lambda c: hl(c, "acaba com amizade", 0, 0, 64, PINKISH, RED), anim="stamp")
    show(c, t, 40.61, CX, 600, T("antes de começar:", 54, DGRAY), anim="up")
    show(c, t, 42.4, CX, 720, MM("4 combinados", 96, NAVY), anim="stamp")
    show(c, t, 43.68, CX, 840, lambda c: hl(c, "por escrito", 0, 0, 60, LYELLOW), anim="stamp")
    hero(c, t, 820, FY, 0.45, [(0, "present_l"), (42.4, "finger_up")], [(0, "worried"), (42.4, "confident")], look=-0.5)


COMB = [(44.77, "1", "quem faz o quê"), (46.48, "2", "como divide o lucro"),
        (55.54, "3", "quanto cada um tira"), (59.72, "4", "e se um quiser sair?")]


def s06(c, t):  # 44.6 - 62.3  os 4 combinados
    floor(c)
    show(c, t, 44.7, CX, 250, lambda c: ribbon(c, "OS 4 COMBINADOS", NAVY, 58), anim="stamp")
    ys = [390, 480, 800, 890]
    for (t0, n, s), y in zip(COMB, ys):
        show(c, t, t0, 120, y, MM(n, 64, GOLD), anim="stamp")
        show(c, t, t0 + 0.2, 180, y, L(s, 52, INK, MARKER), anim="left", d=0.3)
    show(c, t, 48.65, 180, 560, L("20% fica no negócio", 46, DGRAY), anim="left", d=0.3)
    show(c, t, 51.4, 180, 620, L("o resto meio a meio:", 46, DGRAY), anim="left", d=0.3)
    show(c, t, 52.88, 180, 700, L("~R$ 1.450 pra cada", 54, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 58.3, 180, 950, L("sem mexer no caixa", 40, DGRAY), anim="up") if t < 59.7 else None
    hero(c, t, 880, FY, 0.38, [(0, "present_l"), (52.9, "thumb"), (59.7, "think_l")], [(0, "neutral"), (52.9, "happy"), (59.7, "think")], look=-0.6)


def s07(c, t):  # 62.3 - fim
    floor(c)
    show(c, t, 62.45, CX, 300, M("SOZINHO VOCÊ SOMA", 66, DGRAY), anim="stamp")
    show(c, t, 63.82, CX, 420, lambda c: hl(c, "JUNTO VOCÊ MULTIPLICA", 0, 0, 60, LGREEN, GREEN), anim="stamp")
    show(c, t, 65.5, CX, 600, M("MARCA AQUI O AMIGO", 70, NAVY), anim="stamp")
    show(c, t, 66.5, CX, 700, lambda c: hl(c, "que montaria um negócio com você", 0, 0, 44, LYELLOW), anim="stamp")
    voce(c, t, 300, 0.45, [(0, "stand"), (63.8, "arms_up")], [(0, "neutral"), (63.8, "grin")], look=0.3)
    amigo(c, t, 740, 0.45, [(0, "stand"), (63.8, "arms_up")], [(0, "neutral"), (63.8, "grin")], look=-0.3)
    nome(c, 300, "VOCÊ", ORANGE); nome(c, 740, "AMIGO", GREEN)


SCENES = [
    (0.0, 9.3, s01), (9.3, 22.0, s02), (22.0, 32.3, s03), (32.3, 37.5, s04),
    (37.5, 44.6, s05), (44.6, 62.3, s06), (62.3, 999.0, s07),
]
