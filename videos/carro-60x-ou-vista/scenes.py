"""Mesma parcela, dois finais: 60x x juntar e pagar à vista. Só TikTok: vertical, ~70 s, ESTILO CADERNO. Duas barras lado a lado. Contas em contas.py."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *  # noqa
from contas import net, pmt  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
RUST = (0.62, 0.52, 0.46)
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")
SFX = [(5.72, "tum"), (16.64, "tum"), (42.26, "soft_ding"), (49.25, "tum"), (51.68, "soft_ding"), (69.44, "soft_ding")]


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def bloco(c, x, base, h, w, col, lab="", size=44):
    if h < 3:
        return
    rrect(c, x - w / 2, base - h, w, h, min(10, h / 2)); fs(c, col, 5)
    if lab and h > size + 14:
        text(c, lab, x, base - h / 2 - 2, size, MARKER, (1, 1, 1))


def onibus(c):
    rrect(c, -150, -80, 300, 130, 18); fs(c, BLUE, 6)
    for x in (-128, -66, -4, 58):
        rrect(c, x, -58, 50, 48, 6); fs(c, LBLUE, 4)
    rrect(c, 116, -58, 24, 90, 4); fs(c, LBLUE, 4)
    line(c, -148, 10, 112, 10, 5, YELLOW)
    for x in (-88, 82):
        circle(c, x, 52, 27, INK, 0); circle(c, x, 52, 11, LGRAY, 0)


# linha do tempo dos meses na parte das duas barras
def mes_em(t):
    if t < 29.6:
        return 1
    if t < 40.2:
        return 1 + 30 * prog(t, 29.6, 10.6)
    if t < 43.9:
        return 31
    return 31 + 29 * prog(t, 43.9, 3.4)


BASE, ESC, XA, XB, BW = 980, 0.0043, 270, 760, 250


def valor(c, x, v, col, s):
    """número em cima da barra; quando ela cresce, vai para dentro (não cruza a linha dos 60 mil)"""
    h = max(v * ESC, 14)
    if h > 85:
        text(c, s, x, BASE - h + 42, 47, MARKER, (1, 1, 1))
    else:
        text(c, s, x, BASE - h - 46, 58, MARKER, col)


def duas_barras(c, t):
    m = mes_em(t); mi = int(m + 1e-6)
    fim = t >= 49.12
    line(c, 80, BASE, 960, BASE, 6, INK)
    # mês
    show(c, t, 28.9, CX, 420, lambda c: calendar(c, str(mi), size=80), s=1.05, anim="pop")
    if t >= 28.9:
        text(c, "mês", CX, 312, 46, MARKER, DGRAY)
    # esquerda: o que ele já pagou
    k0 = ease_out(prog(t, 24.81, 0.5))
    pago = pmt * m * k0
    if fim:
        k = 1 - ease_io(prog(t, 49.12, 0.45))
        bloco(c, XA, BASE, pago * ESC * k, BW, RED)
        show(c, t, 49.3, XA, 800, H("R$ 0", 120, PINKISH, RED), anim="stamp")
        text(c, "sobrou na conta", XA, BASE + 42, 46, MARKER, RED)
    else:
        bloco(c, XA, BASE, max(pago * ESC, 14 * k0), BW, RED)
        if t >= 24.81:
            valor(c, XA, pago, RED, reais(pago) if m > 1.01 else "R$ 1.740/mês")
        show(c, t, 23.0, XA, BASE + 42, MM("já pagou", 50, RED), anim="up")
    # direita: o que ela juntou
    j0 = ease_out(prog(t, 29.23, 0.5)) if t < 29.7 else 1
    if t < 41.62:
        g = (net(mi) + (m - mi) * (net(mi + 1) - net(mi)) if m < 31 else net(31)) * j0
    elif t < 43.9:
        g = net(31) - 60000 * ease_io(prog(t, 41.62, 0.8))
    else:
        r = m - 31; ri = int(r + 1e-6)
        g = net(31) - 60000 + net(ri) + (r - ri) * (net(ri + 1) - net(ri))
    if t >= 29.23:
        bloco(c, XB, BASE, max(g * ESC, 14), BW, GREEN)
        if not fim:
            valor(c, XB, g, GREEN, reais(g))
    elif t >= 24.81:
        show(c, t, 24.81, XB, BASE - 60, MM("R$ 1.740/mês", 58, GREEN), anim="up")
    show(c, t, 23.0, XB, BASE + 42, MM("sobrou na conta" if fim else "já juntou", 46 if fim else 50, GREEN), anim="up")
    if fim:
        show(c, t, 51.68, XB, BASE - g * ESC - 72, H("R$ 59 MIL", 88, LGREEN, GREEN), anim="stamp")
    # linha da meta de 60 mil, até a compra
    if 33.6 <= t < 41.7:
        y = BASE - 60000 * ESC
        c.set_dash([16, 12]); line(c, XB - 160, y, XB + 160, y, 5, NAVY); c.set_dash([])
        text(c, "60 mil", XB - 222, y, 38, MARKER, NAVY)


def cena(c, t):
    if t < 21.0:
        text(c, "CARRO DE R$ 60 MIL EM 60x", CX, 230, 60, MARKER, NAVY)
    elif t < 53.3:
        text(c, "MESMO CARRO, MESMO VALOR POR MÊS", CX, 225, 47, MARKER, NAVY)
    elif t < 65.8:
        text(c, "ANTES DE DECIDIR", CX, 230, 64, MARKER, NAVY)

    if t < 7.1:
        B, E = 930, 0.0052
        line(c, 90, B, 950, B, 6, INK)
        k = 0.25 + 0.75 * ease_io(prog(t, 0.0, 1.5))
        v1 = 60000 * k
        v2 = 60000 * (0.12 + 0.88 * ease_io(prog(t, 0.2, 2.9))) + 44318 * ease_out(prog(t, 5.29, 1.0))
        bloco(c, 270, B, v1 * E, 280, NAVY); bloco(c, 760, B, min(v2, 60000) * E, 280, NAVY)
        if v2 > 60000:
            bloco(c, 760, B - 60000 * E, (v2 - 60000) * E, 280, RED, "juros", 60)
        text(c, "R$ %d MIL" % round(v1 / 1000), 270, B - v1 * E - 50, 78, MARKER, NAVY)
        text(c, "R$ %d MIL" % round(v2 / 1000), 760, B - v2 * E - 50, 78, MARKER, RED if v2 > 60500 else NAVY)
        text(c, "o preço", 270, B + 46, 52, MARKER, NAVY); text(c, "o que você paga", 760, B + 46, 52, MARKER, RED)
        show(c, t, 0.0, CX - 275, 1190, sc(car, RED, s=1.05), anim="fade", d=0.01)
        if t < 3.3:
            show(c, t, 1.83, 730, 1180, H("60 VEZES?", 78), anim="stamp")
        else:
            show(c, t, 5.72, 715, 1180, H("+ R$ 44 MIL", 72, PINKISH, RED), anim="stamp")
    elif t < 21.0:
        B, E = 1120, 0.0062
        text(c, "OLHA POR QUÊ", CX, 330, 56, MARKER, RED)
        line(c, 90, B, 430, B, 6, INK)
        bloco(c, 260, B, 60000 * E, 260, NAVY, "o carro", 50)
        text(c, "R$ 60 mil", 260, B - 60000 * E * 0.5 + 58, 42, MARKER, (1, 1, 1))
        jk = ease_io(prog(t, 13.56, 3.6))
        bloco(c, 260, B - 60000 * E, 44318 * E * jk, 260, RED, "juros" if jk > 0.4 else "", 54)
        X = 485
        for t0, s, col, y, z in ((8.06, "sem entrada", INK, 470, 56), (9.04, "2,03% ao mês", INK, 560, 56), (13.56, "5 anos pagando", INK, 790, 56)):
            show(c, t, t0, X, y, L(s, z, col), anim="left", d=0.3)
        show(c, t, 9.3, X, 612, L("média do Banco Central", 36, DGRAY), anim="fade")
        show(c, t, 11.43, 700, 695, H("R$ 1.740/MÊS", 62, PINKISH, RED), anim="stamp")
        show(c, t, 15.31, X, 890, L("só de juros:", 56), anim="left", d=0.3)
        show(c, t, 16.64, 700, 975, H("R$ 44 MIL", 92, PINKISH, RED), anim="stamp")
        show(c, t, 19.09, 700, 1072, MM("+ IOF e tarifas", 56, ORANGE), anim="up")
        hero(c, t, 700, 1345, 0.44, [(7, "think"), (15.5, "head"), (19, "shrug")], [(7, "think"), (15.5, "shocked"), (19, "worried")], look=-0.5)
    elif t < 53.3:
        duas_barras(c, t)
        # personagens e carros embaixo
        idade = prog(t, 30, 17)
        cor = tuple(RED[i] + (RUST[i] - RED[i]) * idade for i in range(3))
        show(c, t, 21.3, XA - 60, 1190, sc(car, cor, s=0.95), anim="pop")
        other(c, t, XA + 140, 1300, 0.52, [(21, "thumb"), (30, "relax"), (49, "shrug")], [(21, "happy"), (33, "worried"), (49, "sad")], shirt=ORANGE, fid=2, look=-0.3)
        if t >= 21.73:
            pose = [(21, "stand"), (29.5, "hold"), (35.4, "relax"), (40.3, "arms_up"), (43.5, "hold"), (51.5, "arms_up")]
            ex = [(21, "happy"), (32.8, "worried"), (36.8, "sad"), (39.6, "grin"), (43.5, "happy"), (51.5, "grin")]
            other(c, t, XB + 130, 1300, 0.52, pose, ex, shirt=PURPLE, hair="long", fid=3, look=-0.3)
        if t < 41.6:
            if t >= 22.67 and t < 28.0:
                show(c, t, 22.67, XB - 70, 1190, sc(car, RED, True, s=0.95), anim="fade")
            show(c, t, 35.0, XB - 75, 1180, sc(onibus, s=0.8), anim="left", t1=40.6)
        else:
            show(c, t, 41.7, XB - 70, 1190, sc(car, RED, s=0.95), anim="right")
            if t < 43.4:
                show(c, t, 42.26, XB, 780, H("À VISTA!", 92, LGREEN, GREEN), anim="stamp")
        if t < 29.0:
            show(c, t, 24.81, CX, 420, H("R$ 1.740 POR MÊS", 78), anim="stamp")
            show(c, t, 25.7, CX, 520, MM("os dois", 56, INK), anim="up")
        if 27.77 <= t < 33.4:
            show(c, t, 28.16, XA, 700, H("PAGA", 76, PINKISH, RED), anim="stamp")
        if 29.4 <= t < 30.0:
            show(c, t, 29.4, XB, 700, H("GUARDA", 76, LGREEN, GREEN), anim="stamp")
        if 29.91 <= t < 33.4:
            show(c, t, 30.08, XB, 660, MM("rendendo", 50, GREEN), anim="up"); show(c, t, 30.76, XB, 725, MM("100% do CDI", 56, GREEN), anim="stamp")
        if 33.66 <= t < 38.3:
            show(c, t, 34.17, XB, 590, H("2 ANOS E MEIO", 54), anim="stamp")
        if 40.3 <= t < 41.62:
            show(c, t, 40.39, XB, 565, H("TEM OS 60 MIL", 58, LGREEN, GREEN), anim="stamp")
        if t >= 49.12:
            show(c, t, 47.93, XA, 600, MM("carro de 5 anos", 48, INK), anim="up")
        if t >= 50.6:
            show(c, t, 50.87, XB, 562, MM("o carro  +", 50, INK), anim="up")
    elif t < 59.2:
        show(c, t, 53.63, 200, 530, sc(suitcase, s=0.72), anim="pop")
        show(c, t, 54.0, 640, 485, MM("precisa pra trabalhar?", 50, INK), anim="up")
        show(c, t, 55.72, 640, 575, H("A CONTA MUDA", 68), anim="stamp")
        k = ease_io(prog(t, 57.1, 1.6))
        show(c, t, 56.66, 220, 890, sc(car, RED, s=0.95), anim="pop")
        show(c, t, 57.0, 665, 795, MM("e se o carro subir 10%?", 46, INK), anim="up")
        show(c, t, 57.4, 665, 905, H("R$ %d MIL" % round(60 + 6 * k), 90, PINKISH, RED), anim="pop")
        hero(c, t, CX, 1310, 0.68, [(53, "present"), (56.6, "finger_up")], [(53, "happy"), (56.6, "think")], look=0.2)
    elif t < 65.8:
        B, E = 1010, 0.0052
        show(c, t, 59.3, CX, 340, H("TEM UM MEIO-TERMO", 72), anim="stamp")
        line(c, 90, B, 950, B, 6, INK)
        text(c, "sem entrada", 270, B + 46, 50, MARKER, RED); text(c, "R$ 30 mil de entrada", 740, B + 46, 46, MARKER, GREEN)
        bloco(c, 270, B, 60000 * E, 270, NAVY, "financia 60", 42); bloco(c, 270, B - 60000 * E, 44318 * E, 270, RED, "juros 44", 44)
        g = ease_out(prog(t, 60.75, 0.5)); f = ease_out(prog(t, 62.12, 0.5)); j = ease_out(prog(t, 64.32, 0.5))
        bloco(c, 760, B, 30000 * E * g, 270, GREEN, "entrada 30", 42); bloco(c, 760, B - 30000 * E, 30000 * E * f, 270, NAVY, "financia 30", 42)
        bloco(c, 760, B - 60000 * E, 22159 * E * j, 270, RED, "juros 22", 40)
        show(c, t, 63.64, 270, 1165, MM("R$ 1.740/mês", 56, RED), anim="up")
        show(c, t, 63.8, 760, 1165, H("R$ 870/MÊS", 66, LGREEN, GREEN), anim="stamp")
        show(c, t, 64.92, CX, 1275, H("METADE DOS JUROS", 72, LYELLOW), anim="stamp")
    else:
        text(c, "E VOCÊ?", CX, 260, 104, MARKER, NAVY)
        show(c, t, 66.3, 250, 435, MM("2 anos e meio", 56, GREEN), anim="up"); show(c, t, 67.65, 250, 520, H("SEM CARRO", 62, LGREEN, GREEN), anim="stamp")
        show(c, t, 68.38, CX - 10, 480, MM("ou", 56, INK), anim="pop")
        show(c, t, 68.59, 765, 435, MM("60 parcelas", 56, RED), anim="up"); show(c, t, 68.7, 765, 520, H("COM CARRO", 62, PINKISH, RED), anim="stamp")
        show(c, t, 69.44, CX, 740, H("COMENTA AÍ", 96), anim="stamp")
        other(c, t, 270, 1300, 0.85, [(65, "think"), (69, "shrug")], [(65, "think"), (69, "happy")], shirt=PURPLE, hair="long", fid=3, look=0.4)
        other(c, t, 760, 1300, 0.85, [(65, "think"), (69, "shrug")], [(65, "think"), (69, "happy")], shirt=ORANGE, fid=2, look=-0.4)
    if 21.0 <= t < 53.3:
        text(c, "exemplo: 2,03% ao mês, sem IOF · CDB já sem IR · preço do carro parado", CX, 1352, 30, HAND, DGRAY)


SCENES = [(0.0, 999.0, cena)]
