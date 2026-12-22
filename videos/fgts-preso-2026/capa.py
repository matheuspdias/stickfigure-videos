"""Capa do TikTok fgts-preso-2026.
    python render.py stills videos/fgts-preso-2026/capa.py out/capas_fg 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "DEMITIDO EM 2026", 540, 370, 88, MARKER, NAVY)
    c.save(); c.translate(540, 500); hl(c, "FGTS PRESO?", 0, 0, 104, PINKISH, RED); c.restore()
    c.save(); c.translate(540, 800); c.scale(1.5, 1.5); padlock(c, GOLD); c.restore()
    c.save(); c.translate(540, 1070); hl(c, "VAI LIBERAR?", 0, 0, 92, LGREEN, GREEN); c.restore()
    other(c, 10, 540, 1400, 0.55, [(0, "think")], [(0, "sad")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1510); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
