"""Capa do TikTok cdi-ou-dividendos.
    python render.py stills videos/cdi-ou-dividendos/capa.py out/capas_cd 10"""
from engine import *  # noqa
import importlib.util, os
_spec = importlib.util.spec_from_file_location("cenas_cd", os.path.join(os.path.dirname(__file__), "scenes.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "R$ 10 MIL", 540, 350, 120, MARKER, GREEN)
    text(c, "CDI", 220, 500, 110, MARKER, NAVY)
    text(c, "ou", 390, 500, 56, MARKER, DGRAY)
    text(c, "DIVIDENDOS?", 700, 500, 70, MARKER, GOLD)
    c.save(); c.translate(540, 650); hl(c, "QUAL TE DÁ MAIS?", 0, 0, 80, LYELLOW); c.restore()
    c.save(); c.translate(800, 1330); c.scale(1.2, 1.2); _m.predio(c); c.restore()
    other(c, 10, 280, 1330, 0.6, [(0, "think")], [(0, "think")], shirt=NAVY, fid=2, look=0.3)
    other(c, 10, 560, 1330, 0.6, [(0, "thumb")], [(0, "grin")], shirt=GOLD, fid=3, hair="tuft", look=-0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
