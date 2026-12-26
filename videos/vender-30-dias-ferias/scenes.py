"""Quer vender os 30 dias de férias? Só TikTok: vertical 1080x1920, ~70 s, ESTILO CADERNO.
Grade de 30 dias (10 pode, 20 não) e barras lado a lado: 5.000, 7.000 e 11.000. Contas e fontes em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")
SFX = [(3.63, "tum"), (19.49, "soft_ding"), (35.1, "tum"), (42.39, "tum"), (69.55, "soft_ding")]
BASE, ESC = 980, 0.046


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def pilha(c, t, x, segs, w=280):
    """segs: (t0, valor, cor, rótulo). Devolve o topo."""
    y = BASE
    for t0, v, col, lab in segs:
        if t < t0:
            break
        k = ease_out(prog(t, t0, 0.4)); h = v * ESC * k
        if h >= 3:
            rrect(c, x - w / 2, y - h, w, h, min(10, h / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
            if k > 0.85:
                text(c, lab, x, y - h / 2 - 2, 38, MARKER, (1, 1, 1))
        y -= h
    return y


def grade(c, t):
    for i in range(30):
        a, b = i % 6, i // 6
        x, y = 160 + a * 122, 340 + b * 112
        ok = i < 10
        col = WHITE
        if t >= 0.4 + i * 0.04:
            col = LYELLOW
        if t >= 3.29:
            col = GREEN if ok else PINKISH
        rrect(c, x, y, 110, 100, 14); fs(c, col, 5)
        text(c, str(i + 1), x + 55, y + 47, 50, MARKER, (1, 1, 1) if (ok and t >= 3.29) else INK)
        if t >= 3.63 and not ok:
            line(c, x + 24, y + 22, x + 86, y + 78, 7, RED); line(c, x + 86, y + 22, x + 24, y + 78, 7, RED)


def cena(c, t):
    if t < 64.0:
        text(c, "VENDER 30 DIAS DE FÉRIAS?", CX, 230, 64, MARKER, NAVY)
    if 9.0 <= t < 47.4:
        text(c, "salário R$ 3.000 · valores antes dos descontos", CX, 308, 38, HAND, DGRAY)

    if t < 9.0:
        grade(c, t)
        if t < 4.6:
            show(c, t, 2.77, CX, 1030, H("A LEI SÓ DEIXA 10", 82, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 5.04, CX, 1010, MM("trabalhou os 30?", 62, INK), anim="up")
            show(c, t, 6.66, CX, 1115, T("a empresa pode ter que", 54, INK), anim="up")
            show(c, t, 7.12, CX, 1225, H("PAGAR DE NOVO", 90, PINKISH, RED), anim="stamp")
    elif t < 47.4:
        line(c, 90, BASE, 950, BASE, 6, INK)
        # esquerda: vender 10
        if t >= 12.7:
            text(c, "vende 10", 260, BASE + 46, 54, MARKER, GREEN)
            y = pilha(c, t, 260, ((15.73, 4000, NAVY, "férias 4.000"), (17.48, 1000, GREEN, "+ 1.000")))
            show(c, t, 19.49, 260, y - 48, MM("R$ 5.000", 70, GREEN), anim="stamp")
        if t >= 22.6:
            text(c, "trabalha os 30", 740, BASE + 46, 54, MARKER, RED)
            y = pilha(c, t, 740, ((27.23, 4000, NAVY, "férias 4.000"), (28.98, 3000, ORANGE, "mês 3.000"), (40.6, 4000, RED, "de novo 4.000")))
            if t < 40.6:
                show(c, t, 30.64, 740, y - 48, MM("R$ 7.000", 70, ORANGE), anim="stamp")
            else:
                show(c, t, 42.39, 740, y - 48, MM("R$ 11.000", 74, RED), anim="stamp")
        Y = 1130
        if t < 12.7:
            show(c, t, 9.89, CX, 640, sc(suitcase, s=1.4), anim="pop")
        elif t < 22.0:
            show(c, t, 14.07, CX, Y, H("DO JEITO CERTO", 74, LGREEN, GREEN), anim="stamp")
            show(c, t, 20.73, CX, Y + 115, MM("e descansa 20 dias", 58, INK), anim="up")
        elif t < 32.7:
            show(c, t, 22.79, CX, Y, H("O JEITINHO", 80), anim="stamp")
            show(c, t, 24.03, CX, Y + 110, T("assina as férias, mas continua trabalhando", 48, INK), anim="up")
            show(c, t, 31.66, CX, Y + 185, T("parece ótimo...", 52, DGRAY), anim="up")
        elif t < 36.0:
            show(c, t, 33.52, CX, Y, MM("pra lei, essas férias", 60, INK), anim="up")
            show(c, t, 34.92, CX, Y + 115, H("NÃO EXISTIRAM", 88, PINKISH, RED), anim="stamp")
        elif t < 43.3:
            show(c, t, 36.25, CX, Y, MM("se for parar na Justiça:", 58, INK), anim="up")
            show(c, t, 38.72, CX, Y + 115, H("PODE DAR FÉRIAS EM DOBRO", 60, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 44.16, CX, Y, MM("quem também corre risco:", 58, INK), anim="up")
            show(c, t, 46.17, CX, Y + 115, H("A EMPRESA", 92, PINKISH, RED), anim="stamp")
    elif t < 52.2:
        show(c, t, 47.66, CX, 420, MM("por que a lei não deixa?", 64, INK), anim="up")
        show(c, t, 49.97, CX, 580, MM("férias não é bônus", 72, DGRAY), anim="up")
        show(c, t, 51.16, CX, 740, H("É DESCANSO", 116, LGREEN, GREEN), anim="stamp")
        c.save(); c.translate(CX, 1070); beach_chair(c); c.restore()
    elif t < 64.0:
        show(c, t, 52.51, CX, 370, MM("já aconteceu com você?", 64, INK), anim="up")
        show(c, t, 54.42, CX, 490, H("GUARDA AS PROVAS", 82), anim="stamp")
        for t0, s, y in ((55.19, "ponto", 620), (55.83, "mensagem", 710), (56.73, "e-mail", 800)):
            show(c, t, t0, 330, y - 4, sc(check_icon, 36), anim="pop"); show(c, t, t0, 400, y, L(s, 62), anim="left", d=0.3)
        show(c, t, 57.54, CX, 930, MM("dá pra cobrar até", 58, INK), anim="up")
        show(c, t, 58.35, CX, 1040, H("2 ANOS DEPOIS DE SAIR", 70, LGREEN, GREEN), anim="stamp")
        show(c, t, 61.55, CX, 1190, T("antes de decidir: sindicato ou advogado", 50, INK), anim="up")
    else:
        text(c, "FALA A VERDADE:", CX, 250, 80, MARKER, NAVY)
        show(c, t, 66.69, CX, 420, MM("VENDIA OS 30", 98, ORANGE), anim="stamp")
        show(c, t, 67.58, CX, 540, MM("ou", 60, DGRAY), anim="pop")
        show(c, t, 67.92, CX, 665, MM("QUER DESCANSO?", 98, GREEN), anim="stamp")
        show(c, t, 69.55, 650, 960, H("COMENTA AÍ", 82), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(64, "think"), (67.6, "shrug")], [(64, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
