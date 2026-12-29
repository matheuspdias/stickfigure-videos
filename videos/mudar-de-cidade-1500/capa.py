"""Capa do TikTok mudar-de-cidade-1500."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "MUDAR DE CIDADE", 540, 355, 92, MARKER, NAVY)
    text(c, "POR + R$ 1.500?", 540, 480, 104, MARKER, GREEN)
    line(c, 130, 1080, 950, 1080, 7, INK)
    for x, h, col, s, r in ((310, 400, GREEN, "+ R$ 1.500", "na proposta"), (770, 45, RED, "R$ 167", "sobra no mês")):
        rrect(c, x - 135, 1080 - h, 270, h, 12); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        text(c, s, x, 1080 - h - 55, 78, MARKER, col); text(c, r, x, 1135, 54, MARKER, col)
    c.save(); c.translate(770, 780); c.scale(0.9, 0.9); suitcase(c); c.restore()
    c.save(); c.translate(540, 1262); hl(c, "2 ANOS PRA EMPATAR", 0, 0, 74, PINKISH, RED); c.restore()
    other(c, 10, 540, 1482, 0.34, [(0, "head")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
