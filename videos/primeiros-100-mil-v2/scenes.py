"""Os primeiros R$ 100 mil são os mais difíceis (remodelagem vertical nativa do corte de ~700 mil views).
Só TikTok: vertical 1080x1920, ~105,5 s, ESTILO CADERNO, com O Consultor (hero). Contas em contas.py (0,9% ao mês).
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa
import math

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)
SNOW = (0.92, 0.96, 1.0)

SFX = [(4.22, "tum"), (56.5, "soft_ding"), (76.1, "tum"), (92.8, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

BLOCOS = ((6.0, "6 anos"), (3.6, "3,5 anos"), (2.7, "2,7 anos"), (2.0, "2 anos"), (1.7, "1,7 ano"))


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
    barra(c, t, 0.0, 4.2, 560, 6.0, "6 anos", 4.22, NAVY, "1º R$ 100 mil")
    barra(c, t, 5.3, 1.3, 720, 3.6, "3,5 anos", 6.61, LBLUE, "2º R$ 100 mil")
    barra(c, t, 7.9, 1.0, 880, 2.7, "< 3 anos", 9.0, GREEN, "3º R$ 100 mil")
    hero_r(c, t, [(0, "present_l"), (4.22, "think"), (9.0, "head")], [(0, "neutral"), (4.22, "think"), (9.0, "shocked")], s=0.38, x=880)


def s02(c, t):  # 10.0 - 19.7  mesmo valor, sem aumento, sem ação
    floor(c)
    show(c, t, 10.1, CX, 250, lambda c: ribbon(c, "O MESMO VALOR", NAVY, 60), anim="stamp")
    for i in range(5):
        x = 200 + i * 160
        show(c, t, 10.3 + i * 0.3, x, 430, sc(calendar, str(i + 1), RED, 52, s=0.75), anim="pop")
        show(c, t, 10.4 + i * 0.3, x, 520, T("R$ 1.000", 32, GREEN), anim="up")
    for i, (t0, s) in enumerate(((12.45, "nenhum aumento"), (13.77, "nenhuma ação"))):
        y = 650 + i * 90
        show(c, t, t0, 180, y, sc(x_icon, 36), anim="pop")
        show(c, t, t0 + 0.1, 240, y, L(s, 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 15.7, CX, 900, lambda c: hl(c, "E FICA MAIS RÁPIDO", 0, 0, 66, LGREEN, GREEN), anim="stamp")
    show(c, t, 18.42, CX, 1010, lambda c: hl(c, "faz a conta comigo", 0, 0, 48, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (15.7, "arms_up")], [(0, "neutral"), (15.7, "grin")])


def s03(c, t):  # 19.7 - 29.0  a taxa da conta
    floor(c)
    show(c, t, 19.8, CX, 250, lambda c: ribbon(c, "A CONTA", NAVY, 60), anim="stamp")
    show(c, t, 21.0, CX, 400, T("investimento conservador", 50, DGRAY), anim="up")
    show(c, t, 22.5, CX, 560, MM("0,9% ao mês", 120, GREEN), anim="stamp")
    show(c, t, 24.6, CX, 690, T("já sem imposto", 50, DGRAY), anim="up")
    show(c, t, 26.2, CX, 820, lambda c: hl(c, "CDB 100% do CDI", 0, 0, 62, LYELLOW), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (26.2, "thumb")], [(0, "neutral"), (26.2, "happy")])


def s04(c, t):  # 29.0 - 44.1  o primeiro mês e o primeiro ano: desanimador
    floor(c)
    if t < 34.3:
        show(c, t, 29.1, CX, 250, lambda c: ribbon(c, "1º MÊS", NAVY, 60), anim="stamp")
        show(c, t, 30.0, 330, 520, sc(dollar_bill, s=0.9), anim="drop")
        show(c, t, 30.5, 330, 660, MM("R$ 1.000", 72, INK), anim="stamp")
        show(c, t, 32.18, 720, 520, MM("+ R$ 9", 96, GREEN), anim="stamp")
        show(c, t, 32.4, 720, 620, T("de juros", 46, DGRAY), anim="up")
        show(c, t, 33.3, CX, 800, lambda c: hl(c, "parece piada", 0, 0, 56, PINKISH, RED), anim="stamp")
        hero_r(c, t, [(0, "present_l"), (33.3, "shrug")], [(0, "neutral"), (33.3, "worried")])
        return
    show(c, t, 34.36, CX, 250, lambda c: ribbon(c, "DEPOIS DE 1 ANO", NAVY, 60), anim="stamp")
    base = 960
    if t > 35.5:
        h = 420 * ease_out(prog(t, 35.5, 0.8))
        rrect(c, 200, base - h, 200, h, 10); fs(c, NAVY, 6)
        show(c, t, 36.2, 300, base - 460, MM("R$ 12.000", 52, NAVY), anim="pop")
        text(c, "do seu bolso", 300, base + 45, 40, HAND, DGRAY)
    if t > 37.4:
        h = 22 * ease_out(prog(t, 37.4, 0.6))
        rrect(c, 520, base - h, 200, max(h, 4), 6); fs(c, GREEN, 5)
        show(c, t, 38.3, 620, base - 70, MM("R$ 612", 52, GREEN), anim="pop")
        text(c, "de juros", 620, base + 45, 40, HAND, DGRAY)
    line(c, 150, base, 780, base, 6)
    show(c, t, 41.0, CX, 1110, lambda c: hl(c, "\"investir não vale a pena\"", 0, 0, 50, PINKISH, RED), anim="stamp")
    other(c, t, 880, FY, 0.42, [(0, "stand"), (41.0, "shrug")], [(0, "neutral"), (41.0, "sad")], shirt=ORANGE, fid=2, look=-0.6)


def s05(c, t):  # 44.1 - 52.5  bola de neve
    floor(c)
    show(c, t, 44.2, CX, 250, lambda c: ribbon(c, "BOLA DE NEVE", LBLUE, 60), anim="stamp")
    x0, y0, x1, y1 = 120, 420, 960, 1150
    line(c, x0, y0, x1, y1, 6, INK)
    k = ease_io(prog(t, 45.0, 7.0))
    x = x0 + 60 + (x1 - x0 - 420) * k
    y = y0 + (y1 - y0) * ((x - x0) / (x1 - x0))
    r = 30 + 95 * k * k
    ang = (x - x0) / max(r, 1)
    cx_, cy_ = x + r * 0.656, y - r * 0.755
    circle(c, cx_, cy_, r); fs(c, SNOW, 6)
    for a in (0, 1.3, 2.6, 3.9, 5.2):
        circle(c, cx_ + r * 0.6 * math.cos(ang + a), cy_ + r * 0.6 * math.sin(ang + a), max(3, r * 0.06)); fs(c, LBLUE, 0)
    show(c, t, 47.1, 130, 960, L("no começo: pequena", 46, DGRAY), anim="up")
    show(c, t, 49.95, 130, 1040, L("a cada volta: mais neve", 44, NAVY, MARKER), anim="up")


def s06(c, t):  # 52.5 - 69.2  os dois motores
    floor(c)
    show(c, t, 52.6, CX, 250, lambda c: ribbon(c, "CHEGOU NOS R$ 100 MIL", NAVY, 54), anim="stamp")
    show(c, t, 54.2, CX, 410, MM("R$ 100.000", 100, NAVY), anim="stamp")
    show(c, t, 55.0, CX, 520, T("sozinhos, rendem", 48, DGRAY), anim="up")
    show(c, t, 56.5, CX, 620, MM("R$ 900/mês", 90, GREEN), anim="stamp")
    show(c, t, 58.4, CX, 720, T("quase o que você guarda", 46, DGRAY), anim="up")
    show(c, t, 60.4, CX, 830, lambda c: hl(c, "2 MOTORES", 0, 0, 62, LYELLOW), anim="stamp")
    show(c, t, 62.5, 140, 950, L("você: R$ 1.000", 54, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 64.5, 140, 1030, L("o dinheiro: R$ 900", 54, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 67.1, 140, 1110, L("2º bloco: 3,5 anos", 46, DGRAY), anim="up")
    hero_r(c, t, [(0, "present_l"), (60.4, "arms_up")], [(0, "neutral"), (60.4, "grin")])


def s07(c, t):  # 69.2 - 82.0  o ponto de virada
    floor(c)
    show(c, t, 69.3, CX, 250, lambda c: ribbon(c, "PONTO DE VIRADA", GOLD, 60), anim="stamp")
    if t > 70.6:
        contador(c, t, 70.8, 1.2, 100000, 112384, CX, 420, 100, NAVY)
    show(c, t, 72.9, CX, 540, T("o rendimento do mês passa de", 46, DGRAY), anim="up")
    show(c, t, 74.2, CX, 640, MM("R$ 1.000", 96, GREEN), anim="stamp")
    show(c, t, 76.1, CX, 780, lambda c: hl(c, "o dinheiro trabalha mais que você", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    show(c, t, 79.0, 300, 960, sc(calendar, "6,5", NAVY, 90), anim="pop")
    show(c, t, 80.6, 400, 950, L("anos guardando", 50, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 81.0, 400, 1020, L("R$ 1.000/mês", 44, DGRAY), anim="up")
    hero_r(c, t, [(0, "present_l"), (76.1, "finger_up")], [(0, "neutral"), (76.1, "confident")])


def s08(c, t):  # 82.0 - 96.2  até 1 milhão
    floor(c)
    show(c, t, 82.1, CX, 250, lambda c: ribbon(c, "E ATÉ 1 MILHÃO?", NAVY, 60), anim="stamp")
    show(c, t, 83.4, CX, 410, MM("R$ 1.000.000", 96, GREEN), anim="stamp")
    show(c, t, 84.3, CX, 520, T("uns 21 anos", 56, NAVY), anim="up")
    x0, w, y, h = 140, 760, 640, 110
    if t > 86.6:
        k1 = ease_out(prog(t, 86.6, 0.6))
        rrect(c, x0, y, w * 0.257 * k1, h, 10); fs(c, NAVY, 5)
        show(c, t, 87.2, x0, y + h + 50, L("R$ 257 mil do seu bolso", 44, NAVY, MARKER), anim="up")
    if t > 90.3:
        k2 = ease_out(prog(t, 90.3, 0.9))
        rrect(c, x0 + w * 0.257, y, w * 0.743 * k2, h, 10); fs(c, GREEN, 5)
        show(c, t, 91.2, x0, y + h + 110, L("R$ 743 mil de juros", 44, GREEN, MARKER), anim="up")
    show(c, t, 92.76, CX, 1000, lambda c: hl(c, "74% FOI O DINHEIRO TRABALHANDO", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    hero_r(c, t, [(0, "present_l"), (92.76, "arms_up")], [(0, "neutral"), (92.76, "grin")], s=0.38)


def s09(c, t):  # 96.2 - 101.3  recapitulando
    floor(c)
    show(c, t, 96.3, CX, 250, M("OS PRIMEIROS 100 MIL", 66, NAVY), anim="stamp")
    show(c, t, 97.4, CX, 330, M("SÃO OS MAIS DIFÍCEIS", 62, RED), anim="stamp")
    cores = (NAVY, LBLUE, GREEN, GOLD, GREEN)
    for i, (anos, rot) in enumerate(BLOCOS):
        barra(c, t, 96.5 + i * 0.35, 0.6, 470 + i * 125, anos, rot, 96.9 + i * 0.35, cores[i], "%dº R$ 100 mil" % (i + 1))
    show(c, t, 99.53, CX, 1130, lambda c: hl(c, "DEPOIS, O JOGO VIRA", 0, 0, 62, LYELLOW), anim="stamp")


def s10(c, t):  # 101.3 - fim  pergunta final
    floor(c)
    show(c, t, 101.4, CX, 330, M("QUANTO VOCÊ", 92, NAVY), anim="stamp")
    show(c, t, 101.9, CX, 440, M("CONSEGUE GUARDAR", 76, NAVY), anim="stamp")
    show(c, t, 102.7, CX, 550, M("POR MÊS?", 92, GREEN), anim="stamp")
    show(c, t, 103.71, CX, 700, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 104.4, CX, 800, T("que eu faço a conta", 52, DGRAY), anim="up")
    show(c, t, 101.5, 260, 1030, sc(piggy, GOLD, s=0.7), anim="pop")
    hero(c, t, 760, FY, 0.5, [(0, "present_l"), (103.71, "thumb")], [(0, "neutral"), (103.71, "grin")], look=-0.4)


SCENES = [
    (0.0, 10.0, s01), (10.0, 19.7, s02), (19.7, 29.0, s03), (29.0, 44.1, s04), (44.1, 52.5, s05),
    (52.5, 69.2, s06), (69.2, 82.0, s07), (82.0, 96.2, s08), (96.2, 101.3, s09), (101.3, 999.0, s10),
]
