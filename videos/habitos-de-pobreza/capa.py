"""Capa do TikTok habitos-de-pobreza.
    python render.py stills videos/habitos-de-pobreza/capa.py out/capas_hp 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "4 HÁBITOS", 540, 350, 120, MARKER, NAVY)
    text(c, "DE POBREZA", 540, 470, 110, MARKER, RED)
    c.save(); c.translate(540, 620); hl(c, "- R$ 15 MIL POR ANO", 0, 0, 76, (1, 0.8, 0.76), RED); c.restore()
    text(c, "o 1º você fez essa semana", 540, 760, 56, HAND, DGRAY)
    c.save(); c.translate(760, 1150); phone(c, NAVY); c.restore()
    other(c, 10, 320, 1330, 0.6, [(0, "head")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
