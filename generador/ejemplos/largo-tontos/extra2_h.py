from extra_h import *

# Personajes extra
KINDS["abuelo"] = dict(body=(0.45, 0.42, 0.5), hair="bald")
KINDS["abuelo2"] = dict(body=(0.6, 0.45, 0.3), hair="short", hcol=(0.82, 0.82, 0.85), mustache=True, mcol=(0.85, 0.85, 0.88))
KINDS["abuelo3"] = dict(body=(0.25, 0.4, 0.35), hair="slick", hcol=(0.78, 0.78, 0.8))
KINDS["piloto"] = dict(body=(0.22, 0.25, 0.4), hair="short", hcol=(0.3, 0.2, 0.12), mustache=True, mcol=(0.3, 0.2, 0.12))
KINDS["mecanico"] = dict(body=(0.25, 0.45, 0.7), hair="spiky", hcol=(0.1, 0.08, 0.08))
KINDS["scout"] = dict(body=(0.55, 0.6, 0.35), hair="short", hcol=(0.55, 0.35, 0.15))
KINDS["madre2"] = dict(body=(0.75, 0.35, 0.4), hair="bun", hcol=(0.45, 0.3, 0.15))
KINDS["hazmat"] = dict(body=(0.98, 0.85, 0.2), hair="cap")
KINDS["bert"] = dict(body=(0.9, 0.9, 0.95), hair="slick", hcol=(0.15, 0.1, 0.08), mustache=True, mcol=(0.15, 0.1, 0.08))
KINDS["juez"] = dict(body=(0.12, 0.12, 0.15), hair="short", hcol=(0.5, 0.5, 0.52), mustache=True, mcol=(0.5, 0.5, 0.52))
KINDS["banda1"] = dict(body=(0.35, 0.33, 0.3), hair="short", hcol=(0.2, 0.15, 0.1))
KINDS["banda2"] = dict(body=(0.6, 0.25, 0.2), hair="slick", hcol=(0.6, 0.4, 0.2))

def scarf(c, x, y, s, col=(0.85, 0.2, 0.2)):
    by = y - 150 * s
    c.move_to(x - 55 * s, by - 125 * s); c.line_to(x + 55 * s, by - 125 * s); c.line_to(x, by - 40 * s); c.close_path()
    fill_out(c, col, 5 * s)

def visor(c, x, y, s):
    hy = y - 150 * s - 140 * s - 70 * s
    rrect(c, x - 70 * s, hy - 20 * s, 140 * s, 70 * s, 30 * s); fill_out(c, (0.55, 0.8, 0.95), 6 * s)

def hazmat_person(c, x, y, s, t, d=1, arms="down", prop=None):
    person(c, x, y, s, "hazmat", "normal", t, arms, d, bob=False, prop=prop)
    visor(c, x, y, s)

def sunset_sky(c):
    g = cairo.LinearGradient(0, 0, 0, 1100)
    g.add_color_stop_rgb(0, 0.35, 0.25, 0.55); g.add_color_stop_rgb(0.6, 0.98, 0.55, 0.35); g.add_color_stop_rgb(1, 1, 0.82, 0.5)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    c.arc(780, 900, 120, 0, 2 * math.pi); rgb(c, (1, 0.9, 0.55)); c.fill()

def tower(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-50, 0); c.line_to(-35, -420); c.line_to(35, -420); c.line_to(50, 0); c.close_path(); fill_out(c, (0.9, 0.88, 0.82), 8)
    c.move_to(-110, -420); c.line_to(110, -420); c.line_to(90, -520); c.line_to(-90, -520); c.close_path(); fill_out(c, (0.3, 0.55, 0.75), 8)
    rrect(c, -100, -545, 200, 30, 8); fill_out(c, (0.85, 0.83, 0.78), 6)
    c.restore()

def runway(c, t, sunset=True):
    if sunset:
        sunset_sky(c)
    else:
        sky(c)
    rgb(c, (0.75, 0.68, 0.5)); c.rectangle(0, 1000, W, 120); c.fill()
    rgb(c, (0.32, 0.33, 0.37)); c.rectangle(0, 1120, W, H); c.fill()
    line(c, [(0, 1120), (W, 1120)], 8)
    for i in range(7):
        x = (i * 200 - t * 120) % (W + 200) - 100
        rgb(c, (1, 1, 1)); c.rectangle(x, 1560, 120, 18); c.fill()

def control_room(c, t):
    rgb(c, (0.2, 0.24, 0.32)); c.rectangle(0, 0, W, H); c.fill()
    rrect(c, 40, 150, W - 80, 600, 20); fill_out(c, (0.98, 0.6, 0.4))
    for i in range(1, 4):
        line(c, [(40 + i * (W - 80) / 4, 150), (40 + i * (W - 80) / 4, 750)], 8)
    rgb(c, (0.35, 0.3, 0.3)); c.rectangle(0, 1200, W, H); c.fill()
    c.rectangle(-20, 1050, W + 40, 170); fill_out(c, (0.45, 0.47, 0.52))

def radar(c, x, y, s, t, blip=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 200, 0, 2 * math.pi); fill_out(c, (0.05, 0.2, 0.1), 10)
    for r in (70, 140):
        c.arc(0, 0, r, 0, 2 * math.pi); rgb(c, (0.2, 0.8, 0.4), 0.6); c.set_line_width(3); c.stroke()
    a = t * 2.5
    line(c, [(0, 0), (math.cos(a) * 195, math.sin(a) * 195)], 6, (0.4, 1, 0.5))
    if blip:
        c.arc(80, -60, 14, 0, 2 * math.pi); rgb(c, (0.5, 1, 0.6), 0.5 + 0.5 * math.sin(t * 8)); c.fill()
    c.restore()

def ocean(c, t):
    sunset_sky(c)
    rgb(c, (0.18, 0.38, 0.65)); c.rectangle(0, 1000, W, H); c.fill()
    for i in range(14):
        x = (i * 160 + t * 50 * (1 + i % 3)) % (W + 160) - 80
        y = 1060 + (i % 5) * 170
        line(c, [(x, y), (x + 40, y - 18), (x + 80, y)], 6, (0.55, 0.75, 1))

def world_map(c, t):
    rgb(c, (0.25, 0.5, 0.8)); c.rectangle(0, 0, W, H); c.fill()
    # África muy simplificada
    pts = [(470, 420), (640, 400), (760, 520), (820, 700), (700, 900), (690, 1150), (600, 1300), (520, 1180), (480, 950), (380, 800), (330, 620)]
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); fill_out(c, (0.55, 0.75, 0.4), 8)

def shed(c, x, y, s, t=0, glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, -200, 0, 0, -200, 500)
        g.add_color_stop_rgba(0, 0.6, 1, 0.3, 0.55 * glow); g.add_color_stop_rgba(1, 0.6, 1, 0.3, 0)
        c.set_source(g); c.arc(0, -200, 500, 0, 2 * math.pi); c.fill()
    c.rectangle(-220, -330, 440, 330); fill_out(c, (0.62, 0.4, 0.25))
    for i in range(1, 6):
        line(c, [(-220 + i * 73, -330), (-220 + i * 73, 0)], 4, (0.45, 0.28, 0.17))
    c.move_to(-260, -330); c.line_to(0, -470); c.line_to(260, -330); c.close_path(); fill_out(c, (0.5, 0.25, 0.2))
    rrect(c, -60, -230, 120, 230, 6); fill_out(c, (0.4, 0.25, 0.15), 6)
    c.restore()

def suburb(c, t):
    sky(c)
    rgb(c, (0.45, 0.7, 0.35)); c.rectangle(0, 1100, W, H); c.fill()
    line(c, [(0, 1100), (W, 1100)], 7)
    for i, col in enumerate(((0.95, 0.85, 0.7), (0.8, 0.88, 0.95), (0.95, 0.8, 0.8))):
        x = 60 + i * 340
        c.rectangle(x, 820, 280, 280); fill_out(c, col)
        c.move_to(x - 20, 820); c.line_to(x + 140, 690); c.line_to(x + 300, 820); c.close_path(); fill_out(c, (0.55, 0.3, 0.25))
        rrect(c, x + 40, 880, 70, 70, 6); fill_out(c, (0.55, 0.78, 0.95), 5)
        rrect(c, x + 170, 960, 70, 140, 6); fill_out(c, (0.45, 0.28, 0.17), 5)

def smoke_detector(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 70, 0, 2 * math.pi); fill_out(c, (0.97, 0.97, 0.95), 7)
    c.arc(0, 0, 35, 0, 2 * math.pi); rgb(c, (0.8, 0.8, 0.8)); c.fill()
    c.arc(30, -30, 8, 0, 2 * math.pi); rgb(c, (0.9, 0.2, 0.2)); c.fill()
    c.restore()

def lantern(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -45, -150, 90, 30, 8); fill_out(c, (0.2, 0.45, 0.3), 6)
    rrect(c, -40, -120, 80, 120, 20); fill_out(c, (1, 0.92, 0.6), 6)
    rrect(c, -55, 0, 110, 40, 8); fill_out(c, (0.2, 0.45, 0.3), 6)
    c.restore()

def radiation(c, x, y, s, t=0):
    c.save(); c.translate(x, y); c.rotate(t * 0.8); c.scale(s, s)
    c.arc(0, 0, 100, 0, 2 * math.pi); fill_out(c, (1, 0.85, 0.1), 8)
    for k in range(3):
        a = k * 2 * math.pi / 3 - math.pi / 2
        c.move_to(0, 0); c.arc(0, 0, 85, a - 0.5, a + 0.5); c.close_path(); rgb(c, OUT); c.fill()
    c.arc(0, 0, 22, 0, 2 * math.pi); fill_out(c, (1, 0.85, 0.1), 6)
    c.restore()

def geiger(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -80, 220, 160, 20); fill_out(c, (0.95, 0.8, 0.2), 8)
    rrect(c, -80, -55, 160, 70, 8); fill_out(c, (0.95, 0.97, 0.9), 5)
    a = -2.2 + 1.4 * (0.5 + 0.5 * math.sin(t * 14))
    line(c, [(0, 10), (math.cos(a) * 55, 10 + math.sin(a) * 55)], 5, (0.85, 0.15, 0.2))
    line(c, [(110, 0), (190, -40), (230, -40)], 8)
    c.restore()

def car(c, x, y, s, d=1, col=(0.75, 0.25, 0.2), trunk=False):
    c.save(); c.translate(x, y); c.scale(s * d, s)
    rrect(c, -230, -130, 460, 110, 40); fill_out(c, col, 8)
    c.move_to(-130, -130); c.line_to(-80, -220); c.line_to(90, -220); c.line_to(140, -130); c.close_path(); fill_out(c, col, 8)
    rgb(c, (0.6, 0.82, 0.98)); c.move_to(-110, -138); c.line_to(-70, -205); c.line_to(0, -205); c.line_to(0, -138); c.close_path(); c.fill()
    c.move_to(15, -138); c.line_to(15, -205); c.line_to(80, -205); c.line_to(118, -138); c.close_path(); c.fill()
    if trunk:
        c.save(); c.translate(-230, -125); c.rotate(-0.9)
        rrect(c, -10, -12, 110, 24, 8); fill_out(c, col, 6); c.restore()
    for wx in (-140, 140):
        c.arc(wx, -15, 45, 0, 2 * math.pi); fill_out(c, (0.15, 0.15, 0.18), 7)
        c.arc(wx, -15, 18, 0, 2 * math.pi); rgb(c, (0.7, 0.7, 0.72)); c.fill()
    c.restore()

def toolbox(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -100, -60, 200, 100, 10); fill_out(c, (0.85, 0.2, 0.2), 7)
    rrect(c, -40, -90, 80, 35, 10); rgb(c, OUT); c.set_line_width(7); c.stroke()
    c.restore()
    radiation(c, x, y - 10 * s, 0.25 * s)

def sewer(c, t, light=True):
    rgb(c, (0.22, 0.2, 0.24)); c.rectangle(0, 0, W, H); c.fill()
    for r in range(9):
        for q in range(7):
            x = q * 170 - (85 if r % 2 else 0); y = r * 120
            rrect(c, x + 5, y + 5, 160, 110, 10); fill_out(c, (0.42, 0.36, 0.34), 5)
    ellipse(c, W / 2, 800, 380, 480); fill_out(c, (0.08, 0.07, 0.1), 10)
    rgb(c, (0.3, 0.42, 0.3)); c.rectangle(0, 1250, W, H); c.fill()
    for i in range(10):
        x = (i * 130 + t * 40) % (W + 130) - 65
        line(c, [(x, 1320 + (i % 3) * 120), (x + 60, 1320 + (i % 3) * 120)], 5, (0.45, 0.6, 0.45))
    line(c, [(0, 1250), (W, 1250)], 8)
    if light:
        g = cairo.RadialGradient(W / 2, 700, 0, W / 2, 700, 600)
        g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.25); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.set_source(g); c.rectangle(0, 0, W, H); c.fill()

def shovel(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    line(c, [(0, -160), (0, 60)], 10, (0.55, 0.35, 0.2))
    c.move_to(-40, 60); c.line_to(40, 60); c.line_to(30, 150); c.line_to(0, 175); c.line_to(-30, 150); c.close_path()
    fill_out(c, (0.6, 0.62, 0.68), 6)
    c.restore()

def wine(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -25, -60, 50, 150, 18); fill_out(c, (0.35, 0.1, 0.2), 6)
    rrect(c, -10, -110, 20, 55, 6); fill_out(c, (0.35, 0.1, 0.2), 5)
    rrect(c, -25, -10, 50, 50, 4); fill_out(c, (0.97, 0.93, 0.8), 4)
    c.restore()

def graffiti_wall(c, t, lines_, p=1.0):
    rgb(c, (0.75, 0.73, 0.7)); c.rectangle(0, 0, W, H); c.fill()
    for r in range(14):
        line(c, [(0, r * 140), (W, r * 140)], 3, (0.62, 0.6, 0.58))
    for i, s in enumerate(lines_):
        k = max(0, min(1, p * len(lines_) - i))
        if k <= 0: continue
        c.save(); c.translate(W / 2, 420 + i * 190); c.rotate(-0.06 + i * 0.03)
        c.rectangle(-500, -100, 1000 * k, 200); c.clip()
        text(c, s, 0, 0, 120, (0.85, 0.12, 0.15), "Comic Relief", 0)
        c.restore()

def office(c, t, window_open=False):
    rgb(c, (0.88, 0.82, 0.7)); c.rectangle(0, 0, W, H); c.fill()
    # ventana
    rrect(c, 560, 260, 440, 620, 10); fill_out(c, (0.55, 0.78, 0.95) if not window_open else (0.65, 0.85, 1), 10)
    line(c, [(780, 260), (780, 880)], 8); line(c, [(560, 570), (1000, 570)], 8)
    rgb(c, (0.55, 0.38, 0.25)); c.rectangle(0, 1250, W, H); c.fill(); line(c, [(0, 1250), (W, 1250)], 8)
    # estantería
    for i in range(3):
        c.rectangle(60, 300 + i * 190, 380, 20); fill_out(c, (0.5, 0.3, 0.18), 6)
        for j in range(6):
            rrect(c, 80 + j * 58, 300 + i * 190 - 130, 45, 130, 5); fill_out(c, [(0.7, 0.2, 0.2), (0.2, 0.4, 0.7), (0.3, 0.6, 0.3)][(i + j) % 3], 5)

def desk(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-300, -200, 600, 60); fill_out(c, (0.5, 0.3, 0.18), 8)
    c.rectangle(-270, -140, 60, 140); fill_out(c, (0.45, 0.27, 0.16), 7)
    c.rectangle(210, -140, 60, 140); fill_out(c, (0.45, 0.27, 0.16), 7)
    c.restore()

def motorcycle(c, x, y, s, d=1):
    c.save(); c.translate(x, y); c.scale(s * d, s)
    for wx in (-150, 150):
        c.arc(wx, -60, 60, 0, 2 * math.pi); fill_out(c, (0.15, 0.15, 0.18), 8)
        c.arc(wx, -60, 22, 0, 2 * math.pi); rgb(c, (0.7, 0.7, 0.72)); c.fill()
    c.move_to(-150, -60); c.line_to(-40, -150); c.line_to(90, -150); c.line_to(150, -60); rgb(c, OUT); c.set_line_width(10); c.stroke()
    rrect(c, -90, -200, 170, 60, 25); fill_out(c, (0.85, 0.2, 0.2), 7)
    line(c, [(90, -150), (120, -240), (160, -240)], 9)
    c.restore()

def london_street(c, t, night=True):
    if night:
        night_sky(c, t)
    else:
        sky(c)
    for i, col in enumerate(((0.7, 0.45, 0.35), (0.62, 0.42, 0.38), (0.72, 0.5, 0.4))):
        x = -20 + i * 370
        c.rectangle(x, 380, 380, 1050); fill_out(c, col)
        for r in range(4):
            for q in range(2):
                rrect(c, x + 60 + q * 170, 450 + r * 210, 100, 150, 6)
                fill_out(c, (1, 0.85, 0.4) if night and (r + q + i) % 3 == 0 else (0.55, 0.78, 0.95), 5)
    street(c)

def elevator_shaft(c, t):
    rgb(c, (0.3, 0.3, 0.35)); c.rectangle(0, 0, W, H); c.fill()
    for x in (180, 900):
        rrect(c, x - 20, -20, 40, H + 40, 10); fill_out(c, (0.55, 0.55, 0.6), 7)
    for i in range(12):
        y = (i * 180 + t * 60) % (H + 180) - 90
        line(c, [(180, y), (900, y)], 6, (0.45, 0.45, 0.5))
    line(c, [(540, -20), (540, H)], 5, (0.15, 0.15, 0.18))

def concrete_wall(c, t, holes=0, progress=1.0):
    rgb(c, (0.68, 0.68, 0.7)); c.rectangle(0, 0, W, H); c.fill()
    random.seed(3)
    for i in range(40):
        c.arc(random.random() * W, random.random() * 1250, 4 + random.random() * 6, 0, 2 * math.pi); rgb(c, (0.55, 0.55, 0.58)); c.fill()
    rgb(c, (0.45, 0.42, 0.45)); c.rectangle(0, 1250, W, H); c.fill(); line(c, [(0, 1250), (W, 1250)], 8)
    centers = ((380, 720), (560, 720), (470, 880))
    for i in range(holes):
        r = 70 * (progress if i == holes - 1 else 1)
        c.arc(centers[i][0], centers[i][1], r, 0, 2 * math.pi); fill_out(c, (0.08, 0.07, 0.1), 7)

def drill(c, x, y, s, t, on=True):
    c.save(); c.translate(x + (math.sin(t * 60) * 3 if on else 0), y); c.scale(s, s)
    rrect(c, -160, -70, 260, 140, 30); fill_out(c, (0.95, 0.25, 0.2), 8)
    rrect(c, 100, -40, 160, 80, 10); fill_out(c, (0.6, 0.62, 0.68), 7)
    rrect(c, -80, 70, 70, 170, 20); fill_out(c, (0.2, 0.2, 0.22), 7)
    c.restore()
    if on:
        for i in range(6):
            a = t * 9 + i
            c.arc(x + 270 * s + math.cos(a) * 40, y + math.sin(a) * 40, 8, 0, 2 * math.pi); rgb(c, (0.8, 0.8, 0.8)); c.fill()

def cabinet(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-200, -500, 400, 500); fill_out(c, (0.55, 0.58, 0.62), 9)
    for i in range(4):
        rrect(c, -170, -470 + i * 120, 340, 100, 8); fill_out(c, (0.65, 0.68, 0.72), 6)
        rrect(c, -30, -430 + i * 120, 60, 18, 6); rgb(c, OUT); c.fill()
    for bx, by in ((-185, -485), (185, -485), (-185, -15), (185, -15)):
        c.arc(bx, by, 10, 0, 2 * math.pi); rgb(c, OUT); c.fill()
    c.restore()

def pub(c, t):
    rgb(c, (0.45, 0.25, 0.18)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(6):
        line(c, [(i * 200, 0), (i * 200, 1000)], 5, (0.35, 0.18, 0.12))
    c.rectangle(-20, 1000, W + 40, 300); fill_out(c, (0.55, 0.32, 0.2))
    rgb(c, (0.3, 0.18, 0.12)); c.rectangle(0, 1300, W, H); c.fill()
    for x in (180, 420, 700, 900):
        c.rectangle(x - 30, 900, 60, 100); fill_out(c, (1, 0.75, 0.2), 6)
        c.rectangle(x - 30, 900, 60, 25); rgb(c, (1, 1, 0.95)); c.fill()

def mic(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -30, -70, 60, 100, 28); fill_out(c, (0.3, 0.3, 0.35), 6)
    line(c, [(0, 30), (0, 80)], 6)
    for r in (60, 95):
        a = 0.5 + 0.5 * math.sin(t * 6 - r / 30)
        c.arc(0, -20, r, -0.6, 0.6); rgb(c, (1, 0.85, 0.2), a); c.set_line_width(6); c.stroke()
    c.restore()

def countryside(c, t, night=True):
    if night:
        night_sky(c, t)
    else:
        sky(c)
    rgb(c, (0.25, 0.42, 0.25) if night else (0.4, 0.68, 0.35)); c.rectangle(0, 1000, W, H); c.fill()
    line(c, [(0, 1000), (W, 1000)], 7)

def rails(c, y=1450):
    rgb(c, (0.55, 0.45, 0.35)); c.rectangle(0, y - 30, W, 120); c.fill()
    for i in range(14):
        rgb(c, (0.4, 0.28, 0.18)); c.rectangle(i * 85 - 20, y - 20, 40, 100); c.fill()
    line(c, [(0, y), (W, y)], 10, (0.6, 0.6, 0.65)); line(c, [(0, y + 60), (W, y + 60)], 10, (0.6, 0.6, 0.65))

def train(c, x, y, s, t, cars=3):
    c.save(); c.translate(x, y); c.scale(s, s)
    # locomotora diésel (1963)
    rrect(c, 0, -300, 420, 260, 30); fill_out(c, (0.2, 0.42, 0.3), 9)
    rrect(c, 30, -270, 120, 90, 12); fill_out(c, (0.7, 0.88, 1), 6)
    rgb(c, (0.95, 0.8, 0.2)); c.rectangle(0, -100, 420, 25); c.fill()
    for i in range(cars):
        cx = 440 + i * 460
        rrect(c, cx, -290, 440, 250, 16); fill_out(c, (0.65, 0.15, 0.15), 9)
        for j in range(3):
            rrect(c, cx + 40 + j * 135, -250, 90, 70, 8); fill_out(c, (0.95, 0.85, 0.5), 5)
    for i in range(2 + cars * 2):
        wx = 80 + i * 230
        c.arc(wx, -30, 40, 0, 2 * math.pi); fill_out(c, (0.2, 0.2, 0.22), 7)
    c.restore()

def signal(c, x, y, s, green=True, red=False, glove=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -15, -100, 30, 500, 8); fill_out(c, (0.3, 0.3, 0.35), 6)
    rrect(c, -70, -380, 140, 300, 30); fill_out(c, (0.15, 0.15, 0.18), 8)
    c.arc(0, -310, 45, 0, 2 * math.pi); fill_out(c, (1, 0.2, 0.2) if red else (0.35, 0.1, 0.1), 6)
    c.arc(0, -160, 45, 0, 2 * math.pi); fill_out(c, (0.3, 1, 0.4) if green else (0.1, 0.3, 0.12), 6)
    if glove:
        c.move_to(-55, -130); c.curve_to(-60, -200, -30, -215, 0, -212); c.curve_to(40, -215, 60, -190, 55, -130); c.close_path()
        fill_out(c, (0.5, 0.35, 0.22), 6)
        for k in range(4):
            rrect(c, -48 + k * 25, -250, 20, 55, 10); fill_out(c, (0.5, 0.35, 0.22), 5)
    c.restore()

def mailsack(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-60, -110); c.curve_to(-20, -90, 20, -90, 60, -110); c.line_to(80, 90); c.curve_to(30, 120, -30, 120, -80, 90); c.close_path()
    fill_out(c, (0.85, 0.78, 0.6), 7)
    line(c, [(-40, -95), (40, -95)], 7, (0.55, 0.35, 0.2))
    text(c, "GPO", 0, 20, 44, (0.6, 0.2, 0.2), "Anton", 0)
    c.restore()

def farmhouse(c, t, night=False):
    countryside(c, t, night)
    c.rectangle(160, 620, 760, 400); fill_out(c, (0.92, 0.88, 0.78))
    c.move_to(120, 620); c.line_to(540, 420); c.line_to(960, 620); c.close_path(); fill_out(c, (0.45, 0.3, 0.25))
    for wx in (280, 720):
        rrect(c, wx - 60, 700, 120, 120, 8); fill_out(c, (1, 0.85, 0.4) if night else (0.55, 0.78, 0.95), 6)
    rrect(c, 480, 820, 120, 200, 8); fill_out(c, (0.4, 0.25, 0.15), 6)

def farm_inside(c, t):
    rgb(c, (0.75, 0.6, 0.45)); c.rectangle(0, 0, W, H); c.fill()
    for i in range(7):
        line(c, [(0, i * 180 + 40), (W, i * 180 + 40)], 4, (0.6, 0.45, 0.32))
    rgb(c, (0.45, 0.3, 0.2)); c.rectangle(0, 1300, W, H); c.fill(); line(c, [(0, 1300), (W, 1300)], 8)
    rrect(c, 140, 1050, 800, 70, 14); fill_out(c, (0.55, 0.35, 0.2), 8)
    for x in (220, 860):
        c.rectangle(x - 20, 1120, 40, 200); fill_out(c, (0.5, 0.3, 0.18), 7)

def monopoly(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-200, -200, 400, 400); fill_out(c, (0.85, 0.93, 0.85), 8)
    cols = [(0.6, 0.35, 0.2), (0.55, 0.8, 0.95), (0.85, 0.3, 0.6), (0.95, 0.55, 0.15), (0.9, 0.15, 0.15), (0.98, 0.9, 0.2), (0.2, 0.6, 0.3), (0.15, 0.3, 0.7)]
    for i in range(8):
        k = i % 4
        if i < 2: c.rectangle(-160 + i * 200, -200, 120, 40)
        elif i < 4: c.rectangle(160, -160 + (i - 2) * 200, 40, 120)
        elif i < 6: c.rectangle(-160 + (i - 4) * 200, 160, 120, 40)
        else: c.rectangle(-200, -160 + (i - 6) * 200, 40, 120)
        fill_out(c, cols[i], 4)
    c.rectangle(-130, -130, 260, 260); rgb(c, (0.75, 0.88, 0.78)); c.fill()
    c.save(); c.rotate(-0.6); rrect(c, -110, -30, 220, 60, 8); rgb(c, (0.85, 0.15, 0.15)); c.fill()
    text(c, "MONOPOLY", 0, 0, 44, (1, 1, 1), "Anton", 0); c.restore()
    c.restore()

def ketchup(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-45, 100); c.line_to(-50, -40); c.curve_to(-50, -80, -20, -90, -15, -120); c.line_to(15, -120)
    c.curve_to(20, -90, 50, -80, 50, -40); c.line_to(45, 100); c.close_path(); fill_out(c, (0.85, 0.12, 0.12), 7)
    rrect(c, -18, -150, 36, 35, 6); fill_out(c, (0.95, 0.95, 0.95), 5)
    rrect(c, -40, -20, 80, 60, 6); fill_out(c, (1, 0.97, 0.85), 4)
    c.restore()

def fingerprint(c, x, y, s, t=0, col=(0.15, 0.3, 0.7)):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(6):
        ellipse(c, 0, 0, 20 + i * 14, 28 + i * 18)
        rgb(c, col, 0.85); c.set_line_width(6); c.stroke()
    c.restore()

def magnifier(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    line(c, [(70, 70), (170, 170)], 26, (0.45, 0.28, 0.17))
    c.arc(0, 0, 100, 0, 2 * math.pi); rgb(c, (0.8, 0.92, 1), 0.45); c.fill_preserve(); rgb(c, OUT); c.set_line_width(14); c.stroke()
    c.restore()

def question_box(c, t, l1, l2, col=(1, 0.85, 0.15)):
    s = pop(t)
    c.save(); c.translate(W / 2, 300); c.scale(s, s)
    rrect(c, -470, -160, 940, 320, 40); fill_out(c, col, 10)
    text(c, l1, 0, -60, 96, OUT, "Anton", 0)
    text(c, l2, 0, 62, 100, OUT, "Anton", 0)
    c.restore()
