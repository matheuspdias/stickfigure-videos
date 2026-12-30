"""Guardar por 10 anos? Melhor gastar logo! Só TikTok: vertical, ~66 s, ESTILO CADERNO. Três colunas (gasta tudo, guarda tudo, metade). Contas em contas.py."""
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


SFX = [(6.87, "tum"), (16.93, "soft_ding"), (26.72, "tum"), (49.16, "soft_ding"), (64.67, "soft_ding")]
BASE, ESC = 960, 0.0078


def colunas(c, t, cheio=False):
    T0 = -9 if cheio else None
    line(c, 60, BASE, 980, BASE, 6, INK)
    dados = (("gasta tudo", 200, 22.1, ((24.76 if not cheio else 0, 36000, ORANGE, "curtiu"),)),
             ("guarda tudo", 520, 28.55, ((32.14 if not cheio else 0, 60000, GREEN, "na conta"),)),
             ("metade", 840, 37.92, ((46.9 if not cheio else 0, 18000, ORANGE, "curtiu"), (49.16 if not cheio else 0, 30000, GREEN, "na conta"))))
    for nome, x, t0, segs in dados:
        if not cheio and t < t0:
            continue
        text(c, nome, x, BASE + 46, 46, MARKER, INK)
        y = BASE
        for a, v, col, lab in segs:
            if not cheio and t < a:
                continue
            k = 1 if cheio else ease_out(prog(t, a, 0.7)); h = v * ESC * k
            rrect(c, x - 125, y - h, 250, h, min(10, h / 2)); fs(c, col, 5)
            if k > 0.85:
                text(c, "{} mil".format(v // 1000), x, y - h / 2 - 22, 54, MARKER, (1, 1, 1)); text(c, lab, x, y - h / 2 + 30, 36, MARKER, (1, 1, 1))
            y -= h


def cena(c, t):
    if t < 60.0:
        text(c, "GASTAR OU GUARDAR?", CX, 230, 78, MARKER, NAVY)
    if 21.0 <= t < 60.0:
        text(c, "R$ 300/mês · 10% ao ano (estimativa) · sem descontar a inflação", CX, 308, 34, HAND, DGRAY)

    if t < 7.6:
        ano = 1 + int(9.99 * prog(t, 0.0, 4.6)); k = 0.1 + 0.9 * prog(t, 0.0, 4.6)
        line(c, 90, 930, 950, 930, 6, INK)
        h = 36000 * k * 0.0125
        rrect(c, 145, 930 - h, 250, h, 10); fs(c, ORANGE, 5)
        text(c, reais(round(360 * k) * 100), 270, 930 - h - 46, 70, MARKER, ORANGE)
        text(c, "gastou", 270, 976, 52, MARKER, ORANGE); text(c, "tem na conta", 760, 976, 52, MARKER, GREEN)
        text(c, "R$ 0", 760, 870, 92, MARKER, GREEN if t < 6.8 else RED)
        text(c, "ANO {}".format(ano), 760, 480, 100, MARKER, NAVY)
        if t < 4.7:
            show(c, t, 2.13, CX, 1120, H('"MELHOR GASTAR LOGO"', 66), anim="stamp")
        else:
            show(c, t, 5.0, CX, 1100, MM("o mais provável é você estar vivo", 52, INK), anim="up")
            show(c, t, 6.87, CX, 1215, H("E SEM DINHEIRO", 96, PINKISH, RED), anim="stamp")
    elif t < 12.2:
        rrect(c, 130, 400, 780, 290, 40); fs(c, WHITE, 6)
        text(c, '"10 anos? nem sei se', CX, 490, 56, HAND, INK); text(c, 'tô viva, melhor gastar logo"', CX, 575, 56, HAND, INK)
        show(c, t, 9.52, CX, 800, H("FAZ SENTIDO", 90, LGREEN, GREEN), anim="stamp")
        show(c, t, 10.87, CX, 930, MM("ninguém quer viver só pra guardar", 50, INK), anim="up")
        other(c, t, CX, 1300, 0.6, [(7, "think")], [(7, "happy")], shirt=ORANGE, fid=2)
    elif t < 17.95:
        show(c, t, 12.6, CX, 400, MM("mas olha o dado do IBGE:", 62, INK), anim="up")
        line(c, 110, 760, 930, 760, 8, INK)
        show(c, t, 14.24, 280, 640, MM("40 anos", 84, NAVY), anim="stamp")
        if t >= 14.24:
            circle(c, 280, 760, 22, NAVY, 5)
        k = ease_io(prog(t, 15.6, 1.4))
        if k > 0:
            line(c, 280, 760, 280 + 560 * k, 760, 20, GREEN); circle(c, 280 + 560 * k, 760, 22, GREEN, 5)
            text(c, "{} anos".format(40 + int(40 * k)), 280 + 480 * k + 0, 860, 64, MARKER, GREEN)
        show(c, t, 16.93, CX, 1040, H("+ 40 ANOS, EM MÉDIA", 74, LGREEN, GREEN), anim="stamp")
    elif t < 21.0:
        show(c, t, 18.42, CX, 470, MM("vamos fazer a conta com", 62, INK), anim="up")
        show(c, t, 19.4, CX, 650, H("R$ 300 POR MÊS", 104), anim="stamp")
        show(c, t, 20.1, CX, 1000, sc(piggy, s=1.2), anim="pop")
    elif t < 55.0:
        colunas(c, t)
        Y = 1130
        if t < 27.4:
            show(c, t, 21.22, CX, 420, MM("1: gastar tudo", 64, ORANGE), anim="up")
            show(c, t, 24.5, CX, Y, MM("gastou R$ 36 mil", 62, ORANGE), anim="up")
            show(c, t, 26.34, CX, Y + 110, H("SOBROU ZERO", 90, PINKISH, RED), anim="stamp")
        elif t < 36.8:
            show(c, t, 27.49, CX, 420, MM("2: guardar tudo", 64, GREEN), anim="up")
            show(c, t, 31.75, CX, Y, MM("virou R$ 60 mil", 62, GREEN), anim="up")
            show(c, t, 33.74, CX, Y + 110, H("10 ANOS SEM CURTIR", 74, PINKISH, RED), anim="stamp")
        elif t < 45.0:
            show(c, t, 36.89, CX, 420, MM("3: metade e metade", 64, NAVY), anim="up")
            show(c, t, 39.33, CX, Y - 10, H("R$ 150 PRA GASTAR SEM CULPA", 54, LYELLOW, INK), anim="stamp")
            show(c, t, 42.78, CX, Y + 105, H("R$ 150 GUARDADOS", 66, LGREEN, GREEN), anim="stamp")
        elif t < 50.5:
            show(c, t, 46.3, CX, Y, MM("curtiu R$ 18 mil", 62, ORANGE), anim="up")
            show(c, t, 48.61, CX, Y + 110, H("E TEM R$ 30 MIL", 86, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 50.95, CX, Y, MM("a vida apertou antes?", 60, INK), anim="up")
            show(c, t, 52.32, CX, Y + 110, H("O DINHEIRO JÁ ESTÁ LÁ", 72, LGREEN, GREEN), anim="stamp")
    elif t < 60.0:
        show(c, t, 55.65, CX, 470, MM("não é gastar", 78, ORANGE), anim="up")
        show(c, t, 56.54, CX, 580, MM("ou guardar", 78, GREEN), anim="up")
        show(c, t, 57.58, CX, 760, MM("é decidir", 66, INK), anim="up")
        show(c, t, 58.14, CX, 890, H("QUANTO VAI PRA CADA LADO", 60), anim="stamp")
        if t >= 58.6:
            k = ease_out(prog(t, 58.65, 0.5))
            rrect(c, CX - 400 * k, 1030, 400 * k, 110, 10); fs(c, ORANGE, 5); rrect(c, CX, 1030, 400 * k, 110, 10); fs(c, GREEN, 5)
            if k > 0.9:
                text(c, "gastar", CX - 200, 1083, 56, MARKER, (1, 1, 1)); text(c, "guardar", CX + 200, 1083, 56, MARKER, (1, 1, 1))
    else:
        text(c, "QUAL É O SEU TIME?", CX, 260, 80, MARKER, NAVY)
        for t0, n, s, col, y in ((61.25, "1", "gasta tudo", ORANGE, 430), (62.23, "2", "guarda tudo", GREEN, 565), (63.3, "3", "metade e metade", NAVY, 700)):
            show(c, t, t0, 200, y, lambda c, n=n, col=col: (circle(c, 0, 0, 50, col, 6), text(c, n, 0, -2, 62, MARKER, (1, 1, 1))), anim="pop")
            show(c, t, t0, 285, y, L(s, 72, col), anim="left", d=0.3)
        show(c, t, 64.67, 650, 980, H("COMENTA O Nº", 74), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(60, "think"), (64.6, "shrug")], [(60, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
