"""Capa do TikTok ferias-30-ou-15-15."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "FÉRIAS: 30 DIAS", 540, 360, 92, MARKER, NAVY)
    text(c, "OU 15 + 15?", 540, 480, 110, MARKER, ORANGE)
    base = 1010
    line(c, 110, base, 500, base, 6, INK); line(c, 580, base, 970, base, 6, INK)
    for x, v, col in ((205, 4000, NAVY), (675, 2000, ORANGE), (875, 1500, ORANGE)):
        h = v * 0.09
        rrect(c, x - 80, base - h, 160, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        text(c, "{:,}".format(v).replace(",", "."), x, base - h - 40, 54, MARKER, col)
    text(c, "ZERO", 400, base - 60, 66, MARKER, RED)
    for x, s in ((205, "na saída"), (400, "fevereiro"), (675, "na saída"), (875, "fevereiro")):
        text(c, s, x, base + 45, 40, HAND, INK)
    c.save(); c.translate(540, 1170); hl(c, "1 MÊS SEM SALÁRIO?", 0, 0, 76, PINKISH, RED); c.restore()
    other(c, 10, 540, 1420, 0.4, [(0, "think")], [(0, "surprised")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1525); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
