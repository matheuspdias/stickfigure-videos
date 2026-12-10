"""CDI ou dividendos? Só TikTok: vertical 1080x1920, ~71,4 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@relatafatos, "CDI ou Dividendos?", 78 mil views com 11,8 mil seguidores).
Contas em contas.py (CDI ~11,6% a.a. líquido; dividendos 8% a.a.; 3 cenários de 10 anos)."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
XL, XR = 280, 760
PINKISH = (1, 0.8, 0.76)

SFX = [(5.04, "tum"), (24.74, "tum"), (44.31, "soft_ding"), (53.77, "tum")]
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


def predio(c, col=LBLUE):
    """Empresa: prédio simples centrado na base (0,0)."""
    rrect(c, -70, -200, 140, 200, 6); fs(c, col, 6)
    for r in range(4):
        for k in range(2):
            rrect(c, -45 + k * 55, -180 + r * 45, 35, 28, 4); fs(c, (1, 1, 1), 3)


def credor(c, t, s, poses, exprs, x=XL, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=NAVY, fid=2, look=0.3, **kw)


def socio(c, t, s, poses, exprs, x=XR, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GOLD, fid=3, hair="tuft", look=-0.3, **kw)


def nomes(c):
    text(c, "CDI", XL, FY + 60, 46, MARKER, NAVY)
    text(c, "DIVIDENDOS", XR, FY + 60, 46, MARKER, GOLD)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 6.2  gancho
    floor(c)
    contador(c, t, 0.0, 1.2, 0, 10000, CX, 260, 110, GREEN)
    show(c, t, 1.11, XL, 420, MM("CDI", 90, NAVY), anim="stamp")
    show(c, t, 1.83, 470, 420, MM("ou", 44, DGRAY), anim="fade")
    show(c, t, 2.22, 760, 420, MM("DIVIDENDOS", 58, GOLD), anim="stamp")
    show(c, t, 3.75, CX, 580, lambda c: hl(c, "QUAL TE DÁ MAIS?", 0, 0, 70, LYELLOW), anim="stamp")
    show(c, t, 5.04, CX, 690, lambda c: hl(c, "faz a conta comigo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    show(c, t, 2.3, 900, 1100, sc(predio, s=0.6), anim="pop")
    credor(c, t, 0.45, [(0, "think")], [(0, "think")])
    socio(c, t, 0.45, [(0, "stand")], [(0, "neutral")])
    nomes(c)


def s02(c, t):  # 6.2 - 24.6  1 ano
    floor(c)
    show(c, t, 6.33, CX, 250, lambda c: ribbon(c, "R$ 10 MIL, 1 ANO", NAVY, 58), anim="stamp")
    show(c, t, 6.5, XL, 400, MM("CDI", 70, NAVY), anim="stamp")
    show(c, t, 9.95, XL, 480, T("~11,6% ao ano", 44, DGRAY), anim="up")
    show(c, t, 11.79, XL, 535, T("já sem imposto", 38, DGRAY), anim="up")
    show(c, t, 13.2, XL, 650, MM("R$ 1.160", 80, GREEN), anim="stamp")
    show(c, t, 15.78, XR, 400, MM("DIVIDENDOS", 60, GOLD), anim="stamp")
    show(c, t, 16.72, XR, 480, T("8% ao ano", 44, DGRAY), anim="up")
    show(c, t, 18.77, XR, 650, MM("R$ 800", 80, GREEN), anim="stamp")
    line(c, CX, 370, CX, 720, 3, LGRAY)
    show(c, t, 20.52, CX, 830, lambda c: hl(c, "o CDI ganhou fácil?", 0, 0, 58, LYELLOW), anim="stamp")
    credor(c, t, 0.42, [(0, "stand"), (20.5, "thumb")], [(0, "neutral"), (20.5, "grin")])
    socio(c, t, 0.42, [(0, "stand"), (20.5, "shrug")], [(0, "neutral"), (20.5, "worried")])
    nomes(c)


def s03(c, t):  # 24.6 - 34.1  emprestar x ser sócio
    floor(c)
    show(c, t, 24.74, CX, 250, M("ESSA CONTA ESCONDE", 64, RED), anim="stamp")
    show(c, t, 25.89, CX, 330, M("UMA COISA", 64, RED), anim="stamp")
    show(c, t, 26.85, XL, 480, MM("CDI", 64, NAVY), anim="stamp")
    show(c, t, 28.0, XL, 570, lambda c: hl(c, "você EMPRESTA", 0, 0, 50, LYELLOW), anim="stamp")
    show(c, t, 29.37, XR, 480, MM("DIVIDENDOS", 56, GOLD), anim="stamp")
    show(c, t, 30.61, XR, 570, lambda c: hl(c, "você vira SÓCIO", 0, 0, 50, LYELLOW), anim="stamp")
    show(c, t, 31.59, CX, 720, T("sócio ganha junto... e perde junto", 46, INK), anim="up")
    credor(c, t, 0.42, [(0, "present")], [(0, "neutral")])
    socio(c, t, 0.42, [(0, "stand"), (30.6, "thumb")], [(0, "neutral"), (30.6, "confident")])
    nomes(c)


CEN = [(37.05, 38.67, "CDI", "previsível", 29974, NAVY),
       (41.37, 45.21, "cresce 6% ao ano", "", 38663, GREEN),
       (47.34, 48.5, "fica parada", "", 21589, GOLD),
       (50.7, 53.77, "vai mal", "corta o dividendo, cai na bolsa", 6430, RED)]


def s04(c, t):  # 34.1 - 57.2  10 anos, 3 cenários
    floor(c)
    show(c, t, 34.27, CX, 250, lambda c: ribbon(c, "10 ANOS, REINVESTINDO", NAVY, 54), anim="stamp")
    for i, (t0, t1, rot, sub, v, col) in enumerate(CEN):
        y = 400 + i * 150
        show(c, t, t0, 110, y, L(rot, 46, INK, MARKER), anim="left", d=0.3)
        if sub:
            show(c, t, t0 + 0.8, 110, y + 50, L(sub, 36, DGRAY), anim="up")
        if t > t1:
            contador(c, t, t1, 1.0, 10000, v, 790, y + 10, 58, col)
    show(c, t, 56.12, CX, 1060, lambda c: hl(c, "de R$ 10 mil pra R$ 6.430", 0, 0, 50, PINKISH, RED), anim="stamp")


def s05(c, t):  # 57.2 - 67.7  a lição
    floor(c)
    show(c, t, 57.35, CX, 300, T("a pergunta não é qual rende mais", 50, DGRAY), anim="up")
    show(c, t, 59.66, CX, 410, lambda c: hl(c, "É QUAL RISCO VOCÊ AGUENTA", 0, 0, 58, LYELLOW), anim="stamp")
    show(c, t, 61.85, XL, 580, MM("CDI", 64, NAVY), anim="stamp")
    show(c, t, 62.58, XL, 660, T("paga pelo seu tempo", 42, NAVY), anim="up")
    show(c, t, 63.95, XR, 580, MM("DIVIDENDO", 58, GOLD), anim="stamp")
    show(c, t, 64.8, XR, 660, T("paga pela sua coragem", 42, GOLD), anim="up")
    show(c, t, 66.55, CX, 800, lambda c: hl(c, "dá pra ter os dois", 0, 0, 60, LGREEN, GREEN), anim="stamp")
    credor(c, t, 0.42, [(0, "stand"), (66.5, "thumb")], [(0, "neutral"), (66.5, "happy")])
    socio(c, t, 0.42, [(0, "stand"), (66.5, "thumb")], [(0, "neutral"), (66.5, "happy")])
    nomes(c)


def s06(c, t):  # 67.7 - fim
    floor(c)
    show(c, t, 67.83, CX, 330, M("E VOCÊ, PREFERE", 76, NAVY), anim="stamp")
    show(c, t, 68.81, 250, 460, MM("EMPRESTAR", 58, NAVY), anim="stamp")
    show(c, t, 69.36, 515, 460, MM("ou", 42, DGRAY), anim="fade")
    show(c, t, 69.58, 780, 460, MM("SER SÓCIO?", 58, GOLD), anim="stamp")
    show(c, t, 70.34, CX, 620, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    credor(c, t, 0.45, [(0, "point_l")], [(0, "grin")])
    socio(c, t, 0.45, [(0, "thumb")], [(0, "grin")])
    nomes(c)


SCENES = [
    (0.0, 6.2, s01), (6.2, 24.6, s02), (24.6, 34.1, s03), (34.1, 57.2, s04),
    (57.2, 67.7, s05), (67.7, 999.0, s06),
]
