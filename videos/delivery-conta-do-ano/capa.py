"""Capa do TikTok delivery-conta-do-ano, estilo caderno (modelo videos/ferias-mes-seguinte/capa.py).
A grade do perfil corta para 3:4: o essencial fica entre y 260 e 1660."""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "DELIVERY 3x", 540, 400, 92, MARKER, NAVY)
    text(c, "POR SEMANA", 540, 510, 80, MARKER, NAVY)
    text(c, "no ano:", 540, 640, 56, HAND, DGRAY)
    text(c, "R$ 7.800", 540, 790, 140, MARKER, RED)
    c.save(); c.translate(540, 920); hl(c, "R$ 1.560 SÓ DE TAXA", 0, 0, 62, (1, 0.8, 0.76), RED); c.restore()
    c.save(); c.translate(210, 1290); c.scale(0.75, 0.75); package(c, "PEDIDO"); c.restore()
    c.save(); c.translate(460, 1310); c.scale(0.6, 0.6); sandwich(c); c.restore()
    hero(c, 10, 820, 1440, 0.85, [(0, "head")], [(0, "shocked")], look=-0.4)
    c.save(); c.translate(540, 1560); hl(c, "FAZ A CONTA", 0, 0, 60, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
