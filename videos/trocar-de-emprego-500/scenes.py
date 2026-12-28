"""Vai trocar de emprego por R$ 500 a mais? Só TikTok: vertical, ~64 s, ESTILO CADERNO. Duas barras: pacote atual x novo. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def pilha(c, t, x, base, esc, segs, w=280, size=38, d=0.45):
    """segs: (t0, valor, cor, rótulo). Devolve o topo."""
    y = base
    for t0, v, col, lab in segs:
        if t < t0:
            continue
        k = ease_out(prog(t, t0, d)); h = v * esc * k
        if h >= 3:
            rrect(c, x - w / 2, y - h, w, h, min(10, h / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
            if k > 0.85 and lab:
                text(c, lab, x, y - h / 2 - 2, size, MARKER, (1, 1, 1))
        y -= h
    return y


SFX = [(4.65, "tum"), (22.09, "tum"), (34.0, "tum"), (59.4, "soft_ding"), (62.81, "soft_ding")]
BASE, ESC = 930, 0.125


def eixo(c, a="emprego atual", b="proposta"):
    line(c, 90, BASE, 950, BASE, 6, INK)
    text(c, a, 270, BASE + 46, 50, MARKER, NAVY); text(c, b, 760, BASE + 46, 50, MARKER, GREEN)


def cena(c, t):
    if t < 60.7:
        text(c, "TROCAR DE EMPREGO?", CX, 230, 80, MARKER, NAVY)
    if 6.2 <= t < 60.7:
        text(c, "exemplo · INSS de 2026 · sem outros descontos", CX, 312, 38, HAND, DGRAY)

    if t < 6.2:
        eixo(c)
        k = 0.2 + 0.8 * ease_io(prog(t, 0.0, 1.6)); u = ease_io(prog(t, 4.0, 0.7))
        va = (3000 + 451 * u) * k; vb = (3500 - 309 * u) * k
        ca, cb = (NAVY, GREEN if u < 0.5 else RED)
        pilha(c, 99, 270, BASE, ESC, ((0, va, ca, ""),)); pilha(c, 99, 760, BASE, ESC, ((0, vb, cb, ""),))
        text(c, reais(va), 270, BASE - va * ESC - 48, 74, MARKER, ca); text(c, reais(vb), 760, BASE - vb * ESC - 48, 74, MARKER, cb)
        if t < 3.6:
            show(c, t, 1.75, CX, 1120, H("+ R$ 500 DE SALÁRIO", 78, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 3.7, CX, 1080, MM("e no fim do mês...", 60, INK), anim="up")
            show(c, t, 4.65, CX, 1200, H("PODE SOBRAR MENOS", 80, PINKISH, RED), anim="stamp")
    elif t < 46.0:
        eixo(c)
        y = pilha(c, t, 270, BASE, ESC, ((10.29, 2751, NAVY, "salário 2.751"), (12.8, 700, ORANGE, "vale 700")))
        if t < 10.29:
            show(c, t, 7.17, 270, 760, MM("R$ 3.000", 74, NAVY), anim="stamp")
        show(c, t, 16.0, 270, y - 48, MM("R$ 3.451", 76, NAVY), anim="stamp")
        if t < 25.1:
            show(c, t, 19.74, 760, 760, MM("R$ 3.500", 74, GREEN), anim="stamp")
        else:
            y2 = pilha(c, t, 760, BASE, ESC, ((25.25, 3191, GREEN, "salário 3.191"),))
            show(c, t, 28.58, 760, y2 - 48, MM("R$ 3.191", 76, RED if t >= 33.7 else GREEN), anim="stamp")
        Y = 1110
        if t < 18.2:
            show(c, t, 8.37, CX, Y, T("salário menos o INSS", 52, INK), anim="up")
            show(c, t, 13.66, CX, Y + 100, H("+ VALE DE R$ 700", 72), anim="stamp")
        elif t < 22.7:
            show(c, t, 18.93, CX, Y, MM("chegou a proposta", 62, INK), anim="up")
            show(c, t, 21.84, CX, Y + 115, H("MAS SEM VALE", 88, PINKISH, RED), anim="stamp")
        elif t < 30.7:
            show(c, t, 23.46, CX, Y, MM("os 500 não chegam inteiros", 58, INK), anim="up")
            show(c, t, 26.4, CX, Y + 115, H("VIRAM R$ 440", 84), anim="stamp")
        elif t < 36.6:
            show(c, t, 32.14, CX, Y, MM("o salário subiu, e sobrou", 58, INK), anim="up")
            show(c, t, 33.89, CX, Y + 115, H("R$ 260 A MENOS POR MÊS", 66, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 39.0, CX, Y - 25, MM("pedindo demissão, você perde:", 54, INK), anim="up")
            show(c, t, 40.99, CX, Y + 60, MM("multa do FGTS e seguro-desemprego", 46, RED), anim="up")
            show(c, t, 44.66, CX, Y + 160, H("FÉRIAS: DO ZERO", 72), anim="stamp")
    elif t < 55.6:
        show(c, t, 46.63, CX, 430, MM("então não troca nunca?", 66, INK), anim="up")
        show(c, t, 47.4, CX, 560, H("TROCA, SIM", 104, LGREEN, GREEN), anim="stamp")
        show(c, t, 49.63, CX, 710, MM("mas antes, pergunta:", 62, INK), anim="up")
        for i, (t0, s) in enumerate(((51.21, "quanto é o vale?"), (52.49, "tem plano de saúde?"), (53.94, "quanto custa chegar lá?"))):
            y = 850 + i * 125
            show(c, t, t0, 170, y, lambda c, i=i: (circle(c, 0, 0, 46, GOLD, 6), text(c, str(i + 1), 0, -2, 56, MARKER, INK)), anim="pop")
            show(c, t, t0, 245, y, L(s, 54), anim="left", d=0.3)
    elif t < 60.7:
        eixo(c)
        y = pilha(c, 99, 270, BASE, ESC, ((0, 2751, NAVY, "salário 2.751"), (0, 700, ORANGE, "vale 700")))
        text(c, "R$ 3.451", 270, y - 48, 76, MARKER, NAVY)
        v = 3191 + 264 * ease_io(prog(t, 58.8, 0.8))
        y2 = pilha(c, 99, 760, BASE, ESC, ((0, v, GREEN, "salário"),)); text(c, reais(v), 760, y2 - 48, 76, MARKER, GREEN)
        show(c, t, 56.62, CX, 1100, MM("só pra empatar, a proposta teria que ser", 46, INK), anim="up")
        show(c, t, 58.93, CX, 1210, H("R$ 3.800", 116, LGREEN, GREEN), anim="stamp")
    else:
        text(c, "VOCÊ TROCARIA", CX, 260, 92, MARKER, NAVY)
        show(c, t, 61.8, CX, 430, H("POR QUANTO A MAIS?", 78), anim="stamp")
        for i, (s, col) in enumerate((("+ R$ 300", BLUE), ("+ R$ 500", ORANGE), ("+ R$ 1.000", GREEN))):
            show(c, t, 61.0 + i * 0.25, CX, 590 + i * 110, MM(s, 78, col), anim="pop")
        show(c, t, 62.81, 650, 1000, H("COMENTA AÍ", 82), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(60, "think"), (62.8, "shrug")], [(60, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
