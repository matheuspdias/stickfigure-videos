"""Capa do TikTok tv-a-vista-ou-parcelado.
    python render.py stills videos/tv-a-vista-ou-parcelado/capa.py out/capas_tv 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "TV DE R$ 3.000", 540, 350, 100, MARKER, NAVY)
    text(c, "PIX, 10x OU 18x?", 540, 470, 84, MARKER, GOLD)
    c.save(); c.translate(540, 600); hl(c, "UM CUSTA + R$ 1.700", 0, 0, 70, (1, 0.8, 0.76), RED); c.restore()
    c.save(); c.translate(720, 1050)
    rrect(c, -190, -110, 380, 220, 14); fs(c, INK, 0)
    rrect(c, -176, -96, 352, 192, 8); fs(c, (0.62, 0.82, 0.95), 0)
    line(c, 0, 110, 0, 140, 8, INK); line(c, -70, 142, 70, 142, 8, INK)
    c.restore()
    other(c, 10, 290, 1330, 0.6, [(0, "head")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
