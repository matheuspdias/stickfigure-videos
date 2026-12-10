"""Capa do TikTok solteiro-ou-morar-junto.
    python render.py stills videos/solteiro-ou-morar-junto/capa.py out/capas_sj 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "MORAR SOZINHO", 540, 340, 100, MARKER, ORANGE)
    text(c, "ou", 540, 440, 60, MARKER, DGRAY)
    text(c, "MORAR JUNTO?", 540, 540, 100, MARKER, GREEN)
    c.save(); c.translate(540, 680); hl(c, "QUEM JUNTA MAIS RÁPIDO?", 0, 0, 64, LYELLOW); c.restore()
    text(c, "+R$ 12 mil por ano", 540, 820, 74, MARKER, GREEN)
    other(c, 10, 230, 1330, 0.6, [(0, "shrug")], [(0, "think")], shirt=ORANGE, fid=2, look=0.3)
    other(c, 10, 660, 1330, 0.6, [(0, "arms_up")], [(0, "grin")], shirt=PINK, fid=4, hair="long", look=0.3)
    other(c, 10, 860, 1330, 0.6, [(0, "arms_up")], [(0, "grin")], shirt=GREEN, fid=3, hair="tuft", look=-0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
