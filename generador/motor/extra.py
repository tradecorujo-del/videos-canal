from render import *

def night_sky(c, t, stars=True):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.06, 0.07, 0.2); g.add_color_stop_rgb(1, 0.22, 0.18, 0.4)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    if stars:
        random.seed(7)
        for i in range(60):
            x, y = random.random() * W, random.random() * 1200
            a = 0.5 + 0.5 * math.sin(t * 3 + i)
            c.arc(x, y, 3 + random.random() * 3, 0, 2 * math.pi); rgb(c, (1, 1, 0.9), a); c.fill()
        c.arc(850, 260, 90, 0, 2 * math.pi); fill_out(c, (1, 0.97, 0.8), 8)

def building(c, label, night=False, x=60, w=None, y=540, col=(0.97, 0.92, 0.82), signcol=(0.18, 0.32, 0.58)):
    w = w or W - 120
    c.rectangle(x, y, w, 860); fill_out(c, col)
    c.select_font_face("Anton"); c.set_font_size(70); tw = c.text_extents(label)[4] + 80
    rrect(c, x + w / 2 - tw / 2, y + 50, tw, 110, 20); fill_out(c, signcol)
    text(c, label, x + w / 2, y + 105, 70, (1, 0.85, 0.2), "Anton", 8)
    for i in range(3):
        for j in range(2):
            wx = x + 90 + i * (w - 180) / 2 - 60
            rrect(c, wx, y + 230 + j * 260, 120, 170, 10)
            fill_out(c, (1, 0.85, 0.4) if night and (i + j) % 2 == 0 else (0.55, 0.78, 0.95), 7)
    rrect(c, x + w / 2 - 100, y + 520, 200, 340, 14); fill_out(c, (0.45, 0.28, 0.17))

def street(c):
    c.rectangle(-20, 1400, W + 40, 90); fill_out(c, (0.78, 0.76, 0.74))
    rgb(c, (0.3, 0.31, 0.35)); c.rectangle(0, 1490, W, 500); c.fill()
    for i in range(6):
        rgb(c, (1, 0.9, 0.3)); c.rectangle(i * 220 - 40, 1700, 120, 14); c.fill()

def diamond(c, x, y, s, t=0, col=(0.6, 0.9, 1.0)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, -15); c.line_to(-22, -38); c.line_to(22, -38); c.line_to(40, -15); c.line_to(0, 40); c.close_path()
    fill_out(c, col, 5)
    line(c, [(-40, -15), (40, -15)], 4); line(c, [(-12, -38), (-18, -15), (0, 40), (18, -15), (12, -38)], 3)
    a = 0.5 + 0.5 * math.sin(t * 6 + x)
    rgb(c, (1, 1, 1), a); star(c, 24, -34, 10, (1, 1, 1))
    c.restore()

def wall(c, col=(0.86, 0.8, 0.9), floor=(0.62, 0.4, 0.25)):
    rgb(c, col); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, floor); c.rectangle(0, 1250, W, H); c.fill()
    for i in range(8):
        line(c, [(i * 160 - 40, 1250), (i * 200 - 300, H)], 4, (0.5, 0.3, 0.18))
    line(c, [(0, 1250), (W, 1250)], 8)
    rgb(c, (0.75, 0.68, 0.8)); c.rectangle(0, 1180, W, 70); c.fill()

def frame(c, x, y, w, h, kind="paisaje", empty=False):
    rrect(c, x - 22, y - 22, w + 44, h + 44, 10); fill_out(c, (0.85, 0.65, 0.2), 8)
    if empty:
        c.rectangle(x, y, w, h); fill_out(c, (0.75, 0.68, 0.8), 6)
        return
    c.rectangle(x, y, w, h); rgb(c, (0.55, 0.78, 0.95)); c.fill()
    if kind == "paisaje":
        c.move_to(x, y + h); c.line_to(x + w * 0.35, y + h * 0.45); c.line_to(x + w * 0.6, y + h * 0.7); c.line_to(x + w, y + h * 0.35); c.line_to(x + w, y + h); c.close_path()
        rgb(c, (0.3, 0.6, 0.35)); c.fill()
    elif kind == "barco":
        rgb(c, (0.25, 0.4, 0.65)); c.rectangle(x, y + h * 0.6, w, h * 0.4); c.fill()
        c.move_to(x + w * 0.2, y + h * 0.62); c.line_to(x + w * 0.8, y + h * 0.62); c.line_to(x + w * 0.7, y + h * 0.75); c.line_to(x + w * 0.3, y + h * 0.75); c.close_path()
        fill_out(c, (0.5, 0.3, 0.15), 4)
        c.move_to(x + w * 0.5, y + h * 0.15); c.line_to(x + w * 0.5, y + h * 0.6); c.line_to(x + w * 0.25, y + h * 0.55); c.close_path(); fill_out(c, (0.95, 0.95, 0.9), 4)
    elif kind == "dama":
        rgb(c, (0.25, 0.3, 0.2)); c.rectangle(x, y, w, h); c.fill()
        c.arc(x + w / 2, y + h * 0.38, w * 0.2, 0, 2 * math.pi); fill_out(c, (0.95, 0.85, 0.65), 4)
        ellipse(c, x + w / 2, y + h * 0.9, w * 0.38, h * 0.32); fill_out(c, (0.35, 0.22, 0.1), 4)
    c.rectangle(x, y, w, h); rgb(c, OUT); c.set_line_width(6); c.stroke()

def monalisa(c, x, y, s, t=0, smile=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -230, 340, 460, 10); fill_out(c, (0.75, 0.55, 0.2), 10)
    rgb(c, (0.42, 0.5, 0.35)); c.rectangle(-140, -200, 280, 400); c.fill()
    rgb(c, (0.55, 0.6, 0.45)); c.rectangle(-140, -200, 280, 140); c.fill()
    # pelo
    ellipse(c, 0, -40, 92, 130); fill_out(c, (0.2, 0.13, 0.08), 5)
    # cuerpo
    c.move_to(-130, 200); c.curve_to(-120, 60, -60, 40, 0, 40); c.curve_to(60, 40, 120, 60, 130, 200); c.close_path()
    fill_out(c, (0.22, 0.16, 0.1), 5)
    ellipse(c, 0, 70, 50, 30); rgb(c, (0.95, 0.82, 0.6)); c.fill()
    ellipse(c, 0, -60, 62, 80); fill_out(c, (0.97, 0.85, 0.62), 5)
    for sx in (-1, 1):
        ellipse(c, sx * 24, -72, 7, 9); rgb(c, OUT); c.fill()
    c.move_to(-20, -22); c.curve_to(-8, -14, 8, -14, 22, -24); rgb(c, OUT); c.set_line_width(4); c.stroke()
    c.restore()

def plane_inside(c, t):
    rgb(c, (0.9, 0.9, 0.93)); c.rectangle(0, 0, W, H); c.fill()
    rgb(c, (0.8, 0.82, 0.88)); c.rectangle(0, 0, W, 300); c.fill()
    for i in range(4):
        rrect(c, 60 + i * 260, 360, 150, 210, 60); fill_out(c, (0.2, 0.25, 0.45), 8)
        cloud(c, 90 + i * 260 + ((t * 40 + i * 50) % 100), 450, 0.4)
    rgb(c, (0.45, 0.48, 0.58)); c.rectangle(0, 1300, W, H); c.fill()
    line(c, [(0, 1300), (W, 1300)], 8)
    for i in range(4):
        x = 30 + i * 270
        rrect(c, x, 900, 200, 380, 40); fill_out(c, (0.2, 0.4, 0.75), 8)
        rrect(c, x + 10, 1180, 180, 110, 30); fill_out(c, (0.15, 0.3, 0.6), 7)

def plane_outside(c, x, y, s, t, stairs=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-420, 0); c.curve_to(-420, -70, -380, -80, -300, -80); c.line_to(340, -80)
    c.curve_to(420, -80, 470, -30, 470, 0); c.curve_to(470, 30, 420, 50, 340, 50); c.line_to(-300, 50)
    c.curve_to(-380, 50, -420, 40, -420, 0); c.close_path(); fill_out(c, (0.95, 0.95, 0.97), 9)
    c.move_to(-300, -80); c.line_to(-400, -230); c.line_to(-330, -230); c.line_to(-200, -80); c.close_path(); fill_out(c, (0.85, 0.2, 0.2), 8)
    c.move_to(-20, 20); c.line_to(-160, 200); c.line_to(-80, 200); c.line_to(120, 20); c.close_path(); fill_out(c, (0.85, 0.87, 0.9), 8)
    for i in range(7):
        c.arc(-120 + i * 60, -30, 14, 0, 2 * math.pi); fill_out(c, (0.6, 0.8, 1), 4)
    rgb(c, (0.85, 0.2, 0.2)); c.rectangle(-300, 10, 640, 14); c.fill()
    if stairs > 0:
        c.save(); c.translate(-380, 40); c.rotate(stairs * 0.9)
        rrect(c, -15, 0, 30, 170, 6); fill_out(c, (0.6, 0.6, 0.65), 6)
        c.restore()
    c.restore()

def parachute(c, x, y, s, t):
    sw = math.sin(t * 2) * 0.12
    c.save(); c.translate(x, y); c.rotate(sw); c.scale(s, s)
    c.move_to(-200, -260); c.curve_to(-200, -470, 200, -470, 200, -260)
    for i in range(4):
        x0 = 200 - i * 100
        c.curve_to(x0 - 30, -230, x0 - 70, -230, x0 - 100, -260)
    c.close_path(); fill_out(c, (0.95, 0.55, 0.15), 8)
    for xx in (-200, -100, 0, 100, 200):
        line(c, [(xx, -260), (0, -60)], 3)
    c.restore()
    return sw

def bag(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-90, 100); c.curve_to(-120, -20, -60, -90, 0, -90); c.curve_to(60, -90, 120, -20, 90, 100); c.close_path()
    fill_out(c, (0.15, 0.15, 0.18), 8)
    line(c, [(-25, -100), (0, -80), (25, -105)], 7, (0.85, 0.75, 0.2))
    c.restore()

def sandwich(c, x, y, s, t=0):
    c.save(); c.translate(x, y + math.sin(t * 3) * 6); c.scale(s, s)
    c.move_to(-120, 10); c.curve_to(-120, -60, 120, -60, 120, 10); c.close_path(); fill_out(c, (0.9, 0.65, 0.35), 7)
    rrect(c, -125, 5, 250, 22, 8); fill_out(c, (0.35, 0.75, 0.3), 5)
    rrect(c, -120, 25, 240, 24, 8); fill_out(c, (0.85, 0.3, 0.3), 5)
    for px in (-70, -10, 50):
        c.arc(px, 37, 6, 0, 2 * math.pi); rgb(c, (1, 0.85, 0.85)); c.fill()
    rrect(c, -125, 47, 250, 40, 14); fill_out(c, (0.92, 0.7, 0.4), 7)
    c.restore()

def forest(c, t):
    sky(c)
    rgb(c, (0.3, 0.31, 0.35)); c.rectangle(0, 700, W, 160); c.fill()
    for i in range(6):
        rgb(c, (1, 1, 1)); c.rectangle(i * 220 - 40 + (t * 300) % 220, 775, 120, 10); c.fill()
    rgb(c, (0.36, 0.62, 0.3)); c.rectangle(0, 860, W, H); c.fill()
    line(c, [(0, 860), (W, 860)], 8)
    random.seed(4)
    for i in range(9):
        x = random.random() * W; y = 1000 + random.random() * 700
        if 300 < x < 800 and y > 1150: continue
        c.rectangle(x - 15, y - 40, 30, 90); fill_out(c, (0.45, 0.28, 0.15), 6)
        c.move_to(x - 90, y - 30); c.line_to(x, y - 260); c.line_to(x + 90, y - 30); c.close_path()
        fill_out(c, (0.2, 0.5, 0.25), 7)

def bomb_note(c, x, y, s, rot=-0.05):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-230, -150, 460, 300); fill_out(c, (1, 0.98, 0.9), 8)
    text(c, "LLEVO UNA", 0, -55, 62, (0.1, 0.1, 0.3), "Comic Relief", 0)
    text(c, "BOMBA", 0, 40, 92, (0.85, 0.15, 0.2), "Comic Relief", 0)
    c.restore()

def briefcase(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -30, -70, 60, 30, 10); rgb(c, OUT); c.set_line_width(8); c.stroke()
    rrect(c, -90, -50, 180, 110, 12); fill_out(c, (0.15, 0.15, 0.18), 7)
    c.restore()

def river(c, t):
    sky(c)
    rgb(c, (0.3, 0.55, 0.3)); c.rectangle(0, 700, W, 200); c.fill()
    rgb(c, (0.25, 0.5, 0.85)); c.rectangle(0, 880, W, 380); c.fill()
    for i in range(8):
        x = (i * 170 + t * 60) % (W + 200) - 100
        line(c, [(x, 960 + (i % 3) * 90), (x + 80, 960 + (i % 3) * 90)], 6, (0.6, 0.8, 1))
    rgb(c, (0.93, 0.85, 0.6)); c.rectangle(0, 1250, W, H); c.fill()
    line(c, [(0, 1250), (W, 1250)], 7)

def tape(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -80, -45, 160, 90, 8); fill_out(c, (0.12, 0.12, 0.14), 6)
    for sx in (-1, 1):
        c.arc(sx * 40, 0, 20, 0, 2 * math.pi); fill_out(c, (0.95, 0.95, 0.95), 4)
    c.restore()

def paper(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-60, -80, 120, 160); fill_out(c, (1, 1, 0.95), 5)
    for i in range(5):
        line(c, [(-40, -50 + i * 25), (40, -50 + i * 25)], 3, (0.5, 0.5, 0.6))
    c.restore()

def label_box(c, x, y, txt, size=70, col=(1, 0.85, 0.15), tcol=OUT, s=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.select_font_face("Anton"); c.set_font_size(size); w = c.text_extents(txt)[4] + 70
    rrect(c, -w / 2, -size * 0.85, w, size * 1.7, 24); fill_out(c, col, 9)
    text(c, txt, 0, 0, size, tcol, "Anton", 0)
    c.restore()

def portada(c, t, l1, l2=None, col2=(1, 0.85, 0.15), y=250):
    """Titular de portada: visible y legible DESDE EL FOTOGRAMA 0 del gancho (sin 'pop' desde la nada).
    Ese fotograma es el que YouTube usa como portada. l1 en blanco, l2 (la palabra fuerte) en color.
    Se encoge solo para no salirse. Mantener la zona 1150-1420 libre (subtítulos)."""
    def fit(s, size):
        c.select_font_face("Anton"); c.set_font_size(size)
        w = c.text_extents(s)[4]
        return size * min(1, 960 / max(w, 1))
    s1 = fit(l1, 120)
    s2 = fit(l2, 150) if l2 else 0
    h = s1 * 1.25 + (s2 * 1.25 if l2 else 0) + 60
    rgb(c, (0.05, 0.04, 0.1), 0.72); rrect(c, 30, y - 80, W - 60, h, 30); c.fill()
    wob = math.sin(t * 6) * 0.012
    c.save(); c.translate(W / 2, y - 80 + 30 + s1 * 0.6); c.rotate(wob)
    text(c, l1, 0, 0, s1, (1, 1, 1), "Anton", 14)
    c.restore()
    if l2:
        c.save(); c.translate(W / 2, y - 80 + 30 + s1 * 1.25 + s2 * 0.6); c.rotate(-wob)
        text(c, l2, 0, 0, s2, col2, "Anton", 16)
        c.restore()
