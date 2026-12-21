from extra2 import *

KINDS["dioni"] = dict(body=(0.22, 0.3, 0.5), hair="bald")
KINDS["dionipel"] = dict(body=(0.22, 0.3, 0.5), hair="long", hcol=(0.98, 0.82, 0.3))
KINDS["dionilujo"] = dict(body=(0.98, 0.98, 0.98), hair="long", hcol=(0.98, 0.82, 0.3))
KINDS["compa1"] = dict(body=(0.22, 0.3, 0.5), hair="short", hcol=(0.25, 0.18, 0.1), mustache=True, mcol=(0.25, 0.18, 0.1))
KINDS["compa2"] = dict(body=(0.22, 0.3, 0.5), hair="slick", hcol=(0.15, 0.12, 0.1))

def van(c, x, y, s, d=1, open_=False):
    c.save(); c.translate(x, y); c.scale(s * d, s)
    rrect(c, -300, -330, 600, 300, 26); fill_out(c, (0.85, 0.86, 0.88), 9)
    rrect(c, 180, -300, 150, 270, 30); fill_out(c, (0.85, 0.86, 0.88), 9)
    rrect(c, 205, -280, 100, 90, 12); fill_out(c, (0.6, 0.82, 0.98), 6)
    c.rectangle(-300, -230, 480, 60); rgb(c, (0.18, 0.32, 0.58)); c.fill()
    for wx in (-180, 200):
        c.arc(wx, -30, 55, 0, 2 * math.pi); fill_out(c, (0.15, 0.15, 0.18), 8)
        c.arc(wx, -30, 22, 0, 2 * math.pi); rgb(c, (0.7, 0.7, 0.72)); c.fill()
    c.restore()
    text(c, "BLINDADO", x - 60 * s * d, y - 200 * s, 46 * s, (1, 0.85, 0.2), "Anton", 6)

def madrid(c, t):
    sky(c)
    cloud(c, 150 + (t * 10) % 200, 250, 1.0); cloud(c, 760, 380, 0.8)
    building(c, "PASTELERÍA", x=40, w=500, y=560, col=(0.98, 0.85, 0.75), signcol=(0.75, 0.3, 0.4))
    c.rectangle(560, 480, 500, 940); fill_out(c, (0.92, 0.88, 0.8))
    for r in range(4):
        for q in range(2):
            rrect(c, 620 + q * 220, 540 + r * 210, 120, 150, 8); fill_out(c, (0.55, 0.78, 0.95), 6)
    street(c)

def hook(c, t, L):
    madrid(c, t)
    van(c, 680 - t * 30, 1640, 0.85, -1)
    random.seed(2)
    for i in range(7):
        k = (t * 0.5 + i / 7) % 1
        money(c, 520 + random.random() * 520, 1050 + k * 400, 0.9, k * 5 + i)
    person(c, 250, 1880, 1.1, "dioni", "smug", t, "wave")
    portada(c, t, "SE LLEVÓ EL FURGÓN", "QUE VIGILABA")

def trabajo(c, t, L):
    madrid(c, t)
    van(c, 600, 1640, 0.95, 1)
    person(c, 180, 1880, 1.05, "dioni", "normal", t, "hip")
    label_box(c, W / 2, 230, "MADRID · 1989", 80, (1, 1, 1), s=pop(t), rot=-0.03)

def ciatica(c, t, L):
    madrid(c, t)
    van(c, 640, 1640, 0.95, 1)
    k = ease(min(1, t / (L * 0.7)))
    person(c, 160 - k * 300, 1880, 0.95, "compa1", "normal", t, "down", -1)
    person(c, 330 - k * 300, 1880, 0.95, "compa2", "normal", t, "down", -1)
    person(c, 880, 1880, 1.0, "dioni", "scared", t, "hip", -1)
    label_box(c, 820, 950, "¡AY, MI CIÁTICA!", 62, (1, 1, 1), s=pop(t - 0.3), rot=0.04)

def arranca(c, t, L):
    madrid(c, t)
    k = ease(min(1, t / L))
    van(c, 560 + k * 900, 1640, 0.95, 1)
    for i in range(4):
        c.arc(200 + k * 900 - i * 70, 1600 - i * 10, 30 + i * 10, 0, 2 * math.pi); rgb(c, (0.85, 0.85, 0.85), 0.7 - i * 0.15); c.fill()
    if t > L * 0.4:
        label_box(c, W / 2, 380, "¡BRRUUM!", 110, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.4), 0.04)

def botin(c, t, L):
    sky(c); street(c)
    random.seed(5)
    for i in range(18):
        k = (t * 0.6 + i / 18) % 1
        money(c, 60 + random.random() * 960, -80 + k * 1400, 1.2, k * 6 + i)
    s = pop(t)
    c.save(); c.translate(W / 2, 600); c.scale(s, s)
    burst(c, 0, 0, 300, (1, 0.85, 0.15), 16)
    text(c, "298", 0, -60, 170, OUT, "Anton", 0)
    text(c, "MILLONES DE PTAS", 0, 90, 56, OUT, "Anton", 0)
    c.restore()
    for i in range(3):
        moneybag(c, 300 + i * 240, 1760, 0.9)

def peluca(c, t, L):
    madrid(c, t)
    car(c, 700, 1700, 1.0, -1, (0.55, 0.12, 0.15), trunk=True)
    if t < L * 0.45:
        person(c, 260, 1880, 1.05, "dioni", "normal", t, "hold", 1, prop=lambda c, x, y, s: moneybag(c, x, y, s * 0.7))
    else:
        person(c, 260, 1880, 1.05, "dionipel", "smug", t, "wave")
        label_box(c, 300, 950, "¡PELUCA!", 80, (1, 0.85, 0.15), s=pop(t - L * 0.45), rot=-0.05)

def brasil(c, t, L):
    sunset_sky(c)
    ocean(c, t)
    k = (t / L)
    plane_outside(c, -200 + k * 1400, 600 - k * 200, 0.6, t)
    label_box(c, W / 2, 230, "RÍO DE JANEIRO", 84, (0.2, 0.7, 0.35), (1, 1, 1), pop(t), -0.03)
    flag(c, 330, 1580, 1.0, "PASAPORTE FALSO", 48)

def lujo(c, t, L):
    sunset_sky(c)
    ocean(c, t)
    for i, x in enumerate((140, 940)):
        line(c, [(x, 1900), (x + 20, 1150)], 22, (0.55, 0.35, 0.2))
        for a in range(5):
            ang = -2.6 + a * 0.55
            line(c, [(x + 20, 1150), (x + 20 + math.cos(ang) * 190, 1150 + math.sin(ang) * 120 + 60)], 26, (0.2, 0.6, 0.3))
    person(c, W / 2, 1880, 1.12, "dionilujo", "happy", t, "up")
    random.seed(9)
    for i in range(10):
        k = (t * 0.5 + i / 10) % 1
        money(c, 100 + random.random() * 880, -60 + k * 1100, 1.0, k * 6 + i)
    label_box(c, W / 2, 230, "VIDA DE MILLONARIO", 72, (1, 0.85, 0.15), s=pop(t), rot=0.03)

def pillado(c, t, L):
    sunset_sky(c); ocean(c, t)
    police_car(c, 760, 1700, 0.9, t, -1)
    person(c, 300, 1880, 1.05, "dionilujo", "scared", t, "up")
    if t > L * 0.45:
        bars(c)
        label_box(c, W / 2, 330, "¡DETENIDO!", 80, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.45), -0.04)

def cta(c, t, L):
    sky(c)
    rgb(c, (0.25, 0.2, 0.35)); c.rectangle(0, 900, W, 1100); c.fill()
    rrect(c, 120, 520, 840, 560, 30); fill_out(c, (0.2, 0.2, 0.25), 12)
    rrect(c, 160, 560, 760, 480, 18); fill_out(c, (0.55, 0.78, 0.95), 6)
    person(c, W / 2, 1040, 0.75, "dioni", "happy", t, "wave")
    mic(c, 700, 980, 0.8, t)
    question_box(c, t, "¿GENIO", "O IDIOTA?")
    person(c, 250, 1880, 1.0, "r3", "happy", t, "down")
    person(c, 830, 1880, 1.0, "r4", "confused", t, "down", -1)

SCENES = dict(hook=hook, trabajo=trabajo, ciatica=ciatica, arranca=arranca, botin=botin, peluca=peluca,
              brasil=brasil, lujo=lujo, pillado=pillado, cta=cta)
