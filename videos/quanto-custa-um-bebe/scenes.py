"""Quanto custa um bebê por mês? Só TikTok: vertical 1080x1920, ~67,6 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (@escaleno_, "Quanto um bebê gasta por mês?", 844 mil views,
16,4 mil compartilhamentos). Valores médios de referência em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKD = (0.85, 0.30, 0.52)
PINKISH = (1, 0.8, 0.76)
BABY = (0.62, 0.82, 0.95)

SFX = [(2.22, "tum"), (24.12, "tum"), (34.57, "soft_ding"), (59.42, "soft_ding")]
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


def mae(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=PINK, fid=4, hair="long", **kw)


def pai(c, t, x, s, poses, exprs, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def bebe(c):
    """Bebê enroladinho na manta, centrado em (0,0)."""
    rrect(c, -70, -30, 140, 90, 40); fs(c, BABY, 0)
    rrect(c, -70, -30, 140, 90, 40); c.set_line_width(5); rgb(c, INK); c.stroke()
    c.arc(0, -45, 40, 0, 6.2832); fs(c, (1, 0.88, 0.78), 0)
    c.arc(0, -45, 40, 0, 6.2832); c.set_line_width(5); rgb(c, INK); c.stroke()
    c.arc(-13, -48, 4, 0, 6.2832); rgb(c, INK); c.fill()
    c.arc(13, -48, 4, 0, 6.2832); rgb(c, INK); c.fill()
    c.arc(0, -35, 9, 0.3, 2.84); c.set_line_width(4); rgb(c, INK); c.stroke()


def fralda(c):
    c.move_to(-70, -40); c.line_to(70, -40); c.line_to(45, 40); c.line_to(-45, 40); c.close_path()
    fs(c, (1, 1, 1), 0)
    c.move_to(-70, -40); c.line_to(70, -40); c.line_to(45, 40); c.line_to(-45, 40); c.close_path()
    c.set_line_width(5); rgb(c, INK); c.stroke()
    rrect(c, -60, -40, 25, 18, 4); fs(c, BABY, 0); rrect(c, 35, -40, 25, 18, 4); fs(c, BABY, 0)


def mamadeira(c):
    rrect(c, -35, -40, 70, 110, 16); fs(c, (1, 1, 1), 0)
    rrect(c, -35, -40, 70, 110, 16); c.set_line_width(5); rgb(c, INK); c.stroke()
    rrect(c, -30, 10, 60, 55, 10); fs(c, (0.98, 0.95, 0.85), 0)
    rrect(c, -40, -60, 80, 22, 6); fs(c, BABY, 0)
    c.move_to(-14, -60); c.line_to(0, -95); c.line_to(14, -60); fs(c, (1, 0.85, 0.6), 0)


ITENS = [(4.39, 9.52, fralda, "fraldas", "8 por dia", 240), (12.07, 14.11, mamadeira, "leite em fórmula", "quando precisa", 400),
         (15.35, 19.19, None, "farmácia e higiene", "lenço, pomada, remédio", 150), (20.34, 22.99, None, "roupas", "perde tudo em 2 meses", 100)]


# ======================================================================= CENAS
def s01(c, t):  # 0 - 4.3  gancho
    floor(c)
    show(c, t, -1.0, CX, 250, M("QUANTO CUSTA UM BEBÊ", 62, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 340, M("POR MÊS?", 80, PINKD), anim="stamp")
    v = int(prog(t, 0, 4.0) * 40) % 4
    text(c, ["R$ 300?", "R$ 600?", "R$ 1.000?", "R$ 2.000?"][v], CX, 500, 100, MARKER, GOLD)
    show(c, t, 2.22, CX, 640, lambda c: hl(c, "chuta antes da conta", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, -1.0, CX, 1160, sc(bebe, s=1.1), anim="pop")
    mae(c, t, 280, 0.48, [(0, "think")], [(0, "think")], look=0.4)
    pai(c, t, 760, 0.48, [(0, "shrug")], [(0, "worried")], look=-0.4)


def s02(c, t):  # 4.3 - 24.0  os itens
    floor(c)
    show(c, t, 4.4, CX, 250, lambda c: ribbon(c, "TODO MÊS", PINKD, 60), anim="stamp")
    tot = 0
    for i, (t0, t1, ico, nomei, sub, v) in enumerate(ITENS):
        y = 410 + i * 150
        if ico:
            show(c, t, t0, 150, y + 10, sc(ico, s=0.55), anim="pop")
        show(c, t, t0 + 0.1, 230, y - 10, L(nomei, 50, INK, MARKER), anim="left", d=0.3)
        show(c, t, t0 + 0.6, 230, y + 45, L(sub, 36, DGRAY), anim="up")
        show(c, t, t1, 920, y, lambda c, v=v: text(c, "R$ " + str(v), 0, 0, 58, MARKER, RED, align="r"), anim="stamp")
        if t >= t1:
            tot += v * ease_io(prog(t, t1, 0.6))
    show(c, t, 7.04, 230, 520, L("~3 mil fraldas no 1º ano", 34, PINKD), anim="up") if t < 12.0 else None
    text(c, "no mês: " + reais(tot), CX, 1030, 66, MARKER, RED)


def s03(c, t):  # 24.0 - 40.9  o total
    floor(c)
    show(c, t, 24.12, CX, 280, M("SOMANDO", 60, DGRAY), anim="stamp")
    show(c, t, 24.89, CX, 400, MM("~R$ 890/mês", 110, RED), anim="stamp")
    show(c, t, 27.32, CX, 510, T("mais de R$ 10 mil no ano", 52, DGRAY), anim="up")
    show(c, t, 29.28, 150, 640, L("+ enxoval:", 52, DGRAY), anim="left", d=0.3)
    show(c, t, 30.9, 150, 710, L("berço, carrinho, bebê conforto", 42, INK), anim="up")
    show(c, t, 33.72, 900, 640, lambda c: text(c, "R$ 3.000", 0, 0, 58, MARKER, RED, align="r"), anim="stamp")
    show(c, t, 34.57, CX, 830, M("1º ANO:", 60, NAVY), anim="stamp")
    if t > 35.3:
        contador(c, t, 35.4, 1.2, 0, 13680, CX, 950, 110, RED, fmt=lambda v: "~" + reais(v))
    show(c, t, 37.61, CX, 1070, lambda c: hl(c, "creche particular? pode dobrar", 0, 0, 46, PINKISH, RED), anim="stamp")
    pai(c, t, 870, 0.34, [(0, "stand"), (24.9, "head")], [(0, "worried"), (24.9, "shocked")], look=-0.6)


def s04(c, t):  # 40.9 - 55.6  como aliviar
    floor(c)
    show(c, t, 40.98, CX, 250, lambda c: ribbon(c, "COMO ALIVIAR", GREEN, 60), anim="stamp")
    show(c, t, 42.48, 130, 410, sc(check_icon, 40), anim="pop")
    show(c, t, 42.6, 190, 410, L("amamentar: o leite sai da conta", 44, INK, MARKER), anim="left", d=0.3)
    show(c, t, 45.29, 190, 480, L("o mês cai pra ~R$ 490", 46, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 47.11, 130, 610, sc(check_icon, 40), anim="pop")
    show(c, t, 47.2, 190, 610, L("enxoval usado: metade do preço", 44, INK, MARKER), anim="left", d=0.3)
    show(c, t, 51.16, 130, 740, sc(check_icon, 40), anim="pop")
    show(c, t, 51.3, 190, 740, L("fralda no atacado, caixa grande", 44, INK, MARKER), anim="left", d=0.3)
    show(c, t, 41.0, 300, 1160, sc(bebe, s=0.9), anim="pop")
    mae(c, t, 700, 0.45, [(0, "present_l"), (45.3, "thumb")], [(0, "neutral"), (45.3, "happy")], look=-0.5)


def s05(c, t):  # 55.6 - 63.2  guardar na gravidez
    floor(c)
    show(c, t, 55.77, CX, 280, M("O MAIS IMPORTANTE", 64, NAVY), anim="stamp")
    show(c, t, 57.05, CX, 400, lambda c: hl(c, "guardar na gravidez", 0, 0, 66, LYELLOW), anim="stamp")
    show(c, t, 59.42, CX, 540, T("9 meses x R$ 890", 56, DGRAY), anim="up")
    if t > 60.9:
        contador(c, t, 61.0, 1.1, 0, 8010, CX, 680, 120, GREEN)
    show(c, t, 62.36, CX, 800, T("de folga quando ele chegar", 50, DGRAY), anim="up")
    show(c, t, 59.5, 760, 1170, sc(piggy, GOLD, s=0.7), anim="pop")
    mae(c, t, 280, 0.48, [(0, "stand"), (61.0, "arms_up")], [(0, "neutral"), (61.0, "grin")], look=0.4)


def s06(c, t):  # 63.2 - fim
    floor(c)
    show(c, t, 63.38, CX, 300, M("QUANTO VOCÊ", 90, NAVY), anim="stamp")
    show(c, t, 63.9, CX, 410, M("CHUTOU?", 100, PINKD), anim="stamp")
    show(c, t, 64.58, CX, 560, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 65.47, CX, 690, T("e marca quem vai ser mãe ou pai", 50, INK), anim="up")
    show(c, t, 63.4, CX, 1170, sc(bebe, s=0.9), anim="pop")
    mae(c, t, 270, 0.45, [(0, "wave")], [(0, "happy")], look=0.4)
    pai(c, t, 780, 0.45, [(0, "thumb")], [(0, "grin")], look=-0.4)


SCENES = [
    (0.0, 4.3, s01), (4.3, 24.0, s02), (24.0, 40.9, s03), (40.9, 55.6, s04),
    (55.6, 63.2, s05), (63.2, 999.0, s06),
]
