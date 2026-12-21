"""Abono do PIS em 2027 (ano-base 2025, limite R$ 2.873,87). Só TikTok: vertical 1080x1920, ~80,8 s, ESTILO CADERNO.
Gancho com o cartão do abono levando um X. Régua de salário com o limite antigo (2 mínimos = R$ 3.036) e o novo
(R$ 2.873); a faixa entre os dois fica vermelha ("fica de fora"). Requisitos, 12 meses = R$ 1.743, calendário.
Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(5.16, "tum"), (31.82, "tum"), (37.84, "soft_ding"), (69.55, "soft_ding"), (77.35, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def cartao(c):
    rrect(c, -380, -110, 760, 220, 26); fs(c, (1, 1, 1), 5)
    rrect(c, -350, -76, 130, 130, 22); rgb(c, GREEN); c.fill()
    text(c, "PIS", -285, 12, 50, MARKER, (1, 1, 1))
    text(c, "ABONO SALARIAL", -190, -30, 44, MARKER, NAVY, align="l")
    text(c, "R$ 1.743", -190, 50, 74, MARKER, GREEN, align="l")


# régua de salário
RX0, RX1, RV0, RV1, RY = 120, 920, 2600, 3200, 820


def rx(v):
    return RX0 + (v - RV0) / (RV1 - RV0) * (RX1 - RX0)


def regua(c, t):
    line(c, RX0, RY, RX1, RY, 6, INK)
    for v in (2600, 2800, 3000, 3200):
        line(c, rx(v), RY - 14, rx(v), RY + 14, 4, INK)
        text(c, "{:,}".format(v).replace(",", "."), rx(v), RY + 60, 34, HAND, DGRAY)
    if t >= 31.82:
        k = ease_out(prog(t, 31.82, 0.6))
        x0, x1 = rx(2873.87), rx(3036)
        rrect(c, x0, RY - 40, (x1 - x0) * k, 80, 6); rgb(c, (1, 0.55, 0.5)); c.fill()
        show(c, t, 32.0, (x0 + x1) / 2, RY + 130, MM("fica de fora", 44, RED), anim="pop")
    if t >= 26.94:
        x = rx(2873.87)
        line(c, x, RY - 150, x, RY + 20, 6, GOLD)
        text(c, "novo: 2.873", x - 12, RY - 120, 40, MARKER, GOLD, align="r")
    if t >= 29.88:
        x = rx(3036)
        a = ease_out(prog(t, 29.88, 0.4))
        line(c, x, RY - 150 * a, x, RY + 20, 6, RED)
        text(c, "antigo (2 mín.): 3.036", x - 30, RY - 175, 38, MARKER, RED) if a > 0.9 else None
    if t >= 33.78:
        show(c, t, 33.78, rx(2900), RY - 70, lambda c: (rrect(c, -18, -18, 36, 36, 18), rgb(c, NAVY), c.fill()), anim="pop")
        show(c, t, 34.0, CX, RY + 220, MM("você: R$ 2.900", 46, NAVY), anim="up")


def cena(c, t):
    text(c, "PIS 2027", CX, 220, 72, MARKER, NAVY)

    if t < 7.6:
        show(c, t, -0.3, CX, 520, cartao, anim="drop")
        if t >= 5.16:
            k = ease_out(prog(t, 5.16, 0.35))
            line(c, 160, 410, 160 + 720 * k, 410 + 220 * k, 14, RED)
            line(c, 880, 410, 880 - 720 * k, 410 + 220 * k, 14, RED)
        show(c, t, 1.92, CX, 760, T("ganhava até 2 salários mínimos?", 50, INK), anim="up")
        show(c, t, 5.16, CX, 900, lambda c: hl(c, "PODE NÃO RECEBER", 0, 0, 74, PINKISH, RED), anim="stamp")
        return

    if t < 17.5:
        show(c, t, 7.68, CX, 400, M("A REGRA ERA:", 56, DGRAY), anim="stamp")
        show(c, t, 8.96, CX, 500, MM("até 2 mínimos = recebia", 56, GREEN), anim="left", d=0.3)
        show(c, t, 11.94, CX, 640, lambda c: hl(c, "MUDOU", 0, 0, 84, PINKISH, RED), anim="stamp")
        if t >= 13.01:
            # gráfico: 2 mínimos sobe mais rápido que o limite (só inflação)
            ox, oy, w, h = 170, 1150, 700, 330
            line(c, ox, oy, ox + w, oy, 4, INK); line(c, ox, oy, ox, oy - h, 4, INK)
            k = ease_out(prog(t, 13.3, 1.6))
            for (col, slope, lab, tl) in ((GREEN, 1.0, "2 mínimos", 16.42), (GOLD, 0.45, "limite do PIS", 14.67)):
                x2 = ox + w * k
                y2 = oy - 60 - h * 0.85 * slope * k
                line(c, ox, oy - 60, x2, y2, 8, col)
                if t >= tl:
                    text(c, lab, x2 - 10, y2 - 20, 38, MARKER, col, align="r")
            text(c, "2024", ox, oy + 45, 32, HAND, DGRAY); text(c, "2035", ox + w, oy + 45, 32, HAND, DGRAY)
        return

    if t < 26.9:
        show(c, t, 17.53, CX, 470, MM("PIS 2027 = trabalho em 2025", 56, NAVY), anim="stamp")
        show(c, t, 19.79, CX, 580, T("o que conta é o que você ganhou em 2025", 44, DGRAY), anim="up")
        show(c, t, 22.16, CX, 820, T("limite de média por mês em 2025:", 46, DGRAY), anim="up")
        show(c, t, 23.14, CX, 950, MM("R$ 2.873", 110, GOLD), anim="stamp")
        return

    if t < 43.1:
        show(c, t, 26.94, CX, 380, M("QUEM PERDEU O PIS", 58, NAVY), anim="stamp")
        regua(c, t)
        show(c, t, 37.84, CX, 1180, lambda c: hl(c, "perde até R$ 1.743", 0, 0, 66, PINKISH, RED), anim="stamp")
        return

    if t < 51.0:
        show(c, t, 43.15, CX, 420, M("E FICA MAIS APERTADO", 58, RED), anim="stamp")
        show(c, t, 45.2, CX, 560, T("ideia do governo até 2035:", 50, DGRAY), anim="up")
        show(c, t, 48.52, CX, 700, lambda c: hl(c, "só até 1,5 mínimo", 0, 0, 72, LYELLOW), anim="stamp")
        return

    if t < 61.7:
        show(c, t, 51.12, CX, 420, M("PRA RECEBER EM 2027:", 58, NAVY), anim="stamp")
        items = [(53.68, "30 dias de carteira em 2025"), (57.63, "no PIS há 5 anos"), (59.6, "dados certos pela empresa")]
        for i, (t0, s) in enumerate(items):
            y = 570 + i * 120
            show(c, t, t0, 150, y, L(s, 50), anim="left", d=0.3)
            show(c, t, t0 + 0.3, 910, y - 15, sc(check_icon, 34), anim="pop")
        return

    if t < 72.1:
        show(c, t, 61.81, CX, 400, M("QUANTO VALE", 60, NAVY), anim="stamp")
        n = 12 * ease_io(prog(t, 64.12, 5.0)) if t >= 64.12 else 0
        for i in range(12):
            x = 130 + i * 66
            f = max(0.0, min(1.0, n - i))
            rrect(c, x, 520, 58, 120, 8)
            rgb(c, GREEN if f > 0.5 else (1, 1, 1)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
        text(c, "1 mês = 1/12", 300, 710, 44, MARKER, DGRAY) if t >= 64.12 else None
        show(c, t, 66.34, 720, 710, MM("uns R$ 145", 50, GREEN), anim="pop")
        if t >= 68.49:
            text(c, "R$ " + "{:,}".format(int(1743 * ease_out(prog(t, 69.4, 0.7)))).replace(",", "."), CX, 900, 120, MARKER, GREEN)
            show(c, t, 68.49, CX, 990, T("o ano inteiro", 46, DGRAY), anim="up")
        return

    if t < 77.3:
        show(c, t, 72.2, 330, 560, sc(calendar, "15", s=1.7), anim="pop")
        show(c, t, 73.56, 640, 520, L("15 de fevereiro", 50, NAVY), anim="left", d=0.3)
        show(c, t, 74.89, 640, 600, L("pelo mês do", 46), anim="left", d=0.3)
        show(c, t, 75.6, 640, 670, L("aniversário", 46), anim="left", d=0.3)
        show(c, t, 72.37, CX, 860, T("(previsão: o calendário oficial ainda não saiu)", 38, DGRAY), anim="up")
        return

    show(c, t, 77.35, CX, 480, M("VOCÊ VAI RECEBER", 64, NAVY), anim="stamp")
    show(c, t, 78.16, CX, 590, M("O PIS EM 2027?", 74, RED), anim="stamp")
    show(c, t, 79.83, CX, 760, lambda c: hl(c, "COMENTA AÍ", 0, 0, 84, LYELLOW), anim="stamp")


SCENES = [(0.0, 999.0, cena)]
