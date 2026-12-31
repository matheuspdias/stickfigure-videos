"""Capa do TikTok guardando-e-devendo-cartao."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "GUARDANDO E", 540, 355, 110, MARKER, GREEN)
    text(c, "DEVENDO NO CARTÃO?", 540, 480, 76, MARKER, RED)
    b = 1090
    line(c, 130, b, 950, b, 7, INK)
    for x, h, col, s, r in ((310, 34, GREEN, "+ R$ 35", "rende no mês"), (770, 400, RED, "- R$ 459", "o cartão cobra")):
        rrect(c, x - 135, b - h, 270, h, 12); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        text(c, s, x, b - h - 55, 86, MARKER, col); text(c, r, x, b + 55, 50, MARKER, col)
    c.save(); c.translate(310, 760); piggy(c); c.restore()
    c.save(); c.translate(540, 1265); hl(c, "VOCÊ ESTÁ PERDENDO", 0, 0, 78, PINKISH, RED); c.restore()
    other(c, 10, 540, 1482, 0.34, [(0, "head")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
