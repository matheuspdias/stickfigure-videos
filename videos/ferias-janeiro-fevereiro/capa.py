"""Capa do TikTok ferias-janeiro-fevereiro.
    python render.py stills videos/ferias-janeiro-fevereiro/capa.py out/capas_fj 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "FÉRIAS EM JANEIRO?", 540, 370, 78, MARKER, NAVY)
    text(c, "seu salário de fevereiro:", 540, 470, 58, HAND, INK)
    base = 1000
    for x, v, col, d in ((230, 3631, GREEN, "dez"), (430, 2751, GREEN, "jan"), (630, 0, RED, "fev"), (830, 2751, GREEN, "mar")):
        h = max(6, v / 3700 * 380)
        rrect(c, x - 65, base - h, 130, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        text(c, d, x, base + 55, 46, MARKER, NAVY)
    line(c, 130, base, 930, base, 5, INK)
    c.save(); c.translate(630, base - 90); hl(c, "R$ 0", 0, 0, 80, PINKISH, RED); c.restore()
    c.save(); c.translate(760, 1270); suitcase(c); c.restore()
    other(c, 10, 300, 1400, 0.45, [(0, "think")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
