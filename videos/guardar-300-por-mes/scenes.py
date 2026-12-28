"""Vai guardar R$ 300 por mês em 2027? Só TikTok: vertical, ~71 s, ESTILO CADERNO. Barras ano a ano: depositado + juros. Contas em contas.py."""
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


SFX = [(5.67, "tum"), (20.64, "tum"), (37.75, "soft_ding"), (43.47, "tum"), (69.61, "soft_ding")]
BASE = 960
SALDO = (3792, 7964, 12552, 17599, 23152, 29259, 35977, 43367, 51496, 60437)


def anos(c, t, ate, esc=0.0088, dest=None):
    """ate(i): progresso 0..1 da barra do ano i+1."""
    line(c, 70, BASE, 970, BASE, 6, INK)
    for i, s in enumerate(SALDO):
        k = ate(i); x = 118 + i * 90; dep = 3600 * (i + 1)
        text(c, str(i + 1), x, BASE + 36, 42, MARKER, RED if dest == i else DGRAY)
        if k <= 0:
            continue
        h1, h2 = dep * esc * k, (s - dep) * esc * k
        rrect(c, x - 36, BASE - h1, 72, h1, 6); fs(c, NAVY, 4)
        if h2 > 3:
            rrect(c, x - 36, BASE - h1 - h2, 72, h2, 6); fs(c, GREEN, 4)
    text(c, "anos guardando", CX, BASE + 88, 42, HAND, DGRAY)


def legenda(c, y=400):
    rrect(c, 130, y - 20, 40, 40, 6); fs(c, NAVY, 4); text(c, "você guardou", 190, y - 2, 46, MARKER, NAVY, align="l")
    rrect(c, 570, y - 20, 40, 40, 6); fs(c, GREEN, 4); text(c, "juros", 630, y - 2, 46, MARKER, GREEN, align="l")


def cena(c, t):
    if t < 67.4:
        text(c, "R$ 300 POR MÊS EM 2027", CX, 230, 66, MARKER, NAVY)
    if 7.8 <= t < 28.7:
        text(c, "CDB de 100% do CDI, já sem o imposto · juros de hoje", CX, 308, 38, HAND, DGRAY)
    elif 28.7 <= t < 59.0:
        text(c, "10% ao ano líquido (estimativa) · sem descontar a inflação", CX, 308, 36, HAND, DGRAY)

    if t < 7.8:
        n = 1 + int(11.99 * prog(t, 0.0, 3.6))
        for i in range(12):
            x, y = 165 + (i % 4) * 185, 400 + (i // 4) * 170
            on = i < n
            rrect(c, x, y, 165, 150, 16); fs(c, LGREEN if on else WHITE, 5)
            text(c, ("jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez")[i], x + 82, y + 38, 44, MARKER, NAVY)
            if on:
                text(c, "300", x + 82, y + 98, 56, MARKER, GREEN)
        if t < 3.9:
            text(c, "guardado: " + reais(300 * n), CX, 1010, 76, MARKER, GREEN)
        else:
            show(c, t, 4.18, CX, 1000, MM("e em dezembro você acha que", 56, INK), anim="up")
            show(c, t, 5.67, CX, 1125, H("NÃO VALEU A PENA", 88, PINKISH, RED), anim="stamp")
    elif t < 28.7:
        B, E = 900, 0.105
        line(c, 90, B, 950, B, 6, INK)
        text(c, "você guardou", 270, B + 46, 50, MARKER, NAVY); text(c, "vira", 760, B + 46, 50, MARKER, GREEN)
        y = pilha(c, t, 270, B, E, ((10.45, 3600, NAVY, "12 x 300"),), d=0.8)
        show(c, t, 11.18, 270, y - 48, MM("R$ 3.600", 76, NAVY), anim="stamp")
        y = pilha(c, t, 760, B, E, ((16.0, 3600, NAVY, ""), (16.6, 209, GREEN, "")))
        show(c, t, 16.98, 760, y - 48, MM("R$ 3.809", 76, GREEN), anim="stamp")
        if t < 24.0:
            show(c, t, 18.64, CX, 1070, MM("um ano se segurando pra ganhar", 52, INK), anim="up")
            show(c, t, 20.64, CX, 1175, H("SÓ R$ 200 DE JUROS", 82, PINKISH, RED), anim="stamp")
            show(c, t, 22.74, CX, 1285, T("aí muita gente desiste", 52, INK), anim="up")
        else:
            show(c, t, 24.55, CX, 1070, MM("o 1º ano é sempre assim:", 58, INK), anim="up")
            show(c, t, 26.34, CX, 1185, H("QUEM TRABALHA É VOCÊ", 72), anim="stamp")
    elif t < 50.0:
        legenda(c)
        lim = 30.2 if t < 36.2 else 0
        def ate(i):
            if i < 5:
                return ease_out(prog(t, 30.2 + i * 0.75, 0.6))
            if i < 8:
                return ease_out(prog(t, 36.3 + (i - 5) * 0.4, 0.45))
            return ease_out(prog(t, 42.3 + (i - 8) * 0.5, 0.5))
        anos(c, t, ate, dest=4 if 33.5 <= t < 36.2 else 7 if 36.4 <= t < 42 else 9 if t >= 42.3 else None)
        Y = 1140
        if t < 33.4:
            show(c, t, 30.7, CX, Y, MM("os mesmos R$ 300", 64, INK), anim="up")
        elif t < 36.2:
            show(c, t, 34.07, CX, Y - 10, MM("em 5 anos:", 58, INK), anim="up")
            show(c, t, 34.92, CX, Y + 105, H("R$ 23 MIL", 104, LGREEN, GREEN), anim="stamp")
        elif t < 42.0:
            show(c, t, 36.47, CX, Y - 10, H("ANO 8: A VIRADA", 80), anim="stamp")
            show(c, t, 38.69, CX, Y + 90, MM("juros do ano: 3.790", 56, GREEN), anim="up")
            show(c, t, 40.7, CX, Y + 165, MM("você depositou: 3.600", 56, NAVY), anim="up")
        else:
            show(c, t, 43.47, CX, Y, H("10 ANOS: R$ 60 MIL", 84, LGREEN, GREEN), anim="stamp")
            show(c, t, 45.73, CX, Y + 100, MM("36 mil foi você", 58, NAVY), anim="up")
            show(c, t, 47.93, CX, Y + 175, MM("24 mil foram os juros", 58, GREEN), anim="up")
    elif t < 59.0:
        B, E = 960, 0.08
        show(c, t, 50.1, CX, 400, MM("juros em um ano:", 62, INK), anim="up")
        line(c, 90, B, 950, B, 6, INK)
        text(c, "1º ano", 270, B + 46, 56, MARKER, NAVY); text(c, "10º ano", 760, B + 46, 56, MARKER, GREEN)
        y = pilha(c, t, 270, B, E, ((51.9, 200, NAVY, ""),)); show(c, t, 52.02, 270, y - 48, MM("R$ 200", 78, NAVY), anim="stamp")
        y = pilha(c, t, 760, B, E, ((54.9, 5300, GREEN, ""),), d=0.7); show(c, t, 55.4, 760, y - 48, MM("R$ 5.300", 80, GREEN), anim="stamp")
        show(c, t, 57.1, CX, 1170, H("COM OS MESMOS 300", 74), anim="stamp")
    elif t < 67.4:
        show(c, t, 59.51, CX, 420, MM("a meta de 2027", 66, INK), anim="up")
        show(c, t, 61.13, CX, 510, MM("não é ficar rico", 66, DGRAY), anim="up")
        show(c, t, 62.54, CX, 670, H("É NÃO PARAR", 116, LGREEN, GREEN), anim="stamp")
        show(c, t, 65.0, 270, 1000, sc(phone, s=0.8), anim="pop")
        show(c, t, 65.09, 660, 930, MM("pix automático", 62, NAVY), anim="up")
        show(c, t, 65.94, 660, 1020, MM("no dia que o", 56, INK), anim="up")
        show(c, t, 66.45, 660, 1095, MM("salário cai", 56, INK), anim="up")
    else:
        text(c, "QUANTO VOCÊ", CX, 260, 100, MARKER, NAVY)
        text(c, "CONSEGUE GUARDAR?", CX, 370, 84, MARKER, NAVY)
        for i, (s, col) in enumerate((("R$ 50", BLUE), ("R$ 100", PURPLE), ("R$ 300", ORANGE), ("R$ 500", GREEN))):
            show(c, t, 67.9 + i * 0.25, 300 + (i % 2) * 440, 530 + (i // 2) * 130, MM(s, 84, col), anim="pop")
        show(c, t, 69.61, 650, 960, H("COMENTA O VALOR", 66), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(67, "think"), (69.6, "shrug")], [(67, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
