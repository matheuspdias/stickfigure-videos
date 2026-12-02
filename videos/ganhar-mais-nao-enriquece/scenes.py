"""Ganhar mais não te deixa rico. Só TikTok: vertical 1080x1920, ~66 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@sobra.br, "Ganhar mais não te deixa rico", 271 mil views com 26,5 mil seguidores).
Ana (rosa) ganha 3 mil e guarda 300; Bruno (verde) ganha 6 mil e sobra zero. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKD = (0.85, 0.30, 0.52)
PINKISH = (1, 0.8, 0.76)

SFX = [(9.09, "tum"), (28.5, "tum"), (36.64, "soft_ding"), (60.79, "soft_ding")]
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


def ana(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=PINK, fid=4, hair="long", **kw)


def bruno(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def nome(c, s, x, col):
    text(c, s, x, FY + 60, 46, MARKER, col)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 10.2  gancho
    floor(c)
    show(c, t, -1.0, 270, 330, MM("ANA", 64, PINKD), anim="stamp")
    show(c, t, -1.0, 770, 330, MM("BRUNO", 64, GREEN), anim="stamp")
    contador(c, t, 0.0, 1.2, 0, 3000, 270, 440, 74, NAVY)
    contador(c, t, 2.3, 1.2, 0, 6000, 770, 440, 74, NAVY)
    text(c, "/mês", 270, 510, 40, HAND, DGRAY); text(c, "/mês", 770, 510, 40, HAND, DGRAY) if t > 2.3 else None
    show(c, t, 4.1, CX, 650, lambda c: hl(c, "daqui a 5 anos...", 0, 0, 52, LYELLOW), anim="stamp")
    show(c, t, 5.33, CX, 760, M("SÓ UM TEM DINHEIRO", 58, NAVY), anim="stamp")
    show(c, t, 7.64, CX, 860, lambda c: hl(c, "e não é o que ganha mais", 0, 0, 48, PINKISH, RED), anim="stamp")
    show(c, t, 9.09, CX, 960, lambda c: hl(c, "faz a conta comigo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    ana(c, t, 270, 0.42, [(0, "stand")], [(0, "neutral"), (7.64, "happy")], look=0.3)
    bruno(c, t, 770, 0.42, [(0, "stand"), (2.3, "thumb")], [(0, "neutral"), (2.3, "grin"), (7.64, "worried")], look=-0.3)


def s02(c, t):  # 10.2 - 23.9  o aumento e os gastos novos
    floor(c)
    show(c, t, 10.3, CX, 250, lambda c: ribbon(c, "O AUMENTO DO BRUNO", GREEN, 54), anim="stamp")
    show(c, t, 11.0, 300, 400, MM("R$ 3.000", 70, DGRAY), anim="stamp")
    show(c, t, 12.3, 520, 400, lambda c: arrow(c, -50, 0, 50, 0, GREEN, 6), anim="fade")
    show(c, t, 12.5, 760, 400, MM("R$ 6.000", 70, GREEN), anim="stamp")
    show(c, t, 13.0, CX, 490, T("gastos novos por mês:", 44, DGRAY), anim="up")
    show(c, t, 13.9, 220, 600, sc(car, RED, s=0.55), anim="pop")
    show(c, t, 14.8, 360, 600, L("carro: + R$ 1.400", 54, RED, MARKER), anim="left", d=0.3)
    show(c, t, 17.4, 220, 790, sc(apartment, BLUE, "", 3, s=0.4), anim="pop")
    show(c, t, 18.85, 350, 770, L("aluguel subiu: + R$ 900", 45, RED, MARKER), anim="left", d=0.3)
    show(c, t, 20.7, 220, 950, sc(phone, NAVY, s=0.6), anim="pop")
    show(c, t, 22.56, 360, 940, L("delivery: + R$ 700", 54, RED, MARKER), anim="left", d=0.3)
    bruno(c, t, 860, 0.4, [(0, "arms_up"), (13.1, "present_l")], [(0, "grin"), (13.1, "happy")], look=-0.6)


def s03(c, t):  # 23.9 - 29.0  sobra zero
    floor(c)
    show(c, t, 24.0, CX, 330, M("SOMANDO", 60, DGRAY), anim="stamp")
    show(c, t, 24.76, CX, 460, MM("- R$ 3.000", 120, RED), anim="stamp")
    show(c, t, 25.57, CX, 600, T("o aumento inteiro sumiu", 54, INK), anim="up")
    show(c, t, 28.09, CX, 760, M("SOBRA:", 64, NAVY), anim="stamp")
    show(c, t, 28.51, CX, 880, lambda c: hl(c, "R$ 0", 0, 0, 110, PINKISH, RED), anim="stamp")
    bruno(c, t, 820, 0.45, [(0, "shrug"), (28.5, "head")], [(0, "worried"), (28.5, "desperate")], look=-0.5)
    nome(c, "BRUNO", 820, GREEN)


def s04(c, t):  # 29.0 - 34.7  a Ana
    floor(c)
    show(c, t, 29.1, CX, 250, lambda c: ribbon(c, "E A ANA?", PINKD, 60), anim="stamp")
    show(c, t, 29.6, CX, 420, T("continuou com a vida de", 52, DGRAY), anim="up")
    show(c, t, 30.56, CX, 520, MM("R$ 3.000", 90, NAVY), anim="stamp")
    show(c, t, 31.5, CX, 680, T("todo mês guarda", 52, DGRAY), anim="up")
    show(c, t, 32.35, CX, 790, MM("R$ 300", 110, GREEN), anim="stamp")
    show(c, t, 33.72, CX, 900, lambda c: hl(c, "rendendo", 0, 0, 50, LGREEN, GREEN), anim="stamp")
    show(c, t, 32.6, 720, 1180, sc(piggy, GOLD, s=0.6), anim="pop")
    ana(c, t, 260, 0.45, [(0, "stand"), (32.35, "thumb")], [(0, "neutral"), (32.35, "happy")], look=0.4)
    nome(c, "ANA", 260, PINKD)


def s05(c, t):  # 34.7 - 43.2  5 anos depois
    floor(c)
    show(c, t, 34.8, CX, 250, lambda c: ribbon(c, "5 ANOS DEPOIS", NAVY, 60), anim="stamp")
    show(c, t, 35.8, 270, 380, MM("ANA", 60, PINKD), anim="stamp")
    if t > 36.4:
        contador(c, t, 36.5, 1.3, 0, 23000, 270, 480, 76, GREEN)
    show(c, t, 38.0, 770, 380, MM("BRUNO", 60, GREEN), anim="stamp")
    show(c, t, 39.71, 770, 480, MM("R$ 0", 76, RED), anim="stamp")
    show(c, t, 39.0, 770, 560, T("(ganha o dobro)", 40, DGRAY), anim="up")
    show(c, t, 40.65, CX, 720, T("e se ele perder o emprego...", 50, INK), anim="up")
    show(c, t, 41.93, CX, 820, lambda c: hl(c, "as parcelas continuam", 0, 0, 54, PINKISH, RED), anim="stamp")
    ana(c, t, 270, 0.42, [(0, "stand"), (36.6, "arms_up")], [(0, "neutral"), (36.6, "grin")], look=0.3)
    bruno(c, t, 770, 0.42, [(0, "stand"), (39.7, "head")], [(0, "neutral"), (39.7, "shocked"), (41.9, "desperate")], look=-0.3)


def s06(c, t):  # 43.2 - 49.1  a lição
    floor(c)
    show(c, t, 43.3, CX, 330, M("GANHAR MAIS", 96, NAVY), anim="stamp")
    show(c, t, 44.1, CX, 450, M("NÃO TE DEIXA RICO", 74, RED), anim="stamp")
    show(c, t, 45.4, CX, 600, T("o que deixa é a diferença entre", 46, DGRAY), anim="up")
    show(c, t, 47.4, 340, 720, MM("entra", 76, GREEN), anim="stamp")
    show(c, t, 47.9, CX, 720, MM("-", 76, INK), anim="fade")
    show(c, t, 48.3, 700, 720, MM("sai", 76, RED), anim="stamp")
    hero(c, t, 820, FY, 0.45, [(0, "present_l"), (45.4, "finger_up")], [(0, "neutral"), (45.4, "confident")], look=-0.5)


def s07(c, t):  # 49.1 - 62.1  a regra da metade
    floor(c)
    show(c, t, 49.2, CX, 250, lambda c: ribbon(c, "REGRA DO AUMENTO", GOLD, 56), anim="stamp")
    show(c, t, 51.84, 290, 420, MM("½", 100, NAVY), anim="stamp")
    show(c, t, 52.3, 290, 520, T("pra sua vida", 46, DGRAY), anim="up")
    show(c, t, 53.42, 750, 420, MM("½", 100, GREEN), anim="stamp")
    show(c, t, 53.9, 750, 520, T("pro investimento", 46, GREEN), anim="up")
    show(c, t, 55.3, CX, 660, T("se o Bruno guardasse metade:", 48, INK), anim="up")
    show(c, t, 57.93, CX, 760, MM("R$ 1.500/mês", 80, GREEN), anim="stamp")
    show(c, t, 59.4, CX, 860, T("em 5 anos:", 46, DGRAY), anim="up")
    if t > 60.6:
        contador(c, t, 60.7, 1.0, 0, 115000, CX, 990, 110, GREEN)
    bruno(c, t, 860, 0.4, [(0, "think_l"), (60.7, "arms_up")], [(0, "think"), (60.7, "shocked")], look=-0.6)


def s08(c, t):  # 62.1 - fim
    floor(c)
    show(c, t, 62.2, CX, 330, M("VOCÊ JÁ TEVE", 90, NAVY), anim="stamp")
    show(c, t, 62.8, CX, 440, M("UM AUMENTO", 90, NAVY), anim="stamp")
    show(c, t, 63.3, CX, 550, M("QUE SUMIU?", 90, RED), anim="stamp")
    show(c, t, 64.5, CX, 710, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    ana(c, t, 260, 0.45, [(0, "think")], [(0, "think")], look=0.4); nome(c, "ANA", 260, PINKD)
    bruno(c, t, 760, 0.45, [(0, "shrug")], [(0, "worried")], look=-0.4); nome(c, "BRUNO", 760, GREEN)


SCENES = [
    (0.0, 10.2, s01), (10.2, 23.9, s02), (23.9, 29.0, s03), (29.0, 34.7, s04), (34.7, 43.2, s05),
    (43.2, 49.1, s06), (49.1, 62.1, s07), (62.1, 999.0, s08),
]
