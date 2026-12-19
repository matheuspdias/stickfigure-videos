"""Férias coletivas no fim do ano (resposta a comentários do ferias-janeiro-fevereiro). Só TikTok: vertical 1080x1920,
~72,6 s, ESTILO CADERNO. Salário de R$ 3.000, empresa parada de 19/12 a 04/01 (17 dias). Linha do tempo com 3
depósitos (férias antes do Natal, salário de dezembro em 5/jan, salário de janeiro em 5/fev), com contorno tracejado
do salário normal. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(5.12, "tum"), (12.41, "soft_ding"), (36.2, "tum"), (46.42, "soft_ding"), (68.76, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

COLS = [(250, "antes do Natal", "férias"), (520, "5/jan", "salário dez"), (790, "5/fev", "salário jan")]
BASE, HMAX, VMAX, BW = 860, 360, 3100, 150


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def fmt(v):
    return "{:,}".format(int(round(v))).replace(",", ".")


def barra(c, x, v, col, lab=True):
    h = max(4, v / VMAX * HMAX)
    rrect(c, x - BW / 2, BASE - h, BW, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if lab and v > 300:
        text(c, fmt(v), x, BASE - h - 18, 46, MARKER, INK)


def fantasma(c, x):
    h = 3000 / VMAX * HMAX
    rrect(c, x - BW / 2, BASE - h, BW, h, 10)
    c.set_dash([14, 10]); rgb(c, DGRAY); c.set_line_width(4); c.stroke(); c.set_dash([])
    text(c, "normal 3.000", x, BASE - h - 18, 30, HAND, DGRAY)


def rotulo(c, t, i, t0):
    x, d, s = COLS[i]
    show(c, t, t0, x, BASE + 50, MM(d, 38, NAVY), anim="up")
    show(c, t, t0, x, BASE + 95, T(s, 32, DGRAY), anim="up")


def calendario(c, t):
    """Faixa dos 17 dias parados (13 de dezembro, 4 de janeiro)."""
    for i in range(17):
        a = clamp01((t - 6.9 - i * 0.12) / 0.2)
        if a <= 0:
            continue
        col_i, row = i % 9, i // 9
        x, y = 140 + col_i * 88, 420 + row * 100
        dia = 19 + i if i < 13 else i - 12
        c.save(); c.translate(x + 40, y + 40); c.scale(a, a)
        rrect(c, -38, -38, 76, 76, 10); rgb(c, (0.82, 0.88, 1) if i < 13 else (1, 0.92, 0.7)); c.fill_preserve()
        rgb(c, INK); c.set_line_width(3); c.stroke()
        text(c, str(dia), 0, 12, 34, MARKER, INK)
        c.restore()
    show(c, t, 10.45, 300, 660, MM("dezembro: 13", 40, NAVY), anim="up")
    show(c, t, 11.73, 720, 660, MM("janeiro: 4", 40, GOLD), anim="up")


def clamp01(v):
    return max(0.0, min(1.0, v))


def linha(c, t):
    if t < 6.7:
        line(c, 370, BASE, 670, BASE, 5, INK)
        rotulo(c, t, 1, -1.0)
        fantasma(c, 520)
        v = 3000 - 1200 * ease_io(prog(t, 0.2, 4.6))
        barra(c, 520, v, RED if t > 3.0 else GREEN, lab=v < 2900)
        return
    if t < 13.7:
        calendario(c, t)
        return
    k = ease_out(prog(t, 13.7, 0.5))
    line(c, 130, BASE, 130 + 800 * k, BASE, 5, INK)
    rotulo(c, t, 0, 13.8)
    if t >= 20.53:
        v = 2267 * ease_out(prog(t, 20.53, 0.6))
        sep = 0
        if t >= 65.5:
            sep = 600 * ease_io(prog(t, 65.5, 1.0))
        barra(c, 250, v - sep, GREEN)
    if t >= 25.61:
        rotulo(c, t, 1, 25.61)
        fantasma(c, 520)
        if t >= 36.2:
            barra(c, 520, 1800 * ease_out(prog(t, 36.2, 0.6)), RED)
    if t >= 38.95:
        rotulo(c, t, 2, 38.95)
        fantasma(c, 790)
        if t >= 43.31:
            barra(c, 790, 2700 * ease_out(prog(t, 43.31, 0.6)), GOLD)
    if t >= 65.5:
        kk = ease_io(prog(t, 65.5, 1.0))
        h = 600 / VMAX * HMAX
        x = 250 + (520 - 250) * kk
        y0 = BASE - (2267 - 600) / VMAX * HMAX - h
        y1 = BASE - 1800 / VMAX * HMAX - h
        y = y0 + (y1 - y0) * kk - 140 * 4 * kk * (1 - kk)
        rrect(c, x - BW / 2, y, BW, h, 8)
        rgb(c, GOLD); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()


def detalhe(c, t):
    Y = 1060
    if t < 6.7:
        show(c, t, -1.0, 200, 470, sc(suitcase, s=0.8), anim="pop")
        show(c, t, 0.3, CX, Y - 40, M("FÉRIAS COLETIVAS?", 62, NAVY), anim="stamp")
        show(c, t, 3.54, CX, Y + 60, T("o salário que cai em janeiro", 50, INK), anim="up")
        show(c, t, 5.12, CX, Y + 170, lambda c: hl(c, "VEM MENOR", 0, 0, 76, PINKISH, RED), anim="stamp")
    elif t < 13.7:
        show(c, t, 6.78, CX, 330, MM("salário R$ 3.000", 50, NAVY), anim="up")
        show(c, t, 8.83, CX, 800, T("empresa parada de 19/12 a 4/01", 48, INK), anim="up")
        show(c, t, 12.41, CX, 930, lambda c: hl(c, "17 DIAS", 0, 0, 80, LYELLOW), anim="stamp")
    elif t < 25.6:
        show(c, t, 13.95, CX, Y, T("pagas até 2 dias antes de parar", 48, DGRAY), anim="up")
        show(c, t, 17.8, CX, Y + 80, MM("17 dias + 1/3", 56, INK), anim="left", d=0.3)
        show(c, t, 20.53, CX, Y + 160, T("(antes dos descontos)", 40, DGRAY), anim="up")
        show(c, t, 24.33, CX, Y + 250, lambda c: hl(c, "caiu antes do Natal", 0, 0, 52, LGREEN, GREEN), anim="stamp")
    elif t < 38.9:
        show(c, t, 26.04, CX, Y, T("esses 17 dias já foram pagos", 48, DGRAY), anim="up")
        show(c, t, 28.34, CX, Y + 80, MM("13 deles são de dezembro", 52, NAVY), anim="left", d=0.3)
        show(c, t, 33.6, CX, Y + 165, T("dezembro vem só com 18 dias", 48, INK), anim="up")
        show(c, t, 36.2, CX, Y + 260, lambda c: hl(c, "R$ 1.800 em vez de 3.000", 0, 0, 54, PINKISH, RED), anim="stamp")
    elif t < 44.9:
        show(c, t, 41.17, CX, Y, T("janeiro vem sem os 4 primeiros dias", 46, INK), anim="up")
        show(c, t, 43.31, CX, Y + 100, MM("R$ 2.700", 64, GOLD), anim="stamp")
    elif t < 53.3:
        show(c, t, 44.97, CX, Y, M("VOCÊ NÃO PERDEU DINHEIRO", 52, GREEN), anim="stamp")
        show(c, t, 46.42, CX, Y + 90, T("na soma: R$ 6.767 contra R$ 6.000 normal", 42, INK), anim="up")
        show(c, t, 49.05, CX, Y + 180, T("mas chegou quase tudo antes do Natal", 44, DGRAY), anim="up")
        show(c, t, 51.91, CX, Y + 275, lambda c: hl(c, "JANEIRO VEM MAGRO", 0, 0, 58, PINKISH, RED), anim="stamp")
    elif t < 65.1:
        show(c, t, 53.4, CX, Y, M("MENOS DE 1 ANO DE EMPRESA?", 50, NAVY), anim="stamp")
        show(c, t, 55.83, CX, Y + 90, T("tira as coletivas do mesmo jeito", 46, INK), anim="up")
        show(c, t, 58.08, CX, Y + 175, T("dias que faltarem =", 46, DGRAY), anim="up")
        show(c, t, 61.62, CX, Y + 265, lambda c: hl(c, "FOLGA PAGA", 0, 0, 60, LGREEN, GREEN), anim="stamp")
        show(c, t, 63.2, CX, Y + 360, MM("não pode descontar depois", 44, RED), anim="up")
    elif t < 68.7:
        show(c, t, 65.2, CX, Y + 20, lambda c: hl(c, "separa uma parte pra janeiro", 0, 0, 54, LYELLOW), anim="stamp")
        show(c, t, 65.5, CX, Y + 200, sc(piggy, GOLD, s=0.8), anim="pop")
    else:
        show(c, t, 68.76, CX, Y - 20, M("SUA EMPRESA DEU", 60, NAVY), anim="stamp")
        show(c, t, 69.49, CX, Y + 70, M("FÉRIAS COLETIVAS?", 66, RED), anim="stamp")
        show(c, t, 70.98, CX, Y + 210, lambda c: hl(c, "COMENTA QUANTOS DIAS", 0, 0, 64, LYELLOW), anim="stamp")


def cena(c, t):
    text(c, "FÉRIAS COLETIVAS", CX, 220, 64, MARKER, NAVY)
    linha(c, t)
    detalhe(c, t)


SCENES = [(0.0, 999.0, cena)]
