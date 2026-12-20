"""Pedir demissão em janeiro sem cumprir o aviso. Só TikTok: vertical 1080x1920, ~75,6 s, ESTILO CADERNO.
Termo de rescisão que vai sendo preenchido (saldo, 13º, férias = 3.750) e perde 3.000 do aviso -> 750.
Depois: o que não recebe, comparação com aviso cumprido, dispensa do aviso e acordo. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(6.74, "tum"), (28.47, "soft_ding"), (39.51, "tum"), (58.2, "soft_ding"), (70.71, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

RX, RY, RW = 130, 320, 780


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def fmt(v):
    return "{:,}".format(int(round(v))).replace(",", ".")


def recibo(c, t, linhas, total, rh=560):
    """Folha de rescisão. linhas = [(t0, texto, valor, cor)]."""
    rrect(c, RX, RY, RW, rh, 22); fs(c, (1, 1, 1), 5)
    text(c, "TERMO DE RESCISÃO", RX + RW / 2, RY + 62, 44, MARKER, NAVY)
    line(c, RX + 30, RY + 90, RX + RW - 30, RY + 90, 3, LGRAY)
    for i, (t0, s, v, col) in enumerate(linhas):
        if t < t0:
            continue
        y = RY + 150 + i * 72
        a = ease_out(prog(t, t0, 0.3))
        c.save(); c.translate((1 - a) * -40, 0)
        text(c, s, RX + 40, y, 40, MARKER, INK, align="l")
        text(c, v, RX + RW - 40, y, 44, MARKER, col, align="r")
        c.restore()
    if total is not None:
        y = RY + rh - 50
        line(c, RX + 30, y - 50, RX + RW - 30, y - 50, 4, INK)
        text(c, "TOTAL", RX + 40, y, 50, MARKER, NAVY, align="l")
        text(c, "R$ " + fmt(total), RX + RW - 40, y, 60, MARKER, GREEN if total > 1000 else RED, align="r")


def cena(c, t):
    text(c, "PEDIR DEMISSÃO", CX, 220, 66, MARKER, NAVY)
    Y = 1000

    if t < 10.7:
        v = 3750 - 3000 * ease_io(prog(t, 0.3, 3.2))
        linhas = [(-1, "salário + 13º + férias", "3.750", GREEN), (-1, "aviso não cumprido", "- 3.000" if t > 0.6 else "", RED)]
        recibo(c, t, linhas, v, rh=420)
        show(c, t, 3.92, CX, Y - 120, T("sem cumprir o aviso prévio", 52, INK), anim="up")
        show(c, t, 6.74, CX, Y, lambda c: hl(c, "- 1 SALÁRIO INTEIRO", 0, 0, 70, PINKISH, RED), anim="stamp")
        return

    if t < 17.5:
        show(c, t, 10.74, CX, 470, MM("salário R$ 3.000", 64, NAVY), anim="stamp")
        show(c, t, 12.96, 330, 720, sc(calendar, "15", s=1.6), anim="pop")
        show(c, t, 13.47, 640, 690, L("pede demissão", 50), anim="left", d=0.3)
        show(c, t, 14.28, 640, 760, L("em 15 de janeiro", 50, NAVY), anim="left", d=0.3)
        show(c, t, 15.65, CX, Y, lambda c: hl(c, "e quer sair no mesmo dia", 0, 0, 56, LYELLOW), anim="stamp")
        return

    L1 = [(20.17, "15 dias de salário", "1.500", GREEN), (23.61, "13º (1/12)", "250", GREEN),
          (27.27, "férias prop. + 1/3", "2.000", GREEN)]
    if t < 31.4:
        tot = 3750 * ease_out(prog(t, 28.47, 0.8)) if t >= 28.47 else None
        recibo(c, t, L1, tot)
        show(c, t, 17.53, CX, Y + 20, T("o que você recebe:", 52, DGRAY), anim="up")
        return

    if t < 44.7:
        L2 = L1 + [(39.51, "aviso não cumprido", "- 3.000", RED)]
        tot = 3750 - 3000 * ease_io(prog(t, 40.96, 0.9)) if t >= 40.96 else 3750
        recibo(c, t, L2, tot, rh=620)
        show(c, t, 33.24, CX, Y + 40, T("quem pede demissão avisa com 30 dias", 46, INK), anim="up")
        show(c, t, 36.14, CX, Y + 120, T("não cumpriu? a empresa pode descontar", 46, DGRAY), anim="up")
        show(c, t, 43.09, CX, Y + 220, lambda c: hl(c, "sobram R$ 750 (antes do INSS)", 0, 0, 52, PINKISH, RED), anim="stamp")
        return

    if t < 51.7:
        show(c, t, 44.78, CX, 420, M("PEDINDO DEMISSÃO, NÃO TEM:", 52, NAVY), anim="stamp")
        for i, (t0, s) in enumerate(((46.27, "saque do FGTS"), (48.28, "multa de 40%"), (50.37, "seguro-desemprego"))):
            y = 580 + i * 130
            show(c, t, t0, 200, y, L(s, 58), anim="left", d=0.3)
            show(c, t, t0 + 0.2, 880, y - 18, sc(x_icon, 40), anim="stamp")
        return

    if t < 59.2:
        show(c, t, 51.72, CX, 400, M("E SE CUMPRIR O AVISO?", 58, NAVY), anim="stamp")
        show(c, t, 52.0, 280, 520, MM("sem cumprir", 44, DGRAY), anim="up")
        show(c, t, 52.0, 280, 640, MM("R$ 750", 80, RED), anim="pop")
        show(c, t, 53.98, 760, 520, MM("cumprindo", 44, DGRAY), anim="up")
        show(c, t, 55.43, 760, 630, MM("+ R$ 3.000", 56, GREEN), anim="pop")
        show(c, t, 55.6, 760, 690, T("salário do mês", 36, DGRAY), anim="up")
        show(c, t, 57.35, 760, 790, MM("+ R$ 3.983", 56, GREEN), anim="pop")
        show(c, t, 57.5, 760, 850, T("rescisão", 36, DGRAY), anim="up")
        line(c, 520, 480, 520, 880, 4, LGRAY) if t > 53.9 else None
        return

    if t < 70.6:
        show(c, t, 59.27, CX, 400, M("MAIS 2 CAMINHOS", 62, NAVY), anim="stamp")
        def card(y, n, a, b, col):
            def f(c):
                rrect(c, -390, -95, 780, 190, 24); fs(c, (1, 1, 1), 5)
                text(c, n, -340, 22, 80, MARKER, GOLD)
                text(c, a, -280, -12, 44, MARKER, INK, align="l")
                text(c, b, -280, 50, 40, HAND, col, align="l")
            return f
        show(c, t, 61.04, CX, 600, card(600, "1", "empresa dispensa o aviso", "por escrito = sem desconto", GREEN), anim="drop")
        show(c, t, 65.27, CX, 840, card(840, "2", "acordo com a empresa", "saca 80% do FGTS + multa de 20%", GREEN), anim="drop")
        show(c, t, 69.32, CX, 1010, T("(no acordo não tem seguro-desemprego)", 38, DGRAY), anim="up")
        return

    show(c, t, 70.71, CX, 480, M("VAI SAIR DO EMPREGO", 62, NAVY), anim="stamp")
    show(c, t, 71.56, CX, 580, M("EM 2027?", 80, RED), anim="stamp")
    show(c, t, 73.05, CX, 740, lambda c: hl(c, "COMENTA AÍ", 0, 0, 84, LYELLOW), anim="stamp")
    show(c, t, 73.74, CX, 880, T("e manda pra quem tá pensando em sair", 44, DGRAY), anim="up")


SCENES = [(0.0, 999.0, cena)]
