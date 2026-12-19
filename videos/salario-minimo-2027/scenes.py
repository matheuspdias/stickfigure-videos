"""Salário mínimo 2027 (R$ 1.743). Só TikTok: vertical 1080x1920, ~69 s, ESTILO CADERNO.
Gancho: o salário que cai em janeiro não vem maior (é o de dezembro). Notificações 5/jan x 5/fev, barra do aumento
(122 bruto -> 113 líquido -> 79 inflação + 43 aumento real), o que mais muda (aposentadoria, BPC, seguro, DAS do MEI).
Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(6.27, "tum"), (19.09, "soft_ding"), (38.0, "tum"), (51.17, "soft_ding"), (63.53, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def notif(titulo, quando, valor, col_val=GREEN, w=840):
    def f(c):
        rrect(c, -w / 2, -80, w, 160, 26); fs(c, (1, 1, 1), 5)
        rrect(c, -w / 2 + 28, -46, 92, 92, 20); rgb(c, GREEN); c.fill()
        text(c, "$", -w / 2 + 74, 26, 70, MARKER, (1, 1, 1))
        text(c, "BANCO · " + quando, -w / 2 + 145, -28, 32, HAND, DGRAY, align="l")
        text(c, titulo, -w / 2 + 145, 20, 40, MARKER, INK, align="l")
        if valor:
            text(c, valor, w / 2 - 30, 20, 54, MARKER, col_val, align="r")
    return f


def seg(c, x, y, w, h, col):
    if w <= 1:
        return
    rrect(c, x, y, w, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()


def cena(c, t):
    text(c, "SALÁRIO MÍNIMO 2027", CX, 220, 64, MARKER, NAVY)

    if t < 8.4:
        v = 1621 + 122 * ease_io(prog(t, 0.0, 3.4))
        text(c, reais(v), CX, 520, 150, MARKER, GREEN if v > 1700 else NAVY)
        show(c, t, 1.0, CX, 640, MM("+ R$ 122", 70, GREEN), anim="pop")
        show(c, t, 3.84, CX, 810, sc(calendar, "JAN", s=1.0), anim="pop")
        show(c, t, 4.78, CX, 960, T("mas o salário que cai em janeiro", 52, INK), anim="up")
        show(c, t, 6.27, CX, 1090, lambda c: hl(c, "NÃO VEM MAIOR", 0, 0, 76, PINKISH, RED), anim="stamp")
        return

    if t < 32.8:
        show(c, t, 8.53, CX, 400, T("quem é CLT recebe DEPOIS de trabalhar", 46, DGRAY), anim="up")
        show(c, t, 11.0, CX, 540, notif("salário de DEZEMBRO", "5/jan", reais(1621) if t >= 15.44 else "", NAVY), anim="drop")
        show(c, t, 13.98, CX, 660, T("valor antigo", 44, DGRAY), anim="up")
        show(c, t, 17.64, CX, 800, notif("salário de JANEIRO", "5/fev", reais(1743) if t >= 19.09 else ""), anim="drop")
        show(c, t, 19.09, CX, 920, T("1º com o valor novo", 44, GREEN), anim="up")
        if t >= 24.43:
            show(c, t, 24.43, CX, 1020, lambda c: hl(c, "só em 5 DE FEVEREIRO", 0, 0, 56, LYELLOW), anim="stamp")
        if t >= 26.16:
            show(c, t, 26.97, CX, 1130, T("janeiro inteiro com o salário antigo", 44, INK), anim="up")
            show(c, t, 30.64, 330, 1230, lambda c: hl(c, "IPVA", 0, 0, 48, PINKISH, RED), anim="drop")
            show(c, t, 31.49, 650, 1230, lambda c: hl(c, "material escolar", 0, 0, 48, PINKISH, RED), anim="drop")
        return

    if t < 52.7:
        show(c, t, 32.86, CX, 400, M("O AUMENTO DE VERDADE", 58, NAVY), anim="stamp")
        X0, W, H = 140, 760, 110
        # 122 bruto
        if t >= 34.69:
            k = ease_out(prog(t, 34.69, 0.7))
            if t < 41.0:
                seg(c, X0, 500, W * k, H, GREEN)
                text(c, "+ R$ 122 bruto", X0 + W / 2, 575, 54, MARKER, (1, 1, 1)) if k > 0.6 else None
                if t >= 38.0:
                    ki = ease_io(prog(t, 38.0, 0.6))
                    wi = W * 9 / 122 * ki
                    seg(c, X0 + W - wi, 500, wi, H, RED)
                    show(c, t, 38.2, X0 + W - 30, 680, MM("- INSS", 48, RED), anim="pop")
                show(c, t, 39.45, CX, 790, lambda c: hl(c, "uns R$ 113 na conta", 0, 0, 60, LGREEN, GREEN), anim="stamp")
            else:
                W2 = W * 113 / 122
                ks = ease_io(prog(t, 44.0, 0.8))
                wi = W2 * 79 / 113 * ks
                seg(c, X0, 500, W2, H, GREEN)
                seg(c, X0, 500, wi, H, LGRAY)
                text(c, "R$ 113", X0 + W2 / 2, 575, 54, MARKER, (1, 1, 1)) if t < 44.0 else None
                if t >= 44.6:
                    text(c, "79", X0 + wi / 2, 575, 54, MARKER, INK)
                    text(c, "43", X0 + wi + (W2 - wi) / 2, 575, 50, MARKER, (1, 1, 1))
                show(c, t, 41.42, CX, 760, T("inflação do ano: quase 5%", 50, DGRAY), anim="up")
                show(c, t, 44.02, 360, 660, MM("só repõe os preços", 44, DGRAY), anim="left", d=0.3)
                if t >= 47.84:
                    show(c, t, 47.84, CX, 900, T("o que dá pra comprar a mais:", 50, INK), anim="up")
                    show(c, t, 51.17, CX, 1020, lambda c: hl(c, "uns R$ 40 por mês", 0, 0, 72, LYELLOW), anim="stamp")
        return

    if t < 63.4:
        show(c, t, 52.75, CX, 420, M("TAMBÉM MUDA:", 62, NAVY), anim="stamp")
        items = [(54.53, "aposentadoria de 1 mínimo"), (56.11, "BPC"), (57.01, "piso do seguro-desemprego")]
        for i, (t0, s) in enumerate(items):
            y = 560 + i * 110
            show(c, t, t0, 150, y, L(s, 50), anim="left", d=0.3)
            show(c, t, t0 + 0.3, 900, y - 15, sc(check_icon, 34), anim="pop")
        show(c, t, 58.88, CX, 900, T("tudo vai pra R$ 1.743", 50, GREEN), anim="up")
        show(c, t, 61.53, CX, 1040, MM("DAS do MEI: R$ 81 -> R$ 87", 54, RED), anim="stamp")
        return

    show(c, t, 63.53, CX, 480, M("VOCÊ GANHA", 66, NAVY), anim="stamp")
    show(c, t, 64.09, CX, 590, M("UM SALÁRIO MÍNIMO?", 66, RED), anim="stamp")
    show(c, t, 65.13, CX, 760, lambda c: hl(c, "COMENTA AÍ", 0, 0, 84, LYELLOW), anim="stamp")
    show(c, t, 67.3, CX, 900, T("e manda pra quem também ganha", 46, DGRAY), anim="up")


SCENES = [(0.0, 999.0, cena)]
