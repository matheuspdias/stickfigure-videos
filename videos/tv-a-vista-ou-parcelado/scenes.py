"""TV de R$ 3.000: Pix, 10x sem juros ou crediário? Só TikTok: vertical 1080x1920, ~64,6 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@sobra.br, "A Carla quer uma TV de 3 mil", 92,8 mil views com 26,8 mil seguidores).
Lucas (laranja). Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(8.36, "tum"), (30.02, "tum"), (52.93, "soft_ding")]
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


def nome(c, x):
    text(c, "LUCAS", x, FY + 60, 46, MARKER, ORANGE)


def tv(c, w=300, h=190):
    """TV de tela plana, centrada em (0,0)."""
    rrect(c, -w / 2, -h / 2, w, h, 12); fs(c, INK, 0)
    rrect(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 6); fs(c, (0.62, 0.82, 0.95), 0)
    line(c, 0, h / 2, 0, h / 2 + 30, 8, INK)
    line(c, -60, h / 2 + 32, 60, h / 2 + 32, 8, INK)


def linha_opcao(c, t, t0, y, num, rotulo, valor, col):
    show(c, t, t0, 120, y, MM(num, 64, GOLD), anim="stamp")
    show(c, t, t0 + 0.15, 180, y, L(rotulo, 48, INK, MARKER), anim="left", d=0.3)
    show(c, t, t0 + 0.5, 880, y, lambda c: text(c, valor, 0, 0, 54, MARKER, col, align="r"), anim="stamp")


# ======================================================================= CENAS
def s01(c, t):  # 0 - 9.3  gancho
    floor(c)
    show(c, t, -1.0, CX, 250, M("O LUCAS QUER UMA TV", 60, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 500, sc(tv, w=460, h=260), anim="pop")
    contador(c, t, 0.0, 1.8, 0, 3000, CX, 500, 74, NAVY)
    show(c, t, 3.03, CX, 720, T("a loja deu 3 jeitos de pagar", 52, DGRAY), anim="up")
    show(c, t, 5.29, CX, 830, lambda c: hl(c, "UM CUSTA + R$ 1.700", 0, 0, 62, PINKISH, RED), anim="stamp")
    show(c, t, 8.36, CX, 950, lambda c: hl(c, "faz a conta comigo", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    lucas(c, t, 820, 0.48, [(0, "think_l"), (5.3, "head")], [(0, "happy"), (5.3, "shocked")])


def s02(c, t):  # 9.3 - 26.5  as três opções
    floor(c)
    show(c, t, 9.4, CX, 250, lambda c: ribbon(c, "TV DE R$ 3.000", NAVY, 58), anim="stamp")
    linha_opcao(c, t, 9.47, 420, "1", "Pix -10%", "R$ 2.700", GREEN)
    linha_opcao(c, t, 14.51, 560, "2", "10x de R$ 300", "R$ 3.000", NAVY)
    show(c, t, 16.94, 300, 625, T("\"sem juros\"", 40, DGRAY), anim="up")
    linha_opcao(c, t, 19.59, 760, "3", "18x de R$ 247", "???", RED)
    show(c, t, 24.77, CX, 920, lambda c: hl(c, "a parcela mais leve?", 0, 0, 54, LYELLOW), anim="stamp")
    lucas(c, t, 820, 0.42, [(0, "present_l"), (24.77, "think")], [(0, "neutral"), (24.77, "think")])


def s03(c, t):  # 26.5 - 33.6  o crediário
    floor(c)
    show(c, t, 26.6, CX, 250, lambda c: ribbon(c, "CREDIÁRIO 18x", ORANGE, 58), anim="stamp")
    show(c, t, 26.8, CX, 380, T("18 x R$ 246,71 =", 54, DGRAY), anim="up")
    if t > 27.1:
        contador(c, t, 27.2, 1.8, 0, 4441, CX, 520, 130, RED)
    show(c, t, 30.02, CX, 680, lambda c: hl(c, "+ R$ 1.741 que no Pix", 0, 0, 60, PINKISH, RED), anim="stamp")
    show(c, t, 32.36, 300, 960, sc(tv, w=220, h=140), anim="pop")
    show(c, t, 32.6, 470, 960, L("quase outra TV", 54, RED, MARKER), anim="left", d=0.3)
    lucas(c, t, 860, 0.42, [(0, "stand"), (30.0, "head")], [(0, "worried"), (30.0, "desperate")])


def s04(c, t):  # 33.6 - 50.5  o "sem juros"
    floor(c)
    show(c, t, 33.7, CX, 250, lambda c: ribbon(c, "E O \"SEM JUROS\"?", NAVY, 56), anim="stamp")
    show(c, t, 35.1, CX, 380, MM("R$ 3.000 - R$ 2.700 = R$ 300", 56, INK), anim="stamp")
    show(c, t, 37.6, CX, 500, T("juro escondido de", 50, DGRAY), anim="up")
    show(c, t, 38.7, CX, 610, lambda c: hl(c, "~2% ao mês", 0, 0, 80, PINKISH, RED), anim="stamp")
    show(c, t, 40.66, CX, 720, T("nenhum investimento seguro rende isso", 42, INK), anim="up")
    show(c, t, 43.0, 150, 840, L("deixando rendendo:", 46, DGRAY), anim="left", d=0.3)
    show(c, t, 46.9, 880, 840, lambda c: text(c, "sobram R$ 138", 0, 0, 50, MARKER, ORANGE, align="r"), anim="stamp")
    show(c, t, 48.1, 150, 930, L("pagando no Pix:", 46, DGRAY), anim="left", d=0.3)
    show(c, t, 49.1, 880, 930, lambda c: text(c, "economiza R$ 300", 0, 0, 50, MARKER, GREEN, align="r"), anim="stamp")
    hero(c, t, 820, FY, 0.42, [(0, "present_l"), (38.7, "finger_up")], [(0, "neutral"), (38.7, "confident")], look=-0.5)


def s05(c, t):  # 50.5 - 61.2  conclusão
    floor(c)
    show(c, t, 50.6, CX, 300, T("dinheiro na mão?", 56, DGRAY), anim="up")
    show(c, t, 52.76, CX, 410, lambda c: hl(c, "O PIX GANHA", 0, 0, 84, LGREEN, GREEN), anim="stamp")
    show(c, t, 53.83, CX, 580, T("não tem ainda?", 56, DGRAY), anim="up")
    show(c, t, 54.83, CX, 690, MM("R$ 300/mês rendendo", 64, NAVY), anim="stamp")
    show(c, t, 57.48, CX, 810, MM("9 meses", 100, GREEN), anim="stamp")
    show(c, t, 58.67, CX, 920, lambda c: hl(c, "compra à vista, sem dívida", 0, 0, 50, LYELLOW), anim="stamp")
    lucas(c, t, 820, 0.45, [(0, "think_l"), (52.76, "thumb"), (57.5, "arms_up")], [(0, "think"), (52.76, "happy"), (57.5, "grin")])


def s06(c, t):  # 61.2 - fim
    floor(c)
    show(c, t, 61.3, CX, 330, M("VOCÊ COSTUMA", 88, NAVY), anim="stamp")
    show(c, t, 61.9, CX, 440, M("PARCELAR", 96, RED), anim="stamp")
    show(c, t, 62.6, CX, 550, M("OU PAGAR À VISTA?", 74, GREEN), anim="stamp")
    show(c, t, 63.75, CX, 710, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    show(c, t, 61.4, 730, 1110, sc(tv, w=240, h=150), anim="pop")
    lucas(c, t, 260, 0.55, [(0, "shrug")], [(0, "think")], look=0.4); nome(c, 260)


SCENES = [
    (0.0, 9.3, s01), (9.3, 26.5, s02), (26.5, 33.6, s03), (33.6, 50.5, s04),
    (50.5, 61.2, s05), (61.2, 999.0, s06),
]
