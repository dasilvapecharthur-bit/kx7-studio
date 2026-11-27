"""Ep8 'Everyone gets a color... except me' — sets, halos, crystal, machine, screens. Built on gtalib."""
import sys, math, random, os
sys.path.insert(0, '/home/claude/ep8')
from gtalib import *
from gtalib import _m
from rend import out
from PIL import Image, ImageDraw
import numpy as np, cv2
PI = math.pi

C.CAST['goldman'] = dict(top='#e8b84a', top_tex=None, pants='#c89a30', shoes='#3a2a14', hair='#f0d060', hairstyle='short', mustache=True, girth=1.1)
C.CAST['leo'] = dict(top='#8d9099', pants='#4a4e58', shoes='#d8d8dc', hair='#2a1a14', hairstyle='spiky', scale=.8, head_r=1.06, skin='#d99a6c')

HALO = {'gold': '#ffcc33', 'blue': '#3aa0ff', 'green': '#4ad46a', 'grey': '#7a7a84', 'black': '#141018'}

def halo(S, pos, col, t=0.0, sc_=1.0, k=1.0, ph=0.0):
    """glowing ring floating above a character's head. col: name in HALO. k: 0..1 intensity (0 = off)."""
    if k <= .01: return
    P = np.asarray(pos, f32); y = P[1] + (3.3 if col != 'black' else 3.75) * sc_ + .06 * math.sin(t * 2.4 + ph)
    c = HALO[col]
    if col == 'black':
        mat = _m(c, .6); glow = 0
    else:
        mat = _m(c, .2, (.45 if col == 'grey' else 1.0) * k)
    n = 18; r = .34 * sc_
    prev = None
    for i in range(n + 1):
        a = i / n * 6.2832 + t * .8
        q = V(P[0] + math.cos(a) * r, y, P[2] + math.sin(a) * r)
        if prev is not None: S.rs.cap(prev, q, .045 * sc_, mat)
        prev = q

def halo_glow2d(img, S, pos, col, sc_=1.0, k=1.0, t=0.0):
    """additive 2D bloom around the ring (black halo -> purple glitch sparks)"""
    try: x, y, d = proj(S, V(pos[0], pos[1] + 3.3 * sc_, pos[2]))
    except Exception: return img
    if not (0 < x < 720 and 0 < y < 1280) or k <= .01: return img
    H_, W_ = img.shape[:2]
    rad = max(30, 900 / max(d, 1.0) * sc_)
    if col == 'black':
        im = img.copy(); rnd = np.random.RandomState(int(t * 20))
        for i in range(10):
            a = rnd.rand() * 6.28; rr = rad * (.6 + .6 * rnd.rand())
            cv2.line(im, (int(x + math.cos(a) * rr * .5), int(y + math.sin(a) * rr * .2)), (int(x + math.cos(a) * rr), int(y + math.sin(a) * rr * .4)), (190, 90, 255), 2, cv2.LINE_AA)
        return cv2.addWeighted(img, .35, im, .65, 0)
    c = np.array([int(HALO[col][i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    yy, xx = np.ogrid[0:H_, 0:W_]
    g = np.exp(-(((xx - x) / (rad * 1.3)) ** 2 + ((yy - y) / (rad * .6)) ** 2))
    return np.clip(img.astype(np.float32) + g[..., None] * c * .45 * k, 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ the crystal
def crystal(S, p, s=1.0, t=0.0, col='#bfe8ff', k=1.0, broken=False):
    """tall faceted octahedron: emissive core + 6 glowing facet edges, slow spin, chains above"""
    P = np.asarray(p, f32); spin = t * .5
    top = P + V(0, 1.9 * s, 0); bot = P - V(0, 2.2 * s, 0)
    core = _m(col, .9, (.9 if not broken else .05) * k + (.05 if broken else 0))
    S.rs.ell(P, V(.62, 1.75, .62) * s, core)
    S.rs.ell(P + V(0, .2 * s, 0), V(.78, .9, .78) * s, _m(col, .95, .55 * k))
    edge = _m('#ffffff' if not broken else '#3a3a44', .6, (1.2 * k if not broken else 0))
    for n in range(6):
        a = spin + n * 1.0472
        eq = P + V(math.cos(a) * .82 * s, .2 * s, math.sin(a) * .82 * s)
        S.rs.cap(top, eq, .035 * s, edge); S.rs.cap(eq, bot, .035 * s, edge)
        a2 = spin + (n + 1) * 1.0472
        S.rs.cap(eq, P + V(math.cos(a2) * .82 * s, .2 * s, math.sin(a2) * .82 * s), .03 * s, edge)
    if broken:
        for j in range(4): S.rs.cap(P + V(.1 * j - .15, .8 * s, .63 * s), P + V(.2 - .1 * j, -.5 * s, .64 * s), .03 * s, _m('#141418', .3))

def crystal_beams2d(img, S, p, t, k=1.0, cols=('#ffcc33', '#3aa0ff', '#4ad46a', '#ff6fb0')):
    try: x, y, _ = proj(S, V(*p))
    except Exception: return img
    im = img.astype(np.float32); H_, W_ = img.shape[:2]
    lay = np.zeros_like(im)
    for i, c in enumerate(cols):
        a = math.pi / 2 + (i - 1.5) * .25 + .08 * math.sin(t + i)
        x2 = x + math.cos(a) * 1400; y2 = y + math.sin(a) * 1400
        col = tuple(int(c[j:j + 2], 16) for j in (1, 3, 5))
        cv2.line(lay, (int(x), int(y)), (int(x2), int(y2)), col, 40, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 18)
    return np.clip(im + lay * .55 * k, 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ ceremony hall (gold mood)
def hall(S, t, crystal_k=1.0, broken=False):
    S.rs.box(V(0, -.05, -4), V(14, .05, 16), _m('#c98a4a', .3))              # wood floor
    S.rs.box(V(0, 6, -11), V(14, 6, .2), _m('#f3e3c0', .2))                  # back wall
    for sx in (-1, 1):
        S.rs.box(V(sx * 9, 6, -4), V(.2, 6, 16), _m('#efd9b0', .2))
        for k in range(4):                                                     # arched windows
            S.rs.box(V(sx * 8.85, 5.5, -9 + k * 4), V(.05, 2.2, .9), _m('#bfe8ff', .9, .5))
            S.rs.ell(V(sx * 8.85, 7.7, -9 + k * 4), V(.05, .9, .9), _m('#bfe8ff', .9, .5))
    for k in range(6):                                                         # gold columns
        x = -7 + k * 2.8
        S.rs.cap(V(x, 0, -10.4), V(x, 11, -10.4), .35, _m('#e8b84a', .7))
    S.rs.ell(V(0, .25, -5), V(3.2, .25, 3.2), _m('#7a1a2a', .3))             # round stage (red)
    S.rs.ell(V(0, .52, -5), V(3.0, .04, 3.0), _m('#c8232c', .25))
    for r in range(3):                                                         # seat rows
        for i in range(9):
            x = -6 + i * 1.5; z = 1.0 + r * 1.6
            S.rs.box(V(x, .45, z), V(.6, .45, .5), _m('#9a2030', .3))
            S.rs.box(V(x, 1.0, z + .45), V(.6, .55, .08), _m('#9a2030', .3))
    crystal(S, (0, 8.0 + .15 * math.sin(t * 1.3), -5), 1.6, t, k=crystal_k, broken=broken)
    S.rs.cap(V(0, 9.8, -5), V(0, 12, -5), .05, _m('#bdbdc6', .8))

# ------------------------------------------------------------------ split street: gold vs grey
def house(S, x, z, col, roof, s=1.0, gold=False):
    S.rs.box(V(x, 1.6 * s, z), V(1.3, 1.6, 1.2) * s, _m(col, .85 if gold else .2))
    S.rs.box(V(x, 3.4 * s, z), V(1.45, .25, 1.35) * s, _m(roof, .6 if gold else .2))
    for wx in (-.6, .6):
        S.rs.box(V(x + wx * s, 2.0 * s, z + 1.21 * s), V(.28, .35, .02) * s, _m('#bfe8ff', .8, .2))
    S.rs.box(V(x, .7 * s, z + 1.21 * s), V(.3, .7, .02) * s, _m('#5a3a24', .3))
def split_street(S, t, colors_on=1.0):
    S.rs.box(V(0, -.05, -6), V(16, .05, 22), _m('#e6d2a8', .2))
    S.rs.box(V(0, -.02, -6), V(1.6, .03, 22), _m('#8a8a92', .2))           # road
    for k in range(5):
        z = 2 - k * 4.2
        g = colors_on
        house(S, -4.0, z, '#f2c94c' if g > .5 else '#d8c8a0', '#e0a020' if g > .5 else '#b8a070', 1.0, gold=g > .5)
        house(S, 4.0, z, '#9a9aa4', '#6a6a74', 1.0)
        if k % 2 == 0:
            S.rs.cap(V(-2.2, 0, z + 1.5), V(-2.2, 3.2, z + 1.5), .08, _m('#e8b84a' if g > .5 else '#5a5a62', .7))
            S.rs.ell(V(-2.2, 3.35, z + 1.5), V(.25, .25, .25), _m('#fff2b0', .2, .8 * g))
            S.rs.ell(V(2.4, .02, z + .5), V(.8, .02, .5), _m('#7a8a9a', .95))   # puddles on the grey side
    S.rs.box(V(0, 4, -22), V(3.0, 4, 1.5), _m('#f3e3c0', .2))             # town hall at the end
    S.rs.ell(V(0, 8.6, -22), V(1.8, 1.2, 1.4), _m('#e8b84a', .5))
    crystal(S, (0, 10.6 + .1 * math.sin(t), -22), .7, t, k=colors_on)

# ------------------------------------------------------------------ basement corridor of doors (cold blue)
def corridor(S, t, open_door=-1, opened=0.0):
    L = 30
    S.rs.box(V(0, -.05, -L / 2), V(2.6, .05, L / 2 + 2), _m('#3a4250', .5))
    S.rs.box(V(0, 4.05, -L / 2), V(2.6, .05, L / 2 + 2), _m('#2a3040', .3))
    for sx in (-1, 1):
        S.rs.box(V(sx * 2.6, 2, -L / 2), V(.05, 2, L / 2 + 2), _m('#4a5568', .3))
    cols = ['gold', 'blue', 'green', 'grey']
    for k in range(12):
        z = 1 - k * 2.6
        for sx in (-1, 1):
            c = cols[(k + (sx > 0)) % 4]
            S.rs.box(V(sx * 2.5, 1.5, z), V(.08, 1.5, .8), _m('#7a8698', .7))
            S.rs.ell(V(sx * 2.4, 1.6, z + .5), V(.05, .14, .14), _m(HALO[c], .2, 1.0))
        S.rs.box(V(0, 3.95, z), V(.6, .04, .25), _m('#e8f4ff', .2, 1.0))   # ceiling lights

# ------------------------------------------------------------------ machine room (red/purple)
def machine_room(S, t, power=1.0, screen_img=None, main_cable=True, pull=0.0):
    S.rs.box(V(0, -.05, -4), V(12, .05, 12), _m('#2a2030', .5))
    S.rs.box(V(0, 7, -12), V(12, 7, .2), _m('#3a2440', .3))
    for sx in (-1, 1): S.rs.box(V(sx * 11, 7, -4), V(.2, 7, 12), _m('#34203c', .3))
    # the machine: big drum + rings + core
    S.rs.cap(V(0, 0, -6), V(0, 4.2, -6), 2.2, _m('#5a5a6a', .8))
    for k in range(4): S.rs.ell(V(0, .8 + k * 1.0, -6), V(2.35, .12, 2.35), _m('#8a8a9a', .9))
    for k in range(8):   # control panels with glowing slots around the drum
        a = -1.2 + k * .34; px = math.sin(a) * 2.25; pz = -6 + math.cos(a) * 2.25
        S.rs.box(V(px, 2.0, pz), V(.28, .9, .06), _m('#3a3a46', .6), Ry(a))
        for r in range(3): S.rs.box(V(px, 1.5 + r * .45, pz) + Ry(a) @ V(0, 0, .07), V(.18, .05, .02), _m(['#ff3a6a', '#3aa0ff', '#ffcc33'][(k + r) % 3], .3, 1.0 * power), Ry(a))
    # cables to the ceiling (to the crystal far above)
    rnd = random.Random(4)
    for k in range(28):
        a = k / 28 * 6.28; x0 = math.cos(a) * 2.0; z0 = -6 + math.sin(a) * 2.0
        x1 = x0 * .4 + rnd.uniform(-.3, .3); z1 = -6 + (z0 + 6) * .4
        col = ['#ffcc33', '#3aa0ff', '#4ad46a', '#9a9aa4', '#c84aff'][k % 5]
        S.rs.cap(V(x0, 4.2, z0), V(x1, 14, z1), .09, _m(col, .4, .35 * power))
    # wall screen
    if screen_img is not None:
        S.box(V(-6.5, 5.0, -11.75), V(3.6, 2.2, .05), None, '#ffffff', tex=world.img_tex, tp={'img': screen_img}, emissive=.9 * max(power, .15))
    if main_cable: main(S, pull)

def main(S, pull=0.0):
    """thick yellow/black striped MAIN cable from the machine to a socket on a pillar; plug at Otto's hand height"""
    a = V(1.6, 1.0, -4.6); b = V(4.3, 1.35, -2.25)
    n = 10
    for i in range(n):
        p0 = a + (b - a) * (i / n); p1 = a + (b - a) * ((i + 1) / n)
        S.rs.cap(p0, p1, .2, _m('#ffcc1a' if i % 2 == 0 else '#1d1d24', .4))
    S.rs.cap(V(4.75, 0, -2.0), V(4.75, 1.7, -2.0), .18, _m('#5a5a66', .6))          # socket pillar
    S.rs.box(V(4.62, 1.35, -2.0), V(.06, .25, .25), _m('#2a2a30', .5))
    off = V(-.5, .15, .55) * pull
    S.rs.box(V(4.45, 1.35, -2.15) + off, V(.18, .2, .2), _m('#ffcc1a', .5, .4 * (1 - pull)))   # the plug
    lab = getimg('mainlab', lambda: textimg(['MAIN'], (240, 110), '#ffffff', '#c8232c', '#1d1d24', 80))
    S.box(V(4.75, 2.0, -1.8), V(.3, .14, .01), None, '#ffffff', tex=world.img_tex, tp={'img': lab})

# ------------------------------------------------------------------ Leo's grey bedroom (night, rain)
def leo_room(S, t):
    S.rs.box(V(0, -.05, -1), V(5, .05, 5), _m('#6a6e78', .3))
    S.rs.box(V(0, 3, -4), V(5, 3, .1), _m('#8a8e98', .2))
    S.rs.box(V(-4.5, 3, -1), V(.1, 3, 5), _m('#7a7e88', .2))
    S.rs.box(V(1.6, 3.4, -3.88), V(1.0, .8, .02), _m('#2a3a5a', .9, .3))   # window (night)
    S.rs.box(V(-1.5, .45, -2.6), V(1.3, .45, .8), _m('#5a5e68', .3))      # bed
    S.rs.box(V(-1.5, .95, -2.6), V(1.25, .1, .75), _m('#9a9ea8', .2))      # grey blanket
    S.rs.box(V(-2.4, 1.15, -3.0), V(.35, .15, .3), _m('#d8d8dc', .2))      # pillow
    S.rs.box(V(2.8, 1.5, -3.85), V(.9, .05, .15), _m('#5a4a3a', .3))       # shelf + photo
    S.rs.box(V(2.6, 1.8, -3.82), V(.22, .28, .03), _m('#c8c8cc', .3))

# ------------------------------------------------------------------ AI painted backdrop plates (parallax far layer)
_PL = {}
def plate(S, name, center, w, h, yaw=0.0, k=1.0):
    """big image-textured plane far behind the 3D set (only if the file exists)"""
    pth = '/home/claude/ep8/plates/%s.png' % name
    if not os.path.exists(pth): return False
    if name not in _PL: _PL[name] = cv2.cvtColor(cv2.imread(pth), cv2.COLOR_BGR2RGB)
    S.box(V(*center), V(w, h, .05), Ry(yaw), '#ffffff', tex=world.img_tex, tp={'img': _PL[name]}, emissive=.85 * k)
    return True

# ------------------------------------------------------------------ in-world screens
def screen_txt(lines, size=(720, 900), bg='#0a1a2a', fg='#7ad8ff', hl=None, fs=70):
    key = 'scr_' + '|'.join(lines) + str(hl)
    def mk():
        im = Image.new('RGB', size, bg); d = ImageDraw.Draw(im)
        y = 120
        for i, ln in enumerate(lines):
            col = fg
            if hl and i in hl: col = hl[i]
            d.text((360, y), ln, font=fnt(fs), fill=col, anchor='ma'); y += fs + 24
        for yy in range(0, size[1], 6): d.line((0, yy, size[0], yy), fill=(0, 0, 0), width=1)
        return im
    return getimg(key, mk)

def name_list(highlight=-1):
    rows = [('AVA STONE', 'GOLD', '#ffcc33'), ('MAX REED', 'BLUE', '#3aa0ff'), ('LEO PARK', 'GREY', '#b8b8c0'),
            ('NOAH CRUZ', 'GOLD', '#ffcc33'), ('LILY MOSS', 'GREEN', '#4ad46a'), ('SAM WOOD', 'GREY', '#b8b8c0'),
            ('ZOE KING', 'GOLD', '#ffcc33'), ('BEN HALE', 'GREY', '#b8b8c0')]
    key = 'names%d' % highlight
    def mk():
        im = Image.new('RGB', (900, 760), '#0a1420'); d = ImageDraw.Draw(im)
        d.text((40, 24), 'ASSIGNED COLORS', font=fnt(54), fill='#ff5a7a')
        for i, (n, c, col) in enumerate(rows):
            y = 110 + i * 78
            if i == highlight: d.rectangle((20, y - 8, 880, y + 62), fill='#3a1020')
            d.text((40, y), n, font=fnt(52), fill='#e8eef8'); d.text((560, y), c, font=fnt(52), fill=col)
        for yy in range(0, 760, 6): d.line((0, yy, 900, yy), fill=(0, 0, 0), width=1)
        return im
    return getimg(key, mk)

def _bulb():
    im, d = ST.canvas()
    ST.shape(d, ST.blob(512, 420, 230, 250, 64, .02, 2), ST.C('#ffe45a'))
    ST.shape(d, [(420, 620), (604, 620), (590, 760), (434, 760)], ST.C('#b8b8c0'))
    for k in range(3): d.line([(440, 660 + k * 35), (584, 660 + k * 35)], fill=ST.OL, width=14)
    for a in range(0, 360, 45):
        x = 512 + math.cos(math.radians(a)) * 330; y = 420 + math.sin(math.radians(a)) * 330
        if 200 < a < 340 or a < 20 or a > 160: d.line([(512 + math.cos(math.radians(a)) * 280, 420 + math.sin(math.radians(a)) * 280), (x, y)], fill=ST.C('#ffe45a'), width=22)
    return ST.finish(im)
ST.MAKERS.update(bulb=_bulb)


# smoke poof (from ep7)
def poof(img, k, cx=.5, cy=.4, R=.42, seed=3):
    """k in [0,1]: 0-.2 burst + white flash, .2-1 smoke puffs expanding & fading. centre in fractions."""
    if k <= 0 or k >= 1: return img
    H_, W_ = img.shape[:2]
    im = img.astype(np.float32)
    if k < .12 and R >= .4: im = im * (1 - (1 - k / .12) * .85) + 255 * (1 - k / .12) * .85
    pim = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).convert('RGBA')
    lay = Image.new('RGBA', pim.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rnd = random.Random(seed)
    grow = 1 - (1 - min(1, k / .35)) ** 3
    fade = 1.0 if k < .55 else max(0, 1 - (k - .55) / .45)
    for i in range(22):
        a = rnd.uniform(0, 6.283); dist = rnd.uniform(.15, 1.0) * R * W_ * grow
        r = (rnd.uniform(.12, .24) * W_) * (.5 + .7 * grow)
        x = cx * W_ + math.cos(a) * dist; y = cy * H_ + math.sin(a) * dist * .9 - k * 40
        g = rnd.randint(215, 250)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(g, g, g + 3, int(255 * fade)), outline=(150, 150, 160, int(200 * fade)), width=5)
    for i in range(6):  # core
        r = W_ * .28 * grow * (1 - .15 * i / 6)
        x = cx * W_ + rnd.uniform(-30, 30); y = cy * H_ + rnd.uniform(-30, 30)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(248, 248, 252, int(255 * fade)))
    pim = Image.alpha_composite(pim, lay)
    return np.asarray(pim.convert('RGB'))
