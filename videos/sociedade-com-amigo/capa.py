"""Capa do TikTok sociedade-com-amigo.
    python render.py stills videos/sociedade-com-amigo/capa.py out/capas_so 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "VOCÊ + SEU AMIGO", 540, 350, 84, MARKER, NAVY)
    text(c, "R$ 3 MIL CADA", 540, 470, 100, MARKER, GREEN)
    c.save(); c.translate(540, 610); hl(c, "QUANTO DÁ JUNTOS?", 0, 0, 72, LYELLOW); c.restore()
    text(c, "+ 4 combinados", 540, 760, 70, MARKER, GOLD)
    other(c, 10, 330, 1330, 0.6, [(0, "arms_up")], [(0, "grin")], shirt=ORANGE, fid=2, look=0.3)
    other(c, 10, 750, 1330, 0.6, [(0, "arms_up")], [(0, "grin")], shirt=GREEN, fid=3, hair="tuft", look=-0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
