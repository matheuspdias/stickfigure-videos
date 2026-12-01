"""2ª parcela do 13º 2026: quanto cai de verdade. Só TikTok: vertical 1080x1920, ~64,7 s, ESTILO CADERNO.
Lucas (laranja) ganha R$ 3 mil e esperava mais R$ 1.500. Contas em contas.py.
Layout: título y~250, palco y 360-1290 (pés em 1280), legendas y~1400-1460, nada abaixo de 1500 nem em x > 930."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(9.3, "tum"), (26.5, "tum"), (32.4, "tum"), (43.8, "soft_ding")]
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


def nome(c, x):
    text(c, "LUCAS", x, FY + 60, 46, MARKER, ORANGE)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 12.1  gancho
    floor(c)
    show(c, t, -1.0, CX, 230, M("2ª PARCELA DO 13º", 70, NAVY), anim="stamp")
    show(c, t, -1.0, CX, 320, lambda c: hl(c, "salário de R$ 3.000", 0, 0, 52, LYELLOW), anim="stamp")
    show(c, t, -1.0, 300, 450, T("1ª parcela:", 50, DGRAY), anim="up")
    contador(c, t, 0.0, 4.8, 0, 1500, 300, 550, 90, GREEN)
    show(c, t, 6.4, 740, 450, T("2ª parcela:", 50, DGRAY), anim="up")
    show(c, t, 7.6, 740, 550, MM("R$ 1.500?", 86, LGRAY), anim="stamp")
    show(c, t, 6.6, 740, 640, T("(já gastou contando)", 40, DGRAY), anim="up")
    show(c, t, 9.3, CX, 800, lambda c: hl(c, "QUANTO VAI CAIR?", 0, 0, 68, PINKISH, RED), anim="stamp")
    show(c, t, 9.5, CX, 940, sc(qmark, 90, RED), anim="pop")
    show(c, t, 10.82, CX, 1080, lambda c: hl(c, "faz a conta comigo", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    lucas(c, t, 200, 0.5, [(0, "thumb"), (9.3, "think")], [(0, "grin"), (9.3, "think")], look=0.3)
    nome(c, 200)


def s02(c, t):  # 12.1 - 17.5  a 1ª parcela veio cheia
    floor(c)
    show(c, t, 12.2, CX, 250, lambda c: ribbon(c, "1ª PARCELA", GREEN, 60), anim="stamp")
    show(c, t, 13.3, CX, 430, T("metade do salário", 56, INK), anim="up")
    show(c, t, 14.6, 260, 560, sc(check_icon, 40), anim="pop")
    show(c, t, 14.7, 320, 560, L("sem desconto nenhum", 54, GREEN, MARKER), anim="left", d=0.3)
    show(c, t, 16.4, CX, 740, MM("R$ 1.500", 120, GREEN), anim="stamp")
    show(c, t, 16.7, CX, 850, T("veio cheia", 50, DGRAY), anim="up")
    lucas(c, t, 860, 0.45, [(0, "arms_up")], [(0, "grin")], look=-0.6)


def s03(c, t):  # 17.5 - 30.0  o INSS do 13º inteiro sai na 2ª
    floor(c)
    show(c, t, 17.6, CX, 250, lambda c: ribbon(c, "2ª PARCELA", RED, 60), anim="stamp")
    show(c, t, 17.9, CX, 420, T("o INSS do 13º inteiro", 56, INK), anim="up")
    show(c, t, 20.6, CX, 510, lambda c: hl(c, "não sumiu", 0, 0, 56, PINKISH, RED), anim="stamp")
    show(c, t, 21.7, CX, 620, T("sai todo de uma vez, aqui", 50, DGRAY), anim="up")
    show(c, t, 25.3, CX, 760, T("sobre R$ 3.000:", 52, INK), anim="up")
    show(c, t, 26.5, CX, 880, MM("- R$ 248,60", 110, RED), anim="stamp")
    lucas(c, t, 860, 0.45, [(0, "stand"), (26.5, "head")], [(0, "neutral"), (26.5, "shocked")], look=-0.6)


def s04(c, t):  # 30.0 - 38.4  o que cai de verdade
    floor(c)
    show(c, t, 30.1, CX, 250, lambda c: ribbon(c, "VEM COM", NAVY, 60), anim="stamp")
    show(c, t, 30.4, CX, 420, T("R$ 1.500 - R$ 248,60", 58, DGRAY), anim="up")
    show(c, t, 32.4, CX, 580, MM("R$ 1.251,40", 120, NAVY), anim="stamp")
    show(c, t, 35.3, CX, 740, lambda c: hl(c, "quase R$ 250 a menos", 0, 0, 62, PINKISH, RED), anim="stamp")
    show(c, t, 36.9, CX, 840, T("do que ele esperava", 50, DGRAY), anim="up")
    lucas(c, t, CX, 0.5, [(0, "shrug"), (35.3, "head")], [(0, "worried"), (35.3, "desperate")], look=0)


def s05(c, t):  # 38.4 - 46.4  e o IR?
    floor(c)
    show(c, t, 38.5, CX, 250, lambda c: ribbon(c, "E O IMPOSTO DE RENDA?", NAVY, 56), anim="stamp")
    show(c, t, 40.0, CX, 420, T("desde 2026:", 54, DGRAY), anim="up")
    show(c, t, 41.7, CX, 540, MM("até R$ 5 mil/mês", 90, NAVY), anim="stamp")
    show(c, t, 43.8, CX, 670, lambda c: hl(c, "ISENTO", 0, 0, 90, LGREEN, GREEN), anim="stamp")
    show(c, t, 44.5, 300, 820, sc(check_icon, 40), anim="pop")
    show(c, t, 44.6, 360, 820, L("inclusive no 13º", 56, GREEN, MARKER), anim="left", d=0.3)
    hero(c, t, 860, FY, 0.42, [(0, "present_l"), (43.8, "thumb")], [(0, "neutral"), (43.8, "happy")], look=-0.6)


def s06(c, t):  # 46.4 - 54.0  tabela
    floor(c)
    show(c, t, 46.5, CX, 250, lambda c: ribbon(c, "2ª PARCELA POR SALÁRIO", NAVY, 54), anim="stamp")
    show(c, t, 46.6, 160, 400, L("salário", 44, DGRAY), anim="up")
    show(c, t, 46.6, 600, 400, L("2ª parcela", 44, DGRAY), anim="up")
    linhas = ((47.4, 48.2, "R$ 1.621", "R$ 688,92"), (51.1, 52.3, "R$ 2.000", "R$ 844,31"), (51.4, 52.6, "R$ 3.000", "R$ 1.251,40"))
    for i, (t0, t1, a, b) in enumerate(linhas):
        y = 510 + i * 120
        show(c, t, t0, 160, y, L(a, 62, INK, MARKER), anim="left", d=0.3)
        show(c, t, t1, 600, y, L(b, 62, GREEN, MARKER), anim="left", d=0.3)
        line(c, 150, y + 55, 930, y + 55, 3, LGRAY)
    show(c, t, 53.0, CX, 920, T("12 meses trabalhados, salário fixo", 40, DGRAY), anim="up")


def s07(c, t):  # 54.0 - 62.6  o prazo
    floor(c)
    show(c, t, 54.1, CX, 250, lambda c: ribbon(c, "O PRAZO", NAVY, 60), anim="stamp")
    show(c, t, 55.5, 300, 520, sc(calendar, "20", LGRAY, 110), anim="pop")
    show(c, t, 55.8, 300, 680, T("a lei: 20/12", 46, DGRAY), anim="up")
    show(c, t, 58.6, 300, 750, MM("domingo", 54, RED), anim="stamp")
    show(c, t, 60.4, 740, 520, sc(calendar, "18", GREEN, 110), anim="pop")
    show(c, t, 60.7, 740, 680, MM("sexta, 18/12", 52, GREEN), anim="stamp")
    if t > 60.0:
        k = ease_out(prog(t, 60.0, 0.5))
        arrow(c, 400, 520, 400 + 230 * k, 520, NAVY, 8, 0.0)
    show(c, t, 61.6, CX, 880, lambda c: hl(c, "a empresa paga até lá", 0, 0, 54, LYELLOW), anim="stamp")


def s08(c, t):  # 62.6 - fim
    floor(c)
    show(c, t, 62.7, CX, 360, M("QUANTO VAI CAIR", 88, NAVY), anim="stamp")
    show(c, t, 63.2, CX, 470, M("O SEU?", 100, GREEN), anim="stamp")
    show(c, t, 63.72, CX, 630, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    lucas(c, t, 300, 0.55, [(0, "think")], [(0, "think")], look=0.4); nome(c, 300)
    hero(c, t, 760, FY, 0.5, [(0, "thumb")], [(0, "grin")], look=-0.4)


SCENES = [
    (0.0, 12.1, s01), (12.1, 17.5, s02), (17.5, 30.0, s03), (30.0, 38.4, s04), (38.4, 46.4, s05),
    (46.4, 54.0, s06), (54.0, 62.6, s07), (62.6, 999.0, s08),
]
