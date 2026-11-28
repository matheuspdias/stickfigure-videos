"""PIX PARCELADO: quanto custa de verdade uma compra de R$ 1.000. Só TikTok: vertical 1080x1920, ~87 s, ESTILO CADERNO (palito).
Modelo de layout: videos/checklist-das-mei-dia-20/ (conta no topo, marcador, palco). Contas (contas.py): 12x de R$ 1.000 a 4% a.m. =
R$ 106,55 (R$ 1.278,63); 5% = R$ 112,83 (R$ 1.353,90); CET 8% = R$ 132,70 (R$ 1.592,34); R$ 900 (10% de desconto no Pix) a 5% =
R$ 101,54 (R$ 1.218,51) x cartão 12x sem juros R$ 1.000; rotativo ~15% a.m.
Layout: quadro da conta y 300-560; marcador y ~650; palco 740-1280 (pés em 1280); legendas ~1400-1460; nada em x > 930.
Quadro 0: a compra de R$ 1.000 no Pix já na tela e o "você devolve" contando."""
from engine import *  # noqa

VERTICAL = True

CX = 400
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(3.4, "tum"), (31.5, "tum"), (50.0, "tum"), (69.6, "tum"), (85.5, "soft_ding")]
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


# taxa ao mês mostrada no quadro: (início, texto, cor)
TAXAS = [(-9, "?", DGRAY), (23.7, "4%", NAVY), (26.3, "5%", NAVY), (30.0, "8%", RED), (34.3, "4%", NAVY), (40.3, "5%", NAVY),
         (45.5, "8%", RED), (50.0, "?", DGRAY), (57.9, "5%", NAVY), (61.5, "0%", GREEN), (66.2, "5%", NAVY)]


def quadro(c, t):
    show(c, t, -1.0, 540, 205, lambda c: ribbon(c, "PIX PARCELADO", NAVY, 54), anim="stamp", d=0.3)
    rrect(c, 60, 285, 900, 270, 24); fs(c, WHITE, 0)
    rrect(c, 60, 285, 900, 270, 24); c.set_line_width(4); rgb(c, LGRAY); c.stroke()
    # linha 1: a compra
    text(c, "compra:", 100, 365, 50, HAND, DGRAY, align="l")
    if t < 51.8:
        text(c, m("R$ 1.000"), 290, 372, 70, MARKER, NAVY, align="l")
    else:
        reais(c, t, 51.8, 1000, 900, 290, 372, 70, GREEN, d=1.6, align="l")
        show(c, t, 52.0, 760, 345, HL("-10% no Pix", 36, LGREEN, GREEN), anim="pop")
    text(c, "em 12x", 640, 372, 50, HAND, DGRAY, align="l") if t < 51.8 else None
    # linha 2: a taxa
    if 61.5 <= t < 66.2:
        text(c, "no cartão:", 100, 485, 50, HAND, DGRAY, align="l")
    else:
        text(c, "juros:", 100, 485, 50, HAND, DGRAY, align="l")
    cur = [x for x in TAXAS if x[0] <= t][-1]
    c.save(); k = max(0.05, ease_out_back(clamp01((t - cur[0]) / 0.35))) if cur[0] > 0 else 1.0
    c.translate(330, 470); c.scale(k, k)
    text(c, cur[1], 0, 22, 76, MARKER, cur[2], align="l")
    c.restore()
    text(c, "sem juros" if 61.5 <= t < 66.2 else "ao mês", 480, 485, 50, HAND, DGRAY, align="l")
    if 52.0 <= t < 69.6:
        pass
    if 30.0 <= t < 31.5 or 45.5 <= t < 50.0:
        show(c, t, 30.0 if t < 31.5 else 45.5, 790, 460, HL("CET", 40, PINKISH, RED), anim="pop")


def marcador(c, t):
    """quanto você devolve, que atravessa o vídeo"""
    text(c, "você devolve:", 80, 668, 50, HAND, DGRAY, align="l")
    X = 370
    if t < 3.4:
        reais(c, t, -0.6, 0, 1000, X, 672, 76, NAVY, d=2.4, align="l")
    elif t < 4.8:
        reais(c, t, 3.4, 1000, 1300, X, 672, 76, RED, d=0.8, align="l")
    elif t < 31.5:
        reais(c, t, 4.8, 1300, 1600, X, 672, 76, RED, d=0.8, pre="~R$ ", align="l")
    elif t < 38.0:
        text(c, m("R$ ?"), X, 672, 76, MARKER, DGRAY, align="l")
    elif t < 43.1:
        reais(c, t, 38.0, 1000, 1280, X, 672, 76, RED, d=0.8, align="l")
    elif t < 48.1:
        reais(c, t, 43.1, 1280, 1350, X, 672, 76, RED, d=0.6, align="l")
    elif t < 53.8:
        reais(c, t, 48.1, 1350, 1592, X, 672, 76, RED, d=0.8, align="l")
    elif t < 59.6:
        text(c, m("R$ 900?"), X, 672, 76, MARKER, GREEN, align="l")
    elif t < 64.9:
        reais(c, t, 59.6, 900, 1218, X, 672, 76, RED, d=0.8, align="l")
    elif t < 69.6:
        text(c, m("R$ 1.218"), X, 672, 76, MARKER, RED, align="l")
        show(c, t, 66.3, 800, 640, HL("+R$ 218", 40, PINKISH, RED), anim="pop")
    else:
        text(c, "olha o total", X, 672, 70, MARKER, GOLD, align="l") if t >= 81.6 else text(c, m("R$ ?"), X, 672, 76, MARKER, DGRAY, align="l")


def linha_conta(c, t, t0, t1, y, taxa, parc, total, col):
    show(c, t, t0, 70, y, L(taxa, 54, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, t0 + 1.0, 190, y, L("12 x " + parc, 48, INK, MARKER), anim="left", d=0.3)
    show(c, t, t1, 440, y, L("= " + total, 52, col, MARKER), anim="stamp", d=0.3)


# ======================================================================= PALCO (y 740-1280)
def palco(c, t):
    if t < 7.7:  # gancho
        show(c, t, -1.0, 170, 940, sc(phone, s=1.1), anim="pop")
        show(c, t, -0.8, 170, 940, sc(pix_tag, "PIX", GREEN, 40), anim="pop")
        show(c, t, 0.6, 330, 860, L("parcelado", 64, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 2.2, 330, 950, L("compra de R$ 1.000", 52, DGRAY), anim="left", d=0.3)
        show(c, t, 3.4, 300, 1080, L("R$ 1.300", 80, RED, MARKER), anim="stamp", d=0.3)
        show(c, t, 4.8, 300, 1180, L("ou quase R$ 1.600", 56, RED, MARKER), anim="left", d=0.3)
        hero(c, t, 860, FY, 0.9, [(0, "point_l"), (3.4, "head"), (6.6, "finger_up")], [(0, "think"), (3.4, "shocked"), (6.6, "confident")], look=-0.6)
    elif t < 18.5:  # o que é
        show(c, t, 9.5, 150, 880, sc(pos_machine, s=0.55), anim="pop")
        show(c, t, 9.8, 260, 870, L("loja recebe na hora", 44, GREEN, MARKER), anim="left", d=0.3)
        show(c, t, 11.5, 150, 1040, sc(bank, s=0.5), anim="pop")
        show(c, t, 11.7, 260, 1010, L("quem paga é o banco", 44, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 12.8, 260, 1080, L("você deve pro banco", 46, DGRAY), anim="left", d=0.3)
        if t < 15.5:
            show(c, t, 14.3, CX, 1200, HL("= EMPRÉSTIMO", 66, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 15.5, CX, 1200, HL("BC: sem regra própria", 54, LYELLOW), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (14.3, "head"), (15.5, "shrug")], [(0, "confident"), (14.3, "worried"), (15.5, "think")], look=-0.8)
    elif t < 31.5:  # juros
        show(c, t, 18.7, 150, 880, sc(percent, s=0.7), anim="pop")
        show(c, t, 19.0, 260, 860, L("muda de banco pra banco", 46, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 20.6, 260, 925, L("e conforme o seu perfil", 46, DGRAY), anim="left", d=0.3)
        show(c, t, 22.5, 80, 1035, L("anúncio: a partir de 4%", 50, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 25.4, 80, 1115, L("média: uns 5%", 50, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 27.1, 80, 1200, L("+ IOF e taxas: ~8%", 54, RED, MARKER), anim="left", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (22.5, "present_l"), (27.1, "head")], [(0, "think"), (22.5, "confident"), (27.1, "shocked")], look=-0.8)
    elif t < 50.0:  # a conta
        show(c, t, 31.5, CX, 830, MM("R$ 1.000 em 12x", 66, NAVY), anim="stamp")
        linha_conta(c, t, 34.3, 38.0, 960, "4%", "107", "R$ 1.280", RED)
        linha_conta(c, t, 40.3, 42.8, 1060, "5%", "113", "R$ 1.350", RED)
        linha_conta(c, t, 44.6, 48.1, 1160, "8%", "133", "~R$ 1.600", RED)
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (38.0, "head"), (42.8, "finger_up"), (48.1, "head")],
             [(0, "confident"), (38.0, "worried"), (42.8, "think"), (48.1, "shocked")], look=-0.8)
    elif t < 69.6:  # virada
        if t < 61.5:
            show(c, t, 50.0, CX, 820, MM("A VIRADA", 70, RED), anim="stamp")
            show(c, t, 51.6, 160, 960, sc(price_tag, "-10%", YELLOW, 50), anim="pop")
            show(c, t, 53.8, 300, 965, L("R$ 900 no Pix", 60, GREEN, MARKER), anim="left", d=0.3)
            show(c, t, 55.0, 300, 1035, L("parece ótimo...", 48, DGRAY), anim="left", d=0.3)
            show(c, t, 56.4, 80, 1150, L("parcelado a 5%:", 54, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 59.6, 520, 1150, L("R$ 1.218", 66, RED, MARKER), anim="stamp", d=0.3)
        else:
            show(c, t, 61.5, 170, 900, sc(card, PURPLE, s=0.9), anim="pop")
            show(c, t, 62.0, 320, 870, L("12x sem juros", 56, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 64.9, 320, 960, L("R$ 1.000", 72, GREEN, MARKER), anim="stamp", d=0.3)
            show(c, t, 66.2, CX, 1150, HL("o desconto virou +R$ 218", 52, PINKISH, RED), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (53.8, "thumb"), (56.2, "finger_up"), (59.6, "head"), (61.5, "present_l"), (66.2, "shrug")],
             [(0, "confident"), (53.8, "happy"), (56.2, "think"), (59.6, "shocked"), (64.9, "confident"), (66.2, "worried")], look=-0.8)
    elif t < 83.6:  # conclusão honesta
        if t < 78.2:
            show(c, t, 69.6, CX, 820, MM("sempre ruim?", 62, NAVY), anim="stamp")
            show(c, t, 71.8, CX, 905, MM("NÃO", 70, GREEN), anim="stamp")
            show(c, t, 72.5, 80, 1030, L("Pix parcelado: ~5%", 52, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 74.0, 80, 1110, L("rotativo: ~15%", 52, RED, MARKER), anim="left", d=0.3)
            show(c, t, 77.2, 80, 1190, L("cheque especial", 52, RED, MARKER), anim="left", d=0.3)
        else:
            show(c, t, 78.2, CX, 830, HL("é empréstimo", 62, PINKISH, RED), anim="stamp")
            show(c, t, 79.5, CX, 925, T("antes de confirmar:", 52, DGRAY), anim="up")
            show(c, t, 80.8, 120, 1040, sc(check_icon, 30), anim="pop")
            show(c, t, 81.0, 175, 1055, L("olha o CET", 60, GREEN, MARKER), anim="left", d=0.3)
            show(c, t, 81.6, 120, 1150, sc(check_icon, 30), anim="pop")
            show(c, t, 81.7, 175, 1165, L("e o total a devolver", 54, GREEN, MARKER), anim="left", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "shrug"), (71.8, "finger_up"), (78.2, "head"), (80.8, "thumb")],
             [(0, "think"), (71.8, "confident"), (78.2, "worried"), (80.8, "happy")], look=-0.8)
    else:  # fim
        show(c, t, 83.6, 370, 830, MM("JÁ USOU?", 76, NAVY), anim="stamp")
        show(c, t, 85.5, 370, 935, MM("QUAL A TAXA?", 72, RED), anim="stamp")
        show(c, t, 85.6, 190, 1110, sc(phone, s=1.0), anim="pop")
        show(c, t, 85.8, 470, 1110, HL("COMENTA AÍ", 76, LYELLOW), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "point_l")], [(0, "happy"), (85.8, "grin")], look=-0.8)


def cena(c, t):
    floor(c)
    quadro(c, t)
    marcador(c, t)
    palco(c, t)


SCENES = [(0, 999.0, cena)]
