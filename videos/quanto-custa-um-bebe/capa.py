"""Capa do TikTok quanto-custa-um-bebe.
    python render.py stills videos/quanto-custa-um-bebe/capa.py out/capas_bb 10"""
from engine import *  # noqa
import importlib.util, os
_spec = importlib.util.spec_from_file_location("cenas_bb", os.path.join(os.path.dirname(__file__), "scenes.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)

VERTICAL = True
PINKD = (0.85, 0.30, 0.52)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "QUANTO CUSTA", 540, 350, 104, MARKER, NAVY)
    text(c, "UM BEBÊ", 540, 470, 120, MARKER, PINKD)
    c.save(); c.translate(540, 610); hl(c, "POR MÊS?", 0, 0, 90, LYELLOW); c.restore()
    text(c, "a conta de verdade", 540, 750, 62, HAND, DGRAY)
    c.save(); c.translate(540, 1170); c.scale(1.6, 1.6); _m.bebe(c); c.restore()
    other(c, 10, 240, 1330, 0.55, [(0, "think")], [(0, "think")], shirt=PINK, fid=4, hair="long", look=0.4)
    other(c, 10, 840, 1330, 0.55, [(0, "head")], [(0, "shocked")], shirt=GREEN, fid=3, hair="tuft", look=-0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
