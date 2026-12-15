"""Capa do TikTok sair-do-ciclo-3-passos.
    python render.py stills videos/sair-do-ciclo-3-passos/capa.py out/capas_sc 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "MAIS UM ANO", 540, 340, 100, MARKER, NAVY)
    text(c, "SEM NADA GUARDADO?", 540, 450, 74, MARKER, RED)
    c.save(); c.translate(540, 590); hl(c, "3 PASSOS PRA SAIR DO CICLO", 0, 0, 58, LYELLOW); c.restore()
    for i, s in enumerate(("10% automático", "pagar o que tem dono", "cortar 1 gasto")):
        y = 730 + i * 90
        text(c, "%d." % (i + 1), 200, y, 60, MARKER, GOLD)
        text(c, s, 250, y, 50, MARKER, INK, align="l")
    text(c, "salva pro dia que o salário cair", 540, 1050, 46, HAND, DGRAY)
    c.save(); c.translate(760, 1290); piggy(c, GOLD); c.restore()
    other(c, 10, 320, 1330, 0.5, [(0, "thumb")], [(0, "happy")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
