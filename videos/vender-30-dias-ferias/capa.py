"""Capa do TikTok vender-30-dias-ferias."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "VENDER OS 30 DIAS", 540, 355, 88, MARKER, NAVY)
    text(c, "DE FÉRIAS?", 540, 480, 124, MARKER, RED)
    for i in range(30):
        a, b = i % 6, i // 6
        x, y = 155 + a * 130, 580 + b * 112
        ok = i < 10
        rrect(c, x, y, 118, 100, 14); fs(c, GREEN if ok else PINKISH, 5)
        text(c, str(i + 1), x + 59, y + 47, 52, MARKER, (1, 1, 1) if ok else INK)
        if not ok:
            line(c, x + 28, y + 22, x + 90, y + 78, 7, RED); line(c, x + 90, y + 22, x + 28, y + 78, 7, RED)
    c.save(); c.translate(540, 1240); hl(c, "A LEI SÓ DEIXA 10", 0, 0, 88, LGREEN, GREEN); c.restore()
    other(c, 10, 540, 1475, 0.35, [(0, "shrug")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1570); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
