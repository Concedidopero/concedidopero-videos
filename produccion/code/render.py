"""Builds the three videos: scenes + voice + original SFX/music + captions -> MP4.
usage: python3 -I render.py <video-key> <outdir>   |   python3 -I render.py --stills <video-key> <outdir>"""
import sys, os, glob, math, random, hashlib, subprocess
import numpy as np, soundfile as sf, cairo, librosa
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scripts import V
from art import *

AUDIO = os.path.join(HERE, '..', 'audio')
FPS, SR = 30, 44100
HANDLE = '@concedidopero'

NICO = dict(skin=0, hair='tuft', hcol='#3B2A55', shirt=SKY)
MARTA = dict(skin=2, hair='long', hcol='#2E1B1B', shirt=SUN, pants='#7A4B8C')
EVA = dict(skin=1, hair='flat', hcol='#D9742B', shirt='#4E9A66', acc=('beard',))
LOLA = dict(skin=1, hair='pony', hcol='#C4452F', shirt=MINT)
BRUNO = dict(skin=3, hair='curly', hcol='#1E1A2B', shirt='#7D6BD6')
PILAR = dict(skin=0, hair='bun', hcol='#B7A6D9', shirt='#E86A9A', acc=('glasses',))
TEO = dict(skin=2, hair='curly', hcol='#5A3320', shirt=CORAL)
SARA = dict(skin=0, hair='pony', hcol='#2B2440', shirt='#2FB5A5', pants='#2B2440')
RAMON = dict(skin=1, hair='flat', hcol='#35507A', shirt='#E4A23A', acc=('glasses',))

def who(c, d, x, y, s, t, extra=(), **kw):
    k = dict(d); k['acc'] = tuple(k.get('acc', ()))+tuple(extra); k.update(kw)
    k.setdefault('seed', len(k.get('hair', ''))+k.get('skin', 0)*3+int(k.get('shirt', '#000000')[1:3], 16) % 7)
    person(c, x, y, s, t=t, **k)

# ------------------------------------------------------------------ scenes: f(c, t, T, m)  m = mouth level of this line
def intro(c, t, T, m):
    stage_window(c, t, 0, 'smug', 'wave')
    who(c, NICO, 250, 1330, 0.72, t, mood='neutral', look=1, arms='down')
    if t > T*0.55:
        k = (t-T*0.55)/0.35
        c.save(); c.translate(540, 560); c.rotate(-0.06); z = back(k); c.scale(z, z)
        box(c, -430, -95, 860, 190, 36, CREAM)
        text(c, '*la letra pequeña, también', 0, 22, 56, CORAL, maxw=780)
        c.restore()

def outro(c, t, T, m):
    stage_window(c, t, 0, 'smug', 'open')
    who(c, MARTA, 250, 1330, 0.72, t, mood='neutral', look=1, arms='shrug')
    bubble(c, 300, 650, '¿Y TÚ?', 110, (t-T*0.45)/0.35)

def ask(d, prop=None, mood='happy', arms='open'):
    def f(c, t, T, m):
        stage_window(c, t, 0, 'neutral', 'down')
        x = 300-ease_out(1-t/0.45 if t < 0.45 else 0)*500
        who(c, d, x, 1340, 0.82, t, mood=mood, look=1, arms=arms)
        if prop: prop(c, t, T, x)
    return f

def granted(c, t, T, m):
    wall(c, TEAL, '#27999B')
    burst(c, 540, 830, max(0, t-0.35), SUN, 16, 380)
    shake = math.sin(t*90)*18*max(0, 1-abs(t-0.45)/0.18)
    c.save(); c.translate(shake, 0)
    booth(c, t+1, m, 'happy' if t > 0.45 else 'smug', 'up' if t > 0.45 else 'down', x=540, y=1010, s=1.1)
    c.restore()
    if t > 0.35:
        c.save(); c.translate(540, 360); c.rotate(-0.12); z = lerp(2.6, 1.0, (t-0.35)/0.12); c.scale(z, z)
        box(c, -380, -100, 760, 200, 30, CREAM, CORAL, 20)
        text(c, 'CONCEDIDO', 0, 42, 124, CORAL, maxw=700)
        c.restore()

def tk(wish, fine, num):
    return lambda c, t, T, m: ticket(c, t, T, wish, fine, num)

def nico_night(c, t, T, m):
    wall(c, '#1D1740', '#2A2158')
    for k in range(30):
        r = random.Random(k); circ(c, r.uniform(60, 500), r.uniform(230, 640), 3+2*abs(math.sin(t*2+k)), CREAM, None)
    box(c, 640, 300, 320, 340, 30, '#0F0B2A', INK, 16)
    circ(c, 800, 450, 85, '#FFF1B8', None); circ(c, 835, 425, 72, '#0F0B2A', None)
    hr = 1+int(min(0.999, t/T)*5)
    box(c, 90, 700, 270, 130, 24, INK); text(c, '%d:00' % hr, 225, 797, 90, CORAL)
    box(c, 90, 960, 140, 460, 50, '#8B5A3C')
    who(c, NICO, 560, 1330, 0.85, t, extra=('eyebags',), mood='neutral', arms='down', look=int(math.sin(t*1.6)*1.4))
    box(c, 150, 1080, 850, 360, 70, '#5E7FD1')
    box(c, 150, 1080, 850, 80, 40, CREAM)
    if t > 0.8:
        for k, (bx, by, r) in enumerate([(770, 800, 20), (820, 740, 34)]):
            circ(c, bx, by, r, WHITE, INK, 8)
        ell(c, 870, 640, 150, 100); paint(c, WHITE, INK, 10)
        if t > 1.6: text(c, '?', 870, 683, 130, '#C9BCE8')

def marta_q(c, t, T, m):
    wall(c, '#FFC7D1', '#FFB4C2'); floor(c, 1300, '#9BB8D9')
    box(c, 590, 420, 380, 640, 180, '#DFF6FF', INK, 24)
    who(c, MARTA, 390, 1360, 0.92, t, mood='neutral', mouth=m, arms='phone', look=1)
    ang = 0.25+abs(math.sin(t*11))*0.3
    c.save(); c.translate(620, 800); c.rotate(-2.5)
    for s in (-1, 1):
        c.save(); c.rotate(s*ang); stroke(c, [(0, 0), (150, 0)], '#AEB7C8', 30); stroke(c, [(0, 0), (-80, s*20)], INK, 18); circ(c, -105, s*30, 34, None, CORAL, 20); c.restore()
    circ(c, 0, 0, 12, INK)
    c.restore()

def marta_yes(c, t, T, m):
    wall(c, SUN, '#FFD873'); floor(c, 1290)
    for i, (d, x, y) in enumerate([(NICO, 170, 1040), (BRUNO, 540, 990), (LOLA, 910, 1040)]):
        who(c, d, x, y+abs(math.sin(t*7+i))*-30, 0.6, t, mood='happy', mouth=m, arms='up')
    who(c, dict(MARTA, hair='fringe_bad'), 540, 1420, 0.85, t, mood='happy' if t < T*0.55 else 'neutral', arms='down', extra=('sweat',))
    if t > 0.5: sign(c, '¡CLARO QUE SÍ!', 540, 330, 96, CORAL)

def eva_big(c, t, T, m):
    wall(c, '#3A2A6B', '#48357F')
    falling(c, t, 'bills', 22)
    who(c, EVA, 540, 1400, 0.8, t, mood='happy' if t < T*0.62 else 'shock', arms='up' if t < T*0.62 else 'head')
    z = back(t/0.35)
    c.save(); c.translate(540, 440); c.scale(z, z); box(c, -460, -120, 920, 220, 40, MINT); text(c, 'MILLONARIO', 0, 42, 150, INK, maxw=850); c.restore()
    if t > T*0.62:
        c.save(); c.translate(540, 690); c.rotate(-0.04); z = back((t-T*0.62)/0.3); c.scale(z, z); box(c, -420, -95, 840, 180, 40, CORAL); text(c, 'EN DEUDAS', 0, 40, 130, CREAM, maxw=780); c.restore()

def lola_stuck(c, t, T, m):
    wall(c, '#F2A15F', '#EE9350')
    box(c, 110, 330, 380, 430, 30, '#FF7B54', INK, 18)
    circ(c, 300, 700, 130, SUN, None); box(c, 118, 700, 364, 52, 0, '#B9486B', None)
    stroke(c, [(300, 340), (300, 750)], INK, 14)
    clock(c, 760, 470, 165, 19, 0+(1 if (t*2) % 1 < 0.5 else 0))
    calendar(c, 790, 790, 0.62, 'DOMINGO', '∞', PLUM)
    floor(c, 1260, '#A86A55')
    box(c, 120, 900, 700, 380, 100, '#6C5AA8')
    who(c, LOLA, 450, 1340, 0.8, t, mood='sad', arms='down', extra=('eyebags',))
    box(c, 90, 1140, 190, 260, 60, '#7D6BBE'); box(c, 660, 1140, 190, 260, 60, '#7D6BBE')

def rip_prop(c, t, T, x):
    a = ease_out((t-0.9)/0.6)
    calendar(c, x+80+a*240, 600-a*60, 0.66, 'LUNES', '✕' if a > 0.5 else '1')

def bruno_fine_extra(c, t, T, m):
    wall(c, '#2D2358', '#3B2F6E')
    days = ['LUNES', 'MARTES', 'MIÉRC.', 'JUEVES']
    sign(c, 'TU NUEVA SEMANA', 540, 340, 64, TEAL)
    for i, d in enumerate(days):
        y = 520+i*200
        name, colr = d, CREAM
        if i == 0:
            k = ease_out((t-0.5)/0.4)
            c.save(); c.translate(540+k*900, y+k*k*300); c.rotate(k); box(c, -360, -75, 720, 160, 36, CREAM); text(c, 'LUNES', 0, 35, 100, INK); c.restore()
            continue
        if i == 1 and t > 1.1: name, colr = 'LUNES', CORAL
        z = back((t-1.1)/0.35) if (i == 1 and t > 1.1) else 1
        c.save(); c.translate(540, y-(200*ease_out((t-1.6)/0.4) if t > 1.6 else 0)); c.scale(z, z)
        box(c, -360, -75, 720, 160, 36, colr); text(c, name, 0, 35, 100, INK if colr == CREAM else CREAM); c.restore()
    text(c, '*la letra pequeña no perdona', 540, 1330, 40, '#8A7BB5')

def bruno_cry(c, t, T, m):
    wall(c, '#A9C7E8', '#9ABBE0'); floor(c, 1270, '#8A6F9E')
    calendar(c, 260, 530, 1.0, 'LUNES', '1')
    clock(c, 780, 500, 150, 7, 0)
    who(c, BRUNO, 540, 1300, 0.85, t, mood='sad', arms='head')
    for sx in (-1, 1):
        for k in range(3):
            p = (t*1.6+k/3) % 1
            circ(c, 540+sx*(70+p*170), 800+p*p*330, 18, SKY, INK, 6)
    box(c, 130, 1110, 820, 80, 26, '#8B5A3C')

def case_prop(c, t, T, x):
    box(c, x+90, 1150, 230, 180, 30, '#8B5A3C'); box(c, x+160, 1110, 90, 60, 20, None, INK, 16)
    stroke(c, [(x+90, 1230), (x+320, 1230)], SUN, 20)

def pilar_fly(c, t, T, m):
    wall(c, '#9FE3FF', '#8EDAFA')
    circ(c, 850, 420, 110, SUN)
    c.rectangle(-100, 1150, 1300, 900); paint(c, '#F7D98B', None)
    day = 1+int(min(0.999, t/(T*0.85))*28)
    calendar(c, 260, 500, 0.85, 'DÍA', str(day), TEAL)
    for x0 in (90, 990): stroke(c, [(x0, 700), (x0, 1220)], '#8B5A3C', 44)
    curve(c, (90, 800), (540, 1300), (990, 800), CORAL, 70)
    fly(c, 540+math.sin(t*2)*22, 920+math.sin(t*3)*12, 1.05, t)
    if day >= 28: sign(c, 'FIN DE LAS VACACIONES', 540, 1300, 54, CORAL)

def teo_prop(c, t, T, x):
    phone(c, x+130, 1340-340*0.82, 0.85, '8%', CORAL)

def teo_crank(c, t, T, m):
    wall(c, '#38486B', '#43567F'); floor(c, 1280, '#6B5B8A')
    who(c, TEO, 360, 1350, 0.92, t*2.2, mood='sad', arms='down', extra=('sweat', 'eyebags'))
    box(c, 560, 820, 360, 520, 44, '#B7C0D8')
    phone(c, 740, 1020, 1.25, '100%')
    a = t*9
    hx, hy = 740+math.cos(a)*110, 1220+math.sin(a)*70
    circ(c, 740, 1220, 30, INK)
    stroke(c, [(740, 1220), (hx, hy)], INK, 38); stroke(c, [(740, 1220), (hx, hy)], '#AEB7C8', 20)
    curve(c, (470, 1030), (560, 1250), (hx, hy), INK, 58); curve(c, (470, 1030), (560, 1250), (hx, hy), CORAL, 38)
    circ(c, hx, hy, 40, SKIN[2])
    calendar(c, 250, 480, 0.6, 'DÍA', str(100+int(t*8)), PLUM)
    sign(c, '¡NO PARES!', 720, 520, 60, CORAL)

def sara_fine_extra(c, t, T, m):
    ticket(c, t, T, 'Ser la más|rápida del mundo', '*en todo', '0107')

def sara_old(c, t, T, m):
    old = t > T*0.55
    wall(c, '#B9E6C9', '#A8DEBB'); floor(c, 1280)
    if not old:
        for k in range(10):
            yy = 520+k*80; off = (t*1900+k*370) % 1500
            stroke(c, [(1150-off, yy), (1330-off, yy)], WHITE, 14)
    d = dict(SARA)
    if old: d.update(hcol='#E6E2EE', acc=('wrinkles', 'glasses'))
    who(c, d, 380, 1350, 0.9, t, mood='shock' if old else 'happy', arms='open' if old else 'up')
    box(c, 640, 1080, 320, 220, 30, '#FF9BB0'); box(c, 640, 1080, 320, 60, 30, CREAM)
    text(c, '90' if old else '20', 800, 1250, 110, INK)
    for k in range(3):
        x = 710+k*90
        box(c, x-10, 1010, 20, 70, 6, SKY, INK, 6); ell(c, x, 985+math.sin(t*12+k)*4, 14, 24); paint(c, SUN, INK, 5)
    if old: burst(c, 380, 850, t-T*0.55, WHITE, 14, 300)
    sign(c, 'AL DÍA SIGUIENTE' if old else 'AYER', 540, 340, 64)

def cat_prop(c, t, T, x):
    cat(c, x+250, 1340, 0.52, t)

def ramon_cat(c, t, T, m):
    wall(c, '#FFB38A', '#FFA77A'); floor(c, 1290)
    who(c, RAMON, 280, 1210, 0.72, t, mood='shock', arms='head', extra=('sweat',))
    for k, (x, y) in enumerate([(700, 380), (330, 440), (770, 580), (400, 280), (720, 780), (820, 250), (230, 570)]):
        start = k*T/8
        if t > start: bubble(c, x, y, '¡COMIDA!', 58+k*3, (t-start)/0.25)
    cat(c, 690, 1340, 1.05, t, m)

SCENES = {
 'intro': intro, 'outro': outro,
 'nico_ask': ask(NICO, mood='sleepy', arms='shrug'), 'nico_ok': granted,
 'nico_fine': tk('No volver a|tener sueño', '*sueños incluidos', '0042'), 'nico_night': nico_night,
 'marta_ask': ask(MARTA), 'marta_ok': granted, 'marta_fine': tk('Que todos me|den la razón', '*aunque no la tengas', '0043'),
 'marta_q': marta_q, 'marta_yes': marta_yes,
 'eva_ask': ask(EVA, mood='smug', arms='open'), 'eva_ok': granted, 'eva_big': eva_big,
 'lola_ask': ask(LOLA), 'lola_ok': granted, 'lola_fine': tk('Que el domingo|no acabe nunca', '*a las 7 de la tarde', '0051'), 'lola_stuck': lola_stuck,
 'bruno_ask': ask(BRUNO, rip_prop, 'smug', 'phone'), 'bruno_ok': granted,
 'bruno_fine': tk('Que no haya|más lunes', '*los martes se llaman lunes', '0052'), 'bruno_cry': bruno_cry,
 'pilar_ask': ask(PILAR, case_prop, 'smug', 'shrug'), 'pilar_ok': granted,
 'pilar_fine': tk('Vacaciones para|toda la vida', '*la vida de una mosca', '0053'), 'pilar_fly': pilar_fly,
 'teo_ask': ask(TEO, teo_prop, 'neutral', 'phone'), 'teo_ok': granted,
 'teo_fine': tk('Batería que no|se acabe nunca', '*la energía la pones tú', '0106'), 'teo_crank': teo_crank,
 'sara_ask': ask(SARA, arms='up'), 'sara_ok': granted, 'sara_fine': sara_fine_extra, 'sara_old': sara_old,
 'ramon_ask': ask(RAMON, cat_prop, arms='open'), 'ramon_ok': granted,
 'ramon_fine': tk('Leer la mente|de mi gato', '*y no podrás dejar de oírlo', '0108'), 'ramon_cat': ramon_cat,
}
EXTRA_TAIL = {'intro': 0.2, 'eva_big': 0.8, 'pilar_fly': 1.0, 'sara_old': 0.8, 'ramon_cat': 0.7, 'outro': 1.2,
              'nico_night': 0.6, 'bruno_fine': 0.5, 'teo_crank': 0.7, 'marta_yes': 0.6, 'lola_stuck': 0.4}

for _f in sorted(glob.glob(os.path.join(HERE, 'scenes_*.py'))):   # one file per batch of new videos
    exec(open(_f, encoding='utf-8').read())

# ------------------------------------------------------------------ audio
def env(n, a=0.005, d=0.2):
    t = np.arange(n)/SR
    return np.minimum(1, t/a)*np.exp(-t/d)

def tone(f, dur, d=0.2, harm=((1, 1),)):
    t = np.arange(int(dur*SR))/SR
    return sum(a*np.sin(2*np.pi*f*h*t) for h, a in harm)*env(len(t), d=d)

def sfx_bell():  return 0.22*tone(1760, 1.0, 0.28, ((1, 1), (2.76, 0.35), (5.4, 0.12)))
def sfx_stamp():
    n = int(0.35*SR); t = np.arange(n)/SR; r = np.random.default_rng(3)
    return 0.6*np.sin(2*np.pi*(120-180*t)*t)*env(n, d=0.09)+0.25*r.standard_normal(n)*env(n, d=0.025)
def sfx_pop():
    n = int(0.12*SR); t = np.arange(n)/SR
    return 0.22*np.sin(2*np.pi*(380+2600*t)*t)*env(n, d=0.04)
def sfx_whoosh():
    n = int(0.4*SR); r = np.random.default_rng(5); x = r.standard_normal(n)
    x = np.convolve(x, np.ones(18)/18, 'same')
    return 0.22*x*np.sin(np.pi*np.arange(n)/n)**2
def sfx_reveal():
    out = np.zeros(int(0.9*SR))
    for i, f in enumerate([988, 1319, 1661, 2093]):
        x = 0.09*tone(f, 0.5, 0.16); s = int(i*0.07*SR); out[s:s+len(x)] += x
    return out
def sfx_twist():
    out = np.zeros(int(0.9*SR))
    for i, f in enumerate([330, 311, 262]):
        x = 0.14*tone(f, 0.45, 0.2, ((1, 1), (2, 0.4), (3, 0.2))); s = int(i*0.17*SR); out[s:s+len(x)] += x
    return out

def music(n):
    """Original 8-bar pizzicato/marimba loop generated here (no third-party material)."""
    beat = 60/104
    chords = [[0, 4, 7], [9, 12, 16], [5, 9, 12], [7, 11, 14]]
    mel = [12, None, 16, 19, None, 16, 14, None, 12, None, 9, 12, None, 14, 11, None]
    out = np.zeros(n+SR)
    def add(at, x, g):
        s = int(at*SR)
        if s < n: out[s:s+len(x)] += g*x[:len(out)-s]
    hz = lambda st: 261.63*2**(st/12)
    i = 0
    while i*beat < n/SR:
        ch = chords[(i//4) % 4]; at = i*beat
        add(at, tone(hz(ch[0]-24), 0.5, 0.18, ((1, 1), (2, 0.25))), 0.5)
        add(at+beat/2, sum(tone(hz(s-12), 0.25, 0.07) for s in ch), 0.12)
        for half in (0, 1):
            note = mel[(i*2+half) % len(mel)]
            if note is not None: add(at+half*beat/2, tone(hz(note), 0.4, 0.1, ((1, 1), (4, 0.18))), 0.22)
        i += 1
    return out[:n]

# ------------------------------------------------------------------ timeline
def timeline(key):
    items, t = [], 0.0
    for scene, v, spoken, cap in V[key]:
        k = hashlib.md5((v+spoken).encode()).hexdigest()[:10]
        x, sr = sf.read(os.path.join(AUDIO, k+'.wav'), dtype='float32')
        x = librosa.resample(x, orig_sr=sr, target_sr=SR)
        x = x/max(1e-6, np.sqrt(np.mean(x[np.abs(x) > 0.02]**2)))*0.14
        lead = 0.40 if v == 'C' else 0.10
        tail = (0.30 if v == 'C' else 0.18)+EXTRA_TAIL.get(scene, 0)
        dur = round((lead+len(x)/SR+tail)*FPS)/FPS
        items.append(dict(scene=scene, v=v, cap=cap or spoken, x=x, start=t, lead=lead, dur=dur, vlen=len(x)/SR))
        t += dur
    return items, t

def mix(items, total):
    n = int(total*SR)+1
    voice = np.zeros(n); fx = np.zeros(n)
    def put(buf, at, x):
        s = int(at*SR); e = min(n, s+len(x))
        if e > s: buf[s:e] += x[:e-s]
    for it in items:
        s = it['scene']; a = it['start']
        put(voice, a+it['lead'], it['x'])
        if s.endswith('_ok'): put(fx, a, sfx_bell()); put(fx, a+0.36, sfx_stamp())
        elif s.endswith('_fine'):
            put(fx, a, sfx_whoosh()); put(fx, a+0.06, sfx_stamp()*0.6); put(fx, a+0.55, sfx_reveal()); put(fx, a+it['dur']-0.55, sfx_twist())
        elif s.endswith('_ask'): put(fx, a, sfx_whoosh())
        elif s == 'intro': put(fx, a, sfx_bell()); put(fx, a+it['dur']*0.55, sfx_pop())
        elif s == 'ramon_cat':
            for k in range(7): put(fx, a+k*it['dur']/8, sfx_pop())
        else: put(fx, a, sfx_pop())
        if s == 'eva_big': put(fx, a+it['dur']*0.62, sfx_twist())
        if s == 'sara_old': put(fx, a+it['dur']*0.55, sfx_twist())
    mu = music(n)
    speaking = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(2205)/2205, 'same')
    win = np.ones(8820)/8820
    speaking = np.clip(np.convolve(speaking, win, 'same')*3, 0, 1)
    mu *= 0.20-0.11*speaking
    mu[-SR:] *= np.linspace(1, 0, SR)
    out = voice+fx*0.8+mu
    return np.clip(out, -0.98, 0.98).astype(np.float32)

def mouth_level(it, t):
    x = it['x']; s = int((t-it['lead'])*SR)
    if s < 0 or s >= len(x): return 0.0
    r = np.sqrt(np.mean(x[max(0, s-500):s+900]**2))
    return float(max(0, min(1, (r-0.02)/0.2)))

# ------------------------------------------------------------------ captions
def chunks(it):
    words = []
    for w in it['cap'].split():
        hi = '*' in w
        words.append((w.replace('*', ''), hi))
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w[0][-1] in '.,:;?!' or sum(len(a) for a, _ in cur) >= 14:
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    weights = [sum(len(a) for a, _ in g)+2+(6 if g[-1][0][-1] in '.:?!' else 3 if g[-1][0][-1] == ',' else 0) for g in groups]
    tot = sum(weights); t = it['lead']; out = []
    for g, wg in zip(groups, weights):
        out.append((t, g)); t += it['vlen']*wg/tot
    return out

def draw_caption(c, it, t):
    cur = None
    for at, g in chunks(it):
        if t >= at-0.02: cur = (at, g)
    if not cur or t > it['lead']+it['vlen']+0.35: return
    at, g = cur
    size = 92
    sp = width(c, 'a a', size)-width(c, 'aa', size)
    total = sum(width(c, w, size) for w, _ in g)+sp*(len(g)-1)
    if total > 940:
        size *= 940/total; sp *= 940/total; total = 940
    z = 0.82+0.18*back((t-at)/0.14)
    c.save(); c.translate(540, 1500); c.scale(z, z)
    x = -total/2
    for w, hi in g:
        text(c, w, x, 0, size, MINT if hi else WHITE, INK, 22, anchor='left')
        x += width(c, w, size)+sp
    c.restore()

def frame(c, it, t, total_t, total):
    f = SCENES[it['scene']]
    c.save()
    z = 1.0+0.055*(t/it['dur'])
    if it['scene'].endswith('_ok'): z = lerp(1.14, 1.0, t/0.3)
    c.translate(540, 850); c.scale(z, z); c.translate(-540, -850)
    f(c, t, it['dur'], mouth_level(it, t))
    c.restore()
    draw_caption(c, it, t)
    c.save(); font(c, 36); c.set_source_rgba(1, 1, 1, 0.75)
    w = c.text_extents(HANDLE).x_advance
    rr(c, 540-w/2-22, 150, w+44, 58, 29); c.set_source_rgba(*rgb(INK), 0.45); c.fill()
    c.move_to(540-w/2, 192); c.set_source_rgba(1, 1, 1, 0.92); c.show_text(HANDLE); c.restore()
    c.rectangle(0, 0, 1080*total_t/total, 12); paint(c, MINT, None)

def main():
    stills = sys.argv[1] == '--stills'
    key, outdir = sys.argv[-2], sys.argv[-1]
    os.makedirs(outdir, exist_ok=True)
    items, total = timeline(key)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    if stills:
        for i, it in enumerate(items):
            t = it['dur']*0.82
            frame(c, it, t, it['start']+t, total)
            surf.write_to_png(os.path.join(outdir, '%s-%02d-%s.png' % (key[:2], i, it['scene'])))
        print(key, 'seconds', round(total, 2), 'scenes', len(items)); return
    wav = os.path.join(HERE, '..', key+'.wav'); sf.write(wav, mix(items, total), SR)
    out = os.path.join(outdir, key+'.mp4')
    assert not os.path.exists(out), out
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    nframes = round(total*FPS); idx = 0
    for f in range(nframes):
        T = f/FPS
        while idx+1 < len(items) and T >= items[idx+1]['start']-1e-6: idx += 1
        it = items[idx]
        frame(c, it, T-it['start'], T, total)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0
    print(out, round(total, 2), 's', nframes, 'frames')

if __name__ == '__main__':
    main()
