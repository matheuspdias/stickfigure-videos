"""Morar com os pais até os 30 é vergonha? Só TikTok: vertical 1080x1920, ~73,3 s, ESTILO CADERNO.
Lucas (laranja) sai de casa aos 22 e paga aluguel; Bruno (verde) fica até os 30 e guarda a diferença. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
LX, BX = 270, 770
PINKISH = (1, 0.8, 0.76)

SFX = [(6.91, "tum"), (42.98, "soft_ding"), (51.13, "tum"), (66.79, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def brlk(v):
    return "R$ %d mil" % int(round(v / 1000))


def lucas(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", 0.4)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def bruno(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.4)
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def nome(c, x, s, col):
    text(c, s, x, FY + 60, 46, MARKER, col)


def divisoria(c, y0=400):
    line(c, CX, y0, CX, FY - 20, 4, LGRAY)


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=brlk):
    v = v0 if t < t0 else v0 + (v1 - v0) * ease_io(prog(t, t0, d))
    text(c, fmt(v), x, y, size, MARKER, col)


def idade(v):
    return "%d ANOS" % int(v)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 10.5  gancho: a idade correndo de 22 a 30 já no quadro 0
    floor(c); divisoria(c, 600)
    show(c, t, -1.0, CX, 230, M("MORAR COM OS PAIS", 62, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 310, lambda c: hl(c, "ATÉ OS 30 É VERGONHA?", 0, 0, 58, PINKISH, RED), anim="stamp")
    contador(c, t, 0.0, 6.0, 22, 30, CX, 470, 110, INK, fmt=idade)
    show(c, t, 3.0, LX, 700, sc(moving_box, s=0.7), anim="pop")
    show(c, t, 3.4, LX, 830, MM("SAIU AOS 22", 50, ORANGE), anim="stamp")
    show(c, t, 5.2, BX, 690, sc(house, col=LYELLOW, s=0.85), anim="pop")
    show(c, t, 5.6, BX, 830, MM("FICOU ATÉ 30", 50, GREEN), anim="stamp")
    show(c, t, 6.91, CX, 950, lambda c: hl(c, "QUEM TEM MAIS AOS 30?", 0, 0, 54, LYELLOW), anim="stamp")
    lucas(c, t, LX, 0.55, [(0, "stand"), (3.4, "wave"), (6.91, "think")], [(0, "neutral"), (3.4, "happy"), (6.91, "think")])
    bruno(c, t, BX, 0.55, [(0, "stand"), (5.6, "thumb"), (6.91, "think_l")], [(0, "neutral"), (5.6, "happy"), (6.91, "think")])
    if t > 3.0:
        nome(c, LX, "LUCAS", ORANGE)
    if t > 5.2:
        nome(c, BX, "BRUNO", GREEN)


def s02(c, t):  # 10.5 - 25.3  Lucas paga aluguel e contas
    floor(c)
    show(c, t, 10.6, CX, 250, lambda c: ribbon(c, "LUCAS: SAIU DE CASA", ORANGE, 56), anim="stamp")
    show(c, t, 11.0, 230, 520, sc(apartment, LBLUE, None, 4, s=0.6), anim="pop")
    show(c, t, 13.0, 230, 700, MM("40 m²", 56, NAVY), anim="stamp")
    show(c, t, 14.1, 420, 430, L("aluguel:", 46, DGRAY), anim="up")
    show(c, t, 14.6, 420, 510, L("R$ 2.000", 66, RED, MARKER), anim="left", d=0.3)
    show(c, t, 15.7, 420, 580, L("a média do país", 40, DGRAY), anim="up")
    for i, (t0, s) in enumerate(((17.5, "luz"), (18.1, "água"), (18.9, "internet"), (19.5, "gás"))):
        show(c, t, t0, 420 + (i % 2) * 190, 660 + (i // 2) * 60, L("+ " + s, 44, NAVY), anim="up")
    show(c, t, 20.3, 540, 820, lambda c: hl(c, "+ R$ 400", 0, 0, 56, PINKISH, RED), anim="stamp")
    show(c, t, 21.6, CX, 940, T("por mês:", 46, DGRAY), anim="up")
    show(c, t, 22.0, CX, 1040, MM("R$ 2.400", 100, RED), anim="stamp")
    show(c, t, 23.7, 380, 1130, T("só pro canto dele", 44, DGRAY), anim="up")
    lucas(c, t, 860, 0.5, [(0, "present_l"), (22.0, "head")], [(0, "happy"), (22.0, "worried")], look=-0.6)


def s03(c, t):  # 25.3 - 35.6  Bruno ajuda em casa e guarda a diferença
    floor(c)
    show(c, t, 25.4, CX, 250, lambda c: ribbon(c, "BRUNO: FICOU", GREEN, 58), anim="stamp")
    show(c, t, 25.7, 230, 500, sc(house, col=LYELLOW, s=0.95), anim="pop")
    show(c, t, 26.9, 420, 440, L("não de graça:", 48, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 28.1, 420, 520, L("ajuda em casa", 44, DGRAY), anim="up")
    show(c, t, 29.0, 420, 600, L("R$ 600/mês", 60, ORANGE, MARKER), anim="left", d=0.3)
    show(c, t, 31.2, CX, 760, T("e guarda a diferença:", 48, INK), anim="up")
    show(c, t, 32.5, CX, 870, MM("R$ 1.800/mês", 88, GREEN), anim="stamp")
    show(c, t, 33.8, 230, 1050, sc(piggy, GOLD, s=0.7), anim="pop")
    if t > 34.6:
        k = ease_out(prog(t, 34.6, 0.8))
        arrow(c, 420, 1120, 420, 1120 - 130 * k, GREEN, 10, 0.0)
    show(c, t, 34.7, 470, 1050, L("rendendo", 54, GREEN, MARKER), anim="left", d=0.3)
    bruno(c, t, 860, 0.5, [(0, "stand"), (29.0, "thumb"), (32.5, "arms_up")], [(0, "neutral"), (29.0, "happy"), (32.5, "grin")], look=-0.6)


def s04(c, t):  # 35.6 - 38.1  oito anos depois
    floor(c)
    show(c, t, 35.6, CX, 580, sc(calendar, "8", NAVY, 120), anim="pop")
    show(c, t, 36.0, CX, 820, M("ANOS DEPOIS", 100, NAVY), anim="stamp")
    show(c, t, 37.3, CX, 930, T("os dois fazem 30", 54, DGRAY), anim="up")


def s05(c, t):  # 38.1 - 49.5  o resultado aos 30
    floor(c); line(c, CX, 360, CX, 700, 4, LGRAY)
    show(c, t, 38.2, CX, 250, lambda c: ribbon(c, "AOS 30 ANOS", NAVY, 60), anim="stamp")
    show(c, t, 38.5, LX, 440, T("Lucas pagou", 48, DGRAY), anim="up")
    if t > 38.8:
        contador(c, t, 39.0, 1.6, 0, 230400, LX, 540, 72, RED)
    show(c, t, 40.8, LX, 620, T("de aluguel e contas", 40, DGRAY), anim="up")
    show(c, t, 42.1, BX, 440, T("Bruno tem", 48, DGRAY), anim="up")
    if t > 42.9:
        contador(c, t, 42.98, 1.8, 0, 265479, BX, 540, 72, GREEN)
    else:
        show(c, t, 42.2, BX, 550, sc(qmark, 80, GREEN), anim="pop")
    show(c, t, 45.2, BX, 620, T("guardados", 40, GREEN), anim="up")
    show(c, t, 46.2, CX, 830, sc(apartment, LYELLOW, None, 4, s=0.5), anim="pop")
    show(c, t, 47.4, CX, 990, lambda c: hl(c, "À VISTA", 0, 0, 56, LGREEN, GREEN), anim="stamp")
    lucas(c, t, LX, 0.55, [(0, "stand"), (40.8, "shrug")], [(0, "neutral"), (40.8, "worried")])
    bruno(c, t, BX, 0.55, [(0, "stand"), (43.5, "arms_up")], [(0, "neutral"), (43.5, "grin")], look=-0.4)
    nome(c, LX, "LUCAS", ORANGE); nome(c, BX, "BRUNO", GREEN)


def s06(c, t):  # 49.5 - 64.6  o detalhe: só vale se guardar de verdade
    floor(c)
    if t < 51.0:
        show(c, t, 49.6, CX, 420, M("ENTÃO FICAR", 80, NAVY), anim="stamp")
        show(c, t, 50.1, CX, 530, M("É MELHOR?", 90, NAVY), anim="stamp")
        show(c, t, 50.3, CX, 780, sc(qmark, 200, RED), anim="pop")
        return
    show(c, t, 51.13, CX, 250, lambda c: ribbon(c, "TEM UM DETALHE", RED, 60), anim="stamp")
    show(c, t, 52.4, CX, 400, lambda c: hl(c, "SÓ SE GUARDAR DE VERDADE", 0, 0, 50, LYELLOW), anim="stamp")
    show(c, t, 55.4, CX, 500, T("se gastar a diferença com...", 44, DGRAY), anim="up")
    show(c, t, 56.6, 230, 620, sc(car, RED, s=0.5), anim="pop")
    show(c, t, 57.35, 470, 620, sc(plane, LBLUE, s=0.5), anim="pop")
    show(c, t, 58.2, 690, 620, sc(beer_mug, s=0.5), anim="pop")
    if t > 59.0:
        contador(c, t, 59.4, 1.0, 265479, 0, 380, 810, 76, RED)
        show(c, t, 60.2, 380, 890, T("aos 30", 44, RED), anim="up")
    show(c, t, 60.7, 380, 960, T("igual ao Lucas", 46, DGRAY), anim="up")
    show(c, t, 61.8, 380, 1060, T("e sem aprender", 42, DGRAY), anim="up")
    show(c, t, 62.3, 380, 1110, T("a pagar as contas", 42, DGRAY), anim="up")
    bruno(c, t, 820, 0.55, [(0, "stand"), (56.6, "arms_up"), (59.4, "head")], [(0, "neutral"), (56.6, "grin"), (59.4, "desperate")], look=-0.6)


def s07(c, t):  # 64.6 - 70.2  a frase
    floor(c)
    show(c, t, 64.7, CX, 400, M("MORAR COM OS PAIS", 70, NAVY), anim="stamp")
    show(c, t, 65.6, CX, 510, lambda c: hl(c, "NÃO É VERGONHA", 0, 0, 72, LGREEN, GREEN), anim="stamp")
    show(c, t, 66.79, CX, 680, M("VERGONHA É", 70, NAVY), anim="stamp")
    show(c, t, 68.6, CX, 790, lambda c: hl(c, "NÃO GUARDAR NADA", 0, 0, 72, PINKISH, RED), anim="stamp")
    hero(c, t, CX, FY, 0.75, [(0, "present"), (66.79, "finger_up")], [(0, "neutral"), (66.79, "confident")], look=0)


def s08(c, t):  # 70.2 - fim  pergunta final
    floor(c)
    show(c, t, 70.3, CX, 330, M("SAIU DE CASA", 90, NAVY), anim="stamp")
    show(c, t, 71.2, CX, 450, M("COM QUANTOS ANOS?", 76, RED), anim="stamp")
    show(c, t, 72.4, CX, 620, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 70.4, CX, 880, sc(moving_box, s=1.0), anim="pop")
    lucas(c, t, LX, 0.6, [(0, "shrug")], [(0, "neutral")]); nome(c, LX, "LUCAS", ORANGE)
    bruno(c, t, BX, 0.6, [(0, "thumb")], [(0, "grin")]); nome(c, BX, "BRUNO", GREEN)


SCENES = [
    (0.0, 10.5, s01), (10.5, 25.3, s02), (25.3, 35.6, s03), (35.6, 38.1, s04), (38.1, 49.5, s05),
    (49.5, 64.6, s06), (64.6, 70.2, s07), (70.2, 999.0, s08),
]
