"""Capa do TikTok checklist-fatura-black-friday, estilo caderno (modelo videos/checklist-das-mei-dia-20/capa.py).
A grade do perfil corta para 3:4: o essencial fica entre y 260 e 1660."""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "FATURA DA BLACK FRIDAY", 540, 380, 64, MARKER, NAVY)
    c.save(); c.translate(540, 505); hl(c, "3 PASSOS", 0, 0, 80, (1, 0.8, 0.76), RED); c.restore()
    for i, s in enumerate(("soma o que sai por mês", "confere linha por linha", "paga a fatura inteira")):
        y = 650 + i * 100
        circle(c, 110, y - 16, 32, WHITE, 5)
        text(c, str(i + 1), 110, y - 2, 40, MARKER, NAVY)
        text(c, s, 165, y, 54, MARKER, INK, align="l")
    text(c, "parcelou tudo?", 330, 1060, 52, HAND, DGRAY)
    text(c, "R$ 400/mês", 350, 1190, 84, MARKER, RED)
    text(c, "até setembro", 330, 1280, 52, MARKER, NAVY)
    hero(c, 10, 830, 1380, 0.85, [(0, "head")], [(0, "shocked")], look=-0.4)
    c.save(); c.translate(540, 1530); hl(c, "SALVA PRA QUANDO CHEGAR", 0, 0, 56, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
