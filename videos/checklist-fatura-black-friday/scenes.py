"""CHECKLIST DO CONSULTOR: "a fatura da Black Friday vai chegar: 3 passos". Só TikTok: vertical 1080x1920, ~79 s, ESTILO CADERNO (palito).
Modelo: videos/checklist-das-mei-dia-20/. Contas (contas.py): fone R$ 300 em 3x (R$ 100), air fryer R$ 600 em 6x (R$ 100),
celular R$ 2.000 em 10x (R$ 200, com garantia estendida de R$ 200 = R$ 20/mês) -> R$ 400/mês, sem a garantia R$ 380;
a partir de março R$ 280, de junho R$ 180, última em setembro; rotativo 451,7% a.a. ~15%/mês (R$ 1.000 -> ~R$ 1.150 em 30 dias);
CDC art. 49: 7 dias de arrependimento na compra online.
Layout: lista de 3 passos y 300-560; marcador y ~650; palco 740-1280 (pés em 1280); legendas ~1400-1460; nada em x > 930.
Quadro 0: a fatura da Black Friday já na tela e o total das compras contando de R$ 0 a R$ 2.900."""
from engine import *  # noqa

VERTICAL = True

CX = 400
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(3.4, "tum"), (6.8, "tum"), (26.9, "tum"), (52.3, "tum"), (78.2, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

PASSOS = [(6.8, "soma o que sai por mês", 26.8), (26.9, "confere linha por linha", 52.2), (52.3, "paga a fatura inteira", 67.4)]
LIN0, LINH = 320, 100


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


def lista(c, t):
    show(c, t, -1.0, 540, 205, lambda c: ribbon(c, "FATURA DA BLACK FRIDAY", NAVY, 54), anim="stamp", d=0.3)
    for i, (t0, nome, t1) in enumerate(PASSOS):
        y = LIN0 + i * LINH
        if t0 - 0.6 <= t < t1:
            rrect(c, 70, y - 40, 880, 80, 14); fs(c, LYELLOW, 0)
        if t >= t1:
            c.save(); c.translate(130, y); check_icon(c, 32); c.restore()
        else:
            circle(c, 130, y, 32, WHITE, 5)
            text(c, str(i + 1), 130, y + 14, 40, MARKER, NAVY)
        if t < t0:
            c.move_to(185, y + 18); c.line_to(900, y + 18); rgb(c, INK, 0.2); c.set_line_width(4); c.set_dash([14, 12]); c.stroke(); c.set_dash([])
        else:
            k = ease_out(clamp01((t - t0) / 0.5))
            c.save(); c.rectangle(180, y - 50, 740 * k, 100); c.clip()
            text(c, nome, 190, y + 18, 58, MARKER, NAVY if t < t1 else DGRAY, align="l")
            c.restore()
    line(c, 60, 580, 1020, 580, 4, LGRAY)


def marcador(c, t):
    """o quanto sai por mês, que atravessa o vídeo"""
    if t < 6.8:
        text(c, "comprou:", 80, 668, 50, HAND, DGRAY, align="l")
        reais(c, t, -0.6, 0, 2900, 290, 672, 76, NAVY, d=3.0, align="l")
        show(c, t, 1.0, 790, 640, HL("na Black Friday", 36, LYELLOW), anim="pop")
        return
    text(c, "por mês:", 80, 668, 50, HAND, DGRAY, align="l")
    if t < 26.9:
        if t < 13.3:
            text(c, m("R$ 0"), 290, 672, 76, MARKER, NAVY, align="l")
        elif t < 17.4:
            reais(c, t, 13.3, 0, 100, 290, 672, 76, NAVY, d=0.6, align="l")
        elif t < 20.8:
            reais(c, t, 17.4, 100, 200, 290, 672, 76, NAVY, d=0.6, align="l")
        else:
            reais(c, t, 20.8, 200, 400, 290, 672, 76, RED, d=0.8, align="l")
            show(c, t, 24.4, 790, 640, HL("até setembro", 36, PINKISH, RED), anim="pop")
    elif t < 52.3:
        if t < 46.3:
            text(c, m("R$ 400"), 290, 672, 76, MARKER, RED, align="l")
            show(c, t, 38.4, 790, 640, HL("- R$ 20?", 36, PINKISH, RED), anim="pop")
        else:
            reais(c, t, 46.3, 400, 380, 290, 672, 76, NAVY, d=0.8, align="l")
            show(c, t, 46.5, 790, 640, HL("sem garantia", 36, LGREEN, GREEN), anim="pop")
    elif t < 67.5:
        text(c, m("R$ 380"), 290, 672, 76, MARKER, NAVY, align="l")
        show(c, t, 54.0, 790, 640, HL("fatura inteira", 36, LGREEN, GREEN), anim="pop")
    elif t < 71.5:
        text(c, m("R$ 380"), 290, 672, 76, MARKER, GOLD, align="l")
    elif t < 74.0:
        reais(c, t, 71.5, 380, 280, 290, 672, 76, GOLD, d=0.7, align="l")
        show(c, t, 71.5, 790, 640, HL("em março", 36, LYELLOW), anim="pop")
    else:
        reais(c, t, 74.0, 280, 180, 290, 672, 76, GOLD, d=0.7, align="l")
        show(c, t, 74.0, 790, 640, HL("em junho", 36, LYELLOW), anim="pop")


def item(c, t, t0, y, icon, desc, t1, parc):
    show(c, t, t0, 120, y, icon, anim="pop")
    show(c, t, t0 + 0.2, 200, y + 18, L(desc, 46, NAVY, MARKER), anim="left", d=0.3)
    show(c, t, t1, 610, y + 18, L(parc, 52, RED, MARKER), anim="stamp", d=0.3)


# ======================================================================= PALCO (y 740-1280)
def palco(c, t):
    if t < 6.8:  # gancho
        show(c, t, -1.0, 190, 930, sc(document, "FATURA", PURPLE, 24, s=0.9), anim="pop")
        show(c, t, -0.5, 330, 840, L("BLACK FRIDAY", 66, NAVY, MARKER), anim="stamp", d=0.3)
        show(c, t, 1.5, 330, 920, L("vai chegar...", 52, DGRAY), anim="left", d=0.3)
        show(c, t, 2.4, 560, 1000, sc(card, PURPLE, s=0.8), anim="drop")
        show(c, t, 3.4, CX, 1120, MM("3 PASSOS", 72, NAVY), anim="stamp")
        show(c, t, 4.9, CX, 1205, T("salva pra quando ela chegar", 50, NAVY), anim="up")
        hero(c, t, 860, FY, 0.9, [(0, "point_l"), (3.4, "finger_up"), (4.9, "thumb")], [(0, "worried"), (3.4, "think"), (4.9, "happy")], look=-0.6)
    elif t < 26.9:  # 1
        if t < 24.4:
            show(c, t, 7.6, CX, 790, T("o que sai por mês, e até quando", 46, DGRAY), anim="up")
            item(c, t, 10.5, 880, sc(package, "FONE", s=0.55), "R$ 300 em 3x", 13.3, "= 100")
            item(c, t, 14.7, 990, sc(air_fryer, s=0.38), "R$ 600 em 6x", 17.4, "= 100")
            item(c, t, 18.5, 1100, sc(phone, s=0.5), "R$ 2.000 em 10x", 20.8, "= 200")
            show(c, t, 21.8, CX, 1210, HL("= R$ 400 POR MÊS", 56, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 24.4, 180, 960, sc(calendar, "SET", RED, 52, s=0.9), anim="pop")
            show(c, t, 24.7, 320, 900, L("última parcela", 56, DGRAY), anim="left", d=0.3)
            show(c, t, 26.1, 320, 990, L("setembro", 72, RED, MARKER), anim="stamp", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (21.8, "head"), (24.4, "shrug")],
             [(0, "confident"), (13.3, "think"), (21.8, "shocked"), (24.4, "worried")], look=-0.8)
    elif t < 52.3:  # 2
        if t < 35.2:
            show(c, t, 27.9, 150, 960, sc(document, "FATURA", PURPLE, 24, s=0.8), anim="pop")
            show(c, t, 28.4, 280, 830, L("linha por linha", 56, NAVY, MARKER), anim="left", d=0.3)
            for k, (t0, s) in enumerate(((29.9, "compra duplicada"), (31.1, "frete \"grátis\""), (32.8, "garantia estendida"))):
                y = 940 + k * 95
                show(c, t, t0, 300, y - 14, sc(qmark, 56, RED), anim="pop")
                show(c, t, t0 + 0.1, 350, y, L(s, 50, RED, MARKER), anim="left", d=0.3)
        elif t < 39.7:
            show(c, t, 35.2, 160, 920, sc(phone, s=0.9), anim="pop")
            show(c, t, 36.3, 290, 870, L("garantia", 56, DGRAY), anim="left", d=0.3)
            show(c, t, 37.1, 290, 960, L("R$ 200", 76, RED, MARKER), anim="stamp", d=0.3)
            show(c, t, 38.4, CX, 1150, HL("= R$ 20 POR MÊS", 64, PINKISH, RED), anim="stamp")
        elif t < 48.2:
            show(c, t, 39.7, CX, 820, MM("comprou online?", 60, NAVY), anim="stamp")
            show(c, t, 41.3, 160, 990, sc(calendar, "7", BLUE, 60, s=0.8), anim="pop")
            show(c, t, 41.5, 270, 950, L("7 DIAS", 76, BLUE, MARKER), anim="stamp", d=0.3)
            show(c, t, 42.4, 270, 1030, L("de quando recebe", 50, DGRAY), anim="left", d=0.3)
            show(c, t, 44.8, 80, 1150, L("dinheiro de volta", 56, GREEN, MARKER), anim="left", d=0.3)
            show(c, t, 46.3, 110, 1215, sc(check_icon, 28), anim="pop")
            show(c, t, 46.4, 160, 1230, L("garantia: cancela", 50, GREEN, MARKER), anim="left", d=0.3)
        else:
            show(c, t, 48.2, CX, 830, MM("cobrança errada?", 62, RED), anim="stamp")
            show(c, t, 49.7, 180, 1020, sc(phone, s=1.0), anim="pop")
            show(c, t, 50.0, 330, 990, L("contesta no app", 58, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 51.2, 330, 1080, HL("antes de pagar", 52, LYELLOW), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (35.2, "head"), (39.7, "present_l"), (46.3, "thumb"), (48.2, "finger_up")],
             [(0, "confident"), (29.9, "worried"), (38.4, "shocked"), (39.7, "confident"), (46.3, "happy"), (48.2, "think")], look=-0.8)
    elif t < 67.5:  # 3
        if t < 57.2:
            show(c, t, 53.4, 160, 930, sc(boleto, "FATURA", PURPLE, s=0.7), anim="pop")
            show(c, t, 53.7, 290, 880, L("paga inteira", 62, GREEN, MARKER), anim="left", d=0.3)
            show(c, t, 54.7, 290, 970, L("não deu?", 54, DGRAY), anim="left", d=0.3)
            show(c, t, 55.5, CX, 1140, HL("NUNCA SÓ O MÍNIMO", 62, PINKISH, RED), anim="stamp")
        elif t < 63.5:
            show(c, t, 57.2, CX, 820, MM("rotativo", 66, RED), anim="stamp")
            show(c, t, 58.4, CX, 905, T("uns 15% ao mês", 54, DGRAY), anim="up")
            show(c, t, 60.1, 80, 1060, L("R$ 1.000", 72, NAVY, MARKER), anim="left", d=0.3)
            arrow_draw(c, t, 60.8, 395, 1040, 450, 1040, d=0.3)
            show(c, t, 61.1, 470, 1060, L("R$ 1.150", 72, RED, MARKER), anim="stamp", d=0.3)
            show(c, t, 62.3, CX, 1190, T("em 30 dias", 52, DGRAY), anim="up")
        else:
            show(c, t, 63.5, 170, 940, sc(bank, s=0.8), anim="pop")
            show(c, t, 64.3, 300, 900, L("parcela a fatura", 56, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 65.5, CX, 1130, HL("mais barato que o rotativo", 52, LGREEN, GREEN), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (53.4, "thumb"), (55.5, "head"), (57.2, "point_l"), (61.1, "head"), (63.5, "present_l")],
             [(0, "confident"), (53.4, "happy"), (55.5, "worried"), (61.1, "shocked"), (63.5, "happy")], look=-0.8)
    elif t < 76.1:  # conclusão
        show(c, t, 67.5, CX, 830, T("sem a garantia", 52, DGRAY), anim="up")
        show(c, t, 68.9, CX, 940, MM("R$ 380 POR MÊS", 76, GOLD), anim="stamp")
        show(c, t, 71.3, 90, 1080, L("março: R$ 280", 60, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 73.8, 90, 1180, L("junho: R$ 180", 60, GREEN, MARKER), anim="left", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "present_l"), (73.8, "thumb")], [(0, "confident"), (73.8, "happy")], look=-0.8)
    else:  # fim
        show(c, t, 76.1, 380, 830, MM("QUANTO FICOU", 64, NAVY), anim="stamp")
        show(c, t, 76.8, 380, 930, MM("A SUA PARCELA?", 60, RED), anim="stamp")
        show(c, t, 78.0, 190, 1110, sc(phone, s=1.0), anim="pop")
        show(c, t, 78.2, 470, 1110, HL("COMENTA AÍ", 76, LYELLOW), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (78.2, "point_l")], [(0, "happy"), (78.2, "grin")], look=-0.8)


def cena(c, t):
    floor(c)
    lista(c, t)
    marcador(c, t)
    palco(c, t)


SCENES = [(0, 999.0, cena)]
