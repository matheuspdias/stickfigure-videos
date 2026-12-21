"""Capa do TikTok pis-2027.
    python render.py stills videos/pis-2027/capa.py out/capas_pis 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "PIS 2027", 540, 380, 120, MARKER, NAVY)
    c.save(); c.translate(540, 520); hl(c, "VOCÊ PODE FICAR SEM", 0, 0, 70, PINKISH, RED); c.restore()
    c.save(); c.translate(540, 720)
    rrect(c, -380, -110, 760, 220, 26); fs(c, (1, 1, 1), 5)
    rrect(c, -350, -76, 130, 130, 22); rgb(c, GREEN); c.fill()
    text(c, "PIS", -285, 12, 50, MARKER, (1, 1, 1))
    text(c, "ABONO SALARIAL", -190, -30, 44, MARKER, NAVY, align="l")
    text(c, "R$ 1.743", -190, 50, 74, MARKER, GREEN, align="l")
    line(c, -380, -110, 380, 110, 14, RED); line(c, 380, -110, -380, 110, 14, RED)
    c.restore()
    text(c, "a regra dos 2 mínimos mudou", 540, 920, 56, HAND, INK)
    other(c, 10, 300, 1400, 0.45, [(0, "think")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(760, 1280); calendar(c, "15", size=150); c.restore()
    text(c, "de fevereiro", 760, 1400, 44, MARKER, NAVY)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
