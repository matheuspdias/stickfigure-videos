"""Férias é ilusão? Só TikTok: vertical 1080x1920, ~69 s, ESTILO CADERNO.
Barra dos R$ 4.000 aberta em salário adiantado + terço, e o ano com e sem férias lado a lado. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
PINKISH = (1, 0.8, 0.76)
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")
SFX = [(4.39, "tum"), (22.78, "soft_ding"), (26.92, "tum"), (45.98, "soft_ding"), (67.62, "tum")]
BASE = 930


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col, align="l")


def H(s, size, bg=LYELLOW, col=INK):
    return lambda c: hl(c, s, 0, 0, size, bg, col)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def bloco(c, x, y0, v, col, esc, w=250):
    h = v * esc
    if h >= 3:
        rrect(c, x - w / 2, y0 - h, w, h, min(12, h / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    return y0 - h


def cena(c, t):
    if t < 64.0:
        text(c, "FÉRIAS É ILUSÃO?", CX, 230, 84, MARKER, NAVY)
    if 6.5 <= t < 64.0:
        s = "salário R$ 3.000 · antes dos descontos" + (" · sem contar o 13º" if 36.4 <= t < 49.0 else "")
        text(c, s, CX, 315, 38, HAND, DGRAY)

    if t < 6.5:
        line(c, 130, BASE, 910, BASE, 6, INK)
        k = 0.15 + 0.85 * ease_io(prog(t, 0.0, 2.7))
        y = bloco(c, 290, BASE, 4000 * k, NAVY, 0.105)
        text(c, reais(4000 * k), 290, y - 48, 76, MARKER, NAVY)
        text(c, "cai na conta", 290, BASE + 48, 50, MARKER, NAVY); text(c, "é a mais", 750, BASE + 48, 50, MARKER, GREEN)
        if t < 3.9:
            text(c, "?", 750, BASE - 90, 150, MARKER, GREEN)
        else:
            y = bloco(c, 750, BASE, 1000 * ease_out(prog(t, 3.92, 0.5)), GREEN, 0.105)
            text(c, "R$ 1.000", 750, y - 48, 76, MARKER, GREEN)
        show(c, t, 4.39, CX, 1130, H("SÓ R$ 1.000 SÃO A MAIS", 70, LGREEN, GREEN), anim="stamp")
    elif t < 23.7:
        x = 300
        if t >= 13.4:
            line(c, 130, BASE, 470, BASE, 6, INK)
        k = ease_out(prog(t, 13.4, 0.6))
        if t >= 13.4:
            ym = bloco(c, x, BASE, 3000 * k, NAVY, 0.12, 280)
            yt = bloco(c, x, ym, 1000 * k, GREEN if t >= 21.97 else NAVY, 0.12, 280)
            text(c, reais(4000 * k), x, yt - 44, 70, MARKER, INK)
            if t >= 15.08:
                text(c, "3.000", x, (BASE + ym) / 2, 70, MARKER, (1, 1, 1))
            if t >= 21.97:
                text(c, "1.000", x, (ym + yt) / 2 - 2, 62, MARKER, (1, 1, 1))
        if t < 13.4:
            show(c, t, 7.3, CX, 620, sc(suitcase, s=1.5), anim="pop")
        show(c, t, 10.38, CX, 1010, T("até 2 dias antes de você sair, cai:", 50, INK), anim="up")
        show(c, t, 16.74, 715, 720, MM("o salário do", 48, NAVY), anim="up")
        show(c, t, 17.29, 715, 785, MM("mês de férias", 48, NAVY), anim="up")
        if t < 20.4:
            show(c, t, 19.47, CX, 1150, H("SÓ VEIO ADIANTADO", 76), anim="stamp")
        show(c, t, 22.05, 700, 500, MM("o terço", 60, GREEN), anim="up")
        show(c, t, 22.78, CX, 1150, H("A MAIS: R$ 1.000", 84, LGREEN, GREEN), anim="stamp")
    elif t < 33.5:
        show(c, t, 24.23, CX, 420, MM("você volta...", 62, INK), anim="up")
        rrect(c, 190, 500, 660, 270, 30); fs(c, WHITE, 6)
        text(c, "dia do pagamento", CX, 560, 50, HAND, DGRAY)
        show(c, t, 26.92, CX, 670, MM("QUASE NADA", 92, RED), anim="stamp")
        if t < 29.5:
            show(c, t, 28.41, CX, 880, T("parece que descontaram...", 56, INK), anim="up")
        else:
            show(c, t, 29.73, CX, 870, H("NINGUÉM TIROU", 74, LGREEN, GREEN), anim="stamp")
            show(c, t, 31.44, 630, 1030, MM("já tinha recebido", 52, INK), anim="up")
            show(c, t, 32.64, 630, 1125, MM("e já tinha gastado", 52, RED), anim="up")
        other(c, t, 210, 1290, 0.68, [(23.7, "stand"), (26.9, "shrug"), (32.6, "head")], [(23.7, "happy"), (26.9, "surprised"), (32.6, "sad")], shirt=ORANGE, fid=2, look=0.4)
    elif t < 36.4:
        show(c, t, 33.97, CX, 560, MM("é ilusão?", 90, INK), anim="up")
        show(c, t, 34.95, CX, 740, H("NÃO", 160, LGREEN, GREEN), anim="stamp")
        show(c, t, 35.59, CX, 960, MM("olha o ano inteiro", 66, NAVY), anim="up")
    elif t < 49.0:
        line(c, 130, BASE, 910, BASE, 6, INK)
        for x, t0, tv, v, col, cab, m in ((290, 37.0, 40.5, 36000, DGRAY, "sem férias", 12), (750, 42.08, 44.34, 37000, GREEN, "com férias", 11)):
            if t < t0:
                continue
            text(c, cab, x, BASE + 48, 54, MARKER, col)
            tm = 38.58 if m == 12 else 42.97
            for i in range(12):                      # 12 meses em pilha 3 x 4
                if t >= tm + i * 0.07:
                    a, b = i % 3, i // 3
                    f = i == 11 and m == 11
                    rrect(c, x - 138 + a * 94, BASE - 100 - b * 88, 86, 80, 10); fs(c, LYELLOW if f else col, 4)
                    text(c, "férias" if f else str(i + 1), x - 95 + a * 94, BASE - 62 - b * 88, 23 if f else 42, MARKER, INK if f else (1, 1, 1))
            show(c, t, tv, x, 505, MM(reais(v), 72, col), anim="stamp")
        show(c, t, 45.98, CX, 1105, H("+ R$ 1.000", 84, LGREEN, GREEN), anim="stamp")
        show(c, t, 47.39, CX, 1235, MM("e 1 mês a menos de trabalho", 54, INK), anim="up")
    elif t < 52.0:
        show(c, t, 49.22, CX, 430, MM("a ilusão é achar que", 60, INK), anim="up")
        show(c, t, 50.37, CX, 570, H("OS R$ 4.000", 100, PINKISH, RED), anim="stamp")
        show(c, t, 51.18, CX, 720, MM("são pra viagem", 70, RED), anim="up")
        show(c, t, 51.31, CX, 1030, sc(suitcase, s=1.3), anim="pop")
    elif t < 64.0:
        show(c, t, 52.42, CX, 420, MM("caiu o dinheiro?", 66, INK), anim="up")
        show(c, t, 54.04, CX, 555, H("SEPARA R$ 3.000", 86, LBLUE, NAVY), anim="stamp")
        for t0, s, y in ((56.71, "aluguel", 690), (57.52, "luz", 775), (58.25, "mercado", 860)):
            show(c, t, t0, 330, y - 4, sc(check_icon, 34), anim="pop"); show(c, t, t0, 395, y, L(s, 58), anim="left", d=0.3)
        show(c, t, 59.31, CX, 955, T("até o próximo salário", 50, DGRAY), anim="up")
        show(c, t, 60.89, CX, 1080, MM("pra gastar sem culpa:", 60, INK), anim="up")
        show(c, t, 62.43, CX, 1205, H("O TERÇO: R$ 1.000", 80, LGREEN, GREEN), anim="stamp")
    else:
        text(c, "VOLTOU DE FÉRIAS:", CX, 250, 76, MARKER, NAVY)
        show(c, t, 66.42, CX, 420, MM("COM DINHEIRO", 94, GREEN), anim="stamp")
        show(c, t, 67.11, CX, 535, MM("ou", 60, DGRAY), anim="pop")
        show(c, t, 67.62, CX, 660, MM("LISO?", 120, RED), anim="stamp")
        show(c, t, 68.17, 650, 960, H("COMENTA AÍ", 82), anim="stamp")
        other(c, t, 230, 1290, 0.75, [(64, "think"), (67.6, "shrug")], [(64, "happy"), (67.6, "sad")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
