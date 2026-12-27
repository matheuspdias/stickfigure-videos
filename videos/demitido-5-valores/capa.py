"""Capa do TikTok demitido-5-valores."""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "FOI DEMITIDO?", 540, 355, 108, MARKER, RED)
    text(c, "CONFERE ESTES 5", 540, 485, 96, MARKER, NAVY)
    for i, (n, v, col) in enumerate((("dias trabalhados", "?", BLUE), ("aviso prévio", "?", NAVY), ("13º", "?", PURPLE), ("férias + terço", "?", GREEN), ("multa do FGTS", "?", ORANGE))):
        y = 625 + i * 118
        circle(c, 160, y, 46, col, 6); text(c, str(i + 1), 160, y - 2, 58, MARKER, (1, 1, 1))
        text(c, n, 240, y, 68, MARKER, INK, align="l"); text(c, v, 930, y, 80, MARKER, col)
    c.save(); c.translate(540, 1255); hl(c, "ANTES DE ASSINAR", 0, 0, 84, (1, 0.8, 0.76), RED); c.restore()
    other(c, 10, 540, 1480, 0.35, [(0, "head")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
