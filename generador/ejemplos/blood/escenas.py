from extra2 import *

KINDS["blood"] = dict(body=(0.12, 0.12, 0.15), hair="long", hcol=(0.35, 0.2, 0.1), mustache=True, mcol=(0.35, 0.2, 0.1))
KINDS["esposa"] = dict(body=(0.55, 0.25, 0.45), hair="bun", hcol=(0.6, 0.35, 0.15))
KINDS["socio1"] = dict(body=(0.35, 0.3, 0.25), hair="long", hcol=(0.2, 0.15, 0.1))
KINDS["socio2"] = dict(body=(0.45, 0.2, 0.2), hair="short", hcol=(0.75, 0.5, 0.2))
KINDS["rey"] = dict(body=(0.6, 0.1, 0.2), hair="long", hcol=(0.12, 0.08, 0.06), mustache=True, mcol=(0.12, 0.08, 0.06))
KINDS["guardia2"] = dict(body=(0.75, 0.12, 0.15), hair="cap")

def collar(c, x, y, s):
    by = y - 150 * s
    rrect(c, x - 22 * s, by - 150 * s, 44 * s, 26 * s, 6 * s); fill_out(c, (1, 1, 1), 5 * s)

def cura(c, x, y, s, t, expr="smug", arms="down", d=1, prop=None):
    person(c, x, y, s, "blood", expr, t, arms, d, prop=prop)
    collar(c, x, y, s)

def crown(c, x, y, s, flat=0.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * (1 - 0.6 * flat))
    c.move_to(-120, 40); c.line_to(-130, -80); c.line_to(-65, -20); c.line_to(0, -110); c.line_to(65, -20); c.line_to(130, -80); c.line_to(120, 40); c.close_path()
    fill_out(c, (1, 0.8, 0.15), 8)
    rrect(c, -125, 20, 250, 45, 12); fill_out(c, (0.75, 0.12, 0.2), 7)
    for i, col in enumerate(((0.3, 0.6, 1), (0.2, 0.8, 0.4), (0.3, 0.6, 1))):
        c.arc(-70 + i * 70, 42, 14, 0, 2 * math.pi); fill_out(c, col, 4)
    for px in (-130, 0, 130):
        c.arc(px, -95 if px == 0 else -82, 14, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 4)
    c.restore()

def sceptre(c, x, y, s, rot=0, broken=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if broken > 0:
        c.save(); c.translate(-broken * 40, 0); rrect(c, -170, -14, 170, 28, 10); fill_out(c, (1, 0.8, 0.15), 6); c.restore()
        c.save(); c.translate(broken * 40, 0); rrect(c, 0, -14, 170, 28, 10); fill_out(c, (1, 0.8, 0.15), 6)
        c.arc(185, 0, 30, 0, 2 * math.pi); fill_out(c, (0.5, 0.3, 0.9), 6); c.restore()
    else:
        rrect(c, -170, -14, 340, 28, 10); fill_out(c, (1, 0.8, 0.15), 6)
        c.arc(185, 0, 30, 0, 2 * math.pi); fill_out(c, (0.5, 0.3, 0.9), 6)
    c.restore()

def orb(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 70, 0, 2 * math.pi); fill_out(c, (1, 0.8, 0.15), 8)
    line(c, [(-70, 0), (70, 0)], 8); line(c, [(0, -70), (0, 70)], 8)
    line(c, [(0, -70), (0, -130)], 10); line(c, [(-25, -105), (25, -105)], 10)
    c.restore()

def mallet(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -10, -20, 20, 200, 8); fill_out(c, (0.6, 0.4, 0.2), 6)
    rrect(c, -70, -70, 140, 70, 14); fill_out(c, (0.45, 0.45, 0.5), 7)
    c.restore()

def tower(c, t):
    sky(c)
    cloud(c, 140 + (t * 8) % 200, 230, 1.0); cloud(c, 780, 360, 0.8)
    col = (0.85, 0.8, 0.68)
    c.rectangle(170, 620, 740, 800); fill_out(c, col)
    for tx in (120, 820):
        c.rectangle(tx, 460, 140, 960); fill_out(c, col)
        for k in range(3):
            c.rectangle(tx + k * 50, 420, 40, 50); fill_out(c, col, 7)
    for k in range(7):
        c.rectangle(170 + k * 106, 580, 60, 50); fill_out(c, col, 7)
    for i in range(2):
        for j in range(2):
            rrect(c, 300 + i * 360, 720 + j * 220, 100, 140, 50); fill_out(c, (0.25, 0.22, 0.3), 7)
    c.move_to(440, 1420); c.line_to(440, 1220); c.arc(540, 1220, 100, math.pi, 0); c.line_to(640, 1420); c.close_path(); fill_out(c, (0.35, 0.22, 0.15))
    c.rectangle(-20, 1420, W + 40, 600); fill_out(c, (0.45, 0.6, 0.35))
    line(c, [(150, 460), (150, 300)], 6); c.move_to(150, 300); c.line_to(250, 330); c.line_to(150, 360); c.close_path(); fill_out(c, (0.85, 0.15, 0.2), 5)

def jewel_room(c, t, grille=1.0, items=True):
    wall(c, (0.55, 0.5, 0.48), (0.4, 0.3, 0.22))
    rrect(c, 190, 420, 700, 560, 20); fill_out(c, (0.3, 0.2, 0.15), 10)
    rrect(c, 230, 460, 620, 480, 12); fill_out(c, (0.55, 0.1, 0.15), 6)
    if items:
        crown(c, 540, 640, 1.0)
        sceptre(c, 540, 820, 0.9)
        orb(c, 380, 820, 0.6); orb(c, 700, 820, 0.6)
    if grille > 0:
        for i in range(8):
            x = 240 + i * 85
            line(c, [(x, 460 - (1 - grille) * 480), (x, 940 - (1 - grille) * 480)], 12, (0.25, 0.25, 0.28))

def hook(c, t, L):
    jewel_room(c, t, 0, False)
    cura(c, 300, 1880, 1.1, t, "smug", "hold", prop=lambda c, x, y, s: mallet(c, x, y - 60 * s, s * 0.8, -0.4 + math.sin(t * 10) * 0.3))
    crown(c, 760, 1700, 0.9, 0.5 + 0.3 * math.sin(t * 10))
    portada(c, t, "APLASTÓ LA CORONA", "DEL REY")

def torre(c, t, L):
    tower(c, t)
    label_box(c, W / 2, 230, "TORRE DE LONDRES", 80, (1, 1, 1), s=pop(t), rot=-0.03)
    person(c, 240, 1880, 1.0, "r1", "happy", t, "down")
    person(c, 840, 1880, 1.0, "r2", "happy", t, "down", -1)
    if t > L * 0.5:
        label_box(c, W / 2, 1550, "ENTRADA: 1 MONEDA", 60, (1, 0.85, 0.15), s=pop(t - L * 0.5), rot=0.03)

def cura_sc(c, t, L):
    tower(c, t)
    k = ease(min(1, t / (L * 0.6)))
    cura(c, -150 + k * 450, 1880, 1.05, t, "smug", "wave")
    person(c, -350 + k * 450 + 900 * 0 + 520, 1880, 1.0, "esposa", "happy", t, "down", -1)
    label_box(c, W / 2, 230, "1671", 110, (1, 1, 1), s=pop(t), rot=-0.03)
    if t > L * 0.5:
        label_box(c, 300, 900, "¿UN CURA?", 70, (1, 0.85, 0.15), s=pop(t - L * 0.5), rot=-0.05)

def amigo(c, t, L):
    wall(c, (0.9, 0.8, 0.65), (0.55, 0.35, 0.2))
    person(c, 760, 1880, 1.0, "abuelo", "happy", t, "down", -1)
    cura(c, 300, 1880, 1.05, t, "happy", "hold", prop=lambda c, x, y, s: paper(c, x, y - 40 * s, s * 0.6))
    label_box(c, 760, 900, "77 AÑOS", 90, (1, 1, 1), s=pop(t), rot=0.04)
    if t > L * 0.55:
        label_box(c, W / 2, 330, "¿BODA? ¡CLARO!", 80, (1, 0.6, 0.75), s=pop(t - L * 0.55), rot=-0.03)

def golpe(c, t, L):
    k = ease(min(1, t / (L * 0.7)))
    jewel_room(c, t, 1 - k)
    person(c, 830, 1880, 0.95, "abuelo", "scared", t, "down", -1)
    for yy in (1700, 1760):
        line(c, [(720, yy), (940, yy)], 14, (0.75, 0.6, 0.35))
    cura(c, 300, 1880, 1.05, t, "smug", "hip")
    label_box(c, W / 2, 230, "¡AL ATAQUE!", 90, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), -0.03)

def martillo(c, t, L):
    jewel_room(c, t, 0, False)
    if t < L * 0.5:
        hit = abs(math.sin(t * 9))
        crown(c, 330, 1700, 0.95, min(1, t / (L * 0.5)))
        cura(c, 220, 1880, 0.0001, t)
        mallet(c, 330, 1500 - hit * 120, 1.1, 0)
        burst(c, 330, 1640, 80 * hit, (1, 1, 1), 10)
        label_box(c, W / 2, 230, "¡PLAF!", 110, (1, 0.85, 0.15), s=pop(t), rot=0.04)
    else:
        b = ease(min(1, (t - L * 0.5) / (L * 0.3)))
        sceptre(c, 400, 1650, 1.1, 0, b)
        person(c, 850, 1880, 0.95, "socio2", "smug", t, "hip", -1)
        label_box(c, W / 2, 230, "CETRO PARTIDO", 90, (1, 0.85, 0.15), s=pop(t - L * 0.5), rot=-0.03)

def orbe(c, t, L):
    jewel_room(c, t, 0, False)
    k = ease(min(1, t / (L * 0.6)))
    orb(c, 540, 1200 + k * 420, 0.8 - k * 0.3)
    person(c, 540, 1880, 1.12, "socio1", "smug" if k < 1 else "happy", t, "down")
    if t > L * 0.6:
        label_box(c, W / 2, 330, "¿PANTALONES?", 100, (1, 0.85, 0.15), s=pop(t - L * 0.6), rot=0.04)

def pillado(c, t, L):
    tower(c, t)
    k = ease(min(1, t / L))
    cura(c, 160 + k * 120, 1880, 1.0, t, "scared", "up")
    person(c, 600 + k * 60, 1880, 0.95, "guardia2", "smug", t, "down", -1)
    person(c, 860 + k * 30, 1880, 0.95, "guardia2", "smug", t, "down", -1)
    label_box(c, W / 2, 230, "¡ALARMA!", 110, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), 0.03)
    burst(c, 950, 520, 60 + 20 * math.sin(t * 12), (1, 0.85, 0.15), 10)

def perdon(c, t, L):
    wall(c, (0.75, 0.2, 0.25), (0.6, 0.45, 0.2))
    person(c, 760, 1880, 1.1, "rey", "happy", t, "wave", -1)
    crown(c, 760, 1440, 0.5)
    cura(c, 280, 1880, 1.0, t, "happy", "up")
    s = pop(t - L * 0.4) if t > L * 0.4 else 0
    if s:
        c.save(); c.translate(W / 2, 560); c.scale(s, s)
        burst(c, 0, 0, 270, (1, 0.85, 0.15), 16)
        text(c, "£500", 0, -40, 140, OUT, "Anton", 0)
        text(c, "AL AÑO", 0, 80, 60, OUT, "Anton", 0)
        c.restore()
    else:
        label_box(c, W / 2, 330, "PERDONADO", 100, (1, 1, 1), s=pop(t), rot=-0.03)

def cta(c, t, L):
    tower(c, t)
    question_box(c, t, "¿GENIO O", "SINVERGÜENZA?")
    cura(c, 300, 1880, 1.05, t, "smug", "wave")
    crown(c, 800, 1700, 0.8, 0.6)

SCENES = dict(hook=hook, torre=torre, cura=cura_sc, amigo=amigo, golpe=golpe, martillo=martillo,
              orbe=orbe, pillado=pillado, perdon=perdon, cta=cta)
