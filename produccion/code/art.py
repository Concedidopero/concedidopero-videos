"""Original flat-cartoon drawing kit for 'Concedido, pero...' (1080x1920, pycairo)."""
import math, random
import cairo

W, H = 1080, 1920
FONT = "FredokaHeavy"

def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))

INK = '#251C46'
WHITE = '#FFFFFF'
CREAM = '#FFF3DC'
CORAL = '#FF6B5E'
MINT = '#57E6B6'
SUN = '#FFC94A'
SKY = '#8FD3F4'
TEAL = '#1F8A8C'
PLUM = '#5B3A8E'
SKIN = ['#FFD9B3', '#F2B48A', '#C88760', '#8E5C40']

def col(c, h, a=1.0):
    c.set_source_rgba(*rgb(h), a)

def ease_out(x):
    x = max(0, min(1, x)); return 1-(1-x)**3

def back(x):
    x = max(0, min(1, x)); s = 1.9
    return max(0.001, 1+(s+1)*(x-1)**3+s*(x-1)**2)

def lerp(a, b, x):
    return a+(b-a)*max(0, min(1, x))

def rr(c, x, y, w, h, r):
    r = min(r, w/2, h/2)
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0)
    c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi)
    c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()

def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()

def paint(c, fill=None, line=INK, lw=10, alpha=1.0):
    if fill:
        col(c, fill, alpha)
        if line: c.fill_preserve()
        else: c.fill()
    if line:
        col(c, line, alpha); c.set_line_width(lw)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()
    c.new_path()

def box(c, x, y, w, h, r, fill, line=INK, lw=10):
    rr(c, x, y, w, h, r); paint(c, fill, line, lw)

def circ(c, x, y, r, fill, line=INK, lw=10):
    c.new_sub_path(); c.arc(x, y, r, 0, 2*math.pi); paint(c, fill, line, lw)

def stroke(c, pts, color=INK, lw=10):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    paint(c, None, color, lw)

def curve(c, p0, p1, p2, color=INK, lw=10):
    c.new_path(); c.move_to(*p0)
    c.curve_to(p0[0]+(p1[0]-p0[0])*2/3, p0[1]+(p1[1]-p0[1])*2/3,
               p2[0]+(p1[0]-p2[0])*2/3, p2[1]+(p1[1]-p2[1])*2/3, *p2)
    paint(c, None, color, lw)

def font(c, size):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def width(c, s, size):
    font(c, size); return c.text_extents(s).x_advance

def text(c, s, x, y, size, fill=INK, outline=None, ow=14, anchor='mid', maxw=None):
    font(c, size)
    w = c.text_extents(s).x_advance
    if maxw and w > maxw:
        size *= maxw/w; font(c, size); w = maxw
    if anchor == 'mid': x -= w/2
    c.new_path(); c.move_to(x, y); c.text_path(s)
    if outline:
        col(c, outline); c.set_line_width(ow); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    col(c, fill); c.fill()

# ---------------------------------------------------------------- characters
def blinking(t, seed):
    return ((t+seed*0.77) % (2.7+seed % 3*0.4)) < 0.11

def person(c, x, y, s=1.0, skin=0, hair='tuft', hcol='#4A2E2A', shirt=CORAL, pants='#35507A',
           mood='happy', mouth=0.0, t=0.0, seed=1, arms='down', acc=(), look=0, skin_hex=None):
    """(x, y) = point between the feet."""
    sk = skin_hex or SKIN[skin]
    bob = math.sin(t*3.1+seed)*5
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 4, 190, 26); paint(c, INK, None, alpha=0.16)
    for sx in (-55, 55):
        stroke(c, [(sx, -190), (sx*1.15, -20)], INK, 62); stroke(c, [(sx, -190), (sx*1.15, -20)], pants, 40)
        box(c, sx*1.15-52+(12 if sx > 0 else -12), -42, 104, 48, 24, '#2B2440')
    c.translate(0, bob)
    # hair behind head
    if hair == 'long':
        box(c, -185, -760, 370, 380, 150, hcol)
    if hair == 'pony':
        ell(c, 170, -600, 60, 130); paint(c, hcol)
    # body (pear shape)
    c.move_to(-95, -440)
    c.curve_to(-150, -360, -165, -210, -128, -170)
    c.curve_to(-70, -135, 70, -135, 128, -170)
    c.curve_to(165, -210, 150, -360, 95, -440)
    c.close_path(); paint(c, shirt)
    curve(c, (-55, -432), (0, -385), (55, -432), INK, 8)
    if 'buttons' in acc:
        for k in range(3): circ(c, 0, -350+k*55, 10, CREAM, INK, 5)
    # arms
    def arm(side, hand, elbow):
        p0 = (side*105, -390)
        curve(c, p0, elbow, hand, INK, 58); curve(c, p0, elbow, hand, shirt, 38)
        circ(c, hand[0], hand[1], 36, sk)
    wob = math.sin(t*9+seed)*14
    poses = {
        'down':  [((-175, -215), (-190, -330)), ((175, -215), (190, -330))],
        'up':    [((-235, -600+wob), (-240, -390)), ((235, -600-wob), (240, -390))],
        'open':  [((-250, -360+wob/2), (-200, -300)), ((250, -360-wob/2), (200, -300))],
        'wave':  [((-175, -215), (-190, -330)), ((245+wob, -560), (250, -370))],
        'hold':  [((-70, -270), (-200, -280)), ((70, -270), (200, -280))],
        'phone': [((-175, -215), (-190, -330)), ((110, -340), (230, -270))],
        'head':  [((-170, -610), (-270, -420)), ((170, -610), (270, -420))],
        'shrug': [((-235, -430), (-190, -300)), ((235, -430), (190, -300))],
    }
    behind_head = arms in ('head',)
    if not behind_head:
        arm(-1, *poses[arms][0]); arm(1, *poses[arms][1])
    # head
    box(c, -160, -730, 320, 290, 125, sk)
    for sx in (-1, 1):
        circ(c, sx*162, -580, 30, sk)
    box(c, -152, -722, 304, 274, 118, sk, None)
    face(c, mood, mouth, t, seed, look, sk)
    # hair front
    if hair == 'tuft':
        c.move_to(-162, -620); c.curve_to(-190, -790, 40, -800, 60, -760)
        c.curve_to(90, -840, 190, -790, 120, -750); c.curve_to(185, -720, 170, -660, 162, -620)
        c.curve_to(120, -700, -40, -690, -162, -620); paint(c, hcol)
    elif hair == 'long':
        c.move_to(-165, -590); c.curve_to(-190, -800, 190, -800, 165, -590)
        c.curve_to(100, -700, 0, -690, -30, -720); c.curve_to(-60, -670, -130, -660, -165, -590); paint(c, hcol)
    elif hair == 'pony':
        c.move_to(-165, -600); c.curve_to(-180, -790, 180, -790, 165, -600)
        c.curve_to(120, -690, -100, -680, -165, -600); paint(c, hcol)
    elif hair == 'curly':
        for k, (hx, hy, r) in enumerate([(-140, -670, 60), (-95, -725, 70), (-20, -750, 75), (60, -740, 70), (125, -700, 62), (155, -640, 45)]):
            circ(c, hx, hy, r, hcol)
    elif hair == 'flat':  # flat cap
        c.move_to(-170, -665); c.curve_to(-150, -790, 130, -810, 170, -690)
        c.line_to(215, -665); c.line_to(-170, -650); c.close_path(); paint(c, hcol)
    elif hair == 'bun':
        circ(c, 0, -800, 68, hcol)
        c.move_to(-164, -610); c.curve_to(-190, -790, 190, -790, 164, -610)
        c.curve_to(110, -700, -110, -700, -164, -610); paint(c, hcol)
        stroke(c, [(-75, -855), (85, -775)], SUN, 16)
    elif hair == 'fringe_bad':
        c.move_to(-170, -540); c.curve_to(-200, -800, 200, -800, 170, -540)
        c.line_to(128, -560); c.line_to(130, -690)
        for k, (hx, hy) in enumerate([(95, -640), (60, -715), (25, -670), (-15, -735), (-55, -650), (-90, -700), (-128, -620)]):
            c.line_to(hx, hy)
        c.line_to(-128, -560); c.close_path(); paint(c, hcol)
    if 'glasses' in acc:
        for sx in (-62, 62):
            circ(c, sx, -590, 52, None, INK, 10)
        stroke(c, [(-12, -592), (12, -592)], INK, 10)
    if 'halfmoon' in acc:
        for sx in (-62, 62):
            c.new_sub_path(); c.arc(sx, -562, 48, 0, math.pi); c.close_path(); paint(c, None, SUN, 11)
        stroke(c, [(-14, -562), (14, -562)], SUN, 9)
    if 'beard' in acc:
        c.move_to(-150, -545); c.curve_to(-170, -380, 170, -380, 150, -545)
        c.curve_to(90, -500, 60, -530, 0, -525); c.curve_to(-60, -530, -90, -500, -150, -545); paint(c, hcol)
        mouth_shape(c, 0, -485, mood, mouth)
    if 'eyebags' in acc:
        for sx in (-62, 62): curve(c, (sx-30, -555), (sx, -535), (sx+30, -555), '#9B6A8A', 9)
    if 'sweat' in acc:
        yy = -700+((t*130) % 120)
        c.move_to(190, yy-35); c.curve_to(220, yy, 215, yy+25, 190, yy+25); c.curve_to(165, yy+25, 160, yy, 190, yy-35); paint(c, SKY, INK, 6)
    if 'wrinkles' in acc:
        for sx in (-1, 1):
            curve(c, (sx*75, -520), (sx*95, -500), (sx*80, -475), '#8A6A5A', 6)
        curve(c, (-50, -668), (0, -682), (50, -668), '#8A6A5A', 6)
    if behind_head:
        arm(-1, *poses[arms][0]); arm(1, *poses[arms][1])
    c.restore()

def mouth_shape(c, x, y, mood, amp):
    if amp > 0.08:
        ell(c, x, y+6, 34+amp*10, 8+amp*38); paint(c, '#7A2338', INK, 8)
        if amp > 0.35:
            ell(c, x, y+10+amp*22, 20, 10); paint(c, '#FF8793', None)
        return
    if mood in ('happy', 'smug'):
        curve(c, (x-48, y-6), (x+(14 if mood == 'smug' else 0), y+44), (x+48, y-(20 if mood == 'smug' else 6)))
    elif mood == 'sad':
        curve(c, (x-40, y+22), (x, y-18), (x+40, y+22))
    elif mood == 'shock':
        ell(c, x, y+10, 24, 32); paint(c, '#7A2338', INK, 8)
    elif mood == 'angry':
        box(c, x-42, y-4, 84, 30, 14, WHITE, INK, 8)
    elif mood == 'sleepy':
        ell(c, x, y+6, 18, 14); paint(c, '#7A2338', INK, 8)
    else:
        stroke(c, [(x-32, y+6), (x+32, y+6)])

def face(c, mood, mouth, t, seed, look, sk):
    for sx in (-62, 62):
        if blinking(t, seed) and mood != 'shock':
            stroke(c, [(sx-30, -590), (sx+30, -590)])
        else:
            r = 46 if mood == 'shock' else 38
            ell(c, sx, -590, r, r*1.12); paint(c, WHITE, INK, 8)
            pr = 9 if mood == 'shock' else 17
            px = sx+look*13
            circ(c, px, -586, pr, INK, None)
            circ(c, px+6, -593, max(3, pr*0.3), WHITE, None)
            if mood == 'sleepy':
                c.save(); ell(c, sx, -590, r, r*1.12); c.clip()
                c.rectangle(sx-60, -650, 120, 62); paint(c, sk, None); c.restore()
                stroke(c, [(sx-36, -588), (sx+36, -588)])
        tilt = {'sad': -18, 'angry': 20, 'shock': 0, 'smug': 8}.get(mood, 0)*(1 if sx < 0 else -1)
        lift = -18 if mood == 'shock' else 0
        stroke(c, [(sx-32, -655+lift-tilt/2), (sx+32, -655+lift+tilt/2)], INK, 13)
    for sx in (-105, 105):
        ell(c, sx, -525, 26, 16); paint(c, '#FF7F7F', None, alpha=0.45)
    curve(c, (-8, -552), (16, -530), (-6, -522), INK, 7)
    mouth_shape(c, 0, -495, mood, mouth)

def clerk(c, x, y, s=1.0, t=0.0, mouth=0.0, mood='smug', arms='down'):
    person(c, x, y, s, hair='bun', hcol=PLUM, shirt=CORAL, pants=PLUM, mood=mood, mouth=mouth, t=t, seed=5,
           acc=('halfmoon', 'buttons'), arms=arms, skin_hex='#A8E6C4')

# ---------------------------------------------------------------- sets & props
def wall(c, base, dots):
    col(c, base); c.paint()
    for j in range(-1, 18):
        for i in range(-1, 10):
            circ(c, i*130+(65 if j % 2 else 0), j*120, 11, dots, None)

def floor(c, y, color='#C9825B'):
    c.rectangle(-200, y, W+400, H-y+300); paint(c, color, None)
    stroke(c, [(-200, y), (W+200, y)], INK, 10)
    for i in range(-3, 14):
        stroke(c, [(i*110+40, y+20), (i*180-300, H+200)], '#B36D49', 6)

def sign(c, s, x, y, size=60, fill=PLUM, tc=CREAM, maxw=900):
    w = min(width(c, s, size), maxw)+90
    box(c, x-w/2, y-size, w, size*1.6, 34, fill)
    text(c, s, x, y+size*0.14, size, tc, maxw=maxw)

def bell(c, x, y, ring=0.0):
    c.save(); c.translate(x, y); c.rotate(math.sin(ring*40)*0.12*max(0, 1-ring))
    box(c, -75, 0, 150, 26, 12, INK)
    c.new_sub_path(); c.arc(0, 2, 62, math.pi, 2*math.pi); c.close_path(); paint(c, SUN)
    circ(c, 0, -66, 14, SUN)
    c.restore()

def booth(c, t, mouth=0.0, mood='smug', arms='down', x=740, y=1210, s=1.0):
    """Ticket window: clerk behind an arched opening with counter."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-300, 60); c.line_to(-300, -560); c.arc(0, -560, 300, math.pi, 2*math.pi); c.line_to(300, 60); c.close_path()
    paint(c, TEAL, INK, 14)
    c.move_to(-250, 40); c.line_to(-250, -550); c.arc(0, -550, 250, math.pi, 2*math.pi); c.line_to(250, 40); c.close_path()
    paint(c, '#2D2358', INK, 10)
    c.save()
    c.move_to(-250, 40); c.line_to(-250, -550); c.arc(0, -550, 250, math.pi, 2*math.pi); c.line_to(250, 40); c.close_path(); c.clip()
    for k in range(14):
        r = random.Random(k)
        circ(c, r.uniform(-240, 240), r.uniform(-750, -200), 4+2*math.sin(t*3+k), SUN, None)
    clerk(c, 0, 330, 0.82, t, mouth, mood, arms)
    c.restore()
    box(c, -340, 0, 680, 70, 26, SUN)
    box(c, -305, 66, 610, 300, 20, '#E2604F')
    text(c, 'DESEOS', 0, 250, 92, CREAM, INK, 14)
    c.restore()
    bell(c, x+230*s, y-28*s, (t % 1.0) if t < 1 else 1)

def stage_window(c, t, mouth=0.0, mood='smug', arms='down'):
    wall(c, '#FFE2B8', '#FFD59A')
    floor(c, 1270)
    sign(c, 'VENTANILLA DE DESEOS', 540, 330, 66)
    booth(c, t, mouth, mood, arms, x=760, y=1140, s=0.85)

def ticket(c, t, T, wish, fine, num, stamp_at=None, lens=True):
    """Signature shot: the wish ticket and the magnifier that reveals the small print."""
    wall(c, '#2D2358', '#3B2F6E')
    y0 = 380+(1-back(t/0.35))*700
    c.save(); c.translate(540, y0+430); c.rotate(-0.025); c.translate(-540, -(y0+430))
    box(c, 110, y0, 860, 900, 40, CREAM, INK, 14)
    for k in range(9):
        circ(c, 110, y0+90+k*90, 22, '#2D2358'); circ(c, 970, y0+90+k*90, 22, '#2D2358')
    text(c, 'DESEO N.º %s' % num, 540, y0+100, 52, '#8A7BB5')
    stroke(c, [(190, y0+140), (890, y0+140)], '#C9BCE8', 8)
    lines = wish.split('|')
    for i, l in enumerate(lines):
        text(c, l, 540, y0+260+i*110, 92, INK, maxw=730)
    # stamp
    k = (t-0.05)/0.18
    c.save(); c.translate(540, y0+500); c.rotate(-0.12); z = lerp(2.4, 1.0, k); c.scale(z, z)
    rr(c, -290, -80, 580, 160, 24); paint(c, None, CORAL, 18)
    text(c, 'CONCEDIDO', 0, 35, 100, CORAL, maxw=520)
    c.restore()
    fy = y0+830
    text(c, fine, 540, fy, 27, '#6E5F99', maxw=760)
    c.restore()
    if not lens: return
    p = ease_out((t-0.25)/0.55)
    lx, ly = lerp(980, 540, p), lerp(1600, fy+10, p)+math.sin(t*2.5)*6
    R = 230*lerp(0.55, 1.0, p)
    stroke(c, [(lx+R*0.7, ly+R*0.7), (lx+R*1.5, ly+R*1.5)], INK, 76)
    stroke(c, [(lx+R*0.7, ly+R*0.7), (lx+R*1.5, ly+R*1.5)], '#8B5A3C', 50)
    c.save(); c.arc(lx, ly, R, 0, 2*math.pi); c.clip()
    col(c, '#FFFDF4'); c.paint()
    parts = fine.lstrip('*').split()
    rows, cur = [], ''
    for w_ in parts:
        if len(cur)+len(w_) > 13 and cur: rows.append(cur); cur = w_
        else: cur = (cur+' '+w_).strip()
    rows.append(cur)
    for i, l in enumerate(rows):
        yy = ly-(len(rows)-1)*42+i*84+24
        half = math.sqrt(max(1, R*R-min(abs(yy-ly)+30, R*0.8)**2))
        text(c, ('*' if i == 0 else '')+l, lx, yy, 72, CORAL, maxw=half*1.8)
    c.restore()
    circ(c, lx, ly, R, None, INK, 34); circ(c, lx, ly, R, None, SUN, 16)
    curve(c, (lx-R*0.72, ly-R*0.25), (lx-R*0.62, ly-R*0.68), (lx-R*0.2, ly-R*0.76), WHITE, 16)

def calendar(c, x, y, s, top, big, color=CORAL):
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -150, -170, 300, 340, 28, WHITE)
    box(c, -150, -170, 300, 100, 28, color)
    for sx in (-80, 80): box(c, sx-13, -200, 26, 64, 13, INK, None)
    text(c, top, 0, -98, 54, WHITE, maxw=270)
    if big == '∞':
        c.new_path(); c.move_to(0, 45)
        c.curve_to(55, -40, 130, -10, 110, 55); c.curve_to(90, 115, 30, 95, 0, 45)
        c.curve_to(-30, -5, -90, -25, -110, 35); c.curve_to(-130, 100, -55, 130, 0, 45); paint(c, None, INK, 24)
    elif big == '✕':
        for sx in (-1, 1): stroke(c, [(-65*sx, -20), (65*sx, 110)], CORAL, 34)
    else:
        text(c, big, 0, 100, 160, INK, maxw=260)
    c.restore()

def clock(c, x, y, r, hour, minute):
    circ(c, x, y, r, WHITE, INK, 16)
    for k in range(12):
        a = k*math.pi/6
        stroke(c, [(x+math.sin(a)*r*0.78, y-math.cos(a)*r*0.78), (x+math.sin(a)*r*0.88, y-math.cos(a)*r*0.88)], INK, 8)
    for ang, ln, lw in [((hour % 12+minute/60)*math.pi/6, 0.48, 20), (minute*math.pi/30, 0.72, 12)]:
        stroke(c, [(x, y), (x+math.sin(ang)*r*ln, y-math.cos(ang)*r*ln)], INK, lw)
    circ(c, x, y, 16, CORAL)

def phone(c, x, y, s, level='100%', fill=MINT):
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -70, -130, 140, 260, 28, INK)
    box(c, -56, -108, 112, 214, 12, '#DFF6FF', None)
    box(c, -40, -30, 76, 42, 8, fill, INK, 6); box(c, 36, -19, 12, 20, 3, INK, None)
    text(c, level, 0, 70, 40, INK)
    c.restore()

def cat(c, x, y, s, t, mouth=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    curve(c, (120, -40), (270, -60), (210+math.sin(t*4)*30, -220), INK, 66)
    curve(c, (120, -40), (270, -60), (210+math.sin(t*4)*30, -220), '#F4A24C', 44)
    ell(c, 0, -90, 150, 110); paint(c, '#F4A24C')
    for sx in (-70, 70): ell(c, sx, 0, 44, 28); paint(c, CREAM)
    for sx in (-1, 1):
        c.move_to(sx*50, -350); c.line_to(sx*145, -420); c.line_to(sx*140, -270); c.close_path(); paint(c, '#F4A24C')
    ell(c, 0, -250, 160, 130); paint(c, '#F4A24C')
    for dx in (-28, 0, 28): stroke(c, [(dx, -370), (dx*0.8, -325)], '#C9702A', 14)
    for sx in (-62, 62):
        ell(c, sx, -265, 40, 46); paint(c, MINT, INK, 8)
        ell(c, sx, -262, 12, 36); paint(c, INK, None)
        circ(c, sx+9, -280, 8, WHITE, None)
    c.move_to(-14, -215); c.line_to(14, -215); c.line_to(0, -200); c.close_path(); paint(c, CORAL, INK, 5)
    if mouth > 0.08:
        ell(c, 0, -170+mouth*8, 30, 8+mouth*34); paint(c, '#7A2338', INK, 8)
    else:
        curve(c, (-34, -184), (-17, -164), (0, -188), INK, 7); curve(c, (0, -188), (17, -164), (34, -184), INK, 7)
    for sx in (-1, 1):
        for dy in (-215, -190):
            stroke(c, [(sx*90, dy), (sx*215, dy-12+(dy+215)*0.9)], INK, 6)
    c.restore()

def fly(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    flap = math.sin(t*38)*0.35
    for sx in (-1, 1):
        c.save(); c.translate(sx*70, -80); c.rotate(sx*(0.7+flap)); ell(c, 0, -70, 60, 115); paint(c, '#DFF6FF', INK, 8, 0.92); c.restore()
    ell(c, 0, 20, 115, 135); paint(c, '#4C4668')
    for k in range(3):
        curve(c, (-90+k*8, 60+k*34), (0, 90+k*34), (90-k*8, 60+k*34), '#2F2A45', 10)
    for sx in (-1, 1):
        circ(c, sx*62, -90, 72, '#E8545C'); circ(c, sx*55, -88, 30, WHITE, INK, 6); circ(c, sx*52, -86, 13, INK, None)
    curve(c, (-35, -18), (0, 14), (35, -18), INK, 9)
    # Pilar's sun hat
    ell(c, 0, -165, 170, 36); paint(c, SUN)
    c.new_sub_path(); c.arc(0, -170, 82, math.pi, 2*math.pi); c.close_path(); paint(c, SUN)
    box(c, -82, -196, 164, 26, 6, CORAL, INK, 7)
    c.restore()

def bubble(c, x, y, s, size=64, pop=1.0, tail=1):
    if pop <= 0: return
    c.save(); c.translate(x, y); z = back(pop); c.scale(z, z)
    w = width(c, s, size)+80
    c.move_to(-20*tail, size*0.6); c.line_to(-70*tail, size*1.5); c.line_to(30*tail, size*0.6); paint(c, WHITE, INK, 10)
    box(c, -w/2, -size*0.85, w, size*1.6, 40, WHITE)
    text(c, s, 0, size*0.3, size, INK)
    c.restore()

def burst(c, x, y, t, color=SUN, n=14, r0=260):
    k = ease_out(t/0.4)
    if t > 0.7: return
    for i in range(n):
        a = i*2*math.pi/n+0.2
        stroke(c, [(x+math.cos(a)*r0*(0.8+k*0.5), y+math.sin(a)*r0*(0.8+k*0.5)),
                   (x+math.cos(a)*r0*(1.0+k*0.8), y+math.sin(a)*r0*(1.0+k*0.8))], color, 20*(1-t/0.7))

def falling(c, t, kind, n=26):
    for i in range(n):
        r = random.Random(i*7+1)
        x = r.uniform(40, 1040)+math.sin(t*3+i)*30
        y = ((r.uniform(0, 1700)+t*r.uniform(350, 650)) % 1900)-150
        c.save(); c.translate(x, y); c.rotate(math.sin(t*4+i)*0.7)
        if kind == 'bills':
            box(c, -70, -45, 140, 90, 10, CREAM, INK, 6)
            text(c, 'DEUDA', 0, 13, 36, CORAL)
        else:
            box(c, -16, -32, 32, 64, 8, [CORAL, MINT, SUN, SKY][i % 4], None)
        c.restore()
