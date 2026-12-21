"""Trabalhar no Natal e no Ano Novo. Só TikTok: vertical 1080x1920, ~75,4 s, ESTILO CADERNO.
Faixa fixa com os 4 dias (24, 25, 31, 1º): 24 e 31 ficam cinza (dia comum), 25 e 1º ficam verdes (2x).
Embaixo, o que a narração conta: folga OU dobro, a conta no salário, 12x36, guardar o ponto. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)

SFX = [(6.74, "tum"), (20.84, "soft_ding"), (38.94, "tum"), (54.15, "soft_ding"), (72.4, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")

DIAS = [(165, "24", "qui"), (400, "25", "NATAL"), (640, "31", "qui"), (875, "1º", "ANO NOVO")]


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=MARKER):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def faixa(c, t):
    """24 e 31 = dia comum; 25 e 1º = feriado."""
    for i, (x, n, lab) in enumerate(DIAS):
        fer = i in (1, 3)
        t_on = {0: 1.88, 1: 6.02, 2: 10.54, 3: 22.58}[i]
        on = t >= t_on
        k = 1 + 0.12 * math.sin(math.pi * prog(t, t_on, 0.4)) if on else 1
        if i == 0 and t < 1.2:
            k = 1 + 0.06 * math.sin(t * 9)
        c.save(); c.translate(x, 410); c.scale(1.12 * k, 1.12 * k)
        calendar(c, n, top=(GREEN if fer else DGRAY) if on else RED)
        c.restore()
        text(c, lab, x, 555, 34, MARKER, (GREEN if fer else DGRAY) if on else INK)
        if on:
            show(c, t, t_on, x, 625, H("2x ou folga", 32, LGREEN, GREEN) if fer else MM("dia comum", 34, DGRAY), anim="stamp")


def caixa_opcao(tit, sub, col):
    def f(c):
        rrect(c, -190, -150, 380, 300, 26); fs(c, (1, 1, 1), 6)
        text(c, tit, 0, -20, 66, MARKER, col)
        text(c, sub, 0, 60, 42, HAND, DGRAY)
    return f


def cena(c, t):
    text(c, "TRABALHAR NO FERIADO", CX, 230, 62, MARKER, NAVY)
    faixa(c, t)

    if t < 9.2:
        other(c, t, 210, 1290, 0.72, [(0, "stand"), (1.9, "think"), (6.0, "arms_up")],
              [(0, "neutral"), (1.9, "sad"), (6.0, "grin")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, -1.0, 640, 830, MM("dia 24:", 54, DGRAY), anim="up")
        if t < 2.43:
            text(c, "+ R$ " + str(int(t * 14) * 37 % 300), 640, 920, 96, MARKER, NAVY)
        show(c, t, 2.43, 640, 920, MM("+ R$ 0", 96, RED), anim="stamp")
        show(c, t, 4.44, 640, 1060, MM("dia 25:", 54, NAVY), anim="up")
        show(c, t, 6.23, 640, 1160, H("EM DOBRO", 76, LGREEN, GREEN), anim="stamp")
        show(c, t, 7.12, 640, 1265, MM("ou outra folga", 50, INK), anim="up")
    elif t < 19.85:
        show(c, t, 9.3, CX, 790, MM("24 e 31 de dezembro", 62, NAVY), anim="up")
        show(c, t, 11.13, CX, 900, H("NÃO SÃO FERIADO NACIONAL", 56, PINKISH, RED), anim="stamp")
        show(c, t, 15.36, CX, 1030, T("liberou mais cedo? só por conta", 50, DGRAY), anim="up")
        show(c, t, 17.23, CX, 1130, MM("da empresa", 58, INK), anim="left", d=0.3)
        show(c, t, 18.26, CX, 1220, MM("ou do sindicato", 58, INK), anim="left", d=0.3)
    elif t < 30.75:
        show(c, t, 19.94, CX, 780, MM("feriado mesmo: 25/12 e 1º/01", 56, GREEN), anim="stamp")
        show(c, t, 25.57, CX, 880, T("trabalhou? é um destes dois:", 48, DGRAY), anim="up")
        show(c, t, 27.23, 290, 1090, caixa_opcao("FOLGA", "em outro dia", NAVY), anim="pop")
        show(c, t, 28.86, 520, 1105, MM("ou", 52, DGRAY), anim="pop")
        show(c, t, 29.24, 750, 1090, caixa_opcao("DOBRO", "no salário", GREEN), anim="pop")
    elif t < 48.95:
        if t < 44.7:
            show(c, t, 31.9, CX, 770, MM("salário R$ 3.000", 56, NAVY), anim="up")
            show(c, t, 34.21, CX, 850, T("cada dia vale R$ 100", 50, DGRAY), anim="up")
            show(c, t, 36.26, 270, 990, MM("Natal", 58, INK), anim="left", d=0.3)
            show(c, t, 38.94, 700, 990, MM("+ R$ 200", 84, GREEN), anim="stamp")
            show(c, t, 42.17, 270, 1110, MM("Ano Novo", 58, INK), anim="left", d=0.3)
            show(c, t, 42.4, 700, 1110, MM("+ R$ 200", 84, GREEN), anim="stamp")
            if t >= 42.98:
                show(c, t, 42.98, CX, 1250, H("+ R$ 400 nos dois", 66), anim="stamp")
        else:
            show(c, t, 44.99, CX, 830, MM("salário mínimo", 62, NAVY), anim="up")
            show(c, t, 46.65, CX, 990, MM("+ R$ 108", 130, GREEN), anim="stamp")
            show(c, t, 47.93, CX, 1100, T("por feriado trabalhado", 52, DGRAY), anim="up")
    elif t < 55.55:
        show(c, t, 49.07, CX, 760, MM("ATENÇÃO", 70, RED), anim="stamp")
        show(c, t, 50.95, 290, 990, caixa_opcao("FOLGA", "já recebeu?", NAVY), anim="pop")
        show(c, t, 53.04, 750, 990, caixa_opcao("DOBRO", "não tem", DGRAY), anim="pop")
        show(c, t, 53.25, 930, 850, sc(x_icon, 44), anim="stamp")
        show(c, t, 54.15, CX, 1240, H("É UM OU OUTRO", 70), anim="stamp")
    elif t < 66.0:
        show(c, t, 56.28, CX, 800, MM("escala 12x36", 76, NAVY), anim="stamp")
        show(c, t, 58.08, CX, 910, T("em geral, o feriado já conta", 50, INK), anim="up")
        show(c, t, 59.99, CX, 980, T("como compensado na escala", 50, INK), anim="up")
        show(c, t, 61.97, CX, 1110, H("a convenção pode garantir mais", 52, LGREEN, GREEN), anim="stamp")
        show(c, t, 64.83, CX, 1220, MM("vale conferir", 56, NAVY), anim="up")
    elif t < 72.1:
        show(c, t, 66.11, CX, 800, MM("GUARDA:", 66, NAVY), anim="stamp")
        for t0, s, y in ((66.79, "a sua escala", 920), (67.52, "o registro do ponto", 1030)):
            show(c, t, t0, 210, y, L(s, 60), anim="left", d=0.3)
            show(c, t, t0 + 0.3, 880, y - 18, sc(check_icon, 38), anim="pop")
        show(c, t, 69.44, CX, 1150, T("não veio folga nem dinheiro?", 50, DGRAY), anim="up")
        show(c, t, 70.89, CX, 1245, H("DÁ PRA COBRAR", 66), anim="stamp")
    else:
        other(c, t, 190, 1290, 0.72, [(72, "present")], [(72, "happy")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, 72.19, 620, 830, MM("VAI TRABALHAR", 64, NAVY), anim="stamp")
        show(c, t, 73.04, 620, 930, MM("NO NATAL?", 84, RED), anim="stamp")
        show(c, t, 73.72, 620, 1080, H("COMENTA AÍ", 72), anim="stamp")
        show(c, t, 74.36, 620, 1190, MM("a sua profissão", 54, INK), anim="up")


SCENES = [(0.0, 999.0, cena)]
