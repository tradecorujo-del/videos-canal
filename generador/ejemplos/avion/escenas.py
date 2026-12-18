from extra2 import *

def jet(c, x, y, s, t, tilt=0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    plane_outside(c, 0, 0, s, t)
    # tres motores de cola del 727
    c.save(); c.scale(s, s)
    for i, (ex, ey) in enumerate(((-300, -110), (-260, -60))):
        rrect(c, ex - 70, ey - 25, 140, 50, 22); fill_out(c, (0.8, 0.82, 0.86), 6)
    c.restore(); c.restore()

def hook(c, t, L):
    runway(c, t)
    tower(c, 150, 1120, 0.9)
    p = ease(t / L)
    jet(c, 470 + p * 60, 980 - p * 140, 0.95, t, -0.12 * p)
    portada(c, t, "SE LLEVARON", "UN AVIÓN ENTERO")
    qmark(c, 900, 1650, 1.2, t)

def parado(c, t, L):
    runway(c, t, sunset=False)
    tower(c, 140, 1120, 0.9)
    jet(c, 560, 1080, 0.95, t)
    label_box(c, W / 2, 1560, "LUANDA · ANGOLA", 64, (1, 0.97, 0.9), (0.85, 0.15, 0.2), pop(t), -0.03)
    if t > L * 0.4:
        s = pop(t - L * 0.4)
        c.save(); c.translate(820, 560); c.scale(s, s)
        burst(c, 0, 0, 170, (1, 0.85, 0.15), 14)
        text(c, "14", 0, -25, 110, OUT, "Anton", 0)
        text(c, "MESES", 0, 60, 50, OUT, "Anton", 0)
        c.restore()
    label_box(c, 330, 760, "BOEING 727", 66, (1, 1, 1), (0.15, 0.3, 0.6), pop(t), 0.03)

def suben(c, t, L):
    runway(c, t)
    plane_outside(c, 640, 980, 1.0, t, stairs=1.0)
    p = ease(t / (L * 0.8))
    person(c, 120 + p * 260, 1880, 1.0, "piloto", "smug", t, "down")
    person(c, -120 + p * 260, 1880, 0.95, "mecanico", "normal", t, "down")
    label_box(c, W / 2, 230, "MAYO · 2003", 76, (1, 1, 1), s=pop(t), rot=0.03)

def padilla(c, t, L):
    runway(c, t)
    person(c, 360, 1880, 1.12, "piloto", "smug", t, "hip")
    rrect(c, 600, 520, 400, 260, 20); fill_out(c, (1, 0.97, 0.9), 8)
    text(c, "INGENIERO", 800, 600, 56, (0.15, 0.3, 0.6), "Anton", 0)
    text(c, "DE VUELO", 800, 690, 56, (0.15, 0.3, 0.6), "Anton", 0)
    if t > L * 0.5:
        s = pop(t - L * 0.5)
        c.save(); c.translate(800, 980); c.scale(s, s); c.rotate(-0.08)
        rrect(c, -230, -70, 460, 140, 20); fill_out(c, (0.9, 0.2, 0.25), 9)
        text(c, "¿PILOTO? NO", 0, 0, 64, (1, 1, 1), "Anton", 0)
        c.restore()

def torre(c, t, L):
    control_room(c, t)
    radar(c, 300, 1250, 0.9, t)
    person(c, 760, 1880, 1.05, "traje", "confused" if t > L * 0.3 else "normal", t, "down", -1)
    if t > L * 0.3:
        for i in range(3):
            qmark(c, 640 + i * 130, 560 + (i % 2) * 60, 0.8, t + i)
    label_box(c, 300, 820, "SILENCIO", 70, (1, 1, 1), s=pop(t), rot=-0.04)

def despegan(c, t, L):
    night_sky(c, t, stars=True)
    rgb(c, (0.18, 0.18, 0.22)); c.rectangle(0, 1120, W, H); c.fill(); line(c, [(0, 1120), (W, 1120)], 8)
    for i in range(7):
        x = (i * 200 - t * 300) % (W + 200) - 100
        rgb(c, (0.9, 0.9, 0.9)); c.rectangle(x, 1560, 120, 18); c.fill()
    p = ease((t - L * 0.45) / (L * 0.55))
    jet(c, 480 + p * 200, 1080 - p * 500, 0.95, t, -0.25 * p)
    # sin luces: capa oscura
    rgb(c, (0.02, 0.02, 0.08), 0.35); c.rectangle(0, 0, W, H); c.fill()
    label_box(c, W / 2, 230, "LUCES APAGADAS", 72, (0.15, 0.15, 0.2), (1, 0.85, 0.15), pop(t), -0.03)

def mar(c, t, L):
    ocean(c, t)
    p = ease(t / L)
    jet(c, 700 - p * 300, 600 - p * 120, 0.55 - p * 0.25, t, -0.05)
    label_box(c, W / 2, 230, "OCÉANO ATLÁNTICO", 70, (1, 0.97, 0.9), (0.15, 0.3, 0.6), pop(t), 0.03)
    if t > L * 0.5:
        radar(c, 300, 1650, 0.8, t, blip=False)
        label_box(c, 760, 1650, "SIN SEÑAL", 62, (0.9, 0.2, 0.25), (1, 1, 1), pop(t - L * 0.5), -0.04)

def busqueda(c, t, L):
    world_map(c, t)
    magnifier(c, 560 + math.sin(t * 1.5) * 160, 820 + math.cos(t * 1.2) * 200, 1.4)
    label_box(c, W / 2, 230, "BÚSQUEDA", 96, (1, 1, 1), (0.85, 0.15, 0.2), pop(t), -0.03)
    if t > L * 0.4:
        flag(c, 120, 1580, 1.0 * pop(t - L * 0.4), "SEMANAS...", 80)

def nada(c, t, L):
    ocean(c, t)
    for i, w in enumerate(("NI RESTOS", "NI AVIÓN", "NI RASTRO")):
        if t > i * L * 0.22:
            label_box(c, W / 2, 380 + i * 200, w, 80, (1, 1, 1), (0.85, 0.15, 0.2), pop(t - i * L * 0.22), (-0.03, 0.03, -0.02)[i])
    qmark(c, W / 2, 1650, 1.6, t)

def cta(c, t, L):
    runway(c, t)
    tower(c, 150, 1120, 0.9)
    jet(c, 600, 900, 0.8, t, -0.12)
    person(c, 380, 1880, 1.05, "piloto", "smug", t, "wave")
    question_box(c, t, "¿ACCIDENTE O", "PLAN PERFECTO?")

SCENES = dict(hook=hook, parado=parado, suben=suben, padilla=padilla, torre=torre, despegan=despegan,
              mar=mar, busqueda=busqueda, nada=nada, cta=cta)
