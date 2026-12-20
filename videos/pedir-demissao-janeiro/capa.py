"""Capa do TikTok pedir-demissao-janeiro.
    python render.py stills videos/pedir-demissao-janeiro/capa.py out/capas_pd 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "VAI PEDIR DEMISSÃO", 540, 360, 80, MARKER, NAVY)
    text(c, "EM JANEIRO?", 540, 460, 90, MARKER, RED)
    rrect(c, 130, 540, 820, 380, 22); fs(c, (1, 1, 1), 5)
    text(c, "TERMO DE RESCISÃO", 540, 600, 44, MARKER, NAVY)
    text(c, "salário + 13º + férias", 170, 690, 42, MARKER, INK, align="l"); text(c, "3.750", 910, 690, 46, MARKER, GREEN, align="r")
    text(c, "aviso não cumprido", 170, 770, 42, MARKER, INK, align="l"); text(c, "- 3.000", 910, 770, 46, MARKER, RED, align="r")
    line(c, 160, 820, 920, 820, 4, INK)
    text(c, "TOTAL", 170, 885, 52, MARKER, NAVY, align="l"); text(c, "R$ 750", 910, 885, 62, MARKER, RED, align="r")
    c.save(); c.translate(540, 1040); hl(c, "CUIDADO COM O AVISO", 0, 0, 64, PINKISH, RED); c.restore()
    other(c, 10, 300, 1400, 0.45, [(0, "think")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(760, 1280); calendar(c, "15", size=150); c.restore()
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
