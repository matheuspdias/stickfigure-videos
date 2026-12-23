"""Capa do TikTok prazo-vender-ferias."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "VENDER FÉRIAS", 540, 360, 100, MARKER, NAVY)
    text(c, "TEM PRAZO!", 540, 490, 124, MARKER, RED)
    rrect(c, 120, 720, 580, 80, 12); rgb(c, GREEN); c.fill()
    rrect(c, 700, 720, 260, 80, 12); rgb(c, RED); c.fill()
    line(c, 700, 690, 700, 830, 10, INK)
    text(c, "pode", 410, 660, 64, MARKER, GREEN); text(c, "NÃO", 840, 655, 80, MARKER, RED)
    text(c, "seu prazo", 700, 880, 56, MARKER, INK)
    c.save(); c.translate(540, 1070); hl(c, "QUAL É A SUA DATA?", 0, 0, 78, LYELLOW); c.restore()
    other(c, 10, 540, 1400, 0.5, [(0, "think")], [(0, "surprised")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1520); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
