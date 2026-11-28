"""In This Town — Christmas sets in the low-poly night-city style (reuses sets_c2 primitives)."""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e12')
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
        on = 1.0 if not blink else (.35 + .65 * (math.sin(t * 4 + k * 1.7) > -.2))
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
        on = 1.0 if not blink else (.3 + .7 * (math.sin(t * 3.2 + i * 1.3) > -.3))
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
def xmas_room(S, t=0.0, open_n=3, d25=0.0, glow=0.0, blink=True, lamp=1.0, hand=None):
    city_outside(S, t)
    wc = '#1e2448'; wc2 = '#161c3c'
    def shell():
        box(S, (0, .45, -3), (9, .45, .15), wc); box(S, (0, 9.25, -3), (9, 1.75, .15), wc)
        box(S, (-6.75, 5, -3), (2.25, 5, .15), '#2a1a30'); box(S, (6.75, 5, -3), (2.25, 5, .15), wc)
        box(S, (-9, 5, 2), (.15, 5, 5.2), wc2); box(S, (9, 5, 2), (.15, 5, 5.2), wc2)
        box(S, (0, 10.6, 2), (9.2, .15, 5.2), '#121832')
        box(S, (0, .12, -2.83), (9, .12, .03), '#0e1228', .3); box(S, (0, 10.35, -2.83), (9, .1, .05), '#0e1228', .3)
        mc = '#0b0e20'
        box(S, (0, .93, -2.72), (4.75, .06, .3), '#2a3054', .3)
        box(S, (0, 7.55, -2.9), (4.7, .12, .12), mc, .4)
        for x in (-4.55, 4.55): box(S, (x, 4.2, -2.9), (.12, 3.4, .12), mc, .4)
        for x in (-1.5, 1.5): box(S, (x, 4.2, -2.92), (.08, 3.3, .1), mc, .45)
        box(S, (0, 4.6, -2.92), (4.6, .07, .1), mc, .45)
    nc(S, shell)
    calendar(S, open_n, d25, glow)
    fairy_lights(S, -4.4, 4.4, 7.35, -2.7, t, blink=blink)
    fairy_lights(S, -8.6, -4.7, 6.9, -2.7, t, n=12, blink=blink, seed=3)
    xtree(S, (6.2, 0, -.9), 1.15, t, blink)
    presents(S, (5.2, 0, .6), 5)
    sofa(S, (0, 0, -1.6), 0.0)
    plant(S, (-4.2, 0, -2.2), 1.2, seed=2)
    stocking(S, (3.4, 3.3, -2.76)); stocking(S, (3.9, 3.3, -2.76), '#3a8a4a'); stocking(S, (4.4, 3.3, -2.76), '#e8c040')
    box(S, (3.9, 3.0, -2.78), (1.2, .06, .08), '#4a2a1a', .2)
    mug(S, (-2.2, .6, -2.2), '#f2f2f2'); box(S, (-2.2, .28, -2.2), (.5, .28, .3), '#3a2a22', .2)
    wall_clock2(S, (-2.4, 6.6, -2.85), 0, 11, 59 if t < 1e9 else 0)
    ceiling_lamp(S, (1.5, 10.5, .5), lamp, 2.2)

def room_floor(t=0.0): return office_floor2(t)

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

def xmas_street(S, t=0.0, blink=True, win_otto=1.0, otto_glow=0.0, d26=0.0):
    city_outside(S, t, z0=-26.0, wide=1.2)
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
    for (x, z) in ((3.2, 0.3),):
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
