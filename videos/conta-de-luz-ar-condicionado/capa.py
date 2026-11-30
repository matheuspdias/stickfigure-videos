"""Capa do TikTok conta-de-luz-ar-condicionado, estilo caderno.
    python render.py stills videos/conta-de-luz-ar-condicionado/capa.py out/capas_cl 10"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from engine import *  # noqa
from scenes import ar, conta  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "COMO CALCULAR", 540, 340, 92, MARKER, NAVY)
    c.save(); c.translate(540, 455); hl(c, "A CONTA DE LUZ?", 0, 0, 86, LYELLOW); c.restore()
    c.save(); c.translate(300, 650); c.scale(1.2, 1.2); ar(c, 0.3); c.restore()
    c.save(); c.translate(760, 760); conta(c, "R$ ???"); c.restore()
    text(c, "ar ligado a noite toda", 300, 860, 44, HAND, DGRAY)
    other(c, 10, 300, 1330, 0.6, [(0, "head")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
