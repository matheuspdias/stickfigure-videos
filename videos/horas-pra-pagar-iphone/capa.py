"""Capa do TikTok horas-pra-pagar-iphone, estilo caderno.
    python render.py stills videos/horas-pra-pagar-iphone/capa.py out/capas_ip 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "QUANTAS HORAS", 540, 340, 96, MARKER, NAVY)
    text(c, "PRA PAGAR", 540, 450, 96, MARKER, NAVY)
    c.save(); c.translate(540, 560); hl(c, "UM IPHONE?", 0, 0, 96, LYELLOW); c.restore()
    c.save(); c.translate(300, 860); c.scale(1.6, 1.6); phone(c, NAVY); c.restore()
    text(c, "R$ 11.999", 720, 790, 76, MARKER, RED)
    text(c, "??? HORAS", 720, 900, 76, MARKER, RED)
    other(c, 10, 720, 1330, 0.6, [(0, "head")], [(0, "shocked")], shirt=ORANGE, fid=2, look=-0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
