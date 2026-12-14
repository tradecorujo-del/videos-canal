from extra import *

def museo(c, t, empty_main=False, main=True):
    wall(c)
    frame(c, 60, 360, 200, 260, "barco"); frame(c, 820, 360, 200, 260, "dama")
    if main:
        if empty_main:
            frame(c, 380, 300, 320, 440, empty=True)
            for i in range(4):
                c.arc(400 + i * 90, 290, 8, 0, 2 * math.pi); rgb(c, OUT); c.fill()
        else:
            monalisa(c, W / 2, 520, 0.95, t)
    rgb(c, (0.85, 0.2, 0.25)); c.rectangle(200, 1150, 680, 12); c.fill()
    for x in (200, 880):
        rrect(c, x - 12, 1060, 24, 190, 8); fill_out(c, (0.85, 0.7, 0.2), 5)

def hook(c, t, L):
    museo(c, t, empty_main=t > L * 0.55)
    if t > L * 0.55:
        s = pop(t - L * 0.55)
        label_box(c, W / 2, 520, "¡ROBADA!", 120, (0.9, 0.2, 0.25), (1, 1, 1), s, -0.1)
    person(c, 250, 1650, 0.85, "r2", "scared" if t > L * 0.55 else "normal", t, "down")
    person(c, 830, 1650, 0.85, "r3", "scared" if t > L * 0.55 else "normal", t, "down", -1)
    text(c, "LA MONA LISA", W / 2, 140, 100, (1, 0.85, 0.15), "Anton", 14)

def fecha(c, t, L):
    sky(c)
    # pirámide y edificio
    rgb(c, (0.85, 0.78, 0.65)); c.rectangle(0, 650, W, 750); c.fill()
    for i in range(9):
        rrect(c, 30 + i * 118, 760, 70, 130, 30); fill_out(c, (0.55, 0.78, 0.95), 5)
    rgb(c, OUT); c.set_line_width(8); c.rectangle(0, 650, W, 750); c.stroke()
    rrect(c, W / 2 - 120, 1040, 240, 360, 16); fill_out(c, (0.45, 0.28, 0.17))
    line(c, [(W / 2, 1040), (W / 2, 1400)], 6)
    rrect(c, W / 2 - 200, 920, 400, 100, 16); fill_out(c, (0.18, 0.32, 0.58))
    text(c, "MUSEO", W / 2, 970, 64, (1, 0.85, 0.2), "Anton", 7)
    street(c)
    label_box(c, W / 2, 330, "PARÍS · 1911", 100, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.05)
    label_box(c, W / 2, 560, "CERRADO", 80, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - 0.4) if t > 0.4 else 0.01, 0.06)

def ladron(c, t, L):
    museo(c, t, main=False)
    p = min(1, t / (L * 0.6))
    monalisa(c, W / 2 + p * 60, 520 + p * 650, 0.95 - p * 0.3, t)
    person(c, 360, 1650, 1.1, "italiano", "smug", t, "up")

def bata(c, t, L):
    museo(c, t, empty_main=True)
    p = t / L
    x = 300 + p * 500
    person(c, x, 1650, 1.15, "italiano", "smug", t, "down")
    rrect(c, x - 70, 1360, 140, 140, 20); rgb(c, (0.85, 0.85, 0.88)); c.fill()
    if t > 0.4:
        label_box(c, 360, 1000, "¿BATA ABULTADA?", 52, (1, 1, 1), s=pop(t - 0.4), rot=0.04)

def foto(c, t, L):
    museo(c, t, empty_main=True)
    person(c, 300, 1650, 1.0, "guardia", "normal", t, "hip")
    person(c, 760, 1650, 1.0, "r1", "happy", t, "down", -1)
    s = pop(t - 0.6) if t > 0.6 else 0
    if s:
        c.save(); c.translate(780, 1000); c.scale(s, s)
        rrect(c, -110, -70, 220, 140, 18); fill_out(c, (0.25, 0.25, 0.3))
        c.arc(0, 0, 45, 0, 2 * math.pi); fill_out(c, (0.55, 0.75, 0.95), 6)
        rrect(c, -80, -95, 70, 30, 8); fill_out(c, (0.25, 0.25, 0.3), 6)
        c.restore()
        label_box(c, 300, 1000, "ESTARÁ EN FOTOS", 48, (1, 1, 1), s=s, rot=-0.04)

def picasso(c, t, L):
    rgb(c, (0.4, 0.42, 0.5)); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (0.3, 0.32, 0.38)); c.rectangle(0, 1300, W, H); c.fill()
    rrect(c, 180, 1250, 720, 60, 10); fill_out(c, (0.55, 0.36, 0.22))
    line(c, [(W / 2, 0), (W / 2, 300)], 5)
    c.arc(W / 2, 330, 50, math.pi, 2 * math.pi); c.close_path(); fill_out(c, (0.95, 0.85, 0.3))
    g = cairo.RadialGradient(W / 2, 340, 0, W / 2, 340, 700)
    g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.45); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    person(c, 300, 1600, 1.05, "poli", "angry", t, "hip")
    person(c, 780, 1620, 1.05, "pintor", "scared", t, "up", -1)
    label_box(c, 780, 820, "PICASSO", 70, (1, 1, 1), s=pop(t), rot=0.05)
    if t > L * 0.55:
        label_box(c, 780, 1700, "INOCENTE", 66, (0.2, 0.7, 0.35), (1, 1, 1), pop(t - L * 0.55), -0.06)

def peruggia(c, t, L):
    picasso_bg = picasso.__code__
    rgb(c, (0.4, 0.42, 0.5)); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (0.3, 0.32, 0.38)); c.rectangle(0, 1300, W, H); c.fill()
    person(c, 300, 1600, 1.05, "poli", "normal", t, "hip")
    person(c, 780, 1620, 1.05, "italiano", "smug", t, "down", -1)
    label_box(c, W / 2, 400, "x2 INTERROGATORIOS", 70, s=pop(t))
    if t > L * 0.5:
        label_box(c, 300, 900, "¿SOSPECHOSO? NAH", 50, (1, 1, 1), s=pop(t - L * 0.5), rot=-0.04)

def piso(c, t, L):
    rgb(c, (0.95, 0.85, 0.7)); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (0.6, 0.4, 0.25)); c.rectangle(0, 1250, W, H); c.fill()
    line(c, [(0, 1250), (W, 1250)], 8)
    # cama
    rrect(c, 80, 1050, 620, 200, 20); fill_out(c, (0.75, 0.3, 0.3))
    rrect(c, 80, 950, 80, 300, 14); fill_out(c, (0.5, 0.3, 0.18))
    rrect(c, 100, 1000, 140, 70, 20); fill_out(c, (1, 1, 1), 6)
    # baúl debajo con brillo
    rrect(c, 250, 1260, 320, 140, 14); fill_out(c, (0.55, 0.35, 0.2))
    a = 0.5 + 0.5 * math.sin(t * 4)
    star(c, 410, 1250, 30 * (0.7 + 0.3 * a), (1, 0.9, 0.3))
    person(c, 850, 1600, 1.05, "italiano", "smug", t, "hip", -1)
    n = 1911 + min(2, int(t / (L * 0.4)))
    label_box(c, W / 2, 350, f"AÑO {n}", 100, s=pop(t))
    # ventana París
    rrect(c, 760, 520, 240, 300, 10); fill_out(c, (0.55, 0.78, 0.95))
    c.move_to(880, 560); c.line_to(840, 800); c.line_to(920, 800); c.close_path(); rgb(c, OUT); c.set_line_width(6); c.stroke()

def florencia(c, t, L):
    wall(c, (0.95, 0.85, 0.65), (0.55, 0.35, 0.2))
    frame(c, 80, 420, 200, 260, "barco"); frame(c, 800, 420, 200, 260, "paisaje")
    rrect(c, 330, 300, 420, 100, 16); fill_out(c, (0.45, 0.25, 0.15))
    text(c, "ANTIGÜEDADES", W / 2, 350, 56, (1, 0.85, 0.2), "Anton", 7)
    monalisa(c, 540, 820, 0.6, t)
    person(c, 260, 1600, 1.05, "italiano", "happy", t, "hip")
    call = t > L * 0.55
    person(c, 820, 1600, 1.05, "joyero", "smug" if call else "happy", t, "wave" if call else "down", -1)
    label_box(c, W / 2, 200, "FLORENCIA · 1913", 80, s=pop(t))
    if call:
        label_box(c, 760, 960, "¡GENDARMES!", 60, (1, 1, 1), s=pop(t - L * 0.55), rot=0.05)

def vuelve(c, t, L):
    museo(c, t)
    for i, (x, k) in enumerate(((120, "r1"), (300, "r2"), (480, "r3"), (660, "r4"), (840, "nino"), (980, "r1"))):
        person(c, x, 1700 + (i % 2) * 50, 0.7, k, "happy", t, "up")
    random.seed(3)
    for i in range(14):
        ph = (t * 0.5 + i / 14) % 1
        x = 60 + random.random() * 960
        rgb(c, (random.random(), random.random(), 0.5 + random.random() / 2)); c.rectangle(x, 100 + ph * 1600, 18, 30); c.fill()
    label_box(c, W / 2, 1000, "LA MÁS FAMOSA", 80, s=pop(t), rot=-0.04)

def cta(c, t, L):
    museo(c, t)
    person(c, W / 2, 1650, 1.2, "italiano", "smug", t, "wave")
    label_box(c, W / 2, 1000, "¿LO SABÍAS?", 100, s=pop(t))

SCENES = dict(hook=hook, fecha=fecha, ladron=ladron, bata=bata, foto=foto, picasso=picasso, peruggia=peruggia,
              piso=piso, florencia=florencia, vuelve=vuelve, cta=cta)
