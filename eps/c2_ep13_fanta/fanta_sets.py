"""fanta_sets.py — ep13 Fanta (v5). Conventions as sets_v4 (y up, floor 0, people ~3.2 tall facing +z, camera on +z).
  lab40(S,t)        1940 Essen test kitchen: brick, window wall onto the Ruhr (brick factories, chimneys, smoke), bench
                    (top y 1.25, z -2.3, x .4..3.2) with milk cans of whey + apple-scrap tub + beet sugar, big mixing vat x -1.9 z -2.6.
  plant40(S,t,mode) bottling hall: conveyor (top 1.26, z -2.1). mode 'coke' (dark bottles), 'stop' (empty, still belt, sad),
                    'fanta' (pale yellow bottles), 'naples' (orange bottles, sunny Italy view).
  office40(S,t)     Max's office: desk (top 1.25 z -2.2) with telegram 'NO SYRUP', map, empty syrup barrel.
  kitchen43(S,t)    1943 family kitchen: window onto a snowy town, stove (top 1.4 at x -2.0 z -2.5) with soup pot, table (top 1.15, z -1.2).
  shop_now(S,t)     modern shop wall of 100+ colourful Fanta flavours.
Props: fbottle(S,p,s,col), milkcan, apple_tub, beet_sack, vat, barrel, telegram, soup_pot, orange_crate.
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e13')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
import sets_v3 as V3
import sets_v4 as V4
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, fnt, F_BLACK
from sets_v3 import _cyl, pendant, crate
import choc_sets as CH
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
WHEY = '#e8e4c8'; FAN40 = '#e8c860'; FORANGE = '#ff8a14'

def _lbl(txt, bg, fg, w=320, h=200, fs=80, key=None):
    def mk():
        im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
        z = fs; f = fnt(F_BLACK, z)
        while f.getlength(txt) > w - 16: z -= 4; f = fnt(F_BLACK, z)
        d.text((w // 2, h // 2), txt, font=f, fill=fg, anchor='mm'); return im
    return timg(key or ('l_' + txt + str(bg)), mk)
# ====================================================================== props
def fbottle(S, p, s=1.0, col=FAN40, label='FANTA', R=None, fill=1.0):
    R = R if R is not None else np.eye(3, dtype=np.float32)
    O = V(*p)
    def at(x, y, z): return O + R @ V(x * s, y * s, z * s)
    S.rs.cvx(at(0, 0, 0), _cyl(.075 * s, .38 * s, 10, .07 * s), M('#d8ecf0', .9), R)            # glass
    if fill > 0: S.rs.cvx(at(0, .01, 0), _cyl(.078 * s, .36 * s * fill, 10, .074 * s), M(col, .5, .15), R)
    S.rs.cvx(at(0, .38, 0), _cyl(.06 * s, .1 * s, 10, .03 * s), M('#d8ecf0', .9), R)
    S.rs.cap(at(0, .38, 0), at(0, .5, 0), .028 * s, M('#d8ecf0', .9))
    S.rs.cvx(at(0, .5, 0), _cyl(.034 * s, .03 * s, 10), M('#c8ccd4', .8), R)
    if label:
        lb = _lbl(label, (250, 250, 244) if col != FORANGE else (20, 60, 160), (30, 90, 200) if col != FORANGE else (255, 255, 255))
        S.rs.box(at(0, .19, .079), V(.062, .05, .004) * s, SX.mat('#ffffff', .2, 0.0, SX.tx_img, dict(img=lb, faces=('+z',)), R), R)
def milkcan(S, p, s=1.0, open_=True):
    S.rs.cvx(V(p[0], p[1], p[2]), _cyl(.2 * s, .64 * s, 12, .19 * s), M('#c8ccd4', .8))
    S.rs.cvx(V(p[0], p[1] + .64 * s, p[2]), _cyl(.12 * s, .16 * s, 12, .2 * s), M('#c8ccd4', .8))
    if open_: S.rs.cvx(V(p[0], p[1] + .8 * s, p[2]), _cyl(.11 * s, .01, 12), M(WHEY, .3))
    for sx in (-1, 1): S.rs.cap(V(p[0] + sx * .2 * s, p[1] + .55 * s, p[2]), V(p[0] + sx * .26 * s, p[1] + .6 * s, p[2]), .02 * s, M('#8a8e98', .6))
def apple_tub(S, p, s=1.0, seed=3):
    S.rs.cvx(V(p[0], p[1], p[2]), _cyl(.4 * s, .4 * s, 12, .34 * s), M('#7a5434', .2))
    rng = random.Random(seed)
    for j in range(16):
        a = rng.uniform(0, 2 * PI); r = rng.uniform(0, .3) * s
        S.rs.ell(V(p[0] + math.cos(a) * r, p[1] + .4 * s + rng.uniform(0, .06), p[2] + math.sin(a) * r), V(.07, .05, .07) * s, M(('#c8a050', '#a8783a', '#d8b860', '#8a3a2a')[j % 4], .2))
def beet_sack(S, p, s=1.0, yaw=0.0):
    S.rs.ell(V(p[0], p[1] + .5 * s, p[2]), V(.42, .52, .36) * s, M('#c8b890', .05), Ry(yaw))
    tbox(S, (p[0], p[1] + .5 * s, p[2] + .36 * s), (.26 * s, .14 * s, .01), '#ffffff', _lbl('ZUCKER', (200, 184, 144), (90, 50, 30), 300, 160, 70), R=Ry(yaw), em=.05)
def vat(S, p, t=0.0, fill=1.0, col=FAN40):
    S.rs.cvx(V(p[0], p[1], p[2]), _cyl(.75, 1.4, 14, .7), M('#b8bcc4', .8))
    S.rs.cvx(V(p[0], p[1] + 1.4, p[2]), _cyl(.68, .015, 14), M(col, .4, .1))
    for k in range(3):
        a = t * 1.5 + k * 2.1
        S.rs.ell(V(p[0] + math.cos(a) * .4, p[1] + 1.43, p[2] + math.sin(a) * .4), V(.06, .02, .06), M('#fff4c8', .3))
def barrel(S, p, s=1.0, label='SYRUP', empty=True):
    S.rs.cvx(V(p[0], p[1] + .5 * s, p[2]), CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 13)[:-1] for (r, y) in ((.36, -.5), (.42, 0), (.36, .5))]), M('#8a5a34', .2))
    for y in (.15, .85): S.rs.cvx(V(p[0], p[1] + y * s, p[2]), _cyl(.4 * s, .05 * s, 12), M('#3a3a40', .6))
    tbox(S, (p[0], p[1] + .5 * s, p[2] + .42 * s), (.24 * s, .1 * s, .01), '#ffffff', _lbl(label, (240, 230, 210), (150, 20, 30), 300, 120, 64), em=.05)
    if empty: S.rs.cvx(V(p[0], p[1] + 1.0 * s, p[2]), _cyl(.3 * s, .01, 12), M('#141210', .2))
def telegram(S, p, yaw=0.0):
    tbox(S, (p[0], p[1] + .005, p[2]), (.28, .19, .004), '#ffffff', timg('telegram', lambda: _tele()), R=Ry(yaw) @ Rx(-PI / 2), faces=('+z',), em=.1)
def _tele():
    im = Image.new('RGB', (560, 380), (238, 226, 190)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 560, 70), fill=(150, 40, 30)); d.text((280, 35), 'TELEGRAM', font=fnt(F_BLACK, 46), fill=(255, 240, 220), anchor='mm')
    d.text((280, 170), 'NO SYRUP', font=fnt(F_BLACK, 92), fill=(40, 30, 20), anchor='mm'); d.text((280, 280), 'FROM USA', font=fnt(F_BLACK, 60), fill=(150, 40, 30), anchor='mm')
    return im
def soup_pot(S, p, s=1.0, t=0.0):
    S.rs.cvx(V(p[0], p[1], p[2]), _cyl(.32 * s, .44 * s, 14, .3 * s), M('#3a3e48', .6))
    S.rs.cvx(V(p[0], p[1] + .44 * s, p[2]), _cyl(.27 * s, .012, 14), M('#a0603a', .3, .1))
    for sx in (-1, 1): S.rs.cap(V(p[0] + sx * .32 * s, p[1] + .38 * s, p[2]), V(p[0] + sx * .42 * s, p[1] + .38 * s, p[2]), .03 * s, M('#2a2a30', .5))
    for k in range(3):
        yy = (t * .5 + k * .33) % 1
        S.rs.ell(V(p[0] + .1 * math.sin(k * 2 + t), p[1] + .5 * s + yy * .35, p[2]), V(.025 + .02 * yy, .02, .025 + .02 * yy), M('#e8e8ec', .05, .1 * (1 - yy)))
def orange_crate(S, p, s=1.0, seed=2):
    box(S, (p[0], p[1] + .2 * s, p[2]), (.45 * s, .2 * s, .32 * s), '#b8864a', .2)
    rng = random.Random(seed)
    for j in range(12): S.rs.ell(V(p[0] - .33 * s + (j % 4) * .22 * s, p[1] + .44 * s + rng.uniform(0, .04), p[2] - .2 * s + (j // 4) * .2 * s), V(.1, .1, .1) * s, M(FORANGE, .4))

# ====================================================================== outside views
def _ruhr(S, z0, t=0.0, snow=False):
    def f():
        rng = random.Random(21)
        for k in range(12):
            x = -18 + k * 3.3; h = rng.uniform(3, 6); z = z0 - 4 - rng.uniform(0, 3)
            box(S, (x, h / 2, z), (1.5, h / 2, 1.2), ('#7a3e2e', '#8a4a36', '#6a3a2e', '#9a5a40')[k % 4], .05)
            box(S, (x, h + .4, z), (1.6, .4, 1.3), '#e8eef4' if snow else '#3a3a44', .1)
            for j in range(2): box(S, (x - .6 + j * 1.2, h * .6, z + 1.22), (.25, .35, .02), '#ffd890', .1, em=.5)
        for k, x in enumerate((-9, -2, 6, 12)):
            S.rs.cvx(V(x, 6, z0 - 9), _cyl(.5, 12, 8, .4), M('#6a3a2a', .05))
            for j in range(4):
                yy = 12.5 + j * 1.3 + (t * .5 % 1.3)
                S.rs.ell(V(x + .3 * j, yy, z0 - 9), V(.8 + .2 * j, .6, .6), M('#8a8a90' if not snow else '#c8ccd4', .05))
        box(S, (0, .02, z0 - 3), (30, .02, 3), '#e8eef4' if snow else '#5a5a50', .05)
    nc(S, f)
def _naples(S, z0, t=0.0):
    def f():
        rng = random.Random(5)
        for k in range(10):
            x = -16 + k * 3.4; h = rng.uniform(3.5, 6); z = z0 - 4 - rng.uniform(0, 2)
            box(S, (x, h / 2, z), (1.5, h / 2, 1.2), ('#e8b070', '#d8805a', '#f0d08a', '#e89a6a')[k % 4], .05)
            for j in range(3): box(S, (x - .8 + j * .8, h * .65, z + 1.22), (.2, .32, .02), '#3a6a5a', .2)
        S.rs.cvx(V(10, 0, z0 - 30), CL.cvx.hull([(math.cos(a) * r * 14, y * 10, math.sin(a) * r * 8) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((1, 0), (.25, 1.0))]), M('#7a7a8a', .05))   # Vesuvius
        for k in range(6):
            x = -14 + k * 5.5
            S.rs.cap(V(x, 0, z0 - 2.5), V(x, 1.6, z0 - 2.5), .14, M('#5a3a22', .2))
            S.rs.ell(V(x, 2.3, z0 - 2.5), V(1.0, .9, 1.0), M('#3e7a38', .1))
            for j in range(6): S.rs.ell(V(x + math.cos(j) * .8, 2.1 + .4 * math.sin(j * 2), z0 - 2.5 + math.sin(j) * .8), V(.12, .12, .12), M(FORANGE, .4))
        box(S, (0, .02, z0 - 2), (30, .02, 2), '#c8b890', .05)
    nc(S, f)

# ====================================================================== 1940 Essen test kitchen
def lab40(S, t=0.0, vat_fill=1.0):
    V4.window_wall(S, -4.4, [(-4.4, 4.6, 1.5, 2.0), (4.4, 4.6, 1.5, 2.0)], col='#5e3a30', frame='#d8d0c0', curtains='#3a4a3a', motes_t=t)
    V4.side_walls(S, '#4e342c'); V4.ceiling(S, 8.8, '#3a2c26')
    _ruhr(S, -6.0, t)
    def deco():
        for k in range(12):
            for j in range(3): box(S, (-1.2 + j * 1.2 + (k % 2) * .6, .3 + k * .62, -4.18), (.56, .27, .02), ('#6e3a2a', '#7a422e', '#663628')[(k + j) % 3], .05)
        tbox(S, (0, 7.2, -4.15), (2.0, .34, .03), '#ffffff', timg('lab40sgn', lambda: _sign_img('ESSEN  ·  1940', (1000, 170), (30, 22, 18), (230, 200, 120), fs=96)), em=.35)
        SX.wall_clock2(S, (5.8, 7.0, -4.18), 0, 11, 40)
        V4.dress_shelf(S, (-6.2, 0, -4.0), 1.4, 7, 3, '#4a2e1e')
        for k in range(4): box(S, (6.2, 2.4 + k * .9, -4.05), (1.2, .04, .25), '#4a2e1e', .3)
        for k in range(4):
            for j in range(4): fbottle(S, (5.4 + j * .5, 2.45 + k * .9, -4.05), 1.0, FAN40 if k % 2 else WHEY, None)
    nc(S, deco)
    box(S, (1.8, 1.22, -2.3), (1.4, .04, .5), '#8a6040', .2)
    for sx in (-1, 1): box(S, (1.8 + sx * 1.3, .6, -2.3), (.06, .6, .45), '#5a3a22', .2)
    milkcan(S, (.75, 1.26, -2.4), .9); apple_tub(S, (2.85, 1.26, -2.45), .7)
    for j in range(3): fbottle(S, (1.05 + j * .2, 1.26, -2.15), 1.0, FAN40, 'FANTA' if j == 1 else None, fill=.3 * j)
    vat(S, (-1.9, 0, -2.6), t, vat_fill)
    beet_sack(S, (-5.6, 0, -2.4), 1.0, .3); beet_sack(S, (-6.4, 0, -1.4), .9, -.4)
    milkcan(S, (5.6, 0, -2.6), 1.2, False); milkcan(S, (6.2, 0, -1.8), 1.2, False)
    crate(S, (6.6, 0, -3.6), 6, .1)
    V4.floor_clutter(S, -7.2, -5.0, -.6, 1.6, 4, 23); V4.floor_clutter(S, 5.2, 7.2, -.6, 1.6, 4, 24)
    pendant(S, (-1.6, 8.8, -1.2), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a'); pendant(S, (2.0, 8.8, -1.4), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a')
def lab_ground(): return V4.rug_ground(('#5e4a3e', '#564438'), ('#3a2a22', '#7a6040'), rx=(-3.0, 3.0), rz=(-1.2, 2.4), tile=True)

# ====================================================================== bottling hall
def plant40(S, t=0.0, mode='coke'):
    nap = mode == 'naples'
    V4.window_wall(S, -4.8, [(-5.0, 5.0, 1.6, 2.4), (5.0, 5.0, 1.6, 2.4)], col='#e8d8b8' if nap else '#8a8478', frame='#6a6e78', motes_t=t)
    V4.side_walls(S, '#d8c8a8' if nap else '#7a7468'); V4.ceiling(S, 9.4, '#6a6a70')
    if nap: _naples(S, -6.4, t)
    else: _ruhr(S, -6.4, t)
    sign = {'coke': 'COCA-COLA GmbH', 'stop': 'COCA-COLA GmbH', 'fanta': 'FANTA', 'naples': 'FANTA · NAPOLI 1955'}[mode]
    def deco():
        tbox(S, (0, 7.6, -4.55), (2.6, .5, .04), '#ffffff', timg('psgn_' + mode, lambda: _sign_img(sign, (1100, 200), (200, 30, 36) if mode in ('coke', 'stop') else (20, 70, 170), (255, 250, 240), fs=110)), em=.5 if mode != 'stop' else .1)
        for x in range(-6, 7, 3): S.rs.box(V(x, 9.3, -.8), V(1.2, .05, .25), M('#fff8e0', .1, 1.3 if mode != 'stop' else .25))
        for x in (-2.4, 2.6):
            box(S, (x, 2.4, -3.7), (.6, .9, .5), '#b8bcc4', .8)
            S.rs.cvx(V(x, 3.3, -3.7), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((.55, 0), (.12, .7))]), M('#b8bcc4', .8))
            box(S, (x, 2.9, -3.18), (.25, .15, .01), '#ff3a3a' if mode == 'stop' else '#3aff8a', .1, em=1.0 + .5 * math.sin(t * 6 + x))
    nc(S, deco)
    box(S, (0, 1.2, -2.1), (3.8, .06, .5), '#2e323c', .5)
    for k in range(16): box(S, (-3.7 + k * .5, 1.27, -2.1), (.02, .005, .48), '#4a4e58', .3)
    for sx in (-1, 1): box(S, (sx * 3.5, .6, -2.1), (.15, .6, .45), '#8a8e9a', .6)
    if mode != 'stop':
        col = {'coke': '#3a1e12', 'fanta': FAN40, 'naples': FORANGE}[mode]
        for j in range(12):
            x = -3.6 + ((j * .62 + t * .8) % 7.2)
            if mode == 'coke': fbottle(S, (x, 1.27, -2.1), 1.3, col, None)
            else: fbottle(S, (x, 1.27, -2.1), 1.3, col, 'FANTA')
    else:
        barrel(S, (-6.2, 0, -2.6), 1.3, 'SYRUP', True); barrel(S, (6.0, 0, -2.4), 1.3, 'SYRUP', True)
    if nap:
        for j, x in enumerate((-6.2, 6.2)): orange_crate(S, (x, 0, -2.8), 1.4, j); orange_crate(S, (x + .2, .58, -2.8), 1.4, j + 3)
    else:
        for j, x in enumerate((-6.4, 6.2)):
            if mode != 'stop': crate(S, (x, 0, -3.4), 6, .1 * j)
    V4.floor_clutter(S, -7.4, -5.2, -.4, 1.8, 4, 31); V4.floor_clutter(S, 5.2, 7.4, -.4, 1.8, 4, 32)
    pendant(S, (-1.8, 9.4, -1.4), 1.0, 1.0, '#fff0d0', 3.8, '#3a3e48'); pendant(S, (1.8, 9.4, -1.4), 1.0, 1.0, '#fff0d0', 3.8, '#3a3e48')
def plant_ground(mode='coke'):
    if mode == 'naples': return V4.rug_ground(('#c8b8a0', '#c0b098'), ('#2a5aa8', '#ff8a14'), rx=(-3.2, 3.2), rz=(-1.2, 2.6), tile=True)
    return V4.rug_ground(('#8a8a88', '#828280'), ('#3a3e48', '#6a3a32'), rx=(-3.2, 3.2), rz=(-1.2, 2.6), tile=True)

# ====================================================================== office 1940
def office40(S, t=0.0):
    V4.window_wall(S, -4.4, [(-4.4, 4.6, 1.6, 2.2), (4.4, 4.6, 1.6, 2.2)], col='#3e3a36', frame='#d8d0c0', curtains='#4a2a22', motes_t=t)
    V4.side_walls(S, '#363230'); V4.ceiling(S, 8.8, '#2a2622')
    _ruhr(S, -6.0, t)
    def deco():
        tbox(S, (0, 6.8, -4.12), (1.7, .34, .03), '#ffffff', timg('of40sgn', lambda: _sign_img('MAX KEITH · DIREKTOR', (1000, 180), (30, 24, 20), (230, 200, 120), fs=80)), em=.3)
        SX.wall_clock2(S, (-2.2, 5.6, -4.18), 0, 9, 10)
        tbox(S, (2.2, 4.6, -4.15), (1.0, .7, .02), '#ffffff', timg('map40', lambda: _sign_img('EUROPE', (600, 420), (200, 190, 150), (90, 70, 40), fs=80)), em=.05)
        V4.dress_shelf(S, (-6.2, 0, -4.0), 1.4, 5, 3, '#4a2e1e')
    nc(S, deco)
    box(S, (0, .62, -2.2), (1.6, .62, .55), '#3a2a22', .3)
    box(S, (0, 1.25, -2.2), (1.7, .04, .62), '#5a3a2a', .4)
    V3.rotary_phone(S, (-1.1, 1.29, -2.2), .3, '#18181e')
    telegram(S, (.1, 1.29, -2.0), .1)
    fbottle(S, (1.1, 1.29, -2.4), 1.2, '#3a1e12', None)
    barrel(S, (4.6, 0, -2.6), 1.3, 'SYRUP', True)
    pendant(S, (0, 8.8, -1.4), 1.0, 1.0, '#ffe0b0', 3.4, '#2a2a30')
    SX.plant(S, (-4.8, 0, -3.2), 1.5, seed=7)
    V4.floor_clutter(S, -7.2, -5.2, -.6, 1.4, 4, 43)
def office_ground(): return V4.rug_ground(('#4a3e38', '#443832'), ('#3a2422', '#7a6040'), rx=(-3.0, 3.0), rz=(-1.2, 2.4))

# ====================================================================== 1943 family kitchen
def kitchen43(S, t=0.0):
    V4.window_wall(S, -4.4, [(-3.6, 4.4, 1.4, 1.8)], col='#5a6a5a', frame='#f0e8d8', curtains='#a83a2a', motes_t=t)
    V4.side_walls(S, '#4e5c50'); V4.ceiling(S, 8.6, '#3a443c')
    _ruhr(S, -6.0, t, snow=True)
    def deco():
        for k in range(3): box(S, (3.4, 3.0 + k * .9, -4.05), (1.4, .04, .28), '#6a4a2a', .3)
        for k in range(3):
            for j in range(5): S.rs.cvx(V(2.3 + j * .55, 3.18 + k * .9, -4.05), _cyl(.14, .32, 8, .12), M(('#e8e0c8', '#c86a3a', '#6a8a5a')[(k + j) % 3], .3))
        SX.wall_clock2(S, (0, 6.8, -4.18), 0, 7, 0)
    nc(S, deco)
    # stove left (top y 1.4) with the soup pot
    box(S, (-2.0, .7, -2.5), (.75, .7, .5), '#2a2a2e', .5)
    box(S, (-2.0, .55, -1.99), (.35, .2, .01), '#ff7a20', .1, em=1.4 + .4 * math.sin(t * 9))
    add_light(S, (-2.0, .8, -1.4), '#ff8a30', .4, 2.4)
    soup_pot(S, (-2.0, 1.4, -2.45), 1.0, t)
    # table (top 1.15) z -1.2..
    box(S, (1.6, 1.12, -1.6), (1.3, .04, .7), '#9a6a40', .3)
    for sx in (-1, 1):
        for sz in (-1, 1): box(S, (1.6 + sx * 1.15, .56, -1.6 + sz * .55), (.06, .56, .06), '#6a4a2a', .3)
    for j in range(2): S.rs.cvx(V(1.1 + j * 1.0, 1.2, -1.5), _cyl(.22, .06, 12, .16), M('#e8e4dc', .3))
    fbottle(S, (2.4, 1.16, -1.8), 1.3, FAN40, 'FANTA')
    CH.candle(S, (1.6, 1.16, -1.9), 1.2, t)
    SX.plant(S, (6.4, 0, -.8), 1.3, seed=5)
    V4.floor_clutter(S, 4.8, 7.2, -.4, 1.8, 3, 51)
    pendant(S, (0, 8.6, -1.2), 1.0, 1.0, '#ffd8a0', 3.4, '#5a3a2a')
def kitchen_ground(): return V4.rug_ground(('#7a5a3e', '#725438'), ('#8a2a22', '#d8c090'), rx=(-3.0, 3.0), rz=(-1.2, 2.6), tile=True)

# ====================================================================== today: 100+ flavours
def _flav_img(w=1400, h=760, rows=5, seed=4):
    rng = random.Random(seed)
    im = Image.new('RGB', (w, h), (30, 26, 40)); d = ImageDraw.Draw(im)
    pal = [(255, 138, 20), (255, 210, 40), (200, 40, 160), (60, 200, 90), (230, 40, 60), (120, 60, 220), (40, 170, 230), (255, 120, 170), (160, 220, 40)]
    rh = h / rows
    for r in range(rows):
        y0 = int(r * rh + 12); y1 = int((r + 1) * rh - 22); x = 10
        while x < w - 50:
            bw = rng.randint(38, 52); c = rng.choice(pal)
            d.rounded_rectangle((x, y0 + 14, x + bw, y1), 8, fill=c); d.rectangle((x + bw // 2 - 6, y0, x + bw // 2 + 6, y0 + 16), fill=c)
            d.rectangle((x + 4, (y0 + y1) // 2 - 8, x + bw - 4, (y0 + y1) // 2 + 8), fill=(20, 60, 160))
            x += bw + 7
        d.rectangle((0, y1 + 4, w, y1 + 18), fill=(150, 150, 160))
    return im
def shop_now(S, t=0.0):
    V4.window_wall(S, -4.4, [(5.0, 4.0, 1.6, 2.2)], col='#2e2a3a', frame='#e8e2d4', curtains=None, motes_t=t)
    V4.side_walls(S, '#2e2a36'); V4.ceiling(S, 8.6, '#22202a')
    V4.outside_suburb(S, -6.0, t)
    def deco():
        tbox(S, (-1.8, 4.0, -4.15), (3.6, 2.6, .03), '#ffffff', timg('flavwall', _flav_img), em=.18)
        tbox(S, (-1.8, 7.4, -4.15), (1.8, .4, .03), '#ffffff', timg('fansign', lambda: _sign_img('100+ FLAVORS', (1000, 220), (20, 40, 120), (255, 140, 30), fs=130)), em=1.2)
        tbox(S, (-7.82, 4.0, -1.0), (.03, 2.4, 2.2), '#ffffff', timg('flavwall2', lambda: _flav_img(seed=9)), R=Ry(PI / 2), faces=('+z',), em=.12)
    nc(S, deco)
    add_light(S, (-1.8, 7.0, -3.2), '#ff9a40', 1.0, 4.0)
    box(S, (2.2, .64, -2.3), (1.6, .64, .45), '#1a3a8a', .25)
    box(S, (2.2, 1.3, -2.3), (1.7, .04, .5), '#d8d4cc', .3)
    pal = (FORANGE, '#ffd228', '#c828a0', '#3cc85a', '#e8283c', '#7a3cdc')
    for j in range(6): fbottle(S, (1.0 + j * .45, 1.34, -2.1), 1.2, pal[j], 'FANTA')
    V4.string_lights(S, (-7.6, 7.6, -4.1), (7.6, 7.6, -4.1), 22, .5, t)
    pendant(S, (2.2, 8.6, -1.8), 1.0, 1.0, '#ffe0b0', 3.4, '#1a3a8a')
    SX.plant(S, (-6.6, 0, -.4), 1.6, seed=9)
    V4.floor_clutter(S, 5.6, 7.2, -.8, 1.6, 4, 61)
def shop_ground(): return V4.rug_ground(('#e0dcd4', '#d8d4cc'), ('#1a3a8a', '#ff8a14'), rx=(-3.0, 3.0), rz=(-1.2, 2.6), tile=True)
