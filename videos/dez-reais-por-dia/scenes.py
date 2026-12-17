"""10 reais por dia (remodel de @ninguemteconta02). Só TikTok: vertical 1080x1920, ~71,3 s, ESTILO CADERNO.
Gráfico de 30 barras (uma por ano), cada uma dividida em "do seu bolso" (dourado) e "juros" (verde), crescendo com a
narração, e o patrimônio no topo. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
LGOLD = (1, 0.9, 0.6)

SFX = [(7.94, "soft_ding"), (18.68, "tum"), (30.9, "tum"), (45.04, "soft_ding"), (52.5, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

_IM = (1 + 0.1365 * 0.85) ** (1 / 12) - 1
SALDO = [0.0]
_s = 0.0
for _m in range(1, 361):
    _s = _s * (1 + _IM) + 300
    if _m % 12 == 0:
        SALDO.append(_s)
MAXV = SALDO[30]

BX0, BW, BGAP, BASE, BH = 120, 24, 3, 900, 440


def clamp(v, a, b):
    return max(a, min(b, v))


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def anos(t):
    if t < 18.68: return 0
    n = ease_out(prog(t, 18.68, 0.6))
    if t >= 23.35: n = 1 + 9 * ease_io(prog(t, 23.35, 1.1))
    if t >= 28.22: n = 10 + 10 * ease_io(prog(t, 28.22, 1.1))
    if t >= 30.9: n = 20 + 10 * ease_io(prog(t, 30.9, 1.3))
    return n


def saldo_em(n):
    k = int(n)
    if k >= 30: return SALDO[30]
    return SALDO[k] + (SALDO[k + 1] - SALDO[k]) * (n - k)


def bar_x(i):
    return BX0 + i * (BW + BGAP)


def caixa(c, t):
    rrect(c, 110, 270, 820, 110, 22); fs(c, (1, 1, 1), 5)
    if t < 15.0:
        lab, val, col = ("GASTANDO", "R$ 10/dia", RED) if t < 7.94 else ("GUARDANDO", "R$ 10/dia", GOLD)
        if t >= 10.67: val = "R$ 300/mês"
        if t >= 13.3: val = "R$ 3.600/ano"
    elif t < 52.5:
        n = anos(t)
        lab = "PATRIMÔNIO" if n < 0.01 else "EM %d ANO%s" % (max(1, round(n)), "S" if round(n) > 1 else "")
        val, col = reais(saldo_em(n)), GREEN
    else:
        lab, col = "VALOR DE HOJE", NAVY
        val = reais(MAXV - (MAXV - 219609) * ease_io(prog(t, 57.4, 1.0))) if t >= 57.4 else reais(MAXV)
    text(c, lab, 140, 340, 38, MARKER, DGRAY, align="l")
    text(c, val, 900, 347, 66, MARKER, col, align="r")


def grafico(c, t):
    if t < 15.0:
        return
    a = ease_out(prog(t, 15.0, 0.5))
    line(c, BX0 - 10, BASE, BX0 - 10 + 830 * a, BASE, 5, INK)
    for yr in (1, 10, 20, 30):
        if t > 15.3:
            text(c, "%d" % yr, bar_x(yr - 1) + BW / 2, BASE + 45, 34, MARKER, DGRAY)
    n = anos(t)
    for i in range(30):
        f = clamp(n - i, 0, 1)
        if f <= 0:
            break
        v = SALDO[i + 1] * f
        ap = min(v, 3600 * (i + 1) * f)
        x = bar_x(i)
        h_tot, h_ap = max(3, v / MAXV * BH), max(3, ap / MAXV * BH)
        rect_y = BASE - h_tot
        rrect(c, x, rect_y, BW, h_tot, 4); rgb(c, GREEN); c.fill_preserve(); rgb(c, INK); c.set_line_width(2); c.stroke()
        rrect(c, x, BASE - h_ap, BW, h_ap, 3); rgb(c, GOLD); c.fill_preserve(); rgb(c, INK); c.set_line_width(2); c.stroke()
    # legenda
    if t > 19.5:
        rrect(c, 140, 440, 30, 30, 5); rgb(c, GOLD); c.fill()
        text(c, "do seu bolso", 182, 466, 36, HAND, INK, align="l")
        rrect(c, 140, 490, 30, 30, 5); rgb(c, GREEN); c.fill()
        text(c, "juros", 182, 516, 36, HAND, INK, align="l")
    # destaques
    if 40.36 <= t < 45.0:
        x = bar_x(6); k = ease_out_back(prog(t, 40.36, 0.4))
        rrect(c, x - 8, BASE - SALDO[7] / MAXV * BH - 14, BW + 16, SALDO[7] / MAXV * BH + 20, 8)
        rgb(c, RED); c.set_line_width(5 * k); c.stroke()
        show(c, t, 40.5, bar_x(6) + 10, BASE - 120, MM("ano 7", 38, RED), anim="pop")
    if 45.04 <= t < 52.4:
        x = bar_x(29)
        rrect(c, x - 8, BASE - BH - 14, BW + 16, (SALDO[30] - SALDO[29]) / MAXV * BH + 24, 8)
        rgb(c, RED); c.set_line_width(5); c.stroke()
    if 49.01 <= t < 52.4:
        k = ease_out(prog(t, 49.01, 0.4))
        x0, x1 = bar_x(0), bar_x(9) + BW
        line(c, x0, BASE - 90, x0 + (x1 - x0) * k, BASE - 90, 5, NAVY)
        show(c, t, 49.3, (x0 + x1) / 2, BASE - 115, MM("10 primeiros anos", 32, NAVY), anim="pop")


def detalhe(c, t):
    if t < 15.0:
        show(c, t, -1.0, CX, 560, MM("R$ 10", 170, RED), anim="stamp")
        for j, (dx, t0) in enumerate(((-280, -0.7), (260, 0.2), (-200, 1.1), (240, 2.0), (-260, 2.9))):
            k = prog(t, t0, 1.6)
            if 0 < k < 1:
                c.save(); c.translate(CX + dx * k, 600 + 380 * k * k); c.rotate((0.6 if dx > 0 else -0.6) * k)
                c.scale(0.85, 0.85); bill(c); c.restore()
        show(c, t, 3.41, 230, 800, sc(sandwich, s=0.9), anim="pop")
        show(c, t, 4.35, 520, 800, MM("café", 64, INK), anim="pop")
        show(c, t, 5.21, 800, 800, sc(car, RED, s=0.55), anim="pop")
        show(c, t, 6.74, CX, 960, T("parece nada...", 56, DGRAY), anim="up")
        show(c, t, 7.94, CX, 1080, lambda c: hl(c, "E SE FOSSE GUARDADO?", 0, 0, 58, LYELLOW), anim="stamp")
        show(c, t, 10.67, CX, 1200, sc(piggy, GOLD, s=0.7), anim="pop")
        return
    if t < 18.6:
        show(c, t, 15.01, CX, 1060, T("num CDB 100% do CDI", 52, DGRAY), anim="up")
        return
    if t < 37.4:
        show(c, t, 21.67, CX, 1050, T("quase nenhuma diferença", 46, DGRAY), anim="up") if t < 23.3 else None
        if 26.25 <= t < 28.2:
            show(c, t, 26.25, CX, 1050, lambda c: hl(c, "você colocou só R$ 36 mil", 0, 0, 48, LGOLD), anim="stamp")
        if t >= 34.77:
            show(c, t, 34.77, CX, 1050, T("do seu bolso:", 48, DGRAY), anim="up")
            show(c, t, 36.22, CX, 1140, lambda c: hl(c, "só R$ 108 mil", 0, 0, 62, LGOLD), anim="stamp")
        return
    if t < 52.4:
        show(c, t, 37.46, CX, 1010, T("no começo é devagar", 48, DGRAY), anim="up") if t < 45.0 else None
        if 41.3 <= t < 45.0:
            show(c, t, 41.3, CX, 1100, lambda c: hl(c, "juros do ano > o que você guarda", 0, 0, 44, LGREEN, GREEN), anim="stamp")
        if t >= 45.04:
            show(c, t, 45.04, CX, 1010, T("só o último ano rende:", 48, DGRAY), anim="up")
            show(c, t, 47.26, CX, 1110, MM("R$ 87 MIL", 96, GREEN), anim="stamp")
            show(c, t, 49.01, CX, 1210, lambda c: hl(c, "3x os 10 primeiros anos juntos", 0, 0, 42, LYELLOW), anim="stamp")
        return
    if t < 62.9:
        show(c, t, 52.5, CX, 1010, M("SENDO HONESTO:", 56, RED), anim="stamp")
        show(c, t, 54.12, CX, 1090, T("com a inflação, 846 mil valem", 46, INK), anim="up")
        show(c, t, 57.53, CX, 1180, MM("uns R$ 220 mil de hoje", 54, NAVY), anim="stamp")
        show(c, t, 59.49, CX, 1270, T("e saiu de um café por dia", 46, DGRAY), anim="up")
        return
    if t < 67.9:
        show(c, t, 63.01, CX, 1030, T("o segredo não é o valor", 52, DGRAY), anim="up")
        show(c, t, 64.97, CX, 1140, lambda c: hl(c, "É O TEMPO", 0, 0, 84, LYELLOW), anim="stamp")
        return
    show(c, t, 67.96, CX, 1010, M("QUANTO VOCÊ GUARDA", 56, NAVY), anim="stamp")
    show(c, t, 69.32, CX, 1100, M("POR DIA?", 76, RED), anim="stamp")
    show(c, t, 70.35, CX, 1230, lambda c: hl(c, "COMENTA AÍ", 0, 0, 78, LYELLOW), anim="stamp")


def cena(c, t):
    text(c, "R$ 10 POR DIA", CX, 220, 64, MARKER, NAVY)
    caixa(c, t)
    grafico(c, t)
    detalhe(c, t)


SCENES = [(0.0, 999.0, cena)]
