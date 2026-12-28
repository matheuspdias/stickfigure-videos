"""Capa do TikTok guardar-300-por-mes."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def barra(c, x, h, col, s, r, b=1090, w=270, size=84):
    rrect(c, x - w / 2, b - h, w, h, 12); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    text(c, s, x, b - h - 55, size, MARKER, col); text(c, r, x, b + 55, 56, MARKER, col)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "R$ 300 POR MÊS", 540, 355, 108, MARKER, GREEN)
    text(c, "EM 2027 VALE A PENA?", 540, 475, 74, MARKER, NAVY)
    line(c, 110, 1080, 970, 1080, 7, INK)
    for i, s in enumerate((3792, 7964, 12552, 17599, 23152, 29259, 35977, 43367, 51496, 60437)):
        x = 155 + i * 86; h1 = 3600 * (i + 1) * 0.0072; h2 = s * 0.0072 - h1
        rrect(c, x - 35, 1080 - h1, 70, h1, 6); fs(c, NAVY, 4)
        if h2 > 3:
            rrect(c, x - 35, 1080 - h1 - h2, 70, h2, 6); fs(c, GREEN, 4)
    text(c, "ano 1", 155, 1125, 46, MARKER, NAVY); text(c, "ano 10", 915, 1125, 46, MARKER, GREEN)
    text(c, "de + R$ 200 de juros", 330, 640, 54, MARKER, NAVY); text(c, "a + R$ 5.300 por ano", 340, 715, 54, MARKER, GREEN)
    c.save(); c.translate(540, 1262); hl(c, "NÃO DESISTE NO 1º ANO", 0, 0, 68, LGREEN, GREEN); c.restore()
    other(c, 10, 540, 1482, 0.34, [(0, "think")], [(0, "happy")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
