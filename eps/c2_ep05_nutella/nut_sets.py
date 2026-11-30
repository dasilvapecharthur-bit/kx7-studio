"""nut_sets.py — Origin Story ep5 (How was Nutella created?) sets + props, same low-poly style.
y up, floor y=0, seen from +z.
  bakery(S, t, oven=1, loaf=0, jars=0, paste=0)   ground bakery_g()  env WARM_INT. Back wall z=-4.4 (shelves, EMPTY cocoa shelf),
        steel table z=-1.9 top y=1.45 (x[-3,3]), brick oven x=3.6 z=-3 with fire, hanging sign. Free zone x[-3,3] z[-1,2.5]
  orchard(S, t)    ground orchard_g()  env DUSK. Rows of hazelnut trees with nuts on the ground, hills z<-8, farmhouse
  piazza(S, t, cars=0)  ground street_g()  env DUSK. Post-war Italian street: shuttered shops, 1946 sign, lamps.
  factory(S, t, run=1)  ground factory_g()  env HALL. Conveyor with jars (white-lid, brown cream, red label), tall windows.
  kitchen_home(S, t)  ground home_g()  env WARM_INT. Breakfast table, toast, jar, window.
Props: hazelnut(S,p,s), nut_pile(S,p,r,n), loaf(S,p,s,foil), slice_(S,p), jar(S,p,s,lid,label), spoon_dip, grinder(S,p,t), sack(S,p), cocoa_tin(S,p)
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e05')
from c2lib import *
import c2lib as CL
import r3
import sets_c2 as SX
import coke_sets as CK
import mcd_sets as MD
from sets_c2 import box, tbox, timg, nc, mat, _hash, tx_stripes, tx_check
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
DUSK = CK.DUSK; HALL = CK.HALL
NUT = '#a8683a'; CREAM = '#5a3018'; BRICK = '#9a4a32'

def scene5(cam, env, roll=0.0, shake=0.0, lt=0.0):
    return CK.scene3(cam, env, roll=roll, shake=shake, lt=lt)

def hazelnut(S, p, s=1.0, yaw=0.0):
    O = V(*p); R = Ry(yaw)
    S.rs.ell(O + V(0, .07 * s, 0), V(.07, .075, .07) * s, M(NUT, .45), R)
    S.rs.ell(O + V(0, .13 * s, 0), V(.045, .02, .045) * s, M('#6a3c1e', .4), R)
def nut_pile(S, p, r=.5, n=40, seed=1):
    rng = random.Random(seed)
    for j in range(n):
        a = rng.uniform(0, 2 * PI); d = r * math.sqrt(rng.random())
        hazelnut(S, (p[0] + math.cos(a) * d, p[1] + max(0, .18 - d * .28) * rng.uniform(.4, 1.0), p[2] + math.sin(a) * d), 1.0, a)
def sack(S, p, s=1.0, yaw=0.0, nuts=True):
    O = V(*p); R = Ry(yaw)
    S.rs.cvx(O, CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for (y, r) in ((0, .34), (.35, .4), (.75, .3))]), M('#c8a870', .15), R)
    box(S, O + R @ V(0, .45 * s, .38 * s), V(.12, .1, .005) * s, '#8a3a2a', .1, R=R)
    if nuts: nut_pile(S, (p[0], p[1] + .75 * s, p[2]), .24 * s, 10, 3)
def cocoa_tin(S, p, s=1.0, empty=False):
    O = V(*p)
    S.rs.cvx(O, CL.cvx.hull([(math.cos(a) * .13 * s, y * s, math.sin(a) * .13 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (0, .3)]), M('#6a2a18', .35))
    S.rs.cvx(O + V(0, .3 * s, 0), CL.cvx.hull([(math.cos(a) * .14 * s, y * s, math.sin(a) * .14 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (0, .04)]), M('#d8c070', .6))
    box(S, O + V(0, .15 * s, .13 * s), V(.07, .08, .005) * s, '#f4e8c8', .1)
def loaf(S, p, s=1.0, yaw=0.0, foil=True, cut=0):
    O = V(*p); R = Ry(yaw)
    box(S, O + R @ V(0, .1 * s, 0), V(.42, .1, .16) * s, '#5a3018', .25, R=R)
    if foil: box(S, O + R @ V(.0, .1 * s, 0), V(.2, .108, .165) * s, '#c8ccd4', .8, R=R)
    for j in range(cut):
        box(S, O + R @ V(.5 * s + j * .1, .02 * s + .0, .0), V(.04, .08, .15) * s, '#6a3c20', .25, R=R @ Ry(.1 * j))
def slice_(S, p, s=1.0, yaw=0.0, spread=True):
    O = V(*p); R = Ry(yaw)
    box(S, O + R @ V(0, .03 * s, 0), V(.17, .025, .15) * s, '#e8c078', .2, R=R)
    if spread: box(S, O + R @ V(0, .058 * s, 0), V(.15, .012, .13) * s, '#5a3018', .35, R=R)
def jar(S, p, s=1.0, lid='#f4f4f0', label=True, fill=1.0):
    O = V(*p)
    S.rs.cvx(O, CL.cvx.hull([(math.cos(a) * .15 * s, y * s, math.sin(a) * .15 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (0, .38)]), M('#e8f0f0', .85, .05))
    S.rs.cvx(O + V(0, .02 * s, 0), CL.cvx.hull([(math.cos(a) * .13 * s, y * s, math.sin(a) * .13 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (0, .34 * fill)]), M(CREAM, .5))
    S.rs.cvx(O + V(0, .38 * s, 0), CL.cvx.hull([(math.cos(a) * .155 * s, y * s, math.sin(a) * .155 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (0, .07)]), M(lid, .35))
    if label: box(S, O + V(0, .2 * s, .146 * s), V(.1, .09, .004) * s, '#d8282a', .2, em=.15)
def grinder(S, p, t=0.0, s=1.0):
    O = V(*p)
    box(S, O + V(0, .35 * s, 0), V(.32, .35, .3) * s, '#8a8e9a', .75)
    S.rs.cvx(O + V(0, .7 * s, 0), CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((.1, 0), (.3, .35))]), M('#c8ccd4', .8))
    S.rs.cap(O + V(.3 * s, .35 * s, 0), O + V((.3 + .12 * math.cos(t * 6)) * s, (.35 + .12 * math.sin(t * 6)) * s, 0), .025 * s, M('#2a2a30'))
    box(S, O + V(0, .02 * s, .3 * s), V(.22, .03, .1) * s, '#5a3018', .3)
    if True:
        for j in range(5):
            ph = (t * .9 + j * .2) % 1
            S.rs.ell(O + V(0, .78 * s + ph * .3 * s, 0), V(.04, .03, .04) * s, M(NUT, .4, 0))

# ---------------------------------------------------------------- the bakery (Alba, 1946)
def bakery(S, t=0.0, oven=1.0, loaf_n=0, jars=0, empty_cocoa=True, paste=0.0):
    def shell():
        S.rs.box(V(0, 5, -4.6), V(8.5, 5, .2), mat('#7a3a2a', .1, 0, SX.tx_brick, dict(mortar='#2a1a14')))
        for x in (-7.5, 7.5): box(S, (x, 5, 0), (.15, 5, 6), '#7a3e2a', .1)
        box(S, (0, 9.6, 0), (8.5, .1, 6), '#3a2418')
        for x in range(-6, 7, 2): box(S, (x, 9.3, -.5), (.15, .2, 5.5), '#4a2c1c', .2)
        for k in range(3):
            y = 2.6 + k * 1.2
            box(S, (-3.8, y, -4.2), (3.3, .05, .3), CK.WOOD2, .3)
        # shelf 1: flour sacks, shelf 2: sugar, shelf 3: EMPTY cocoa shelf with a sad lone tin
        for j in range(6): MD_box = box(S, (-6.2 + j * .55, 2.85, -4.15), (.2, .2, .14), '#f4f0e4', .15)
        for j in range(6): box(S, (-6.2 + j * .55, 4.05, -4.15), (.2, .2, .14), '#e8e0c0', .15)
        cocoa_tin(S, (-4.8, 4.9, -4.1), 1.3)
        tbox(S, (-3.8, 5.55, -4.3), (1.6, .26, .04), '#ffffff', timg('cocoa_lbl', lambda: SX._sign_img('COCOA', (700, 120), '#5a2a18', '#e8c070', fs=70, border='#c8963a')), em=.3)
        # window with dusk sky
        box(S, (3.6, 5.2, -4.45), (1.5, 1.5, .04), '#e8905a', .1, em=.7)
        for d in (-1, 0, 1): box(S, (3.6 + d * .75, 5.2, -4.4), (.05, 1.5, .05), '#2a1a12')
        # bakery sign
        tbox(S, (0, 7.4, -4.45), (2.6, .42, .06), '#ffffff', timg('ferrero_sign', lambda: SX._sign_img('PASTICCERIA  ·  ALBA', (1000, 130), '#2a1a12', '#e8c070', fs=76, border='#c8963a')), em=.45)
        # brick oven with fire
        box(S, (3.4, 1.5, -3.2), (1.1, 1.5, .9), '#8a4a32', .2)
        box(S, (3.4, 1.0, -2.28), (.6, .5, .05), '#1a1210', .1, em=.2 + .8 * oven + .25 * oven * math.sin(t * 9))
        box(S, (3.4, 3.35, -3.2), (.9, .4, .8), '#7a3e2a', .2)
        S.rs.cap(V(3.4, 3.7, -3.2), V(3.4, 9.4, -3.2), .3, M('#5a2e20', .3))
        for d in range(-2, 3): SX.lowtree(S, 0, 0, 0, 0) if False else None
        SX.plant(S, (-6.5, 0, -3.5), 1.0, 2)
        SX.wall_clock2(S, (6.2, 6.8, -4.4), 0, 6, 10, .8)
    nc(S, shell)
    def table():
        box(S, (0, .7, -1.95), (3.9, .7, .5), '#c8ccd4', .7)
        box(S, (0, 1.42, -1.95), (4.0, .05, .55), '#e4e6ec', .9)
    nc(S, table)
    for j in range(loaf_n): loaf(S, (-2.8 + j * .7, 1.47, -2.0), .8, .1 * j, True, 1 if j == 0 else 0)
    for j in range(jars): jar(S, (-3.0 + j * .5, 1.47, -1.8), 1.1)
    if paste > 0:
        box(S, (-.6, 1.5, -1.9), (.7 * paste, .05, .3 * paste), '#7a4a2a', .3)
    grinder(S, (1.4, 1.46, -2.0), t, 1.0)
    sack(S, (2.0, 0, -1.0), 1.2, .5)
    sack(S, (-2.6, 0, -1.0), 1.0, -.4)
    for j in range(5): hazelnut(S, (.2 + j * .12, 1.47, -1.5 + .05 * math.sin(j)), 1.3)
def bakery_g():
    a = r3.hexc('#5a3820'); b = r3.hexc('#3a2418')
    def f(x, z):
        k = ((np.floor(x / .6) + np.floor(z / .6)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32) * (.75 + .5 * np.exp(-((x - 3.4) ** 2 + (z + 1) ** 2) / 12))[:, None]
    return f

# ---------------------------------------------------------------- hazelnut orchard
def orchard(S, t=0.0, harvest=0):
    def shell():
        for j in range(9):
            SX.building(S, (-34 + j * 9, 4 + (j * 37 % 3), -34), (3.5, 4 + (j * 37 % 3), 2), '#4a5a4a', seed=j, t=t) if False else None
        # hills
        for j, (x, h, w) in enumerate(((-18, 5, 14), (-4, 7, 16), (12, 6, 15), (26, 8, 14))):
            S.rs.cvx(V(x, 0, -30), CL.cvx.hull([(math.cos(a) * r * w, y * h, math.sin(a) * r * w * .6) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((1, 0), (.55, .8), (.1, 1.0))]), M('#4a7a4a' if j % 2 else '#3e6a46', .1))
        # farmhouse
        box(S, (-7, 1.4, -12), (2.0, 1.4, 1.6), '#e8d8b0', .2)
        box(S, (-7, 3.2, -12), (2.3, .5, 1.9), '#9a3e2a', .2, R=Rz(.0))
        box(S, (-7, 2.2, -10.35), (.5, .6, .04), '#ffc878', .1, em=.8)
        for r_ in range(3):
            for c_ in range(-3, 4):
                x = c_ * 3.2 + (r_ % 2) * 1.3; z = -4.5 - r_ * 3.4
                box(S, (x, 1.2, z), (.18, 1.2, .18), '#5a3a22', .2)
                S.rs.ell(V(x, 3.1, z), V(1.2, 1.1, 1.2), M('#4a8a3e' if (c_ + r_) % 2 else '#3e7a38', .12))
                S.rs.ell(V(x + .5, 3.5, z + .4), V(.7, .6, .7), M('#5a9a48', .12))
                for k in range(5):
                    a = k * 1.3 + c_
                    S.rs.ell(V(x + math.cos(a) * .85, 2.6 + .5 * math.sin(k * 2.1), z + math.sin(a) * .85), V(.1, .1, .1), M(NUT, .4))
    nc(S, shell)
    rng = random.Random(2)
    for j in range(40): hazelnut(S, (rng.uniform(-5, 5), 0, rng.uniform(-1, 3.5)), 1.1, j)
    for j in range(3): sack(S, (-3.8 + j * 1.0, 0, -1.8), 1.1, .3 * j)
def orchard_g():
    gr = r3.hexc('#4a7a40'); dr = r3.hexc('#7a6a3a')
    def f(x, z):
        k = _hash(np.floor(x * 1.5), np.floor(z * 1.5), 5.0)
        col = gr[None] * (.8 + .35 * k)[:, None]
        path = (np.abs(x - 0.0) < 1.4) & (z > -2)
        col = np.where(path[:, None], dr[None] * (.85 + .2 * k)[:, None], col)
        return (col * (.85 + .4 * np.exp(-(x ** 2 + z ** 2) / 40))[:, None]).astype(np.float32)
    return f

# ---------------------------------------------------------------- post-war street: shuttered shops, bare shelf
def piazza(S, t=0.0, cars=0, lit=1.0, year='1946'):
    def shell():
        for j, x in enumerate((-9, -3, 3, 9)):
            col = ('#c8a070', '#b88a60', '#d8b080', '#a87a50')[j]
            box(S, (x, 3.4, -4.4), (2.8, 3.4, 1.0), col, .15)
            box(S, (x, 1.6, -3.35), (2.0, 1.4, .06), '#5a4a3a', .3)          # shutter
            for d in range(-4, 5): box(S, (x + d * .22, 1.6, -3.3), (.02, 1.4, .02), '#3a2a1e', .2)
            for wx in (-1.0, 1.0): box(S, (x + wx, 4.8, -3.4), (.4, .6, .04), '#ffc878', .1, em=.5 * lit)
        tbox(S, (-3, 3.3, -3.3), (1.6, .3, .05), '#ffffff', timg('p_sign_a', lambda: SX._sign_img('COCOA  —  NONE', (700, 110), '#2a1a12', '#e8c070', fs=60, border='#c8963a')), em=.4)
        tbox(S, (3, 3.3, -3.3), (1.6, .3, .05), '#ffffff', timg('p_sign_b', lambda: SX._sign_img('PANE · BREAD', (700, 110), '#2a1a12', '#e8c070', fs=60, border='#c8963a')), em=.4)
        SX.street_lamp2(S, -5.5, 2.0, 5.0, lit, 1.0); SX.street_lamp2(S, 5.5, 2.0, 5.0, lit, -1.0)
        for j in range(6): SX.building(S, (-24 + j * 9, 6, -16), (2.4, 6 + (j * 37 % 4), 1.4), '#6a5a5a', seed=j, t=t, em=.5)
    nc(S, shell)
    for j in range(cars): SX.car2005(S, (-5 + j * 6, 0, 4.6), 0, ('#6a8a7a', '#8a6a5a', '#7a7a8a')[j % 3], .6, 1.0)
def factory(S, t=0.0, run=1.0):
    def shell():
        S.rs.box(V(0, 5, -5.0), V(9, 5, .2), mat('#ffffff', .2, 0, tx_check, dict(a='#f2f0ea', b='#e4e0d8', w=.4, ax=(0, 1))))
        for x in (-8, 8): box(S, (x, 5, 0), (.15, 5, 6), '#e8e4da', .1)
        box(S, (0, 9.6, 0), (9, .1, 6), '#d8d4ca')
        for x in (-4, 0, 4): S.rs.box(V(x, 9.4, -.5), V(1.4, .06, .3), M('#fff8e0', .1, 1.2))
        for x in (-5.5, 5.5):
            box(S, (x, 5.4, -4.88), (1.4, 2.0, .04), '#e8905a', .1, em=.7)
            for d in (-1, 0, 1): box(S, (x + d * .7, 5.4, -4.82), (.05, 2.0, .05), '#8a8e9a', .6)
        tbox(S, (0, 7.6, -4.88), (3.0, .5, .06), '#ffffff', timg('fact_sign', lambda: SX._sign_img('FERRERO  ·  ALBA  ·  1964', (1100, 130), '#d8282a', '#fff0c8', fs=80, border='#f6c21a')), em=.5)
        box(S, (0, 4.2, -4.86), (7, .08, .05), '#d8282a', .3)
    nc(S, shell)
    # conveyor along x
    box(S, (0, 1.2, -2.0), (7.5, .06, .55), '#3a3e48', .5)
    for sx in (-1, 1): box(S, (sx * 3.6, .6, -2.0), (.2, .6, .5), '#8a8e9a', .6)
    for j in range(11):
        x = -3.4 + ((j * .65 + t * .9 * run) % 7.15)
        jar(S, (x - .0, 1.27, -2.0), 1.1, lid='#f4f4f0' if (j % 2) else '#f4f4f0', fill=min(1.0, max(0.0, (x + 3.4) / 5.0)))
    for x in (-2.2, 2.4):
        box(S, (x, 1.9, -3.0), (.5, .9, .5), '#c8ccd4', .8)
        S.rs.cvx(V(x, 2.8, -3.0), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((.45, 0), (.1, .5))]), M('#c8ccd4', .8))
        S.rs.cap(V(x, 1.4, -2.9), V(x, 1.28, -2.3), .05, M('#5a3018', .4, 0))
def factory_g():
    a = r3.hexc('#d8dce4'); b = r3.hexc('#a8aeb8')
    def f(x, z):
        k = ((np.floor(x / .8) + np.floor(z / .8)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32) * (.8 + .2 * np.exp(-(x ** 2 + (z + 1) ** 2) / 20))[:, None]
    return f
def home(S, t=0.0, toast=1):
    def shell():
        S.rs.box(V(0, 5, -4.6), V(8, 5, .2), mat('#ffffff', .2, 0, tx_stripes, dict(cols=['#f4e8d0', '#e8d6b4'], w=.5)))
        for x in (-7.4, 7.4): box(S, (x, 5, 0), (.15, 5, 6), '#e8dcc0', .1)
        box(S, (0, 9.6, 0), (8, .1, 6), '#d8ccb0')
        box(S, (-2.2, 5.4, -4.45), (1.5, 1.7, .04), '#9ad0ff', .1, em=.9)
        for d in (-1, 0, 1): box(S, (-2.2 + d * .75, 5.4, -4.4), (.06, 1.7, .05), '#f4f0e4')
        box(S, (-2.2, 5.4, -4.4), (1.5, .06, .05), '#f4f0e4')
        SX.framed(S, (2.6, 6.0, -4.5), SX.pil2f(SX._sign_img('HOME', (400, 300), '#c8643a', '#f4f0e4', fs=90)), .7, .55)
        SX.plant(S, (5.6, 0, -3.6), 1.1, 3)
    nc(S, shell)
    box(S, (0, 1.2, -1.8), (2.2, .07, 1.0), '#c8884a', .3)
    for sx in (-1, 1):
        for sz in (-1, 1): box(S, (sx * 2.0, .6, -1.8 + sz * .8), (.09, .6, .09), '#8a5a2a', .3)
    jar(S, (-.5, 1.27, -1.9), 1.4)
    slice_(S, (.6, 1.27, -1.8), 1.3, .2); slice_(S, (1.2, 1.27, -2.0), 1.3, -.3)
    box(S, (-1.4, 1.3, -1.7), (.18, .08, .18), '#f4f4f0', .5)
def home_g():
    a = r3.hexc('#c89a62'); b = r3.hexc('#b88a54')
    def f(x, z):
        row = np.floor(x / .5)
        return (np.where((row % 2 == 0)[:, None], a[None], b[None]) * (.85 + .25 * _hash(row, np.floor(z / 2), 2.0))[:, None]).astype(np.float32)
    return f
