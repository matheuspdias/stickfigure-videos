"""Por que quem entende de dinheiro passa tudo no cartão? Só TikTok: vertical 1080x1920, ~73,7 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (Red, "O rico faz o banco trabalhar pra ele...", 873 mil views com 101 mil
seguidores, 31 mil salvamentos). Contas em contas.py (rotativo 428,3% a.a., BC mar/2026)."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
XL, XR = 280, 760
PINKISH = (1, 0.8, 0.76)

SFX = [(4.05, "tum"), (36.34, "soft_ding"), (47.59, "tum"), (58.45, "tum")]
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


def cartao(c, col=NAVY):
    rrect(c, -110, -70, 220, 140, 16); fs(c, col, 0)
    rrect(c, -110, -70, 220, 140, 16); c.set_line_width(5); rgb(c, INK); c.stroke()
    rrect(c, -80, -30, 46, 34, 6); fs(c, GOLD, 0)
    line(c, -80, 40, 60, 40, 6, (1, 1, 1))


def deb(c, t, s, poses, exprs, x=XL, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, look=0.3, **kw)


def cre(c, t, s, poses, exprs, x=XR, **kw):
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", look=-0.3, **kw)


def nomes(c):
    text(c, "DÉBITO", XL, FY + 60, 46, MARKER, ORANGE)
    text(c, "CRÉDITO", XR, FY + 60, 46, MARKER, GREEN)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 5.1  gancho
    floor(c)
    show(c, t, -1.0, CX, 250, M("POR QUE QUEM ENTENDE", 58, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 340, M("DE DINHEIRO", 66, NAVY), anim="stamp")
    show(c, t, 1.79, CX, 450, lambda c: hl(c, "PASSA TUDO NO CARTÃO?", 0, 0, 62, LYELLOW), anim="stamp")
    ang = 0.25 * math.sin(t * 2.2)
    c.save(); c.translate(CX, 720); c.rotate(ang); c.scale(1.3, 1.3); cartao(c); c.restore()
    show(c, t, 4.05, CX, 900, lambda c: hl(c, "faz a conta comigo", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    hero(c, t, 830, FY, 0.42, [(0, "think_l")], [(0, "think")], look=-0.5)


def s02(c, t):  # 5.1 - 18.7  as duas pessoas
    floor(c)
    show(c, t, 5.25, CX, 250, M("R$ 5.000/MÊS", 80, NAVY), anim="stamp")
    show(c, t, 8.19, XL, 400, MM("DÉBITO", 62, ORANGE), anim="stamp")
    show(c, t, 10.15, XL, 480, T("medo do cartão", 42, DGRAY), anim="up")
    show(c, t, 11.47, XR, 400, MM("CRÉDITO", 62, GREEN), anim="stamp")
    show(c, t, 13.56, XR, 480, T("mercado", 40, DGRAY), anim="up")
    show(c, t, 14.46, XR, 530, T("gasolina", 40, DGRAY), anim="up")
    show(c, t, 15.48, XR, 580, T("luz", 40, DGRAY), anim="up")
    show(c, t, 16.55, XR, 680, lambda c: hl(c, "fatura INTEIRA", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    show(c, t, 17.96, XR, 750, T("todo mês", 42, GREEN), anim="up")
    show(c, t, 11.6, XR, 900, sc(cartao, s=0.7), anim="pop")
    deb(c, t, 0.45, [(0, "stand"), (10.15, "shrug")], [(0, "neutral"), (10.15, "worried")])
    cre(c, t, 0.45, [(0, "stand"), (16.55, "thumb")], [(0, "neutral"), (16.55, "confident")])
    nomes(c)


def s03(c, t):  # 18.7 - 42.1  vantagens 1 e 2 e a soma
    floor(c)
    show(c, t, 18.86, 110, 280, MM("1", 70, GOLD), anim="stamp")
    show(c, t, 19.0, 170, 280, L("prazo: até 40 dias", 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 25.27, 170, 345, L("os R$ 5 mil rendendo", 42, DGRAY), anim="up")
    show(c, t, 28.47, 900, 380, lambda c: text(c, "+R$ 40/mês", 0, 0, 52, MARKER, GREEN, align="r"), anim="stamp")
    show(c, t, 30.48, 110, 470, MM("2", 70, GOLD), anim="stamp")
    show(c, t, 30.6, 170, 470, L("retorno: 1% de cashback", 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 34.72, 900, 540, lambda c: text(c, "+R$ 50/mês", 0, 0, 52, MARKER, GREEN, align="r"), anim="stamp")
    line(c, 110, 620, 910, 620, 4, LGRAY) if t > 36.3 else None
    show(c, t, 36.34, CX, 700, T("no ano:", 50, DGRAY), anim="up")
    if t > 37.3:
        contador(c, t, 37.4, 1.2, 0, 1080, CX, 820, 120, GREEN)
    show(c, t, 40.48, CX, 950, lambda c: hl(c, "no débito: R$ 0", 0, 0, 56, PINKISH, RED), anim="stamp")
    cre(c, t, 0.36, [(0, "present_l"), (37.4, "arms_up")], [(0, "happy"), (37.4, "grin")], x=870)


def s04(c, t):  # 42.1 - 47.5  controle
    floor(c)
    show(c, t, 42.36, 110, 330, MM("3", 70, GOLD), anim="stamp")
    show(c, t, 42.5, 170, 330, L("controle", 62, INK, MARKER), anim="left", d=0.3)
    show(c, t, 44.09, CX, 480, T("tudo numa fatura só", 54, DGRAY), anim="up")
    show(c, t, 44.3, CX, 700, sc(cartao, s=1.2), anim="pop")
    show(c, t, 45.49, CX, 900, lambda c: hl(c, "pra onde foi cada real", 0, 0, 54, LYELLOW), anim="stamp")
    cre(c, t, 0.4, [(0, "present_l")], [(0, "confident")], x=870)


def s05(c, t):  # 47.5 - 61.9  o outro lado
    floor(c)
    show(c, t, 47.59, CX, 250, lambda c: ribbon(c, "O OUTRO LADO", RED, 60), anim="stamp")
    show(c, t, 49.08, CX, 400, T("paga só o mínimo:", 52, DGRAY), anim="up")
    show(c, t, 50.36, CX, 490, MM("ROTATIVO", 80, RED), anim="stamp")
    show(c, t, 51.55, CX, 600, lambda c: hl(c, "+ de 400% ao ano", 0, 0, 66, PINKISH, RED), anim="stamp")
    show(c, t, 54.52, CX, 720, T("em 1 mês, só de juros:", 50, DGRAY), anim="up")
    if t > 56.8:
        contador(c, t, 56.9, 0.9, 0, 744, CX, 840, 120, RED, fmt=lambda v: "~" + reais(v))
    show(c, t, 58.45, CX, 960, lambda c: hl(c, "quase o ganho do ano inteiro", 0, 0, 50, LYELLOW), anim="stamp")
    show(c, t, 60.15, CX, 1040, T("perdido em 30 dias", 46, RED), anim="up")
    other(c, t, 880, FY, 0.36, [(0, "stand"), (51.5, "head")], [(0, "worried"), (51.5, "desperate")], shirt=GRAY, fid=5, look=-0.6)


def s06(c, t):  # 61.9 - 69.9  a regra
    floor(c)
    show(c, t, 61.99, CX, 300, M("A REGRA É UMA SÓ", 70, NAVY), anim="stamp")
    show(c, t, 63.87, CX, 440, lambda c: hl(c, "FATURA INTEIRA, SEMPRE", 0, 0, 66, LGREEN, GREEN), anim="stamp")
    show(c, t, 66.14, CX, 600, T("ainda sem esse controle?", 50, DGRAY), anim="up")
    show(c, t, 67.85, CX, 710, lambda c: hl(c, "fica no débito", 0, 0, 66, LYELLOW), anim="stamp")
    hero(c, t, 820, FY, 0.45, [(0, "finger_up"), (66.1, "present_l")], [(0, "confident"), (66.1, "neutral")], look=-0.5)


def s07(c, t):  # 69.9 - fim
    floor(c)
    show(c, t, 69.98, CX, 330, M("E VOCÊ, É TIME", 80, NAVY), anim="stamp")
    show(c, t, 70.97, 250, 460, MM("DÉBITO", 70, ORANGE), anim="stamp")
    show(c, t, 71.43, 515, 460, MM("ou", 50, DGRAY), anim="fade")
    show(c, t, 71.99, 790, 460, MM("CRÉDITO?", 70, GREEN), anim="stamp")
    show(c, t, 72.67, CX, 620, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    deb(c, t, 0.45, [(0, "thumb")], [(0, "happy")])
    cre(c, t, 0.45, [(0, "thumb")], [(0, "grin")])
    nomes(c)


SCENES = [
    (0.0, 5.1, s01), (5.1, 18.7, s02), (18.7, 42.1, s03), (42.1, 47.5, s04),
    (47.5, 61.9, s05), (61.9, 69.9, s06), (69.9, 999.0, s07),
]
