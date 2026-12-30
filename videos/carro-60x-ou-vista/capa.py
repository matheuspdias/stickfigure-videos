"""Capa do TikTok carro-60x-ou-vista."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "CARRO DE R$ 60 MIL", 540, 350, 88, MARKER, NAVY)
    text(c, "EM 60x SAI POR", 540, 465, 88, MARKER, NAVY)
    c.save(); c.translate(540, 625); hl(c, "R$ 104 MIL", 0, 0, 150, PINKISH, RED); c.restore()
    b, e = 1190, 0.0036
    line(c, 130, b, 950, b, 7, INK)
    for x, partes in ((310, ((60, NAVY),)), (770, ((60, NAVY), (44.3, RED)))):
        y = b
        for v, col in partes:
            h = v * 1000 * e; rrect(c, x - 135, y - h, 270, h, 10); fs(c, col, 6); y -= h
    text(c, "juros", 770, b - 82 * 1000 * e, 60, MARKER, (1, 1, 1))
    text(c, "o preço", 310, b + 50, 54, MARKER, NAVY); text(c, "o que paga", 770, b + 50, 54, MARKER, RED)
    c.save(); c.translate(330, 1490); c.scale(1.4, 1.4); car(c, RED); c.restore()
    hero(c, 10, 790, 1655, 0.77, [(0, "head")], [(0, "shocked")], look=-0.5)


SCENES = [(0, 999, capa)]
