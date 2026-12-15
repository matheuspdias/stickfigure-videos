"""Capa do TikTok desafio-52-semanas.
    python render.py stills videos/desafio-52-semanas/capa.py out/capas_d52 10"""
from engine import *  # noqa

VERTICAL = True


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "DESAFIO DAS", 540, 350, 92, MARKER, NAVY)
    text(c, "52 SEMANAS", 540, 460, 110, MARKER, RED)
    gx, gy, cw, ch = 130, 540, 62, 64
    for i in range(52):
        x, y = gx + (i % 13) * (cw + 3), gy + (i // 13) * (ch + 3)
        rrect(c, x + 2, y + 2, cw - 4, ch - 4, 8)
        rgb(c, (0.62, 0.86, 0.62) if i < 30 else (1, 1, 1)); c.fill_preserve()
        rgb(c, INK if i < 30 else LGRAY); c.set_line_width(3); c.stroke()
        v = 5 * (i + 1)
        text(c, str(v), x + cw / 2, y + ch / 2 + 9, 26 if v >= 100 else 30, MARKER, INK if i < 30 else DGRAY)
    c.save(); c.translate(540, 920); hl(c, "R$ 7.000 EM 2027", 0, 0, 74, LYELLOW); c.restore()
    text(c, "mesmo ganhando pouco", 540, 1040, 54, HAND, DGRAY)
    c.save(); c.translate(760, 1270); piggy(c, GOLD); c.restore()
    other(c, 10, 320, 1330, 0.5, [(0, "thumb")], [(0, "happy")], shirt=ORANGE, fid=2, look=0.4)
    c.save(); c.translate(540, 1480); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
