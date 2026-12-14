"""Capa do TikTok aluguel-vs-financiamento (resultado escondido: ? x ?).
    python render.py stills videos/aluguel-vs-financiamento/capa.py out/capas_av 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "ALUGUEL", 540, 360, 120, MARKER, ORANGE)
    text(c, "x", 540, 460, 70, MARKER, DGRAY)
    text(c, "FINANCIAMENTO", 540, 560, 96, MARKER, GREEN)
    rrect(c, 250, 630, 580, 140, 26); fs(c, NAVY, 6)
    text(c, "?   x   ?", 540, 725, 90, MARKER, (1, 1, 1))
    c.save(); c.translate(540, 860); hl(c, "A PROVA DE UMA VEZ POR TODAS", 0, 0, 50, LYELLOW); c.restore()
    c.save(); c.translate(540, 1210); c.scale(1.3, 1.3); house(c, col=LYELLOW); c.restore()
    other(c, 10, 220, 1330, 0.55, [(0, "point_l")], [(0, "confident")], shirt=ORANGE, fid=2, look=0.3)
    other(c, 10, 860, 1330, 0.55, [(0, "point_l")], [(0, "confident")], shirt=GREEN, fid=3, hair="tuft", look=-0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
