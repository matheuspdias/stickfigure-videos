"""Capa do TikTok trabalhar-no-natal.
    python render.py stills videos/trabalhar-no-natal/capa.py out/capas_tn 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "VAI TRABALHAR", 540, 370, 100, MARKER, NAVY)
    text(c, "NO NATAL?", 540, 490, 120, MARKER, RED)
    for x, n, col, s, bg, fg in ((310, "24", DGRAY, "+ R$ 0", PINKISH, RED), (770, "25", GREEN, "EM DOBRO", LGREEN, GREEN)):
        c.save(); c.translate(x, 740); c.scale(2.0, 2.0); calendar(c, n, top=col); c.restore()
        c.save(); c.translate(x, 1010); hl(c, s, 0, 0, 68, bg, fg); c.restore()
    text(c, "ou outra folga", 770, 1105, 50, HAND, INK)
    other(c, 10, 540, 1400, 0.62, [(0, "think")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1510); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
