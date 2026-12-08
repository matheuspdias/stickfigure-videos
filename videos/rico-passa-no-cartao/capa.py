"""Capa do TikTok rico-passa-no-cartao.
    python render.py stills videos/rico-passa-no-cartao/capa.py out/capas_rc 10"""
from engine import *  # noqa
import importlib.util, os
_spec = importlib.util.spec_from_file_location("cenas_rc", os.path.join(os.path.dirname(__file__), "scenes.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "POR QUE O RICO", 540, 340, 96, MARKER, NAVY)
    text(c, "PASSA TUDO", 540, 450, 96, MARKER, NAVY)
    c.save(); c.translate(540, 590); hl(c, "NO CARTÃO?", 0, 0, 100, LYELLOW); c.restore()
    text(c, "+R$ 1.080/ano", 540, 740, 84, MARKER, GREEN)
    c.save(); c.translate(720, 1060); c.rotate(-0.15); c.scale(1.6, 1.6); _m.cartao(c); c.restore()
    other(c, 10, 300, 1330, 0.6, [(0, "thumb")], [(0, "grin")], shirt=GREEN, fid=3, hair="tuft", look=0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
