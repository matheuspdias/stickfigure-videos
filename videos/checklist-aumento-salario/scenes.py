"""CHECKLIST DO CONSULTOR: "ganhou aumento de R$ 500? 3 passos antes de gastar". Só TikTok: vertical 1080x1920, ~69 s, ESTILO CADERNO (palito).
Modelo: videos/checklist-fatura-black-friday/. Contas (contas.py): INSS 2026 (Portaria MPS/MF 13/2026), R$ 3.000 -> R$ 3.500 fica
inteiro na faixa de 12%: INSS +R$ 60, líquido +R$ 440; IR zero até R$ 5 mil (2026); FGTS 8% = +R$ 40/mês;
metade R$ 220/mês = R$ 2.640 no ano; celular R$ 2.600 em 12x ~ R$ 217 (~R$ 220).
Layout: lista de 3 passos y 300-560; marcador y ~650; palco 740-1280 (pés em 1280); legendas ~1400-1460; nada em x > 930.
Quadro 0: a notificação do aumento já na tela e o aumento contando de R$ 0 a R$ 500."""
from engine import *  # noqa

VERTICAL = True

CX = 400
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(3.9, "tum"), (17.8, "tum"), (40.8, "tum"), (64.0, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

PASSOS = [(7.0, "vê o que cai de verdade", 27.8), (27.9, "separa metade no dia 1", 44.6), (44.7, "não troca por parcela", 59.2)]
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
    show(c, t, -1.0, 540, 205, lambda c: ribbon(c, "GANHOU AUMENTO?", NAVY, 54), anim="stamp", d=0.3)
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
    """o aumento e depois o guardado, que atravessam o vídeo"""
    if t < 27.9:
        text(c, "aumento:", 80, 668, 50, HAND, DGRAY, align="l")
        if t < 17.8:
            reais(c, t, -0.6, 0, 500, 300, 672, 76, NAVY, d=2.5, pre="+R$ ", align="l")
            if t >= 13.3:
                show(c, t, 13.3, 800, 640, HL("- INSS 12%", 36, PINKISH, RED), anim="pop")
        else:
            reais(c, t, 17.8, 500, 440, 300, 672, 76, GREEN, d=0.8, pre="+R$ ", align="l")
            show(c, t, 18.2, 800, 640, HL("na conta", 36, LGREEN, GREEN), anim="pop")
        return
    text(c, "guardado:", 80, 668, 50, HAND, DGRAY, align="l")
    if t < 40.8:
        text(c, "R$ 0", 320, 672, 76, MARKER, NAVY, align="l")
        show(c, t, 33.2, 800, 640, HL("+ R$ 220/mês", 36, LGREEN, GREEN), anim="pop")
    elif t < 59.3:
        reais(c, t, 40.8, 0, 2640, 320, 672, 76, GREEN, d=1.5, align="l")
        if t >= 47.9:
            show(c, t, 47.9, 800, 640, HL("sem parcela", 36, LYELLOW), anim="pop")
        else:
            show(c, t, 42.0, 800, 640, HL("em 1 ano", 36, LGREEN, GREEN), anim="pop")
    else:
        text(c, m("R$ 2.640"), 320, 672, 76, MARKER, GOLD, align="l")
        show(c, t, 59.5, 800, 640, HL("no ano", 36, LYELLOW), anim="pop")


# ======================================================================= PALCO (y 740-1280)
def palco(c, t):
    if t < 7.0:  # gancho
        show(c, t, -1.0, 180, 900, sc(phone, s=0.9), anim="pop")
        show(c, t, -0.5, 310, 850, L("AUMENTO!", 70, GREEN, MARKER), anim="stamp", d=0.3)
        show(c, t, 0.8, 310, 930, L("+R$ 500 no salário", 50, DGRAY), anim="left", d=0.3)
        show(c, t, 2.3, 310, 1010, L("antes de gastar...", 52, RED, MARKER), anim="left", d=0.3)
        show(c, t, 3.9, CX, 1120, MM("3 PASSOS", 72, NAVY), anim="stamp")
        show(c, t, 4.9, CX, 1205, T("salva pra quando ele cair", 50, NAVY), anim="up")
        hero(c, t, 860, FY, 0.9, [(0, "arms_up"), (2.3, "finger_up"), (4.9, "thumb")], [(0, "grin"), (2.3, "think"), (4.9, "happy")], look=-0.6)
    elif t < 27.9:  # 1
        if t < 19.9:
            show(c, t, 7.8, CX, 790, T("o que cai de verdade", 48, DGRAY), anim="up")
            show(c, t, 9.8, 80, 900, L("salário R$ 3.000", 56, NAVY, MARKER), anim="left", d=0.3)
            arrow_draw(c, t, 11.3, 200, 935, 200, 985, d=0.3)
            show(c, t, 11.9, 80, 1030, L("R$ 3.500", 64, GREEN, MARKER), anim="stamp", d=0.3)
            show(c, t, 13.3, 420, 1030, L("INSS 12%", 60, RED, MARKER), anim="stamp", d=0.3)
            show(c, t, 15.4, 420, 1090, T("alíquota dessa faixa", 40, DGRAY), anim="up")
            show(c, t, 16.9, CX, 1205, HL("R$ 500 - R$ 60 = R$ 440", 54, LGREEN, GREEN), anim="stamp")
        elif t < 23.3:
            show(c, t, 20.0, 170, 960, sc(document, "IR", NAVY, 34, s=0.85), anim="pop")
            show(c, t, 20.3, 300, 900, L("imposto de renda", 52, DGRAY), anim="left", d=0.3)
            show(c, t, 21.3, 300, 1000, L("R$ 0", 80, GREEN, MARKER), anim="stamp", d=0.3)
            show(c, t, 22.0, 300, 1090, L("até R$ 5 mil", 54, NAVY, MARKER), anim="left", d=0.3)
        else:
            show(c, t, 23.6, CX, 820, MM("bônus que ninguém vê", 56, NAVY), anim="stamp")
            show(c, t, 25.0, 170, 1010, sc(piggy, GREEN, s=0.8), anim="pop")
            show(c, t, 25.2, 310, 980, L("FGTS", 72, NAVY, MARKER), anim="stamp", d=0.3)
            show(c, t, 26.0, 310, 1080, L("+R$ 40 por mês", 60, GREEN, MARKER), anim="left", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (13.3, "head"), (16.9, "present_l"), (20.0, "thumb"), (23.3, "finger_up"), (25.9, "arms_up")],
             [(0, "confident"), (13.3, "worried"), (16.9, "confident"), (20.0, "happy"), (23.3, "think"), (25.9, "grin")], look=-0.8)
    elif t < 44.7:  # 2
        if t < 36.0:
            show(c, t, 28.6, CX, 790, T("antes de se acostumar", 48, DGRAY), anim="up")
            show(c, t, 31.3, 160, 950, sc(calendar, "5", BLUE, 60, s=0.8), anim="pop")
            show(c, t, 31.6, 270, 900, L("dia do salário", 54, DGRAY), anim="left", d=0.3)
            show(c, t, 32.8, 470, 1000, sc(pix_tag, "PIX R$ 220", GREEN, 48), anim="stamp")
            show(c, t, 34.5, 160, 1120, sc(bank, s=0.6), anim="pop")
            show(c, t, 34.8, 270, 1140, L("conta separada", 56, NAVY, MARKER), anim="left", d=0.3)
        elif t < 39.5:
            show(c, t, 36.1, CX, 860, MM("você nunca viveu", 60, NAVY), anim="stamp")
            show(c, t, 36.8, CX, 950, MM("com esse dinheiro", 60, NAVY), anim="stamp")
            show(c, t, 38.2, CX, 1120, HL("não vai sentir falta", 56, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 39.6, CX, 800, T("em 1 ano", 52, DGRAY), anim="up")
            show(c, t, 40.0, CX, 900, T("R$ 220 x 12", 56, NAVY), anim="up")
            show(c, t, 40.8, CX, 1040, MM("R$ 2.640", 96, GREEN), anim="stamp")
            show(c, t, 43.3, CX, 1170, T("sem contar o rendimento", 46, DGRAY), anim="up")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (32.8, "present_l"), (36.1, "head"), (39.6, "point_l"), (40.8, "arms_up")],
             [(0, "confident"), (32.8, "happy"), (36.1, "think"), (40.8, "grin")], look=-0.8)
    elif t < 59.3:  # 3
        if t < 52.5:
            show(c, t, 47.9, 160, 950, sc(phone, s=0.95), anim="pop")
            show(c, t, 48.1, 290, 880, L("celular novo", 56, DGRAY), anim="left", d=0.3)
            show(c, t, 48.6, 290, 970, L("R$ 2.600 em 12x", 56, NAVY, MARKER), anim="left", d=0.3)
            show(c, t, 50.8, CX, 1140, HL("= R$ 220 POR MÊS", 60, PINKISH, RED), anim="stamp")
        elif t < 56.0:
            show(c, t, 52.6, CX, 820, MM("a outra metade", 62, RED), anim="stamp")
            show(c, t, 54.3, 160, 1010, sc(padlock, s=0.8), anim="pop")
            show(c, t, 54.5, 280, 990, L("presa 12 meses", 62, RED, MARKER), anim="left", d=0.3)
        else:
            show(c, t, 56.1, CX, 820, MM("essa metade é pra", 56, NAVY), anim="stamp")
            show(c, t, 56.9, 110, 975, sc(check_icon, 30), anim="pop")
            show(c, t, 57.0, 160, 995, L("viver melhor", 62, GREEN, MARKER), anim="left", d=0.3)
            show(c, t, 57.8, 110, 1110, sc(x_icon, 30), anim="pop")
            show(c, t, 58.1, 160, 1130, L("pagar boleto", 62, RED, MARKER), anim="left", d=0.3)
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (50.8, "head"), (52.5, "shrug"), (56.1, "present_l"), (57.8, "finger_up")],
             [(0, "confident"), (50.8, "shocked"), (52.5, "worried"), (56.1, "happy"), (57.8, "confident")], look=-0.8)
    elif t < 66.3:  # conclusão
        show(c, t, 59.4, 90, 830, L("aumento: R$ 500", 58, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 61.5, 90, 940, L("na conta: R$ 440", 58, GREEN, MARKER), anim="left", d=0.3)
        show(c, t, 63.4, CX, 1090, MM("R$ 2.640", 92, GOLD), anim="stamp")
        show(c, t, 64.9, CX, 1190, T("guardados no ano", 52, NAVY), anim="up")
        hero(c, t, 880, FY, 0.9, [(0, "present_l"), (63.4, "arms_up")], [(0, "confident"), (63.4, "grin")], look=-0.8)
    else:  # fim
        show(c, t, 66.3, 380, 830, MM("DE QUANTO FOI O", 60, NAVY), anim="stamp")
        show(c, t, 66.9, 380, 925, MM("SEU ÚLTIMO AUMENTO?", 56, RED), anim="stamp")
        show(c, t, 67.6, 190, 1110, sc(phone, s=1.0), anim="pop")
        show(c, t, 68.1, 470, 1110, HL("COMENTA AÍ", 76, LYELLOW), anim="stamp")
        hero(c, t, 880, FY, 0.9, [(0, "finger_up"), (68.1, "point_l")], [(0, "happy"), (68.1, "grin")], look=-0.8)


def cena(c, t):
    floor(c)
    lista(c, t)
    marcador(c, t)
    palco(c, t)


SCENES = [(0, 999.0, cena)]
