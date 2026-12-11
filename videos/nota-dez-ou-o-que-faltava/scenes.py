"""O nota dez ou o que faltava? Só TikTok: vertical 1080x1920, ~68 s, ESTILO CADERNO, tom provocativo.
Remodelagem de vídeo fora da curva (@nexveria_, "O nota dez ou o que faltava?", 3,4 mi de views com 103 mil seguidores,
72 mil compartilhamentos). Bruno (verde) nota dez; Lucas (laranja) o que faltava. Contas em contas.py."""
from engine import *  # noqa

VERTICAL = True

CX = 520
FY = 1280
XL, XR = 280, 760
PINKISH = (1, 0.8, 0.76)

SFX = [(4.99, "tum"), (19.36, "tum"), (51.13, "soft_ding"), (60.92, "tum")]
SFX_SKIP = ("anim:pop", "anim:drop", "anim:stamp", "anim:fade", "anim:up", "anim:left", "anim:right", "arrow", "appear", "key", "transition")


def floor(c):
    line(c, 40, FY + 6, 1040, FY + 6, 4, LGRAY)


def MM(s, size=60, col=INK):
    return lambda c: text(c, s, 0, 0, size, MARKER, col)


def L(s, size=50, col=INK, font=HAND):
    return lambda c: text(c, s, 0, 0, size, font, col, align="l")


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def contador(c, t, t0, d, v0, v1, x, y, size, col, fmt=reais):
    v = v0 if t < t0 else v0 + (v1 - v0) * ease_io(prog(t, t0, d))
    text(c, fmt(v), x, y, size, MARKER, col)


def bruno(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", -0.3)
    other(c, t, x, FY, s, poses, exprs, shirt=GREEN, fid=3, hair="tuft", **kw)


def lucas(c, t, x, s, poses, exprs, **kw):
    kw.setdefault("look", 0.3)
    other(c, t, x, FY, s, poses, exprs, shirt=ORANGE, fid=2, **kw)


def nomes(c, xb=XR, xl=XL):
    text(c, "BRUNO", xb, FY + 60, 44, MARKER, GREEN)
    text(c, "LUCAS", xl, FY + 60, 44, MARKER, ORANGE)


def prova(c, nota="10", col=GREEN):
    rrect(c, -80, -100, 160, 200, 8); fs(c, (1, 1, 1), 5)
    for y in (-50, -20, 10, 40):
        line(c, -55, y, 55, y, 4, LGRAY)
    c.arc(45, -70, 32, 0, 6.2832); fs(c, (1, 1, 1), 0, col)
    c.arc(45, -70, 32, 0, 6.2832); c.set_line_width(5); rgb(c, col); c.stroke()
    text(c, nota, 45, -60, 40, MARKER, col)


def caixa(c):
    rrect(c, -70, -55, 140, 110, 6); fs(c, (0.86, 0.68, 0.45), 5)
    line(c, -70, -15, 70, -15, 4)


# ======================================================================= CENAS
def s01(c, t):  # 0 - 6.8  gancho
    floor(c)
    show(c, t, -1.0, CX, 260, M("O QUE MAIS FALTAVA", 70, NAVY), anim="stamp")
    show(c, t, 1.58, CX, 350, M("NA SUA SALA", 70, NAVY), anim="stamp")
    show(c, t, 2.56, CX, 470, lambda c: hl(c, "vai ficar mais rico que você", 0, 0, 56, LYELLOW), anim="stamp")
    show(c, t, 4.99, CX, 620, MM("calma.", 70, RED), anim="stamp")
    show(c, t, 5.59, CX, 700, T("não é por faltar", 48, DGRAY), anim="up")
    # carteiras: uma vazia piscando "FALTOU"
    for i, x in enumerate((200, 420, 640, 860)):
        line(c, x - 60, 1205, x - 60, FY, 5); line(c, x + 60, 1205, x + 60, FY, 5)
    if (t % 1.0) < 0.6:
        text(c, "FALTOU", 640, 1120, 46, MARKER, RED)
    bruno(c, t, 420, 0.42, [(0, "stand")], [(0, "happy")])
    other(c, t, 200, FY, 0.42, [(0, "stand")], [(0, "neutral")], shirt=LBLUE, fid=5)
    other(c, t, 860, FY, 0.42, [(0, "stand")], [(0, "neutral")], shirt=PINK, fid=4, hair="long")
    for x in (200, 420, 640, 860):
        rrect(c, x - 80, 1190, 160, 24, 4); fs(c, (0.86, 0.68, 0.45), 4)


def s02(c, t):  # 6.8 - 19.2  os dois colegas
    floor(c)
    show(c, t, 6.91, CX, 250, lambda c: ribbon(c, "DOIS COLEGAS", NAVY, 60), anim="stamp")
    show(c, t, 8.7, XR, 400, MM("BRUNO", 60, GREEN), anim="stamp")
    show(c, t, 9.04, XR, 470, T("nunca faltava", 42, DGRAY), anim="up")
    show(c, t, 10.23, XR, 650, sc(prova, "10", GREEN, s=0.9), anim="pop")
    show(c, t, 11.85, XR, 830, T("sonho: emprego seguro", 40, NAVY), anim="up")
    show(c, t, 13.73, XL, 400, MM("LUCAS", 60, ORANGE), anim="stamp")
    show(c, t, 13.99, XL, 470, T("faltava 4ª e 5ª", 42, DGRAY), anim="up")
    show(c, t, 15.95, XL, 560, T("professores reclamavam", 38, RED), anim="up")
    show(c, t, 17.57, XL, 640, lambda c: hl(c, "aonde ele ia?", 0, 0, 48, LYELLOW), anim="stamp")
    line(c, CX, 370, CX, 880, 3, LGRAY)
    bruno(c, t, XR, 0.42, [(0, "stand"), (10.2, "thumb")], [(0, "happy")])
    lucas(c, t, XL, 0.42, [(0, "stand"), (17.6, "shrug")], [(0, "neutral"), (17.6, "grin")])
    nomes(c)


def s03(c, t):  # 19.2 - 31.2  a loja do tio
    floor(c)
    show(c, t, 19.36, CX, 250, lambda c: ribbon(c, "A LOJA DO TIO", ORANGE, 60), anim="stamp")
    for i, (t0, s) in enumerate(((20.96, "descarregava caixa"), (22.28, "atendia cliente"), (23.56, "anotava pedido"))):
        y = 390 + i * 80
        show(c, t, t0, 160, y, sc(check_icon, 32), anim="pop")
        show(c, t, t0 + 0.1, 210, y, L(s, 52, INK, MARKER), anim="left", d=0.3)
    show(c, t, 24.97, CX, 680, T("com 16 anos já sabia o que nenhuma prova ensina:", 40, DGRAY), anim="up")
    show(c, t, 28.43, CX, 780, lambda c: hl(c, "por que um cliente compra", 0, 0, 52, LGREEN, GREEN), anim="stamp")
    show(c, t, 29.75, CX, 870, lambda c: hl(c, "e por que o outro vai embora", 0, 0, 52, PINKISH, RED), anim="stamp")
    show(c, t, 20.96, 760, 1180, sc(caixa, s=0.9), anim="drop")
    lucas(c, t, 300, 0.45, [(0, "present"), (22.3, "wave"), (28.4, "finger_up")], [(0, "happy"), (28.4, "confident")])


def s04(c, t):  # 31.2 - 47.8  os anos passaram
    floor(c)
    show(c, t, 31.37, CX, 250, lambda c: ribbon(c, "OS ANOS PASSARAM", NAVY, 58), anim="stamp")
    show(c, t, 32.71, XR, 380, MM("22 ANOS", 50, DGRAY), anim="stamp")
    show(c, t, 34.29, XR, 460, T("empresa", 44, INK), anim="up")
    show(c, t, 35.36, XR, 550, MM("R$ 4.000", 66, GREEN), anim="stamp")
    show(c, t, 36.38, XR, 630, T("ganha bem...", 40, DGRAY), anim="up")
    show(c, t, 37.28, XR, 700, lambda c: hl(c, "espera ordens", 0, 0, 46, LYELLOW), anim="stamp")
    show(c, t, 38.56, XL, 460, T("1º negócio", 44, INK), anim="up")
    show(c, t, 40.56, XL, 550, MM("- R$ 8.000", 60, RED), anim="stamp")
    show(c, t, 42.65, XL, 630, MM("- R$ 12.000", 60, RED), anim="stamp")
    show(c, t, 44.38, XL, 730, lambda c: hl(c, "cada erro = uma aula", 0, 0, 44, LYELLOW), anim="stamp")
    show(c, t, 46.01, XL, 800, T("paga do próprio bolso", 38, DGRAY), anim="up")
    line(c, CX, 360, CX, 860, 3, LGRAY)
    bruno(c, t, XR, 0.42, [(0, "stand"), (35.4, "thumb"), (37.3, "stand")], [(0, "happy"), (37.3, "neutral")])
    lucas(c, t, XL, 0.42, [(0, "stand"), (40.6, "head"), (44.4, "finger_up")], [(0, "neutral"), (40.6, "desperate"), (44.4, "confident")])
    nomes(c)


def s05(c, t):  # 47.8 - 54.2  aos 30
    floor(c)
    show(c, t, 48.01, CX, 260, M("AOS 30", 90, NAVY), anim="stamp")
    show(c, t, 49.08, XR, 420, MM("BRUNO", 56, GREEN), anim="stamp")
    if t > 49.6:
        contador(c, t, 49.67, 0.9, 4000, 4700, XR, 520, 70, NAVY, fmt=lambda v: reais(round(v / 100) * 100))
    show(c, t, 50.2, XR, 590, T("por mês", 40, DGRAY), anim="up")
    show(c, t, 51.13, XL, 420, MM("LUCAS", 56, ORANGE), anim="stamp")
    if t > 51.8:
        contador(c, t, 51.94, 1.0, 0, 9000, XL, 520, 70, GREEN)
    show(c, t, 52.58, XL, 590, T("por mês, do próprio negócio", 36, DGRAY), anim="up")
    line(c, CX, 400, CX, 640, 3, LGRAY)
    bruno(c, t, XR, 0.45, [(0, "stand"), (51.9, "shrug")], [(0, "neutral"), (51.9, "worried")])
    lucas(c, t, XL, 0.45, [(0, "stand"), (51.9, "arms_up")], [(0, "neutral"), (51.9, "grin")])
    nomes(c)


def s06(c, t):  # 54.2 - 63.3  a lição
    floor(c)
    show(c, t, 54.33, CX, 280, T("o Bruno não errou em estudar", 52, DGRAY), anim="up")
    show(c, t, 56.14, CX, 380, lambda c: hl(c, "errou em achar que só a nota bastava", 0, 0, 46, PINKISH, RED), anim="stamp")
    show(c, t, 58.62, CX, 540, M("ESCOLA ENSINA", 72, NAVY), anim="stamp")
    show(c, t, 59.6, CX, 630, M("A RESPONDER PERGUNTA", 62, NAVY), anim="stamp")
    show(c, t, 60.92, CX, 770, M("A VIDA PAGA QUEM", 68, GREEN), anim="stamp")
    show(c, t, 62.03, CX, 870, lambda c: hl(c, "RESOLVE PROBLEMA", 0, 0, 72, LYELLOW), anim="stamp")
    hero(c, t, 820, FY, 0.42, [(0, "present_l"), (60.9, "finger_up")], [(0, "neutral"), (60.9, "confident")], look=-0.5)


def s07(c, t):  # 63.3 - fim
    floor(c)
    show(c, t, 63.48, CX, 300, M("NA SUA SALA, VOCÊ ERA", 62, NAVY), anim="stamp")
    show(c, t, 65.32, CX, 420, MM("O NOTA DEZ", 76, GREEN), anim="stamp")
    show(c, t, 65.87, CX, 500, MM("ou", 48, DGRAY), anim="fade")
    show(c, t, 66.17, CX, 580, MM("O QUE FALTAVA?", 76, ORANGE), anim="stamp")
    show(c, t, 67.06, CX, 740, lambda c: hl(c, "COMENTA AÍ", 0, 0, 82, LYELLOW), anim="stamp")
    bruno(c, t, XR, 0.45, [(0, "thumb")], [(0, "happy")])
    lucas(c, t, XL, 0.45, [(0, "thumb")], [(0, "grin")])
    nomes(c)


SCENES = [
    (0.0, 6.8, s01), (6.8, 19.2, s02), (19.2, 31.2, s03), (31.2, 47.8, s04),
    (47.8, 54.2, s05), (54.2, 63.3, s06), (63.3, 999.0, s07),
]
