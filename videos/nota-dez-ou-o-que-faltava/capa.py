"""Capa do TikTok nota-dez-ou-o-que-faltava.
    python render.py stills videos/nota-dez-ou-o-que-faltava/capa.py out/capas_nd 10"""
from engine import *  # noqa
import importlib.util, os
_spec = importlib.util.spec_from_file_location("cenas_nd", os.path.join(os.path.dirname(__file__), "scenes.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "O NOTA DEZ", 540, 350, 110, MARKER, GREEN)
    text(c, "ou", 540, 450, 60, MARKER, DGRAY)
    text(c, "O QUE FALTAVA?", 540, 560, 100, MARKER, ORANGE)
    c.save(); c.translate(540, 710); hl(c, "QUEM FICA MAIS RICO?", 0, 0, 72, LYELLOW); c.restore()
    c.save(); c.translate(560, 1180); c.scale(0.8, 0.8); _m.prova(c, "10", GREEN); c.restore()
    other(c, 10, 300, 1330, 0.6, [(0, "arms_up")], [(0, "grin")], shirt=ORANGE, fid=2, look=0.3)
    other(c, 10, 780, 1330, 0.6, [(0, "shrug")], [(0, "worried")], shirt=GREEN, fid=3, hair="tuft", look=-0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
