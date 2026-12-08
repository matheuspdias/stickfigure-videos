"""Capa do TikTok quem-paga-o-aluguel.
    python render.py stills videos/quem-paga-o-aluguel/capa.py out/capas_al 10"""
from engine import *  # noqa

VERTICAL = True
PINKD = (0.85, 0.30, 0.52)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "ELE: R$ 5 MIL", 540, 340, 92, MARKER, GREEN)
    text(c, "ELA: R$ 2 MIL", 540, 450, 92, MARKER, PINKD)
    c.save(); c.translate(540, 600); hl(c, "QUEM PAGA O ALUGUEL?", 0, 0, 70, LYELLOW); c.restore()
    c.save(); c.translate(540, 870); c.scale(1.8, 1.8); house(c, col=LYELLOW); c.restore()
    other(c, 10, 260, 1330, 0.6, [(0, "think")], [(0, "think")], shirt=PINK, fid=4, hair="long", look=0.3)
    other(c, 10, 820, 1330, 0.6, [(0, "shrug")], [(0, "worried")], shirt=GREEN, fid=3, hair="tuft", look=-0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
