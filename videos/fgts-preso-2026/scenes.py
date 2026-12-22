"""FGTS preso no saque-aniversário (demitidos em 2026) e a 3ª liberação em estudo. Só TikTok: vertical 1080x1920,
~72,3 s, ESTILO CADERNO. Cofre do FGTS fixo no topo, com cadeado; embaixo, a conta, a linha do tempo das liberações,
o alerta de golpe e a volta ao saque-rescisão. Contas e fontes em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(3.41, "tum"), (20.41, "soft_ding"), (35.92, "tum"), (42.82, "soft_ding"), (57.89, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def cofre(c, t):
    """Conta do FGTS trancada. O cadeado treme quando a narração fala em preso/libere."""
    rrect(c, 130, 300, 780, 250, 30); fs(c, (1, 1, 1), 6)
    rrect(c, 130, 300, 780, 70, 30); rgb(c, NAVY); c.fill()
    text(c, "MEU FGTS", 450, 338, 44, MARKER, (1, 1, 1))
    v = 10000 * ease_out(prog(t, -0.3, 1.8))
    text(c, "R$ " + "{:,}".format(int(v)).replace(",", "."), 400, 490, 92, MARKER, GREEN)
    dy, rot = 0, 0
    for t0 in (3.41, 7.17, 14.55, 36.35, 68.97):
        if t0 <= t < t0 + 0.7:
            rot = 0.18 * math.sin((t - t0) * 38) * (1 - (t - t0) / 0.7)
    if t < 0.5:
        dy = -60 * (1 - ease_out(prog(t, 0, 0.5)))
    c.save(); c.translate(790, 465 + dy); c.rotate(rot); c.scale(0.95, 0.95)
    padlock(c, GOLD); c.restore()


def linha(c, t):
    """Linha do tempo das liberações."""
    y = 850
    x0, x1, x2, x3 = 120, 400, 640, 920
    k = ease_out(prog(t, 26.51, 0.8))
    line(c, x0, y, x0 + (x3 - x0) * k, y, 6, INK)
    seg = [(27.28, x0, x1, GREEN, "1ª", "demitido até", "fev/2025"),
           (28.71, x1, x2, GREEN, "2ª", "até 23 de", "dez/2025")]
    for t0, a, b, col, n, l1, l2 in seg:
        if t < t0:
            continue
        kk = ease_out(prog(t, t0, 0.5))
        rrect(c, a + 6, y - 40, (b - a - 12) * kk, 80, 10); rgb(c, col); c.fill()
        if kk > 0.7:
            text(c, n + " LIBEROU", (a + b) / 2, y + 14, 34 if n == "2ª" else 38, MARKER, (1, 1, 1))
        show(c, t, t0 + 0.4, (a + b) / 2, y + 90, T(l1, 38, DGRAY), anim="up")
        show(c, t, t0 + 0.4, (a + b) / 2, y + 140, MM(l2, 40, NAVY), anim="up")
    if t >= 34.34:
        kk = ease_out(prog(t, 34.34, 0.5))
        est = t >= 42.82
        rrect(c, x2 + 6, y - 40, (x3 - x2 - 12) * kk, 80, 10); rgb(c, GOLD if est else RED); c.fill()
        if kk > 0.7:
            text(c, "3ª ?" if est else "PRESO", (x2 + x3) / 2, y + 16, 44, MARKER, INK if est else (1, 1, 1))
        show(c, t, 34.6, (x2 + x3) / 2, y + 90, T("depois disso", 38, DGRAY), anim="up")
        show(c, t, 34.6, (x2 + x3) / 2, y + 140, MM("2026", 44, RED if not est else NAVY), anim="up")


def cena(c, t):
    text(c, "FGTS PRESO", CX, 230, 74, MARKER, NAVY)
    cofre(c, t)

    if t < 8.7:
        other(c, t, 200, 1290, 0.7, [(0, "think"), (4.3, "hips"), (6.6, "think")],
              [(0, "sad"), (4.3, "angry"), (6.6, "surprised")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, -1.0, 640, 690, MM("demitido em 2026?", 56, INK), anim="up")
        show(c, t, 3.41, 640, 790, H("PRESO", 76, PINKISH, RED), anim="stamp")
        show(c, t, 5.29, 640, 950, MM("\"já liberou\"", 64, DGRAY), anim="left", d=0.3)
        if t >= 5.76:
            k = ease_out(prog(t, 5.76, 0.3))
            line(c, 440, 950, 440 + 400 * k, 950, 10, RED)
        show(c, t, 6.74, 640, 1110, H("MAS PODE LIBERAR", 58, LGREEN, GREEN), anim="stamp")
    elif t < 15.35:
        show(c, t, 9.04, CX, 690, MM("saque-aniversário + demissão", 54, NAVY), anim="up")
        show(c, t, 11.78, 260, 850, L("multa de 40%", 62), anim="left", d=0.3)
        show(c, t, 12.4, 180, 830, sc(check_icon, 44), anim="pop")
        show(c, t, 13.91, 260, 1000, L("saldo do FGTS", 62), anim="left", d=0.3)
        show(c, t, 14.4, 180, 980, sc(x_icon, 44), anim="stamp")
        show(c, t, 14.55, CX, 1150, H("fica preso", 70, PINKISH, RED), anim="stamp")
    elif t < 25.4:
        show(c, t, 16.13, CX, 690, T("a empresa depositou", 50, DGRAY), anim="up")
        show(c, t, 17.28, CX, 790, MM("R$ 10.000", 86, NAVY), anim="stamp")
        show(c, t, 19.73, 290, 950, MM("você saca", 48, GREEN), anim="up")
        show(c, t, 20.41, 290, 1060, MM("R$ 4.000", 82, GREEN), anim="stamp")
        show(c, t, 21.22, 290, 1130, T("de multa", 46, DGRAY), anim="up")
        show(c, t, 21.86, 750, 950, MM("fica lá", 48, RED), anim="up")
        show(c, t, 22.11, 750, 1060, MM("R$ 10.000", 78, RED), anim="stamp")
        show(c, t, 23.35, 750, 1130, T("menos o que já sacou", 44, DGRAY), anim="up")
    elif t < 49.35:
        show(c, t, 25.87, CX, 700, MM("quem o governo já liberou", 54, NAVY), anim="up")
        linha(c, t)
        if t < 37.1:
            show(c, t, 35.92, CX, 1150, H("CONTINUA PRESO", 70, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 37.7, CX, 1100, T("ministro do Trabalho vai fazer as contas", 46, INK), anim="up")
            show(c, t, 40.0, CX, 1170, MM("no começo de 2027", 54, NAVY), anim="up")
            show(c, t, 45.83, CX, 1275, H("incluiria demitidos até dez/2026", 48), anim="stamp")
    elif t < 61.2:
        show(c, t, 49.67, CX, 700, H("AINDA NÃO FOI APROVADO", 60, PINKISH, RED), anim="stamp")
        for i, (t0, s) in enumerate(((52.23, "data"), (53.21, "lista"), (54.41, "cadastro"))):
            x = 220 + i * 300
            show(c, t, t0, x, 850, sc(x_icon, 46), anim="stamp")
            show(c, t, t0, x, 950, MM(s, 54, INK), anim="up")
        show(c, t, 55.97, CX, 1070, MM("link pra liberar?", 56, INK), anim="up")
        show(c, t, 57.63, CX, 1170, H("É GOLPE", 80, PINKISH, RED), anim="stamp")
        show(c, t, 59.55, CX, 1275, MM("só no app FGTS", 54, GREEN), anim="up")
    elif t < 67.85:
        show(c, t, 61.9, CX, 700, MM("empregado e quer voltar", 56, NAVY), anim="up")
        show(c, t, 63.35, CX, 780, MM("pra regra normal?", 56, NAVY), anim="up")
        show(c, t, 64.66, 270, 960, T("pediu agora", 48, DGRAY), anim="up")
        show(c, t, 64.66, 270, 1050, MM("dez/2026", 66, INK), anim="up")
        show(c, t, 65.3, 500, 1030, lambda c: arrow(c, -45, 0, 45, 0), anim="fade")
        show(c, t, 65.56, 780, 960, T("só vale em", 48, DGRAY), anim="up")
        show(c, t, 66.15, 780, 1060, H("jan/2029", 68, PINKISH, RED), anim="stamp")
    else:
        other(c, t, 190, 1290, 0.7, [(67, "present")], [(67, "happy")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, 67.99, 630, 740, MM("SEU FGTS", 72, NAVY), anim="stamp")
        show(c, t, 68.97, 630, 840, MM("ESTÁ PRESO?", 76, RED), anim="stamp")
        show(c, t, 69.65, 630, 990, H("COMENTA QUANTO", 62), anim="stamp")
        show(c, t, 70.8, 630, 1120, T("eu aviso aqui se liberar", 50, INK), anim="up")


SCENES = [(0.0, 999.0, cena)]
