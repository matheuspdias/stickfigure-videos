"""Quanto a revenda paga no seu carro? Só TikTok: vertical 1080x1920, ~70,3 s, ESTILO CADERNO.
Lacuna do Search Insights: "informações sobre revendas de automóveis".
Ana (rosa) vende o carro de R$ 60 mil na FIPE para uma loja; Bruno (verde) vende para particular. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)
PINKD = (0.85, 0.30, 0.52)
PINKL = (1, 0.85, 0.92)

CUT, D = 20.85, 5.12   # frase nova ("se o vendedor perceber que você tem pressa...") encaixada em 20,85 s
D2 = 0.90              # "Diferença: de nove a dezessete mil reais" substituiu "quase nove mil" (0,9 s mais longa)
SFX = [(10.54, "tum"), (17.66, "tum"), (49.75, "soft_ding"), (50.23 + D + D2, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def brlk(v):
    return "R$ %d mil" % int(round(v / 1000))


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=brlk):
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
    """fachada de revenda, centrada em (0,0), ~260 x 250"""
    rrect(c, -130, -60, 260, 190, 8); fs(c, WHITE, 6)
    for i in range(6):
        c.rectangle(-140 + i * 47, -120, 47, 60)
        fs(c, NAVY if i % 2 == 0 else WHITE, 4)
    rrect(c, -110, -30, 220, 120, 6); fs(c, LBLUE, 5)
    text(c, "REVENDA", 0, -165, 44, MARKER, INK)


def carro(c):
    car(c, LBLUE)


def celular(c):
    phone(c, NAVY)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 13.5  gancho: a FIPE subindo no quadro 0
    floor(c)
    show(c, t, -1.0, CX, 230, M("QUANTO A REVENDA", 64, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 320, lambda c: hl(c, "PAGA NO SEU CARRO?", 0, 0, 62, LYELLOW), anim="stamp")
    show(c, t, -1.0, CX, 520, sc(carro, s=0.8), anim="pop")
    contador(c, t, 0.0, 6.6, 0, 60000, CX, 680, 90, INK)
    show(c, t, 6.3, CX, 760, T("na tabela Fipe", 46, DGRAY), anim="up")
    show(c, t, 7.6, 250, 870, lambda c: hl(c, "LOJA", 0, 0, 56, PINKL, PINKD), anim="stamp")
    show(c, t, 9.6, 790, 870, lambda c: hl(c, "PARTICULAR", 0, 0, 52, LGREEN, GREEN), anim="stamp")
    show(c, t, 10.54, CX, 990, M("QUEM SAIU COM MAIS?", 52, NAVY), anim="stamp")
    show(c, t, 10.8, CX, 1150, sc(qmark, 80, RED), anim="pop")
    ana(c, t, 150, 0.5, [(0, "stand"), (7.6, "thumb"), (10.54, "think")], [(0, "neutral"), (7.6, "happy"), (10.54, "think")])
    bruno(c, t, 880, 0.5, [(0, "stand"), (9.6, "thumb"), (10.54, "think_l")], [(0, "neutral"), (9.6, "happy"), (10.54, "think")])
    if t > 2.9:
        nome(c, 150, "ANA", PINKD); nome(c, 880, "BRUNO", GREEN)


def s02(c, t):  # 13.5 - 28.7+D  Ana vende para a revenda (com a frase nova da proposta agressiva)
    def k(x):
        return x if x < CUT else x + D
    floor(c)
    show(c, t, 13.6, CX, 250, lambda c: ribbon(c, "ANA: REVENDA", PINKD, 60), anim="stamp")
    show(c, t, 13.9, 220, 530, sc(loja, s=0.8), anim="pop")
    show(c, t, 15.6, 400, 440, L("avaliou em 10 min", 46, DGRAY), anim="up")
    show(c, t, 17.0, 400, 510, L("ofereceu:", 46, DGRAY), anim="up")
    show(c, t, 17.66, 400, 600, L("R$ 48 mil", 80, RED, MARKER), anim="left", d=0.3)
    show(c, t, 19.2, 640, 690, lambda c: hl(c, "~80% da Fipe", 0, 0, 48, PINKISH, RED), anim="stamp")
    show(c, t, 22.6, 120, 790, L("viu que tem pressa?", 46, DGRAY), anim="up")
    show(c, t, 24.6, 520, 790, L("até R$ 40 mil", 60, RED, MARKER), anim="left", d=0.3)
    show(c, t, k(21.3), 120, 890, L("a loja precisa:", 46, INK, MARKER), anim="up")
    for i, (t0, s) in enumerate(((22.6, "revisar o carro"), (24.0, "deixar no pátio"), (25.7, "ter lucro"))):
        show(c, t, k(t0), 140, 960 + i * 60, L("• " + s, 44, DGRAY), anim="up")
    show(c, t, k(26.6), 560, 1030, sc(check_icon, 36), anim="pop")
    show(c, t, k(26.8), 610, 1030, L("dinheiro na hora", 44, GREEN, MARKER), anim="left", d=0.3)
    ana(c, t, 870, 0.45, [(0, "stand"), (17.66, "shrug"), (24.6, "head"), (k(26.6), "thumb")], [(0, "neutral"), (17.66, "worried"), (24.6, "shocked"), (k(26.6), "happy")], look=-0.6)


def s03(c, t):  # 28.7 - 43.3  Bruno vende para particular
    floor(c)
    show(c, t, 28.8, CX, 250, lambda c: ribbon(c, "BRUNO: PARTICULAR", GREEN, 58), anim="stamp")
    show(c, t, 29.2, 200, 500, sc(celular, s=0.9), anim="pop")
    show(c, t, 29.5, 330, 430, L("anunciou por", 44, DGRAY), anim="up")
    show(c, t, 30.6, 330, 510, L("R$ 58 mil", 70, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, 32.1, 330, 580, L("+ mensagens", 42, DGRAY), anim="up")
    show(c, t, 33.4, 330, 630, L("+ visitas no fim de semana", 42, DGRAY), anim="up")
    show(c, t, 35.9, 200, 780, sc(calendar, "30", NAVY, 80), anim="pop")
    show(c, t, 36.0, 310, 760, L("1 mês depois,", 44, DGRAY), anim="up")
    show(c, t, 36.6, 310, 830, L("vendeu: R$ 57 mil", 58, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 38.4, 310, 910, L("- R$ 100 de anúncio", 44, RED), anim="up")
    show(c, t, 40.4, CX, 1030, T("ficou com", 46, DGRAY), anim="up")
    show(c, t, 41.0, CX, 1110, MM("R$ 56.900", 86, GREEN), anim="stamp")
    bruno(c, t, 870, 0.45, [(0, "stand"), (32.1, "think_l"), (36.6, "arms_up")], [(0, "neutral"), (32.1, "think"), (36.6, "grin")], look=-0.6)


def s04(c, t):  # 43.3 - 47.9+D2 (tempo antes do deslocamento D)  as duas barras
    floor(c)
    show(c, t, 43.4, CX, 250, lambda c: ribbon(c, "O MESMO CARRO", NAVY, 60), anim="stamp")
    base, scl = 1000, 9.0 / 1000
    for t0, x, v, col, lab, txt in ((43.5, 330, 48000, PINKD, "LOJA", "R$ 40 a 48 mil"), (43.9, 710, 56900, GREEN, "PARTICULAR", "R$ 56,9 mil")):
        if t > t0:
            h = v * scl * ease_out(prog(t, t0, 0.7))
            rrect(c, x - 110, base - h, 220, h, 12); fs(c, col, 6)
            show(c, t, t0 + 0.7, x, base - v * scl - 45, MM(txt, 48, INK), anim="pop")
            text(c, lab, x, base + 50, 44, MARKER, col)
    if t > 44.6:   # a faixa que a loja tira quando vê pressa (de 48 até 40 mil)
        k = ease_out(prog(t, 44.6, 0.6))
        y0 = base - 48000 * scl
        c.rectangle(224, y0 + 3, 212, 8000 * scl * k); rgb(c, PINKL); c.fill()
        line(c, 220, y0 + 8000 * scl, 440, y0 + 8000 * scl, 5, RED)
    line(c, 160, base, 860, base, 6)
    show(c, t, 44.6, CX, 1130, lambda c: hl(c, "DE R$ 9 A 17 MIL", 0, 0, 62, LGREEN, GREEN), anim="stamp")
    show(c, t, 46.2 + D2, CX, 1220, T("é o preço da pressa", 48, DGRAY), anim="up")


def s05(c, t):  # 47.9 - 59.0  o detalhe: golpe do falso intermediário
    floor(c)
    show(c, t, 47.95, CX, 250, lambda c: ribbon(c, "TEM UM DETALHE", RED, 60), anim="stamp")
    show(c, t, 49.1, CX, 410, T("vender pra particular tem", 48, INK), anim="up")
    show(c, t, 50.23, CX, 510, MM("GOLPE", 110, RED), anim="stamp")
    show(c, t, 51.1, 220, 660, sc(x_icon, 40), anim="pop")
    show(c, t, 51.3, 280, 660, L("falso intermediário", 54, RED, MARKER), anim="left", d=0.3)
    show(c, t, 53.6, CX, 800, lambda c: hl(c, "REGRA DE OURO", 0, 0, 60, LYELLOW), anim="stamp")
    show(c, t, 54.7, CX, 900, T("só entrega o carro e assina", 46, INK), anim="up")
    show(c, t, 57.0, CX, 990, lambda c: hl(c, "com o dinheiro NA CONTA", 0, 0, 52, LGREEN, GREEN), anim="stamp")
    bruno(c, t, 860, 0.45, [(0, "stand"), (50.23, "head"), (53.6, "finger_up")], [(0, "neutral"), (50.23, "shocked"), (53.6, "confident")], look=-0.6)


def s06(c, t):  # 59.0 - 66.2  cuidado com o "100% da Fipe" na troca
    floor(c)
    show(c, t, 59.1, CX, 250, lambda c: ribbon(c, "CUIDADO NA TROCA", NAVY, 60), anim="stamp")
    show(c, t, 60.6, CX, 430, lambda c: hl(c, "\"PAGAMOS 100% DA FIPE\"", 0, 0, 54, LYELLOW), anim="stamp")
    show(c, t, 61.8, 300, 650, sc(carro, s=0.6), anim="pop")
    show(c, t, 63.2, 300, 800, T("carro novo:", 46, DGRAY), anim="up")
    show(c, t, 64.4, 600, 640, MM("desconto", 60, INK), anim="stamp")
    if t > 65.5:
        k = ease_out(prog(t, 65.5, 0.4))
        line(c, 470, 640, 470 + 260 * k, 640, 10, RED)
    show(c, t, 65.6, 600, 740, MM("SUMIU", 70, RED), anim="stamp")
    hero(c, t, 860, FY, 0.42, [(0, "present_l"), (65.6, "head")], [(0, "neutral"), (65.6, "worried")], look=-0.6)


def s07(c, t):  # 66.2 - fim  pergunta final
    floor(c)
    show(c, t, 66.3, CX, 330, M("VOCÊ VENDERIA", 86, NAVY), anim="stamp")
    show(c, t, 67.4, CX, 440, M("PRA LOJA", 80, PINKD), anim="stamp")
    show(c, t, 68.0, CX, 540, M("OU PARTICULAR?", 80, GREEN), anim="stamp")
    show(c, t, 69.22, CX, 690, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")
    show(c, t, 66.4, CX, 920, sc(carro, s=0.7), anim="pop")
    ana(c, t, 170, 0.55, [(0, "think")], [(0, "think")]); nome(c, 170, "ANA", PINKD)
    bruno(c, t, 870, 0.55, [(0, "thumb")], [(0, "grin")]); nome(c, 870, "BRUNO", GREEN)


_SCENES = [(28.7, 43.3, s03), (43.3, 47.9 + D2, s04)]
_DEPOIS = [(47.9, 59.0, s05), (59.0, 66.2, s06), (66.2, 999.0, s07)]   # deslocadas por D + D2


def _desloca(fn):
    return lambda c, t: fn(c, t - D)


def _desloca2(fn):
    return lambda c, t: fn(c, t - D - D2)


SCENES = ([(0.0, 13.5, s01), (13.5, 28.7 + D, s02)]
          + [(a + D, b + D, _desloca(fn)) for a, b, fn in _SCENES]
          + [(a + D + D2, b + D + D2 if b < 900 else b, _desloca2(fn)) for a, b, fn in _DEPOIS])
