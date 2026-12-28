"""Ganha 3 mil e quer um carro de 40 mil? Só TikTok: vertical, ~67 s, ESTILO CADERNO. Barra do salário sendo comida pelo carro. Contas em contas.py."""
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


SFX = [(5.08, "tum"), (18.51, "tum"), (35.84, "tum"), (49.43, "tum"), (65.89, "soft_ding")]
BASE, ESC = 1010, 0.215
ITENS = ((18.51, 1035, RED, "parcela 1.035"), (26.05, 500, ORANGE, "gasolina 500"), (28.18, 200, PURPLE, "seguro 200"),
         (31.0, 133, BLUE, "IPVA 133"), (33.47, 150, GOLD, "oficina 150"))


def cena(c, t):
    if t < 63.4:
        text(c, "GANHA 3 MIL. CARRO DE 40?", CX, 230, 62, MARKER, NAVY)
    if 6.6 <= t < 50.7:
        text(c, "valores de exemplo · juro médio de 1,96% ao mês (BC)", CX, 308, 38, HAND, DGRAY)

    if t < 6.6:
        line(c, 90, 930, 950, 930, 6, INK)
        k = 0.2 + 0.8 * ease_io(prog(t, 0.0, 2.4)); u = ease_out(prog(t, 4.35, 0.7))
        s = 2751 * k; v = 1035 * k + 983 * u
        pilha(c, 99, 270, 930, 0.16, ((0, s, GREEN, ""),)); pilha(c, 99, 760, 930, 0.16, ((0, v, RED, ""),))
        text(c, reais(s), 270, 930 - s * 0.16 - 48, 74, MARKER, GREEN); text(c, reais(v), 760, 930 - v * 0.16 - 48, 74, MARKER, RED)
        text(c, "cai na conta", 270, 976, 50, MARKER, GREEN); text(c, "a parcela" if t < 4.35 else "o carro todo", 760, 976, 50, MARKER, RED)
        if t < 4.3:
            show(c, t, 3.16, CX, 1140, H("A PARCELA ATÉ CABE", 80, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 4.44, CX, 1140, H("O CARRO, NÃO", 104, PINKISH, RED), anim="stamp")
    elif t < 45.9:
        X, W = 250, 290
        top = BASE - 2751 * ESC * ease_out(prog(t, 8.49, 0.7))
        if t >= 8.49:
            rrect(c, X - W / 2, top, W, BASE - top, 12); fs(c, LGREEN, 5)
        line(c, 80, BASE, 960, BASE, 6, INK)
        text(c, "seu salário", X, BASE + 44, 50, MARKER, GREEN)
        show(c, t, 8.49, X, top - 44, MM("R$ 2.751", 70, GREEN), anim="stamp")
        y = BASE
        for t0, v, col, lab in ITENS:
            if t < t0:
                break
            h = v * ESC * ease_out(prog(t, t0, 0.45))
            if h > 3:
                rrect(c, X - W / 2, y - h, W, h, min(8, h / 2)); fs(c, col, 4)
                if h > 25:
                    text(c, lab, X, y - h / 2 - 2, 38 if h > 60 else 28 if h > 40 else 21, MARKER, INK if col == GOLD else (1, 1, 1))
            y -= h
        if t >= 21.5:
            som = sum(v for t0, v, _, _ in ITENS if t >= t0)
            text(c, "sobra {}".format("{:,}".format(2751 - som).replace(",", ".")), X, (top + y) / 2, 40, MARKER, GREEN)
        R = 690
        if t < 20.1:
            show(c, t, 11.39, R, 500, sc(car, s=1.15), anim="pop")
            show(c, t, 11.6, R, 640, MM("carro de R$ 40 mil", 48, NAVY), anim="up")
            show(c, t, 12.5, R, 730, MM("entrada: R$ 8 mil", 48, INK), anim="up")
            show(c, t, 14.29, R, 810, MM("resto em 48x", 48, INK), anim="up")
            show(c, t, 18.51, R, 930, H("R$ 1.035/mês", 62, PINKISH, RED), anim="stamp")
        elif t < 24.0:
            show(c, t, 20.56, R, 620, MM("parece que dá...", 58, INK), anim="up")
            show(c, t, 21.93, R, 750, H("SOBRAM 1.700", 66, LGREEN, GREEN), anim="stamp")
        elif t < 34.6:
            for i, (t0, s, col) in enumerate(((25.28, "+ gasolina: 500", ORANGE), (27.41, "+ seguro: 200", PURPLE), (29.16, "+ IPVA: 133", BLUE), (32.28, "+ oficina: 150", INK))):
                show(c, t, t0, 440, 520 + i * 105, L(s, 60, col), anim="left", d=0.3)
        else:
            show(c, t, 35.0, R, 470, MM("somando tudo:", 54, INK), anim="up")
            show(c, t, 35.84, R, 590, H("R$ 2.018", 98, PINKISH, RED), anim="stamp")
            show(c, t, 40.11, R, 750, MM("7 de cada 10 reais", 54, RED), anim="up")
            show(c, t, 40.79, R, 820, MM("vão pro carro", 54, RED), anim="up")
        show(c, t, 42.03, CX, 1140, H("SOBRAM R$ 733", 84), anim="stamp")
        show(c, t, 43.6, CX, 1250, T("pra aluguel, mercado e luz", 54, INK), anim="up")
    elif t < 50.7:
        show(c, t, 46.0, CX, 430, MM("no fim das 48 parcelas:", 62, INK), anim="up")
        show(c, t, 46.3, CX, 660, sc(car, s=1.5), anim="pop")
        show(c, t, 47.86, CX, 870, MM("carro de R$ 40 mil", 66, NAVY), anim="up")
        show(c, t, 48.71, CX, 960, MM("saiu por quase", 58, INK), anim="up")
        show(c, t, 49.43, CX, 1110, H("R$ 58 MIL", 130, PINKISH, RED), anim="stamp")
    elif t < 63.4:
        if t < 58.4:
            line(c, 90, BASE - 60, 950, BASE - 60, 6, INK)
            text(c, "40 mil, financiado", 270, BASE - 14, 44, MARKER, RED); text(c, "15 mil, à vista", 760, BASE - 14, 44, MARKER, GREEN)
            show(c, t, 52.16, CX, 340, MM("dá pra ter carro? dá!", 64, GREEN), anim="up")
            y = pilha(c, 99, 270, BASE - 60, 0.21, ((0, 2018, RED, "por mês"),)); text(c, "R$ 2.018", 270, y - 48, 74, MARKER, RED)
            y = pilha(c, t, 760, BASE - 60, 0.21, ((55.02, 870, GREEN, "por mês"),))
            show(c, t, 55.19, 760, y - 48, MM("R$ 870", 78, GREEN), anim="stamp")
            show(c, t, 57.35, CX, 1160, H("MENOS DA METADE", 86, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 58.55, CX, 430, H("CONTA AO CONTRÁRIO", 74), anim="stamp")
            for t0, n, a, b, y in ((59.96, "1", "quanto o carro", "custa por mês", 650), (62.0, "2", "só depois,", "o preço dele", 880)):
                show(c, t, t0, 190, y + 40, lambda c, n=n: (circle(c, 0, 0, 62, GOLD, 6), text(c, n, 0, -2, 76, MARKER, INK)), anim="pop")
                show(c, t, t0, 290, y, L(a, 66), anim="left", d=0.3); show(c, t, t0 + 0.2, 290, y + 82, L(b, 66, NAVY), anim="left", d=0.3)
    else:
        text(c, "SEU CARRO LEVA", CX, 260, 90, MARKER, NAVY)
        show(c, t, 64.65, CX, 420, H("QUANTO DO SALÁRIO?", 82), anim="stamp")
        show(c, t, 63.9, CX, 680, sc(car, s=1.35), anim="pop")
        show(c, t, 65.89, 650, 960, H("COMENTA AÍ", 82), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(63, "think"), (65.9, "shrug")], [(63, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
