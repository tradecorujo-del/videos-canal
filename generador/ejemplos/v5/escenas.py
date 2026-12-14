from extra import *

def galeria(c, t, empties=()):
    wall(c, (0.75, 0.85, 0.78), (0.5, 0.32, 0.2))
    spots = [(70, 330, 240, 300, "barco"), (420, 280, 260, 360, "dama"), (790, 330, 220, 300, "paisaje")]
    for i, (x, y, w, h, k) in enumerate(spots):
        frame(c, x, y, w, h, k, empty=i in empties)

def door_scene(c, t, open_=False):
    night_sky(c, t)
    building(c, "MUSEO", True, signcol=(0.2, 0.4, 0.3))
    street(c)
    if open_:
        rrect(c, W / 2 - 100, 1060, 200, 340, 14); fill_out(c, (1, 0.9, 0.5))

def hook(c, t, L):
    op = t > L * 0.55
    door_scene(c, t, op)
    person(c, 300, 1620, 0.95, "falsopoli", "smug", t, "down")
    person(c, 780, 1620, 0.95, "falsopoli", "smug", t, "down", -1)
    if op:
        person(c, W / 2, 1400, 0.6, "guardia", "happy", t, "wave")
        label_box(c, W / 2, 700, "ERROR", 120, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.55), -0.08)
    text(c, "¿POLICÍAS?", W / 2, 170, 110, (0.6, 0.8, 1), "Anton", 14)

def fecha(c, t, L):
    door_scene(c, t)
    random.seed(8)
    for i in range(30):
        ph = (t * 0.4 + i / 30) % 1
        rgb(c, (0.2, 0.8, 0.3) if i % 2 else (1, 0.85, 0.2)); c.rectangle(random.random() * W, ph * 1500, 16, 26); c.fill()
    label_box(c, W / 2, 330, "BOSTON · 18/03/1990", 80, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.05)
    label_box(c, W / 2, 1650, "SAN PATRICIO", 70, (0.2, 0.7, 0.35), (1, 1, 1), pop(t - 0.4) if t > 0.4 else 0.01, 0.04)

def excusa(c, t, L):
    door_scene(c, t, True)
    person(c, 300, 1620, 1.0, "falsopoli", "normal", t, "hip")
    person(c, 780, 1620, 1.0, "guardia", "normal", t, "down", -1)
    label_box(c, 330, 900, "¡DISTURBIOS!", 62, (1, 1, 1), s=pop(t), rot=-0.04)
    if t > L * 0.55:
        label_box(c, W / 2, 400, "FALSOS", 120, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.55), 0.06)

def atan(c, t, L):
    rgb(c, (0.35, 0.36, 0.4)); c.rectangle(0, 0, W, H); c.fill()
    for r in range(16):
        for q in range(6):
            rrect(c, q * 200 + (100 if r % 2 else 0) - 60, r * 120, 190, 110, 6); rgb(c, (0.4, 0.41, 0.46)); c.fill()
    rgb(c, (0.25, 0.26, 0.3)); c.rectangle(0, 1350, W, H); c.fill()
    for x in (330, 750):
        person(c, x, 1600, 1.0, "guardia", "scared", t, "down", bob=False)
        for i in range(3):
            rrect(c, x - 115, 1330 + i * 60, 230, 22, 10); fill_out(c, (0.7, 0.7, 0.72), 5)
    label_box(c, W / 2, 400, "SÓTANO", 100, s=pop(t))

def minutos(c, t, L):
    galeria(c, t)
    p = t / L
    person(c, 200 + p * 300, 1650, 1.0, "falsopoli", "happy", t, "wave")
    person(c, 850 - p * 200, 1650, 1.0, "falsopoli", "smug", t, "hip", -1)
    m = int(min(1, t / (L * 0.9)) * 81)
    c.save(); c.translate(W / 2, 950)
    c.arc(0, 0, 150, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 10)
    a = -math.pi / 2 + m / 81 * 2 * math.pi
    c.move_to(0, 0); c.arc(0, 0, 130, -math.pi / 2, a); c.close_path(); rgb(c, (0.9, 0.2, 0.25), 0.8); c.fill()
    text(c, f"{m}'", 0, 0, 90, (1, 1, 1), "Anton", 10)
    c.restore()

def obras(c, t, L):
    n = min(3, int(t / (L * 0.25)))
    galeria(c, t, empties=tuple(range(n)))
    person(c, 300, 1650, 1.0, "falsopoli", "smug", t, "hold", 1,
           prop=lambda c, x, y, s: frame(c, x - 10, y - 60, 120, 90, "dama"))
    person(c, 780, 1650, 1.0, "falsopoli", "happy", t, "up", -1)
    label_box(c, W / 2, 900, f"{min(13, int(t / (L * 0.85) * 13))} OBRAS", 80, s=pop(t))

def valor(c, t, L):
    galeria(c, t, empties=(0, 1, 2))
    rgb(c, (0, 0, 0), 0.4); c.rectangle(0, 0, W, H); c.fill()
    s = pop(t)
    c.save(); c.translate(W / 2, 900); c.scale(s, s)
    burst(c, 0, 0, 300, (0.55, 0.9, 0.5), 20)
    text(c, "500", 0, -40, 170, (1, 1, 1), "Anton", 12)
    text(c, "MILLONES $", 0, 100, 60, (1, 1, 1), "Anton", 8)
    c.restore()

def nada(c, t, L):
    rgb(c, (0.85, 0.85, 0.9)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(4):
        y0 = 300 + i * 260
        c.save(); c.translate(W / 2, y0); c.rotate((i - 1.5) * 0.04)
        rrect(c, -300, -100, 600, 200, 16); fill_out(c, (0.92, 0.85, 0.7), 8)
        yr = [1995, 2005, 2015, 2025][i]
        if t > i * 0.35:
            text(c, f"{yr}: NADA", 0, 0, 80, (0.4, 0.35, 0.3), "Anton", 0)
        c.restore()
    person(c, W / 2, 1720, 1.0, "poli", "sad", t, "down")

def marcos(c, t, L):
    galeria(c, t, empties=(0, 1, 2))
    person(c, 300, 1650, 1.0, "r2", "sad", t, "down")
    person(c, 780, 1650, 1.0, "r3", "sad", t, "down", -1)
    if t > L * 0.4:
        label_box(c, W / 2, 900, "MARCOS VACÍOS", 76, (1, 1, 1), s=pop(t - L * 0.4), rot=-0.03)

def recompensa(c, t, L):
    rgb(c, (0.92, 0.9, 0.84)); c.rectangle(0, 0, W, H); c.fill()
    random.seed(11)
    for i in range(8):
        ph = (t * 0.5 + i / 8) % 1
        money(c, 100 + random.random() * 880, 150 + ph * 1600, 1.0, ph * 6 + i)

    c.save(); c.translate(W / 2, 950); c.rotate(-0.02)
    c.rectangle(-380, -620, 760, 1180); fill_out(c, (1, 0.98, 0.9), 10)
    text(c, "RECOMPENSA", 0, -520, 100, (0.85, 0.15, 0.2), "Anton", 0)
    frame(c, -150, -380, 300, 380, "dama")
    text(c, "10.000.000 $", 0, 230, 110, (0.2, 0.55, 0.25), "Anton", 0)
    c.restore()

def cta(c, t, L):
    door_scene(c, t)
    person(c, 300, 1620, 1.0, "falsopoli", "smug", t, "wave")
    person(c, 780, 1620, 1.0, "falsopoli", "smug", t, "hip", -1)
    label_box(c, W / 2, 400, "¿QUIÉN FUE?", 110, s=pop(t))

SCENES = dict(hook=hook, fecha=fecha, excusa=excusa, atan=atan, minutos=minutos, obras=obras, valor=valor,
              nada=nada, marcos=marcos, recompensa=recompensa, cta=cta)
