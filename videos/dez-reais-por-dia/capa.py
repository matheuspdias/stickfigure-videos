"""Capa do TikTok dez-reais-por-dia.
    python render.py stills videos/dez-reais-por-dia/capa.py out/capas_10d 10"""
from engine import *  # noqa

VERTICAL = True

_IM = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
SAL = [0.0]
_s = 0.0
for _m in range(1, 361):
    _s = _s * (1 + _IM) + 300
    if _m % 12 == 0:
        SAL.append(_s)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "R$ 10 POR DIA", 540, 380, 120, MARKER, RED)
    text(c, "vira quanto em 30 anos?", 540, 480, 60, HAND, INK)
    base, bh = 1020, 430
    for i in range(30):
        v = SAL[i + 1]; x = 130 + i * 27
        h = max(3, v / SAL[30] * bh); ha = max(3, 3600 * (i + 1) / SAL[30] * bh)
        rrect(c, x, base - h, 24, h, 4); rgb(c, GREEN); c.fill_preserve(); rgb(c, INK); c.set_line_width(2); c.stroke()
        rrect(c, x, base - ha, 24, ha, 3); rgb(c, GOLD); c.fill_preserve(); rgb(c, INK); c.set_line_width(2); c.stroke()
    line(c, 120, base, 950, base, 5, INK)
    c.save(); c.translate(430, 700); hl(c, "R$ ???", 0, 0, 90, LYELLOW); c.restore()
    text(c, "1 café por dia, rendendo", 540, 1090, 52, HAND, DGRAY)
    c.save(); c.translate(780, 1290); piggy(c, GOLD); c.restore()
    other(c, 10, 300, 1400, 0.45, [(0, "think")], [(0, "happy")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
