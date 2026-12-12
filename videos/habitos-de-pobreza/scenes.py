"""Hábitos de pobreza que custam caro. Só TikTok: vertical 1080x1920, ~63,3 s, ESTILO CADERNO, tom provocativo.
Remodelagem de vídeo fora da curva (@cash.metality, "hábitos de POBRESA", 895 mil views com 40,6 mil seguidores),
com o preço de cada hábito por ano. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(3.97, "tum"), (32.94, "tum"), (42.32, "soft_ding"), (53.65, "tum")]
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


HAB = [(7.04, 12.32, "delivery 3x por semana", "R$ 45 cada", 7020),
       (14.11, 19.28, "rolê toda sexta", "só pra acompanhar a turma", 5200),
       (21.05, 25.23, "celular novo todo ano", "em vez de a cada 3", 2000),
       (27.32, 31.42, "assinatura que nem usa", "R$ 80 por mês", 960)]


# ======================================================================= CENAS
def s01(c, t):  # 0 - 6.9  gancho
    floor(c)
    show(c, t, -1.0, CX, 260, M("HÁBITOS DE POBREZA", 74, RED), anim="stamp")
    show(c, t, 0.98, CX, 360, T("parecem normais...", 54, DGRAY), anim="up")
    contador(c, t, 0.0, 3.4, 0, 15180, CX, 500, 110, RED, fmt=lambda v: "- " + reais(v) + "/ano")
    show(c, t, 3.97, CX, 650, lambda c: hl(c, "o 1º você fez essa semana", 0, 0, 56, LYELLOW), anim="stamp")
    voce(c, t, 760, 0.5, [(0, "stand"), (4.0, "head")], [(0, "neutral"), (4.0, "shocked")])


def s02(c, t):  # 6.9 - 32.8  os 4 hábitos
    floor(c)
    tot = 0
    for i, (t0, t1, s, sub, v) in enumerate(HAB):
        y = 300 + i * 165
        show(c, t, t0, 100, y, MM(str(i + 1), 66, RED), anim="stamp")
        show(c, t, t0 + 0.2, 160, y, L(s, 50, INK, MARKER), anim="left", d=0.3)
        show(c, t, t0 + 1.5, 160, y + 55, L(sub, 38, DGRAY), anim="up")
        show(c, t, t1, 920, y + 60, lambda c, v=v: text(c, "-" + reais(v), 0, 0, 56, MARKER, RED, align="r"), anim="stamp")
        if t >= t1:
            tot += v * ease_io(prog(t, t1, 0.6))
    text(c, "por ano: " + reais(tot), CX, 1000, 70, MARKER, RED)
    voce(c, t, 880, 0.34, [(0, "think_l"), (25.2, "head")], [(0, "think"), (25.2, "worried")], look=-0.6)


def s03(c, t):  # 32.8 - 44.6  a soma
    floor(c)
    show(c, t, 32.94, CX, 280, M("SOMANDO", 64, DGRAY), anim="stamp")
    show(c, t, 33.83, CX, 410, MM("+ de R$ 15 mil/ano", 90, RED), anim="stamp")
    show(c, t, 35.97, CX, 520, MM("R$ 1.265 por mês", 70, RED), anim="stamp")
    show(c, t, 38.14, CX, 610, T("saindo sem você perceber", 48, DGRAY), anim="up")
    show(c, t, 40.15, CX, 740, T("investido, em 10 anos:", 52, INK), anim="up")
    if t > 42.2:
        contador(c, t, 42.32, 1.4, 0, 275000, CX, 870, 110, GREEN, fmt=lambda v: "~R$ %d mil" % round(v / 1000))
    show(c, t, 42.4, 800, 1170, sc(piggy, GOLD, s=0.7), anim="pop")
    voce(c, t, 280, 0.48, [(0, "head"), (42.3, "arms_up")], [(0, "shocked"), (42.3, "grin")], look=0.4)


def s04(c, t):  # 44.6 - 51.9  o pior hábito
    floor(c)
    show(c, t, 44.69, CX, 280, M("O PIOR HÁBITO", 78, NAVY), anim="stamp")
    show(c, t, 45.54, CX, 380, T("não custa dinheiro", 54, DGRAY), anim="up")
    show(c, t, 46.65, CX, 510, MM("3h por dia no celular", 70, RED), anim="stamp")
    show(c, t, 48.62, CX, 640, MM("+ de 1.000 horas/ano", 76, RED), anim="stamp")
    show(c, t, 50.11, CX, 760, lambda c: hl(c, "que podiam virar uma habilidade", 0, 0, 48, LYELLOW), anim="stamp")
    show(c, t, 46.7, 760, 1100, sc(phone, NAVY, s=1.0), anim="pop")
    voce(c, t, 300, 0.48, [(0, "stand"), (48.6, "shrug")], [(0, "neutral"), (48.6, "worried")], look=0.4)


def s05(c, t):  # 51.9 - 59.9  a saída
    floor(c)
    show(c, t, 51.99, CX, 280, T("hábito é um", 54, DGRAY), anim="up")
    show(c, t, 52.54, CX, 380, M("PROGRAMA AUTOMÁTICO", 66, NAVY), anim="stamp")
    show(c, t, 53.65, CX, 500, T("você não decide...", 54, INK), anim="up")
    show(c, t, 54.76, CX, 590, lambda c: hl(c, "você REPETE", 0, 0, 66, PINKISH, RED), anim="stamp")
    show(c, t, 55.94, CX, 740, T("não tenta mudar tudo de uma vez", 46, DGRAY), anim="up")
    show(c, t, 58.28, CX, 850, lambda c: hl(c, "troca 1 hábito por mês", 0, 0, 62, LGREEN, GREEN), anim="stamp")
    hero(c, t, 820, FY, 0.45, [(0, "present_l"), (58.3, "thumb")], [(0, "neutral"), (58.3, "happy")], look=-0.5)


def s06(c, t):  # 59.9 - fim
    floor(c)
    show(c, t, 59.99, CX, 330, M("QUAL DESSES", 96, NAVY), anim="stamp")
    show(c, t, 60.55, CX, 450, M("VOCÊ TEM?", 100, RED), anim="stamp")
    show(c, t, 61.44, CX, 610, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    show(c, t, 62.21, CX, 720, T("sem vergonha", 54, DGRAY), anim="up")
    voce(c, t, 300, 0.5, [(0, "shrug")], [(0, "grin")], look=0.4)


SCENES = [
    (0.0, 6.9, s01), (6.9, 32.8, s02), (32.8, 44.6, s03), (44.6, 51.9, s04),
    (51.9, 59.9, s05), (59.9, 999.0, s06),
]
