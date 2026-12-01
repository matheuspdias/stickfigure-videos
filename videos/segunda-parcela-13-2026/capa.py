"""Capa do TikTok segunda-parcela-13-2026.
    python render.py stills videos/segunda-parcela-13-2026/capa.py out/capas_sp 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "2ª PARCELA", 540, 350, 120, MARKER, NAVY)
    text(c, "DO 13º", 540, 480, 120, MARKER, NAVY)
    c.save(); c.translate(540, 620); hl(c, "VEM MENOR", 0, 0, 90, (1, 0.8, 0.76), RED); c.restore()
    text(c, "1ª: R$ 1.500", 540, 790, 80, MARKER, GREEN)
    text(c, "2ª: R$ ???", 540, 900, 80, MARKER, RED)
    other(c, 10, 540, 1330, 0.6, [(0, "head")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
