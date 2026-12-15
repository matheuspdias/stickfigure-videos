"""Desafio das 52 semanas (remodel de @habito.financeiro "juntar R$ 7.000 em 2027"). Só TikTok: vertical 1080x1920,
~74,5 s, ESTILO CADERNO. Cartela de 52 quadradinhos (5, 10, ... 260) que vai sendo preenchida, com o total guardado
no topo. Virada: fazer ao contrário (260 primeiro, com o 13º). Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
def clamp(v, a, b):
    return max(a, min(b, v))


PINKISH = (1, 0.8, 0.76)

SFX = [(4.74, "soft_ding"), (11.52, "tum"), (35.02, "soft_ding"), (47.07, "tum"), (60.15, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

GX, GY, CW, CH, GAP = 118, 420, 60, 66, 3
REV_T = 47.07


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def n_cheias(t):
    """Quantas semanas estão preenchidas (fracionário durante as animações)."""
    if t >= REV_T:
        if t < 48.39: return 0
        if t < 51.3: return 1
        return 1 + 51 * ease_io(prog(t, 51.3, 4.8))
    pts = [(11.52, 1), (14.76, 2), (16.38, 3)]
    n = 0
    for t0, v in pts:
        if t >= t0: n = v
    if t >= 23.05: n = 3 + ease_io(prog(t, 23.05, 0.8))
    if t >= 27.45: n = 4 + 22 * ease_io(prog(t, 27.45, 2.3))
    if t >= 30.48: n = 26 + 26 * ease_io(prog(t, 30.48, 2.4))
    return n


def valor_semana(i, t):
    """Valor do quadradinho i (0..51)."""
    return 5 * (52 - i) if t >= REV_T + 0.6 else 5 * (i + 1)


def guardado(t):
    n = n_cheias(t)
    k = int(n)
    s = sum(valor_semana(i, t) for i in range(k))
    if k < 52:
        s += (n - k) * valor_semana(k, t)
    return s


def caixa(c, t):
    rrect(c, 110, 270, 820, 110, 22); fs(c, (1, 1, 1), 5)
    if t < 10.4:
        lab, v, col = "META 2027", 7000 * ease_io(prog(t, 4.74, 0.9)) if t >= 4.74 else 0, GOLD
    elif t < REV_T:
        v = guardado(t)
        lab, col = "GUARDADO", GREEN
        if t >= 37.79:
            v = 6890 + 254 * ease_io(prog(t, 40.3, 0.9))
            lab = "COM RENDIMENTO"
    else:
        v = guardado(t)
        lab, col = "AO CONTRÁRIO", NAVY
        if t >= 60.0:
            v = 6890 + 515 * ease_io(prog(t, 60.15, 0.9))
            lab, col = "COM RENDIMENTO", GREEN
    text(c, lab, 140, 340, 38, MARKER, DGRAY, align="l")
    text(c, reais(v), 900, 347, 66, MARKER, col, align="r")


def cartela(c, t):
    n = n_cheias(t)
    flip = clamp((t - REV_T) / 0.6, 0, 1) if t >= REV_T else 0
    sy = abs(1 - 2 * flip) if 0 < flip < 1 else 1
    for i in range(52):
        col_i, row = i % 13, i // 13
        x, y = GX + col_i * (CW + GAP), GY + row * (CH + GAP)
        a = clamp((t + 0.3 - i * 0.06) / 0.25, 0, 1)  # aparece no começo
        if a <= 0:
            continue
        c.save(); c.translate(x + CW / 2, y + CH / 2); c.scale(a, a * sy)
        fill = clamp(n - i, 0, 1)
        rrect(c, -CW / 2 + 2, -CH / 2 + 2, CW - 4, CH - 4, 8)
        if fill > 0:
            rgb(c, (0.62 + 0.38 * (1 - fill), 0.86, 0.62 + 0.38 * (1 - fill))); c.fill_preserve()
        else:
            rgb(c, (1, 1, 1)); c.fill_preserve()
        rgb(c, INK if fill > 0 else LGRAY); c.set_line_width(3); c.stroke()
        v = valor_semana(i, t)
        text(c, str(v), 0, 9, 26 if v >= 100 else 30, MARKER, INK if fill > 0 else DGRAY)
        c.restore()
    # destaque de uma semana
    for (t0, t1, i) in ((27.45 + 2.3, 30.4, 25), (32.19, 33.5, 51), (48.39, 51.2, 0), (55.5, 57.0, 51)):
        if t0 <= t < t1:
            x, y = GX + (i % 13) * (CW + GAP), GY + (i // 13) * (CH + GAP)
            k = ease_out_back(prog(t, t0, 0.35))
            rrect(c, x - 6 * k, y - 6 * k, CW + 12 * k, CH + 12 * k, 12); rgb(c, RED); c.set_line_width(6); c.stroke()


def detalhe(c, t):
    if t < 10.4:
        show(c, t, -1.0, CX, 780, MM("DESAFIO DAS 52 SEMANAS", 58, NAVY), anim="stamp")
        show(c, t, 2.0, CX, 870, T("mesmo ganhando pouco", 52, INK), anim="up")
        show(c, t, 4.74, CX, 990, lambda c: hl(c, "R$ 7.000 EM 1 ANO", 0, 0, 64, LYELLOW), anim="stamp")
        show(c, t, 6.49, CX, 1110, lambda c: hl(c, "SALVA esse vídeo", 0, 0, 44, LGREEN, GREEN), anim="stamp")
    elif t < 21.0:
        show(c, t, 10.45, CX, 790, T("funciona assim:", 50, DGRAY), anim="up")
        for (t0, s, y) in ((11.52, "semana 1: R$ 5", 870), (14.76, "semana 2: R$ 10", 940), (16.38, "semana 3: R$ 15", 1010)):
            show(c, t, t0, CX, y, MM(s, 52, INK), anim="left", d=0.3)
        show(c, t, 18.13, CX, 1120, lambda c: hl(c, "+ R$ 5 toda semana", 0, 0, 54, LYELLOW), anim="stamp")
    elif t < 27.3:
        show(c, t, 21.12, CX, 800, M("NO COMEÇO É FÁCIL", 56, GREEN), anim="stamp")
        show(c, t, 23.05, CX, 900, T("janeiro inteiro:", 50, DGRAY), anim="up")
        show(c, t, 24.8, CX, 1000, MM("R$ 50", 100, GREEN), anim="stamp")
        show(c, t, 26.13, CX, 1110, T("menos que uma pizza", 50, INK), anim="up")
    elif t < 33.5:
        show(c, t, 27.45, 300, 830, T("em junho:", 48, DGRAY), anim="up")
        show(c, t, 29.37, 300, 930, MM("R$ 130", 80, NAVY), anim="stamp")
        show(c, t, 30.48, 740, 830, T("em dezembro:", 48, DGRAY), anim="up")
        show(c, t, 32.19, 740, 930, MM("R$ 260", 80, RED), anim="stamp")
        show(c, t, 31.0, CX, 1090, sc(calendar, "52", s=0.9), anim="pop")
    elif t < 42.0:
        show(c, t, 33.59, CX, 800, T("soma tudo:", 52, DGRAY), anim="up")
        if t > 35.0:
            text(c, reais(6890 * ease_io(prog(t, 35.02, 1.0))), CX, 920, 100, MARKER, NAVY)
        show(c, t, 37.79, CX, 1020, T("rendendo 100% do CDI:", 46, DGRAY), anim="up")
        show(c, t, 40.39, CX, 1120, lambda c: hl(c, "uns R$ 7.100", 0, 0, 64, LGREEN, GREEN), anim="stamp")
    elif t < 47.0:
        show(c, t, 42.1, CX, 800, M("MAS TEM UM DETALHE", 58, RED), anim="stamp")
        show(c, t, 43.21, CX, 890, T("o fim do ano aperta", 52, INK), anim="up")
        show(c, t, 45.26, 360, 1060, sc(gift, RED, GOLD, s=0.9), anim="pop")
        show(c, t, 45.98, 680, 1060, sc(gift, GREEN, GOLD, s=0.8), anim="pop")
    elif t < 62.0:
        show(c, t, 47.07, CX, 790, lambda c: hl(c, "FAZ AO CONTRÁRIO", 0, 0, 60, LYELLOW), anim="stamp")
        show(c, t, 48.39, CX, 890, MM("janeiro: R$ 260", 52, NAVY), anim="left", d=0.3)
        show(c, t, 51.34, CX, 960, T("com o 13º ainda na conta", 46, DGRAY), anim="up")
        show(c, t, 54.07, CX, 1040, MM("dezembro: só R$ 5", 52, GREEN), anim="left", d=0.3)
        show(c, t, 56.99, CX, 1130, T("dinheiro grande entra cedo = rende mais", 40, INK), anim="up")
    elif t < 68.4:
        show(c, t, 62.07, CX, 800, MM("R$ 7.000 =", 60, NAVY), anim="stamp")
        show(c, t, 63.43, CX, 890, lambda c: hl(c, "+ DE 4 SALÁRIOS MÍNIMOS", 0, 0, 52, LYELLOW), anim="stamp")
        show(c, t, 66.08, 330, 1080, sc(fridge, s=0.75), anim="pop")
        show(c, t, 67.23, 640, 1060, MM("sem virar", 46, INK), anim="up")
        show(c, t, 67.5, 640, 1120, MM("DÍVIDA", 56, RED), anim="stamp")
    else:
        show(c, t, 68.49, CX, 800, M("VAI COMEÇAR", 62, NAVY), anim="stamp")
        show(c, t, 69.81, CX, 890, M("EM JANEIRO?", 72, RED), anim="stamp")
        show(c, t, 71.47, CX, 1030, lambda c: hl(c, "COMENTA \"EU VOU\"", 0, 0, 70, LYELLOW), anim="stamp")
        show(c, t, 72.84, CX, 1140, T("e salva pra não esquecer", 46, DGRAY), anim="up")


def cena(c, t):
    text(c, "DESAFIO DAS 52 SEMANAS", CX, 220, 56, MARKER, NAVY) if t >= 10.4 else \
        text(c, "2027 COMEÇA EM 2 SEMANAS", CX, 220, 52, MARKER, NAVY)
    caixa(c, t)
    cartela(c, t)
    detalhe(c, t)


SCENES = [(0.0, 999.0, cena)]
