"""Foi demitido? Confere 5 valores. Só TikTok: vertical 1080x1920, ~74 s, ESTILO CADERNO.
Lista fixa de 5 linhas com barras na mesma escala e total correndo; a explicação de cada uma aparece embaixo. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")
SFX = [(6.23, "tum"), (27.45, "soft_ding"), (43.98, "tum"), (55.81, "tum"), (72.57, "soft_ding")]
# (nome, valor, cor, começa, valor falado)
ROWS = (("dias trabalhados", 1500, BLUE, 17.45, 20.35), ("aviso prévio", 3600, NAVY, 21.64, 28.47), ("13º", 500, PURPLE, 29.92, 36.64),
        ("férias + terço", 4333, GREEN, 38.22, 43.98), ("multa do FGTS", 2400, ORANGE, 46.30, 53.08))
Y0, DY = 415, 110


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def linha(c, i, nome, v, col, k, on=True, sumiu=0.0):
    y = Y0 + i * DY
    circle(c, 120, y, 36, col if on else LGRAY, 5)
    text(c, str(i + 1), 120, y - 2, 46, MARKER, (1, 1, 1) if on else DGRAY)
    text(c, nome if on else "?", 180, y - 24, 42, MARKER, INK if on else LGRAY, align="l")
    w = v * 0.107 * k
    if w >= 4:
        rrect(c, 180, y + 6, w, 38, min(9, w / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if k > 0:
        text(c, reais(v * k), 930, y - 4, 58, MARKER, col, align="r")


def cena(c, t):
    if t < 70.3:
        text(c, "FOI DEMITIDO? CONFERE:", CX, 230, 68, MARKER, NAVY)
    if 8.9 <= t < 58.3:
        text(c, "salário R$ 3.000 · 2 anos de casa · antes dos descontos", CX, 312, 38, HAND, DGRAY)

    if t < 8.9:
        for i, (n, v, col, a, b) in enumerate(ROWS):
            k = ease_out(prog(t, 0.0 + i * 0.32, 1.1)) * 0.97 + 0.03
            if i == 3 and t >= 4.69:
                k = 1 - ease_io(prog(t, 4.69, 0.7))
                y = Y0 + i * DY
                linha(c, i, n, v, RED, k)
                if t >= 5.4:
                    line(c, 170, y - 24, 560, y - 24, 8, RED)
                    text(c, "esqueceu", 930, y - 4, 54, MARKER, RED, align="r")
            else:
                linha(c, i, n, v, col, k)
        if t < 4.2:
            show(c, t, 1.45, CX, 1040, MM("antes de assinar", 66, INK), anim="up")
            show(c, t, 2.99, CX, 1165, H("CONFERE 5 VALORES", 82), anim="stamp")
        else:
            show(c, t, 4.18, CX, 1040, MM("esquecer um só pode custar", 58, INK), anim="up")
            show(c, t, 6.23, CX, 1165, H("MAIS DE R$ 4.000", 90, PINKISH, RED), anim="stamp")
    elif t < 17.3:
        show(c, t, 9.64, CX, 480, MM("salário: R$ 3.000", 72, NAVY), anim="up")
        show(c, t, 11.35, CX, 610, MM("2 anos de casa", 72, NAVY), anim="up")
        show(c, t, 12.93, CX, 750, H("SEM JUSTA CAUSA", 76), anim="stamp")
        show(c, t, 14.21, CX, 890, MM("dia 15 de janeiro", 66, INK), anim="up")
        other(c, t, 330, 1290, 0.7, [(8.9, "stand"), (12.4, "head")], [(8.9, "happy"), (12.4, "sad")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, 12.37, 690, 1140, sc(document, "RESCISÃO", tsize=20, s=1.25), anim="drop")
    elif t < 58.3:
        for i, (n, v, col, a, b) in enumerate(ROWS):
            linha(c, i, n, v, col, ease_out(prog(t, b, 0.6)) if t >= b else 0, on=t >= a)
        tot = sum(v * ease_out(prog(t, b, 0.6)) for n, v, col, a, b in ROWS if t >= b)
        Y = 1090
        if t < 54.6:
            if t < 21.5:
                show(c, t, 19.33, CX, Y, MM("15 dias de janeiro", 64, BLUE), anim="up")
            elif t < 29.8:
                show(c, t, 23.48, CX, Y - 40, MM("não é sempre 30 dias", 60, INK), anim="up")
                show(c, t, 25.32, CX, Y + 50, T("+ 3 dias por ano de casa", 56, INK), anim="up")
                show(c, t, 27.45, CX, Y + 165, H("AQUI: 36 DIAS", 80), anim="stamp")
            elif t < 38.1:
                show(c, t, 32.01, CX, Y - 40, MM("sim, mesmo em janeiro", 60, INK), anim="up")
                show(c, t, 33.82, CX, Y + 50, T("o aviso indenizado conta como tempo", 52, INK), anim="up")
                show(c, t, 35.7, CX, Y + 165, H("DÁ 2 MESES DE 13º", 76), anim="stamp")
            elif t < 46.2:
                show(c, t, 40.05, CX, Y - 40, MM("1 férias não tirada: 4.000", 56, INK), anim="up")
                show(c, t, 41.33, CX, Y + 50, MM("+ 1 mês proporcional: 333", 56, INK), anim="up")
                show(c, t, 43.42, CX, Y + 165, H("TUDO COM O TERÇO", 76, LGREEN, GREEN), anim="stamp")
            else:
                show(c, t, 49.07, CX, Y - 40, MM("40% do que foi depositado", 56, INK), anim="up")
                show(c, t, 51.59, CX, Y + 50, T("depositou R$ 6.000? multa de R$ 2.400", 52, INK), anim="up")
        else:
            line(c, 90, 930, 950, 930, 6, INK)
            show(c, t, 54.7, CX, 1010, MM("somando tudo:", 62, INK), anim="up")
            show(c, t, 55.81, CX, 1160, H(reais(12333), 130, LGREEN, GREEN), anim="stamp")
    elif t < 70.3:
        show(c, t, 58.69, CX, 370, MM("a empresa tem", 60, INK), anim="up")
        show(c, t, 59.24, CX, 490, H("10 DIAS PRA PAGAR", 84), anim="stamp")
        show(c, t, 60.9, CX, 620, T("atrasou? pode dever", 54, INK), anim="up")
        show(c, t, 62.52, CX, 710, MM("+ 1 salário pra você", 66, GREEN), anim="stamp")
        if t >= 64.1:
            line(c, 200, 790, 840, 790, 4, LGRAY)
        show(c, t, 64.36, CX, 860, MM("faltou algum valor?", 66, RED), anim="up")
        for t0, s, y in ((65.77, "escreve que não concorda", 975), (68.28, "guarda uma cópia", 1075), (69.1, "procura o sindicato", 1175)):
            show(c, t, t0, 160, y - 4, sc(check_icon, 36), anim="pop"); show(c, t, t0, 225, y, L(s, 56), anim="left", d=0.3)
    else:
        text(c, "QUAL VOCÊ NÃO SABIA?", CX, 240, 76, MARKER, NAVY)
        for i, (n, v, col, a, b) in enumerate(ROWS):
            y = 375 + i * 100
            circle(c, 190, y, 40, col, 5); text(c, str(i + 1), 190, y - 2, 50, MARKER, (1, 1, 1))
            text(c, n, 265, y, 60, MARKER, INK, align="l")
        show(c, t, 72.57, 650, 960, H("COMENTA O Nº", 74), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(70, "think"), (72.6, "shrug")], [(70, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
