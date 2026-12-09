"""Capa do TikTok bola-de-neve-500.
    python render.py stills videos/bola-de-neve-500/capa.py out/capas_bn 10"""
from engine import *  # noqa
import importlib.util, os
_spec = importlib.util.spec_from_file_location("cenas_bn", os.path.join(os.path.dirname(__file__), "scenes.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "R$ 500 POR MÊS", 540, 350, 100, MARKER, NAVY)
    text(c, "ATÉ RECEBER", 540, 470, 90, MARKER, NAVY)
    c.save(); c.translate(540, 610); hl(c, "1 SALÁRIO MÍNIMO", 0, 0, 80, LYELLOW); c.restore()
    text(c, "sem trabalhar?", 540, 750, 74, MARKER, GREEN)
    _m.bola(c, 760, 1330, 170)
    other(c, 10, 300, 1330, 0.6, [(0, "think")], [(0, "think")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
