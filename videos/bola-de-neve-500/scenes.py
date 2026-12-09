"""Bola de neve: R$ 500/mês até um salário mínimo de rendimento. Só TikTok: vertical 1080x1920, ~67,3 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@eusoarezx, "A bola de neve dos investimentos", 238 mil views com 1.975 seguidores).
Contas em contas.py (cota R$ 10, ~1% ao mês, tudo reinvestido, sem citar fundo)."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)
SNOW = (0.93, 0.96, 1.0)

SFX = [(5.42, "tum"), (29.55, "tum"), (43.28, "soft_ding"), (47.0, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=reais):
    v = v0 if t < t0 else v0 + (v1 - v0) * ease_io(prog(t, t0, d))
    text(c, fmt(v), x, y, size, MARKER, col)


def bola(c, x, y, r):
    """Bola de neve apoiada no chão em (x, y)."""
    c.arc(x, y - r, r, 0, 6.2832); fs(c, SNOW, 0)
    c.arc(x, y - r, r, 0, 6.2832); c.set_line_width(5); rgb(c, INK); c.stroke()
    c.arc(x - r * 0.35, y - r * 1.35, r * 0.18, 0, 6.2832); fs(c, (1, 1, 1), 0)


def voce(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 6.5  gancho
    floor(c)
    show(c, t, -1.0, CX, 250, M("R$ 500 POR MÊS", 80, NAVY), anim="stamp")
    show(c, t, 2.13, CX, 360, T("em quanto tempo você recebe", 50, DGRAY), anim="up")
    show(c, t, 3.41, CX, 460, lambda c: hl(c, "1 SALÁRIO MÍNIMO", 0, 0, 70, LYELLOW), anim="stamp")
    show(c, t, 4.27, CX, 560, MM("sem trabalhar?", 66, GREEN), anim="stamp")
    show(c, t, 5.42, CX, 670, lambda c: hl(c, "faz a conta comigo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    bola(c, 300, FY, 40 + 90 * ease_io(prog(t, 0, 6.0)))
    voce(c, t, 800, 0.5, [(0, "think_l")], [(0, "think")])


MESES = [(12.8, 15.06, "1º mês", "50 cotas", 16.98, "R$ 5"), (18.32, 21.91, "2º mês", "100 cotas", 22.93, "R$ 10"),
         (24.34, 25.19, "3º mês", "152 cotas", 27.03, "R$ 15")]


def s02(c, t):  # 6.5 - 29.4  os primeiros meses
    floor(c)
    show(c, t, 6.66, CX, 250, lambda c: ribbon(c, "FUNDO IMOBILIÁRIO", NAVY, 56), anim="stamp")
    show(c, t, 8.15, 150, 380, L("cota: R$ 10", 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 9.77, 150, 450, L("paga ~R$ 0,10/cota por mês", 46, DGRAY), anim="up")
    for i, (t0, t1, m, cts, t2, r) in enumerate(MESES):
        y = 600 + i * 110
        show(c, t, t0, 150, y, L(m, 50, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, t1, 400, y, L(cts, 50, INK, MARKER), anim="left", d=0.3)
        show(c, t, t2, 900, y, lambda c, r=r: text(c, r, 0, 0, 56, MARKER, GREEN, align="r"), anim="stamp")
    show(c, t, 20.59, 400, 755, L("(reinvestindo)", 34, DGRAY), anim="up")
    show(c, t, 28.35, CX, 1000, lambda c: hl(c, "parece pouco...", 0, 0, 54, LYELLOW), anim="stamp")
    bola(c, 900, FY, 40 + 25 * prog(t, 12.8, 15))


MARCOS = [(31.23, "1 ano e 7 meses", "internet", 100), (35.84, "2 anos e 10 meses", "conta de luz", 200),
          (38.74, "8 anos", "o mercado", 800)]


def s03(c, t):  # 29.4 - 49.0  a bola de neve
    floor(c)
    show(c, t, 29.55, CX, 250, lambda c: ribbon(c, "A BOLA DE NEVE", NAVY, 60), anim="stamp")
    for i, (t0, quando, oque, v) in enumerate(MARCOS):
        y = 390 + i * 120
        show(c, t, t0 + 1.4, 110, y, L(oque, 52, INK, MARKER), anim="left", d=0.3)
        show(c, t, t0, 110, y + 50, L(quando, 38, DGRAY), anim="up")
        show(c, t, t0 + 1.8, 910, y, lambda c, v=v: text(c, reais(v) + "/mês", 0, 0, 52, MARKER, GREEN, align="r"), anim="stamp")
    show(c, t, 43.28, CX, 760, T("12 anos:", 56, NAVY), anim="up")
    if t > 44.4:
        contador(c, t, 44.5, 1.5, 0, 1621, CX, 880, 120, GREEN, fmt=lambda v: reais(v) + "/mês")
    show(c, t, 47.0, CX, 1000, lambda c: hl(c, "1 salário mínimo", 0, 0, 58, LYELLOW), anim="stamp")
    bola(c, 880, FY, 40 + 70 * ease_io(prog(t, 30, 18)))
    voce(c, t, 300, 0.42, [(0, "stand"), (47.0, "arms_up")], [(0, "neutral"), (47.0, "grin")], look=0.4)


def s04(c, t):  # 49.0 - 63.0  do bolso + o detalhe
    floor(c)
    show(c, t, 49.05, 150, 330, L("do seu bolso:", 54, DGRAY), anim="left", d=0.3)
    show(c, t, 50.11, 700, 330, lambda c: text(c, "R$ 73 mil", 0, 0, 64, MARKER, NAVY), anim="stamp")
    show(c, t, 51.43, 150, 440, L("o resto:", 54, DGRAY), anim="left", d=0.3)
    show(c, t, 52.42, 700, 440, lambda c: hl(c, "a bola de neve", 0, 0, 56, LGREEN, GREEN), anim="stamp")
    show(c, t, 53.98, CX, 600, M("SÓ UM DETALHE", 64, RED), anim="stamp")
    show(c, t, 55.13, CX, 700, T("o rendimento muda todo mês", 48, INK), anim="up")
    show(c, t, 57.0, CX, 770, T("e o preço da cota também", 48, INK), anim="up")
    show(c, t, 58.33, CX, 870, lambda c: hl(c, "não é garantido", 0, 0, 56, PINKISH, RED), anim="stamp")
    show(c, t, 60.89, CX, 990, lambda c: hl(c, "reinvestir + constância", 0, 0, 56, LYELLOW), anim="stamp")
    hero(c, t, 860, FY, 0.36, [(0, "present_l"), (53.98, "finger_up")], [(0, "happy"), (53.98, "confident")], look=-0.6)


def s05(c, t):  # 63.0 - fim
    floor(c)
    show(c, t, 63.17, CX, 300, M("QUAL CONTA", 92, NAVY), anim="stamp")
    show(c, t, 63.9, CX, 410, M("O RENDIMENTO PAGARIA", 66, NAVY), anim="stamp")
    show(c, t, 65.14, CX, 510, M("PRIMEIRO?", 88, GREEN), anim="stamp")
    show(c, t, 66.29, CX, 670, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    bola(c, 760, FY, 150)
    voce(c, t, 300, 0.5, [(0, "thumb")], [(0, "grin")], look=0.4)
    text(c, "VOCÊ", 300, FY + 60, 46, MARKER, ORANGE)


SCENES = [
    (0.0, 6.5, s01), (6.5, 29.4, s02), (29.4, 49.0, s03), (49.0, 63.0, s04), (63.0, 999.0, s05),
]
