"""Capa do TikTok ferias-e-ilusao."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "FÉRIAS É", 540, 355, 118, MARKER, NAVY)
    text(c, "ILUSÃO?", 540, 500, 150, MARKER, RED)
    b = 1100
    line(c, 130, b, 950, b, 7, INK)
    for x, h, col, s, r in ((310, 400, NAVY, "R$ 4.000", "cai na conta"), (770, 100, GREEN, "R$ 1.000", "é a mais")):
        rrect(c, x - 135, b - h, 270, h, 12); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        text(c, s, x, b - h - 55, 84, MARKER, col); text(c, r, x, b + 55, 58, MARKER, col)
    c.save(); c.translate(540, 1275); hl(c, "CADÊ O RESTO?", 0, 0, 80, PINKISH, RED); c.restore()
    other(c, 10, 540, 1490, 0.33, [(0, "shrug")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1575); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
