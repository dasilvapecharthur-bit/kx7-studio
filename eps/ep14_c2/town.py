"""In This Town — Christmas sets in the low-poly night-city style (reuses sets_c2 primitives)."""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e14')
from sets_c2 import *
import sets_c2 as SX
from sets_c2 import _hash, _shade
from PIL import Image, ImageDraw
import numpy as np, r3, cvx
from c2lib import *
import c2lib

XC = ['#ff4a4a', '#ffd23a', '#4ad8ff', '#6aff7a', '#ff7ad8', '#ffa23a']

# ---------------------------------------------------------------- advent calendar texture
def _cal_img(open_n=0, d25=0.0, w=640, h=704):
    im = Image.new('RGBA', (w, h), (92, 26, 34, 255)); d = ImageDraw.Draw(im)
    d.rectangle((6, 6, w - 7, h - 7), outline=(236, 196, 90, 255), width=8)
    cols = [(46, 120, 74), (176, 44, 52), (46, 120, 74), (176, 44, 52)]
    cw, ch = (w - 40) / 6, 112
    n = 0
    for r in range(4):
        for c in range(6):
            x0 = 20 + c * cw + 5; y0 = 22 + r * (ch + 10); n += 1
            if n <= open_n:
                d.rectangle((x0, y0, x0 + cw - 10, y0 + ch), fill=(14, 8, 12, 255), outline=(236, 196, 90, 255), width=3)
                d.polygon([(x0, y0), (x0 + 16, y0 + 6), (x0 + 16, y0 + ch - 6), (x0, y0 + ch)], fill=(120, 30, 40, 255))
            else:
                d.rectangle((x0, y0, x0 + cw - 10, y0 + ch), fill=cols[(r + c) % 4] + (255,), outline=(236, 196, 90, 255), width=3)
                f = SX.fnt(SX.F_BLACK, 40)
                d.text((x0 + cw / 2 - 5, y0 + ch / 2), str(n), font=f, fill=(255, 236, 170, 255), anchor='mm')
    # door 25: tall, person shaped
    x0, x1, y0, y1 = w / 2 - 92, w / 2 + 92, 520, h - 24
    if d25 < .02:
        d.rounded_rectangle((x0, y0, x1, y1), 14, fill=(70, 20, 90, 255), outline=(255, 120, 255, 255), width=5)
        d.ellipse((w / 2 - 34, y0 + 22, w / 2 + 34, y0 + 90), outline=(255, 150, 255, 255), width=4)
        d.line((w / 2, y0 + 90, w / 2, y1 - 40), fill=(255, 150, 255, 255), width=4)
        d.line((w / 2 - 50, y0 + 120, w / 2 + 50, y0 + 120), fill=(255, 150, 255, 255), width=4)
        f = SX.fnt(SX.F_BLACK, 44); d.text((w / 2, y1 - 22), '25', font=f, fill=(255, 220, 255, 255), anchor='mm')
    else:
        d.rounded_rectangle((x0, y0, x1, y1), 14, fill=(8, 2, 14, 255), outline=(255, 120, 255, 255), width=5)
        g = int(40 + 215 * min(d25, 1)); d.ellipse((w / 2 - 50, y0 + 80, w / 2 + 50, y0 + 200), fill=(g, 40, g, 255))
    return im

def _door26_img(w=256, h=300):
    im = Image.new('RGBA', (w, h), (30, 14, 40, 255)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((50, 40, w - 50, h - 20), 10, fill=(70, 20, 90, 255), outline=(255, 120, 255, 255), width=5)
    d.text((w / 2, h / 2 + 10), '26', font=SX.fnt(SX.F_BLACK, 60), fill=(255, 220, 255, 255), anchor='mm')
    return im

CAL = (-6.75, 4.0, -2.78)   # calendar centre on the left wall segment
def calendar(S, open_n=3, d25=0.0, glow=0.0):
    key = 'cal%d_%d' % (open_n, int(d25 * 6))
    img = timg(key, lambda: _cal_img(open_n, d25))
    tbox(S, CAL, (2.1, 2.3, .05), '#ffffff', img, None, ('+z',), .1, .35 + .6 * glow)
    box(S, (CAL[0], CAL[1], CAL[2] - .05), (2.2, 2.4, .05), '#2a1018', .2)

def door25_pos(): return (CAL[0], CAL[1] - 2.3 + 1.0 + .35 * 0, CAL[2] + .1)


# ---------------------------------------------------------------- horror envs + village backdrop
HORROR = dict(sky=('#03040a', '#161c3a'), sun=(-.55, .45, .65), sun_col='#ffb878', amb_col='#34407a', fog=0.0, fogc='#0a1030')
HSTREET = dict(sky=('#03040a', '#1a2246'), sun=(.55, .36, .6), sun_col='#9fb4ff', amb_col='#34407a', fog=0.0, fogc='#0a1030')
def horror_light(S, street=False):
    if street:
        S.L.sun_col = r3.hexc('#b4c6ff') * 1.2; S.L.fill = r3.hexc('#3a4a8a') * .42; S.L.bounce = r3.hexc('#1a2040') * .3
    else:
        S.L.sun_col = r3.hexc('#ffb070') * 1.1; S.L.fill = r3.hexc('#33407a') * .34; S.L.bounce = r3.hexc('#40201a') * .3

def _cottage(S, x, z, w, h, col, seed, t, lit=.5, chimney=True, smoke=True, yaw=0.0):
    d = w * .8
    building(S, (x, h / 2, z), (w / 2, h / 2, d / 2), col, seed=seed, t=t, p=lit, cell=(.8, .9), shade=.5, wk=.9, roof='#d8e0f4', blink=.0)
    pts = [(-w / 2 - .2, 0, -d / 2 - .2), (w / 2 + .2, 0, -d / 2 - .2), (-w / 2 - .2, 0, d / 2 + .2), (w / 2 + .2, 0, d / 2 + .2), (0, h * .55, -d / 2 - .1), (0, h * .55, d / 2 + .1)]
    S.rs.cvx(V(x, h, z), cvx.hull(pts), M('#3a2a2e', .1), np.eye(3, dtype=f32))
    S.rs.cvx(V(x, h + .06, z), cvx.hull([(a * .96, b * .98, c) for (a, b, c) in pts]), M('#dfe6fa', .15), np.eye(3, dtype=f32))
    if chimney:
        box(S, (x + w * .25, h + h * .5, z), (.18, .4, .18), '#2a2428', .1)
        if smoke:
            for k in range(5):
                u = ((t * .35 + k * .2) % 1.0)
                S.rs.ell(V(x + w * .25 + .25 * u, h + h * .9 + 1.6 * u, z), V(.2 + .3 * u, .2 + .3 * u, .2 + .3 * u), M('#8a90a8', .1, .25 * (1 - u)))

def _pine(S, x, z, s=1.0, snow=True):
    S.rs.cap(V(x, 0, z), V(x, .8 * s, z), .12 * s, M('#2a1c14', .1))
    for i, (r, y0, hh) in enumerate(((1.1, .6, 1.2), (.85, 1.4, 1.1), (.6, 2.2, 1.0), (.35, 2.9, .9))):
        pts = [(r * s * math.cos(a * math.pi / 3 + i), 0, r * s * math.sin(a * math.pi / 3 + i)) for a in range(6)] + [(0, hh * s, 0)]
        S.rs.cvx(V(x, y0 * s, z), cvx.hull(pts), M(['#143a2a', '#1a4630', '#12362a', '#18402e'][i], .1), np.eye(3, dtype=f32))
        if snow:
            pts2 = [(a * .62, b * .5 + .22 * s, c * .62) for (a, b, c) in pts[:-1]] + [(0, hh * s * .8, 0)]
            S.rs.cvx(V(x, y0 * s + .1, z), cvx.hull(pts2), M('#dfe6fa', .1), np.eye(3, dtype=f32))

def _bare_tree(S, x, z, s=1.0, seed=1):
    rng = random.Random(seed)
    S.rs.cap(V(x, 0, z), V(x, 2.2 * s, z), .13 * s, M('#1a1418', .1))
    for k in range(7):
        a = rng.uniform(0, 6.28); y0 = rng.uniform(1.2, 2.0) * s; L = rng.uniform(.9, 1.5) * s
        e = V(x + math.cos(a) * L, y0 + rng.uniform(.5, 1.1) * s, z + math.sin(a) * L)
        S.rs.cap(V(x, y0, z), e, .05 * s, M('#1a1418', .1))
        S.rs.cap(e, e + V(math.cos(a + .6) * .5, .4, math.sin(a + .6) * .5) * s, .03 * s, M('#1a1418', .1))

def village_outside(S, t=0.0, z0=-14.0):
    """small snowy village seen from a cottage window: moon, stars, hills, cottages with smoke, church, pines, bare trees. no_cast."""
    rng = random.Random(7)
    def _draw():
        S.rs.ell(V(-9, 30, -105), V(7, 7, .6), M('#f4f0e0', 0, 1.25))          # full moon
        S.rs.ell(V(-9, 30, -106), V(13, 13, .5), M('#8a9ad8', 0, .22))        # halo
        for k in range(110):
            S.rs.ell(V(rng.uniform(-90, 90), rng.uniform(9, 62), -108), V(.18, .18, .1) * rng.uniform(.6, 1.4), M('#ffffff', 0, rng.uniform(.5, 1.2) * (1 if math.sin(t * 2 + k) > -.8 else .3)))
        # snowy hills
        for i, (x, y, z, rx, ry) in enumerate(((-30, -4, -70, 40, 9), (35, -6, -80, 46, 11), (0, -8, -95, 70, 14), (-60, -5, -60, 26, 8))):
            S.rs.ell(V(x, y, z), V(rx, ry, 18), M('#3a4672' if i % 2 else '#323d68', .1))
        # distant village rows
        x = -34
        while x < 34:
            w = rng.uniform(2.6, 4.0); h = rng.uniform(1.8, 2.8); z = rng.uniform(-48, -34)
            _cottage(S, x + w / 2, z, w, h, rng.choice(('#2a2c4a', '#30284a', '#26304e')), rng.random() * 40, t, lit=.55, smoke=(rng.random() < .5))
            x += w + rng.uniform(1.5, 4.5)
        # church with steeple + cross
        cx, cz = 7.0, -52
        building(S, (cx, 3.0, cz), (3.0, 3.0, 4.0), '#2c2a4a', seed=3.0, t=t, p=.3, cell=(1.2, 1.4), shade=.5, wk=.8, roof='#dfe6fa', blink=.0)
        box(S, (cx - 2.2, 7.0, cz + 3.0), (.9, 4.0, .9), '#2c2a4a')
        S.rs.cvx(V(cx - 2.2, 11.0, cz + 3.0), cvx.hull([(-1.1, 0, -1.1), (1.1, 0, -1.1), (-1.1, 0, 1.1), (1.1, 0, 1.1), (0, 3.6, 0)]), M('#3a2a3a', .1), np.eye(3, dtype=f32))
        box(S, (cx - 2.2, 15.2, cz + 3.0), (.06, .5, .06), '#c8c8d8', .5); box(S, (cx - 2.2, 15.4, cz + 3.0), (.3, .06, .06), '#c8c8d8', .5)
        box(S, (cx - 2.2, 9.5, cz + 3.95), (.35, .6, .04), '#ffcf70', .2, 1.3)    # lit belfry window
        # nearer cottages + pines + bare trees
        for (x, z, w, h, col, sd) in ((-12, -22, 3.4, 2.4, '#2a2c50', 1.0), (-3.5, -26, 3.0, 2.2, '#30284c', 2.0), (6.5, -24, 3.6, 2.5, '#262e52', 3.0), (14, -28, 3.0, 2.2, '#2c2850', 4.0), (-20, -30, 3.2, 2.3, '#282c4c', 5.0)):
            _cottage(S, x, z, w, h, col, sd, t, lit=.7)
        for (x, z, s_) in ((-8, -20, 1.5), (1, -19, 1.2), (10, -21, 1.7), (-16, -24, 1.3), (17, -23, 1.4), (-25, -26, 1.6), (22, -30, 1.8)): _pine(S, x, z, s_)
        for (x, z, s_, sd) in ((-5.5, -17, 1.3, 1), (4, -16, 1.5, 2), (12, -18, 1.2, 3)): _bare_tree(S, x, z, s_, sd)
        # fence + lamp posts
        for i in range(24): box(S, (-14 + i * 1.25, .45, -13.5), (.05, .45, .05), '#3a2a22')
        box(S, (0, .7, -13.5), (15, .04, .03), '#3a2a22'); box(S, (0, .35, -13.5), (15, .04, .03), '#3a2a22')
        for lx in (-10, 3, 13):
            S.rs.cap(V(lx, 0, -15), V(lx, 3.2, -15), .06, M('#1a1a22', .4)); S.rs.ell(V(lx, 3.3, -15), V(.2, .26, .2), M('#ffc880', .1, 1.4 if math.sin(t * 7 + lx) > -.9 else .35))
        # crows on the fence (static silhouettes)
        for (x) in (-4.2, -3.7, 6.5):
            S.rs.ell(V(x, 1.05, -13.5), V(.16, .13, .22), M('#0a0a10', .1)); S.rs.ell(V(x, 1.22, -13.35), V(.08, .08, .08), M('#0a0a10', .1))
    nc(S, _draw)

# ---------------------------------------------------------------- tree / presents / lights
def xtree(S, p, s=1.0, t=0.0, blink=True):
    O = V(*p)
    box(S, O + V(0, .25 * s, 0), V(.2, .25, .2) * s, '#5a3a22', .1)
    for i, (r, y0, hh) in enumerate(((1.25, .35, 1.0), (1.0, 1.15, .95), (.75, 1.9, .9), (.5, 2.6, .8))):
        pts = [(r * s * math.cos(a * math.pi / 4 + i * .4), 0, r * s * math.sin(a * math.pi / 4 + i * .4)) for a in range(8)] + [(0, hh * s, 0)]
        S.rs.cvx(O + V(0, y0 * s, 0), cvx.hull(pts), M(['#1f6a3a', '#26783f', '#1c5e34', '#2a8044'][i], .1), np.eye(3, dtype=f32))
    box(S, O + V(0, 3.45 * s, 0), V(.14, .14, .14) * s, '#ffd23a', .6, 1.2, R=Ry(.8))
    rng = random.Random(4)
    for k in range(26):
        lev = rng.randint(0, 3); r = (1.05, .82, .58, .32)[lev] * s * rng.uniform(.9, 1.05); a = rng.uniform(0, 6.28)
        y = (.55, 1.35, 2.1, 2.75)[lev] * s + rng.uniform(0, .35)
        col = XC[k % len(XC)]
        on = (1.0 if not blink else (.35 + .65 * (math.sin(t * 4 + k * 1.7) > -.2))) * LIGHTS[0]
        S.rs.ell(O + V(math.cos(a) * r, y, math.sin(a) * r), V(.07, .07, .07) * s, M(col, .3, 1.5 * on))

def presents(S, p, n=5, seed=2):
    rng = random.Random(seed)
    for i in range(n):
        w = rng.uniform(.28, .5); h = rng.uniform(.25, .45); x = p[0] + rng.uniform(-.9, .9); z = p[2] + rng.uniform(-.6, .6)
        col = rng.choice(['#d84a4a', '#3a7ad8', '#e8c040', '#7a4ac8', '#3aa860'])
        R = Ry(rng.uniform(0, 1.5))
        box(S, (x, p[1] + h / 2, z), (w / 2, h / 2, w / 2), col, .2, R=R)
        box(S, (x, p[1] + h / 2, z), (w / 2 + .005, h / 2 + .005, .035), '#f4e8c0', .2, R=R)
        box(S, (x, p[1] + h / 2, z), (.035, h / 2 + .006, w / 2 + .005), '#f4e8c0', .2, R=R)

def fairy_lights(S, x0, x1, y, z, t, n=22, sag=.35, blink=True, seed=0):
    for i in range(n):
        u = i / (n - 1); x = x0 + (x1 - x0) * u; yy = y - sag * 4 * u * (1 - u)
        col = XC[(i + seed) % len(XC)]
        on = (1.0 if not blink else (.3 + .7 * (math.sin(t * 3.2 + i * 1.3) > -.3))) * LIGHTS[0]
        S.rs.ell(V(x, yy, z), V(.06, .06, .06), M(col, .3, 1.6 * on))
    S.rs.cap(V(x0, y, z), V(x1, y, z), .008, M('#102010'))

def sofa(S, p, yaw=0.0, col='#6a2a3a'):
    R = Ry(yaw); O = V(*p)
    S.rs.pbox(O + R @ V(0, .3, 0), V(1.1, .3, .5), M(col, .2), R)
    S.rs.pbox(O + R @ V(0, .85, -.42), V(1.1, .42, .1), M(_shade(col, .85), .2), R)
    for sx in (-1, 1): S.rs.pbox(O + R @ V(sx * 1.05, .55, 0), V(.12, .32, .5), M(_shade(col, .8), .2), R)
    for sx in (-.5, .5): S.rs.pbox(O + R @ V(sx, .65, .05), V(.46, .08, .42), M(_shade(col, 1.1), .2), R)

def stocking(S, p, col='#d84a4a'):
    box(S, p, (.12, .3, .03), col, .2); box(S, (p[0] + .05, p[1] - .28, p[2]), (.16, .08, .03), col, .2)
    box(S, (p[0], p[1] + .3, p[2]), (.14, .06, .035), '#f4f4f4', .2)

# ---------------------------------------------------------------- room (Otto's living room)
def xmas_room(S, t=0.0, open_n=3, d25=0.0, glow=0.0, blink=True, lamp=1.0, hand=None, cal=True):
    village_outside(S, t)
    wc = '#33231c'; wc2 = '#2a1c16'
    def shell():
        box(S, (0, .45, -3), (9, .45, .15), wc); box(S, (0, 9.25, -3), (9, 1.75, .15), wc)
        box(S, (-6.75, 5, -3), (2.25, 5, .15), '#2a1820'); box(S, (6.75, 5, -3), (2.25, 5, .15), wc)
        for bx in (-6, -2, 2, 6): box(S, (bx, 10.2, 1.5), (.18, .25, 4.7), '#1a100c')   # ceiling beams
        for pz_ in range(0, 10): box(S, (-6.75, .9 + pz_ * 1.0, -2.8), (2.25, .012, .02), '#1a100c')
        box(S, (0, 5.0, -2.9), (.1, .1, .1), '#33231c')
        box(S, (-9, 5, 2), (.15, 5, 5.2), wc2); box(S, (9, 5, 2), (.15, 5, 5.2), wc2)
        box(S, (0, 10.6, 2), (9.2, .15, 5.2), '#181210')
        box(S, (0, .12, -2.83), (9, .12, .03), '#0e1228', .3); box(S, (0, 10.35, -2.83), (9, .1, .05), '#0e1228', .3)
        mc = '#0b0e20'
        box(S, (0, .93, -2.72), (4.75, .06, .3), '#2a3054', .3)
        box(S, (0, 7.55, -2.9), (4.7, .12, .12), mc, .4)
        for x in (-4.55, 4.55): box(S, (x, 4.2, -2.9), (.12, 3.4, .12), mc, .4)
        for x in (-1.5, 1.5): box(S, (x, 4.2, -2.92), (.08, 3.3, .1), mc, .45)
        box(S, (0, 4.6, -2.92), (4.6, .07, .1), mc, .45)
    nc(S, shell)
    if cal: calendar(S, open_n, d25, glow)
    fairy_lights(S, -4.4, 4.4, 7.35, -2.7, t, blink=blink)
    fairy_lights(S, -8.6, -4.7, 6.9, -2.7, t, n=12, blink=blink, seed=3)
    xtree(S, (6.2, 0, -.9), 1.15, t, blink)
    presents(S, (5.2, 0, .6), 5)
    sofa(S, (0, 0, -1.6), 0.0)
    plant(S, (-4.2, 0, -2.2), 1.2, seed=2)
    # fireplace (stone) with flickering fire + stockings on the mantle
    box(S, (7.0, 1.2, -2.6), (1.5, 1.2, .35), '#4a3a38', .15); box(S, (7.0, 2.55, -2.6), (1.7, .12, .45), '#3a2a22', .2)
    box(S, (7.0, .85, -2.22), (.8, .7, .04), '#0a0606', .1)
    for j, (dx, hh) in enumerate(((-.3, .5), (0, .75), (.3, .45))):
        fl = .75 + .25 * math.sin(t * 9 + j * 2.1) * math.sin(t * 5.3 + j)
        S.rs.ell(V(7.0 + dx, .6 + hh * fl * .4, -2.15), V(.16, hh * fl * .5, .08), M('#ff8a2a', .1, 1.6))
        S.rs.ell(V(7.0 + dx, .52 + hh * fl * .2, -2.12), V(.09, hh * fl * .3, .05), M('#ffe070', .1, 1.8))
    for j, c0 in enumerate(('#d84a4a', '#3a8a4a', '#e8c040')): stocking(S, (6.3 + j * .7, 2.2, -2.3), c0)
    box(S, (4.1, 3.0, -2.78), (.5, .5, .04), '#2a1a14', .2)
    mug(S, (-2.2, .6, -2.2), '#f2f2f2'); box(S, (-2.2, .28, -2.2), (.5, .28, .3), '#3a2a22', .2)
    wall_clock2(S, (-2.4, 6.6, -2.85), 0, 11, 59 if t < 1e9 else 0)
    ceiling_lamp(S, (1.5, 10.5, .5), lamp, 2.2)

def room_floor(t=0.0):
    base = office_floor2(t)
    sn_a = r3.hexc('#323e6c'); sn_b = r3.hexc('#2a3560')
    def f(x, z):
        col = base(x, z)
        out = z < -3.05
        n = _hash(np.floor(x * 2.0), np.floor(z * 2.0), 3.0)
        sc_ = np.where((n > .5)[:, None], sn_a[None], sn_b[None]) * (.9 + .25 * _hash(np.floor(x * 9), np.floor(z * 9), 5.0))[:, None]
        sp = (_hash(np.floor(x * 11), np.floor(z * 11), 9.0) > .985)
        sc_ = np.where(sp[:, None], np.array([1.4, 1.5, 1.8], np.float32)[None], sc_)
        return np.where(out[:, None], sc_, col).astype(np.float32)
    return f

# ---------------------------------------------------------------- tinsel hand + scarf helpers
def tinsel_hand(S, base, tip, t, reach=1.0, wave=.18, fingers=True):
    """long thin tinsel arm from base towards tip (reach 0..1) with a palm + 4 fingers"""
    a = V(*base); b = V(*tip); n = 14
    pts = []
    for i in range(n + 1):
        u = i / n * reach
        p = a + (b - a) * u + V(0, math.sin(u * 7 + t * 5) * wave * u, math.cos(u * 6 + t * 4) * wave * u)
        pts.append(p)
    for i in range(n):
        col = '#d8dce8' if i % 2 == 0 else '#ffd23a'
        S.rs.cap(pts[i], pts[i + 1], .07, M(col, .6, .35))
    end = pts[-1]; d = r3.norm(b - a)
    if fingers and reach > .6:
        S.rs.ell(end, V(.16, .2, .07), M('#e8ecf8', .6, .4))
        side = np.cross(d, V(0, 1, 0)); side = side / (np.linalg.norm(side) + 1e-6)
        for k in range(4):
            off = side * (-.12 + k * .08)
            S.rs.cap(end + off, end + off + d * (.26 + .03 * math.sin(t * 6 + k)) + V(0, .06, 0), .025, M('#ffd23a', .6, .4))
    return end

def scarf_wrap(S, a, b, k, r=.12, turns=5):
    """red/white knit stripes wrapping a->b as k goes 0..1"""
    a = V(*a); b = V(*b); ax = r3.norm(b - a)
    u = np.cross(ax, V(0, 1, 0)); u = u / (np.linalg.norm(u) + 1e-6); w = np.cross(ax, u)
    n = 40; prev = None
    for i in range(int(n * k) + 1):
        s = i / n
        p = a + (b - a) * s + (u * math.cos(s * turns * 6.28) + w * math.sin(s * turns * 6.28)) * r
        if prev is not None: S.rs.cap(prev, p, .05, M('#d83a3a' if (i // 2) % 2 == 0 else '#f4f0e8', .1))
        prev = p

# ---------------------------------------------------------------- street (night, snow)
def _house(S, x, z, w, h, col, seed, t, lights=True, blink=True, door_col='#8a3a2a', lit=.75):
    d = 2.6
    building(S, (x, h / 2, z), (w / 2, h / 2, d / 2), col, seed=seed, t=t, p=lit, cell=(1.0, 1.15), shade=.5, wk=.8, roof='#e8eefc')
    # pitched snowy roof
    pts = [(-w / 2 - .25, 0, -d / 2 - .2), (w / 2 + .25, 0, -d / 2 - .2), (-w / 2 - .25, 0, d / 2 + .2), (w / 2 + .25, 0, d / 2 + .2), (0, 1.4, -d / 2 - .1), (0, 1.4, d / 2 + .1)]
    S.rs.cvx(V(x, h, z), cvx.hull(pts), M('#5a3a3a', .1), np.eye(3, dtype=f32))
    pts2 = [(px * .98, py * 1.0 + .05, pz) for (px, py, pz) in pts]
    S.rs.cvx(V(x, h + .07, z), cvx.hull([(a * .97, b * .97, c) for (a, b, c) in pts]), M('#e8eefc', .15), np.eye(3, dtype=f32))
    # door
    box(S, (x, .9, z + d / 2 + .02), (.42, .9, .03), door_col, .3)
    S.rs.ell(V(x + .3, .9, z + d / 2 + .06), V(.035, .035, .035), M('#ffd23a', .6, .8))
    # eave lights
    if lights:
        for i in range(10):
            xx = x - w / 2 + (i + .5) * w / 10
            col = XC[(i + int(seed)) % 6]
            on = 1.0 if not blink else (.3 + .7 * (math.sin(t * 3.4 + i * 1.4 + seed) > -.3))
            S.rs.ell(V(xx, h - .12, z + d / 2 + .08), V(.06, .06, .06), M(col, .3, 1.6 * on))

def xmas_street(S, t=0.0, blink=True, win_otto=1.0, otto_glow=0.0, d26=0.0, snow_default=True):
    village_outside(S, t)
    def row():
        _house(S, -9.5, -4.0, 5.0, 4.2, '#26325e', 3, t, blink=blink)       # Mrs. Pepper
        _house(S, -2.4, -4.0, 5.2, 4.6, '#2c2a58', 5, t, blink=blink, door_col='#2a5a8a')   # Otto
        _house(S, 5.2, -4.0, 5.0, 4.2, '#2a3a60', 9, t, blink=blink, door_col='#3a7a4a')    # Mister Bob
        _house(S, 12.0, -4.0, 4.6, 4.0, '#322a58', 14, t, blink=blink)
    row()
    # trees, snowmen, lamps, fence
    for (x, z, s) in ((-5.6, -1.6, .9), (1.2, -1.4, .7), (8.0, -1.5, .9), (-12.6, -1.3, .8)):
        xtree(S, (x, 0, z), s, t, blink)
    for x, z in ((-6.0, 1.3), (1.8, 1.3), (9.6, 1.3)): street_lamp2(S, x, z, 5.0, 1.0, 1.0)
    # snowman
    for (x, z) in (((3.2, 0.3),) if snow_default else ()):
        S.rs.ell(V(x, .45, z), V(.5, .45, .5), M('#eef2ff', .1)); S.rs.ell(V(x, 1.15, z), V(.38, .36, .38), M('#eef2ff', .1)); S.rs.ell(V(x, 1.7, z), V(.28, .27, .28), M('#eef2ff', .1))
        S.rs.cap(V(x, 1.7, z + .25), V(x, 1.68, z + .6), .04, M('#ff8a2a', .2))
    for x in (-8.0, -1.0, 6.0): box(S, (x, .35, -1.2), (1.4, .35, .06), '#6a4a3a', .2)
    # snow banks along the road
    for i in range(9): S.rs.ell(V(-14 + i * 3.6, .18, 1.9 + (i % 2) * .15), V(1.7, .3, .55), M('#dfe6fa', .1))
    # Otto's window glow
    # signs on the neighbours' doors are drawn by panels (2D)
    # door 26 on Mia's house wall (street gag)
    if d26 > 0:
        timg_ = timg('d26', _door26_img)
        tbox(S, (5.2, 2.0, -2.67), (.5, .6, .03), '#ffffff', timg_, None, ('+z',), .1, .5 * d26)

def town_ground(t=0.0):
    snow = r3.hexc('#3c4a78'); snow2 = r3.hexc('#34416c'); road = r3.hexc('#1c2038'); warm = r3.hexc('#ffb060'); lane = r3.hexc('#c8b060')
    def f(x, z):
        n = _hash(np.floor(x * 2.5), np.floor(z * 2.5), 3.0)
        col = np.where((n > .5)[:, None], snow[None], snow2[None]) * (.9 + .25 * _hash(np.floor(x * 7), np.floor(z * 7), 5.0))[:, None]
        sp = (_hash(np.floor(x * 11), np.floor(z * 11), 9.0) > .985)
        col = np.where(sp[:, None], np.array([1.4, 1.5, 1.8], np.float32)[None], col)
        rd = (z > 2.6) & (z < 7.5)
        rc = road[None] * (.9 + .2 * _hash(np.floor(x * 3), np.floor(z * 3), 2.0))[:, None]
        ln = (np.abs(z - 5.0) < .07) & (((x + 50) % 3.0) < 1.5)
        rc = np.where(ln[:, None], lane[None], rc)
        col = np.where(rd[:, None], rc, col)
        g = np.zeros_like(x)
        for lx in (-6.0, 1.8, 9.6): g += np.exp(-((x - lx) ** 2 / 3.0 + (z - 1.3) ** 2 / 3.0)) * 1.1
        g += np.exp(-((x + 2.4) ** 2 / 6 + (z + 1.0) ** 2 / 3)) * .7   # Otto's lit window
        return (col * (1 + g[:, None] * warm[None] * .8)).astype(np.float32)
    return f

# ---------------------------------------------------------------- snowmen (ep13)
SNW = '#eef2ff'
def snowman(S, x, z, yaw=0.0, hat=None, scarf=None, eyes=0.0, s=1.0, arms=0.0, step=0.0, build=1.0, melt=0.0, face=1.0):
    """low-poly snowman. yaw 0 faces +z. build 0..1 (balls then face), melt 0..1 (squash to puddle mound), arms 0..1 (raise wide)."""
    s = s * 1.6
    c = math.cos(yaw); sn_ = math.sin(yaw)
    def R(dx, dz): return (x + dx * c + dz * sn_, z - dx * sn_ + dz * c)
    bob = .035 * abs(math.sin(step * 5.5)) if step else 0.0
    k = 1.0 - .82 * melt
    ysq = lambda y: y * k
    sw = V(x, 0, z)
    b1 = cl(build * 3); b2 = cl(build * 3 - 1); b3 = cl(build * 3 - 2); fc = face if b3 > .95 else 0.0
    if b1 > 0: S.rs.ell(V(x, (.45 * b1 + bob) * s * k, z), V(.5 * s * (1 + .5 * melt), .45 * s * b1 * k, .5 * s * (1 + .5 * melt)), M(SNW, .1))
    if melt > .05:
        S.rs.ell(V(x, .02, z), V(.9 * s * melt + .3, .02, .9 * s * melt + .3), M('#27305a', .6))
    if b2 > 0: S.rs.ell(V(x, (1.15 * s) * k + bob, z), V(.38 * s * (1 + .4 * melt), .36 * s * b2 * k, .38 * s * (1 + .4 * melt)), M(SNW, .1))
    hy = 1.7 * s * k + bob
    if b3 > 0: S.rs.ell(V(x, hy, z), V(.28 * s * (1 + .3 * melt), .27 * s * b3 * k, .28 * s * (1 + .3 * melt)), M(SNW, .1))
    if fc > 0:
        for sx in ((-1, 1) if fc > .3 else ()):
            ex, ez = R(sx * .1 * s, .24 * s)
            col = M('#ff8a2a', .1, 2.2 * eyes) if eyes > .02 else M('#0c0c12', .1)
            S.rs.ell(V(ex, hy + .07 * s * k, ez), V(.05 * s, .05 * s * k, .04 * s), col)
        n0 = R(0, .26 * s); n1 = R(0, .62 * s * (1 - .4 * melt))
        if fc > .55: S.rs.cap(V(n0[0], hy - .02 * s * k, n0[1]), V(n1[0], hy - .06 * s * k, n1[1]), .045 * s, M('#ff7a1a', .2))
        for i in (range(5) if fc > .8 else ()):
            a = (i - 2) * .33; px, pz_ = R(math.sin(a) * .16 * s, .25 * s * math.cos(a) + .0)
            S.rs.ell(V(px, hy - (.12 - .05 * math.cos(a * 2)) * s * k, pz_), V(.022 * s, .022 * s * k, .02 * s), M('#12121a', .1))
    if b2 > .5:
        for j in range(3):
            bx, bz = R(0, (.36 - .02 * j) * s); S.rs.ell(V(bx, (1.2 - .28 * j) * s * k + bob, bz), V(.03 * s, .03 * s, .02 * s), M('#12121a', .1))
        for sx in (-1, 1):
            a0 = R(sx * .32 * s, 0); up = 1.0 + arms * .55; out_ = .95 + arms * .35
            a1 = R(sx * out_ * s, .0)
            S.rs.cap(V(a0[0], 1.2 * s * k + bob, a0[1]), V(a1[0], (1.2 + up * .3 - .05 + arms * .55) * s * k + bob, a1[1]), .028 * s, M('#3a2418', .1))
            f1 = R(sx * (out_ + .25) * s, .05); S.rs.cap(V(a1[0], (1.2 + up * .3 + arms * .55 - .05) * s * k + bob, a1[1]), V(f1[0], (1.2 + up * .3 + arms * .55 + .18) * s * k + bob, f1[1]), .02 * s, M('#3a2418', .1))
    if scarf and b2 > .9:
        S.rs.ell(V(x, hy - .27 * s * k, z), V(.34 * s, .075 * s, .34 * s), M(scarf, .15))
        tx, tz = R(.2 * s, .27 * s)
        S.rs.cap(V(tx, hy - .3 * s * k, tz), V(tx + .02, hy - .72 * s * k, tz + .02), .06 * s, M(scarf, .15))
    if hat and b3 > .9:
        hh = hy + .26 * s * k
        if hat == 'top':
            S.rs.cap(V(x, hh, z), V(x, hh + .03, z), .34 * s, M('#14141c', .2))
            S.rs.cap(V(x, hh + .03, z), V(x, hh + .5 * s, z), .21 * s, M('#14141c', .2))
            S.rs.cap(V(x, hh + .08 * s, z), V(x, hh + .17 * s, z), .22 * s, M('#a02020', .2))
        else:
            S.rs.ell(V(x, hh, z), V(.27 * s, .13 * s, .27 * s), M(hat, .2))

# 12 crowd snowmen: (home x, home z, hat, scarf, size)
SN_CROWD = [(-13.4, .5, None, None, 1.0), (-11.4, -1.0, None, '#d84a4a', 1.0), (-9.0, .8, None, '#d84a4a', 1.05), (-7.0, -.6, None, None, .95),
            (-4.8, .9, None, '#3a8a4a', 1.0), (.2, .7, None, None, 1.0), (1.8, -.5, None, '#e8c040', .95), (3.6, .6, 'top', None, 1.1),
            (6.2, -.8, 'top', None, 1.05), (8.6, .7, None, '#4a7ad8', 1.0), (11.0, -.6, None, None, .95), (12.8, .8, None, None, .55)]
def _target(i):
    a = -1.25 + 2.5 * i / 11.0
    return (-2.4 + 3.4 * math.sin(a), -2.2 + 2.0 * math.cos(a) - .4 * (i % 2))
def crowd_pos(i, prog, t):
    hx, hz = SN_CROWD[i][0], SN_CROWD[i][1]; tx, tz = _target(i)
    p = cl(prog * 1.0 - .02 * (i % 4)); p = p * p * (3 - 2 * p)
    return hx + (tx - hx) * p, hz + (tz - hz) * p, (math.sin(t * 5.5 + i) if 0 < p < 1 else 0)
def snow_crowd(S, t, prog, eyes=0.0, gone=0.0, face=None):
    for i, (hx, hz, hat, sc, s) in enumerate(SN_CROWD):
        x, z, st = crowd_pos(i, prog, t)
        if gone > 0:
            S.rs.ell(V(x, .02, z), V(.55 * s, .02, .55 * s), M('#27305a', .7))
            if sc: S.rs.ell(V(x + .3, .08, z + .15), V(.55, .06, .4), M(sc, .15))
            if hat == 'top': S.rs.cap(V(x - .1, .03, z + .2), V(x - .1, .6, z + .2), .32, M('#14141c', .2))
            continue
        yaw = face if face is not None else math.atan2(-2.4 - x, -2.7 - z)
        snowman(S, x, z, yaw, hat, sc, eyes, s, 0.0, st if prog > 0 else 0.0)
def snow_street(S, t=0.0, prog=0.0, eyes=0.0, gone=0.0, mine=None, face=None, **kw):
    """xmas_street without its stock snowman, plus the 12 crowd snowmen (+ Otto's own, mine=dict(x,z,yaw,arms,build,melt,step))."""
    if kw.pop("plain", False):
        xmas_street(S, t, **kw); return
    xmas_street(S, t, snow_default=False, **kw)
    snow_crowd(S, t, prog, eyes, gone, face)
    if mine: snowman(S, mine.get('x', -.8), mine.get('z', -.4), mine.get('yaw', 0.0), 'top' if False else '#2f7a4e', '#d8782a', mine.get('eyes', 0.0), 1.05, mine.get('arms', 0.0), mine.get('step', 0.0), mine.get('build', 1.0), mine.get('melt', 0.0), mine.get('face', 1.0))
def win_snow(S, t, prog, eyes=0.0, mine=None):
    """snowmen seen through the room window (outside z<-3): far (prog 0) -> against the glass (prog 1)"""
    for i, (hx, hz, hat, sc, s) in enumerate(SN_CROWD):
        x = -5.2 + 10.4 * ((i * 5) % 12) / 11.0 * .9 + .3; z0 = -9.0 - (i % 3) * 1.5; z1 = -4.3 - (i % 3) * .5
        p = cl(prog - .02 * (i % 4)); p = p * p * (3 - 2 * p); z = z0 + (z1 - z0) * p
        snowman(S, x, z, 0.0, hat, sc, eyes, s * 1.15, 0.0, math.sin(t * 5.5 + i) if 0 < p < 1 else 0)
    if mine: snowman(S, -.6, mine.get('z', -6.0), mine.get('yaw', math.pi), '#2f7a4e', '#d8782a', mine.get('eyes', 0), 1.2, mine.get('arms', 0))

# ---------------------------------------------------------------- ep14 : the present
LIGHTS = [1.0]
def bigbox(S, p, vib=0.0, rib=0.0, lid=0.0, glow=0.0, t=0.0, s=1.0, col='#c4302b'):
    px, py, pz = p; px += .03 * vib * math.sin(t * 43); pz += .02 * vib * math.cos(t * 37)
    gold = '#e8c040'
    box(S, V(px, py + .55 * s, pz), V(.7, .55, .7) * s, col, .25)
    w = .085 * s * (1 - .95 * rib)
    if w > .004:
        box(S, V(px, py + .55 * s, pz), V(.72 * s, .56 * s, w), gold, .3)
        box(S, V(px, py + .55 * s, pz), V(w, .56 * s, .72 * s), gold, .3)
    bx = px + rib * 1.3 * s; bz = pz + rib * .7 * s; by = py + (1.28 - rib * 1.12) * s + lid * 0
    if lid < .05 or rib > .02:
        if lid < .05 or rib > .02:
            for sg in (-1, 1):
                S.rs.ell(V(bx + sg * .26 * s * (1 - .3 * rib), by + .05 * s * (1 - rib), bz), V(.3, .16 * (1 - .6 * rib), .09) * s, M(gold, .3), r3.Rz(sg * (.5 - rib * .5)))
            S.rs.ell(V(bx, by, bz), V(.1, .1, .1) * s, M(gold, .3))
    lh = py + (1.12 + lid * 1.0) * s
    lidc = V(px - .7 * s * (1 - math.cos(lid * .6)) * 0 + lid * .5 * s, lh, pz)
    box(S, lidc, V(.74, .09, .74) * s, '#a82822', .25, R=r3.Rz(-lid * .45))
    if lid > .02 or glow > .02:
        box(S, V(px, py + 1.08 * s, pz), V(.62, .014, .62) * s, '#bff0ff', .1, 3.0 * max(glow, lid), None)
        S.rs.ell(V(px + .1, py + .03, pz + 1.6 * s), V(2.0, .012, 1.3) * s, M('#6fb8e8', .1, 1.1 * max(glow, lid)))
def snowglobe(S, p, s=1.0, t=0.0, glow=1.0):
    px, py, pz = p
    box(S, V(px, py + .14 * s, pz), V(.66, .14, .66) * s, '#5a3820', .3)
    box(S, V(px, py + .3 * s, pz), V(.7, .03, .7) * s, '#e8c040', .3)
    S.rs.ell(V(px, py + .38 * s, pz), V(.55 * s, .04 * s, .55 * s), M('#ffffff', .1, .25))
    box(S, V(px - .14 * s, py + .55 * s, pz), V(.17, .15, .14) * s, '#c8873a', .2)
    box(S, V(px - .14 * s, py + .52 * s, pz + .141 * s), V(.04, .05, .004) * s, '#ffe9a0', .1, 2.0 * glow)
    pts = [(sx * .2 * s, 0, sz * .17 * s) for sx in (-1, 1) for sz in (-1, 1)] + [(0, .16 * s, 0)]
    S.rs.cvx(V(px - .14 * s, py + .7 * s, pz), cvx.hull(pts), M('#d8dde8', .2), np.eye(3, dtype=f32))
    pts = [(.09 * s * math.cos(a * math.pi / 4), 0, .09 * s * math.sin(a * math.pi / 4)) for a in range(8)] + [(0, .3 * s, 0)]
    S.rs.cvx(V(px + .26 * s, py + .4 * s, pz - .12 * s), cvx.hull(pts), M('#1f6a3a', .1), np.eye(3, dtype=f32))
    box(S, V(px + .12 * s, py + .46 * s, pz + .18 * s), V(.028, .05, .025) * s, '#8a4a2a', .2)
    S.rs.ell(V(px + .12 * s, py + .54 * s, pz + .18 * s), V(.036, .036, .034) * s, M('#e8b890', .2))
    S.rs.ell(V(px + .12 * s, py + .575 * s, pz + .18 * s), V(.04, .028, .038) * s, M('#2f7a4e', .2))
    for i in range(34):
        h1 = (math.sin(i * 12.9898) * 43758.5453) % 1; h2 = (math.sin(i * 78.233) * 12345.678) % 1; h3 = (math.sin(i * 39.346) * 9876.54) % 1
        y = ((h2 - t * .12) % 1) * .7 * s
        S.rs.ell(V(px + (h1 - .5) * .9 * s, py + .4 * s + y, pz + (h3 - .5) * .9 * s), V(.014, .014, .014) * s, M('#ffffff', .1, .9))
def chair(S, p, yaw=0.0, col='#6b4426'):
    x, y, z = p; R = Ry(yaw)
    def at(dx, dy, dz): return V(x, y, z) + R @ V(dx, dy, dz)
    box(S, at(0, 1.05, 0), V(.55, .06, .55), col, .15, R=R)
    box(S, at(0, 1.75, -.5), V(.55, .65, .06), col, .15, R=R)
    for sx in (-1, 1):
        for sz in (-1, 1): box(S, at(sx * .48, .5, sz * .48), V(.06, .5, .06), col, .15, R=R)
