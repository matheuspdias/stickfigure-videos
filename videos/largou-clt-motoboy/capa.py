"""Capa do TikTok largou-clt-motoboy, estilo caderno.
    python render.py stills videos/largou-clt-motoboy/capa.py out/capas_mb 10"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from engine import *  # noqa
from scenes import moto  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "LARGOU A CLT", 540, 350, 100, MARKER, NAVY)
    c.save(); c.translate(540, 470); hl(c, "PRA SER MOTOBOY", 0, 0, 80, LYELLOW); c.restore()
    text(c, "faturou R$ 4.368", 540, 620, 76, MARKER, GREEN)
    text(c, "sobrou QUANTO?", 540, 730, 80, MARKER, RED)
    c.save(); c.translate(660, 1150); c.scale(1.1, 1.1); moto(c); c.restore()
    other(c, 10, 280, 1330, 0.6, [(0, "think")], [(0, "think")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
