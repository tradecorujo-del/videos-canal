from extra2 import *

def bert(c, x, y, s, t, expr="smug", arms="down", d=1, prop=None):
    person(c, x, y, s, "bert", expr, t, arms, d, bob=False, prop=prop)

def nice(c, t):
    sky(c)
    rgb(c, (0.3, 0.6, 0.85)); c.rectangle(0, 820, W, 200); c.fill()
    for i in range(6):
        x = (i * 200 + t * 40) % (W + 100) - 50
        line(c, [(x, 880 + (i % 3) * 45), (x + 70, 880 + (i % 3) * 45)], 5, (0.7, 0.85, 1))
    building(c, "BANCO", False, 80, 920, 980, (0.98, 0.9, 0.75), (0.85, 0.15, 0.2))
    for x in (30, 1040):
        rrect(c, x - 12, 860, 24, 420, 8); fill_out(c, (0.55, 0.35, 0.2), 5)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.55
            line(c, [(x, 860), (x + math.cos(a) * 140, 860 + math.sin(a) * 90 + 40)], 14, (0.25, 0.55, 0.3))
    street(c)

def window_scene(c, t, L, jumped=False):
    office(c, t, window_open=jumped)
    desk(c, 330, 1700, 1.0)
    person(c, 250, 1880, 1.0, "juez", "confused" if jumped else "normal", t, "hold", 1,
           prop=lambda c, x, y, s: paper(c, x + 30, y - 20, 0.9))

def hook(c, t, L):
    office(c, t, window_open=True)
    desk(c, 330, 1700, 0.9)
    k = ease(t / L)
    bert(c, 760 + k * 120, 1650 - k * 120, 1.0, t, "happy", "up")
    burst(c, 780, 600, 120, (1, 0.85, 0.15), 12)
    portada(c, t, "SALTÓ DEL JUZGADO", "Y DESAPARECIÓ")

def bert_sc(c, t, L):
    nice(c, t)
    bert(c, 300, 1880, 1.12, t, "smug", "hold", prop=lambda c, x, y, s: briefcase(c, x + 40, y + 10, 0.7))
    label_box(c, W / 2, 230, "NIZA · FRANCIA", 80, (1, 0.97, 0.9), (0.15, 0.3, 0.6), pop(t), -0.03)
    if t > L * 0.55:
        s = pop(t - L * 0.55)
        c.save(); c.translate(780, 1620); c.scale(s, s)
        ellipse(c, 0, 0, 150, 50); fill_out(c, (0.35, 0.36, 0.4), 8)
        for i in range(-2, 3):
            line(c, [(i * 45, -35), (i * 45, 35)], 5)
        c.restore()

def tunel(c, t, L):
    sewer(c, t)
    for i, (x, kind) in enumerate(((330, "banda1"), (750, "banda2"))):
        person(c, x, 1880, 1.0, kind, "normal", t, "hold", 1 if i == 0 else -1,
               prop=lambda c, x2, y2, s, i=i: shovel(c, x2, y2, 0.8, 0.4 * math.sin(t * 6 + i)))
    label_box(c, W / 2, 230, "2 MESES CAVANDO", 80, (1, 0.85, 0.15), s=pop(t), rot=0.03)

def finde(c, t, L):
    vault(c, t, opened=min(1, t / L * 1.3), hole=True)
    bert(c, 330, 1880, 1.05, t, "happy", "hold", prop=lambda c, x, y, s: moneybag(c, x + 40, y + 30, 0.45))
    label_box(c, W / 2, 240, "JULIO · 1976", 80, (1, 1, 1), s=pop(t), rot=-0.03)

def picnic(c, t, L):
    vault(c, t, opened=1.0, hole=True)
    rrect(c, 200, 1560, 680, 60, 12); fill_out(c, (0.95, 0.95, 0.95), 7)
    for i in range(6):
        rgb(c, (0.85, 0.2, 0.2)); c.rectangle(210 + i * 113, 1565, 56, 50); c.fill()
    wine(c, 540, 1460, 1.0)
    sandwich(c, 330, 1480, 0.5, t)
    bert(c, 180, 1880, 0.95, t, "happy", "hold", prop=lambda c, x, y, s: wine(c, x + 10, y - 20, 0.6))
    person(c, 900, 1880, 0.95, "banda1", "happy", t, "wave", -1, bob=False)
    if t > L * 0.5:
        label_box(c, W / 2, 1000, "¡SALUD!", 90, (1, 0.85, 0.15), s=pop(t - L * 0.5), rot=0.04)

def pintada(c, t, L):
    graffiti_wall(c, t, ["SIN ARMAS,", "NI ODIO,", "NI VIOLENCIA"], ease(t / (L * 0.8)))
    bert(c, 820, 1880, 1.05, t, "smug", "wave", -1)

def botin(c, t, L):
    vault(c, t, opened=1.0, hole=True)
    random.seed(2)
    for i in range(14):
        k = (t * 0.6 + i / 14) % 1
        money(c, 100 + random.random() * 880, -60 + k * 1300, 1.2, k * 6 + i)
    s = pop(t)
    c.save(); c.translate(W / 2, 520); c.scale(s, s)
    burst(c, 0, 0, 260, (1, 0.85, 0.15), 16)
    text(c, "46", 0, -50, 160, OUT, "Anton", 0)
    text(c, "MILLONES", 0, 80, 64, OUT, "Anton", 0)
    c.restore()
    if t > L * 0.5:
        label_box(c, W / 2, 1650, "NUNCA APARECIÓ", 76, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.5), -0.03)

def juez(c, t, L):
    window_scene(c, t, L)
    bert(c, 800, 1880, 1.05, t, "smug", "down", -1)
    if t > L * 0.55:
        label_box(c, 800, 1000, "NADIE MIRA...", 64, (1, 1, 1), s=pop(t - L * 0.55), rot=0.04)

def salto(c, t, L):
    sky(c)
    rgb(c, (0.9, 0.85, 0.72)); c.rectangle(0, 0, 520, 1450); c.fill(); line(c, [(520, 0), (520, 1450)], 8)
    rrect(c, 170, 380, 260, 340, 10); fill_out(c, (0.55, 0.78, 0.95), 8)
    street(c)
    car(c, 380, 1600, 1.0, 1, (0.95, 0.85, 0.3))
    k = ease(t / (L * 0.45))
    if t < L * 0.5:
        bert(c, 300 + k * 60, 700 + k * 650, 0.85, t, "scared", "up")
    else:
        k2 = ease((t - L * 0.5) / (L * 0.5))
        motorcycle(c, 700 + k2 * 520, 1760, 1.0)
        bert(c, 700 + k2 * 520, 1620, 0.7, t, "happy", "wave")
    label_box(c, 800, 240, "¡FUGA!", 100, (0.9, 0.2, 0.25), (1, 1, 1), pop(t), 0.04)

def cta(c, t, L):
    nice(c, t)
    motorcycle(c, 760, 1880, 0.9, -1)
    bert(c, 330, 1880, 1.1, t, "smug", "wave")
    question_box(c, t, "¿GENIO O", "CARADURA?")

SCENES = dict(hook=hook, bert=bert_sc, tunel=tunel, finde=finde, picnic=picnic, pintada=pintada,
              botin=botin, juez=juez, salto=salto, cta=cta)
