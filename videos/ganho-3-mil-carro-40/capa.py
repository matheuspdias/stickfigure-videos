"""Capa do TikTok ganho-3-mil-carro-40."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def barra(c, x, h, col, s, r, b=1090, w=270, size=84):
    rrect(c, x - w / 2, b - h, w, h, 12); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    text(c, s, x, b - h - 55, size, MARKER, col); text(c, r, x, b + 55, 56, MARKER, col)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "GANHO R$ 3 MIL.", 540, 355, 100, MARKER, NAVY)
    text(c, "CARRO DE R$ 40 MIL?", 540, 475, 82, MARKER, RED)
    c.save(); c.translate(540, 670); c.scale(1.35, 1.35); car(c); c.restore()
    line(c, 130, 1120, 950, 1120, 7, INK)
    barra(c, 310, 220, GREEN, "R$ 2.751", "cai na conta", b=1120, size=78); barra(c, 770, 161, RED, "R$ 2.018", "vai pro carro", b=1120, size=78)
    c.save(); c.translate(540, 1285); hl(c, "CABE NO SALÁRIO?", 0, 0, 82, PINKISH, RED); c.restore()
    other(c, 10, 540, 1488, 0.33, [(0, "shrug")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
