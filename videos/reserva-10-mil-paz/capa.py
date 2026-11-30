"""Capa do TikTok reserva-10-mil-paz, estilo caderno.
    python render.py stills videos/reserva-10-mil-paz/capa.py out/capas_rs 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "R$ 10.000", 540, 400, 170, MARKER, GREEN)
    text(c, "não é coisa de rico", 540, 540, 70, MARKER, NAVY)
    c.save(); c.translate(540, 660); hl(c, "É PAZ", 0, 0, 110, LGREEN, GREEN); c.restore()
    c.save(); c.translate(540, 880); c.scale(1.3, 1.3); piggy(c, GOLD); c.restore()
    text(c, "faz a conta do que muda", 540, 1040, 52, HAND, DGRAY)
    other(c, 10, 300, 1330, 0.55, [(0, "head")], [(0, "worried")], shirt=ORANGE, fid=2, look=0.4)
    other(c, 10, 780, 1330, 0.55, [(0, "arms_up")], [(0, "grin")], shirt=GREEN, fid=3, hair="tuft", look=-0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
