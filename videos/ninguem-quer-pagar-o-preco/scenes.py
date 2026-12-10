"""Ninguém quer pagar o preço. Só TikTok: vertical 1080x1920, ~67,2 s, ESTILO CADERNO (fundo claro).
Roteiro do Matheus, inspirado no tom do @sobra.br ("Seja obcecado...", 658 mil views): fundo noturno, traço branco,
frases fortes grandes. Contas em contas.py (R$ 1.500/mês -> 100 mil em ~4 anos e 5 meses; R$ 50/h x 2 h x 22 dias = R$ 2.200)."""
from engine import *  # noqa
import engine

VERTICAL = True

CX = 520
FY = 1280
NIGHT = (0.07, 0.08, 0.10)
WHITE = NAVY
SOFT = DGRAY
LAMP = GOLD

SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def fundo(c, t):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def W(s, size=60, col=WHITE, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col)


def WL(s, size=50, col=WHITE, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=reais):
    v = v0 if t < t0 else v0 + (v1 - v0) * ease_io(prog(t, t0, d))
    text(c, fmt(v), x, y, size, MARKER, col)


def voce(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.4)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def mesa(c, t, x=760):
    """Mesa com luminária acesa: a cena de quem trabalha à noite."""
    c.save(); c.translate(x, FY)
    c.save(); c.push_group()
    c.move_to(-60, -330); c.line_to(-200, -165); c.line_to(80, -165); c.close_path(); rgb(c, (1.0, 0.85, 0.35)); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(0.25 + 0.05 * math.sin(t * 3)); c.restore()
    line(c, -200, -165, 120, -165, 8, INK)
    line(c, -180, -165, -180, 0, 6, INK); line(c, 100, -165, 100, 0, 6, INK)
    line(c, -60, -165, -60, -330, 5, INK); line(c, -60, -330, -20, -350, 5, INK)
    rrect(c, -40, -370, 60, 30, 8); fs(c, GOLD, 4)
    rrect(c, -150, -235, 110, 70, 6); fs(c, LBLUE, 4)
    c.restore()


# ======================================================================= CENAS
def s01(c, t):  # 0 - 6.3  gancho (tempo NOVO, narração v2)
    fundo(c, t)
    mesa(c, t)
    contador(c, t, 0.0, 2.2, 0, 1500, CX, 300, 120, GREEN, fmt=lambda v: reais(v) + "/mês")
    show(c, t, 2.6, CX, 430, W("= OS PRIMEIROS R$ 100 MIL", 66, WHITE), anim="stamp")
    show(c, t, 4.44, CX, 580, lambda c: hl(c, "já sei o que você vai responder", 0, 0, 50, LYELLOW), anim="stamp")
    voce(c, t, 300, 0.48, [(0, "stand"), (4.44, "arms_up")], [(0, "neutral"), (4.44, "worried")], look=0.3)


def s02(c, t):  # 8.9 - 14.3  a desculpa
    fundo(c, t)
    mesa(c, t)
    show(c, t, 9.04, CX, 330, W("\"COMO EU GUARDO R$ 1.500", 58, WHITE), anim="stamp")
    show(c, t, 10.74, CX, 420, W("GANHANDO UM SALÁRIO MÍNIMO?\"", 52, WHITE), anim="stamp")
    show(c, t, 11.17, CX, 560, W("salário mínimo: R$ 1.621", 52, SOFT, HAND), anim="up")
    show(c, t, 12.19, CX, 680, W("você tem razão.", 64, WHITE, HAND), anim="up")
    show(c, t, 13.22, CX, 800, W("NÃO CABE.", 110, RED), anim="stamp")
    voce(c, t, 300, 0.48, [(0, "shrug")], [(0, "sad")], look=0.3)


def s03(c, t):  # 14.3 - 22.8  a pergunta de volta
    fundo(c, t)
    mesa(c, t)
    show(c, t, 14.41, CX, 280, W("deixa eu te devolver a pergunta", 48, SOFT, HAND), anim="up")
    show(c, t, 15.9, CX, 400, W("O QUE VOCÊ TÁ FAZENDO", 66, WHITE), anim="stamp")
    show(c, t, 17.23, CX, 490, W("PRA MUDAR ISSO?", 80, LAMP), anim="stamp")
    show(c, t, 18.36, CX, 660, W("todo mundo reclama do salário", 50, WHITE, HAND), anim="up")
    show(c, t, 20.58, CX, 780, lambda c: hl(c, "pouca gente quer pagar o preço", 0, 0, 54, LYELLOW), anim="stamp")
    voce(c, t, 300, 0.48, [(0, "think")], [(0, "think")], look=0.3)


def s04(c, t):  # 22.8 - 30.9  investir em você
    fundo(c, t)
    mesa(c, t)
    show(c, t, 22.93, CX, 280, W("investir não é só", 54, SOFT, HAND), anim="up")
    show(c, t, 24.03, CX, 370, W("guardar dinheiro e comprar ação", 50, SOFT, HAND), anim="up")
    show(c, t, 25.95, CX, 500, W("O 1º INVESTIMENTO", 76, WHITE), anim="stamp")
    show(c, t, 27.36, CX, 610, W("É EM VOCÊ", 100, LAMP), anim="stamp")
    show(c, t, 28.58, CX, 760, lambda c: hl(c, "uma habilidade que alguém pague pra ter", 0, 0, 40, LYELLOW), anim="stamp")
    voce(c, t, 300, 0.48, [(0, "stand"), (27.4, "finger_up")], [(0, "neutral"), (27.4, "confident")], look=0.3)


HAB = [(31.31, "cortar cabelo"), (32.34, "editar vídeo"), (33.45, "fazer unha"), (34.38, "consertar celular"), (35.58, "vender pela internet")]


def s05(c, t):  # 30.9 - 39.5  exemplos
    fundo(c, t)
    show(c, t, 30.93, CX, 260, W("PODE SER", 72, WHITE), anim="stamp")
    for i, (t0, s) in enumerate(HAB):
        y = 380 + i * 90
        show(c, t, t0, 180, y, sc(check_icon, 34), anim="pop")
        show(c, t, t0 + 0.1, 240, y, WL(s, 56, WHITE), anim="left", d=0.3)
    show(c, t, 37.03, CX, 880, lambda c: hl(c, "curso de graça no YouTube", 0, 0, 52, LGREEN, GREEN), anim="stamp")
    voce(c, t, 860, 0.4, [(0, "present_l")], [(0, "happy")])


def s06(c, t):  # 39.5 - 52.9  a conta
    fundo(c, t)
    show(c, t, 39.61, CX, 250, lambda c: ribbon(c, "AGORA OLHA A CONTA", GOLD, 56), anim="stamp")
    show(c, t, 42.25, 150, 400, WL("R$ 50 por hora", 64, WHITE), anim="left", d=0.3)
    show(c, t, 44.3, 150, 490, WL("x 2 horas por dia", 64, WHITE), anim="left", d=0.3)
    show(c, t, 45.16, 150, 580, WL("x 22 dias úteis", 64, WHITE), anim="left", d=0.3)
    line(c, 150, 640, 900, 640, 4, SOFT) if t > 45.9 else None
    if t > 45.9:
        contador(c, t, 46.05, 1.3, 0, 2200, CX, 730, 110, GREEN, fmt=lambda v: reais(v) + "/mês")
    show(c, t, 48.44, CX, 860, W("PRONTO.", 76, WHITE), anim="stamp")
    show(c, t, 49.2, CX, 960, lambda c: hl(c, "os R$ 1.500 agora cabem", 0, 0, 56, LGREEN, GREEN), anim="stamp")
    show(c, t, 51.93, CX, 1060, W("e ainda sobram R$ 700", 52, LAMP, HAND), anim="up")
    voce(c, t, 880, 0.36, [(0, "think_l"), (46.0, "arms_up")], [(0, "think"), (46.0, "grin")])


def s07(c, t):  # 52.9 - 63.8  o tapa final
    fundo(c, t)
    mesa(c, t)
    show(c, t, 53.08, CX, 280, W("ninguém vai bater na sua porta", 52, WHITE, HAND), anim="up")
    show(c, t, 54.27, CX, 360, W("oferecendo aumento", 52, WHITE, HAND), anim="up")
    show(c, t, 55.42, CX, 480, W("OU VOCÊ VAI ATRÁS", 74, LAMP), anim="stamp")
    show(c, t, 56.58, CX, 580, W("ou continua reclamando", 52, SOFT, HAND), anim="up")
    show(c, t, 58.37, CX, 650, W("do mesmo salário daqui a 5 anos", 46, SOFT, HAND), anim="up")
    show(c, t, 60.27, CX, 800, W("A RIQUEZA NÃO COMEÇA NO BANCO", 48, WHITE), anim="stamp")
    show(c, t, 62.4, CX, 910, lambda c: hl(c, "COMEÇA NA CABEÇA", 0, 0, 76, LYELLOW), anim="stamp")
    voce(c, t, 300, 0.45, [(0, "stand"), (55.4, "finger_up"), (62.4, "think")], [(0, "neutral"), (55.4, "confident")], look=0.3)


def s08(c, t):  # 63.8 - fim
    fundo(c, t)
    mesa(c, t)
    show(c, t, 63.9, CX, 330, W("QUAL HABILIDADE", 84, WHITE), anim="stamp")
    show(c, t, 64.71, CX, 440, W("VOCÊ COMEÇARIA", 76, WHITE), anim="stamp")
    show(c, t, 65.47, CX, 550, W("A APRENDER HOJE?", 76, LAMP), anim="stamp")
    show(c, t, 66.33, CX, 710, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    voce(c, t, 300, 0.48, [(0, "thumb")], [(0, "grin")], look=0.3)


import numpy as _np
# cenas s02+ escritas no tempo da narração v1; a v2 só mudou o gancho. Mapeia v2 -> v1 por âncoras de palavras.
_NEW = [6.2, 6.443, 7.125, 8.448, 9.977, 12.025, 13.305, 14.457, 16.292, 18.041, 19.151, 20.834, 22.413, 24.546, 26.424, 28.249, 30.511, 32.985, 34.607, 36.057, 38.13, 39.325, 41.202, 42.44, 43.933, 45.255, 47.303, 48.626, 51.169, 52.108, 53.815, 55.734, 57.1, 58.977, 61.363, 63.069, 64.477, 144.477]
_OLD = [8.8, 9.036, 9.889, 11.169, 12.662, 14.796, 15.905, 17.228, 19.0, 20.962, 22.072, 23.864, 25.314, 27.618, 29.563, 31.142, 33.446, 35.878, 37.542, 38.822, 40.888, 41.998, 43.747, 44.984, 46.52, 47.8, 49.75, 51.243, 53.377, 54.273, 55.937, 57.942, 59.393, 61.592, 63.896, 65.474, 66.669, 146.669]


def _w(fn):
    return lambda c, t: fn(c, float(_np.interp(t, _NEW, _OLD)))


def _n(t_old):
    return float(_np.interp(t_old, _OLD, _NEW))


SFX = [(4.44, "tum")] + [(_n(x), k) for x, k in ((13.22, "tum"), (46.05, "soft_ding"), (62.4, "tum"))]

SCENES = [(0.0, 6.3, s01)] + [(_n(a), (_n(b) if b < 900 else 999.0), _w(f)) for a, b, f in (
    (8.9, 14.3, s02), (14.3, 22.8, s03), (22.8, 30.9, s04), (30.9, 39.5, s05), (39.5, 52.9, s06),
    (52.9, 63.8, s07), (63.8, 999.0, s08))]
