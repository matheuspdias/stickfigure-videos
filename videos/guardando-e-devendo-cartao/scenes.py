"""Guardando dinheiro e devendo no cartão. Só TikTok: vertical, ~68 s, ESTILO CADERNO. Barra do que rende x barra do que a dívida cobra. Contas em contas.py."""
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


SFX = [(4.91, "tum"), (24.56, "tum"), (37.81, "tum"), (50.51, "soft_ding"), (66.75, "soft_ding")]


def eixo(c, b, a="o guardado", d="o cartão"):
    line(c, 90, b, 950, b, 6, INK)
    text(c, a, 270, b + 46, 52, MARKER, GREEN); text(c, d, 760, b + 46, 52, MARKER, RED)


def balde(c, t):
    """balde furado, centrado em (0,0)"""
    poly(c, [(-170, -150), (170, -150), (125, 170), (-125, 170)]); fs(c, LBLUE, 7)
    k = (t * 0.6) % 1
    poly(c, [(-150, -20 + 40 * k), (150, -20 + 40 * k), (125, 170), (-125, 170)]); fs(c, GREEN, 4)
    circle(c, 128, 90, 20, INK, 0)
    for i in range(5):
        u = (t * 1.3 + i * 0.2) % 1
        circle(c, 150 + 130 * u, 95 + 210 * u * u, 15, RED, 3)


def cena(c, t):
    if t < 64.0:
        text(c, "GUARDANDO E DEVENDO?", CX, 230, 70, MARKER, NAVY)
    if 7.3 <= t < 64.0:
        text(c, "exemplo · juros médios do Banco Central, nov/2026", CX, 308, 38, HAND, DGRAY)

    if t < 7.3:
        B, E = 930, 0.115
        eixo(c, B, "guardado", "no cartão")
        k = 0.25 + 0.75 * ease_io(prog(t, 0.0, 3.2)); u = ease_io(prog(t, 4.4, 1.6))
        a, d = 4000 * k + 35 * u, 3000 * k + 459 * u
        pilha(c, 99, 270, B, E, ((0, a, GREEN, ""),)); pilha(c, 99, 760, B, E, ((0, d, RED, ""),))
        text(c, reais(a), 270, B - a * E - 46, 72, MARKER, GREEN); text(c, reais(d), 760, B - d * E - 46, 72, MARKER, RED)
        show(c, t, 4.44, CX, 1100, MM("você está perdendo dinheiro", 58, INK), anim="up")
        show(c, t, 5.63, CX, 1215, H("TODO MÊS", 104, PINKISH, RED), anim="stamp")
    elif t < 12.2:
        show(c, t, 7.9, 290, 560, sc(piggy, s=1.0), anim="pop"); show(c, t, 9.81, 760, 560, sc(card, s=1.5), anim="pop")
        show(c, t, 8.19, 290, 780, MM("R$ 4.000", 84, GREEN), anim="stamp"); show(c, t, 8.96, 290, 870, MM("guardados", 54, INK), anim="up")
        show(c, t, 9.9, 760, 780, MM("R$ 3.000", 84, RED), anim="stamp"); show(c, t, 10.41, 760, 870, MM("no rotativo", 54, INK), anim="up")
        other(c, t, CX, 1290, 0.66, [(7, "stand"), (10, "think")], [(7, "happy")], shirt=ORANGE, fid=2)
    elif t < 37.4:
        B, E = 960, 0.98
        eixo(c, B)
        show(c, t, 12.6, 270, 420, sc(piggy, s=0.55), anim="pop")
        y = pilha(c, t, 270, B, E, ((15.4, 35, GREEN, ""),))
        show(c, t, 15.96, 270, y - 50, MM("+ R$ 35", 80, GREEN), anim="stamp")
        if t >= 24.34:
            v = 459 * ease_out(prog(t, 24.4, 1.4)); pilha(c, 99, 760, B, E, ((0, v, RED, ""),))
            text(c, "- R$ {}".format(int(round(v))), 760, B - v * E - 48, 84, MARKER, RED)
        else:
            show(c, t, 19.27, 760, 620, sc(card, s=1.2), anim="pop")
        Y = 1110
        if t < 18.9:
            show(c, t, 13.48, CX, Y, MM("CDB de 100% do CDI", 58, INK), anim="up")
            show(c, t, 17.54, CX, Y + 90, T("por mês, já sem o imposto", 52, INK), anim="up")
        elif t < 28.3:
            show(c, t, 20.63, CX, Y, H("ROTATIVO: 15% AO MÊS", 74, PINKISH, RED), anim="stamp")
            show(c, t, 26.69, CX, Y + 115, MM("de juros, num mês só", 58, INK), anim="up")
        else:
            show(c, t, 28.38, CX, Y, MM("entram 35, saem 459", 62, INK), anim="up")
            show(c, t, 33.37, CX, Y + 115, H("PERDE R$ 424 POR MÊS", 74, PINKISH, RED), anim="stamp")
    elif t < 39.0:
        c.save(); c.translate(CX - 40, 660); c.scale(1.35, 1.35); balde(c, t); c.restore()
        show(c, t, 37.68, CX, 1140, H("BALDE FURADO", 104), anim="stamp")
    elif t < 48.5:
        show(c, t, 39.23, CX, 420, MM("depois de 30 dias:", 64, INK), anim="up")
        show(c, t, 40.89, CX, 540, H("VAI PRO PARCELADO", 78), anim="stamp")
        show(c, t, 43.58, CX, 690, MM("ainda passa de 9% ao mês", 60, RED), anim="up")
        if t >= 45.8:
            line(c, 170, 1130, 870, 1130, 6, INK)
            pilha(c, t, 330, 1130, 0.044, ((46.06, 3000, RED, "3.000"),), w=250, size=52)
            pilha(c, t, 710, 1130, 0.044, ((47.4, 3000, RED, "3.000"), (47.76, 3000, ORANGE, "+ 3.000")), w=250, size=52)
            text(c, "a dívida", 330, 1176, 48, MARKER, INK); text(c, "o limite da lei", 710, 1176, 48, MARKER, INK)
            show(c, t, 47.98, CX, 1280, MM("só para quando dobra", 60, RED), anim="up")
    elif t < 55.0:
        B, E = 960, 0.12
        show(c, t, 48.91, CX, 415, H("USA O GUARDADO", 80, LGREEN, GREEN), anim="stamp")
        line(c, 90, B, 950, B, 6, INK)
        k = ease_io(prog(t, 50.3, 0.9))
        a, d = 4000 - 3000 * k, 3000 * (1 - k)
        pilha(c, 99, 270, B, E, ((0, a, GREEN, ""),)); text(c, reais(a), 270, B - a * E - 46, 72, MARKER, GREEN)
        pilha(c, 99, 760, B, E, ((0, d, RED, ""),)); text(c, reais(d), 760, B - d * E - 46, 72, MARKER, RED if k < 1 else GREEN)
        text(c, "reserva" if k >= 1 else "guardado", 270, B + 46, 52, MARKER, GREEN); text(c, "dívida", 760, B + 46, 52, MARKER, RED)
        show(c, t, 51.28, CX, 1120, MM("deixa R$ 1.000 de reserva", 60, INK), anim="up")
        show(c, t, 52.77, CX, 1225, T("pra não voltar pro cartão no aperto", 52, INK), anim="up")
    elif t < 60.2:
        show(c, t, 55.12, CX, 440, MM("não dá pra quitar tudo?", 66, INK), anim="up")
        for t0, n, a, b, y in ((56.4, "1", "paga o máximo", "que der", 650), (57.89, "2", "troca o resto por", "dívida mais barata", 890)):
            show(c, t, t0, 180, y + 40, lambda c, n=n: (circle(c, 0, 0, 60, GOLD, 6), text(c, n, 0, -2, 74, MARKER, INK)), anim="pop")
            show(c, t, t0, 280, y, L(a, 64), anim="left", d=0.3); show(c, t, t0 + 0.2, 280, y + 82, L(b, 64, GREEN), anim="left", d=0.3)
    elif t < 64.0:
        show(c, t, 60.43, CX, 450, H("MANDA PRA QUEM", 86), anim="stamp")
        show(c, t, 61.67, 290, 700, sc(piggy, s=0.95), anim="pop"); show(c, t, 61.8, 290, 900, MM("está guardando", 52, GREEN), anim="up")
        show(c, t, 62.35, CX, 720, MM("+", 120, INK), anim="pop")
        show(c, t, 62.52, 760, 700, sc(card, s=1.4), anim="pop"); show(c, t, 62.6, 760, 900, MM("e devendo", 52, RED), anim="up")
        show(c, t, 63.0, CX, 1070, MM("ao mesmo tempo", 66, INK), anim="up")
    else:
        text(c, "QUAL DÍVIDA", CX, 260, 100, MARKER, NAVY)
        show(c, t, 65.51, CX, 410, H("VOCÊ QUER MATAR EM 2027?", 54), anim="stamp")
        for i, (s, col) in enumerate((("cartão", RED), ("empréstimo", ORANGE), ("carro", BLUE), ("casa", GREEN))):
            show(c, t, 64.9 + i * 0.22, 300 + (i % 2) * 440, 580 + (i // 2) * 130, MM(s, 70, col), anim="pop")
        show(c, t, 66.75, 650, 980, H("COMENTA AÍ", 82), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(64, "think"), (66.7, "shrug")], [(64, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
