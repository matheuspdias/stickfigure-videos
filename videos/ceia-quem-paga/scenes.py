"""Hoje a ceia é na sua casa? Só TikTok: vertical 1080x1920, ~65 s, ESTILO CADERNO.
Duas barras lado a lado (você x os outros 7), depois 8 barras iguais de R$ 83. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")
SFX = [(3.67, "tum"), (17.07, "tum"), (19.57, "soft_ding"), (41.07, "soft_ding"), (63.9, "soft_ding")]
BASE, ESC = 930, 0.62


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def bar(c, x, v, col, k=1.0, w=240, size=78, y0=BASE, esc=ESC, lab=True):
    h = v * esc * k
    if h >= 3:
        rrect(c, x - w / 2, y0 - h, w, h, min(12, h / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    if lab:
        text(c, "R$ {}".format(int(round(v * k))), x, y0 - h - 50, size, MARKER, col)


def duas(c, t, k, zero=True):
    line(c, 130, BASE, 910, BASE, 6, INK)
    text(c, "VOCÊ", 290, BASE + 50, 56, MARKER, RED); text(c, "OS OUTROS 7", 750, BASE + 50, 56, MARKER, GREEN)
    bar(c, 290, 664, RED, k)
    if zero:
        text(c, "R$ 0", 750, BASE - 50, 78, MARKER, GREEN)


def cena(c, t):
    if t < 58.9:
        text(c, "HOJE A CEIA É NA SUA CASA?", CX, 230, 62, MARKER, NAVY)
    if 5.6 <= t < 34.9:
        text(c, "ceia pra 8 pessoas: média de R$ 664 (InfoPrice, nov/2026)", CX, 312, 36, HAND, DGRAY)

    if t < 5.6:
        duas(c, t, 0.15 + 0.85 * ease_io(prog(t, 0.0, 3.6)))
        c.save(); c.translate(750, 620); c.scale(0.85, 0.85); roast(c); c.restore()
        show(c, t, 2.60, CX, 1095, MM("você vai pagar o Natal", 60, INK), anim="up")
        show(c, t, 3.58, CX, 1210, H("DE TODO MUNDO", 88, PINKISH, RED), anim="stamp")
    elif t < 12.5:
        show(c, t, 5.72, CX, 560, sc(roast, s=1.7), anim="pop")
        for i in range(8):
            show(c, t, 6.2 + i * 0.09, 170 + i * 100, 780, lambda c: (circle(c, 0, -30, 24, LYELLOW, 5), rrect(c, -30, 0, 60, 55, 22), fs(c, ORANGE, 5)), anim="pop")
        show(c, t, 7.64, CX, 905, MM("com peru e chester", 56, NAVY), anim="up")
        if t >= 9.3:
            k = ease_out(prog(t, 9.3, 1.6))
            text(c, "R$ {}".format(int(round(664 * k))), CX, 1060, 150, MARKER, RED)
        show(c, t, 11.53, CX, 1200, T("em média, este ano", 52, INK), anim="up")
    elif t < 17.9:
        duas(c, t, ease_out(prog(t, 12.76, 0.8)), zero=t >= 17.07)
        show(c, t, 13.0, CX, 1095, MM("você paga sozinho", 60, INK), anim="up")
        show(c, t, 17.07, CX, 1210, H("PRA ELES: ZERO", 80, LGREEN, GREEN), anim="stamp")
    elif t < 21.5:
        line(c, 90, BASE, 950, BASE, 6, INK)
        show(c, t, 18.33, CX, 460, MM("664 dividido por 8", 66, INK), anim="up")
        for i in range(8):
            x = 150 + i * 106
            k = ease_out(prog(t, 18.8 + i * 0.07, 0.4))
            if k > 0:
                bar(c, x, 83, GREEN if i else RED, k, w=84, esc=2.2, lab=False)
                if k > 0.9:
                    text(c, "83", x, BASE - 83 * 2.2 - 38, 50, MARKER, INK)
        text(c, "você", 150, BASE + 42, 40, HAND, RED)
        show(c, t, 19.57, CX, 1140, H("R$ 83 PRA CADA UM", 84, LGREEN, GREEN), anim="stamp")
    elif t < 29.8:
        line(c, 130, BASE, 910, BASE, 6, INK)
        bar(c, 290, 664, RED); bar(c, 750, 83, GREEN)
        text(c, "paga tudo", 290, BASE + 48, 50, MARKER, RED); text(c, "racha", 750, BASE + 48, 50, MARKER, GREEN)
        show(c, t, 22.51, 700, 640, H("+ R$ 581", 88, PINKISH, RED), anim="stamp")
        show(c, t, 24.6, CX, 1080, T("pra quem ganha um salário mínimo:", 50, INK), anim="up")
        show(c, t, 26.18, CX, 1175, MM("mais de 1/3 do salário", 64, RED), anim="stamp")
        show(c, t, 28.67, CX, 1275, T("numa noite só", 54, INK), anim="up")
    elif t < 34.9:
        show(c, t, 29.91, CX, 440, MM("e ainda nem entrou:", 62, INK), anim="up")
        for t0, s, y in ((30.94, "o gás", 600), (31.66, "o forno a tarde inteira", 730), (33.54, "quem vai lavar a louça", 860)):
            show(c, t, t0, 150, y - 4, sc(x_icon, 36), anim="pop"); show(c, t, t0, 220, y, L(s, 62), anim="left", d=0.3)
        other(c, t, CX, 1290, 0.62, [(29.9, "hips"), (33.5, "shrug")], [(29.9, "sad")], shirt=ORANGE, fid=2)
    elif t < 47.6:
        if t < 38.9:
            show(c, t, 35.29, CX, 440, H("CALMA!", 100), anim="stamp")
            show(c, t, 36.01, CX, 590, MM("não precisa cobrar", 62, INK), anim="up")
            show(c, t, 37.04, CX, 670, MM("parente na porta", 62, INK), anim="up")
            show(c, t, 38.36, CX, 800, H("AINDA DÁ TEMPO", 76, LGREEN, GREEN), anim="stamp")
            other(c, t, CX, 1290, 0.68, [(35, "present"), (38.3, "thumb")], [(35, "happy")], shirt=ORANGE, fid=2)
        else:
            rrect(c, 110, 330, 820, 950, 50); fs(c, NAVY, 7)
            rrect(c, 140, 420, 760, 820, 24); fs(c, (0.93, 0.96, 0.92), 4)
            text(c, "GRUPO DA FAMÍLIA", CX, 372, 48, MARKER, (1, 1, 1))
            def balao(t0, x, y, w, s, col, s2=None):
                show(c, t, t0, x, y, lambda c: (rrect(c, -w / 2, -58, w, 116, 26), fs(c, col, 4), text(c, s, 0, -4, 48, MARKER, INK)), anim="pop")
            balao(41.07, 640, 510, 480, "eu faço o peru", LGREEN)
            balao(42.05, 600, 650, 560, "quem traz o resto?", LGREEN)
            balao(43.41, 420, 805, 520, "arroz e salada!", WHITE)
            balao(45.42, 385, 955, 450, "a sobremesa!", WHITE)
            balao(46.83, 350, 1105, 380, "a bebida!", WHITE)
    elif t < 54.9:
        show(c, t, 47.81, CX, 400, MM("no ano que vem,", 64, INK), anim="up")
        show(c, t, 48.70, CX, 505, H("COMBINA ANTES", 88), anim="stamp")
        for t0, n, s, y in ((49.97, "1", "soma o total", 700), (50.86, "2", "divide pelos adultos", 840), (52.35, "3", "cada um manda o pix", 980)):
            show(c, t, t0, 170, y, lambda c, n=n: (circle(c, 0, 0, 46, GOLD, 6), text(c, n, 0, -2, 56, MARKER, INK)), anim="pop")
            show(c, t, t0, 245, y, L(s, 60), anim="left", d=0.3)
        show(c, t, 53.51, CX, 1150, H("até o dia 20", 72, LGREEN, GREEN), anim="stamp")
    elif t < 58.9:
        show(c, t, 55.47, CX, 420, MM("você é o convidado?", 70, INK), anim="up")
        show(c, t, 57.43, CX, 560, H("NÃO CHEGA DE MÃO VAZIA", 66, PINKISH, RED), anim="stamp")
        other(c, t, 370, 1280, 0.8, [(55, "stand"), (57.4, "point_r")], [(55, "happy")], shirt=GREEN, fid=2, look=0.4)
        show(c, t, 57.43, 730, 1130, sc(gift, s=1.1), anim="drop")
    else:
        text(c, "NA SUA FAMÍLIA:", CX, 250, 70, MARKER, NAVY)
        show(c, t, 60.19, CX, 400, MM("TODO MUNDO RACHA", 78, GREEN), anim="stamp")
        show(c, t, 61.17, CX, 505, MM("ou", 58, DGRAY), anim="pop")
        show(c, t, 61.47, CX, 620, MM("SOBRA PRO MESMO?", 78, RED), anim="stamp")
        show(c, t, 62.96, 650, 830, H("COMENTA AÍ", 78), anim="stamp")
        other(c, t, 240, 1290, 0.72, [(58.9, "shrug"), (63.8, "arms_up")], [(58.9, "happy")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, 63.9, 650, 1010, MM("FELIZ NATAL!", 68, RED), anim="stamp")
        show(c, t, 63.9, 650, 1190, sc(roast, s=0.9), anim="pop")


SCENES = [(0.0, 999.0, cena)]
