"""Prazo pra vender 10 dias de férias (resposta em vídeo ao Tiago). Só TikTok: vertical 1080x1920, ~66,3 s, ESTILO CADERNO.
Linha do tempo do ano de trabalho (entrada 10/03 -> fecha 09/03), com o prazo em 22/02: verde antes, vermelho depois.
Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


SFX = [(6.61, "tum"), (28.84, "soft_ding"), (32.43, "soft_ding"), (35.2, "tum"), (61.73, "soft_ding")]

X0, XP, X1, YL = 130, 700, 910, 640


def linha(c, t, hook=False):
    """Ano de trabalho. No gancho, um ponto corre até passar do prazo."""
    k = 1 if hook else ease_out(prog(t, 23.66, 0.8))
    line(c, X0, YL, X0 + (X1 - X0) * k, YL, 8, INK)
    tp = 0 if hook else 28.42
    if t >= tp:
        kk = 1 if hook else ease_out(prog(t, tp, 0.6))
        rrect(c, X0, YL - 26, (XP - X0) * kk, 52, 10); rgb(c, GREEN); c.fill()
        if kk > 0.95:
            rrect(c, XP, YL - 26, X1 - XP, 52, 10); rgb(c, RED); c.fill()
    if hook:
        x = X0 + (X1 - X0) * (0.05 + 0.88 * ease_io(prog(t, 0.0, 6.9)))
        passou = x > XP
        circle(c, x, YL, 34, LYELLOW)
        text(c, "NÃO" if passou else "pode", x, YL - 95, 72 if passou else 56, MARKER, RED if passou else GREEN)
        text(c, "prazo", XP, YL + 75, 50, MARKER, INK); line(c, XP, YL - 45, XP, YL + 45, 8, INK)
        return
    show(c, t, 24.34, X0 + 40, YL + 85, MM("10/03", 50, NAVY), anim="up")
    show(c, t, 24.34, X0 + 40, YL + 140, T("entrou", 42, DGRAY), anim="up")
    show(c, t, 26.39, X1 - 20, YL + 85, MM("9/03", 50, NAVY), anim="up")
    show(c, t, 26.39, X1 - 20, YL + 140, T("fecha 1 ano", 42, DGRAY), anim="up")
    if t >= 28.84:
        line(c, XP, YL - 55, XP, YL + 45, 8, INK)
        show(c, t, 28.84, XP - 40, YL - 120, H("até 22/02", 66), anim="stamp")


def cena(c, t):
    text(c, "PRAZO PRA VENDER FÉRIAS", CX, 230, 60, MARKER, NAVY)
    if t < 10.7:
        show(c, t, -1.0, CX, 400, MM("vender 10 dias em 2027", 60, ORANGE), anim="up")
        linha(c, t, hook=True)
        show(c, t, 3.63, CX, 850, H("TEM DATA LIMITE", 80), anim="stamp")
        show(c, t, 6.61, CX, 985, T("passou dela:", 54, INK), anim="up")
        show(c, t, 8.06, CX, 1100, H("a empresa pode dizer NÃO", 60, PINKISH, RED), anim="stamp")
        show(c, t, 9.6, CX, 1230, MM("qual é a sua?", 64, NAVY), anim="up")
    elif t < 17.7:
        show(c, t, 11.85, CX, 420, MM("pedir antes de sair de férias?", 56, DGRAY), anim="up")
        show(c, t, 13.86, CX, 560, sc(x_icon, 64), anim="stamp")
        show(c, t, 14.75, CX, 730, T("o prazo conta pelo", 56, INK), anim="up")
        show(c, t, 15.65, CX, 850, H("dia em que você entrou", 66), anim="stamp")
        show(c, t, 16.89, CX, 960, MM("na empresa", 66, NAVY), anim="up")
        show(c, t, 16.5, CX, 1150, sc(calendar, "10", s=1.2), anim="pop")
    elif t < 22.85:
        show(c, t, 17.9, CX, 430, MM("A LEI:", 80, NAVY), anim="stamp")
        show(c, t, 19.48, CX, 640, MM("até 15 dias antes", 84, RED), anim="stamp")
        show(c, t, 21.06, CX, 780, T("de completar o seu", 60, INK), anim="up")
        show(c, t, 21.65, CX, 910, H("ANO DE TRABALHO", 84), anim="stamp")
    elif t < 36.6:
        show(c, t, 22.93, CX, 380, MM("exemplo", 60, DGRAY), anim="up")
        linha(c, t)
        show(c, t, 30.81, CX, 910, MM("pediu até essa data?", 54, INK), anim="up")
        show(c, t, 32.43, CX, 1010, H("É OBRIGADA A ACEITAR", 62, LGREEN, GREEN), anim="stamp")
        show(c, t, 33.75, CX, 1130, MM("um dia depois?", 54, INK), anim="up")
        show(c, t, 35.2, CX, 1235, H("SÓ SE ELA QUISER", 62, PINKISH, RED), anim="stamp")
    elif t < 46.35:
        show(c, t, 36.74, CX, 400, MM("QUANTO VALE?", 80, NAVY), anim="stamp")
        show(c, t, 37.92, CX, 530, T("salário de R$ 3.000, 10 dias vendidos", 48, DGRAY), anim="up")
        if t >= 40.05:
            text(c, reais(1333 * ease_out(prog(t, 40.05, 1.2))), CX, 720, 150, MARKER, GREEN)
        for t0, s, y in ((43.81, "sem INSS", 920), (45.13, "sem Imposto de Renda", 1030)):
            show(c, t, t0, 210, y - 6, sc(check_icon, 42), anim="pop"); show(c, t, t0, 280, y, L(s, 60), anim="left", d=0.3)
    elif t < 53.4:
        show(c, t, 46.65, CX, 400, MM("PRA NÃO ERRAR:", 72, NAVY), anim="stamp")
        show(c, t, 48.23, CX, 570, H("pede 1 MÊS ANTES", 82), anim="stamp")
        show(c, t, 49.89, CX, 700, MM("do seu aniversário", 62, INK), anim="up")
        show(c, t, 50.7, CX, 785, MM("de empresa", 62, INK), anim="up")
        for t0, s, y in ((51.39, "por escrito", 980), (52.32, "guarda a cópia", 1090)):
            show(c, t, t0, 260, y - 6, sc(check_icon, 42), anim="pop"); show(c, t, t0, 330, y, L(s, 62), anim="left", d=0.3)
    elif t < 61.65:
        show(c, t, 54.03, CX, 400, MM("1 EXCEÇÃO", 76, RED), anim="stamp")
        show(c, t, 54.63, CX, 530, MM("férias coletivas", 68, NAVY), anim="up")
        show(c, t, 56.25, CX, 630, T("depende de acordo com o sindicato", 50, DGRAY), anim="up")
        show(c, t, 58.27, CX, 860, MM("perdeu o prazo desse ano?", 58, INK), anim="up")
        show(c, t, 60.06, CX, 990, H("já pede o do próximo", 68, LGREEN, GREEN), anim="stamp")
    else:
        other(c, t, 220, 1290, 0.72, [(61, "present")], [(61, "happy")], shirt=ORANGE, fid=2, look=0.4)
        show(c, t, 61.73, CX, 420, H("COMENTA", 100), anim="stamp")
        show(c, t, 62.24, CX, 560, MM("o DIA e o MÊS", 86, RED), anim="stamp")
        show(c, t, 63.73, CX, 670, MM("em que você entrou", 64, NAVY), anim="up")
        show(c, t, 64.76, 640, 900, MM("eu te digo", 62, INK), anim="up")
        show(c, t, 65.31, 640, 1000, H("o seu prazo", 72, LGREEN, GREEN), anim="stamp")


SCENES = [(0.0, 999.0, cena)]
