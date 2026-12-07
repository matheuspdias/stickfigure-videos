"""Capa do TikTok gastos-invisiveis.
    python render.py stills videos/gastos-invisiveis/capa.py out/capas_gi 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "SEU DINHEIRO", 540, 350, 104, MARKER, NAVY)
    text(c, "SOME?", 540, 470, 120, MARKER, RED)
    c.save(); c.translate(540, 610); hl(c, "R$ 10 MIL POR ANO", 0, 0, 78, (1, 0.8, 0.76), RED); c.restore()
    text(c, "sem você perceber", 540, 740, 62, HAND, DGRAY)
    c.save(); c.translate(760, 1150); qmark(c, 260, ORANGE); c.restore()
    other(c, 10, 320, 1330, 0.6, [(0, "head")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
