"""Férias em janeiro, salário zerado em fevereiro (versão 2027 do ferias-mes-seguinte). Só TikTok: vertical 1080x1920,
~69,4 s, ESTILO CADERNO. Linha do tempo com 4 depósitos (30/dez férias, 5/jan salário de dez, 5/fev ~0, 5/mar normal).
Virada: separar um salário das férias pra fevereiro (barra dourada "pula" pra coluna de fevereiro). Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(3.67, "tum"), (26.64, "soft_ding"), (37.2, "tum"), (54.82, "soft_ding"), (65.89, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

COLS = [(230, "30/dez", "férias"), (430, "5/jan", "salário dez"), (630, "5/fev", "salário jan"), (830, "5/mar", "salário fev")]
BASE, HMAX, VMAX, BW = 860, 380, 3700, 130


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def barra(c, x, v, col, lab=True):
    h = max(4, v / VMAX * HMAX)
    rrect(c, x - BW / 2, BASE - h, BW, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if lab and v > 300:
        text(c, "{:,}".format(int(round(v))).replace(",", "."), x, BASE - h - 18, 42, MARKER, INK)


def coluna_label(c, t, i, t0):
    x, d, s = COLS[i]
    show(c, t, t0, x, BASE + 50, MM(d, 40, NAVY), anim="up")
    show(c, t, t0, x, BASE + 95, T(s, 32, DGRAY), anim="up")


def linha_tempo(c, t):
    if t < 9.2:
        # gancho: só fevereiro, salário derretendo
        line(c, 520, BASE, 740, BASE, 5, INK)
        coluna_label(c, t, 2, -1.0)
        v = 2751 * (1 - ease_io(prog(t, 0.0, 4.2)))
        barra(c, 630, v, RED if t > 2.0 else GREEN, lab=False)
        text(c, "R$ " + "{:,}".format(int(v)).replace(",", "."), 630, BASE - max(4, v / VMAX * HMAX) - 20, 56, MARKER, RED if t > 2 else GREEN)
        return
    k = ease_out(prog(t, 9.2, 0.6))
    line(c, 130, BASE, 130 + 800 * k, BASE, 5, INK)
    coluna_label(c, t, 0, 9.3)
    # dezembro: férias
    if t >= 16.51:
        bruto = 4000 * ease_out(prog(t, 16.51, 0.6))
        v = bruto if t < 17.66 else 4000 - 369 * ease_io(prog(t, 17.66, 0.6))
        sep = 0
        if t >= 54.82:
            sep = 2751 * ease_io(prog(t, 54.82, 1.2))
        barra(c, 230, v - sep, GREEN)
    if t >= 21.22:
        coluna_label(c, t, 1, 21.22)
    if t >= 23.57:
        barra(c, 430, 2751 * ease_out(prog(t, 23.57, 0.6)), GREEN)
    if t >= 30.67:
        coluna_label(c, t, 2, 30.67)
        if 37.2 <= t < 54.82:
            show(c, t, 37.2, 630, BASE - 60, MM("R$ 0", 70, RED), anim="stamp")
        if t >= 54.82:
            # o salário separado chega em fevereiro
            kk = ease_io(prog(t, 54.82, 1.2))
            x = 230 + (630 - 230) * kk
            y_up = -120 * 4 * kk * (1 - kk)
            c.save(); c.translate(0, y_up)
            barra(c, x, 2751, GOLD, lab=kk > 0.95)
            c.restore()
    if t >= 39.71:
        coluna_label(c, t, 3, 39.71)
        barra(c, 830, 2751 * ease_out(prog(t, 40.82, 0.6)), GREEN) if t >= 40.82 else None
    if 42.29 <= t < 46.2:
        kb = ease_out(prog(t, 42.29, 0.6))
        line(c, 170, 400, 170 + (690 - 170) * kb, 400, 6, RED)
        show(c, t, 42.6, 430, 360, MM("quase 2 meses", 44, RED), anim="pop")


def detalhe(c, t):
    Y = 1060
    if t < 5.9:
        show(c, t, -1.0, 260, 480, sc(suitcase, s=1.0), anim="pop")
        show(c, t, 1.92, CX, Y, T("salário de fevereiro:", 52, INK), anim="up")
        show(c, t, 3.67, CX, Y + 110, lambda c: hl(c, "QUASE ZERADO", 0, 0, 72, PINKISH, RED), anim="stamp")
    elif t < 9.2:
        show(c, t, 5.93, CX, 520, sc(suitcase, s=1.1), anim="pop")
        show(c, t, 6.78, CX, Y, MM("férias: 1 a 30 de janeiro", 54, NAVY), anim="stamp")
    elif t < 19.9:
        show(c, t, 9.38, CX, Y - 20, T("pagas até 2 dias antes de sair", 48, DGRAY), anim="up")
        show(c, t, 14.41, CX, Y + 60, MM("R$ 3.000 + 1/3 = R$ 4.000", 52, INK), anim="left", d=0.3)
        show(c, t, 17.66, CX, Y + 150, lambda c: hl(c, "uns R$ 3.600 líquidos", 0, 0, 54, LGREEN, GREEN), anim="stamp")
    elif t < 30.6:
        show(c, t, 26.64, CX, Y, lambda c: hl(c, "+ DE R$ 6 MIL EM 1 SEMANA", 0, 0, 58, LYELLOW), anim="stamp")
        show(c, t, 29.2, CX, Y + 100, T("parece que sobrou dinheiro...", 50, DGRAY), anim="up")
    elif t < 46.2:
        show(c, t, 30.67, CX, Y - 20, T("o que cai em fevereiro é o salário de", 46, INK), anim="up")
        show(c, t, 32.97, CX, Y + 60, MM("JANEIRO", 66, NAVY), anim="stamp")
        show(c, t, 35.36, CX, Y + 140, T("(janeiro = férias, já pagas)", 44, DGRAY), anim="up")
        if t >= 42.29:
            show(c, t, 42.29, CX, Y + 220, lambda c: hl(c, "vivendo com o dinheiro de 1 semana", 0, 0, 42, PINKISH, RED), anim="stamp")
    elif t < 52.2:
        for i, (t0, s) in enumerate(((47.84, "IPVA"), (48.74, "IPTU"), (49.72, "material escolar"), (51.0, "fatura do Natal"))):
            x = 270 if i % 2 == 0 else 770
            y = Y - 20 + (i // 2) * 110
            show(c, t, t0, x, y, lambda c, s=s: hl(c, s, 0, 0, 44, PINKISH, RED), anim="drop")
        show(c, t, 46.35, CX, Y + 230, T("e é em janeiro que chega tudo", 46, DGRAY), anim="up")
    elif t < 65.8:
        show(c, t, 52.26, CX, Y - 20, M("QUANDO CAIR AS FÉRIAS:", 54, NAVY), anim="stamp")
        show(c, t, 54.82, CX, Y + 70, lambda c: hl(c, "separa 1 salário pra fevereiro", 0, 0, 52, LYELLOW), anim="stamp")
        show(c, t, 57.89, 330, Y + 180, sc(suitcase, s=0.6), anim="pop")
        show(c, t, 58.2, 600, Y + 170, MM("o resto = viagem", 46, GREEN), anim="left", d=0.3)
        show(c, t, 60.69, CX, Y + 270, T("e as férias não viram dívida no cartão", 42, DGRAY), anim="up")
    else:
        show(c, t, 65.89, CX, Y - 30, M("VAI TIRAR FÉRIAS", 60, NAVY), anim="stamp")
        show(c, t, 66.75, CX, Y + 60, M("EM JANEIRO?", 74, RED), anim="stamp")
        show(c, t, 67.64, CX, Y + 190, lambda c: hl(c, "COMENTA AÍ", 0, 0, 76, LYELLOW), anim="stamp")


def cena(c, t):
    text(c, "FÉRIAS EM JANEIRO", CX, 220, 64, MARKER, NAVY)
    linha_tempo(c, t)
    detalhe(c, t)


SCENES = [(0.0, 999.0, cena)]
