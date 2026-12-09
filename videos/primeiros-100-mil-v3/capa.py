"""Capa do TikTok primeiros-100-mil-v3, estilo caderno.
    python render.py stills videos/primeiros-100-mil-v3/capa.py out/capas_pm3 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "OS PRIMEIROS", 540, 340, 96, MARKER, NAVY)
    text(c, "R$ 100 MIL", 540, 470, 140, MARKER, GREEN)
    c.save(); c.translate(540, 600); hl(c, "SÃO OS MAIS DIFÍCEIS", 0, 0, 62, LYELLOW); c.restore()
    for i, (w, rot, col) in enumerate(((600, "6 anos", NAVY), (360, "3,5 anos", LBLUE), (250, "2,5 anos", GREEN))):
        y = 740 + i * 120
        rrect(c, 120, y, w, 70, 12); fs(c, col, 6)
        text(c, rot, 120 + w + 20, y + 36, 54, MARKER, INK, align="l")
    text(c, "guardando o mesmo valor", 540, 1110, 52, HAND, DGRAY)
    hero(c, 10, 540, 1400, 0.4, [(0, "present")], [(0, "grin")])
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
