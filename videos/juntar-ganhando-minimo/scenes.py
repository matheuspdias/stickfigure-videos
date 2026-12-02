"""Dá pra juntar dinheiro ganhando salário mínimo? Só TikTok: vertical 1080x1920, ~60,2 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (Red, "3 jeitos de juntar dinheiro mesmo ganhando salário mínimo", 43,7 mil curtidas).
Lucas (laranja), 3 atitudes, R$ 6.675 em um ano. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(5.93, "tum"), (19.5, "soft_ding"), (47.3, "tum")]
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


def cofre(c):
    piggy(c, GOLD)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 8.9  gancho
    floor(c)
    show(c, t, -1.0, CX, 230, M("GANHA UM SALÁRIO MÍNIMO", 58, NAVY), anim="stamp")
    contador(c, t, 0.0, 1.4, 0, 1621, CX, 380, 110, NAVY)
    show(c, t, 2.6, CX, 500, lambda c: hl(c, "\"impossível guardar\"", 0, 0, 56, PINKISH, RED), anim="stamp")
    show(c, t, 4.3, 330, 670, MM("3", 160, GOLD), anim="stamp")
    show(c, t, 4.9, 440, 680, L("coisas", 70, GOLD, MARKER), anim="left", d=0.3)
    show(c, t, 5.93, CX, 840, lambda c: hl(c, "QUANTO JUNTOU EM 1 ANO?", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, 7.89, CX, 950, lambda c: hl(c, "faz a conta comigo", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    show(c, t, 6.2, 760, 1180, sc(cofre, s=0.6), anim="pop")
    lucas(c, t, 220, 0.5, [(0, "shrug"), (5.93, "think")], [(0, "sad"), (5.93, "think")], look=0.4)
    nome(c, 220)


def s02(c, t):  # 8.9 - 13.5  o líquido
    floor(c)
    show(c, t, 9.0, CX, 420, MM("R$ 1.621", 100, NAVY), anim="stamp")
    show(c, t, 9.5, CX, 530, T("- INSS R$ 121,58", 54, RED), anim="up")
    show(c, t, 10.5, CX, 690, MM("R$ 1.499", 130, GREEN), anim="stamp")
    show(c, t, 11.3, CX, 800, T("caem na conta", 52, DGRAY), anim="up")
    lucas(c, t, 860, 0.45, [(0, "present_l")], [(0, "neutral")], look=-0.6)


def s03(c, t):  # 13.5 - 26.9  pague-se primeiro
    floor(c)
    show(c, t, 13.6, CX, 250, lambda c: ribbon(c, "1. PAGUE-SE PRIMEIRO", GOLD, 56), anim="stamp")
    show(c, t, 14.6, 220, 470, sc(calendar, "5", NAVY, 80), anim="pop")
    show(c, t, 14.8, 330, 450, L("no dia que cai,", 46, DGRAY), anim="up")
    show(c, t, 16.3, 330, 520, L("separa 10%", 62, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 17.6, 330, 590, L("antes de qualquer conta", 42, DGRAY), anim="up")
    show(c, t, 19.5, CX, 740, MM("R$ 150/mês", 100, GREEN), anim="stamp")
    show(c, t, 21.3, CX, 850, T("parece pouco...", 48, DGRAY), anim="up")
    show(c, t, 22.6, CX, 930, T("rendendo no CDB, em 1 ano:", 46, INK), anim="up")
    show(c, t, 24.7, CX, 1040, lambda c: hl(c, "~R$ 1.890", 0, 0, 72, LGREEN, GREEN), anim="stamp")
    lucas(c, t, 870, 0.42, [(0, "think_l"), (19.5, "thumb")], [(0, "think"), (19.5, "happy")], look=-0.6)


def s04(c, t):  # 26.9 - 36.2  renda extra
    floor(c)
    show(c, t, 27.0, CX, 250, lambda c: ribbon(c, "2. RENDA EXTRA", GOLD, 60), anim="stamp")
    show(c, t, 29.6, 160, 450, sc(check_icon, 36), anim="pop")
    show(c, t, 29.7, 220, 450, L("bico no fim de semana", 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 31.3, 160, 540, sc(check_icon, 36), anim="pop")
    show(c, t, 31.4, 220, 540, L("vender o que não usa", 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 32.8, CX, 720, MM("+ R$ 300/mês", 104, GREEN), anim="stamp")
    show(c, t, 34.4, CX, 840, T("direto pro mesmo lugar", 50, DGRAY), anim="up")
    show(c, t, 34.6, CX, 1010, sc(cofre, s=0.6), anim="pop")
    lucas(c, t, 870, 0.42, [(0, "stand"), (32.8, "arms_up")], [(0, "neutral"), (32.8, "grin")], look=-0.6)


def s05(c, t):  # 36.2 - 43.4  metade do 13º e do terço de férias
    floor(c)
    show(c, t, 36.3, CX, 250, lambda c: ribbon(c, "3. METADE DO EXTRA", GOLD, 58), anim="stamp")
    show(c, t, 37.0, 160, 430, L("½ do 13º", 58, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 37.6, 720, 430, L("R$ 750", 58, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 38.7, 160, 530, L("½ do 1/3 de férias", 50, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 39.4, 720, 530, L("R$ 250", 58, GREEN, MARKER), anim="left", d=0.3)
    line(c, 150, 590, 900, 590, 4, LGRAY) if t > 40.3 else None
    show(c, t, 40.45, CX, 700, MM("= R$ 1.000", 110, GREEN), anim="stamp")
    show(c, t, 41.2, CX, 830, lambda c: hl(c, "que não some em dezembro", 0, 0, 52, LYELLOW), anim="stamp")
    lucas(c, t, 870, 0.42, [(0, "present_l"), (40.45, "thumb")], [(0, "neutral"), (40.45, "happy")], look=-0.6)


def s06(c, t):  # 43.4 - 50.1  o total
    floor(c)
    show(c, t, 43.5, CX, 250, lambda c: ribbon(c, "EM 1 ANO", NAVY, 60), anim="stamp")
    for i, (t0, s) in enumerate(((43.6, "10% rendendo"), (43.8, "+ renda extra"), (44.0, "+ metade do extra"))):
        show(c, t, t0, CX, 400 + i * 60, T(s, 46, DGRAY), anim="up")
    if t > 45.0:
        contador(c, t, 45.2, 2.1, 0, 6675, CX, 700, 150, GREEN)
    show(c, t, 48.7, CX, 870, lambda c: hl(c, "ganhando um salário mínimo", 0, 0, 54, LYELLOW), anim="stamp")
    show(c, t, 45.2, 220, 1150, sc(cofre, s=0.8), anim="pop")
    lucas(c, t, 820, 0.5, [(0, "stand"), (47.3, "arms_up")], [(0, "neutral"), (47.3, "grin")], look=-0.5)


def s07(c, t):  # 50.1 - 57.0  e se o aluguel come tudo?
    floor(c)
    show(c, t, 50.2, CX, 330, M("E SE O ALUGUEL", 80, NAVY), anim="stamp")
    show(c, t, 50.9, CX, 430, M("COME QUASE TUDO?", 74, RED), anim="stamp")
    show(c, t, 52.1, CX, 600, T("começa com", 56, DGRAY), anim="up")
    show(c, t, 52.6, CX, 720, MM("R$ 50", 140, GREEN), anim="stamp")
    show(c, t, 54.1, CX, 880, lambda c: hl(c, "o hábito vale mais que o valor", 0, 0, 52, LYELLOW), anim="stamp")
    hero(c, t, 820, FY, 0.45, [(0, "present_l"), (54.1, "finger_up")], [(0, "neutral"), (54.1, "confident")], look=-0.5)


def s08(c, t):  # 57.0 - fim
    floor(c)
    show(c, t, 57.15, CX, 250, M("VOCÊ TAMBÉM GANHA", 70, NAVY), anim="stamp")
    show(c, t, 58.0, CX, 340, lambda c: hl(c, "UM SALÁRIO MÍNIMO?", 0, 0, 66, LYELLOW), anim="stamp")
    show(c, t, 59.24, CX, 500, M("QUANTO VOCÊ", 84, NAVY), anim="stamp")
    show(c, t, 59.75, CX, 600, M("CONSEGUE GUARDAR", 72, NAVY), anim="stamp")
    show(c, t, 60.56, CX, 700, M("POR MÊS?", 88, GREEN), anim="stamp")
    show(c, t, 61.33, CX, 860, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    show(c, t, 57.2, 720, 1180, sc(cofre, s=0.7), anim="pop")
    lucas(c, t, 260, 0.55, [(0, "thumb")], [(0, "grin")], look=0.4); nome(c, 260)


SCENES = [
    (0.0, 8.9, s01), (8.9, 13.5, s02), (13.5, 26.9, s03), (26.9, 36.2, s04), (36.2, 43.4, s05),
    (43.4, 50.1, s06), (50.1, 57.0, s07), (57.0, 999.0, s08),
]
