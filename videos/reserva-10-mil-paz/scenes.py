"""10 mil guardados não é coisa de rico. É paz. Só TikTok: vertical 1080x1920, ~63,7 s, ESTILO CADERNO.
Remodelagem de um vídeo fora da curva (@mentedagrandeza_, ~690 mil views com 15,8 mil seguidores), com a nossa conta.
Lucas (laranja) sem reserva pega empréstimo; Bruno (verde) com R$ 10 mil paga à vista. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(11.98, "tum"), (20.5, "tum"), (36.39, "tum"), (48.9, "soft_ding")]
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
    kw.setdefault("look", 0.4)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def bruno(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.4)
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def nome(c, x, s, col):
    text(c, s, x, FY + 60, 46, MARKER, col)


def carro(c):
    car(c, LBLUE)


def cofre(c):
    piggy(c, GOLD)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 14.8  gancho: os 10 mil contando já no quadro 0
    floor(c)
    contador(c, t, 0.0, 2.6, 0, 10000, CX, 330, 140, GREEN)
    show(c, t, 1.9, CX, 460, M("não é coisa de rico", 60, NAVY), anim="stamp")
    show(c, t, 3.33, CX, 570, lambda c: hl(c, "É PAZ", 0, 0, 90, LGREEN, GREEN), anim="stamp")
    show(c, t, 4.4, 220, 720, sc(x_icon, 40), anim="pop")
    show(c, t, 4.6, 220, 800, MM("sem reserva", 50, RED), anim="stamp")
    show(c, t, 5.9, 820, 700, sc(cofre, s=0.55), anim="pop")
    show(c, t, 6.7, 820, 800, MM("R$ 10 mil", 54, GREEN), anim="stamp")
    show(c, t, 8.5, CX, 910, T("mesmo ano, mesmos problemas", 46, DGRAY), anim="up")
    show(c, t, 11.98, CX, 1000, lambda c: hl(c, "QUEM PAGOU MAIS?", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, 13.56, CX, 1090, lambda c: hl(c, "faz a conta comigo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    lucas(c, t, 160, 0.5, [(0, "stand"), (4.4, "shrug"), (11.98, "think")], [(0, "neutral"), (4.4, "worried"), (11.98, "think")])
    bruno(c, t, 880, 0.5, [(0, "stand"), (5.9, "thumb"), (11.98, "think_l")], [(0, "neutral"), (5.9, "happy"), (11.98, "think")])
    if t > 4.3:
        nome(c, 160, "LUCAS", ORANGE)
    if t > 5.8:
        nome(c, 880, "BRUNO", GREEN)


def s02(c, t):  # 14.8 - 22.2  os mesmos sustos
    floor(c)
    show(c, t, 14.9, CX, 250, lambda c: ribbon(c, "NO MESMO ANO", RED, 60), anim="stamp")
    show(c, t, 15.6, 260, 480, sc(carro, s=0.6), anim="pop")
    show(c, t, 15.9, 400, 380, sc(wrench, s=0.5), anim="drop")
    show(c, t, 15.9, 260, 610, T("carro quebrou", 46, DGRAY), anim="up")
    show(c, t, 16.4, 260, 690, MM("R$ 2.500", 66, RED), anim="stamp")
    show(c, t, 18.0, 760, 480, MM("dentista", 64, NAVY), anim="stamp")
    show(c, t, 19.5, 760, 690, MM("R$ 1.500", 66, RED), anim="stamp")
    show(c, t, 20.5, CX, 860, lambda c: hl(c, "R$ 4.000 DE SUSTO", 0, 0, 66, PINKISH, RED), anim="stamp")
    lucas(c, t, 300, 0.5, [(0, "stand"), (20.5, "head")], [(0, "worried"), (20.5, "shocked")])
    bruno(c, t, 740, 0.5, [(0, "stand"), (20.5, "head")], [(0, "worried"), (20.5, "shocked")])


def s03(c, t):  # 22.2 - 38.2  Lucas pega empréstimo
    floor(c)
    show(c, t, 22.3, CX, 250, lambda c: ribbon(c, "LUCAS: EMPRÉSTIMO", ORANGE, 58), anim="stamp")
    show(c, t, 24.2, 220, 500, sc(bank, s=0.55), anim="pop")
    show(c, t, 24.4, 400, 420, L("empréstimo pessoal", 44, DGRAY), anim="up")
    show(c, t, 25.6, 400, 500, L("em 12x", 62, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 27.4, 620, 600, lambda c: hl(c, "6,4% ao mês", 0, 0, 56, PINKISH, RED), anim="stamp")
    show(c, t, 29.6, 620, 680, T("a média de hoje", 40, DGRAY), anim="up")
    show(c, t, 30.7, 140, 790, L("parcela:", 46, DGRAY), anim="up")
    show(c, t, 31.2, 330, 790, L("R$ 488", 66, RED, MARKER), anim="left", d=0.3)
    show(c, t, 33.4, 140, 890, L("pagou:", 46, DGRAY), anim="up")
    if t > 33.9:
        contador(c, t, 34.0, 1.6, 4000, 5852, 470, 895, 72, RED)
    show(c, t, 36.39, CX, 1030, lambda c: hl(c, "R$ 1.852 só de juros", 0, 0, 56, PINKISH, RED), anim="stamp")
    lucas(c, t, 870, 0.45, [(0, "shrug"), (36.39, "head")], [(0, "worried"), (36.39, "desperate")], look=-0.6)


def s04(c, t):  # 38.2 - 47.3  Bruno usa a reserva
    floor(c)
    show(c, t, 38.3, CX, 250, lambda c: ribbon(c, "BRUNO: RESERVA", GREEN, 60), anim="stamp")
    show(c, t, 38.5, 220, 500, sc(cofre, s=0.7), anim="pop")
    show(c, t, 38.8, 400, 430, L("pagou à vista", 50, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 40.1, 400, 500, L("+ pediu desconto", 44, DGRAY), anim="up")
    show(c, t, 40.87, 400, 600, L("R$ 3.800", 80, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 42.45, 140, 770, L("o resto continuou rendendo", 46, DGRAY), anim="up")
    if t > 43.9:
        k = ease_out(prog(t, 43.9, 0.8))
        arrow(c, 200, 960, 200, 960 - 110 * k, GREEN, 10, 0.0)
    show(c, t, 45.6, 260, 900, L("+ R$ 969 no ano", 66, GREEN, MARKER), anim="left", d=0.3)
    bruno(c, t, 870, 0.45, [(0, "stand"), (40.87, "thumb"), (45.6, "arms_up")], [(0, "neutral"), (40.87, "happy"), (45.6, "grin")], look=-0.6)


def s05(c, t):  # 47.3 - 51.0  a diferença
    floor(c)
    show(c, t, 47.4, CX, 250, lambda c: ribbon(c, "CUSTO NO ANO", NAVY, 60), anim="stamp")
    base, scl = 980, 0.095
    for t0, x, v, col, lab in ((47.5, 330, 5852, ORANGE, "LUCAS"), (47.9, 710, 2831, GREEN, "BRUNO")):
        if t > t0:
            h = v * scl * ease_out(prog(t, t0, 0.7))
            rrect(c, x - 110, base - h, 220, h, 12); fs(c, col, 6)
            show(c, t, t0 + 0.7, x, base - v * scl - 45, MM(reais(v), 52, INK), anim="pop")
            text(c, lab, x, base + 50, 44, MARKER, col)
    line(c, 160, base, 860, base, 6)
    show(c, t, 48.9, CX, 1120, lambda c: hl(c, "~R$ 3 MIL DE DIFERENÇA", 0, 0, 56, LGREEN, GREEN), anim="stamp")
    show(c, t, 50.15, CX, 1210, T("num ano só", 48, DGRAY), anim="up")


def s06(c, t):  # 51.0 - 59.5  quanto tempo pra juntar
    floor(c)
    show(c, t, 51.1, CX, 250, lambda c: ribbon(c, "QUANTO TEMPO PRA JUNTAR?", GOLD, 50), anim="stamp")
    show(c, t, 51.3, CX, 420, MM("R$ 10.000", 90, GREEN), anim="stamp")
    linhas = ((53.3, 55.9, 600, "R$ 300/mês", "~2,5 anos", 30 / 30), (57.4, 58.5, 790, "R$ 500/mês", "~1,5 ano", 19 / 30))
    for t0, t1, y, a, b, frac in linhas:
        show(c, t, t0, 140, y, L(a, 58, INK, MARKER), anim="left", d=0.3)
        if t > t0 + 0.3:
            w = 760 * frac * ease_out(prog(t, t0 + 0.3, 1.5))
            rrect(c, 140, y + 45, 760, 40, 10); fs(c, WHITE, 4)
            rrect(c, 140, y + 45, max(w, 4), 40, 10); fs(c, GREEN, 4)
        show(c, t, t1, 560, y, L(b, 58, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 55.0, CX, 960, T("guardando e deixando render", 44, DGRAY), anim="up")
    hero(c, t, 860, FY, 0.4, [(0, "present_l"), (57.4, "thumb")], [(0, "neutral"), (57.4, "happy")], look=-0.6)


def s07(c, t):  # 59.5 - fim  pergunta final
    floor(c)
    show(c, t, 59.6, CX, 320, M("O QUE VOCÊ FARIA", 84, NAVY), anim="stamp")
    show(c, t, 60.3, CX, 430, M("PRIMEIRO COM", 80, NAVY), anim="stamp")
    show(c, t, 61.1, CX, 550, lambda c: hl(c, "R$ 10 MIL GUARDADOS?", 0, 0, 66, LGREEN, GREEN), anim="stamp")
    show(c, t, 62.7, CX, 690, lambda c: hl(c, "COMENTA AÍ", 0, 0, 76, LYELLOW), anim="stamp")
    show(c, t, 59.7, CX, 920, sc(cofre, s=0.7), anim="pop")
    lucas(c, t, 200, 0.55, [(0, "think")], [(0, "think")]); nome(c, 200, "LUCAS", ORANGE)
    bruno(c, t, 840, 0.55, [(0, "arms_up")], [(0, "grin")]); nome(c, 840, "BRUNO", GREEN)


SCENES = [
    (0.0, 14.8, s01), (14.8, 22.2, s02), (22.2, 38.2, s03), (38.2, 47.3, s04), (47.3, 51.0, s05),
    (51.0, 59.5, s06), (59.5, 999.0, s07),
]
