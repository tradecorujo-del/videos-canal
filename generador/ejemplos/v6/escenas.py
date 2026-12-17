from extra import *

# ------------------------------------------------------------ primitivas propias
def grito(c, x, y, s, t=0, rot=0):
    """El Grito (Munch, 1893; dominio público) simplificado, centrado en x,y."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    w, h = 300, 380
    rrect(c, -w / 2 - 22, -h / 2 - 22, w + 44, h + 44, 8); fill_out(c, (0.5, 0.32, 0.15), 8)
    c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip()
    rgb(c, (0.95, 0.55, 0.15)); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    for i, col in enumerate(((0.9, 0.3, 0.15), (0.98, 0.75, 0.25), (0.85, 0.25, 0.2), (0.95, 0.6, 0.2))):
        yy = -h / 2 + 25 + i * 32
        c.move_to(-w / 2, yy)
        for k in range(7):
            c.curve_to(-w / 2 + k * 50 + 15, yy - 18 + math.sin(t * 2 + i) * 4, -w / 2 + k * 50 + 35, yy + 18, -w / 2 + (k + 1) * 50, yy)
        rgb(c, col); c.set_line_width(16); c.stroke()
    # fiordo
    rgb(c, (0.18, 0.3, 0.5)); c.move_to(-w / 2, -20); c.curve_to(-40, -40, 40, 10, w / 2, -10); c.line_to(w / 2, h / 2); c.line_to(-w / 2, h / 2); c.close_path(); c.fill()
    rgb(c, (0.12, 0.35, 0.3)); c.move_to(-w / 2, 0); c.curve_to(-60, 20, -20, 80, -w / 2, 140); c.close_path(); c.fill()
    # puente
    c.move_to(-w / 2, 60); c.line_to(w / 2, -70); c.line_to(w / 2, 60); c.line_to(-20, h / 2); c.line_to(-w / 2, h / 2); c.close_path()
    rgb(c, (0.6, 0.42, 0.25)); c.fill()
    line(c, [(-w / 2, 40), (w / 2, -95)], 6, (0.35, 0.22, 0.12))
    # figura
    c.move_to(40, h / 2); c.curve_to(10, 120, 0, 60, 20, 20); c.line_to(80, 20); c.curve_to(95, 60, 90, 120, 100, h / 2); c.close_path()
    rgb(c, (0.25, 0.2, 0.22)); c.fill()
    ellipse(c, 50, -15, 30, 42); rgb(c, (0.92, 0.82, 0.6)); c.fill_preserve(); rgb(c, OUT); c.set_line_width(3); c.stroke()
    for sx in (-1, 1):
        ellipse(c, 50 + sx * 11, -25, 5, 7); rgb(c, OUT); c.fill()
    ellipse(c, 50, 5, 7, 11); rgb(c, OUT); c.fill()
    line(c, [(18, 25), (22, -15)], 8, (0.92, 0.82, 0.6)); line(c, [(82, 25), (78, -15)], 8, (0.92, 0.82, 0.6))
    # siluetas del fondo
    for xx in (-90, -70):
        line(c, [(xx, -60), (xx + 10, -10)], 10, (0.15, 0.12, 0.15))
    c.restore()
    c.restore()

def dawn(c):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, 0.2, 0.22, 0.45); g.add_color_stop_rgb(0.6, 0.75, 0.5, 0.6); g.add_color_stop_rgb(1, 1, 0.75, 0.55)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()

def snow(c, t, n=50, seed=5):
    random.seed(seed)
    for i in range(n):
        x0, sp = random.random() * W, 60 + random.random() * 80
        y = (random.random() * H + t * sp) % H
        x = x0 + math.sin(t * 1.5 + i) * 20
        c.arc(x, y, 5 + (i % 3) * 2, 0, 2 * math.pi); rgb(c, (1, 1, 1), 0.85); c.fill()

def snow_ground(c, y=1480):
    rgb(c, (0.95, 0.97, 1)); c.rectangle(0, y, W, H); c.fill()
    c.move_to(0, y)
    for i in range(7):
        c.curve_to(i * 160 + 50, y - 25, i * 160 + 110, y - 25, (i + 1) * 160, y)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); rgb(c, (0.95, 0.97, 1)); c.fill()

def gallery_ext(c, t, ladder=0.0, broken=False):
    dawn(c)
    # museo de piedra
    c.rectangle(60, 520, W - 120, 980); fill_out(c, (0.86, 0.78, 0.66))
    c.move_to(30, 540); c.line_to(W / 2, 400); c.line_to(W - 30, 540); c.close_path(); fill_out(c, (0.78, 0.68, 0.56))
    rrect(c, 250, 560, 580, 100, 18); fill_out(c, (0.25, 0.3, 0.42))
    text(c, "NASJONALGALLERIET", W / 2, 610, 50, (1, 0.9, 0.6), "Anton", 6)
    for wx in (170, 420, 660, 910):
        rrect(c, wx - 70, 720, 140, 200, 12)
        fill_out(c, (0.35, 0.4, 0.55) if (broken and wx == 660) else (1, 0.88, 0.55), 7)
        if broken and wx == 660:
            for a in range(7):
                ang = a / 7 * 2 * math.pi
                line(c, [(wx, 820), (wx + math.cos(ang) * 70, 820 + math.sin(ang) * 95)], 4, (0.9, 0.95, 1))
    for wx in (170, 910):
        rrect(c, wx - 70, 1080, 140, 200, 12); fill_out(c, (0.75, 0.85, 0.95), 7)
    rrect(c, W / 2 - 90, 1100, 180, 300, 14); fill_out(c, (0.45, 0.28, 0.17))
    snow_ground(c, 1480)
    if ladder > 0:
        lad(c, 560, 1600, ladder)
    snow(c, t)

def lad(c, x, y, p):
    """Escalera apoyada que sube hasta la ventana (p=0 tumbada, 1 apoyada)."""
    ang = -math.pi / 2 + (1 - ease(p)) * 1.2
    L = 820
    c.save(); c.translate(x, y); c.rotate(ang + 0.12)
    for off in (-35, 35):
        line(c, [(0, off), (L, off)], 12, (0.55, 0.35, 0.18))
    for i in range(1, 11):
        line(c, [(i * L / 11, -35), (i * L / 11, 35)], 9, (0.55, 0.35, 0.18))
    c.restore()

def torch(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-25, -40); c.line_to(25, -40); c.line_to(10, 120); c.line_to(-10, 120); c.close_path(); fill_out(c, (0.85, 0.85, 0.9), 6)
    f = 1 + 0.12 * math.sin(t * 14)
    c.move_to(-35, -40); c.curve_to(-50, -110 * f, 0, -140 * f, 0, -190 * f); c.curve_to(10, -130, 55, -110 * f, 35, -40); c.close_path()
    fill_out(c, (1, 0.55, 0.1), 6)
    ellipse(c, 0, -80, 15, 35 * f); rgb(c, (1, 0.9, 0.3)); c.fill()
    c.restore()

def counter(c, x, y, n, r=130, maxn=50, label="SEG"):
    c.save(); c.translate(x, y)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 10)
    a = -math.pi / 2 + n / maxn * 2 * math.pi
    c.move_to(0, 0); c.arc(0, 0, r - 18, -math.pi / 2, a); c.close_path(); rgb(c, (0.9, 0.2, 0.25), 0.85); c.fill()
    text(c, str(int(n)), 0, -15, r * 0.65, (1, 1, 1), "Anton", 10)
    text(c, label, 0, r * 0.45, r * 0.28, OUT, "Archivo Black", 0)
    c.restore()

def phone(c, x, y, s, t, ring=True):
    sh = math.sin(t * 40) * 6 if ring and int(t * 2) % 2 == 0 else 0
    c.save(); c.translate(x + sh, y); c.scale(s, s)
    rrect(c, -130, -40, 260, 120, 30); fill_out(c, (0.85, 0.2, 0.2), 8)
    c.arc(0, 15, 40, 0, 2 * math.pi); fill_out(c, (0.95, 0.95, 0.95), 6)
    rrect(c, -150, -100, 300, 60, 30); fill_out(c, (0.75, 0.15, 0.15), 8)
    c.restore()
    if ring and int(t * 2) % 2 == 0:
        for k in (1, 2):
            c.arc(x, y - 40 * s, (140 + k * 40) * s, -2.4, -0.7); rgb(c, OUT); c.set_line_width(8); c.stroke()

def wallroom(c, t, painting=True, py=700, ps=1.0, guard=None):
    wall(c, (0.82, 0.85, 0.78), (0.55, 0.36, 0.22))
    for x in (130, 950):
        frame(c, x - 90, 560, 180, 220, "paisaje" if x < 500 else "barco")
    rrect(c, W / 2 - 220, 420, 440, 560, 16); rgb(c, (0.72, 0.75, 0.68)); c.fill()
    if painting:
        grito(c, W / 2, py, ps, t)

# ------------------------------------------------------------ escenas
def hook(c, t, L):
    gallery_ext(c, t, ladder=1.0, broken=True)
    # ladrón bajando con el cuadro, otro esperando
    p = min(1, t / L)
    person(c, 300, 1880, 1.0, "r1", "smug", t, "hold", 1, prop=lambda c, x, y, s: grito(c, x + 60, y - 40, 0.55, t, -0.1))
    person(c, 860, 1880, 0.95, "r3", "happy", t, "wave", -1)
    counter(c, 860, 1020, min(50, 50 * p * 1.1), 120)
    portada(c, t, "SE LLEVARON", "EL GRITO")

def escalera(c, t, L):
    gallery_ext(c, t, ladder=min(1, t / (L * 0.6)))
    person(c, 300, 1880, 0.95, "r1", "normal", t, "up")
    person(c, 820, 1880, 0.95, "r3", "smug", t, "hip", -1)
    label_box(c, W / 2, 230, "OSLO · 12 · 02 · 1994", 74, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.04)
    if t > L * 0.15:
        s = pop(t - L * 0.15)
        c.save(); c.translate(150, 1020); c.scale(s, s)
        rrect(c, -110, -170, 220, 300, 26); fill_out(c, (0.2, 0.25, 0.4), 8)
        torch(c, 0, 20, 0.7, t)
        c.restore()
        label_box(c, 470, 400, "JUEGOS DE INVIERNO", 52, (0.25, 0.5, 0.9), (1, 1, 1), s, 0.03)

def ventana(c, t, L):
    # primer plano de la ventana desde dentro
    wallroom(c, t, painting=t < L * 0.5)
    rrect(c, 60, 120, 300, 420, 14); fill_out(c, (0.35, 0.4, 0.6), 9)
    if t > 0.25:
        burst(c, 210, 330, 150 * pop(t - 0.25), (1, 0.9, 0.3))
        text(c, "¡CRASH!", 210, 330, 60 * pop(t - 0.25), (0.85, 0.15, 0.2), "Anton", 0)
    if t >= L * 0.5:
        person(c, 640, 1880, 1.0, "r1", "happy", t, "hold", -1, prop=lambda c, x, y, s: grito(c, x - 70, y - 40, 0.5, t, 0.1))
    else:
        person(c, 300, 1880, 1.0, "r1", "smug", t, "up")
    counter(c, 900, 260, min(50, 50 * t / L), 110)

def nota(c, t, L):
    wallroom(c, t, painting=False)
    text(c, "VACÍO", W / 2, 700, 70, (0.55, 0.58, 0.5), "Anton", 0)
    s = pop(t)
    c.save(); c.translate(W / 2, 760); c.rotate(-0.05 + math.sin(t * 2) * 0.01); c.scale(s, s)
    c.rectangle(-400, -300, 800, 520); fill_out(c, (1, 0.98, 0.9), 10)
    for i, (fx, k) in enumerate(((-230, "r1"), (0, "r3"), (230, "r4"))):
        pass
    for i, fx in enumerate((-250, -170, -90)):
        c.arc(fx, -200, 40, 0, 2 * math.pi); fill_out(c, SKIN, 5)
        c.move_to(fx - 20, -190); c.curve_to(fx - 10, -165, fx + 10, -165, fx + 20, -190); c.close_path(); fill_out(c, (0.75, 0.2, 0.25), 3)
    text(c, "POSTAL", 180, -210, 54, (0.6, 0.55, 0.45), "Anton", 0)
    line(c, [(-360, -130), (360, -130)], 3, (0.6, 0.75, 0.95))
    msg = ["¡Mil gracias", "por la mala", "seguridad!"]
    shown = (t - 0.3) / (L * 0.6) * len(msg)
    for i, m in enumerate(msg):
        if shown > i:
            text(c, m, -340, -60 + i * 90, 76, (0.12, 0.15, 0.45), "Comic Relief", 0, "l")
    c.restore()
    person(c, 820, 1880, 1.0, "guardia", "scared", t, "up", -1)

def rescate(c, t, L):
    rgb(c, (0.95, 0.88, 0.72)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(6):
        rgb(c, (0.92, 0.84, 0.66)); c.rectangle(i * 200, 0, 100, H); c.fill()
    c.rectangle(-20, 1480, W + 40, 500); fill_out(c, (0.55, 0.35, 0.2))
    phone(c, 250, 1420, 0.9, t, ring=t < L * 0.5)
    s = pop(t)
    c.save(); c.translate(W / 2, 520); c.rotate(-0.04); c.scale(s, s)
    burst(c, 0, 0, 290, (0.55, 0.9, 0.5), 20)
    text(c, "1.000.000 $", 0, -20, 110, (1, 1, 1), "Anton", 10)
    text(c, "RESCATE", 0, 90, 56, OUT, "Archivo Black", 0)
    c.restore()
    if t > L * 0.55:
        k = pop(t - L * 0.55)
        line(c, [(W / 2 - 260 * k, 300), (W / 2 + 260 * k, 740)], 34, (0.9, 0.15, 0.2))
        line(c, [(W / 2 + 260 * k, 300), (W / 2 - 260 * k, 740)], 34, (0.9, 0.15, 0.2))
        label_box(c, W / 2, 920, "NO PAGAMOS", 80, (1, 1, 1), (0.85, 0.15, 0.2), k, 0.04)
    person(c, 760, 1880, 1.05, "joyero", "angry" if t > L * 0.55 else "confused", t, "hip", -1)

def trampa(c, t, L):
    interior_hotel(c, t)
    reveal = t > L * 0.62
    person(c, 220, 1880, 0.95, "r1", "happy", t, "hold", 1, prop=lambda c, x, y, s: grito(c, x + 50, y - 30, 0.4, t))
    for x, d in ((700, -1), (930, -1)):
        person(c, x, 1880, 0.95, "traje", "smug", t, "hold", d, prop=lambda c, xx, yy, s: briefcase(c, xx - 30, yy + 40, s))
        if reveal:
            star(c, x - 10, 1640, 36 * pop(t - L * 0.62), (1, 0.8, 0.15))
    label_box(c, 700, 330, "¿COMPRADORES?", 76, s=pop(t), rot=-0.03)
    if reveal:
        label_box(c, 700, 560, "POLICÍAS", 96, (0.2, 0.4, 0.8), (1, 1, 1), pop(t - L * 0.62), 0.05)
    # anzuelo
    hy = 820 + math.sin(t * 3) * 20
    line(c, [(220, 0), (220, hy)], 4)
    c.arc(220, hy + 30, 30, 0, math.pi); rgb(c, OUT); c.set_line_width(8); c.stroke()

def interior_hotel(c, t):
    rgb(c, (0.62, 0.78, 0.82)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(12):
        for j in range(16):
            if (i + j) % 2 == 0:
                c.arc(45 + i * 90, 45 + j * 90, 10, 0, 2 * math.pi); rgb(c, (0.7, 0.85, 0.88)); c.fill()
    rgb(c, (0.5, 0.25, 0.25)); c.rectangle(0, 1450, W, H); c.fill()
    line(c, [(0, 1450), (W, 1450)], 8)
    rrect(c, 760, 760, 240, 300, 14); fill_out(c, (0.75, 0.88, 1), 8)
    line(c, [(880, 760), (880, 1060)], 6); line(c, [(760, 910), (1000, 910)], 6)

def hotel(c, t, L):
    sky(c)
    cloud(c, 100 + (t * 10) % 120, 200, 0.9)
    rgb(c, (0.25, 0.5, 0.8)); c.rectangle(0, 900, W, 260); c.fill()
    for i in range(6):
        x = (i * 200 + t * 40) % (W + 100) - 50
        line(c, [(x, 960 + (i % 2) * 80), (x + 70, 960 + (i % 2) * 80)], 6, (0.7, 0.85, 1))
    # hotel de madera
    c.rectangle(80, 640, 560, 820); fill_out(c, (0.95, 0.95, 0.9))
    c.move_to(50, 660); c.line_to(360, 430); c.line_to(670, 660); c.close_path(); fill_out(c, (0.8, 0.25, 0.2))
    rrect(c, 190, 700, 340, 90, 16); fill_out(c, (0.2, 0.35, 0.55))
    text(c, "HOTEL", 360, 745, 64, (1, 0.9, 0.5), "Anton", 6)
    for wx in (180, 460):
        rrect(c, wx, 840, 90, 120, 8); fill_out(c, (1, 0.88, 0.55), 6)
    rgb(c, (0.88, 0.88, 0.9)); c.rectangle(0, 1460, W, H); c.fill()
    line(c, [(0, 1460), (W, 1460)], 7)
    police_car(c, 860, 1640, 0.8, t, -1)
    person(c, 330, 1880, 1.05, "poli", "happy", t, "up")
    s = pop(t - 0.3) if t > 0.3 else 0
    if s:
        grito(c, 330, 1060, 0.55 * s, t, 0.05)
    label_box(c, 780, 330, "MAYO 1994", 80, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), 0.04)

def vuelta(c, t, L):
    p = ease(t / (L * 0.5))
    wallroom(c, t, painting=True, py=700 - (1 - p) * 500, ps=1.1)
    if t > L * 0.5:
        label_box(c, W / 2, 1100, "SIN UN RASGUÑO", 80, (0.3, 0.75, 0.4), (1, 1, 1), pop(t - L * 0.5), -0.03)
    person(c, 220, 1880, 1.0, "guardia", "happy", t, "wave")
    person(c, 860, 1880, 1.0, "joyero", "happy", t, "up", -1)

def cta(c, t, L):
    gallery_ext(c, t, ladder=1.0)
    person(c, 300, 1880, 1.0, "r1", "smug", t, "hip")
    person(c, 800, 1880, 1.0, "r3", "confused", t, "down", -1)
    counter(c, 230, 950, 50, 110)
    c.save(); c.translate(830, 950)
    c.arc(0, 0, 110, 0, 2 * math.pi); fill_out(c, (1, 1, 1), 10)
    text(c, "3", 0, -15, 80, (0.2, 0.4, 0.8), "Anton", 0)
    text(c, "MESES", 0, 50, 34, OUT, "Archivo Black", 0)
    c.restore()
    s = pop(t)
    c.save(); c.translate(W / 2, 330); c.scale(s, s)
    rrect(c, -430, -150, 860, 300, 40); fill_out(c, (1, 0.85, 0.15), 10)
    text(c, "¿GENIOS O", 0, -55, 96, OUT, "Anton", 0)
    text(c, "CHAPUCEROS?", 0, 60, 96, OUT, "Anton", 0)
    c.restore()

SCENES = dict(hook=hook, escalera=escalera, ventana=ventana, nota=nota, rescate=rescate,
              trampa=trampa, hotel=hotel, vuelta=vuelta, cta=cta)
