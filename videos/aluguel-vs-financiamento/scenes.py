"""Aluguel x financiamento: luta com placar em 4 rounds. Só TikTok: vertical 1080x1920, ~82 s, ESTILO CADERNO, FORMATO NOVO.
Ideia e números do Matheus (apê de R$ 300 mil, parcela ~R$ 2.000 + R$ 500 de condomínio; em SP o aluguel custa o mesmo).
Placar fixo no topo; cada round dá ponto com som. Resultado: 2 x 1 pro financiamento (round 1 empatado). Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
XL, XR = 270, 770
PINKISH = (1, 0.8, 0.76)

PT_FIN = (41.13, 54.40)
PT_ALU = (70.35,)
SFX = [(22.29, "tum"), (27.71, "tum"), (41.13, "soft_ding"), (42.36, "tum"), (54.40, "soft_ding"),
       (56.06, "tum"), (70.35, "soft_ding"), (71.45, "tum")]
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


def placar(c, t):
    """Placar fixo no topo: ALUGUEL a x f FINANCIAMENTO, com pulo no número quando pontua."""
    a = sum(1 for x in PT_ALU if t >= x)
    f = sum(1 for x in PT_FIN if t >= x)
    rrect(c, 90, 150, 820, 150, 26); fs(c, NAVY, 6)
    text(c, "ALUGUEL", 270, 205, 44, MARKER, (1, 0.78, 0.5))
    text(c, "FINANCIAMENTO", 715, 205, 38, MARKER, (0.6, 0.95, 0.7))

    def num(v, x, ts):
        last = max([z for z in ts if t >= z], default=-9)
        k = 1 + 0.5 * max(0.0, 1 - (t - last) / 0.4)
        c.save(); c.translate(x, 268); c.scale(k, k)
        text(c, str(v), 0, 0, 70, MARKER, (1, 1, 1))
        c.restore()
    num(a, 400, PT_ALU)
    text(c, "x", 500, 268, 50, MARKER, (0.8, 0.8, 0.85))
    num(f, 600, PT_FIN)


def round_tag(c, t, t0, n, nome):
    show(c, t, t0, CX, 390, lambda c: ribbon(c, "ROUND %d: %s" % (n, nome), GOLD, 54), anim="stamp")


def inquilino(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, look=0.3, **kw)


def comprador(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", look=-0.3, **kw)


def nomes(c):
    text(c, "ALUGA", XL, FY + 60, 44, MARKER, ORANGE)
    text(c, "COMPRA", XR, FY + 60, 44, MARKER, GREEN)


def ponto(c, t, t0, quem):
    col = GREEN if quem == "FIN" else ORANGE
    txt = "PONTO PRO FINANCIAMENTO" if quem == "FIN" else "PONTO PRO ALUGUEL"
    show(c, t, t0, CX, 1030, lambda c: hl(c, txt, 0, 0, 52, LGREEN if quem == "FIN" else LYELLOW, col), anim="stamp")


# ======================================================================= CENAS
def s01(c, t):  # 0 - 7.2  gancho
    floor(c); placar(c, t)
    show(c, t, -1.0, CX, 420, M("ALUGUEL OU", 84, ORANGE), anim="stamp")
    show(c, t, 0.85, CX, 520, M("FINANCIAMENTO?", 84, GREEN), anim="stamp")
    show(c, t, 2.05, CX, 650, lambda c: hl(c, "a prova de uma vez por todas", 0, 0, 52, LYELLOW), anim="stamp")
    show(c, t, 4.44, CX, 780, MM("4 ROUNDS", 90, NAVY), anim="stamp")
    show(c, t, 5.63, CX, 880, T("quem perder, perdeu", 48, DGRAY), anim="up")
    show(c, t, -1.0, CX, 1180, sc(house, s=1.0, col=LYELLOW), anim="pop")
    inquilino(c, t, XL - 70, 0.42, [(0, "point_l"), (4.4, "arms_up")], [(0, "confident")])
    comprador(c, t, XR + 70, 0.42, [(0, "point_l"), (4.4, "arms_up")], [(0, "confident")])


def s02(c, t):  # 7.2 - 22.1  apresentação
    floor(c); placar(c, t)
    show(c, t, 7.38, CX, 400, M("APÊ DE R$ 300 MIL", 66, NAVY), anim="stamp")
    show(c, t, 9.3, XR, 520, MM("COMPRA", 56, GREEN), anim="stamp")
    show(c, t, 10.2, XR, 600, T("entrada R$ 75 mil", 42, DGRAY), anim="up")
    show(c, t, 11.86, XR, 690, MM("R$ 2.000/mês", 56, GREEN), anim="stamp")
    show(c, t, 13.48, XR, 760, T("+ R$ 500 condomínio", 38, DGRAY), anim="up")
    show(c, t, 15.53, XL, 520, MM("ALUGA", 56, ORANGE), anim="stamp")
    show(c, t, 17.69, XL, 600, T("em São Paulo...", 42, DGRAY), anim="up")
    show(c, t, 20.33, XL, 690, MM("R$ 2.000/mês", 56, ORANGE), anim="stamp")
    show(c, t, 21.18, XL, 760, T("+ o mesmo condomínio", 38, DGRAY), anim="up")
    line(c, CX, 500, CX, 820, 3, LGRAY)
    inquilino(c, t, XL, 0.42, [(0, "stand"), (20.3, "thumb")], [(0, "neutral")])
    comprador(c, t, XR, 0.42, [(0, "stand"), (11.9, "thumb")], [(0, "neutral")])
    nomes(c)


def s03(c, t):  # 22.1 - 27.5  round 1
    floor(c); placar(c, t)
    round_tag(c, t, 22.29, 1, "O MÊS")
    show(c, t, 23.87, XL, 560, MM("R$ 2.000", 72, ORANGE), anim="stamp")
    show(c, t, 24.56, CX, 560, MM("x", 50, DGRAY), anim="fade")
    show(c, t, 24.85, XR, 560, MM("R$ 2.000", 72, GREEN), anim="stamp")
    show(c, t, 25.54, CX, 720, lambda c: hl(c, "EMPATE", 0, 0, 90, LYELLOW), anim="stamp")
    show(c, t, 26.39, CX, 830, T("ninguém pontua", 48, DGRAY), anim="up")
    inquilino(c, t, XL, 0.42, [(0, "stand"), (25.5, "shrug")], [(0, "neutral")])
    comprador(c, t, XR, 0.42, [(0, "stand"), (25.5, "shrug")], [(0, "neutral")])
    nomes(c)


def s04(c, t):  # 27.5 - 42.2  round 2
    floor(c); placar(c, t)
    round_tag(c, t, 27.71, 2, "O TEMPO")
    show(c, t, 29.46, XL, 510, T("aluguel sobe todo ano", 40, ORANGE), anim="up")
    show(c, t, 31.57, XR, 510, T("parcela não sobe", 40, GREEN), anim="up")
    if t > 32.8:
        text(c, "10 anos", XL, 600, 38, HAND, DGRAY)
        contador(c, t, 32.89, 1.2, 2000, 3136, XL, 680, 64, RED, fmt=lambda v: reais(round(v / 100) * 100))
    if t > 35.8:
        text(c, "30 anos", XL, 760, 38, HAND, DGRAY)
        contador(c, t, 35.88, 1.3, 3100, 7709, XL, 840, 64, RED, fmt=lambda v: reais(round(v / 100) * 100))
    show(c, t, 32.2, XR, 680, MM("R$ 2.000", 64, GREEN), anim="stamp")
    show(c, t, 39.16, XR, 840, MM("R$ 0", 80, GREEN), anim="stamp")
    show(c, t, 39.97, XR, 910, T("o apê é dele", 40, GREEN), anim="up")
    line(c, CX, 490, CX, 940, 3, LGRAY)
    ponto(c, t, 41.13, "FIN")
    inquilino(c, t, XL, 0.4, [(0, "stand"), (36.7, "head")], [(0, "neutral"), (36.7, "shocked")])
    comprador(c, t, XR, 0.4, [(0, "stand"), (39.2, "arms_up")], [(0, "neutral"), (39.2, "grin")])
    nomes(c)


def s05(c, t):  # 42.2 - 55.9  round 3
    floor(c); placar(c, t)
    round_tag(c, t, 42.36, 3, "A ENTRADA")
    show(c, t, 44.34, CX, 510, T("o inquilino guardou a entrada rendendo", 42, DGRAY), anim="up")
    if t < 49.4:
        contador(c, t, 45.41, 1.0, 0, 75000, CX, 640, 96, GREEN)
    else:
        contador(c, t, 49.42, 4.0, 75000, 0, CX, 640, 96, RED)
    show(c, t, 47.8, CX, 760, T("parece esperto...", 48, INK), anim="up") if t < 49.4 else None
    show(c, t, 49.42, CX, 760, T("tirando pra cobrir o aluguel que sobe", 42, DGRAY), anim="up")
    show(c, t, 52.2, CX, 870, lambda c: hl(c, "em ~21 anos, acaba", 0, 0, 58, PINKISH, RED), anim="stamp")
    ponto(c, t, 54.40, "FIN")
    show(c, t, 45.4, 860, 1170, sc(piggy, GOLD, s=0.6), anim="pop")
    inquilino(c, t, 250, 0.42, [(0, "thumb"), (49.4, "stand"), (52.2, "head")], [(0, "confident"), (52.2, "desperate")])


def s06(c, t):  # 55.9 - 71.3  round 4
    floor(c); placar(c, t)
    round_tag(c, t, 56.06, 4, "A LIBERDADE")
    for i, (t0, s) in enumerate(((59.14, "muda de bairro"), (59.86, "de cidade"), (60.84, "de emprego"))):
        show(c, t, t0, 100, 510 + i * 70, L(s, 44, ORANGE, MARKER), anim="left", d=0.3)
    show(c, t, 61.65, 100, 730, L("sem dívida de 30 anos", 40, DGRAY), anim="up")
    show(c, t, 64.46, XR, 520, T("comprador paga", 40, DGRAY), anim="up")
    if t > 64.7:
        contador(c, t, 64.8, 1.2, 0, 712000, XR, 600, 56, RED, fmt=lambda v: "R$ %d mil" % round(v / 1000))
    show(c, t, 66.25, XR, 670, T("por um apê de 300", 38, DGRAY), anim="up")
    show(c, t, 67.96, XR, 760, lambda c: hl(c, "~R$ 490 mil de juros", 0, 0, 42, PINKISH, RED), anim="stamp")
    ponto(c, t, 70.35, "ALU")
    inquilino(c, t, XL, 0.4, [(0, "stand"), (58.2, "wave"), (70.3, "arms_up")], [(0, "happy"), (70.3, "grin")])
    comprador(c, t, XR, 0.4, [(0, "stand"), (64.5, "head")], [(0, "neutral"), (64.5, "worried")])
    nomes(c)


def s07(c, t):  # 71.3 - 76.2  resultado
    floor(c); placar(c, t)
    show(c, t, 71.45, CX, 470, MM("2 x 1", 160, GREEN), anim="stamp")
    show(c, t, 72.01, CX, 600, M("PRO FINANCIAMENTO", 66, GREEN), anim="stamp")
    show(c, t, 73.28, CX, 740, T("pelo menos quando o aluguel", 46, DGRAY), anim="up")
    show(c, t, 74.39, CX, 810, lambda c: hl(c, "custa o mesmo que a parcela", 0, 0, 52, LYELLOW), anim="stamp")
    inquilino(c, t, XL, 0.42, [(0, "shrug")], [(0, "sad")])
    comprador(c, t, XR, 0.42, [(0, "arms_up")], [(0, "grin")])
    nomes(c)


def s08(c, t):  # 76.2 - fim
    floor(c); placar(c, t)
    show(c, t, 76.31, CX, 430, T("agora eu quero saber de você:", 52, DGRAY), anim="up")
    show(c, t, 77.72, CX, 500, M("TEM CORAGEM DE DIZER", 64, NAVY), anim="stamp")
    show(c, t, 79.68, CX, 590, M("POR QUE PREFERE", 70, NAVY), anim="stamp")
    show(c, t, 80.57, CX, 700, MM("ALUGAR", 76, ORANGE), anim="stamp")
    show(c, t, 81.08, CX, 770, MM("ou", 42, DGRAY), anim="fade")
    show(c, t, 81.21, CX, 840, MM("COMPRAR?", 76, GREEN), anim="stamp")
    show(c, t, 81.5, CX, 970, lambda c: hl(c, "COMENTA AÍ", 0, 0, 72, LYELLOW), anim="stamp")
    inquilino(c, t, XL, 0.36, [(0, "point_l")], [(0, "confident")])
    comprador(c, t, XR, 0.36, [(0, "point_l")], [(0, "confident")])
    nomes(c)


SCENES = [
    (0.0, 7.2, s01), (7.2, 22.1, s02), (22.1, 27.5, s03), (27.5, 42.2, s04),
    (42.2, 55.9, s05), (55.9, 71.3, s06), (71.3, 76.2, s07), (76.2, 999.0, s08),
]
