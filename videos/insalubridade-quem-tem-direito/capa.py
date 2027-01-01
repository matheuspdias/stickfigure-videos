"""Capa do TikTok insalubridade-quem-tem-direito."""
from engine import *  # noqa

VERTICAL = True


# ---------- ícones das profissões (centrados em 0,0, ~ +-75 px) ----------
def i_lixo(c):
    poly(c, [(-55, -30), (-20, -48), (20, -48), (55, -30), (70, 55), (35, 75), (-35, 75), (-70, 55)]); fs(c, DGRAY, 6)
    poly(c, [(-22, -48), (-34, -76), (34, -76), (22, -48)]); fs(c, DGRAY, 6)
    line(c, -24, -48, 24, -48, 9, GOLD); line(c, -28, -15, -36, 45, 5, LGRAY)


def i_cruz(c):
    rrect(c, -72, -72, 144, 144, 26); fs(c, WHITE, 6)
    poly(c, [(-18, -50), (18, -50), (18, -18), (50, -18), (50, 18), (18, 18), (18, 50), (-18, 50), (-18, 18), (-50, 18), (-50, -18), (-18, -18)]); fs(c, RED, 4)


def i_frio(c):
    import math
    circle(c, 0, 0, 76, LBLUE, 6)
    for i in range(6):
        a = math.pi / 3 * i; x, y = math.cos(a), math.sin(a)
        line(c, 0, 0, 56 * x, 56 * y, 8, NAVY)
        for s in (-1, 1):
            b = a + s * 0.75
            line(c, 34 * x, 34 * y, 34 * x + 20 * math.cos(b), 34 * y + 20 * math.sin(b), 6, NAVY)


def i_som(c):
    poly(c, [(-70, -22), (-40, -22), (-5, -58), (-5, 58), (-40, 22), (-70, 22)]); fs(c, ORANGE, 6)
    for k, r in enumerate((26, 48, 70)):
        c.new_sub_path(); c.arc(5, 0, r, -0.75, 0.75); rgb(c, INK); c.set_line_width(8); c.stroke()


def i_vaso(c):
    rrect(c, -58, -74, 50, 80, 8); fs(c, WHITE, 6)
    poly(c, [(-60, 2), (68, 2), (48, 48), (6, 56), (14, 76), (-48, 76), (-42, 46)]); fs(c, WHITE, 6)
    rrect(c, -66, -8, 138, 16, 8); fs(c, LBLUE, 5)


def i_esgoto(c):
    circle(c, 0, 0, 74, LGRAY, 7); circle(c, 0, 0, 56, DGRAY, 5)
    for x in (-30, -10, 10, 30):
        line(c, x, -34, x, 34, 8, LGRAY)


def i_pistola(c):
    rrect(c, -50, -34, 84, 36, 8); fs(c, LGRAY, 6)
    poly(c, [(-44, 0), (-14, 0), (-22, 66), (-54, 66)]); fs(c, DGRAY, 6)
    rrect(c, -20, -78, 42, 44, 8); fs(c, RED, 6)
    for dx, dy in ((54, -16), (68, -36), (70, 4), (82, -16), (60, -50), (60, 20)):
        circle(c, dx, dy, 7, RED, 0)


def i_lab(c):
    poly(c, [(-18, -72), (18, -72), (18, -18), (62, 68), (-62, 68), (-18, -18)]); fs(c, WHITE, 6)
    poly(c, [(-36, 18), (36, 18), (60, 65), (-60, 65)]); fs(c, GREEN, 4)
    line(c, -28, -74, 28, -74, 9, INK); circle(c, -8, 42, 8, WHITE, 0); circle(c, 18, 32, 6, WHITE, 0)


def i_calor(c):
    import math
    circle(c, 0, 0, 38, YELLOW, 6)
    for i in range(8):
        a = math.pi / 4 * i
        line(c, 52 * math.cos(a), 52 * math.sin(a), 76 * math.cos(a), 76 * math.sin(a), 9, ORANGE)


def capa(c, t):
    rgb(c, NAVY); c.paint()
    rrect(c, 40, 230, 1000, 1460, 40); fs(c, PAPER, 0)
    text(c, "INSALUBRIDADE", 540, 355, 108, MARKER, RED)
    text(c, "QUEM TEM DIREITO?", 540, 480, 84, MARKER, NAVY)
    for i, (ic, n) in enumerate(((i_lixo, "lixo"), (i_cruz, "hospital"), (i_vaso, "limpeza"), (i_frio, "frio"), (i_som, "barulho"), (i_pistola, "pintura"))):
        x, y = 230 + (i % 3) * 310, 670 + (i // 3) * 250
        c.save(); c.translate(x, y); ic(c); c.restore()
        text(c, n, x, y + 112, 44, MARKER, INK)
    text(c, "pode ser até", 540, 1130, 56, MARKER, INK)
    c.save(); c.translate(540, 1245); hl(c, "+ R$ 697 POR MÊS", 0, 0, 90, LGREEN, GREEN); c.restore()
    other(c, 10, 540, 1478, 0.34, [(0, "think")], [(0, "surprised")], shirt=ORANGE, fid=2)
    c.save(); c.translate(540, 1572); hl(c, "FAZ A CONTA", 0, 0, 70, LYELLOW); c.restore()


SCENES = [(0, 999, capa)]
