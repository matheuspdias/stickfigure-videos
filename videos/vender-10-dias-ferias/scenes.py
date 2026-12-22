"""Vender 10 dias de férias. Só TikTok: vertical 1080x1920, ~76,8 s, ESTILO CADERNO.
Duas barras lado a lado (descansa 30 x vende 10): no pagamento as duas dão R$ 4.000; depois entra o salário dos
10 dias trabalhados (R$ 1.000) só na segunda. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(4.91, "tum"), (29.88, "soft_ding"), (38.01, "tum"), (47.51, "soft_ding"), (72.71, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

XA, XB, BASE, BW, ESC = 290, 750, 950, 230, 0.105


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def fmt(v):
    return "{:,}".format(int(round(v))).replace(",", ".")


def seg(c, x, y0, v, col, lab=None, sub=None, k=1.0):
    """Pedaço de barra começando em y0 (base) e subindo. Devolve o topo."""
    h = v * ESC * k
    if h < 2:
        return y0
    rrect(c, x - BW / 2, y0 - h, BW, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if k > 0.85 and lab:
        text(c, lab, x, y0 - h / 2 + (-18 if sub else 2), 44, MARKER, (1, 1, 1))
        if sub:
            text(c, sub, x, y0 - h / 2 + 28, 34, HAND, (1, 1, 1))
    return y0 - h


def barras(c, t):
    line(c, 130, BASE, 910, BASE, 5, INK)
    text(c, "descansa 30", XA, BASE + 55, 46, MARKER, NAVY)
    text(c, "vende 10", XB, BASE + 55, 46, MARKER, ORANGE)
    hook = t < 8.0
    if hook:
        k = 0.15 + 0.85 * ease_io(prog(t, 0.0, 4.6))
        ya = seg(c, XA, BASE, 4000, NAVY, k=k)
        yb = seg(c, XB, BASE, 4000, ORANGE, k=k)
        text(c, "R$ " + fmt(4000 * k), XA, ya - 44, 56, MARKER, NAVY)
        text(c, "R$ " + fmt(4000 * k), XB, yb - 44, 56, MARKER, ORANGE)
        return
    ya = seg(c, XA, BASE, 3000, NAVY, "3.000", "30 dias", k=ease_out(prog(t, 11.0, 0.6)))
    if t >= 12.88:
        ya = seg(c, XA, ya, 1000, BLUE, "+ 1/3", k=ease_out(prog(t, 12.88, 0.5)))
    if t >= 13.6:
        show(c, t, 13.6, XA, ya - 44, MM("R$ 4.000", 58, NAVY), anim="stamp")
    yb = seg(c, XB, BASE, 2667, ORANGE, "2.667", "20 dias + 1/3", k=ease_out(prog(t, 18.88, 0.7)))
    if t >= 24.59:
        yb = seg(c, XB, yb, 1333, GOLD, "1.333", "10 vendidos", k=ease_out(prog(t, 24.59, 0.6)))
    if 29.07 <= t < 38.0:
        show(c, t, 29.07, XB, yb - 44, MM("R$ 4.000", 58, ORANGE), anim="stamp")
    if t >= 29.88 and t < 38.0:
        k = ease_out(prog(t, 29.88, 0.4))
        line(c, XA + 125, BASE - 420, XA + 125 + 210 * k, BASE - 420, 6, RED)
    if t >= 38.01:
        yb = seg(c, XB, yb, 1000, GREEN, "+ 1.000", "10 dias de trabalho", k=ease_out(prog(t, 38.01, 0.6)))
        show(c, t, 38.6, XB, yb - 44, MM("R$ 5.000", 58, GREEN), anim="stamp")


def cena(c, t):
    text(c, "VENDER 10 DIAS DE FÉRIAS", CX, 230, 60, MARKER, NAVY)
    Y = 1110

    if t < 49.3:
        show(c, t, 8.92, CX, 315, MM("salário R$ 3.000", 50, DGRAY), anim="up")
        barras(c, t)
        if t < 8.0:
            show(c, t, 3.2, CX, Y, T("no dia do pagamento:", 52, INK), anim="up")
            show(c, t, 4.91, CX, Y + 115, H("O MESMO VALOR", 84, PINKISH, RED), anim="stamp")
        elif t < 16.0:
            show(c, t, 11.0, CX, Y, T("30 dias + 1/3 de férias", 52, INK), anim="up")
            show(c, t, 14.5, CX, Y + 80, T("(antes dos descontos)", 44, DGRAY), anim="up")
        elif t < 30.9:
            show(c, t, 17.02, CX, Y, T("20 dias de férias + 10 dias vendidos", 48, INK), anim="up")
            show(c, t, 29.88, CX, Y + 115, H("IGUALZINHO", 84, PINKISH, RED), anim="stamp")
        elif t < 39.0:
            show(c, t, 31.35, CX, Y, MM("cadê o dinheiro a mais?", 56, NAVY), anim="stamp")
            show(c, t, 32.85, CX, Y + 90, T("vem depois: volta 10 dias antes", 48, INK), anim="up")
            show(c, t, 38.01, CX, Y + 185, H("+ R$ 1.000 de salário", 58, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 39.84, CX, Y, MM("vender 10 dias = R$ 1.000", 56, INK), anim="up")
            show(c, t, 43.41, CX, Y + 80, T("o mesmo de 10 dias normais de trabalho", 46, DGRAY), anim="up")
            show(c, t, 47.51, CX, Y + 180, H("trocou descanso por trabalho", 54), anim="stamp")
    elif t < 57.0:
        show(c, t, 49.43, CX, 420, MM("VALE A PENA?", 88, NAVY), anim="stamp")
        show(c, t, 50.95, 250, 640, L("sair do cartão", 60), anim="left", d=0.3)
        show(c, t, 52.05, 250, 725, L("ou do cheque especial", 60), anim="left", d=0.3)
        show(c, t, 53.34, 165, 660, sc(check_icon, 48), anim="pop")
        show(c, t, 54.74, 250, 930, L("gastar mais na viagem", 60), anim="left", d=0.3)
        show(c, t, 56.15, 165, 910, sc(x_icon, 48), anim="stamp")
        show(c, t, 56.15, CX, 1110, H("PENSA BEM", 76, PINKISH, RED), anim="stamp")
    elif t < 72.55:
        show(c, t, 57.3, CX, 380, MM("3 REGRAS", 84, NAVY), anim="stamp")
        for i, (t0, s) in enumerate(((58.33, "no máximo 1/3 das férias"), (60.83, "a empresa não pode obrigar"), (63.22, "o pedido tem prazo"))):
            y = 520 + i * 110
            show(c, t, t0, 150, y, MM("%d" % (i + 1), 68, GOLD), anim="pop")
            show(c, t, t0, 205, y, L(s, 49), anim="left", d=0.3)
        show(c, t, 64.58, CX, 890, H("15 dias antes de fechar", 58), anim="stamp")
        show(c, t, 66.37, CX, 990, H("o seu ano de trabalho", 58), anim="stamp")
        show(c, t, 67.74, CX, 1110, T("15 dias antes das férias", 52, DGRAY), anim="up")
        if t >= 68.4:
            k = ease_out(prog(t, 68.4, 0.35))
            line(c, 290, 1114, 290 + 460 * k, 1114, 8, RED)
        show(c, t, 70.19, CX, 1240, MM("no prazo, não pode recusar", 54, GREEN), anim="stamp")
    else:
        other(c, t, 230, 1290, 0.72, [(72, "think")], [(72, "neutral")], shirt=ORANGE, fid=3, hair="tuft", look=0.4)
        show(c, t, 72.71, CX, 420, MM("VOCÊ VENDERIA 10", 74, ORANGE), anim="stamp")
        show(c, t, 74.25, CX, 540, MM("ou", 60, DGRAY), anim="pop")
        show(c, t, 74.5, CX, 660, MM("DESCANSARIA 30?", 78, NAVY), anim="stamp")
        show(c, t, 75.83, 640, 950, H("COMENTA AÍ", 82), anim="stamp")


SCENES = [(0.0, 999.0, cena)]
