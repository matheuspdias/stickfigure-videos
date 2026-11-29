"""Capa do TikTok vender-carro-loja-ou-particular, estilo caderno.
    python render.py stills videos/vender-carro-loja-ou-particular/capa.py out/capas_vc 10"""
from engine import *  # noqa

VERTICAL = True
PINKD = (0.85, 0.30, 0.52)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "QUANTO A REVENDA", 540, 340, 82, MARKER, NAVY)
    c.save(); c.translate(540, 455); hl(c, "PAGA NO SEU CARRO?", 0, 0, 76, LYELLOW); c.restore()
    c.save(); c.translate(540, 650); c.scale(1.0, 1.0); car(c, LBLUE); c.restore()
    text(c, "Fipe: R$ 60 mil", 540, 790, 60, HAND, DGRAY)
    text(c, "loja: R$ ???", 290, 890, 60, MARKER, PINKD)
    text(c, "particular: R$ ???", 760, 890, 52, MARKER, GREEN)
    other(c, 10, 290, 1330, 0.6, [(0, "shrug")], [(0, "worried")], shirt=PINK, fid=4, hair="long", look=0.4)
    other(c, 10, 790, 1330, 0.6, [(0, "think_l")], [(0, "think")], shirt=GREEN, fid=3, hair="tuft", look=-0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
