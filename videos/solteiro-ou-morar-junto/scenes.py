"""Morar sozinho ou morar junto: quem junta dinheiro mais rápido? Só TikTok: vertical 1080x1920, ~75,9 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@uborgeess, "Casar, morar junto ou ficar solteiro", 216 mil views com 30 mil seguidores).
Lucas (laranja) sozinho; Ana (rosa) e Bruno (verde) juntos. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKD = (0.85, 0.30, 0.52)
PINKISH = (1, 0.8, 0.76)

SFX = [(4.05, "tum"), (20.39, "soft_ding"), (32.74, "tum"), (56.8, "soft_ding")]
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
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def ana(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=PINK, fid=4, hair="long", **kw)


def bruno(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def nome(c, x, s, col):
    text(c, s, x, FY + 60, 44, MARKER, col)


def pote(c, rot, col):
    rrect(c, -110, -90, 220, 170, 30); fs(c, (1, 1, 1), 0)
    rrect(c, -110, -90, 220, 170, 30); c.set_line_width(6); rgb(c, INK); c.stroke()
    rrect(c, -125, -110, 250, 30, 10); fs(c, col, 5)
    text(c, rot, 0, 10, 40, MARKER, col)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 5.1  gancho
    floor(c)
    show(c, t, -1.0, 250, 300, MM("SOZINHO", 66, ORANGE), anim="stamp")
    show(c, t, 1.2, 520, 300, MM("ou", 46, DGRAY), anim="fade")
    show(c, t, 1.45, 780, 300, MM("JUNTO", 66, GREEN), anim="stamp")
    show(c, t, 2.3, CX, 450, lambda c: hl(c, "QUEM JUNTA MAIS RÁPIDO?", 0, 0, 60, LYELLOW), anim="stamp")
    show(c, t, 4.05, CX, 560, lambda c: hl(c, "faz a conta comigo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    contador(c, t, 0.0, 2.0, 0, 2000, CX, 720, 90, RED)
    text(c, "de contas por mês", CX, 800, 44, HAND, DGRAY)
    lucas(c, t, 250, 0.45, [(0, "shrug")], [(0, "think")], look=0.3)
    ana(c, t, 700, 0.45, [(0, "stand")], [(0, "happy")], look=0.3)
    bruno(c, t, 860, 0.45, [(0, "stand")], [(0, "happy")], look=-0.3)


def s02(c, t):  # 5.1 - 20.2  as contas
    floor(c)
    show(c, t, 5.25, 250, 280, MM("LUCAS", 60, ORANGE), anim="stamp")
    show(c, t, 5.9, 250, 340, T("mora sozinho", 38, DGRAY), anim="up")
    for i, (t0, s) in enumerate(((6.91, "aluguel"), (7.72, "luz"), (8.36, "internet"), (9.43, "mercado"))):
        show(c, t, t0, 250, 430 + i * 60, T(s, 44, INK), anim="up")
    show(c, t, 10.5, 250, 720, MM("R$ 2.000", 70, RED), anim="stamp")
    show(c, t, 12.29, 250, 800, T("tudo dele", 42, RED), anim="up")
    line(c, CX, 260, CX, 900, 3, LGRAY)
    show(c, t, 13.39, 780, 280, MM("ANA + BRUNO", 52, GREEN), anim="stamp")
    show(c, t, 14.24, 780, 340, T("moram juntos", 38, DGRAY), anim="up")
    show(c, t, 15.22, 780, 490, T("as mesmas contas", 44, INK), anim="up")
    show(c, t, 16.5, 780, 580, MM("R$ 2.000", 64, NAVY), anim="stamp")
    show(c, t, 18.0, 780, 650, T("divididas", 42, DGRAY), anim="up")
    show(c, t, 18.98, 780, 740, MM("R$ 1.000 cada", 58, GREEN), anim="stamp")
    lucas(c, t, 250, 0.38, [(0, "stand"), (12.3, "shrug")], [(0, "neutral"), (12.3, "worried")], look=0.3)
    ana(c, t, 700, 0.38, [(0, "stand"), (19.0, "thumb")], [(0, "neutral"), (19.0, "happy")], look=0.3)
    bruno(c, t, 860, 0.38, [(0, "stand"), (19.0, "thumb")], [(0, "neutral"), (19.0, "happy")], look=-0.3)


def s03(c, t):  # 20.2 - 30.9  a vantagem
    floor(c)
    show(c, t, 20.39, CX, 280, T("a favor do casal:", 52, DGRAY), anim="up")
    show(c, t, 20.64, CX, 390, MM("R$ 1.000/mês", 96, GREEN), anim="stamp")
    show(c, t, 22.82, CX, 500, lambda c: hl(c, "R$ 12 mil por ano", 0, 0, 60, LYELLOW), anim="stamp")
    show(c, t, 24.25, CX, 640, T("investindo a diferença, em 5 anos:", 46, INK), anim="up")
    if t > 28.1:
        contador(c, t, 28.17, 1.3, 0, 79577, CX, 770, 110, GREEN, fmt=lambda v: "~R$ %d mil" % round(v / 1000))
    show(c, t, 30.09, CX, 880, lambda c: hl(c, "CADA UM", 0, 0, 64, LGREEN, GREEN), anim="stamp")
    show(c, t, 24.3, 870, 1150, sc(piggy, GOLD, s=0.6), anim="pop")
    ana(c, t, 260, 0.42, [(0, "stand"), (28.2, "arms_up")], [(0, "happy"), (28.2, "grin")], look=0.3)
    bruno(c, t, 420, 0.42, [(0, "stand"), (28.2, "arms_up")], [(0, "happy"), (28.2, "grin")], look=-0.3)


def s04(c, t):  # 30.9 - 41.3  o combinado
    floor(c)
    show(c, t, 31.03, CX, 280, M("O CASAL SEMPRE GANHA?", 62, NAVY), anim="stamp")
    show(c, t, 32.74, CX, 390, MM("NÃO.", 100, RED), anim="stamp")
    show(c, t, 33.21, CX, 510, T("casal não briga por falta de dinheiro", 44, DGRAY), anim="up")
    show(c, t, 35.7, CX, 610, lambda c: hl(c, "briga por falta de COMBINADO", 0, 0, 54, PINKISH, RED), anim="stamp")
    show(c, t, 37.41, 270, 760, T("um gosta de guardar", 40, INK), anim="up")
    show(c, t, 38.73, 770, 760, T("o outro, de aproveitar", 40, INK), anim="up")
    show(c, t, 40.05, CX, 870, lambda c: hl(c, "e a vantagem some", 0, 0, 52, LYELLOW), anim="stamp")
    ana(c, t, 270, 0.42, [(0, "stand"), (37.4, "present")], [(0, "neutral"), (40.0, "worried")], look=0.3)
    bruno(c, t, 770, 0.42, [(0, "stand"), (38.7, "arms_up")], [(0, "neutral"), (38.7, "grin"), (40.0, "worried")], look=-0.3)


def s05(c, t):  # 41.3 - 66.3  os 3 jeitos
    floor(c)
    show(c, t, 41.42, CX, 250, lambda c: ribbon(c, "3 JEITOS DE DIVIDIR", NAVY, 58), anim="stamp")
    show(c, t, 44.45, 110, 400, MM("1", 66, GOLD), anim="stamp")
    show(c, t, 44.6, 170, 400, L("tudo junto: 1 pote só", 50, INK, MARKER), anim="left", d=0.3)
    show(c, t, 48.09, 170, 460, L("só se os dois pensam igual", 38, DGRAY), anim="up")
    show(c, t, 50.61, 110, 570, MM("2", 66, GOLD), anim="stamp")
    show(c, t, 50.8, 170, 570, L("tudo separado", 50, INK, MARKER), anim="left", d=0.3)
    show(c, t, 53.9, 170, 630, L("liberdade, mas nada junto", 38, DGRAY), anim="up")
    show(c, t, 56.8, 110, 740, MM("3", 66, GOLD), anim="stamp")
    show(c, t, 57.0, 170, 740, L("o meio termo", 50, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 58.78, 300, 940, sc(pote, "CASA", NAVY, s=0.8), anim="pop")
    show(c, t, 60.19, 560, 940, sc(pote, "ANA", PINKD, s=0.6), anim="pop")
    show(c, t, 60.6, 780, 940, sc(pote, "BRUNO", GREEN, s=0.6), anim="pop")
    show(c, t, 64.93, CX, 1070, lambda c: hl(c, "o que sobra, cada um decide", 0, 0, 46, LYELLOW), anim="stamp")


def s06(c, t):  # 66.3 - 71.7  e o solteiro?
    floor(c)
    show(c, t, 66.44, CX, 300, M("E O SOLTEIRO?", 80, ORANGE), anim="stamp")
    show(c, t, 67.38, CX, 430, T("paga mais...", 54, RED), anim="up")
    show(c, t, 68.45, CX, 530, lambda c: hl(c, "mas decide tudo sozinho", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, 70.41, CX, 650, T("também tem o seu valor", 48, DGRAY), anim="up")
    lucas(c, t, CX, 0.5, [(0, "stand"), (68.4, "thumb")], [(0, "neutral"), (68.4, "confident")])
    nome(c, CX, "LUCAS", ORANGE)


def s07(c, t):  # 71.7 - fim
    floor(c)
    show(c, t, 71.78, CX, 300, M("E VOCÊ, É O", 84, NAVY), anim="stamp")
    show(c, t, 72.8, CX, 430, MM("1, 2 OU 3?", 100, GOLD), anim="stamp")
    show(c, t, 74.89, CX, 590, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    lucas(c, t, 200, 0.42, [(0, "think")], [(0, "think")], look=0.3)
    ana(c, t, 640, 0.42, [(0, "stand")], [(0, "happy")], look=0.3)
    bruno(c, t, 800, 0.42, [(0, "thumb")], [(0, "grin")], look=-0.3)


SCENES = [
    (0.0, 5.1, s01), (5.1, 20.2, s02), (20.2, 30.9, s03), (30.9, 41.3, s04),
    (41.3, 66.3, s05), (66.3, 71.7, s06), (71.7, 999.0, s07),
]
