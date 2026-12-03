"""Capa do TikTok guardar-500-por-mes.
    python render.py stills videos/guardar-500-por-mes/capa.py out/capas_g5 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "E SE VOCÊ GUARDASSE", 540, 340, 76, MARKER, NAVY)
    text(c, "R$ 500/MÊS?", 540, 470, 120, MARKER, GREEN)
    c.save(); c.translate(540, 620); hl(c, "DOS 25 AOS 60", 0, 0, 74, LYELLOW); c.restore()
    text(c, "R$ ???", 540, 770, 110, MARKER, GOLD)
    c.save(); c.translate(760, 1210); c.scale(1.1, 1.1); piggy(c, GOLD); c.restore()
    other(c, 10, 310, 1330, 0.6, [(0, "think")], [(0, "think")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
