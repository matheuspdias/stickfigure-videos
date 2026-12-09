"""Os primeiros R$ 100 mil (v3): taxas de dez/2026 (Selic 13,75%, ~0,92% a.m. líquido) e a inflação no fim.
Remodelagem do nosso vídeo de 748 mil views. Só TikTok: vertical 1080x1920, ~128 s, ESTILO CADERNO. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa
import math

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)
SNOW = (0.92, 0.96, 1.0)

SFX = [(4.39, "tum"), (57.66, "soft_ding"), (84.11, "tum"), (113.66, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

BLOCOS = ((6.0, "6 anos"), (3.6, "3,5 anos"), (2.5, "2,5 anos"))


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


def barra(c, t, t0, d, y, anos, rot, rot_t, cor, nome_bloco, x0=140, escala=100):
    """barra horizontal de tempo por bloco de 100 mil"""
    if t < t0:
        return
    w = anos * escala * ease_out(prog(t, t0, d))
    text(c, nome_bloco, x0, y - 48, 40, MARKER, DGRAY, align="l")
    rrect(c, x0, y - 25, max(w, 6), 56, 10); fs(c, cor, 5)
    if t > rot_t:
        a = min(1.0, (t - rot_t) / 0.25)
        c.save(); c.push_group()
        text(c, rot, x0 + anos * escala + 20, y + 4, 52, MARKER, INK, align="l")
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def hero_r(c, t, poses, exprs, s=0.42, x=870):
    hero(c, t, x, FY, s, poses, exprs, look=-0.6)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 10.0  gancho: a primeira barra crescendo já no quadro 0
    floor(c)
    show(c, t, -1.0, CX, 230, M("QUANTO TEMPO PRA JUNTAR", 58, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 310, lambda c: hl(c, "R$ 100 MIL?", 0, 0, 70, LYELLOW), anim="stamp")
    show(c, t, -1.0, CX, 400, T("guardando R$ 1.000 por mês", 46, DGRAY), anim="up")
    barra(c, t, 0.0, 4.3, 560, 6.0, "6 anos", 4.39, NAVY, "1º R$ 100 mil")
    barra(c, t, 5.12, 1.3, 720, 3.6, "3,5 anos", 6.6, LBLUE, "2º R$ 100 mil")
    barra(c, t, 7.59, 1.1, 880, 2.5, "2,5 anos", 8.8, GREEN, "3º R$ 100 mil")
    hero_r(c, t, [(0, "present_l"), (4.39, "think"), (8.8, "head")], [(0, "neutral"), (4.39, "think"), (8.8, "shocked")], s=0.38, x=880)


def s02(c, t):  # 10.0 - 19.5  mesmo valor, sem aumento, sem ação
    floor(c)
    show(c, t, 10.07, CX, 250, lambda c: ribbon(c, "O MESMO VALOR", NAVY, 60), anim="stamp")
    for i in range(5):
        x = 200 + i * 160
        show(c, t, 10.3 + i * 0.3, x, 430, sc(calendar, str(i + 1), RED, 52, s=0.75), anim="pop")
        show(c, t, 10.4 + i * 0.3, x, 520, T("R$ 1.000", 32, GREEN), anim="up")
    for i, (t0, s) in enumerate(((12.83, "nenhum aumento"), (14.11, "nenhuma ação"))):
        y = 650 + i * 90
        show(c, t, t0, 180, y, sc(x_icon, 36), anim="pop")
        show(c, t, t0 + 0.1, 240, y, L(s, 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 16.63, CX, 900, lambda c: hl(c, "E FICA MAIS RÁPIDO", 0, 0, 66, LGREEN, GREEN), anim="stamp")
    show(c, t, 18.33, CX, 1010, lambda c: hl(c, "faz a conta comigo", 0, 0, 48, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (16.6, "arms_up")], [(0, "neutral"), (16.6, "grin")])


def s03(c, t):  # 19.5 - 32.4  a taxa de hoje
    floor(c)
    show(c, t, 19.53, CX, 250, lambda c: ribbon(c, "A RENDA FIXA DE HOJE", NAVY, 56), anim="stamp")
    show(c, t, 22.11, CX, 400, MM("Selic: 13,75%", 72, NAVY), anim="stamp")
    show(c, t, 24.24, CX, 500, T("CDB 100% do CDI", 50, DGRAY), anim="up")
    show(c, t, 26.5, CX, 620, MM("~11,6% ao ano", 90, GREEN), anim="stamp")
    show(c, t, 28.13, CX, 720, T("já sem imposto", 48, DGRAY), anim="up")
    show(c, t, 29.49, CX, 850, lambda c: hl(c, "~0,92% ao mês", 0, 0, 66, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (29.5, "thumb")], [(0, "neutral"), (29.5, "happy")])


def s04(c, t):  # 32.4 - 45.1  o primeiro mês e o primeiro ano
    floor(c)
    if t < 37.9:
        show(c, t, 32.49, CX, 250, lambda c: ribbon(c, "1º MÊS", NAVY, 60), anim="stamp")
        show(c, t, 33.5, 330, 520, sc(dollar_bill, s=0.9), anim="drop")
        show(c, t, 34.12, 330, 660, MM("R$ 1.000", 72, INK), anim="stamp")
        show(c, t, 35.74, 720, 520, MM("+ R$ 9", 96, GREEN), anim="stamp")
        show(c, t, 35.9, 720, 620, T("de juros", 46, DGRAY), anim="up")
        show(c, t, 36.89, CX, 800, lambda c: hl(c, "parece piada", 0, 0, 56, PINKISH, RED), anim="stamp")
        hero_r(c, t, [(0, "present_l"), (36.9, "shrug")], [(0, "neutral"), (36.9, "worried")])
        return
    show(c, t, 38.0, CX, 250, lambda c: ribbon(c, "DEPOIS DE 1 ANO", NAVY, 60), anim="stamp")
    base = 960
    if t > 39.3:
        h = 420 * ease_out(prog(t, 39.3, 0.8))
        rrect(c, 200, base - h, 200, h, 10); fs(c, NAVY, 6)
        show(c, t, 39.92, 300, base - 460, MM("R$ 12.000", 52, NAVY), anim="pop")
        text(c, "do seu bolso", 300, base + 45, 40, HAND, DGRAY)
    if t > 41.1:
        h = 22 * ease_out(prog(t, 41.1, 0.6))
        rrect(c, 520, base - h, 200, max(h, 4), 6); fs(c, GREEN, 5)
        show(c, t, 41.92, 620, base - 70, MM("R$ 625", 52, GREEN), anim="pop")
        text(c, "de juros", 620, base + 45, 40, HAND, DGRAY)
    line(c, 150, base, 780, base, 6)
    show(c, t, 43.03, 430, 1110, lambda c: hl(c, "aqui muita gente desiste", 0, 0, 46, PINKISH, RED), anim="stamp")
    other(c, t, 880, FY, 0.42, [(0, "stand"), (43.0, "shrug")], [(0, "neutral"), (43.0, "sad")], shirt=ORANGE, fid=2, look=-0.6)


def s05(c, t):  # 45.1 - 53.3  bola de neve
    floor(c)
    show(c, t, 45.18, CX, 250, lambda c: ribbon(c, "BOLA DE NEVE", LBLUE, 60), anim="stamp")
    x0, y0, x1, y1 = 120, 420, 960, 1150
    line(c, x0, y0, x1, y1, 6, INK)
    k = ease_io(prog(t, 45.8, 7.0))
    x = x0 + 60 + (x1 - x0 - 420) * k
    y = y0 + (y1 - y0) * ((x - x0) / (x1 - x0))
    r = 30 + 95 * k * k
    ang = (x - x0) / max(r, 1)
    cx_, cy_ = x + r * 0.656, y - r * 0.755
    circle(c, cx_, cy_, r); fs(c, SNOW, 6)
    for a in (0, 1.3, 2.6, 3.9, 5.2):
        circle(c, cx_ + r * 0.6 * math.cos(ang + a), cy_ + r * 0.6 * math.sin(ang + a), max(3, r * 0.06)); fs(c, LBLUE, 0)
    show(c, t, 47.95, 130, 960, L("no começo: pequena", 46, DGRAY), anim="up")
    show(c, t, 50.77, 130, 1040, L("a cada volta: mais neve", 44, NAVY, MARKER), anim="up")


def s06(c, t):  # 53.3 - 67.8  os dois motores
    floor(c)
    show(c, t, 53.37, CX, 250, lambda c: ribbon(c, "CHEGOU NOS R$ 100 MIL", NAVY, 54), anim="stamp")
    show(c, t, 55.08, CX, 410, MM("R$ 100.000", 100, NAVY), anim="stamp")
    show(c, t, 55.99, CX, 520, T("sozinhos, rendem", 48, DGRAY), anim="up")
    show(c, t, 57.66, CX, 620, MM("R$ 920/mês", 90, GREEN), anim="stamp")
    show(c, t, 59.75, CX, 720, T("quase o que você guarda", 46, DGRAY), anim="up")
    show(c, t, 61.71, CX, 830, lambda c: hl(c, "2 MOTORES", 0, 0, 62, LYELLOW), anim="stamp")
    show(c, t, 63.84, 140, 950, L("você: R$ 1.000", 54, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 65.55, 140, 1030, L("o dinheiro: R$ 920", 54, GREEN, MARKER), anim="left", d=0.3)
    hero_r(c, t, [(0, "present_l"), (61.7, "arms_up")], [(0, "neutral"), (61.7, "grin")])


def s07(c, t):  # 67.8 - 75.6  o ponto de virada
    floor(c)
    show(c, t, 67.88, CX, 250, lambda c: ribbon(c, "PONTO DE VIRADA", GOLD, 60), anim="stamp")
    if t > 69.2:
        contador(c, t, 69.33, 1.2, 100000, 108817, CX, 420, 100, NAVY)
    show(c, t, 70.78, CX, 540, T("o rendimento do mês passa de", 46, DGRAY), anim="up")
    show(c, t, 72.19, CX, 640, MM("R$ 1.000", 96, GREEN), anim="stamp")
    show(c, t, 72.78, CX, 780, lambda c: hl(c, "o dinheiro trabalha mais que você", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    show(c, t, 73.9, CX, 880, T("(em uns 6 anos e 4 meses)", 42, DGRAY), anim="up")
    hero_r(c, t, [(0, "present_l"), (72.8, "finger_up")], [(0, "neutral"), (72.8, "confident")])


def s08(c, t):  # 75.6 - 84.0  até 1 milhão
    floor(c)
    show(c, t, 75.69, CX, 250, lambda c: ribbon(c, "E ATÉ 1 MILHÃO?", NAVY, 60), anim="stamp")
    show(c, t, 76.97, CX, 410, MM("R$ 1.000.000", 96, GREEN), anim="stamp")
    show(c, t, 77.69, CX, 520, T("uns 21 anos", 56, NAVY), anim="up")
    x0, w, y, h = 140, 760, 640, 110
    if t > 79.25:
        k1 = ease_out(prog(t, 79.25, 0.6))
        rrect(c, x0, y, w * 0.254 * k1, h, 10); fs(c, NAVY, 5)
        show(c, t, 80.27, x0, y + h + 50, L("R$ 254 mil do seu bolso", 44, NAVY, MARKER), anim="up")
    if t > 82.61:
        k2 = ease_out(prog(t, 82.61, 0.9))
        rrect(c, x0 + w * 0.254, y, w * 0.746 * k2, h, 10); fs(c, GREEN, 5)
        show(c, t, 83.0, x0, y + h + 110, L("R$ 746 mil de juros", 44, GREEN, MARKER), anim="up")
    hero_r(c, t, [(0, "present_l"), (82.6, "arms_up")], [(0, "neutral"), (82.6, "grin")], s=0.38)


def s09(c, t):  # 84.0 - 101.6  a inflação
    floor(c)
    show(c, t, 84.11, CX, 250, M("MAS CALMA", 80, RED), anim="stamp")
    show(c, t, 87.48, CX, 360, lambda c: hl(c, "A INFLAÇÃO", 0, 0, 70, PINKISH, RED), anim="stamp")
    show(c, t, 88.33, CX, 470, T("em 21 anos, os preços sobem", 48, DGRAY), anim="up")
    show(c, t, 91.08, CX, 550, T("inflação de hoje: ~4,5% ao ano", 44, DGRAY), anim="up")
    if t > 94.3:
        text(c, "R$ 1.000.000", CX, 680, 80, MARKER, GRAY)
        k = ease_out(prog(t, 94.4, 0.5))
        line(c, CX - 260, 670, CX - 260 + 520 * k, 670, 8, RED)
        show(c, t, 94.92, CX, 760, T("compra o que", 46, DGRAY), anim="up")
    if t > 95.6:
        contador(c, t, 95.69, 1.4, 1000, 386, CX, 870, 100, NAVY, fmt=lambda v: "R$ %d mil" % round(v))
        show(c, t, 97.31, CX, 960, T("compram hoje", 46, DGRAY), anim="up")
    show(c, t, 99.92, CX, 1080, lambda c: hl(c, "não é um milhão de verdade", 0, 0, 52, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (94.3, "think_l")], [(0, "worried"), (94.3, "think")], s=0.34, x=890)


def s10(c, t):  # 101.6 - 119.1  a solução: corrigir o aporte
    floor(c)
    show(c, t, 101.69, CX, 250, lambda c: ribbon(c, "DÁ PRA RESOLVER", GREEN, 60), anim="stamp")
    show(c, t, 103.14, CX, 400, T("todo ano, corrige o aporte", 52, INK), anim="up")
    show(c, t, 104.59, CX, 470, T("pela inflação", 52, INK), anim="up")
    show(c, t, 106.17, 260, 610, MM("R$ 1.000", 70, NAVY), anim="stamp")
    show(c, t, 107.06, CX, 610, lambda c: arrow(c, -50, 0, 50, 0, GREEN, 6), anim="fade")
    show(c, t, 108.77, 780, 610, MM("R$ 1.050", 70, GREEN), anim="stamp")
    show(c, t, 107.06, CX, 690, T("(inflação de 5%)", 40, DGRAY), anim="up")
    show(c, t, 110.38, CX, 820, T("1 milhão de verdade em", 50, DGRAY), anim="up")
    show(c, t, 113.66, CX, 930, MM("~28 anos e 9 meses", 76, GREEN), anim="stamp")
    show(c, t, 115.92, CX, 1050, lambda c: hl(c, "começando aos 25: antes dos 54", 0, 0, 48, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (113.7, "thumb")], [(0, "neutral"), (113.7, "happy")], s=0.34, x=890)


def s11(c, t):  # 119.1 - 124.0  recapitulando
    floor(c)
    show(c, t, 119.2, CX, 250, M("OS PRIMEIROS 100 MIL", 66, NAVY), anim="stamp")
    show(c, t, 120.81, CX, 330, M("SÃO OS MAIS DIFÍCEIS", 62, RED), anim="stamp")
    cores = (NAVY, LBLUE, GREEN)
    for i, (anos, rot) in enumerate(BLOCOS):
        barra(c, t, 119.4 + i * 0.35, 0.6, 500 + i * 150, anos, rot, 119.8 + i * 0.35, cores[i], "%dº R$ 100 mil" % (i + 1))
    show(c, t, 122.34, CX, 1080, lambda c: hl(c, "DEPOIS, O JOGO VIRA", 0, 0, 62, LYELLOW), anim="stamp")


def s12(c, t):  # 124.0 - fim  pergunta final
    floor(c)
    show(c, t, 124.14, CX, 330, M("QUANTO VOCÊ", 92, NAVY), anim="stamp")
    show(c, t, 124.61, CX, 440, M("CONSEGUE GUARDAR", 76, NAVY), anim="stamp")
    show(c, t, 125.33, CX, 550, M("POR MÊS?", 92, GREEN), anim="stamp")
    show(c, t, 126.36, CX, 700, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 126.83, CX, 800, T("que eu faço a conta", 52, DGRAY), anim="up")
    show(c, t, 124.2, 260, 1030, sc(piggy, GOLD, s=0.7), anim="pop")
    hero(c, t, 760, FY, 0.5, [(0, "present_l"), (126.36, "thumb")], [(0, "neutral"), (126.36, "grin")], look=-0.4)


SCENES = [
    (0.0, 10.0, s01), (10.0, 19.5, s02), (19.5, 32.4, s03), (32.4, 45.1, s04), (45.1, 53.3, s05),
    (53.3, 67.8, s06), (67.8, 75.6, s07), (75.6, 84.0, s08), (84.0, 101.6, s09), (101.6, 119.1, s10),
    (119.1, 124.0, s11), (124.0, 999.0, s12),
]
