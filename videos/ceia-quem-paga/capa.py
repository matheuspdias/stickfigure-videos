"""Capa do TikTok ceia-quem-paga."""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "A CEIA É NA", 540, 350, 104, MARKER, NAVY)
    text(c, "SUA CASA?", 540, 475, 128, MARKER, RED)
    base = 1060
    line(c, 130, base, 950, base, 7, INK)
    rrect(c, 180, base - 370, 260, 370, 12); rgb(c, RED); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    text(c, "R$ 664", 310, base - 425, 92, MARKER, RED)
    text(c, "R$ 0", 770, base - 60, 92, MARKER, GREEN)
    c.save(); c.translate(770, 780); roast(c); c.restore()
    text(c, "VOCÊ", 310, base + 55, 62, MARKER, RED); text(c, "OS OUTROS 7", 770, base + 55, 62, MARKER, GREEN)
    c.save(); c.translate(540, 1235); hl(c, "QUEM PAGA O NATAL?", 0, 0, 72, PINKISH, RED); c.restore()
    other(c, 10, 540, 1470, 0.33, [(0, "shrug")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1560); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
