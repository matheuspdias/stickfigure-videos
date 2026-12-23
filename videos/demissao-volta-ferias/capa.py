"""Capa do TikTok demissao-volta-ferias.
    python render.py stills videos/demissao-volta-ferias/capa.py out/capas_dv 10"""
from engine import *  # noqa

VERTICAL = True
PINKISH = (1, 0.8, 0.76)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "PEDIR DEMISSÃO NA", 540, 355, 80, MARKER, NAVY)
    text(c, "VOLTA DAS FÉRIAS?", 540, 460, 80, MARKER, RED)
    base = 1010
    rrect(c, 640, base - 400, 260, 400, 12); rgb(c, NAVY); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    text(c, "R$ 4.567", 770, base - 445, 62, MARKER, GREEN)
    text(c, "R$ 0", 310, base - 70, 130, MARKER, RED)
    line(c, 130, base, 950, base, 6, INK)
    text(c, "sai no dia", 310, base + 55, 50, MARKER, RED)
    text(c, "cumpre 30 dias", 770, base + 55, 46, MARKER, NAVY)
    c.save(); c.translate(540, 1180); hl(c, "RESCISÃO ZERADA", 0, 0, 80, PINKISH, RED); c.restore()
    other(c, 10, 540, 1425, 0.4, [(0, "head")], [(0, "shocked")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1525); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
