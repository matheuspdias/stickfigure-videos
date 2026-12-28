"""Capa do TikTok trocar-de-emprego-500."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def barra(c, x, h, col, s, r, b=1090, w=270, size=84):
    rrect(c, x - w / 2, b - h, w, h, 12); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    text(c, s, x, b - h - 55, size, MARKER, col); text(c, r, x, b + 55, 56, MARKER, col)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "TROCAR DE EMPREGO", 540, 355, 82, MARKER, NAVY)
    text(c, "POR + R$ 500?", 540, 480, 112, MARKER, GREEN)
    line(c, 130, 1090, 950, 1090, 7, INK)
    barra(c, 310, 420, NAVY, "R$ 3.451", "hoje"); barra(c, 770, 340, RED, "R$ 3.191", "proposta")
    c.save(); c.translate(540, 1262); hl(c, "SOBRA MENOS!", 0, 0, 92, PINKISH, RED); c.restore()
    other(c, 10, 540, 1482, 0.34, [(0, "head")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
