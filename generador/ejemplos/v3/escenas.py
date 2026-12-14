from extra import *

def hook(c, t, L):
    night_sky(c, t)
    plane_outside(c, W / 2 - 80 + t * 40, 500, 1.0, t, 1)
    py = 900 + t * 60
    parachute(c, 420, py, 1.0, t)
    person(c, 420, py + 260, 0.75, "traje", "smug", t, "up", bob=False)
    random.seed(5)
    for i in range(8):
        ph = (t * 0.6 + i / 8) % 1
        money(c, 150 + random.random() * 800, 900 + ph * 700, 0.9, ph * 7 + i)
    text(c, "200.000 $", W / 2, 170, 110, (0.55, 0.9, 0.5), "Anton", 14)

def fecha(c, t, L):
    sky(c)
    cloud(c, 100, 1300, 1.4); cloud(c, 650, 1500, 1.2)
    plane_outside(c, W / 2 - 200 + t * 80, 900, 1.1, t)
    label_box(c, W / 2, 330, "24 · 11 · 1971", 96, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.05)
    label_box(c, W / 2, 1650, "PORTLAND → SEATTLE", 64, s=pop(t - 0.3) if t > 0.3 else 0.01)

def nota(c, t, L):
    plane_inside(c, t)
    person(c, 300, 1500, 1.05, "traje", "smug", t, "hold", 1, prop=lambda c, x, y, s: paper(c, x + 20, y, 0.8, 0.2))
    person(c, 780, 1520, 1.0, "r4", "scared" if t > L * 0.5 else "normal", t, "down", -1)
    if t > L * 0.5:
        bomb_note(c, W / 2, 750, pop(t - L * 0.5))

def exige(c, t, L):
    plane_inside(c, t)
    person(c, W / 2, 1550, 1.15, "traje", "smug", t, "hip")
    s1 = pop(t) ; s2 = pop(t - 1.2) if t > 1.2 else 0
    c.save(); c.translate(280, 720); c.scale(s1, s1)
    burst(c, 0, 0, 200, (0.55, 0.9, 0.5), 16)
    text(c, "200.000 $", 0, 0, 66, (1, 1, 1), "Anton", 8)
    c.restore()
    if s2:
        c.save(); c.translate(800, 760); c.scale(s2, s2)
        burst(c, 0, 0, 180, (1, 0.6, 0.2), 16)
        text(c, "x4", 0, -30, 90, (1, 1, 1), "Anton", 8)
        text(c, "PARACAÍDAS", 0, 55, 34, (1, 1, 1), "Archivo Black", 5)
        c.restore()

def seattle(c, t, L):
    sky(c)
    rgb(c, (0.4, 0.42, 0.46)); c.rectangle(0, 1100, W, H); c.fill()
    line(c, [(0, 1100), (W, 1100)], 8)
    plane_outside(c, 560, 900, 1.0, t, 1)
    p = (t / L)
    for i, k in enumerate(("r1", "r2", "r3", "r4", "r1", "r3")):
        x = 160 - (p * 900) + i * 170 + 700
        if x < W + 100:
            person(c, x, 1600 + (i % 2) * 40, 0.6, k, "happy", t, "up")
    label_box(c, W / 2, 300, "36 PASAJEROS LIBRES", 64, s=pop(t))

def despega(c, t, L):
    sky(c, night=True)
    cloud(c, 120, 1500, 1.2)
    p = t / L
    plane_outside(c, 300 + p * 500, 1100 - p * 400, 1.0, t)
    label_box(c, W / 2, 300, "RUMBO A MÉXICO", 80, s=pop(t))

def salto(c, t, L):
    night_sky(c, t, stars=False)
    for i in range(10):
        x = (i * 137 + t * 900) % W; y = (i * 251 + t * 1400) % H
        line(c, [(x, y), (x - 20, y + 60)], 4, (0.6, 0.7, 1))
    if int(t * 2.5) % 5 == 0:
        rgb(c, (1, 1, 1), 0.35); c.rectangle(0, 0, W, H); c.fill()
    plane_outside(c, W / 2 + 120, 600, 1.0, t, min(1, t / 0.8))
    if t > L * 0.6:
        p = (t - L * 0.6)
        person(c, 260 - p * 40, 900 + p * 900, 0.6, "traje", "scared", t, "up", bob=False)
        if p > 0.15:
            text(c, "¡SALTA!", 720, 1000, 120, (1, 0.85, 0.15), "Anton", 12)

def nada(c, t, L):
    forest(c, t)
    rgb(c, (0.06, 0.07, 0.2), 0.45); c.rectangle(0, 0, W, H); c.fill()
    for i, x in enumerate((220, 520, 820)):
        person(c, x, 1600, 0.85, "poli", "confused", t, "down")
        qmark(c, x, 1000, 0.9, t + i)
    label_box(c, W / 2, 300, "NI RASTRO", 100, s=pop(t))

def nombre(c, t, L):
    rgb(c, (0.95, 0.92, 0.85)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(20):
        line(c, [(80, 900 + i * 50), (1000, 900 + i * 50)], 4, (0.7, 0.68, 0.62))
    c.save(); c.translate(W / 2, 520); c.rotate(-0.03)
    c.rectangle(-420, -300, 840, 600); fill_out(c, (1, 0.99, 0.95), 10)
    text(c, "EL DIARIO", 0, -220, 70, OUT, "Anton", 0)
    line(c, [(-380, -170), (380, -170)], 6)
    wrong = t > L * 0.4
    text(c, "D.B. COOPER" if wrong else "DAN COOPER", 0, -60, 110, (0.85, 0.15, 0.2) if wrong else OUT, "Anton", 0)
    c.rectangle(-150, 30, 300, 230); fill_out(c, (0.9, 0.9, 0.9), 6)
    c.restore()
    c.save(); c.translate(W / 2, 680); c.scale(0.55, 0.55)
    person(c, 0, 400, 1.0, "traje", "smug", t, "down", bob=False)
    c.restore()
    if wrong:
        label_box(c, W / 2, 1500, "¡ERROR DE LA PRENSA!", 64, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.4), 0.05)

def nino(c, t, L):
    river(c, t)
    person(c, 380, 1640, 0.8, "nino", "happy" if t > L * 0.4 else "normal", t, "up" if t > L * 0.4 else "down")
    if t > L * 0.4:
        s = pop(t - L * 0.4)
        for i in range(3):
            money(c, 650 + i * 90, 1450 - i * 30, 1.2 * s, -0.2 + i * 0.2)
        label_box(c, 700, 1120, "5.800 $", 80, (0.55, 0.9, 0.5), OUT, s, -0.06)
    label_box(c, W / 2, 300, "1980", 110, s=pop(t))

def final(c, t, L):
    rgb(c, (0.92, 0.9, 0.84)); c.rectangle(0, 0, W, H); c.fill()
    c.save(); c.translate(W / 2, 900); c.rotate(0.03)
    c.rectangle(-360, -520, 720, 960); fill_out(c, (1, 0.98, 0.9), 10)
    text(c, "SE BUSCA", 0, -430, 110, (0.85, 0.15, 0.2), "Anton", 0)
    c.restore()
    person(c, W / 2, 1150, 1.3, "traje", "smug", t, "down", bob=False)
    if t > L * 0.35:
        label_box(c, W / 2, 1520, "SIN RESOLVER", 100, (0.85, 0.15, 0.2), (1, 1, 1), pop(t - L * 0.35), -0.08)

def cta(c, t, L):
    night_sky(c, t)
    parachute(c, W / 2, 1050, 1.1, t)
    person(c, W / 2, 1340, 0.85, "traje", "smug", t, "wave", bob=False)
    label_box(c, W / 2, 330, "¿SOBREVIVIÓ?", 110, s=pop(t))

SCENES = dict(hook=hook, fecha=fecha, nota=nota, exige=exige, seattle=seattle, despega=despega, salto=salto,
              nada=nada, nombre=nombre, nino=nino, final=final, cta=cta)
