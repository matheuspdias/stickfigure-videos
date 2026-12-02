"""Capa do TikTok ganhar-mais-nao-enriquece.
    python render.py stills videos/ganhar-mais-nao-enriquece/capa.py out/capas_gm 10"""
from engine import *  # noqa

VERTICAL = True
PINKD = (0.85, 0.30, 0.52)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "GANHAR MAIS", 540, 350, 110, MARKER, NAVY)
    c.save(); c.translate(540, 480); hl(c, "NÃO TE DEIXA RICO", 0, 0, 80, (1, 0.8, 0.76), RED); c.restore()
    text(c, "ANA", 300, 640, 64, MARKER, PINKD); text(c, "BRUNO", 780, 640, 64, MARKER, GREEN)
    text(c, "R$ 3.000", 300, 730, 62, MARKER, NAVY); text(c, "R$ 6.000", 780, 730, 62, MARKER, NAVY)
    text(c, "5 anos depois?", 540, 860, 66, MARKER, GOLD)
    other(c, 10, 300, 1330, 0.6, [(0, "thumb")], [(0, "happy")], shirt=PINK, fid=4, hair="long", look=0.3)
    other(c, 10, 780, 1330, 0.6, [(0, "head")], [(0, "desperate")], shirt=GREEN, fid=3, hair="tuft", look=-0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
