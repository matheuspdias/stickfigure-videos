"""Vai mudar de cidade por R$ 1.500 a mais? Só TikTok: vertical, ~65 s, ESTILO CADERNO. Barra dos 1.500 sendo comida e 24 meses pagando a mudança. Contas em contas.py."""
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


SFX = [(3.67, "tum"), (34.18, "tum"), (44.19, "tum"), (58.62, "soft_ding"), (64.38, "soft_ding")]
BASE, ESC = 1000, 0.37
ITENS = ((15.1, 183, DGRAY, "desconto 183"), (20.07, 700, RED, "aluguel 700"), (23.57, 200, ORANGE, "mercado 200"), (26.34, 250, PURPLE, "viagens 250"))


def meses(c, n, y0=420):
    for i in range(24):
        x, y = 130 + (i % 6) * 133, y0 + (i // 6) * 122
        on = i < n
        rrect(c, x, y, 118, 106, 14); fs(c, LYELLOW if on else WHITE, 4)
        text(c, str(i + 1), x + 59, y + 51, 54, MARKER, INK if on else LGRAY)


def cena(c, t):
    if t < 61.4:
        text(c, "MUDAR DE CIDADE?", CX, 230, 86, MARKER, NAVY)
    if 6.6 <= t < 61.4:
        text(c, "valores de exemplo · INSS de 2026", CX, 312, 38, HAND, DGRAY)

    if t < 6.6:
        k = 0.2 + 0.8 * ease_io(prog(t, 0.0, 2.0)); u = ease_io(prog(t, 3.0, 0.7))
        if u < 1:
            c.save(); c.translate(-1100 * u, 0)
            line(c, 90, 950, 950, 950, 6, INK)
            a, b = 3000 * k, 4500 * k
            pilha(c, 99, 270, 950, 0.115, ((0, a, NAVY, ""),)); pilha(c, 99, 760, 950, 0.115, ((0, b, GREEN, ""),))
            text(c, reais(a), 270, 950 - a * 0.115 - 48, 74, MARKER, NAVY); text(c, reais(b), 760, 950 - b * 0.115 - 48, 74, MARKER, GREEN)
            text(c, "aqui", 270, 996, 54, MARKER, NAVY); text(c, "outra cidade", 760, 996, 54, MARKER, GREEN)
            show(c, t, 1.62, CX, 1150, H("+ R$ 1.500", 96, LGREEN, GREEN), anim="stamp")
            c.restore()
        if u > 0:
            c.save(); c.translate(1100 * (1 - u), 0)
            meses(c, int(24 * prog(t, 3.4, 1.8)), 350)
            c.restore()
            show(c, t, 3.67, CX, 980, H("2 ANOS", 130, PINKISH, RED), anim="stamp")
            show(c, t, 4.57, CX, 1140, MM("só pra pagar a mudança", 62, INK), anim="up")
    elif t < 11.8:
        show(c, t, 7.0, CX, 430, MM("hoje: R$ 3.000", 78, NAVY), anim="up")
        show(c, t, 8.61, CX, 560, MM("a proposta:", 60, INK), anim="up")
        show(c, t, 9.25, CX, 690, H("R$ 4.500", 120, LGREEN, GREEN), anim="stamp")
        show(c, t, 10.66, CX, 830, MM("em outra cidade", 62, INK), anim="up")
        show(c, t, 10.79, 700, 1090, sc(suitcase, s=1.2), anim="drop")
        other(c, t, 360, 1290, 0.72, [(6, "stand"), (10.6, "think")], [(6, "happy")], shirt=ORANGE, fid=2, look=0.4)
    elif t < 35.9:
        X, W = 260, 300
        top = BASE - 1500 * ESC * ease_out(prog(t, 11.9, 0.6))
        rrect(c, X - W / 2, top, W, BASE - top, 12); fs(c, LGREEN, 5)
        line(c, 80, BASE, 960, BASE, 6, INK)
        text(c, "+ R$ 1.500", X, top - 44, 68, MARKER, GREEN)
        y, som = BASE, 0
        for t0, v, col, lab in ITENS:
            if t < t0:
                break
            h = v * ESC * ease_out(prog(t, t0, 0.45)); som += v
            if h > 3:
                rrect(c, X - W / 2, y - h, W, h, min(8, h / 2)); fs(c, col, 4)
                if h > 45:
                    text(c, lab, X, y - h / 2 - 2, 40, MARKER, (1, 1, 1))
            y -= h
        if t >= 15.1:
            text(c, "sobra {}".format("{:,}".format(1500 - som).replace(",", ".")), X, (top + y) / 2 - 2, 40 if som > 1300 else 46, MARKER, GREEN)
        R = 440
        if t < 17.2:
            show(c, t, 12.62, R, 620, L("primeiro, o desconto", 50, INK), anim="left", d=0.3)
            show(c, t, 15.4, R, 720, L("caem R$ 1.317", 70, GREEN), anim="left", d=0.3)
        elif t < 28.4:
            show(c, t, 17.87, R, 460, L("a vida lá:", 62, INK), anim="left", d=0.3)
            for t0, s, col, yy in ((18.92, "+ aluguel: 700", RED, 590), (21.86, "+ mercado e", ORANGE, 700), (22.42, "   transporte: 200", ORANGE, 770), (24.68, "+ viagens: 250", PURPLE, 880)):
                show(c, t, t0, R, yy, L(s, 58, col), anim="left", d=0.3)
        else:
            show(c, t, 28.6, 690, 520, MM("gasto a mais:", 58, INK), anim="up")
            show(c, t, 29.66, 690, 640, H("R$ 1.150", 90, PINKISH, RED), anim="stamp")
        show(c, t, 33.67, CX, 1110, MM("dos R$ 1.500, sobraram", 58, INK), anim="up")
        show(c, t, 34.18, CX, 1230, H("R$ 167 POR MÊS", 92), anim="stamp")
    elif t < 41.3:
        show(c, t, 36.35, CX, 430, MM("e ainda tem a mudança:", 66, INK), anim="up")
        for t0, x, y in ((37.3, 330, 690), (37.6, 520, 690), (37.9, 710, 690)):
            show(c, t, t0, x, y, sc(moving_box, s=0.85), anim="drop")
        show(c, t, 37.45, CX, 900, T("caminhão, móveis, primeiros gastos", 54, INK), anim="up")
        show(c, t, 40.18, CX, 1070, H("R$ 4.000", 134, PINKISH, RED), anim="stamp")
    elif t < 47.4:
        n = int(24 * prog(t, 41.6, 3.2))
        meses(c, n, 380)
        text(c, "R$ 167 x {} = {}".format(n, reais(min(4000, n * 166.7))), CX, 935, 66, MARKER, GREEN)
        show(c, t, 45.47, CX, 1060, MM("só pra empatar:", 60, INK), anim="up")
        show(c, t, 46.58, CX, 1200, H("2 ANOS", 130, PINKISH, RED), anim="stamp")
    elif t < 61.4:
        if t < 54.4:
            show(c, t, 47.82, CX, 430, MM("então não vale a pena?", 66, INK), anim="up")
            show(c, t, 48.71, CX, 565, H("DEPENDE", 116), anim="stamp")
            show(c, t, 49.63, CX, 720, MM("pode valer muito, se:", 58, INK), anim="up")
            for t0, s, y in ((50.01, "tem mais vaga na sua área", 850), (52.02, "o salário vai crescer", 965)):
                show(c, t, t0, 150, y - 4, sc(check_icon, 38), anim="pop"); show(c, t, t0, 220, y, L(s, 56), anim="left", d=0.3)
        else:
            show(c, t, 54.79, CX, 430, MM("antes de aceitar, pede:", 64, INK), anim="up")
            show(c, t, 56.2, CX, 570, H("AJUDA DE CUSTO", 90, LGREEN, GREEN), anim="stamp")
            show(c, t, 57.1, CX, 810, sc(moving_box, s=1.0), anim="drop")
            show(c, t, 58.32, CX, 1010, MM("a empresa paga os R$ 4.000?", 56, INK), anim="up")
            show(c, t, 60.15, CX, 1130, H("COMEÇA SEM DÍVIDA", 78), anim="stamp")
    else:
        text(c, "VOCÊ MUDARIA", CX, 260, 94, MARKER, NAVY)
        show(c, t, 63.27, CX, 430, H("POR QUANTO A MAIS?", 78), anim="stamp")
        for i, (s, col) in enumerate((("+ R$ 1.000", BLUE), ("+ R$ 1.500", ORANGE), ("+ R$ 3.000", GREEN))):
            show(c, t, 62.0 + i * 0.25, CX, 590 + i * 110, MM(s, 78, col), anim="pop")
        show(c, t, 64.38, 650, 1000, H("COMENTA AÍ", 82), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(61, "think"), (64.4, "shrug")], [(61, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
