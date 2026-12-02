"""Capa do TikTok juntar-ganhando-minimo.
    python render.py stills videos/juntar-ganhando-minimo/capa.py out/capas_jm 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "DÁ PRA JUNTAR", 540, 350, 100, MARKER, NAVY)
    text(c, "GANHANDO", 540, 460, 96, MARKER, NAVY)
    c.save(); c.translate(540, 590); hl(c, "SALÁRIO MÍNIMO?", 0, 0, 86, LYELLOW); c.restore()
    text(c, "3 coisas", 540, 740, 80, MARKER, GOLD)
    text(c, "1 ano = R$ ???", 540, 860, 80, MARKER, GREEN)
    c.save(); c.translate(760, 1220); c.scale(1.1, 1.1); piggy(c, GOLD); c.restore()
    other(c, 10, 320, 1330, 0.6, [(0, "think")], [(0, "think")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
