"""2ª parcela do 13º cai até hoje (postado sexta 18/12/2026). Só TikTok: vertical 1080x1920, ~65,4 s, ESTILO CADERNO.
Abre com duas notificações do banco (1ª parcela R$ 1.500 x 2ª R$ 1.251,40), depois calendário do prazo, barras do
desconto de INSS, tabela de 3 salários, IR zero, checklist do contracheque. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(4.01, "tum"), (12.5, "soft_ding"), (24.01, "tum"), (47.54, "soft_ding"), (63.39, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def notif(titulo, valor, quando, col_val=GREEN, w=820):
    def f(c):
        rrect(c, -w / 2, -80, w, 160, 26); fs(c, (1, 1, 1), 5)
        rrect(c, -w / 2 + 28, -46, 92, 92, 20); rgb(c, GREEN); c.fill()
        text(c, "$", -w / 2 + 74, 26, 70, MARKER, (1, 1, 1))
        text(c, "BANCO · " + quando, -w / 2 + 145, -28, 30, HAND, DGRAY, align="l")
        text(c, titulo, -w / 2 + 145, 18, 42, MARKER, INK, align="l")
        text(c, valor, w / 2 - 30, 18, 52, MARKER, col_val, align="r")
    return f


def barra(c, x, y, w, h, col):
    rrect(c, x, y, w, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()


def cena(c, t):
    text(c, "2ª PARCELA DO 13º", CX, 220, 64, MARKER, NAVY)

    if t < 7.0:
        # quadro 0: notificações já na tela
        show(c, t, -0.25, CX, 420, notif("13º · 1ª parcela", "+ R$ 1.500", "novembro", DGRAY), anim="drop")
        show(c, t, 0.35, CX, 610, notif("13º · 2ª parcela", "+ R$ 1.251", "hoje"), anim="drop")
        show(c, t, 4.01, CX, 800, lambda c: hl(c, "VEM MENOR!", 0, 0, 80, PINKISH, RED), anim="stamp")
        show(c, t, 5.8, CX, 930, T("olha quanto vai sair", 56, DGRAY), anim="up")
        show(c, t, 1.0, 300, 1180, sc(phone, s=1.1), anim="pop")
        show(c, t, 2.69, 640, 1150, MM("até HOJE", 70, RED), anim="stamp")
        return

    if t < 14.1:
        show(c, t, 7.17, 300, 500, sc(calendar, "20", s=1.6), anim="pop")
        show(c, t, 7.6, 500, 470, L("prazo: dia 20", 52, INK, MARKER), anim="left", d=0.3)
        if t >= 10.0:
            k = ease_out(prog(t, 10.0, 0.4))
            line(c, 220, 430, 220 + 160 * k, 590, 12, RED)
            show(c, t, 10.1, 500, 560, L("= domingo", 52, RED, MARKER), anim="left", d=0.3)
        show(c, t, 11.05, 300, 900, sc(calendar, "18", s=1.6), anim="pop")
        show(c, t, 11.4, 500, 860, L("pagar até", 52, INK, MARKER), anim="left", d=0.3)
        show(c, t, 12.5, 690, 960, lambda c: hl(c, "HOJE, SEXTA", 0, 0, 60, LYELLOW), anim="stamp")
        return

    if t < 26.0:
        # barras 1ª x 2ª
        X0, W = 300, 560
        text(c, "1ª", 200, 470, 64, MARKER, NAVY)
        show(c, t, 14.21, 0, 0, lambda c: None)
        k1 = ease_out(prog(t, 14.3, 0.8))
        barra(c, X0, 420, W * k1, 90, GREEN)
        if t > 15.0:
            text(c, "R$ 1.500", X0 + W / 2, 485, 52, MARKER, (1, 1, 1))
        show(c, t, 17.32, CX, 590, T("metade do salário, sem desconto", 46, DGRAY), anim="up")
        if t >= 18.89:
            text(c, "2ª", 200, 760, 64, MARKER, NAVY)
            k2 = ease_out(prog(t, 18.9, 0.6))
            barra(c, X0, 710, W * k2, 90, GREEN)
            if t >= 20.55:
                kc = ease_io(prog(t, 20.6, 0.8))
                wc = W * 248.6 / 1500 * kc
                barra(c, X0 + W - wc, 710, wc, 90, RED)
                text(c, "R$ 1.251", X0 + (W - wc) / 2, 775, 52, MARKER, (1, 1, 1))
        show(c, t, 21.4, CX, 880, MM("- R$ 249 de INSS", 52, RED), anim="stamp")
        show(c, t, 22.34, CX, 980, T("calculado sobre o 13º INTEIRO", 50, INK), anim="up")
        show(c, t, 24.01, CX, 1090, lambda c: hl(c, "sai todo da 2ª parcela", 0, 0, 56, PINKISH, RED), anim="stamp")
        return

    if t < 42.8:
        # tabela
        text(c, "salário", 250, 450, 46, MARKER, DGRAY)
        text(c, "1ª", 560, 450, 50, MARKER, DGRAY)
        text(c, "2ª", 820, 450, 50, MARKER, DGRAY)
        line(c, 110, 480, 930, 480, 4, INK)
        rows = [(26.05, 27.46, 29.36, "R$ 3.000", "1.500", "1.251"),
                (32.56, 33.46, 35.46, "R$ 1.621", "810", "689"),
                (37.91, 38.81, 40.05, "R$ 5.000", "2.500", "1.998")]
        for i, (ta, tb, tc, s, a, b) in enumerate(rows):
            y = 580 + i * 120
            show(c, t, ta, 250, y, MM(s, 54, NAVY), anim="left", d=0.3)
            show(c, t, tb, 560, y, MM(a, 58, GREEN), anim="pop")
            show(c, t, tc, 820, y, MM(b, 58, RED), anim="stamp")
        show(c, t, 32.56, 250, 750, T("(mínimo)", 34, DGRAY), anim="up")
        show(c, t, 29.36, CX, 1000, T("a 2ª sempre vem menor", 50, INK), anim="up")
        return

    if t < 47.4:
        show(c, t, 42.86, CX, 520, M("E O IMPOSTO DE RENDA?", 60, NAVY), anim="stamp")
        show(c, t, 44.14, CX, 660, T("até R$ 5 mil, em 2026:", 52, DGRAY), anim="up")
        show(c, t, 46.53, CX, 820, MM("R$ 0", 170, GREEN), anim="stamp")
        return

    if t < 58.6:
        show(c, t, 47.54, CX, 450, M("CONFERE NO CONTRACHEQUE:", 54, NAVY), anim="stamp")
        items = [(50.36, 53.9, "1ª + 2ª = salário - INSS"), (54.37, 56.6, "hora extra e comissão"),
                 (56.67, 58.2, "caiu no prazo")]
        for i, (t0, t1, s) in enumerate(items):
            y = 600 + i * 120
            text(c, "%d." % (i + 1), 150, y, 64, MARKER, GOLD)
            show(c, t, t0, 200, y, L(s, 50, INK, MARKER), anim="left", d=0.3)
            show(c, t, t1, 920, y - 15, sc(check_icon, 36), anim="pop")
        return

    if t < 63.3:
        show(c, t, 58.66, CX, 500, M("NÃO CAIU ATÉ HOJE?", 64, RED), anim="stamp")
        show(c, t, 59.72, CX, 640, T("a empresa pode levar multa", 52, INK), anim="up")
        show(c, t, 61.39, CX, 790, lambda c: hl(c, "fala com o RH ou o sindicato", 0, 0, 54, LYELLOW), anim="stamp")
        return

    show(c, t, 63.39, CX, 520, M("QUANTO CAIU", 70, NAVY), anim="stamp")
    show(c, t, 63.9, CX, 630, M("PRA VOCÊ?", 84, RED), anim="stamp")
    show(c, t, 64.46, CX, 800, lambda c: hl(c, "COMENTA AÍ", 0, 0, 84, LYELLOW), anim="stamp")


SCENES = [(0.0, 999.0, cena)]
