"""Capa do TikTok salario-minimo-2027.
    python render.py stills videos/salario-minimo-2027/capa.py out/capas_sm 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "SALÁRIO MÍNIMO 2027", 540, 360, 76, MARKER, NAVY)
    text(c, "R$ 1.743", 540, 560, 170, MARKER, GREEN)
    c.save(); c.translate(540, 700); hl(c, "+ R$ 122... mas não em janeiro", 0, 0, 52, LYELLOW); c.restore()
    c.save(); c.translate(540, 880); hl(c, "QUANDO CAI?", 0, 0, 80, PINKISH, RED); c.restore()
    c.save(); c.translate(540, 1010); hl(c, "QUANTO É DE VERDADE?", 0, 0, 64, PINKISH, RED); c.restore()
    other(c, 10, 300, 1400, 0.45, [(0, "think")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(760, 1280); calendar(c, "5", size=150); c.restore()
    text(c, "de fevereiro", 760, 1400, 44, MARKER, RED)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
