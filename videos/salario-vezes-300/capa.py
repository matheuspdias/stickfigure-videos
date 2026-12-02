"""Capa do TikTok salario-vezes-300.
    python render.py stills videos/salario-vezes-300/capa.py out/capas_sv 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "PEGA O SEU", 540, 340, 100, MARKER, NAVY)
    text(c, "SALÁRIO", 540, 450, 110, MARKER, NAVY)
    text(c, "× 300", 540, 620, 200, MARKER, GOLD)
    c.save(); c.translate(540, 790); hl(c, "e faz mais 4 contas", 0, 0, 60, LYELLOW); c.restore()
    for i, s in enumerate(("× 6", "× 0,2", "÷ 2", "÷ 220")):
        text(c, s, 200 + i * 230, 930, 70, MARKER, GREEN)
    hero(c, 10, 540, 1360, 0.5, [(0, "present")], [(0, "grin")])
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
