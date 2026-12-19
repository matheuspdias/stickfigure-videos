"""Capa do TikTok ferias-coletivas.
    python render.py stills videos/ferias-coletivas/capa.py out/capas_fc 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "FÉRIAS COLETIVAS?", 540, 370, 84, MARKER, NAVY)
    text(c, "seu salário de janeiro:", 540, 470, 58, HAND, INK)
    base, vmax, hmax = 1000, 3100, 380
    for x, v, col, d in ((250, 2267, GREEN, "férias"), (520, 1800, RED, "5/jan"), (790, 2700, GOLD, "5/fev")):
        hg = 3000 / vmax * hmax
        rrect(c, x - 75, base - hg, 150, hg, 10); c.set_dash([14, 10]); rgb(c, DGRAY); c.set_line_width(4); c.stroke(); c.set_dash([])
        h = v / vmax * hmax
        rrect(c, x - 75, base - h, 150, h, 10); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        text(c, d, x, base + 55, 44, MARKER, NAVY)
    line(c, 130, base, 930, base, 5, INK)
    c.save(); c.translate(520, base - 90); hl(c, "MENOR", 0, 0, 64, PINKISH, RED); c.restore()
    c.save(); c.translate(760, 1270); suitcase(c); c.restore()
    other(c, 10, 300, 1400, 0.45, [(0, "think")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
