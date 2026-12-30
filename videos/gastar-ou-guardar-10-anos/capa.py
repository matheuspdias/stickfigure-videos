"""Capa do TikTok gastar-ou-guardar-10-anos."""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "GUARDAR 10 ANOS?", 540, 355, 92, MARKER, NAVY)
    text(c, "MELHOR GASTAR LOGO", 540, 475, 78, MARKER, RED)
    b, e = 1090, 0.0078
    line(c, 90, b, 990, b, 7, INK)
    for x, n, segs in ((225, "gasta tudo", ((36000, ORANGE),)), (540, "guarda tudo", ((60000, GREEN),)), (855, "metade", ((18000, ORANGE), (30000, GREEN)))):
        y = b
        for v, col in segs:
            h = v * e
            rrect(c, x - 125, y - h, 250, h, 10); fs(c, col, 6); text(c, "{} mil".format(v // 1000), x, y - h / 2 - 2, 60, MARKER, (1, 1, 1)); y -= h
        text(c, n, x, b + 50, 48, MARKER, INK)
    c.save(); c.translate(540, 1265); hl(c, "QUAL É O SEU TIME?", 0, 0, 80, LGREEN, GREEN); c.restore()
    other(c, 10, 540, 1482, 0.34, [(0, "think")], [(0, "happy")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
