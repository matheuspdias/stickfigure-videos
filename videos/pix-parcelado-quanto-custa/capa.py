"""Capa do TikTok pix-parcelado-quanto-custa, estilo caderno (modelo videos/checklist-das-mei-dia-20/capa.py).
A grade do perfil corta para 3:4: o essencial fica entre y 260 e 1660."""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "PIX PARCELADO", 540, 390, 96, MARKER, NAVY)
    c.save(); c.translate(540, 520); hl(c, "QUANTO CUSTA DE VERDADE", 0, 0, 62, (1, 0.8, 0.76), RED); c.restore()
    c.save(); c.translate(200, 760); phone(c); c.restore()
    c.save(); c.translate(200, 760); pix_tag(c, "PIX", GREEN, 40); c.restore()
    text(c, "R$ 1.000", 330, 720, 80, MARKER, NAVY, align="l")
    text(c, "em 12x", 330, 800, 56, HAND, DGRAY, align="l")
    text(c, "você devolve", 330, 1060, 56, HAND, DGRAY)
    text(c, "até R$ 1.600", 350, 1190, 80, MARKER, RED)
    hero(c, 10, 830, 1380, 0.85, [(0, "head")], [(0, "shocked")], look=-0.4)
    c.save(); c.translate(540, 1530); hl(c, "E O DESCONTO DO PIX?", 0, 0, 60, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
