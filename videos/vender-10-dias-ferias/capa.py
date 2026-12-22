"""Capa do TikTok vender-10-dias-ferias.
    python render.py stills videos/vender-10-dias-ferias/capa.py out/capas_vf 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "VENDER 10 DIAS", 540, 360, 100, MARKER, NAVY)
    text(c, "DE FÉRIAS?", 540, 480, 110, MARKER, RED)
    base = 1010
    for x, col, n in ((310, NAVY, "descansa 30"), (770, ORANGE, "vende 10")):
        rrect(c, x - 130, base - 300, 260, 300, 12); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        text(c, "R$ 4.000", x, base - 350, 66, MARKER, col)
        text(c, n, x, base + 50, 50, MARKER, col)
    line(c, 130, base, 950, base, 6, INK)
    text(c, "=", 540, base - 150, 150, MARKER, RED)
    c.save(); c.translate(540, 1170); hl(c, "CAI O MESMO VALOR", 0, 0, 76, PINKISH, RED); c.restore()
    other(c, 10, 540, 1420, 0.4, [(0, "shrug")], [(0, "surprised")], shirt=ORANGE, fid=3, hair="tuft", look=0.4)
    c.save(); c.translate(540, 1520); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
