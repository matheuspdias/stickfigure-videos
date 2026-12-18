"""Capa do TikTok decimo-terceiro-cai-hoje.
    python render.py stills videos/decimo-terceiro-cai-hoje/capa.py out/capas_13h 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "2ª PARCELA DO 13º", 540, 360, 84, MARKER, NAVY)
    c.save(); c.translate(540, 480); hl(c, "CAI ATÉ HOJE", 0, 0, 80, LYELLOW); c.restore()
    for i, (tit, val, col) in enumerate((("1ª parcela", "R$ 1.500", DGRAY), ("2ª parcela", "R$ 1.251", GREEN))):
        y = 640 + i * 190
        rrect(c, 120, y, 840, 150, 26); fs(c, (1, 1, 1), 5)
        rrect(c, 148, y + 30, 90, 90, 20); rgb(c, GREEN); c.fill()
        text(c, "$", 193, y + 100, 70, MARKER, (1, 1, 1))
        text(c, tit, 270, y + 92, 50, MARKER, INK, align="l")
        text(c, val, 930, y + 95, 60, MARKER, col, align="r")
    c.save(); c.translate(540, 1100); hl(c, "POR QUE VEM MENOR?", 0, 0, 64, PINKISH, RED); c.restore()
    other(c, 10, 300, 1400, 0.45, [(0, "think")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(760, 1290); calendar(c, "18", size=150); c.restore()
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
