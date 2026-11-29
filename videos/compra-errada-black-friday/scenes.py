"""Como lidar com compra errada (Black Friday)? Só TikTok: vertical 1080x1920, ~81,2 s, ESTILO CADERNO.
Termo de busca (lacuna do Search Insights): "como lidar com compra errada".
Ana (rosa) comprou pela internet e devolve em 7 dias; Bruno (verde) comprou na loja física e perde R$ 900. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)
PINKD = (0.85, 0.30, 0.52)
PINKL = (1, 0.85, 0.92)

SFX = [(12.49, "tum"), (32.98, "soft_ding"), (50.77, "tum"), (68.02, "soft_ding")]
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


def ana(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", 0.4)
    other(c, t, x, FY, s, poses, exprs, shirt=PINK, fid=4, hair="long", **kw)


def bruno(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.4)
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def nome(c, x, s, col):
    text(c, s, x, FY + 60, 46, MARKER, col)


def loja(c):
    """fachada de loja, centrada em (0,0), ~260 x 250"""
    rrect(c, -130, -60, 260, 190, 8); fs(c, WHITE, 6)
    for i in range(6):
        c.rectangle(-140 + i * 47, -120, 47, 60)
        fs(c, RED if i % 2 == 0 else WHITE, 4)
    rrect(c, -30, 30, 60, 100, 4); fs(c, LBLUE, 5)
    rrect(c, -110, -30, 60, 60, 4); fs(c, LBLUE, 4)
    rrect(c, 50, -30, 60, 60, 4); fs(c, LBLUE, 4)
    text(c, "LOJA", 0, -165, 46, MARKER, INK)


def celular(c):
    phone(c, NAVY)


def caixa(c):
    package(c, "")


# ======================================================================= CENAS
def s01(c, t):  # 0 - 14.5  gancho: o preço do celular subindo no quadro 0
    floor(c)
    show(c, t, -1.0, CX, 230, M("COMO LIDAR COM", 64, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 320, lambda c: hl(c, "COMPRA ERRADA?", 0, 0, 70, PINKISH, RED), anim="stamp")
    show(c, t, -1.0, 400, 560, sc(celular, s=1.1), anim="pop")
    contador(c, t, 0.0, 5.3, 0, 3000, 680, 520, 80, INK)
    show(c, t, 5.6, 680, 610, lambda c: hl(c, "BLACK FRIDAY", 0, 0, 44, INK, YELLOW), anim="stamp")
    show(c, t, 6.6, 680, 690, MM("em 12x", 54, NAVY), anim="stamp")
    show(c, t, 9.04, CX, 840, lambda c: hl(c, "um perdeu R$ 0", 0, 0, 52, LGREEN, GREEN), anim="stamp")
    show(c, t, 10.23, CX, 930, lambda c: hl(c, "o outro, quase R$ 1.000", 0, 0, 52, PINKISH, RED), anim="stamp")
    show(c, t, 12.49, CX, 1020, M("QUAL A DIFERENÇA?", 52, NAVY), anim="stamp")
    show(c, t, 12.7, CX, 1170, sc(qmark, 80, RED), anim="pop")
    ana(c, t, 150, 0.5, [(0, "stand"), (7.64, "head")], [(0, "happy"), (7.64, "worried")])
    bruno(c, t, 880, 0.5, [(0, "stand"), (7.64, "head")], [(0, "happy"), (7.64, "worried")])
    if t > 2.3:
        nome(c, 150, "ANA", PINKD); nome(c, 880, "BRUNO", GREEN)


def s02(c, t):  # 14.5 - 28.5  Ana comprou pela internet: a regra dos 7 dias
    floor(c)
    show(c, t, 14.6, CX, 250, lambda c: ribbon(c, "ANA: PELA INTERNET", PINKD, 58), anim="stamp")
    show(c, t, 16.6, 220, 470, sc(caixa, s=0.8), anim="drop")
    show(c, t, 17.2, 400, 430, L("chegou na terça", 48, NAVY), anim="left", d=0.3)
    show(c, t, 18.4, 400, 510, L("desistiu no sábado", 48, PINKD, MARKER), anim="left", d=0.3)
    show(c, t, 20.5, CX, 680, lambda c: hl(c, "7 DIAS CORRIDOS", 0, 0, 74, LYELLOW), anim="stamp")
    show(c, t, 21.8, CX, 780, T("contados do dia em que chega", 46, DGRAY), anim="up")
    show(c, t, 24.9, CX, 860, T("compra fora da loja:", 46, INK), anim="up")
    show(c, t, 25.3, CX, 920, T("internet, app, telefone", 42, DGRAY), anim="up")
    show(c, t, 26.7, CX, 1030, lambda c: hl(c, "sem explicar nada", 0, 0, 50, PINKL, PINKD), anim="stamp")
    ana(c, t, 870, 0.45, [(0, "think_l"), (18.4, "shrug"), (20.5, "present_l")], [(0, "think"), (18.4, "worried"), (20.5, "happy")], look=-0.6)


def s03(c, t):  # 28.5 - 34.3  devolveu: frete e estorno, perda zero
    floor(c)
    show(c, t, 28.6, CX, 250, lambda c: ribbon(c, "ANA DEVOLVEU", PINKD, 60), anim="stamp")
    x = 230 + 200 * ease_io(prog(t, 28.9, 1.2))
    show(c, t, 28.7, x, 470, sc(caixa, s=0.8), anim="pop")
    for i, (t0, s) in enumerate(((30.1, "frete: a loja paga"), (31.2, "estorno no cartão"))):
        y = 660 + i * 100
        show(c, t, t0, 200, y, sc(check_icon, 36), anim="pop")
        show(c, t, t0 + 0.1, 260, y, L(s, 54, INK, MARKER), anim="left", d=0.3)
    show(c, t, 32.98, CX, 920, T("perda:", 54, DGRAY), anim="up")
    show(c, t, 33.2, CX, 1040, MM("R$ 0", 130, GREEN), anim="stamp")
    ana(c, t, 860, 0.45, [(0, "present_l"), (32.98, "arms_up")], [(0, "happy"), (32.98, "grin")], look=-0.6)


def s04(c, t):  # 34.3 - 50.6  Bruno comprou na loja física
    floor(c)
    show(c, t, 34.4, CX, 250, lambda c: ribbon(c, "BRUNO: LOJA FÍSICA", GREEN, 58), anim="stamp")
    show(c, t, 34.9, 220, 520, sc(loja, s=0.8), anim="pop")
    show(c, t, 36.5, 390, 430, L("na loja, esse direito", 42, DGRAY), anim="up")
    show(c, t, 37.5, 390, 500, L("NÃO EXISTE", 64, RED, MARKER), anim="left", d=0.3)
    show(c, t, 39.0, 390, 590, L("troca só se:", 42, DGRAY), anim="up")
    show(c, t, 40.0, 390, 650, L("• tiver defeito", 42, INK), anim="up")
    show(c, t, 41.3, 390, 705, L("• a loja oferecer", 42, INK), anim="up")
    show(c, t, 43.9, 120, 830, L("vendeu usado:", 46, DGRAY), anim="up")
    show(c, t, 45.2, 430, 830, L("R$ 2.100", 62, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 46.9, 120, 940, L("mas o cartão continua:", 46, DGRAY), anim="up")
    show(c, t, 47.7, 120, 1030, L("12x R$ 250", 72, RED, MARKER), anim="left", d=0.3)
    bruno(c, t, 860, 0.45, [(0, "stand"), (37.5, "head"), (43.9, "shrug")], [(0, "neutral"), (37.5, "shocked"), (43.9, "sad")], look=-0.6)


def s05(c, t):  # 50.6 - 57.2  a perda do Bruno em horas de trabalho
    floor(c)
    show(c, t, 50.7, CX, 330, T("perda do Bruno:", 60, DGRAY), anim="up")
    if t > 50.6:
        contador(c, t, 50.77, 1.4, 0, 900, CX, 480, 140, RED)
    show(c, t, 53.0, 250, 760, sc(clock, t), anim="pop")
    show(c, t, 54.5, 360, 730, L("= 122 horas", 70, RED, MARKER), anim="left", d=0.3)
    show(c, t, 55.6, 360, 810, L("de trabalho no mínimo", 44, DGRAY), anim="up")
    bruno(c, t, CX, 0.55, [(0, "head")], [(0, "desperate")], look=0)


def s06(c, t):  # 57.2 - 71.0  o que fazer agora
    floor(c)
    show(c, t, 57.3, CX, 250, lambda c: ribbon(c, "COMPROU ONLINE?", NAVY, 60), anim="stamp")
    passos = ((61.1, "olha a data da entrega"), (62.9, "passou de 7 dias? não?"), (64.8, "pede a devolução por escrito"), (66.6, "guarda o protocolo"))
    for i, (t0, s) in enumerate(passos):
        y = 420 + i * 100
        show(c, t, t0, 120, y, MM(str(i + 1), 60, GOLD), anim="pop")
        show(c, t, t0 + 0.1, 180, y, L(s, 48, INK, MARKER), anim="left", d=0.3)
    show(c, t, 68.02, CX, 900, lambda c: hl(c, "caixa aberta? o estorno", 0, 0, 52, LGREEN, GREEN), anim="stamp")
    show(c, t, 69.5, CX, 980, lambda c: hl(c, "é obrigatório", 0, 0, 60, LGREEN, GREEN), anim="stamp")
    show(c, t, 70.0, CX, 1060, T("(sem uso abusivo)", 38, DGRAY), anim="up")
    hero(c, t, 860, FY, 0.4, [(0, "present_l"), (68.02, "thumb")], [(0, "neutral"), (68.02, "happy")], look=-0.6)


def s07(c, t):  # 71.0 - 78.1  a regra das 24 horas
    floor(c)
    show(c, t, 71.1, CX, 330, M("DA PRÓXIMA VEZ", 76, NAVY), anim="stamp")
    show(c, t, 73.3, 330, 600, sc(clock, t), anim="pop")
    show(c, t, 73.6, 450, 560, L("espera", 54, DGRAY), anim="up")
    show(c, t, 73.9, 450, 650, L("24 HORAS", 80, RED, MARKER), anim="left", d=0.3)
    show(c, t, 75.2, CX, 820, T("se ainda quiser no outro dia...", 48, DGRAY), anim="up")
    show(c, t, 77.0, CX, 930, lambda c: hl(c, "AÍ COMPRA", 0, 0, 70, LYELLOW), anim="stamp")
    hero(c, t, 820, FY, 0.45, [(0, "finger_up")], [(0, "confident")], look=-0.5)


def s08(c, t):  # 78.1 - fim  pergunta final
    floor(c)
    show(c, t, 78.2, CX, 330, M("JÁ SE ARREPENDEU", 82, NAVY), anim="stamp")
    show(c, t, 78.7, CX, 440, M("DE ALGUMA COMPRA?", 76, RED), anim="stamp")
    show(c, t, 80.2, CX, 600, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 78.3, CX, 880, sc(caixa, s=0.8), anim="pop")
    ana(c, t, 230, 0.55, [(0, "think")], [(0, "think")]); nome(c, 230, "ANA", PINKD)
    bruno(c, t, 810, 0.55, [(0, "shrug")], [(0, "sad")]); nome(c, 810, "BRUNO", GREEN)


SCENES = [
    (0.0, 14.5, s01), (14.5, 28.5, s02), (28.5, 34.3, s03), (34.3, 50.6, s04), (50.6, 57.2, s05),
    (57.2, 71.0, s06), (71.0, 78.1, s07), (78.1, 999.0, s08),
]
