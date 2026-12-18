from extra2 import *

def robber(c, x, y, s, t, kind="banda1", expr="smug", arms="down", d=1, prop=None):
    person(c, x, y, s, kind, expr, t, arms, d, bob=False, prop=prop)
    # pasamontañas no: sombrero de los 60
    hy = y - 150 * s - 140 * s - 70 * s
    rrect(c, x - 110 * s, hy - 70 * s, 220 * s, 26 * s, 10 * s); fill_out(c, (0.2, 0.18, 0.16), 6 * s)
    rrect(c, x - 70 * s, hy - 135 * s, 140 * s, 75 * s, 18 * s); fill_out(c, (0.2, 0.18, 0.16), 6 * s)

def board_scene(c, t):
    farm_inside(c, t)
    monopoly(c, 540, 960, 1.1, -0.05)

def hook(c, t, L):
    board_scene(c, t)
    for i in range(6):
        money(c, 300 + i * 90, 1090 + (i % 2) * 20, 0.8, 0.3 * i)
    robber(c, 200, 1880, 1.0, t, "banda1", "happy", "wave")
    robber(c, 880, 1880, 1.0, t, "banda2", "smug", "down", -1)
    fingerprint(c, 620, 900, 1.0 + 0.05 * math.sin(t * 4), t)
    portada(c, t, "LOS DELATÓ UN", "MONOPOLY")

def tren(c, t, L):
    countryside(c, t, night=True)
    rails(c, 1450)
    train(c, W - t * 260, 1420, 0.7, t, 3)
    label_box(c, W / 2, 230, "INGLATERRA · 1963", 76, (1, 1, 1), s=pop(t), rot=-0.03)

def senal(c, t, L):
    countryside(c, t, night=True)
    rails(c, 1600)
    glove = t > L * 0.3
    red = t > L * 0.65
    signal(c, 620, 1250, 1.6, green=not glove, red=red, glove=glove)
    robber(c, 260, 1880, 1.05, t, "banda1", "smug", "hip")
    if red:
        label_box(c, 820, 1500, "¡PILAS!", 70, (1, 0.85, 0.15), s=pop(t - L * 0.65), rot=0.04)
    label_box(c, W / 2, 230, "LUZ ROJA FALSA", 80, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), -0.03)

def frena(c, t, L):
    countryside(c, t, night=True)
    rails(c, 1450)
    k = ease(t / (L * 0.6))
    train(c, 700 - k * 500, 1420, 0.7, t, 3)
    signal(c, 220, 1400, 0.9, green=False, red=True, glove=True)
    if t > L * 0.5:
        label_box(c, W / 2, 400, "¡TRAMPA!", 110, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.5), 0.04)

def sacos(c, t, L):
    countryside(c, t, night=True)
    rails(c, 1450)
    train(c, -300, 1420, 0.7, t, 2)
    n = int(t / L * 10) + 1
    for i in range(min(n, 8)):
        mailsack(c, 300 + (i % 4) * 160, 1720 - (i // 4) * 150, 0.8, (i % 3 - 1) * 0.15)
    robber(c, 860, 1880, 1.0, t, "banda2", "happy", "hold", -1, prop=lambda c, x, y, s: mailsack(c, x - 20, y + 20, 0.6))
    label_box(c, W / 2, 230, "+100 SACOS", 96, (1, 0.85, 0.15), s=pop(t), rot=0.03)

def botin(c, t, L):
    farm_inside(c, t)
    random.seed(3)
    for i in range(16):
        k = (t * 0.6 + i / 16) % 1
        money(c, 80 + random.random() * 920, -60 + k * 1300, 1.2, k * 6 + i)
    s = pop(t)
    c.save(); c.translate(W / 2, 560); c.scale(s, s)
    burst(c, 0, 0, 280, (1, 0.85, 0.15), 16)
    text(c, "£2,6", 0, -50, 150, OUT, "Anton", 0)
    text(c, "MILLONES", 0, 85, 64, OUT, "Anton", 0)
    c.restore()
    robber(c, 540, 1880, 1.05, t, "banda1", "happy", "up")

def granja(c, t, L):
    if t < L * 0.4:
        farmhouse(c, t, night=False)
        label_box(c, W / 2, 230, "LA GRANJA", 96, (1, 1, 1), (0.2, 0.45, 0.3), pop(t), -0.03)
    else:
        board_scene(c, t)
        for i in range(5):
            money(c, 330 + i * 100, 1100, 0.8, 0.2 * i)
        robber(c, 200, 1880, 1.0, t, "banda1", "happy", "wave")
        robber(c, 880, 1880, 1.0, t, "banda2", "happy", "hold", -1, prop=lambda c, x, y, s: money(c, x - 20, y, 0.8))
        label_box(c, W / 2, 230, "DINERO DE VERDAD", 76, (1, 0.85, 0.15), s=pop(t - L * 0.4), rot=0.03)

def limpian(c, t, L):
    farm_inside(c, t)
    robber(c, 400, 1880, 1.05, t, "banda1", "normal", "hold", 1,
           prop=lambda c, x, y, s: (rrect(c, x - 50 + math.sin(t * 12) * 30, y - 40, 100, 70, 14), fill_out(c, (1, 0.9, 0.3), 6)))
    for i in range(5):
        a = (t * 2 + i) % 1
        star(c, 620 + i * 80, 1000 - a * 120, 18 * (1 - a), (1, 1, 1))
    label_box(c, W / 2, 230, "NI UNA HUELLA", 90, (1, 1, 1), s=pop(t), rot=-0.03)

def huellas(c, t, L):
    board_scene(c, t)
    if t > L * 0.45:
        ketchup(c, 860, 1180, 1.3 * pop(t - L * 0.45))
        fingerprint(c, 880, 1150, 0.7, t)
    fingerprint(c, 600, 930, 1.1, t)
    magnifier(c, 560 + math.sin(t * 2) * 40, 920, 1.3)
    person(c, 220, 1880, 1.05, "poli", "smug", t, "hip", bob=False)
    label_box(c, W / 2, 230, "¡HUELLAS!", 100, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), 0.03)

def cta(c, t, L):
    board_scene(c, t)
    c.save(); c.rectangle(0, 0, W, H); c.clip(); bars(c); c.restore()
    robber(c, 300, 1880, 1.0, t, "banda1", "sad", "down")
    robber(c, 780, 1880, 1.0, t, "banda2", "confused", "down", -1)
    question_box(c, t, "¿GOLPE MAESTRO", "O CHAPUZA?")

SCENES = dict(hook=hook, tren=tren, senal=senal, frena=frena, sacos=sacos, botin=botin,
              granja=granja, limpian=limpian, huellas=huellas, cta=cta)
