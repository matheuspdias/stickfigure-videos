"""DELIVERY 3x POR SEMANA: a conta do ano. Só TikTok: vertical 1080x1920, ~67 s, ESTILO CADERNO (palito).
Modelo de layout: videos/pix-parcelado-quanto-custa/ (quadro da conta no topo, marcador, palco). Contas (contas.py):
pedido R$ 50, 3x/semana = R$ 150/semana, ~R$ 650/mês, R$ 7.800/ano; taxa de entrega + serviço estimada em ~R$ 10/pedido:
156 pedidos = R$ 1.560/ano (mínimo 2026 = R$ 1.621); troca 1 pedido por prato de ~R$ 15: R$ 35 x 52 = R$ 1.820/ano.
Layout: quadro y 300-560; marcador y ~650; palco 740-1280 (pés em 1280); legendas ~1400-1460; nada em x > 930.
Quadro 0: o pedido já na tela e o "no ano" contando de R$ 0 a R$ 7.800."""
from engine import *  # noqa

VERTICAL = True

CX = 400
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(3.2, "tum"), (31.5, "tum"), (51.6, "tum"), (65.8, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def m(s):
    """Permanent Marker apaga o ponto de milhar depois do 2: espaço finíssimo"""
    return s.replace("2.", "2 .")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, m(s) if font == MARKER else s, 0, 0, size, font, col, align="l")


def MM(s, size=60, col=INK):
    return lambda c: text(c, m(s), 0, 0, size, MARKER, col)


def HL(s, size=60, bg=LYELLOW, col=INK):
    return lambda c: hl(c, m(s), 0, 0, size, bg, col)


def reais(c, t, t0, a, b, x, y, size, col, d=0.8, pre="R$ ", suf="", align="c"):
    v = a + (b - a) * ease_out(prog(t, t0, d))
    s = f"{v:,.0f}".replace(",", ".")
    text(c, m(pre + s + suf), x, y, size, MARKER, col, align=align)
def quadro(c, t):
    show(c, t, -1.0, 540, 205, lambda c: ribbon(c, "DELIVERY: A CONTA DO ANO", NAVY, 54), anim="stamp", d=0.3)
    rrect(c, 60, 285, 900, 270, 24); fs(c, WHITE, 0)
    rrect(c, 60, 285, 900, 270, 24); c.set_line_width(4); rgb(c, LGRAY); c.stroke()
    text(c, "pedido:", 100, 365, 50, HAND, DGRAY, align="l")
    text(c, "R$ 50", 290, 372, 70, MARKER, NAVY, align="l")
    if 21.7 <= t < 36.9:
        show(c, t, 21.7, 760, 345, HL("+ ~R$ 10 de taxa", 34, PINKISH, RED), anim="pop")
    text(c, "por semana:", 100, 485, 50, HAND, DGRAY, align="l")
    if t < 43.9:
        text(c, "3x", 370, 492, 76, MARKER, NAVY, align="l")
    else:
        c.save(); k = max(0.05, ease_out_back(clamp01((t - 43.9) / 0.35)))
        c.translate(370, 470); c.scale(k, k); text(c, "2x", 0, 22, 76, MARKER, GREEN, align="l"); c.restore()
        show(c, t, 44.2, 640, 470, HL("+1 em casa", 40, LGREEN, GREEN), anim="pop")


def marcador(c, t):
    if t < 30.9:
        text(c, "no ano:", 80, 668, 50, HAND, DGRAY, align="l")
        if t < 8.4:
            reais(c, t, -0.6, 0, 7800, 280, 672, 76, RED, d=4.0, align="l")
        elif t < 15.8:
            text(c, "R$ ?", 280, 672, 76, MARKER, DGRAY, align="l")
        else:
            reais(c, t, 15.8, 0, 7800, 280, 672, 76, RED, d=1.4, align="l")
        return
    if t < 37.4:
        text(c, "só de taxa:", 80, 668, 50, HAND, DGRAY, align="l")
        reais(c, t, 30.9, 0, 1560, 340, 672, 76, RED, d=1.2, align="l")
        return
    text(c, "economia:", 80, 668, 50, HAND, DGRAY, align="l")
    if t < 51.6:
        text(c, "R$ 0", 310, 672, 76, MARKER, NAVY, align="l")
    elif t < 56.6:
        reais(c, t, 51.6, 0, 1820, 310, 672, 76, GREEN, d=1.2, align="l")
        show(c, t, 52.2, 790, 640, HL("por ano", 36, LGREEN, GREEN), anim="pop")
    else:
        text(c, m("R$ 1.820"), 310, 672, 76, MARKER, GOLD, align="l")
        show(c, t, 52.2, 790, 640, HL("por ano", 36, LYELLOW), anim="pop")


# ======================================================================= PALCO (y 740-1280)
def palco(c, t):
    if t < 8.4:  # gancho
        show(c, t, -1.0, 170, 900, sc(package, "PEDIDO", s=0.8), anim="drop")
        show(c, t, -0.6, 320, 850, L("3x por semana", 58, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 2.5, 320, 940, L("quase R$ 8 mil", 56, RED, MARKER), anim="stamp", d=0.3)
        show(c, t, 5.3, 130, 1100, sc(qmark, 80, RED), anim="pop")
        show(c, t, 5.5, 190, 1110, L("parte disso", 54, DGRAY), anim="left", d=0.3)
        show(c, t, 6.2, 190, 1190, L("nem é comida", 62, RED, MARKER), anim="stamp", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "point_l"), (2.5, "head"), (5.2, "finger_up")], [(0, "worried"), (2.5, "shocked"), (5.2, "think")], look=-0.6)
    elif t < 18.7:  # a conta
        show(c, t, 8.5, CX, 790, T("olha a conta", 48, DGRAY), anim="up")
        show(c, t, 9.0, 90, 890, L("R$ 50 x 3", 60, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 11.6, 440, 890, L("= R$ 150", 60, NAVY, MARKER), anim="stamp", d=0.3)
        show(c, t, 12.2, 440, 945, T("por semana", 40, DGRAY, HAND), anim="up")
        show(c, t, 13.4, 90, 1050, L("mês: ~R$ 650", 60, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 15.8, CX, 1190, HL("ANO: R$ 7.800", 70, PINKISH, RED), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "present_l"), (15.8, "head")], [(0, "confident"), (15.8, "shocked")], look=-0.8)
    elif t < 36.9:  # a taxa
        if t < 27.5:
            show(c, t, 18.9, CX, 790, T("o que é comida e o que é entrega?", 44, DGRAY), anim="up")
            show(c, t, 20.0, 170, 960, sc(sandwich, s=0.8), anim="pop")
            show(c, t, 20.9, 400, 960, sc(package, "ENTREGA", s=0.7), anim="pop")
            show(c, t, 22.3, CX, 1100, T("entrega + taxa de serviço", 48, NAVY), anim="up")
            show(c, t, 24.6, CX, 1200, HL("~R$ 10 POR PEDIDO", 60, PINKISH, RED), anim="stamp")
        elif t < 33.7:
            show(c, t, 26.3, CX, 800, T("parece pouco...", 48, DGRAY), anim="up")
            show(c, t, 27.8, 160, 960, sc(calendar, "52", RED, 56, s=0.8), anim="pop")
            show(c, t, 27.9, 280, 930, L("156 pedidos", 66, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 29.5, 280, 1010, L("no ano", 46, DGRAY), anim="left", d=0.3)
            show(c, t, 30.9, CX, 1180, HL("SÓ DE TAXA: R$ 1.560", 58, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 33.7, CX, 830, MM("quase 1 salário", 62, RED), anim="stamp")
            show(c, t, 34.3, CX, 920, MM("mínimo", 62, RED), anim="stamp")
            show(c, t, 35.2, 170, 1100, sc(door, None, NAVY, 0.0, 140, 230), anim="pop")
            show(c, t, 35.5, 290, 1110, L("só pra chegar", 52, DGRAY), anim="left", d=0.3)
            show(c, t, 36.0, 290, 1180, L("na sua porta", 52, DGRAY), anim="left", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "think"), (24.6, "head"), (26.3, "shrug"), (30.9, "head"), (33.7, "point_l")],
             [(0, "think"), (24.6, "worried"), (26.3, "confident"), (30.9, "shocked"), (33.7, "worried")], look=-0.8)
    elif t < 53.8:  # virada
        if t < 43.3:
            show(c, t, 36.9, CX, 800, MM("A VIRADA", 66, NAVY), anim="stamp")
            show(c, t, 38.2, CX, 890, T("não precisa parar de pedir", 46, DGRAY), anim="up")
            show(c, t, 40.9, 170, 1060, sc(package, "BALCÃO", s=0.7), anim="pop")
            show(c, t, 41.1, 300, 1020, L("retira no balcão", 54, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 42.2, 300, 1110, L("taxa: R$ 0", 60, GREEN, MARKER), anim="stamp", d=0.3)
        elif t < 47.8:
            show(c, t, 43.4, CX, 800, T("troca 1 dos 3 pedidos", 50, NAVY), anim="up")
            show(c, t, 44.5, 160, 990, sc(package, "R$ 50", s=0.7), anim="pop")
            arrow_draw(c, t, 45.0, 290, 990, 380, 990, d=0.3)
            show(c, t, 45.3, 520, 1000, sc(roast, s=0.6), anim="pop")
            show(c, t, 46.5, 520, 1140, MM("~R$ 15", 64, GREEN), anim="stamp")
            show(c, t, 45.6, 520, 1210, T("prato feito em casa", 40, DGRAY), anim="up")
        else:
            show(c, t, 47.8, CX, 840, MM("R$ 35 de diferença", 58, NAVY), anim="stamp")
            show(c, t, 49.7, CX, 940, T("x 52 semanas", 52, DGRAY), anim="up")
            show(c, t, 51.6, CX, 1120, HL("= R$ 1.820 NO ANO", 64, LGREEN, GREEN), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (40.9, "thumb"), (43.4, "finger_up"), (47.8, "point_l"), (51.6, "arms_up")],
             [(0, "confident"), (42.2, "happy"), (43.4, "confident"), (51.6, "grin")], look=-0.8)
    elif t < 60.0:  # resultado
        show(c, t, 53.9, 90, 830, L("continua pedindo", 52, DGRAY), anim="left", d=0.3)
        show(c, t, 54.8, 90, 920, L("2x por semana", 66, NAVY, MARKER), anim="stamp", d=0.3)
        show(c, t, 56.7, 170, 1110, sc(phone, s=0.9), anim="pop")
        show(c, t, 57.0, 300, 1070, L("sobra quase", 52, DGRAY), anim="left", d=0.3)
        show(c, t, 58.0, 300, 1160, L("um celular novo", 60, GOLD, MARKER), anim="stamp", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "present_l"), (58.0, "thumb")], [(0, "confident"), (58.0, "happy")], look=-0.8)
    elif t < 63.9:  # conclusão
        show(c, t, 60.0, CX, 840, MM("delivery não é", 62, NAVY), anim="stamp")
        show(c, t, 60.7, CX, 930, MM("o vilão", 66, GREEN), anim="stamp")
        show(c, t, 61.6, CX, 1080, T("o problema é nunca", 48, DGRAY), anim="up")
        show(c, t, 62.6, CX, 1180, HL("ter feito essa conta", 56, LYELLOW), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "shrug"), (61.6, "finger_up")], [(0, "happy"), (61.6, "confident")], look=-0.8)
    else:  # fim
        show(c, t, 64.0, 380, 830, MM("QUANTAS VEZES", 62, NAVY), anim="stamp")
        show(c, t, 64.6, 380, 925, MM("POR SEMANA VOCÊ PEDE?", 52, RED), anim="stamp")
        show(c, t, 65.3, 190, 1110, sc(phone, s=1.0), anim="pop")
        show(c, t, 65.8, 470, 1110, HL("COMENTA AÍ", 76, LYELLOW), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (65.8, "point_l")], [(0, "happy"), (65.8, "grin")], look=-0.8)


def cena(c, t):
    floor(c)
    quadro(c, t)
    marcador(c, t)
    palco(c, t)


SCENES = [(0, 999.0, cena)]
