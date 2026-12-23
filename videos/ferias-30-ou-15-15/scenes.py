"""30 dias de férias x 15 + 15. Só TikTok: vertical 1080x1920, ~71,2 s, ESTILO CADERNO.
Dois grupos de barras lado a lado: o que cai antes de sair e o que cai em fevereiro. Depois, duas barras empilhadas
de R$ 7.000. Contas em contas.py."""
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


SFX = [(6.61, "tum"), (19.86, "tum"), (40.09, "soft_ding"), (44.48, "soft_ding"), (67.55, "tum")]

BASE, ESC = 930, 0.098


def bar(c, x, v, col, k=1.0, w=160, lab=True, y0=BASE, esc=ESC):
    h = v * esc * k
    if h >= 3:
        rrect(c, x - w / 2, y0 - h, w, h, min(10, h / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if lab:
        text(c, "{:,}".format(int(round(v * k))).replace(",", "."), x, y0 - h - 40, 52, MARKER, col)
    return y0 - h


def grupos(c, t, hook):
    """Esquerda: 30 dias (antes de sair, fev). Direita: 15 + 15 (antes de sair, fev)."""
    line(c, 90, BASE, 490, BASE, 5, INK); line(c, 550, BASE, 950, BASE, 5, INK)
    text(c, "30 DIAS", 290, 420, 60, MARKER, NAVY); text(c, "15 + 15", 750, 420, 60, MARKER, ORANGE)
    for x, s in ((190, "na saída"), (390, "fevereiro"), (650, "na saída"), (850, "fevereiro")):
        text(c, s, x, BASE + 45, 38, HAND, INK)
    if hook:
        k = 0.12 + 0.88 * ease_io(prog(t, 0.0, 3.2))
        bar(c, 190, 4000, NAVY, k); bar(c, 650, 2000, ORANGE, k); bar(c, 850, 1500, ORANGE, k)
        f = 1 - ease_io(prog(t, 4.3, 2.4))
        bar(c, 390, 3000, RED, f * k)
        return
    if t >= 14.79:
        bar(c, 190, 4000, NAVY, ease_out(prog(t, 14.79, 0.7)))
    if t >= 19.23:
        show(c, t, 19.86, 390, BASE - 60, MM("ZERO", 58, RED), anim="stamp")
    if t >= 23.94:
        bar(c, 650, 2000, ORANGE, ease_out(prog(t, 23.94, 0.6)))
    if t >= 26.84:
        bar(c, 850, 1500, GREEN, ease_out(prog(t, 28.08, 0.6)) if t >= 28.08 else 0.02, lab=t >= 28.08)


def somas(c, t):
    line(c, 130, 960, 910, 960, 5, INK)
    text(c, "30 dias", 290, 1010, 48, MARKER, NAVY); text(c, "15 + 15", 750, 1010, 48, MARKER, ORANGE)
    e = 0.068
    def pilha(x, segs):
        y = 960
        for t0, v, col, lab in segs:
            if t >= t0:
                k = ease_out(prog(t, t0, 0.4)); y1 = bar(c, x, v, col, k, w=260, lab=False, y0=y, esc=e)
                if k > 0.85:
                    text(c, lab, x, (y + y1) / 2 + 2, 34, MARKER, (1, 1, 1))
                y = y1
        return y
    ya = pilha(290, ((34.67, 4000, NAVY, "férias 4.000"), (35.39, 3000, BLUE, "salário 3.000")))
    yb = pilha(750, ((34.67, 2000, ORANGE, "férias 2.000"), (35.0, 2000, ORANGE, "férias 2.000"),
                     (35.39, 1500, GREEN, "salário 1.500"), (35.73, 1500, GREEN, "salário 1.500")))
    show(c, t, 37.91, 290, ya - 50, MM("R$ 7.000", 68, NAVY), anim="stamp")
    show(c, t, 40.09, 750, yb - 50, MM("R$ 7.000", 68, ORANGE), anim="stamp")


def cena(c, t):
    text(c, "30 DIAS OU 15 + 15?", CX, 230, 68, MARKER, NAVY)
    Y = 1075
    if t < 42.4 and t >= 9.0:
        text(c, "salário R$ 3.000 · valores antes dos descontos", CX, 315, 40, HAND, DGRAY)

    if t < 9.0:
        grupos(c, t, True)
        if t < 5.2:
            show(c, t, 2.99, CX, Y + 50, H("O DINHEIRO É O MESMO", 70, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 5.63, CX, Y + 10, T("mas em um deles:", 52, INK), anim="up")
            show(c, t, 6.61, CX, Y + 120, H("1 MÊS QUASE SEM SALÁRIO", 57, PINKISH, RED), anim="stamp")
    elif t < 33.8:
        grupos(c, t, False)
        if t < 22.6:
            show(c, t, 13.12, CX, Y, MM("30 dias em janeiro", 56, NAVY), anim="up")
            if t < 17.7:
                show(c, t, 16.62, CX, Y + 105, T("parece muito...", 56, DGRAY), anim="up")
            else:
                show(c, t, 18.16, CX, Y + 90, T("o salário de fevereiro vem quase zero:", 47, INK), anim="up")
                show(c, t, 20.8, CX, Y + 185, H("janeiro já foi pago", 60, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 23.13, CX, Y, MM("15 dias em janeiro", 56, ORANGE), anim="up")
            show(c, t, 26.84, CX, Y + 90, T("em fevereiro ainda cai metade do salário", 47, INK), anim="up")
            show(c, t, 30.89, CX, Y + 185, H("+ 15 dias em julho", 60), anim="stamp")
    elif t < 42.4:
        somas(c, t)
        show(c, t, 34.37, CX, Y + 20, T("férias + salário dos dois meses", 48, INK), anim="up")
        show(c, t, 40.98, CX, Y + 140, H("NEM R$ 1 DE DIFERENÇA", 66), anim="stamp")
    elif t < 53.6:
        show(c, t, 43.24, CX, 360, MM("não é QUANTO", 64, DGRAY), anim="up")
        show(c, t, 44.27, CX, 470, H("É QUANDO", 92), anim="stamp")
        show(c, t, 45.57, CX, 650, MM("30 DIAS", 66, NAVY), anim="stamp")
        for t0, s, ic, y in ((46.21, "descansa mais", check_icon, 745), (47.92, "guardar 1 salário", x_icon, 830)):
            show(c, t, t0, 260, y - 6, sc(ic, 34), anim="pop"); show(c, t, t0, 320, y, L(s, 52), anim="left", d=0.3)
        show(c, t, 49.71, CX, 990, MM("15 + 15", 66, ORANGE), anim="stamp")
        for t0, s, ic, y in ((50.78, "pesa menos no bolso", check_icon, 1085), (52.44, "descanso picado", x_icon, 1170)):
            show(c, t, t0, 260, y - 6, sc(ic, 34), anim="pop"); show(c, t, t0, 320, y, L(s, 52), anim="left", d=0.3)
    elif t < 67.4:
        show(c, t, 53.94, CX, 370, MM("AS REGRAS", 80, NAVY), anim="stamp")
        show(c, t, 54.58, CX, 490, H("só divide se você concordar", 56, LGREEN, GREEN), anim="stamp")
        show(c, t, 57.11, CX, 620, MM("até 3 vezes:", 60, INK), anim="up")
        for t0, x, s, col in ((59.46, 230, "14+", NAVY), (61.2, 520, "5+", ORANGE), (61.93, 810, "5+", ORANGE)):
            show(c, t, t0, x, 760, lambda c, s=s, col=col: (rrect(c, -110, -70, 220, 140, 18), rgb(c, col), c.fill(), text(c, s, 0, -14, 72, MARKER, (1, 1, 1)), text(c, "dias", 0, 42, 38, HAND, (1, 1, 1))), anim="pop")
        show(c, t, 63.47, CX, 960, MM("não pode começar", 58, RED), anim="up")
        show(c, t, 64.58, CX, 1050, MM("nos 2 dias antes de", 58, RED), anim="up")
        show(c, t, 65.69, CX, 1175, H("feriado ou da sua folga", 60, PINKISH, RED), anim="stamp")
    else:
        other(c, t, 230, 1290, 0.72, [(67, "shrug")], [(67, "happy")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, 67.97, CX, 420, MM("TIME 30", 104, NAVY), anim="stamp")
        show(c, t, 68.61, CX, 545, MM("ou", 60, DGRAY), anim="pop")
        show(c, t, 68.74, CX, 670, MM("TIME 15 + 15?", 104, ORANGE), anim="stamp")
        show(c, t, 70.24, 640, 960, H("COMENTA AÍ", 82), anim="stamp")


SCENES = [(0.0, 999.0, cena)]
