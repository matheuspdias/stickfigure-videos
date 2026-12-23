"""Pedir demissão na volta das férias. Só TikTok: vertical 1080x1920, ~67,8 s, ESTILO CADERNO.
Duas barras lado a lado (sai no dia x cumpre o aviso), como no vender-10-dias-ferias. "Valores antes dos descontos"
fica escrito na tela enquanto houver conta. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(5.59, "tum"), (28.26, "soft_ding"), (37.96, "tum"), (47.58, "soft_ding"), (63.66, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

XA, XB, BASE, BW, ESC = 290, 750, 950, 240, 0.098


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def seg(c, x, y0, v, col, lab=None, k=1.0):
    h = v * ESC * k
    if h < 2:
        return y0
    rrect(c, x - BW / 2, y0 - h, BW, h, min(10, h / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if k > 0.85 and lab:
        text(c, lab, x, y0 - h / 2 + 2, 36, MARKER, (1, 1, 1))
    return y0 - h


def barras(c, t):
    line(c, 130, BASE, 910, BASE, 5, INK)
    text(c, "sai no dia", XA, BASE + 55, 46, MARKER, RED)
    text(c, "cumpre 30 dias", XB, BASE + 55, 46, MARKER, NAVY)
    if t < 7.3:
        v = 983 * (1 - ease_io(prog(t, 0.6, 5.0)))
        ya = seg(c, XA, BASE, v * 3, RED)     # no gancho a barra é ampliada só para o movimento aparecer
        text(c, reais(v), XA, ya - 48, 72, MARKER, RED)
        show(c, t, -1.0, XB, 760, MM("?", 200, NAVY), anim="pop")
        return
    # A: sai no dia
    if t >= 23.44:
        fall = ease_io(prog(t, 35.96, 1.2)) if t >= 35.96 else 0
        ya = BASE
        for t0, v, col, lab in ((23.44, 400, ORANGE, "salário"), (24.68, 250, BLUE, None), (26.3, 333, GREEN, None)):
            if t >= t0:
                ya = seg(c, XA, ya, v * (1 - fall), col, lab if fall == 0 else None, k=ease_out(prog(t, t0, 0.4)))
        if t >= 27.6:
            text(c, reais(983 * (1 - fall)), XA, ya - 48, 64, MARKER, RED if fall > 0.5 else INK)
        if 33.4 <= t < 38.6:
            show(c, t, 33.4, XA, ya - 150, MM("- R$ 3.000", 60, RED), anim="stamp")
    # B: cumpre o aviso
    if t >= 41.82:
        yb = BASE
        for t0, v, col, lab in ((43.3, 3400, NAVY, "sal. 3.400"), (44.51, 500, BLUE, "13º 500"), (45.83, 667, GREEN, "férias 667")):
            if t >= t0:
                yb = seg(c, XB, yb, v, col, lab, k=ease_out(prog(t, t0, 0.5)))
        if t >= 47.32:
            show(c, t, 47.32, XB, yb - 48, MM("R$ 4.567", 68, GREEN), anim="stamp")


def cena(c, t):
    text(c, "DEMISSÃO NA VOLTA DAS FÉRIAS", CX, 230, 52, MARKER, NAVY)
    Y = 1105

    if 7.3 <= t < 14.9:
        show(c, t, 8.36, CX, 380, MM("salário R$ 3.000", 62, NAVY), anim="up")
        show(c, t, 10.02, 300, 640, sc(suitcase, s=0.95), anim="pop")
        show(c, t, 10.32, 700, 590, MM("30 dias", 72, ORANGE), anim="up")
        show(c, t, 11.17, 700, 680, T("de férias em janeiro", 48, DGRAY), anim="up")
        show(c, t, 11.9, 300, 960, sc(calendar, "3", s=1.3), anim="pop")
        show(c, t, 12.62, 700, 920, MM("voltou", 62, NAVY), anim="up")
        show(c, t, 13.09, 700, 1005, T("em 3 de fevereiro", 48, DGRAY), anim="up")
        show(c, t, 13.9, CX, 1200, H("E PEDIU AS CONTAS", 72, PINKISH, RED), anim="stamp")
        return
    if 14.9 <= t < 21.9:
        show(c, t, 15.22, CX, 420, MM("o dinheiro das férias", 64, NAVY), anim="up")
        for t0, s, ic, y in ((16.55, "já recebeu", check_icon, 610), (18.68, "não precisa devolver", check_icon, 770), (20.33, "não entra de novo", x_icon, 930)):
            show(c, t, t0, 190, y - 8, sc(ic, 48), anim="pop")
            show(c, t, t0, 270, y, lambda c, s=s: text(c, s, 0, 0, 62, MARKER, INK, align="l"), anim="left", d=0.3)
        show(c, t, 21.27, CX, 1130, H("NA RESCISÃO", 76, PINKISH, RED), anim="stamp")
        return

    if t < 49.75:
        if t >= 21.9:
            text(c, "valores antes dos descontos", CX, 310, 42, HAND, DGRAY)
        barras(c, t)
        if t < 7.3:
            show(c, t, 1.96, CX, Y, T("saiu no mesmo dia da volta?", 52, INK), anim="up")
            show(c, t, 5.59, CX, Y + 115, H("RESCISÃO ZERADA", 78, PINKISH, RED), anim="stamp")
        elif t < 29.3:
            show(c, t, 21.99, CX, Y, MM("sobra pouca coisa:", 56, INK), anim="up")
            show(c, t, 23.44, CX, Y + 90, T("dias de salário + 13º + férias novas", 48, DGRAY), anim="up")
            show(c, t, 27.62, CX, Y + 185, H("uns R$ 980", 66), anim="stamp")
        elif t < 38.6:
            show(c, t, 29.63, CX, Y, MM("e o aviso prévio?", 60, NAVY), anim="stamp")
            show(c, t, 31.31, CX, Y + 85, T("não cumpriu? pode descontar 1 salário", 47, DGRAY), anim="up")
            show(c, t, 37.96, CX, Y + 185, H("RESULTADO: ZERO", 70, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 39.46, CX, Y, MM("a mesma pessoa", 58, NAVY), anim="up")
            show(c, t, 41.82, CX, Y + 85, T("trabalha mais 30 dias de aviso", 48, DGRAY), anim="up")
            show(c, t, 47.58, CX, Y + 185, H("uns R$ 4.560", 70, LGREEN, GREEN), anim="stamp")
        return

    if t < 57.4:
        show(c, t, 50.22, CX, 400, MM("avisar durante as férias?", 64, NAVY), anim="stamp")
        show(c, t, 52.85, 190, 602, sc(check_icon, 48), anim="pop")
        show(c, t, 52.85, 270, 610, lambda c: text(c, "avisar, pode", 0, 0, 64, MARKER, INK, align="l"), anim="left", d=0.3)
        show(c, t, 54.68, 190, 762, sc(x_icon, 48), anim="pop")
        show(c, t, 54.68, 270, 770, lambda c: text(c, "os 30 dias não contam", 0, 0, 58, MARKER, INK, align="l"), anim="left", d=0.3)
        show(c, t, 56.13, CX, 1000, H("SÓ CONTAM NA VOLTA", 70), anim="stamp")
        return
    if t < 63.5:
        show(c, t, 57.84, CX, 400, MM("A SAÍDA:", 80, GREEN), anim="stamp")
        show(c, t, 58.78, CX, 580, MM("empresa te dispensa", 66, NAVY), anim="up")
        show(c, t, 60.02, CX, 670, MM("do aviso", 66, NAVY), anim="up")
        show(c, t, 60.49, CX, 830, H("POR ESCRITO", 84), anim="stamp")
        show(c, t, 62.41, CX, 1030, MM("= sem desconto", 72, GREEN), anim="stamp")
        return
    other(c, t, 230, 1290, 0.72, [(63, "think")], [(63, "neutral")], shirt=ORANGE, fid=2, look=0.4)
    show(c, t, 64.0, CX, 410, MM("PEDIRIA DEMISSÃO", 74, NAVY), anim="stamp")
    show(c, t, 64.86, CX, 540, MM("ANTES", 96, ORANGE), anim="stamp")
    show(c, t, 65.45, CX, 650, MM("ou DEPOIS", 96, RED), anim="stamp")
    show(c, t, 66.05, CX, 760, MM("das férias?", 70, NAVY), anim="up")
    show(c, t, 66.82, 640, 990, H("COMENTA AÍ", 82), anim="stamp")


SCENES = [(0.0, 999.0, cena)]
