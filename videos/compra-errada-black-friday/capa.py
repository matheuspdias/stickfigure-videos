"""Capa do TikTok compra-errada-black-friday, estilo caderno.
    python render.py stills videos/compra-errada-black-friday/capa.py out/capas_ce 10"""
from engine import *  # noqa

VERTICAL = True
PINKD = (0.85, 0.30, 0.52)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "COMO LIDAR COM", 540, 340, 88, MARKER, NAVY)
    c.save(); c.translate(540, 460); hl(c, "COMPRA ERRADA?", 0, 0, 96, (1, 0.8, 0.76), RED); c.restore()
    c.save(); c.translate(540, 640); hl(c, "BLACK FRIDAY", 0, 0, 56, INK, YELLOW); c.restore()
    text(c, "perdeu R$ 0", 290, 800, 58, MARKER, GREEN)
    text(c, "perdeu R$ 900", 790, 800, 58, MARKER, RED)
    text(c, "qual a diferença?", 540, 900, 60, HAND, NAVY)
    other(c, 10, 290, 1330, 0.6, [(0, "arms_up")], [(0, "grin")], shirt=PINK, fid=4, hair="long", look=0.4)
    other(c, 10, 790, 1330, 0.6, [(0, "head")], [(0, "desperate")], shirt=GREEN, fid=3, hair="tuft", look=-0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
