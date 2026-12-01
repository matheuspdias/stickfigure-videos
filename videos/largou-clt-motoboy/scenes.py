"""Largou a CLT pra ser motoboy e faturou R$ 4.368: quanto sobrou? Só TikTok: vertical 1080x1920, ~74,2 s, ESTILO CADERNO.
Remodelagem de vídeo fora da curva (O Conselheiro Oculto, 19,4 mil curtidas). Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(8.66, "tum"), (49.1, "soft_ding"), (58.1, "tum")]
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


def lucas(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def moto(c, caida=False):
    """moto de entrega, centrada em (0,0), ~300 x 180"""
    c.save()
    if caida:
        c.rotate(0.35)
    for wx in (-100, 100):
        circle(c, wx, 50, 42); fs(c, WHITE, 7)
        circle(c, wx, 50, 10); fs(c, INK, 0)
    c.move_to(-100, 50); c.line_to(-40, -10); c.line_to(60, -10); c.line_to(100, 50)
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    rrect(c, -60, -40, 110, 34, 12); fs(c, RED, 6)
    line(c, 60, -10, 90, -60, 7, INK); line(c, 75, -62, 110, -62, 7, INK)
    rrect(c, -150, -95, 85, 70, 8); fs(c, LBLUE, 6)
    text(c, "+", -107, -60, 40, MARKER, RED)
    c.restore()


# ======================================================================= CENAS
def s01(c, t):  # 0 - 11.7  gancho: o faturamento subindo já no quadro 0
    floor(c)
    show(c, t, -1.0, CX, 230, M("LARGOU A CLT", 70, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 320, lambda c: hl(c, "PRA SER MOTOBOY", 0, 0, 64, LYELLOW), anim="stamp")
    contador(c, t, 0.0, 4.9, 0, 4368, CX, 500, 130, GREEN)
    show(c, t, 2.3, CX, 610, T("faturou no 1º mês", 50, DGRAY), anim="up")
    show(c, t, 6.32, CX, 720, lambda c: hl(c, "mais que o dobro do salário", 0, 0, 48, LGREEN, GREEN), anim="stamp")
    show(c, t, 8.66, CX, 860, lambda c: hl(c, "QUANTO SOBROU?", 0, 0, 66, PINKISH, RED), anim="stamp")
    show(c, t, 10.45, CX, 960, lambda c: hl(c, "faz a conta comigo", 0, 0, 46, LYELLOW), anim="stamp")
    show(c, t, -1.0, 690, 1180, sc(moto, s=0.9), anim="pop")
    lucas(c, t, 260, 0.5, [(0, "thumb"), (8.66, "think")], [(0, "grin"), (8.66, "think")], look=0.4)
    text(c, "LUCAS", 260, FY + 60, 46, MARKER, ORANGE)


def s02(c, t):  # 11.7 - 31.4  antes: CLT
    floor(c)
    show(c, t, 11.8, CX, 250, lambda c: ribbon(c, "ANTES: CLT", NAVY, 60), anim="stamp")
    show(c, t, 12.4, 210, 440, sc(dollar_bill, s=0.7), anim="pop")
    show(c, t, 13.3, 320, 420, L("salário R$ 2.000", 56, INK, MARKER), anim="left", d=0.3)
    show(c, t, 15.8, 320, 490, L("- INSS R$ 156", 44, RED), anim="up")
    show(c, t, 16.7, 320, 545, L("- vale-transporte R$ 120", 44, RED), anim="up")
    show(c, t, 17.9, 320, 620, L("= R$ 1.724 na conta", 54, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 21.3, 140, 740, L("dinheiro escondido:", 50, GREEN, MARKER), anim="left", d=0.3)
    for i, (t0, s) in enumerate(((22.3, "+ 13º"), (23.6, "+ 1/3 de férias"), (25.0, "+ FGTS"))):
        show(c, t, t0, 160 + i * 0, 810 + i * 55, L(s, 44, DGRAY), anim="up")
    show(c, t, 26.3, 620, 865, lambda c: hl(c, "~R$ 400/mês", 0, 0, 50, LGREEN, GREEN), anim="stamp")
    show(c, t, 28.6, CX, 1020, T("no total:", 48, DGRAY), anim="up")
    show(c, t, 29.4, CX, 1110, MM("R$ 2.124", 100, NAVY), anim="stamp")
    lucas(c, t, 880, 0.42, [(0, "present_l")], [(0, "neutral")], look=-0.6)


def s03(c, t):  # 31.4 - 51.0  agora: moto
    floor(c)
    show(c, t, 31.5, CX, 250, lambda c: ribbon(c, "AGORA: MOTO", ORANGE, 60), anim="stamp")
    show(c, t, 31.8, 230, 450, sc(moto, s=0.6), anim="left")
    show(c, t, 33.2, 420, 410, L("faturou", 44, DGRAY), anim="up")
    show(c, t, 33.7, 420, 480, L("R$ 4.368", 70, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 36.6, 420, 550, L("~3.900 km no mês", 44, DGRAY), anim="up")
    custos = ((39.3, "gasolina", "- R$ 630"), (41.6, "manutenção, pneu, óleo", "- R$ 390"), (44.9, "MEI", "- R$ 82"), (46.7, "celular e internet", "- R$ 60"))
    for i, (t0, a, b) in enumerate(custos):
        y = 670 + i * 70
        show(c, t, t0, 140, y, L(a, 44, INK), anim="up")
        show(c, t, t0 + 0.2, 640, y, L(b, 50, RED, MARKER), anim="left", d=0.3)
    show(c, t, 49.1, CX, 1020, T("sobram", 48, DGRAY), anim="up")
    show(c, t, 49.4, CX, 1110, MM("R$ 3.205", 100, GREEN), anim="stamp")
    lucas(c, t, 880, 0.42, [(0, "thumb"), (39.3, "shrug"), (49.4, "arms_up")], [(0, "happy"), (39.3, "worried"), (49.4, "grin")], look=-0.6)


def s04(c, t):  # 51.0 - 54.3  CLT x moto
    floor(c)
    show(c, t, 51.1, CX, 250, lambda c: ribbon(c, "POR MÊS", NAVY, 60), anim="stamp")
    base, scl = 1000, 0.17
    for t0, x, v, col, lab in ((51.2, 330, 2124, NAVY, "CLT"), (51.5, 710, 3205, ORANGE, "MOTO")):
        if t > t0:
            h = v * scl * ease_out(prog(t, t0, 0.6))
            rrect(c, x - 110, base - h, 220, h, 12); fs(c, col, 6)
            show(c, t, t0 + 0.6, x, base - v * scl - 45, MM(reais(v), 54, INK), anim="pop")
            text(c, lab, x, base + 50, 48, MARKER, col)
    line(c, 160, base, 860, base, 6)
    show(c, t, 52.3, CX, 1150, lambda c: hl(c, "~R$ 1.000 A MAIS", 0, 0, 64, LGREEN, GREEN), anim="stamp")


def s05(c, t):  # 54.3 - 69.9  o detalhe: sem rede de proteção
    floor(c)
    show(c, t, 54.4, CX, 250, lambda c: ribbon(c, "TEM UM DETALHE", RED, 60), anim="stamp")
    show(c, t, 55.7, 260, 470, sc(moto, True, s=0.6), anim="drop")
    show(c, t, 57.0, 460, 430, L("1 mês parado?", 50, INK, MARKER), anim="left", d=0.3)
    show(c, t, 58.1, 460, 520, L("renda: R$ 0", 64, RED, MARKER), anim="left", d=0.3)
    for i, (t0, s) in enumerate(((59.6, "seguro-desemprego"), (61.2, "FGTS"), (62.6, "13º"))):
        y = 670 + i * 75
        show(c, t, t0, 180, y, sc(x_icon, 32), anim="pop")
        show(c, t, t0 + 0.1, 235, y, L(s, 50, INK, MARKER), anim="left", d=0.3)
    show(c, t, 64.0, CX, 960, lambda c: hl(c, "a proteção agora é ele que monta", 0, 0, 46, LYELLOW), anim="stamp")
    show(c, t, 66.9, 220, 1110, sc(piggy, GOLD, s=0.5), anim="pop")
    show(c, t, 67.3, 320, 1100, L("guardar parte todo mês", 42, GREEN, MARKER), anim="left", d=0.3)
    lucas(c, t, 880, 0.42, [(0, "stand"), (58.1, "head"), (66.9, "finger_up")], [(0, "neutral"), (58.1, "shocked"), (66.9, "confident")], look=-0.6)


def s06(c, t):  # 69.9 - fim  pergunta final
    floor(c)
    show(c, t, 70.0, CX, 330, M("VOCÊ LARGARIA", 88, NAVY), anim="stamp")
    show(c, t, 71.4, CX, 440, M("A CLT PRA", 80, NAVY), anim="stamp")
    show(c, t, 72.1, CX, 550, M("RODAR DE MOTO?", 80, ORANGE), anim="stamp")
    show(c, t, 73.19, CX, 700, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 70.1, 620, 1170, sc(moto, s=0.8), anim="pop")
    lucas(c, t, 230, 0.55, [(0, "think")], [(0, "think")], look=0.4)


SCENES = [
    (0.0, 11.7, s01), (11.7, 31.4, s02), (31.4, 51.0, s03), (51.0, 54.3, s04), (54.3, 69.9, s05),
    (69.9, 999.0, s06),
]
