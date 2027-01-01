"""Insalubridade: quem tem direito. Só TikTok: vertical, ~96 s, ESTILO CADERNO. Três barras (10, 20, 40%), profissões com ícone e checklist. Fontes em contas.py."""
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


def pilha(c, t, x, base, esc, segs, w=280, size=38, d=0.45):
    """segs: (t0, valor, cor, rótulo). Devolve o topo."""
    y = base
    for t0, v, col, lab in segs:
        if t < t0:
            continue
        k = ease_out(prog(t, t0, d)); h = v * esc * k
        if h >= 3:
            rrect(c, x - w / 2, y - h, w, h, min(10, h / 2)); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
            if k > 0.85 and lab:
                text(c, lab, x, y - h / 2 - 2, size, MARKER, (1, 1, 1))
        y -= h
    return y



# ---------- ícones das profissões (centrados em 0,0, ~ +-75 px) ----------
def i_lixo(c):
    poly(c, [(-55, -30), (-20, -48), (20, -48), (55, -30), (70, 55), (35, 75), (-35, 75), (-70, 55)]); fs(c, DGRAY, 6)
    poly(c, [(-22, -48), (-34, -76), (34, -76), (22, -48)]); fs(c, DGRAY, 6)
    line(c, -24, -48, 24, -48, 9, GOLD); line(c, -28, -15, -36, 45, 5, LGRAY)


def i_cruz(c):
    rrect(c, -72, -72, 144, 144, 26); fs(c, WHITE, 6)
    poly(c, [(-18, -50), (18, -50), (18, -18), (50, -18), (50, 18), (18, 18), (18, 50), (-18, 50), (-18, 18), (-50, 18), (-50, -18), (-18, -18)]); fs(c, RED, 4)


def i_frio(c):
    import math
    circle(c, 0, 0, 76, LBLUE, 6)
    for i in range(6):
        a = math.pi / 3 * i; x, y = math.cos(a), math.sin(a)
        line(c, 0, 0, 56 * x, 56 * y, 8, NAVY)
        for s in (-1, 1):
            b = a + s * 0.75
            line(c, 34 * x, 34 * y, 34 * x + 20 * math.cos(b), 34 * y + 20 * math.sin(b), 6, NAVY)


def i_som(c):
    poly(c, [(-70, -22), (-40, -22), (-5, -58), (-5, 58), (-40, 22), (-70, 22)]); fs(c, ORANGE, 6)
    for k, r in enumerate((26, 48, 70)):
        c.new_sub_path(); c.arc(5, 0, r, -0.75, 0.75); rgb(c, INK); c.set_line_width(8); c.stroke()


def i_vaso(c):
    rrect(c, -58, -74, 50, 80, 8); fs(c, WHITE, 6)
    poly(c, [(-60, 2), (68, 2), (48, 48), (6, 56), (14, 76), (-48, 76), (-42, 46)]); fs(c, WHITE, 6)
    rrect(c, -66, -8, 138, 16, 8); fs(c, LBLUE, 5)


def i_esgoto(c):
    circle(c, 0, 0, 74, LGRAY, 7); circle(c, 0, 0, 56, DGRAY, 5)
    for x in (-30, -10, 10, 30):
        line(c, x, -34, x, 34, 8, LGRAY)


def i_pistola(c):
    rrect(c, -50, -34, 84, 36, 8); fs(c, LGRAY, 6)
    poly(c, [(-44, 0), (-14, 0), (-22, 66), (-54, 66)]); fs(c, DGRAY, 6)
    rrect(c, -20, -78, 42, 44, 8); fs(c, RED, 6)
    for dx, dy in ((54, -16), (68, -36), (70, 4), (82, -16), (60, -50), (60, 20)):
        circle(c, dx, dy, 7, RED, 0)


def i_lab(c):
    poly(c, [(-18, -72), (18, -72), (18, -18), (62, 68), (-62, 68), (-18, -18)]); fs(c, WHITE, 6)
    poly(c, [(-36, 18), (36, 18), (60, 65), (-60, 65)]); fs(c, GREEN, 4)
    line(c, -28, -74, 28, -74, 9, INK); circle(c, -8, 42, 8, WHITE, 0); circle(c, 18, 32, 6, WHITE, 0)


def i_calor(c):
    import math
    circle(c, 0, 0, 38, YELLOW, 6)
    for i in range(8):
        a = math.pi / 4 * i
        line(c, 52 * math.cos(a), 52 * math.sin(a), 76 * math.cos(a), 76 * math.sin(a), 9, ORANGE)


SFX = [(5.21, "tum"), (32.78, "tum"), (54.9, "tum"), (67.23, "soft_ding"), (87.05, "tum"), (92.87, "soft_ding")]


def prof(c, t, t0, y, ic, a, b=None, x=190):
    show(c, t, t0, x, y, sc(ic, s=0.78), anim="pop")
    show(c, t, t0 + 0.05, x + 95, y - (28 if b else 0), L(a, 54), anim="left", d=0.3)
    if b:
        show(c, t, t0 + 0.1, x + 95, y + 34, lambda c: text(c, b, 0, 0, 44, HAND, DGRAY, align="l"), anim="left", d=0.3)


def cena(c, t):
    if t < 91.2:
        text(c, "INSALUBRIDADE: VOCÊ TEM?", CX, 230, 60, MARKER, NAVY)
    if 16.0 <= t < 82.2:
        text(c, "mínimo de 2027: R$ 1.743 · NR-15 · valores antes dos descontos", CX, 305, 38, HAND, DGRAY)

    if t < 9.75:
        for i, (t0, ic, n) in enumerate(((0.0, i_lixo, "lixo"), (1.5, i_cruz, "hospital"), (2.5, i_frio, "câmara fria"), (3.55, i_som, "barulho alto"))):
            x, y = 290 + (i % 2) * 460, 450 + (i // 2) * 290
            on = t >= t0
            rrect(c, x - 205, y - 115, 410, 265, 26); fs(c, LYELLOW if on else WHITE, 5)
            c.save(); c.translate(x, y - 15); k = 1 + (0.12 * max(0, 1 - (t - t0) / 0.35) if on else 0); c.scale(k, k); ic(c); c.restore()
            text(c, n, x, y + 110, 46, MARKER, INK)
        if t < 8.15:
            show(c, t, 4.52, CX, 990, MM("pode ter até", 58, INK), anim="up")
            show(c, t, 5.21, CX, 1110, H("+ R$ 697 POR MÊS", 92, LGREEN, GREEN), anim="stamp")
        else:
            show(c, t, 8.23, CX, 1010, MM("e muita gente", 62, INK), anim="up")
            show(c, t, 8.88, CX, 1125, H("NEM CONFERE", 98, PINKISH, RED), anim="stamp")
    elif t < 16.0:
        show(c, t, 9.9, CX, 420, MM("o nome disso é", 60, INK), anim="up")
        show(c, t, 10.7, CX, 530, MM("adicional de", 78, NAVY), anim="up")
        show(c, t, 11.77, CX, 650, H("INSALUBRIDADE", 104), anim="stamp")
        show(c, t, 13.82, CX, 810, MM("trabalho exposto a algo", 58, INK), anim="up")
        show(c, t, 14.8, CX, 890, MM("que faz mal à saúde", 58, RED), anim="up")
        other(c, t, CX, 1300, 0.66, [(9, "stand"), (14.8, "head")], [(9, "happy"), (14.8, "sad")], shirt=ORANGE, fid=2)
    elif t < 35.75:
        B = 1010
        if t >= 22.8:
            line(c, 70, B, 970, B, 6, INK)
        if t < 22.8:
            show(c, t, 16.29, CX, 470, MM("são 3 graus", 84, INK), anim="up")
            show(c, t, 18.89, CX, 620, MM("em cima do salário mínimo", 58, INK), anim="up")
            show(c, t, 20.46, CX, 760, H("R$ 1.743", 120), anim="stamp")
        for x, t0, tv, v, p, n, col in ((195, 22.85, 24.82, 174, "10%", "mínimo", BLUE), (520, 27.11, 28.81, 348, "20%", "médio", ORANGE), (845, 30.9, 32.78, 697, "40%", "máximo", RED)):
            if t >= 22.8:
                show(c, t, t0, x, B + 46, MM(n, 54, col), anim="up")
                y = pilha(c, t, x, B, 0.72, ((t0 + 0.7, v, col, p),), w=250, size=64, d=0.6)
                show(c, t, tv, x, y - 48, MM("R$ {}".format(v), 68, col), anim="stamp")
        show(c, t, 34.66, CX, 1210, H("TODO MÊS", 96, LGREEN, GREEN), anim="stamp")
    elif t < 46.4:
        show(c, t, 35.9, CX, 420, H("QUEM COSTUMA TER 40%", 66, PINKISH, RED), anim="stamp")
        prof(c, t, 37.49, 590, i_lixo, "coletor de lixo")
        prof(c, t, 38.77, 770, i_esgoto, "rede de esgoto")
        prof(c, t, 40.57, 950, i_pistola, "pinta com pistola", "com solvente químico")
        prof(c, t, 42.19, 1130, i_vaso, "limpa banheiro público", "shopping, rodoviária...")
    elif t < 52.95:
        show(c, t, 46.7, CX, 420, H("QUEM COSTUMA TER 20%", 66, LYELLOW, INK), anim="stamp")
        prof(c, t, 47.55, 590, i_cruz, "enfermagem")
        prof(c, t, 48.44, 770, i_lab, "laboratório")
        prof(c, t, 49.51, 950, i_frio, "câmara fria")
        prof(c, t, 50.74, 1130, i_calor, "calor ou barulho", "acima do limite")
    elif t < 65.6:
        show(c, t, 53.48, CX, 410, H("TEM UMA PEGADINHA", 78), anim="stamp")
        show(c, t, 55.1, CX, 540, MM("não é o nome do cargo", 62, RED), anim="up")
        show(c, t, 56.72, CX, 640, MM("é o que você enfrenta", 62, GREEN), anim="up")
        if t < 61.5:
            other(c, t, 290, 1150, 0.72, [(50, "stand")], [(50, "happy")], shirt=BLUE, fid=2); other(c, t, 750, 1150, 0.72, [(50, "stand")], [(50, "happy")], shirt=BLUE, fid=3)
            show(c, t, 59.04, CX, 760, MM("2 mecânicos", 56, INK), anim="up")
            show(c, t, 60.06, 290, 1235, H("TEM", 66, LGREEN, GREEN), anim="stamp"); show(c, t, 60.66, 750, 1235, H("NÃO TEM", 66, PINKISH, RED), anim="stamp")
        else:
            show(c, t, 61.9, CX, 850, sc(shield, s=1.0), anim="pop")
            show(c, t, 62.49, CX, 1040, MM("proteção elimina o risco?", 56, INK), anim="up")
            show(c, t, 64.2, CX, 1160, H("O ADICIONAL PODE CAIR", 68, PINKISH, RED), anim="stamp")
    elif t < 82.2:
        show(c, t, 65.78, CX, 410, H("COMO SABER SE VOCÊ TEM", 64), anim="stamp")
        for t0, n, a, b, y in ((67.23, "1", "olha o holerite", 'procura "insalubridade"', 560), (70.24, "2", "pede o laudo no RH", None, 760), (77.88, "3", "não concordou?", "sindicato ou advogado", 1130)):
            show(c, t, t0, 170, y, lambda c, n=n: (circle(c, 0, 0, 54, GOLD, 6), text(c, n, 0, -2, 66, MARKER, INK)), anim="pop")
            show(c, t, t0 + 0.1, 255, y - (26 if b else 0), L(a, 62), anim="left", d=0.3)
            if b:
                show(c, t, t0 + 0.7, 255, y + 42, lambda c, b=b: text(c, b, 0, 0, 50, HAND, DGRAY, align="l"), anim="left", d=0.3)
        show(c, t, 72.67, CX, 885, T("desde abril de 2026, a empresa", 50, INK), anim="up")
        show(c, t, 75.27, CX, 965, H("TEM QUE DEIXAR DISPONÍVEL", 56, LGREEN, GREEN), anim="stamp")
    elif t < 91.2:
        for i, (t0, n) in enumerate(((83.03, "vigilante"), (83.85, "eletricista"), (84.87, "motoboy"))):
            other(c, t, 200 + i * 320, 680, 0.56, [(82, "stand")], [(82, "happy")], shirt=(NAVY, GOLD, RED)[i], fid=i + 1)
            show(c, t, t0, 200 + i * 320, 745, MM(n, 48, INK), anim="up")
        show(c, t, 85.98, CX, 860, MM("costuma ser outro:", 58, INK), anim="up")
        show(c, t, 87.05, CX, 975, H("PERICULOSIDADE", 90), anim="stamp")
        show(c, t, 88.28, CX, 1100, MM("30% do salário-base", 66, GREEN), anim="stamp")
        show(c, t, 89.86, CX, 1215, MM("e os dois não somam", 60, RED), anim="up")
    else:
        text(c, "QUAL É A SUA", CX, 260, 96, MARKER, NAVY); text(c, "PROFISSÃO?", CX, 375, 110, MARKER, NAVY)
        for i, ic in enumerate((i_lixo, i_cruz, i_frio, i_pistola, i_vaso)):
            show(c, t, 91.3 + i * 0.12, 150 + i * 185, 570, sc(ic, s=0.85), anim="pop")
        show(c, t, 92.87, 650, 800, H("COMENTA AÍ", 84), anim="stamp")
        show(c, t, 93.85, 650, 960, MM("e manda pra quem", 54, INK), anim="up"); show(c, t, 94.5, 650, 1035, MM("trabalha nessas", 54, INK), anim="up")
        other(c, t, 230, 1290, 0.75, [(91, "think"), (92.9, "shrug")], [(91, "happy")], shirt=ORANGE, fid=2, look=0.4)


SCENES = [(0.0, 999.0, cena)]
