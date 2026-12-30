# ------------------------------------------------------------------ videos 4-6
JULIA = dict(skin=1, hair='long', hcol='#7A3E22', shirt='#7D6BD6')
PACO = dict(skin=2, hair='tuft', hcol='#20182E', shirt='#4E9A66')
REME = dict(skin=0, hair='curly', hcol='#C4452F', shirt='#2FB5A5', acc=('glasses',))
OSCAR = dict(skin=3, hair='flat', hcol='#E2604F', shirt='#5E7FD1')
NURIA = dict(skin=1, hair='pony', hcol='#20182E', shirt=SUN, pants='#35507A')
ANSEL = dict(skin=0, hair='curly', hcol='#8B5A3C', shirt='#6C5AA8', acc=('glasses',))
IVAN = dict(skin=2, hair='tuft', hcol='#C9702A', shirt=CORAL)
CARLA = dict(skin=0, hair='long', hcol='#E4A23A', shirt='#E86A9A', pants='#4C4668')
TOMAS = dict(skin=1, hair='flat', hcol='#2F6B5E', shirt=SKY)

def julia_truth(c, t, T, m):
    wall(c, '#FFE2B8', '#FFD59A'); floor(c, 1290)
    for d, x, y in [(PACO, 170, 1160), (REME, 910, 1160), (OSCAR, 160, 1420), (NURIA, 920, 1420)]:
        who(c, d, x, y, 0.55, t, mood='happy', mouth=abs(math.sin(t*13+x))*0.6, arms='open')
    who(c, JULIA, 540, 1390, 0.85, t, mood='sad' if t > 0.6 else 'happy', arms='head' if t > 1.0 else 'down')
    for k, (s, x, y) in enumerate([('Cantas fatal', 310, 380), ('Ese corte, no', 750, 540), ('Te huele el aliento', 500, 710)]):
        if t > 0.15+k*0.45: bubble(c, x, y, s, 56, (t-0.15-k*0.45)/0.25)

def paco_alone(c, t, T, m):
    wall(c, '#A9C7E8', '#9ABBE0'); floor(c, 1270, '#8A6F9E')
    calendar(c, 250, 500, 0.8, 'DÍA', str(1+int(min(0.999, t/(T*0.7))*365)), PLUM)
    box(c, 130, 1100, 820, 60, 24, '#8B5A3C')
    for x0 in (200, 880): stroke(c, [(x0, 1160), (x0, 1330)], INK, 34)
    who(c, PACO, 360, 1330, 0.8, t, mood='happy', mouth=abs(math.sin(t*9))*0.5, arms='open', look=1)
    box(c, 690, 960, 170, 140, 30, '#E2604F')
    for ang, ln in [(-0.8, 190), (0.0, 260), (0.75, 200)]:
        ex, ey = 775+math.sin(ang)*ln, 970-math.cos(ang)*ln
        curve(c, (775, 965), (775, ey+60), (ex, ey), '#3E8E5A', 20)
        c.save(); c.translate(ex, ey); c.rotate(ang); ell(c, 0, 0, 46, 80); paint(c, '#57C98A'); c.restore()
    if t > 1.0: bubble(c, 770, 560, '...', 90, (t-1.0)/0.3)

def reme_read(c, t, T, m):
    wall(c, '#38486B', '#43567F'); floor(c, 1280, '#6B5B8A')
    box(c, 130, 300, 340, 400, 30, '#0F0B2A', INK, 16)
    circ(c, 300, 450, 70, '#FFF1B8', None); circ(c, 330, 430, 60, '#0F0B2A', None)
    who(c, REME, 560, 1300, 0.9, t, mood='sad', arms='hold', extra=('eyebags',))
    box(c, 200, 1050, 720, 380, 90, '#7D6BBE')
    for i in range(-3, 4): stroke(c, [(560+i*95, 1080), (560+i*95, 1400)], '#6C5AA8', 16)
    for k, (x, y, a) in enumerate([(750, 300, 0.1), (330, 450, -0.12), (770, 580, -0.06)]):
        if t > 0.1+k*0.4:
            c.save(); c.translate(x, y); c.rotate(a); z = back((t-0.1-k*0.4)/0.3); c.scale(z, z)
            box(c, -210, -80, 420, 160, 20, CREAM); text(c, 'SECRETO N.º %d' % (k+1), 0, -15, 40, CORAL)
            text(c, '«Remedios es...»', 0, 45, 46, INK, maxw=380); c.restore()

def oscar_open(c, t, T, m):
    wall(c, '#2D2358', '#3B2F6E'); floor(c, 1300, '#6B5B8A')
    sign(c, 'PANADERÍA', 650, 360, 76, CORAL)
    box(c, 420, 450, 520, 850, 20, '#C9BCE8', INK, 14)
    up = ease_out((t-T*0.45)/1.0)*520
    for k in range(12):
        y = 470+k*68-up
        if y > 455: stroke(c, [(440, y), (920, y)], '#8A7BB5', 14)
    clock(c, 200, 460, 140, 6, 0)
    for i, (d, x) in enumerate([(ANSEL, 60), (JULIA, 190)]):
        who(c, d, x, 1290, 0.5, t, mood='angry', arms='down', look=1)
    who(c, OSCAR, 540, 1390, 0.85, t, mood='sleepy', arms='phone', extra=('eyebags',))
    circ(c, 640, 1100, 36, None, SUN, 20); stroke(c, [(674, 1100), (800, 1100)], SUN, 24)
    for x in (750, 795): stroke(c, [(x, 1100), (x, 1140)], SUN, 18)

def nuria_walk(c, t, T, m):
    col(c, '#8FD3F4'); c.paint()
    circ(c, 880, 380, 100, SUN)
    for k in range(3):
        x = (k*520-t*120) % 1500-200
        for dx, dy, r in [(0, 0, 60), (65, -25, 75), (140, 0, 55)]: circ(c, x+dx, 560+k*40+dy, r, WHITE, None)
    c.rectangle(-100, 1100, 1300, 900); paint(c, '#7BC67E', None)
    c.rectangle(-100, 1230, 1300, 170); paint(c, '#5B5670', None)
    for k in range(8):
        x = (k*190-t*420) % 1520-200
        box(c, x, 1305, 100, 20, 10, CREAM, None)
    px = (1100-t*420) % 1700-200
    stroke(c, [(px, 1220), (px, 860)], '#8B5A3C', 30); box(c, px-140, 780, 280, 120, 20, TEAL); text(c, 'COCHE 20 km', px, 858, 42, CREAM)
    who(c, NURIA, 480, 1330+abs(math.sin(t*8))*-22, 0.8, t*2.5, mood='sleepy' if t < T*0.5 else 'happy', arms='open' if int(t*5) % 2 else 'shrug', extra=('sweat',))

def ansel_box(c, t, T, m):
    wall(c, '#FFC7D1', '#FFB4C2'); floor(c, 1290, '#C9825B')
    piano = t > T*0.6
    who(c, ANSEL, 540, 1370, 0.9, t, mood='shock' if piano else 'sad', arms='head')
    for k in range(3):
        st = 0.1+k*0.65
        if not piano and t > st:
            p = min(1, (t-st)/0.35); y = -100+p*p*760
            x = 540+(k-1)*30
            if t-st > 0.35:
                q = t-st-0.35; x += (-1 if k % 2 else 1)*q*700; y += q*q*900-q*200
            box(c, x-110, y-80, 220, 170, 20, '#C9915A'); stroke(c, [(x, y-80), (x, y+90)], SUN, 30)
            if 0.33 < t-st < 0.55: burst(c, 540, 700, t-st-0.33, WHITE, 12, 180)
    if piano:
        p = ease_out((t-T*0.6)/(T*0.4))
        ell(c, 540, 1372, 120+260*p, 24+34*p); paint(c, INK, None, alpha=0.35)
        y = -150+p*440
        c.save(); c.translate(540, y); c.rotate(math.sin(t*5)*0.06)
        box(c, -330, -200, 660, 330, 40, '#2B2440'); box(c, -300, 30, 600, 80, 10, WHITE)
        for k in range(1, 14): stroke(c, [(-300+k*43, 30), (-300+k*43, 110)], INK, 5)
        for k in (1, 2, 4, 5, 6, 8, 9, 11, 12): box(c, -300+k*43-12, 30, 24, 46, 4, INK, None)
        for x in (-280, 240): box(c, x, 130, 40, 70, 8, '#2B2440')
        c.restore()

def plane(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, 10); c.line_to(60, 150); c.line_to(110, 150); c.line_to(70, 10); c.close_path(); paint(c, '#C9BCE8')
    box(c, -230, -55, 460, 110, 55, WHITE)
    c.move_to(150, -50); c.line_to(230, -150); c.line_to(235, -30); c.close_path(); paint(c, CORAL)
    for k in range(6): circ(c, -120+k*48, -8, 15, SKY, INK, 6)
    circ(c, -185, -5, 22, SKY, INK, 7)
    c.restore()

def ivan_sky(c, t, T, m):
    col(c, '#6FC3F0'); c.paint()
    for k in range(7):
        r = random.Random(k); x = (r.uniform(0, 1400)-t*r.uniform(60, 160)) % 1500-200; y = r.uniform(260, 1350)
        for dx, dy, rad in [(0, 0, 55), (60, -22, 70), (130, 0, 50)]: circ(c, x+dx, y+dy, rad, WHITE, None)
    plane(c, 1400-t*560, 470, 1.0)
    c.save(); c.translate(460, 1030+math.sin(t*2.4)*35); c.rotate(math.sin(t*1.7)*0.12)
    who(c, IVAN, 0, 300, 0.85, t, mood='happy' if t < T*0.5 else 'neutral', arms='wave')
    c.restore()
    for k in range(3):
        x, y = 850+k*70-t*40, 920+k*90+math.sin(t*6+k)*14
        curve(c, (x-45, y), (x-22, y-34), (x, y), INK, 10); curve(c, (x, y), (x+22, y-34), (x+45, y), INK, 10)

def carla_hide(c, t, T, m):
    wall(c, '#B9E6C9', '#A8DEBB'); floor(c, 1280)
    looking = (t % 1.4) < 0.8
    who(c, PACO, 170, 1340, 0.62, t, mood='neutral' if looking else 'sleepy', look=1 if looking else 0)
    who(c, REME, 910, 1340, 0.62, t, mood='neutral' if looking else 'sleepy', look=-1 if looking else 0)
    c.push_group()
    who(c, CARLA, 540, 1360, 0.82, t, mood='neutral' if looking else 'happy', arms='shrug')
    c.pop_group_to_source(); c.paint_with_alpha(1.0 if looking else 0.14)
    sign(c, 'TE ESTÁN MIRANDO' if looking else '¡NADIE MIRA!', 540, 360, 68, CORAL if looking else TEAL)
    if not looking: text(c, '(pero ella tampoco)', 540, 560, 52, INK)

def tomas_frozen(c, t, T, m):
    wall(c, '#C9CBD6', '#BDBFCC'); floor(c, 1280, '#9A8F98')
    clock(c, 540, 470, 170, 12, 0)
    who(c, TOMAS, 540, 1350, 0.9, 0.5, mood='happy', arms='up')
    for k in range(16):
        r = random.Random(k+40); x, y = r.uniform(80, 1000), r.uniform(720, 1150)
        if abs(x-540) > 230:
            c.move_to(x, y-30); c.curve_to(x+28, y+5, x+22, y+28, x, y+28); c.curve_to(x-22, y+28, x-28, y+5, x, y-30); paint(c, '#9FB8D8', INK, 6)
    px = lerp(1150, 610, t/(T*0.4)); py = 690+abs(math.sin(t*9))*-14
    ell(c, px, py, 72, 52); paint(c, '#8C8FA8'); circ(c, px-55, py-45, 34, '#8C8FA8')
    circ(c, px-64, py-52, 7, INK, None)
    c.move_to(px-86, py-46); c.line_to(px-120, py-36); c.line_to(px-84, py-28); c.close_path(); paint(c, SUN, INK, 6)
    for dx in (-18, 22): stroke(c, [(px+dx, py+48), (px+dx, py+74)], CORAL, 10)

SCENES.update({
 'julia_ask': ask(JULIA), 'julia_ok': granted, 'julia_fine': tk('Que todos me|digan la verdad', '*toda la verdad', '0061'), 'julia_truth': julia_truth,
 'paco_ask': ask(PACO, mood='smug', arms='shrug'), 'paco_ok': granted, 'paco_fine': tk('Que nadie|pueda mentirme', '*por si acaso, nadie te hablará', '0062'), 'paco_alone': paco_alone,
 'reme_ask': ask(REME), 'reme_ok': granted, 'reme_fine': tk('Saber todos los|secretos del barrio', '*también los que hablan de ti', '0063'), 'reme_read': reme_read,
 'oscar_ask': ask(OSCAR, mood='smug'), 'oscar_ok': granted, 'oscar_fine': tk('No volver a|hacer cola', '*siempre serás el primero', '0071'), 'oscar_open': oscar_open,
 'nuria_ask': ask(NURIA), 'nuria_ok': granted, 'nuria_fine': tk('Encontrar siempre|aparcamiento', '*a 20 km de donde vas', '0072'), 'nuria_walk': nuria_walk,
 'ansel_ask': ask(ANSEL), 'ansel_ok': granted, 'ansel_fine': tk('Que mis paquetes|lleguen al instante', '*no se indica dónde', '0073'), 'ansel_box': ansel_box,
 'ivan_ask': ask(IVAN, arms='up'), 'ivan_ok': granted, 'ivan_fine': tk('Poder volar', '*aterrizar no incluido', '0081'), 'ivan_sky': ivan_sky,
 'carla_ask': ask(CARLA, mood='smug', arms='shrug'), 'carla_ok': granted, 'carla_fine': tk('Ser invisible', '*solo cuando nadie mira', '0082'), 'carla_hide': carla_hide,
 'tomas_ask': ask(TOMAS), 'tomas_ok': granted, 'tomas_fine': tk('Detener|el tiempo', '*el tuyo también', '0083'), 'tomas_frozen': tomas_frozen,
})
EXTRA_TAIL.update({'julia_truth': 0.8, 'paco_alone': 0.6, 'reme_read': 0.7, 'oscar_open': 0.5, 'nuria_walk': 0.5, 'ansel_box': 0.9,
                   'ivan_sky': 0.6, 'carla_hide': 0.8, 'tomas_frozen': 0.8})

