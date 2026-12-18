from extra2 import *

GANG = (("abuelo", 0), ("abuelo2", 1), ("abuelo3", 2))

def cane(c, x, y, s):
    line(c, [(x, y - 200 * s), (x, y)], 9 * s, (0.45, 0.28, 0.17))
    c.arc(x - 25 * s, y - 200 * s, 25 * s, math.pi, 2 * math.pi); rgb(c, (0.45, 0.28, 0.17)); c.set_line_width(9 * s); c.stroke()

def granny_gang(c, t, xs=(200, 540, 880), s=0.95, expr="smug", arms="down"):
    for (kind, i), x in zip(GANG, xs):
        person(c, x, 1880, s, kind, expr, t, arms, 1 if x < 540 else -1, bob=False)

def jewels(c, x, y, s, t):
    diamond(c, x - 50 * s, y, s, t)
    diamond(c, x + 50 * s, y + 10 * s, s * 0.8, t + 1, (1, 0.6, 0.8))
    c.arc(x, y - 60 * s, 30 * s, 0, 2 * math.pi); fill_out(c, (1, 0.85, 0.2), 6)

def hook(c, t, L):
    vault(c, t, opened=0.6, hole=False)
    granny_gang(c, t, expr="happy")
    cane(c, 300, 1880, 0.95)
    random.seed(5)
    for i in range(5):
        jewels(c, 150 + i * 190, 1050 + math.sin(t * 3 + i) * 15, 0.9, t + i)
    portada(c, t, "ABUELOS LADRONES:", "14 MILLONES")

def abuelos(c, t, L):
    london_street(c, t, night=False)
    granny_gang(c, t)
    cane(c, 300, 1880, 0.95)
    s = pop(t)
    c.save(); c.translate(260, 520); c.scale(s, s)
    burst(c, 0, 0, 170, (1, 0.85, 0.15), 14)
    text(c, "76", 0, -20, 120, OUT, "Anton", 0)
    text(c, "AÑOS", 0, 70, 46, OUT, "Anton", 0)
    c.restore()
    if t > L * 0.5:
        label_box(c, 740, 560, "+60 AÑOS", 84, (1, 1, 1), (0.85, 0.15, 0.2), pop(t - L * 0.5), 0.04)

def ascensor(c, t, L):
    elevator_shaft(c, t)
    k = ease(t / L)
    person(c, 540, 700 + k * 700, 0.9, "abuelo2", "scared", t, "up", bob=False)
    label_box(c, W / 2, 230, "SEMANA SANTA · 2015", 70, (1, 1, 1), s=pop(t), rot=-0.03)
    flag(c, 60, 1650, 1.0, "HATTON GARDEN", 64)

def taladro(c, t, L):
    holes = min(3, 1 + int(t / (L / 3)))
    prog = (t % (L / 3)) / (L / 3)
    concrete_wall(c, t, holes, prog)
    drill(c, 160, 1500, 1.0, t)
    person(c, 820, 1880, 1.0, "abuelo3", "normal", t, "hip", -1, bob=False)
    label_box(c, W / 2, 230, "50 CM DE HORMIGÓN", 72, (1, 0.85, 0.15), s=pop(t), rot=0.03)

def armario(c, t, L):
    concrete_wall(c, t, 3)
    cabinet(c, 540, 1100, 1.0)
    person(c, 820, 1880, 1.0, "abuelo", "angry" if t < L * 0.6 else "sad", t, "up", -1, bob=False)
    if t > L * 0.4:
        label_box(c, 540, 300, "NO SE MUEVE", 86, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.4), -0.03)

def vuelven(c, t, L):
    london_street(c, t, night=True)
    p = ease(t / (L * 0.6))
    granny_gang(c, t, xs=(-200 + p * 400, 140 + p * 400, 480 + p * 400), s=0.9, expr="smug")
    label_box(c, W / 2, 230, "OTRA NOCHE...", 90, (0.15, 0.15, 0.2), (1, 0.85, 0.15), pop(t), 0.03)
    if t > L * 0.65:
        label_box(c, W / 2, 1000, "¡ESTA VEZ SÍ!", 80, (0.2, 0.7, 0.35), (1, 1, 1), pop(t - L * 0.65), -0.04)

def cajas(c, t, L):
    vault(c, t, opened=min(1, t / L * 1.4), hole=False)
    person(c, 300, 1880, 1.0, "abuelo", "happy", t, "hold", 1, prop=lambda c, x, y, s: moneybag(c, x + 40, y + 30, 0.45))
    person(c, 780, 1880, 1.0, "abuelo2", "happy", t, "wave", -1, bob=False)
    s = pop(t - L * 0.3) if t > L * 0.3 else 0
    if s:
        c.save(); c.translate(W / 2, 1000); c.scale(s, s)
        burst(c, 0, 0, 190, (1, 0.85, 0.15), 14)
        text(c, "73", 0, -25, 120, OUT, "Anton", 0)
        text(c, "CAJAS", 0, 65, 50, OUT, "Anton", 0)
        c.restore()

def error(c, t, L):
    pub(c, t)
    person(c, 260, 1880, 1.0, "abuelo2", "happy", t, "wave", 1, bob=False)
    person(c, 600, 1880, 1.0, "abuelo3", "happy", t, "down", -1, bob=False)
    mic(c, 900, 1050, 1.3, t)
    if t < L * 0.45:
        car(c, 540, 860, 0.9, 1, (0.97, 0.97, 0.97))
        label_box(c, W / 2, 230, "SU PROPIO COCHE", 76, (1, 1, 1), (0.85, 0.15, 0.2), pop(t), -0.03)
    else:
        label_box(c, W / 2, 230, "LOS ESCUCHABAN", 80, (0.15, 0.3, 0.6), (1, 1, 1), pop(t - L * 0.45), 0.03)

def pillados(c, t, L):
    london_street(c, t, night=False)
    police_car(c, 820, 1700, 0.85, t, -1)
    granny_gang(c, t, xs=(160, 420, 650), s=0.85, expr="scared", arms="up")
    c.save(); c.rectangle(0, 0, W, H); c.clip()
    if t > L * 0.5:
        bars(c)
    c.restore()

def cta(c, t, L):
    vault(c, t, opened=1.0, hole=False)
    granny_gang(c, t, expr="smug")
    cane(c, 300, 1880, 0.95)
    question_box(c, t, "¿LEYENDAS O", "CHAPUCEROS?")

SCENES = dict(hook=hook, abuelos=abuelos, ascensor=ascensor, taladro=taladro, armario=armario, vuelven=vuelven,
              cajas=cajas, error=error, pillados=pillados, cta=cta)
