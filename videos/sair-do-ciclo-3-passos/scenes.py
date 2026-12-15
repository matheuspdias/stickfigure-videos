"""3 passos pra sair do ciclo (checklist salvável). Só TikTok: vertical 1080x1920, ~67,8 s, ESTILO CADERNO.
Mesmo formato do "3 passos quando o salário cair" (lista 1-2-3 vazia desde o quadro 0, saldo de R$ 3.000 mudando a
cada passo), agora com o gancho de fim de ano do Matheus. Contas em contas.py (R$ 300/mês -> R$ 3.127 em 10 meses)."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
PINKISH = (1, 0.8, 0.76)

SFX = [(10.82, "soft_ding"), (16.07, "tum"), (30.6, "tum"), (42.94, "tum"), (57.41, "soft_ding")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

PASSOS = [(16.07, 29.9, "10% automático"), (30.6, 42.1, "pagar o que tem dono"),
          (42.94, 51.8, "cortar 1 gasto")]


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def saldo_em(t):
    """Saldo do mês do exemplo, mudando a cada passo."""
    if t < 13.7:  # gancho: o mês acabando
        return 3000 * (1 - ease_io(prog(t, 0.0, 5.5)))
    v = 0.0
    if t >= 14.58: v = 3000 * ease_io(prog(t, 14.58, 1.0))
    if t >= 21.06: v -= 300 * ease_io(prog(t, 21.06, 0.8))
    if t >= 33.43: v -= 1650 * ease_io(prog(t, 33.43, 3.0))
    if t >= 47.0: v -= 100 * ease_io(prog(t, 47.0, 0.8))
    return v


def cofre_em(t):
    v = 0.0
    if t >= 21.06: v += 300 * ease_io(prog(t, 21.06, 0.8))
    if t >= 49.44: v += 100 * ease_io(prog(t, 49.44, 0.8))
    return v


def topo(c, t):
    text(c, "3 PASSOS PRA SAIR DO CICLO", CX, 220, 56, MARKER, NAVY)
    rrect(c, 110, 270, 800, 110, 22); fs(c, (1, 1, 1), 5)
    text(c, "SALDO DO MÊS", 290, 340, 40, MARKER, DGRAY)
    text(c, reais(saldo_em(t)), 700, 345, 64, MARKER, (RED if t < 13.7 else (GREEN if t < 33.4 else NAVY)))
    for i, (t0, t1, s) in enumerate(PASSOS):
        y = 470 + i * 95
        text(c, "%d." % (i + 1), 140, y, 60, MARKER, GOLD)
        if t < t0:
            line(c, 190, y + 10, 860, y + 10, 4, LGRAY)
        else:
            k = ease_out(prog(t, t0, 0.4))
            c.save(); c.translate(190 - 40 * (1 - k), y)
            text(c, s, 0, 0, 46, MARKER, INK if t < t1 else DGRAY, align="l")
            c.restore()
        if t >= t1:
            c.save(); c.translate(870, y - 12); k2 = max(0.02, ease_out(prog(t, t1, 0.3))); c.scale(k2, k2)
            check_icon(c, 34); c.restore()


def detalhe(c, t):
    """Área de detalhes (y ~ 800-1180), muda por fase."""
    if t < 13.7:
        show(c, t, -1.0, CX, 800, M("MAIS UM ANO TERMINANDO...", 54, RED), anim="stamp")
        show(c, t, 1.71, CX, 880, T("e nada guardado", 54, INK), anim="up")
        show(c, t, 5.16, CX, 960, lambda c: hl(c, "ou até falta pras contas", 0, 0, 50, PINKISH, RED), anim="stamp")
        show(c, t, 10.82, CX, 1080, lambda c: hl(c, "SALVA AGORA pro dia que o salário cair", 0, 0, 40, LYELLOW), anim="stamp")
    elif t < 16.0:
        show(c, t, 13.77, CX, 880, T("exemplo:", 50, DGRAY), anim="up")
        show(c, t, 14.58, CX, 980, MM("salário de R$ 3.000", 70, GREEN), anim="stamp")
    elif t < 30.5:
        show(c, t, 21.06, 260, 860, MM("- R$ 300", 70, RED), anim="stamp")
        show(c, t, 21.3, 260, 1060, sc(piggy, GOLD, s=0.7), anim="pop")
        if t > 21.3:
            text(c, reais(cofre_em(t)), 260, 1150, 44, MARKER, GOLD)
        show(c, t, 22.53, 440, 830, L("agenda no app", 42, INK, MARKER), anim="left", d=0.3)
        show(c, t, 24.37, 440, 885, L("pra nem ver esse dinheiro", 36, DGRAY), anim="up")
        show(c, t, 26.07, 440, 955, L("não dá 10%? começa com 5%", 34, INK, MARKER), anim="left", d=0.3)
        show(c, t, 28.21, 450, 1040, lambda c: hl(c, "ANTES de gastar", 0, 0, 46, LGREEN, GREEN), anim="stamp") if False else \
            show(c, t, 28.21, 640, 1040, lambda c: hl(c, "ANTES de gastar", 0, 0, 46, LGREEN, GREEN), anim="stamp")
    elif t < 42.9:
        for i, (t0, s, v) in enumerate(((33.43, "aluguel", 900), (34.32, "luz", 200), (35.09, "internet", 100), (35.99, "mercado", 450))):
            y = 800 + i * 60
            show(c, t, t0, 160, y, L(s, 44, INK, MARKER), anim="left", d=0.3)
            show(c, t, t0 + 0.2, 560, y, lambda c, v=v: text(c, "-" + reais(v), 0, 0, 44, MARKER, RED, align="r"), anim="stamp")
        show(c, t, 36.88, 620, 860, L("o que sobra", 44, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 37.4, 620, 920, L("é o seu mês", 44, NAVY, MARKER), anim="left", d=0.3)
        show(c, t, 40.77, CX, 1080, lambda c: hl(c, "nada de cartão pra tapar buraco", 0, 0, 46, PINKISH, RED), anim="stamp")
    elif t < 52.4:
        show(c, t, 45.08, CX, 820, T("só um:", 52, DGRAY), anim="up")
        show(c, t, 46.03, 180, 900, sc(x_icon, 34), anim="pop")
        show(c, t, 46.1, 230, 900, L("assinatura que nem usa", 46, INK, MARKER), anim="left", d=0.3)
        show(c, t, 47.73, 180, 970, sc(x_icon, 34), anim="pop")
        show(c, t, 47.8, 230, 970, L("delivery do meio da semana", 46, INK, MARKER), anim="left", d=0.3)
        show(c, t, 49.44, 760, 1110, sc(piggy, GOLD, s=0.6), anim="pop")
        if t > 49.5:
            text(c, reais(cofre_em(t)) + "/mês", 760, 1190, 40, MARKER, GOLD)
    elif t < 64.0:
        show(c, t, 52.55, CX, 800, T("só os R$ 300 por mês, rendendo:", 46, DGRAY), anim="up")
        show(c, t, 56.39, CX, 870, T("em 10 meses", 50, INK), anim="up")
        if t > 57.3:
            contador_v = 3127 * ease_io(prog(t, 57.41, 1.3))
            text(c, reais(contador_v), CX, 990, 110, MARKER, GREEN)
        show(c, t, 58.95, CX, 1100, lambda c: hl(c, "1 SALÁRIO INTEIRO GUARDADO", 0, 0, 50, LYELLOW), anim="stamp")
        show(c, t, 61.08, CX, 1190, T("no fim do ano que vem, a história é outra", 38, DGRAY), anim="up")
    else:
        show(c, t, 64.09, CX, 830, M("QUAL PASSO VAI SER", 58, NAVY), anim="stamp")
        show(c, t, 65.37, CX, 920, M("O MAIS DIFÍCIL?", 70, RED), anim="stamp")
        show(c, t, 66.86, CX, 1060, lambda c: hl(c, "COMENTA AÍ", 0, 0, 80, LYELLOW), anim="stamp")


def cena(c, t):
    topo(c, t)
    detalhe(c, t)


SCENES = [(0.0, 999.0, cena)]
