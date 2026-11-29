"""Capa do TikTok morar-com-os-pais-ate-30, estilo caderno.
    python render.py stills videos/morar-com-os-pais-ate-30/capa.py out/capas_mp 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "MORAR COM OS PAIS", 540, 340, 84, MARKER, NAVY)
    text(c, "ATÉ OS 30?", 540, 460, 110, MARKER, RED)
    c.save(); c.translate(290, 680); c.scale(0.9, 0.9); moving_box(c); c.restore()
    c.save(); c.translate(790, 660); c.scale(1.3, 1.3); house(c, col=LYELLOW); c.restore()
    text(c, "saiu aos 22", 290, 840, 52, HAND, ORANGE)
    text(c, "ficou até 30", 790, 840, 52, HAND, GREEN)
    text(c, "R$ ???", 290, 920, 80, MARKER, ORANGE)
    text(c, "R$ ???", 790, 920, 80, MARKER, GREEN)
    other(c, 10, 290, 1330, 0.6, [(0, "shrug")], [(0, "worried")], shirt=ORANGE, fid=2, look=0.4)
    other(c, 10, 790, 1330, 0.6, [(0, "think_l")], [(0, "think")], shirt=GREEN, fid=3, hair="tuft", look=-0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
