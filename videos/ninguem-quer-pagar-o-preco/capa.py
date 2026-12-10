"""Capa do TikTok ninguem-quer-pagar-o-preco (estilo escuro).
    python render.py stills videos/ninguem-quer-pagar-o-preco/capa.py out/capas_np 10"""
from engine import *  # noqa
import importlib.util, os
_spec = importlib.util.spec_from_file_location("cenas_np", os.path.join(os.path.dirname(__file__), "scenes.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)

VERTICAL = True


def capa(c, t):
    _m.fundo(c, t)
    _m.mesa(c, t)
    text(c, "\"NÃO DÁ PRA GUARDAR", 540, 330, 76, MARKER, _m.WHITE)
    text(c, "GANHANDO UM MÍNIMO\"", 540, 430, 76, MARKER, _m.WHITE)
    text(c, "então faz isso:", 540, 560, 64, HAND, _m.SOFT)
    c.save(); c.translate(540, 690); hl(c, "+R$ 2.200/MÊS", 0, 0, 100, LYELLOW); c.restore()
    text(c, "NINGUÉM QUER PAGAR O PREÇO", 540, 830, 52, MARKER, _m.LAMP)
    _m.voce(c, 10, 300, 0.6, [(0, "finger_up")], [(0, "confident")], look=0.3)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
