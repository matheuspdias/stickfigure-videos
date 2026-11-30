"""Como calcular o valor da conta de luz (ar-condicionado)? Só TikTok: vertical 1080x1920, ~73,5 s, ESTILO CADERNO.
Lacuna do Search Insights (Educação): "como calcular o valor da conta".
Lucas (laranja) tem ar comum de 12.000 BTUs; Bruno (verde) tem inverter. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)
ICE = (0.55, 0.80, 0.95)

SFX = [(5.33, "tum"), (36.0, "tum"), (51.1, "soft_ding"), (57.5, "tum")]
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


def bruno(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.5)
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def nome(c, x, s, col):
    text(c, s, x, FY + 60, 46, MARKER, col)


def ar(c, tt=0.0, label=None):
    """ar-condicionado split, centrado em (0,0), ~300 x 110, com vento saindo"""
    rrect(c, -150, -55, 300, 110, 22); fs(c, WHITE, 6)
    rrect(c, -120, 15, 240, 18, 6); fs(c, LGRAY, 4)
    circle(c, 115, -25, 7); fs(c, GREEN, 3)
    if label:
        text(c, label, -40, -18, 30, MARKER, NAVY)
    for i in range(3):
        ph = (tt * 1.2 + i / 3.0) % 1.0
        y = 70 + ph * 70
        a = 1 - ph
        c.save(); c.set_source_rgba(ICE[0], ICE[1], ICE[2], a); c.set_line_width(6)
        c.move_to(-90 + i * 60, y); c.curve_to(-70 + i * 60, y + 15, -50 + i * 60, y - 15, -30 + i * 60, y); c.stroke(); c.restore()


def conta(c, valor="R$ ???", destaque=False):
    """conta de luz em papel, centrada em (0,0), ~280 x 380"""
    rrect(c, -140, -190, 280, 380, 10); fs(c, WHITE, 6)
    c.rectangle(-140, -190, 280, 60); fs(c, YELLOW, 6)
    text(c, "CONTA DE LUZ", 0, -158, 34, MARKER, INK)
    for i in range(4):
        line(c, -110, -90 + i * 40, 60 - (i % 2) * 50, -90 + i * 40, 5, LGRAY)
    if destaque:
        rrect(c, -125, 55, 250, 50, 8); fs(c, LYELLOW, 0)
    text(c, "R$/kWh", -55, 80, 30, HAND, DGRAY)
    text(c, valor, 0, 150, 54, MARKER, RED)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 8.4  gancho: a conta subindo já no quadro 0
    floor(c)
    show(c, t, -1.0, CX, 230, M("COMO CALCULAR O VALOR", 58, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 315, lambda c: hl(c, "DA CONTA DE LUZ?", 0, 0, 66, LYELLOW), anim="stamp")
    v = 150 + 300 * ease_io(prog(t, 0.0, 5.2))
    val = reais(v) if t < 5.33 else "R$ ???"
    show(c, t, -1.0, 700, 640, lambda c: conta(c, val), anim="pop")
    show(c, t, 2.8, 290, 520, lambda c: ar(c, t), anim="drop")
    show(c, t, 5.33, CX, 930, lambda c: hl(c, "QUANTO A CONTA SUBIU?", 0, 0, 56, PINKISH, RED), anim="stamp")
    show(c, t, 7.38, 600, 1030, lambda c: hl(c, "faz a conta comigo", 0, 0, 48, LGREEN, GREEN), anim="stamp")
    lucas(c, t, 160, 0.5, [(0, "stand"), (2.8, "thumb"), (5.33, "think")], [(0, "neutral"), (2.8, "happy"), (5.33, "think")], look=0.3)
    if t > 2.5:
        nome(c, 160, "LUCAS", ORANGE)


def s02(c, t):  # 8.4 - 24.3  a fórmula
    floor(c)
    show(c, t, 8.5, CX, 250, lambda c: ribbon(c, "A CONTA É SIMPLES", NAVY, 58), anim="stamp")
    linhas = ((9.8, "potência (kW)", INK), (12.2, "× horas ligado", INK), (13.7, "× 30 dias", INK), (15.1, "= consumo em kWh", NAVY), (17.3, "× tarifa", RED))
    for i, (t0, s, col) in enumerate(linhas):
        show(c, t, t0, 140, 420 + i * 95, L(s, 62, col, MARKER), anim="left", d=0.3)
    show(c, t, 19.7, CX, 960, lambda c: hl(c, "~ R$ 1 por kWh", 0, 0, 66, LYELLOW), anim="stamp")
    show(c, t, 20.9, CX, 1050, T("média do Brasil, com imposto", 44, DGRAY), anim="up")
    hero(c, t, 860, FY, 0.42, [(0, "present_l"), (19.7, "finger_up")], [(0, "neutral"), (19.7, "confident")], look=-0.6)


def s03(c, t):  # 24.3 - 39.5  o ar comum do Lucas
    floor(c)
    show(c, t, 24.4, CX, 250, lambda c: ribbon(c, "LUCAS: AR COMUM", ORANGE, 58), anim="stamp")
    show(c, t, 24.6, 280, 450, lambda c: ar(c, t, "12.000"), anim="pop")
    show(c, t, 25.4, 280, 620, T("12.000 BTUs", 46, DGRAY), anim="up")
    show(c, t, 28.7, 520, 430, L("1,2 kW", 70, INK, MARKER), anim="left", d=0.3)
    show(c, t, 30.6, 520, 510, L("× 8 h", 56, INK, MARKER), anim="left", d=0.3)
    show(c, t, 32.0, 520, 585, L("× 30 noites", 56, INK, MARKER), anim="left", d=0.3)
    show(c, t, 33.3, CX, 760, MM("= 288 kWh", 76, NAVY), anim="stamp")
    show(c, t, 36.0, CX, 900, MM("+ R$ 288", 110, RED), anim="stamp")
    show(c, t, 38.9, CX, 1010, T("na conta, todo mês", 48, RED), anim="up")
    lucas(c, t, 860, 0.45, [(0, "thumb"), (36.0, "head")], [(0, "happy"), (36.0, "shocked")], look=-0.6)


def s04(c, t):  # 39.5 - 56.3  o inverter do Bruno
    floor(c)
    show(c, t, 39.6, CX, 250, lambda c: ribbon(c, "BRUNO: INVERTER", GREEN, 58), anim="stamp")
    show(c, t, 39.9, 280, 450, lambda c: ar(c, t, "INVERTER"), anim="pop")
    show(c, t, 42.8, 520, 420, L("depois que esfria,", 44, DGRAY), anim="up")
    show(c, t, 44.3, 520, 480, L("gasta bem menos", 44, DGRAY), anim="up")
    show(c, t, 45.7, 520, 560, L("~0,7 kW", 70, INK, MARKER), anim="left", d=0.3)
    show(c, t, 49.0, CX, 730, MM("R$ 168/mês", 96, GREEN), anim="stamp")
    show(c, t, 51.1, CX, 860, lambda c: hl(c, "R$ 120 a menos", 0, 0, 64, LGREEN, GREEN), anim="stamp")
    show(c, t, 53.1, CX, 970, T("em um ano:", 48, DGRAY), anim="up")
    if t > 53.3:
        contador(c, t, 53.5, 1.8, 0, 1440, CX, 1070, 90, GREEN)
    bruno(c, t, 860, 0.45, [(0, "stand"), (49.0, "thumb"), (53.5, "arms_up")], [(0, "neutral"), (49.0, "happy"), (53.5, "grin")], look=-0.6)


def s05(c, t):  # 56.3 - 63.1  pra comparar
    floor(c)
    show(c, t, 56.4, CX, 250, lambda c: ribbon(c, "POR MÊS", NAVY, 60), anim="stamp")
    x0, scl = 140, 620 / 288
    itens = ((56.5, "ar comum", 288, RED), (56.8, "ar inverter", 168, GREEN), (57.5, "chuveiro (4 pessoas)", 110, LBLUE), (61.5, "geladeira", 40, GOLD))
    for i, (t0, lab, v, col) in enumerate(itens):
        y = 450 + i * 190
        if t > t0:
            w = v * scl * ease_out(prog(t, t0, 0.8))
            text(c, lab, x0, y - 60, 46, MARKER, INK, align="l")
            rrect(c, x0, y - 30, max(w, 4), 64, 10); fs(c, col, 5)
            show(c, t, t0 + 0.8, x0 + v * scl + 20, y + 4, L("R$ %d" % v, 50, INK, MARKER), anim="pop")


def s06(c, t):  # 63.1 - 70.3  a sua tarifa está na conta
    floor(c)
    show(c, t, 63.2, CX, 250, lambda c: ribbon(c, "E A SUA TARIFA?", NAVY, 58), anim="stamp")
    show(c, t, 64.6, 330, 640, lambda c: conta(c, "R$ X,XX", t > 66.5), anim="pop")
    if t > 66.5:
        k = ease_out(prog(t, 66.5, 0.5))
        arrow(c, 640, 640, 640 - 160 * k, 720, RED, 8, 0.0)
    show(c, t, 66.5, 650, 600, L("olha aqui:", 46, RED, MARKER), anim="left", d=0.3)
    show(c, t, 67.8, CX, 940, T("+ a bandeira,", 50, INK), anim="up")
    show(c, t, 68.9, CX, 1010, T("que muda todo mês", 50, DGRAY), anim="up")
    hero(c, t, 860, FY, 0.42, [(0, "present_l"), (66.5, "point_l")], [(0, "neutral"), (66.5, "confident")], look=-0.6)


def s07(c, t):  # 70.3 - fim  pergunta final
    floor(c)
    show(c, t, 70.4, CX, 330, M("QUANTO VEIO", 90, NAVY), anim="stamp")
    show(c, t, 71.2, CX, 440, M("SUA CONTA DE LUZ?", 74, RED), anim="stamp")
    show(c, t, 72.57, CX, 600, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 70.5, CX, 860, lambda c: ar(c, t), anim="pop")
    lucas(c, t, 220, 0.55, [(0, "shrug")], [(0, "worried")], look=0.4); nome(c, 220, "LUCAS", ORANGE)
    bruno(c, t, 820, 0.55, [(0, "thumb")], [(0, "grin")]); nome(c, 820, "BRUNO", GREEN)


SCENES = [
    (0.0, 8.4, s01), (8.4, 24.3, s02), (24.3, 39.5, s03), (39.5, 56.3, s04), (56.3, 63.1, s05),
    (63.1, 70.3, s06), (70.3, 999.0, s07),
]
