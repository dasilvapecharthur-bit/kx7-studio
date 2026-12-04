"""ferrero_sets.py — Origin Story ep12 (Ferrero). v4 sets, conventions as sets_v4
(y up, floor y=0, people ~3.2 tall facing +z, camera on +z). Free zone x[-3,3] z[-1.2,2.5].
  alba46(S,t)          1946 Alba pastry lab: brick, window wall onto the Langhe hills (vineyards, red roofs, church tower),
                       bench (top y 1.25, z -2.3, x .4..3.2) with hazelnut pile + pastries, copper pot on stove (x -1.9 z -2.5).
  plant(S,t,prod)      Ferrero factory hall: window wall onto the hills, conveyor (top y 1.26, z -2.1, x -3.6..3.6)
                       carrying prod = 'nutella'|'kinder'|'tictac'|'egg'|'rocher'|'mix', red FERRERO sign, machines, pendants.
  kidroom(S,t)         1970s kids' room: window onto the suburb, bed, toy shelf, fairy lights, rug, desk lamp.
  grotto(S,t)          night exterior, a rock grotto in Lourdes: cliff with a cave arch + niche statue, candle racks, railing, river.
  office12(S,t,era)    Ferrero head office: window onto the hills, desk (top y 1.25, z -2.2), product shelf, sign.
Props: hazelnut, nut_pile, njar (spread jar), kbar (kinder bar), tictac, kegg (foil egg / open halves), capsule, toy, rocher, candle_rack.
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e12')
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
GOLD = '#e8b830'; NUTC = '#9a5a30'; FRED = '#c8202a'

# ====================================================================== props
def hazelnut(S, p, s=1.0, seed=0):
    S.rs.ell(V(p[0], p[1] + .05 * s, p[2]), V(.06 * s, .055 * s, .06 * s), M(NUTC, .45))
    S.rs.ell(V(p[0], p[1] + .085 * s, p[2]), V(.035 * s, .02 * s, .035 * s), M('#c8a070', .2))
def nut_pile(S, p, r=.3, n=18, seed=2):
    rng = random.Random(seed)
    for j in range(n):
        a = rng.uniform(0, 2 * PI); d = r * math.sqrt(rng.random())
        hazelnut(S, (p[0] + math.cos(a) * d, p[1] + (r - d) * .35, p[2] + math.sin(a) * d), 1.0)
def _lbl(txt, bg, fg, w=320, h=180, fs=70):
    def mk():
        im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
        z = fs; f = fnt(F_BLACK, z)
        while f.getlength(txt) > w - 20: z -= 4; f = fnt(F_BLACK, z)
        d.text((w // 2, h // 2), txt, font=f, fill=fg, anchor='mm'); return im
    return mk
def njar(S, p, s=1.0):
    S.rs.cvx(V(p[0], p[1] + .16 * s, p[2]), _cyl(.12 * s, .32 * s, 12, .11 * s), M('#5a3018', .5))
    S.rs.cvx(V(p[0], p[1] + .36 * s, p[2]), _cyl(.12 * s, .07 * s, 12), M('#f4f4f0', .4))
    tbox(S, (p[0], p[1] + .18 * s, p[2] + .115 * s), (.1 * s, .07 * s, .005), '#ffffff', timg('njl', _lbl('NUTELLA', (250, 250, 246), (200, 30, 30))), em=.08)
def kbar(S, p, s=1.0, R=None):
    R = R if R is not None else Ry(0)
    S.rs.pbox(V(p[0], p[1] + .025 * s, p[2]), V(.22 * s, .025 * s, .08 * s), M('#f4f4f0', .3), R)
    S.rs.pbox(V(p[0], p[1] + .051 * s, p[2]) + R @ V(-.08 * s, 0, 0), V(.08 * s, .002, .06 * s), M('#e8641a', .3), R)
    tbox(S, (p[0], p[1] + .053 * s, p[2]), (.07 * s, .002, .04 * s), '#ffffff', timg('kbl', _lbl('KINDER', (244, 244, 240), (30, 30, 30), 300, 160, 64)), R=R @ Rx(-PI / 2), faces=('+z',), em=.05)
def tictac(S, p, s=1.0, R=None):
    R = R if R is not None else Ry(0)
    S.rs.pbox(V(p[0], p[1] + .09 * s, p[2]), V(.05 * s, .09 * s, .022 * s), M('#e8f4ff', .9), R)
    for j in range(6):
        S.rs.ell(V(p[0], p[1] + .03 * s + j * .024 * s, p[2]) + R @ V(.015 * ((j % 2) * 2 - 1) * s, 0, 0), V(.016 * s, .01 * s, .012 * s), M('#ffffff', .4))
    S.rs.pbox(V(p[0], p[1] + .19 * s, p[2]), V(.052 * s, .015 * s, .024 * s), M('#3aa84a', .5), R)
def kegg(S, p, s=1.0, open_=0.0, R=None):
    """Kinder-style egg (red/white foil). open_ 0 = closed foil egg, 1 = two chocolate halves apart with the yellow capsule"""
    R = R if R is not None else Ry(0)
    if open_ <= 0:
        S.rs.ell(V(p[0], p[1] + .09 * s, p[2]), V(.065 * s, .09 * s, .065 * s), M('#f4f2ee', .5))
        S.rs.ell(V(p[0], p[1] + .09 * s, p[2]), V(.067 * s, .035 * s, .067 * s), M('#d8202a', .5))
        return
    d = .09 * s * open_
    for sx in (-1, 1):
        S.rs.ell(V(p[0], p[1] + .07 * s, p[2]) + R @ V(sx * (.03 * s + d), 0, 0), V(.035 * s, .07 * s, .06 * s), M('#5a3018', .4), R)
        S.rs.ell(V(p[0], p[1] + .07 * s, p[2]) + R @ V(sx * (.027 * s + d), 0, 0), V(.03 * s, .062 * s, .055 * s), M('#f4f0e6', .2), R)
    capsule(S, (p[0], p[1] + .02 * s, p[2]), s * .9)
def capsule(S, p, s=1.0):
    S.rs.ell(V(p[0], p[1] + .055 * s, p[2]), V(.04 * s, .055 * s, .04 * s), M('#f6c818', .6))
    S.rs.ell(V(p[0], p[1] + .055 * s, p[2]), V(.042 * s, .006 * s, .042 * s), M('#e8a810', .6))
def toy(S, p, s=1.0, yaw=0.0):
    R = Ry(yaw)
    S.rs.pbox(V(p[0], p[1] + .05 * s, p[2]), V(.03 * s, .05 * s, .025 * s), M('#2a7ad8', .5), R)
    S.rs.ell(V(p[0], p[1] + .13 * s, p[2]), V(.035 * s, .035 * s, .035 * s), M('#f0c8a0', .3))
    S.rs.ell(V(p[0], p[1] + .16 * s, p[2]), V(.036 * s, .016 * s, .036 * s), M('#d8202a', .4))
    for sx in (-1, 1): S.rs.ell(V(p[0], p[1] + .135 * s, p[2]) + R @ V(sx * .013 * s, 0, .032 * s), V(.006 * s, .006 * s, .003), M('#101010', .1))
def rocher(S, p, s=1.0, cup=True, unwrap=0.0):
    if cup:
        S.rs.cvx(V(p[0], p[1] + .025 * s, p[2]), _cyl(.075 * s, .05 * s, 10, .06 * s), M('#5a3018', .2))
    if unwrap < 1:
        S.rs.cvx(V(p[0], p[1] + .085 * s, p[2]), CL.cvx.hull([(math.cos(a) * r * .072 * s, y * .07 * s, math.sin(a) * r * .072 * s)
                 for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((.7, -.95), (1.0, -.3), (1.0, .3), (.7, .95))]), M(GOLD, .95))
        S.rs.ell(V(p[0], p[1] + .16 * s, p[2]), V(.02 * s, .015 * s, .02 * s), M(GOLD, .9))
        tbox(S, (p[0], p[1] + .16 * s, p[2]), (.03 * s, .03 * s, .003), '#ffffff', timg('rlab', _lbl('FR', (250, 246, 236), (120, 70, 30), 120, 120, 70)), R=Rx(-PI / 2), faces=('+z',), em=.05)
    if unwrap > 0:
        S.rs.ell(V(p[0], p[1] + .085 * s, p[2]), V(.064 * s, .062 * s, .064 * s), M('#7a4a22', .2))
        for j in range(8):
            a = j * PI / 4
            S.rs.ell(V(p[0] + math.cos(a) * .05 * s, p[1] + .1 * s + .02 * math.sin(j * 3), p[2] + math.sin(a) * .05 * s), V(.016 * s, .012 * s, .016 * s), M('#a8703a', .2))
        if unwrap < 1:
            for sx in (-1, 1):
                S.rs.pbox(V(p[0] + sx * (.09 + .1 * unwrap) * s, p[1] + .06 * s, p[2]), V(.05 * s, .004, .05 * s), M(GOLD, .95), Rz(sx * (.6 + unwrap)))
def candle_rack(S, p, t=0.0, n=12, w=1.6):
    box(S, (p[0], p[1] + .9, p[2]), (w, .04, .3), '#2a2a2e', .5)
    for sx in (-1, 1): box(S, (p[0] + sx * w, p[1] + .45, p[2]), (.05, .45, .05), '#2a2a2e', .5)
    for j in range(n):
        x = p[0] - w + .12 + j * (2 * w - .24) / max(n - 1, 1); z = p[2] + (.12 if j % 2 else -.1)
        hh = .2 + .25 * ((j * 37) % 5) / 5
        S.rs.cvx(V(x, p[1] + .94 + hh / 2, z), _cyl(.035, hh, 8), M('#f6f0e0', .2))
        fl = 1.6 + .5 * math.sin(t * 13 + j * 2.1)
        S.rs.ell(V(x, p[1] + .94 + hh + .05, z), V(.025, .05, .025), M('#ffd060', .1, fl))
    add_light(S, (p[0], p[1] + 1.6, p[2] + .6), '#ffb050', 1.2, 4.0)

# ====================================================================== Langhe hills view (Alba)
def _langhe(S, z0, t=0.0):
    def f():
        for k, (x, h, w) in enumerate(((-24, 6, 16), (-8, 8, 18), (8, 7, 16), (24, 9, 16))):
            S.rs.cvx(V(x, 0, z0 - 30), CL.cvx.hull([(math.cos(a) * r * w, y * h, math.sin(a) * r * w * .5) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((1, 0), (.55, .8), (.12, 1.0))]), M(('#5a8a4a', '#4e7e44')[k % 2], .08))
        for r_ in range(6):                       # vineyard rows on the near slope
            box(S, (0, .25 + r_ * .5, z0 - 12 - r_ * 1.6), (22, .18, .12), '#3e6a32', .05)
        rng = random.Random(4)
        for k in range(10):                       # village: cream walls + red roofs + church tower
            x = -16 + k * 3.4; z = z0 - 7 - rng.uniform(0, 3); h = rng.uniform(2.2, 3.6)
            box(S, (x, h / 2, z), (1.2, h / 2, 1.0), ('#e8d8b8', '#d8c0a0', '#f0e2c4')[k % 3], .05)
            box(S, (x, h + .35, z), (1.35, .35, 1.15), '#b0583a', .1)
            box(S, (x - .4, h * .6, z + 1.02), (.22, .3, .02), '#5a4a3a', .1)
        S.rs.cvx(V(3.0, 4.5, z0 - 10), _cyl(.9, 9, 4), M('#c8a880', .05))
        S.rs.cvx(V(3.0, 9.6, z0 - 10), _cyl(1.1, 1.6, 4, .05), M('#9a4a32', .1))
        for k in range(10): V4.tree_round(S, -20 + k * 4.4, z0 - 4.5 - (k % 2) * 1.5, 3.4 + (k % 3) * .6, k + 7, '#4a8a42')
        box(S, (0, .02, z0 - 4), (30, .02, 4), '#6a9a4e', .05)
    nc(S, f)

# ====================================================================== 1946 pastry lab
def alba46(S, t=0.0):
    V4.window_wall(S, -4.4, [(-4.4, 4.6, 1.5, 2.0), (4.4, 4.6, 1.5, 2.0)], col='#6a4232', frame='#e0d4bc', curtains='#7a2a22', motes_t=t)
    V4.side_walls(S, '#5a3a2c'); V4.ceiling(S, 8.8, '#3e2c22')
    _langhe(S, -6.0, t)
    def deco():
        for k in range(12):
            for j in range(3): box(S, (-1.2 + j * 1.2 + (k % 2) * .6, .3 + k * .62, -4.18), (.56, .27, .02), ('#7a3e2a', '#86442e', '#703a28')[(k + j) % 3], .05)
        tbox(S, (0, 7.2, -4.15), (2.2, .36, .03), '#ffffff', timg('alba_sgn', lambda: _sign_img('P. FERRERO  ·  PASTICCERIA', (1100, 180), (36, 22, 16), (232, 190, 110), fs=80)), em=.35)
        SX.wall_clock2(S, (5.8, 7.0, -4.18), 0, 7, 25)
        V4.dress_shelf(S, (-6.2, 0, -4.0), 1.4, 3, 3, '#4a2e1e')
        for k in range(4): box(S, (6.2, 2.4 + k * .9, -4.05), (1.2, .04, .25), '#4a2e1e', .3)
        for k in range(4):
            for j in range(4): S.rs.cvx(V(5.4 + j * .5, 2.6 + k * .9, -4.05), _cyl(.14, .32, 8, .12), M(('#d8c8a0', '#b88a50', '#e8e0d0')[(k + j) % 3], .3))
    nc(S, deco)
    # bench right: top y 1.25 z -2.3
    box(S, (1.8, 1.22, -2.3), (1.4, .04, .5), '#9a6a40', .2)
    for sx in (-1, 1): box(S, (1.8 + sx * 1.3, .6, -2.3), (.06, .6, .45), '#5a3a22', .2)
    nut_pile(S, (1.1, 1.26, -2.3), .32, 22, 3)
    for j in range(5): S.rs.ell(V(2.0 + (j % 3) * .32, 1.32, -2.45 + (j // 3) * .3), V(.13, .06, .1), M('#c88a4a', .3))   # pastries
    CH.mold(S, (2.9, 1.29, -2.2), 1.0, .1)
    CH.stove(S, (-1.9, 0, -2.5), t)
    for j, (x, z) in enumerate(((-5.6, -2.6), (-6.3, -1.4), (5.7, -2.8), (6.4, -1.6))):
        S.rs.ell(V(x, .55, z), V(.5, .58, .42), M('#b89a6a', .05), Ry(j))
        if j % 2 == 0: nut_pile(S, (x, 1.05, z), .22, 10, j)
    crate(S, (6.6, 0, -3.6), 6, .1)
    V4.floor_clutter(S, -7.2, -5.0, -.6, 1.6, 4, 23); V4.floor_clutter(S, 5.2, 7.2, -.6, 1.6, 4, 24)
    pendant(S, (-1.6, 8.8, -1.2), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a'); pendant(S, (2.0, 8.8, -1.4), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a')
def alba_ground(): return V4.rug_ground(('#6a5242', '#624a3c'), ('#4a2a22', '#8a6a40'), rx=(-3.0, 3.0), rz=(-1.2, 2.4), tile=True)

# ====================================================================== factory hall
def plant(S, t=0.0, prod='mix', run=1.0):
    V4.window_wall(S, -4.8, [(-5.0, 5.0, 1.6, 2.4), (5.0, 5.0, 1.6, 2.4)], col='#c8c4bc', frame='#8a8e9a', motes_t=t)
    V4.side_walls(S, '#b8b4ac'); V4.ceiling(S, 9.4, '#8a8a90')
    _langhe(S, -6.4, t)
    def deco():
        tbox(S, (0, 7.6, -4.55), (2.6, .5, .04), '#ffffff', timg('fer_sgn', lambda: _sign_img('FERRERO', (1000, 190), (200, 30, 36), (255, 250, 240), fs=130)), em=.6)
        box(S, (0, 4.0, -4.56), (8, .06, .03), FRED, .3)
        for x in (-7.8, 7.8):
            for k in range(3): box(S, (x, 6.5, -3 + k * 1.6), (.04, .5, .5), '#7a7e88', .5)
        for x in range(-6, 7, 3): S.rs.box(V(x, 9.3, -.8), V(1.2, .05, .25), M('#fff8e0', .1, 1.3))
        for x in (-2.4, 2.6):   # hoppers / mixers
            box(S, (x, 2.4, -3.7), (.6, .9, .5), '#c8ccd4', .8)
            S.rs.cvx(V(x, 3.3, -3.7), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((.55, 0), (.12, .7))]), M('#c8ccd4', .8))
            box(S, (x, 2.9, -3.18), (.25, .15, .01), '#3aff8a', .1, em=1.0 + .5 * math.sin(t * 6 + x))
    nc(S, deco)
    # conveyor top y 1.26, z -2.1
    box(S, (0, 1.2, -2.1), (3.8, .06, .5), '#2e323c', .5)
    for k in range(16): box(S, (-3.7 + k * .5, 1.27, -2.1), (.02, .005, .48), '#4a4e58', .3)
    for sx in (-1, 1): box(S, (sx * 3.5, .6, -2.1), (.15, .6, .45), '#8a8e9a', .6)
    for x in (-3.9, 3.9): box(S, (x, 1.24, -2.1), (.12, .12, .52), '#d8202a', .4)
    seq = dict(nutella=['nutella'], kinder=['kinder'], tictac=['tictac'], egg=['egg'], rocher=['rocher'], mix=['nutella', 'kinder', 'egg', 'rocher', 'tictac'])[prod]
    for j in range(12):
        x = -3.6 + ((j * .62 + t * .8 * run) % 7.2)
        kd = seq[j % len(seq)]
        p = (x, 1.27, -2.1)
        if kd == 'nutella': njar(S, p, 1.0)
        elif kd == 'kinder': kbar(S, p, 1.0, Ry(PI / 2))
        elif kd == 'tictac': tictac(S, p, 1.2)
        elif kd == 'egg': kegg(S, p, 1.3)
        else: rocher(S, p, 1.4)
    for j, x in enumerate((-6.4, 6.2)):
        crate(S, (x, 0, -3.4), 6, .1 * j); crate(S, (x + .3, 1.1, -3.4), 6, -.1)
    V4.floor_clutter(S, -7.4, -5.2, -.4, 1.8, 4, 31); V4.floor_clutter(S, 5.2, 7.4, -.4, 1.8, 4, 32)
    pendant(S, (-1.8, 9.4, -1.4), 1.0, 1.0, '#fff0d0', 3.8, '#3a3e48'); pendant(S, (1.8, 9.4, -1.4), 1.0, 1.0, '#fff0d0', 3.8, '#3a3e48')
def plant_ground(): return V4.rug_ground(('#a8aab0', '#a0a2a8'), ('#3a4250', '#8a3a3a'), rx=(-3.2, 3.2), rz=(-1.2, 2.6), tile=True)

# ====================================================================== 1970s kids' room
def kidroom(S, t=0.0):
    V4.window_wall(S, -4.4, [(3.6, 4.4, 1.5, 1.8)], col='#3a5a6a', frame='#f0e8d8', curtains='#e8a030', motes_t=t)
    V4.side_walls(S, '#34525e'); V4.ceiling(S, 8.6, '#2a3a44')
    V4.outside_suburb(S, -6.0, t)
    def deco():
        for k, col in enumerate(('#e8a030', '#d84a3a', '#3a8ad8')):
            box(S, (-4.6 + k * 1.3, 5.2, -4.15), (.45, .6, .03), col, .1)
            box(S, (-4.6 + k * 1.3, 5.2, -4.12), (.36, .5, .01), '#f4ecd8', .1)
        V4.dress_shelf(S, (-2.0, 0, -4.0), 1.5, 11, 3, '#6a4a2a')
        V4.cork_board(S, (-5.6, 3.4, -4.14), 1.0, .7, 8)
    nc(S, deco)
    # bed left
    box(S, (-5.4, .45, -1.6), (1.3, .45, 2.2), '#6a4a2a', .2)
    box(S, (-5.4, 1.0, -1.6), (1.25, .15, 2.15), '#e8e4dc', .1)
    box(S, (-5.4, 1.1, -.6), (1.26, .1, 1.1), '#3a7ad8', .1)
    S.rs.ell(V(-5.4, 1.3, -3.4), V(.7, .2, .35), M('#f4f0e8', .1))
    # little table (top y 1.0 at (1.2, -2.0))
    box(S, (1.2, .5, -2.0), (.9, .5, .6), '#d8a050', .2)
    box(S, (1.2, 1.0, -2.0), (1.0, .04, .7), '#e8b868', .3)
    for j in range(3): toy(S, (.6 + j * .5, 1.04, -2.3), 3.0, .3 * j)
    CH.candle(S, (2.0, 1.04, -2.3), .0, t) if False else None
    V3.crate(S, (5.8, 0, -2.6), 6, .2)
    V4.string_lights(S, (-7.6, 7.4, -4.1), (7.6, 7.4, -4.1), 22, .5, t)
    SX.plant(S, (6.6, 0, -.6), 1.4, seed=6)
    V4.floor_clutter(S, 4.8, 7.2, -.4, 1.8, 4, 41)
    pendant(S, (0, 8.6, -1.2), 1.0, 1.0, '#ffe0b0', 3.4, '#e8a030')
def kid_ground(): return V4.rug_ground(('#8a6a4a', '#82623e'), ('#6a4a3a', '#3a5a7a'), rx=(-3.0, 3.0), rz=(-1.2, 2.6))

# ====================================================================== Lourdes grotto (night exterior)
def grotto(S, t=0.0):
    def far():
        rng = random.Random(9)
        # the cliff: big faceted rock masses
        for k in range(9):
            x = -9 + k * 2.3; h = 7 + rng.uniform(0, 4)
            S.rs.cvx(V(x, 0, -6.2 - rng.uniform(0, 1)), CL.cvx.hull([(rng.uniform(-1.6, 1.6), rng.uniform(0, h), rng.uniform(-1, 1)) for _ in range(14)] + [(-1.7, 0, -1), (1.7, 0, -1), (-1.7, 0, 1), (1.7, 0, 1)]), M(('#5a5650', '#4e4a46', '#625e56')[k % 3], .05))
        # cave arch (dark hollow in front of the cliff)
        S.rs.cvx(V(0, 0, -4.9), CL.cvx.hull([(math.cos(a) * 2.6, max(0, math.sin(a)) * 4.2, 0) for a in np.linspace(0, PI, 9)] + [(math.cos(a) * 2.6, max(0, math.sin(a)) * 4.2, -.3) for a in np.linspace(0, PI, 9)]), M('#141210', .05))
        for k in range(10):     # rocky rim around the arch
            a = k * PI / 9
            S.rs.cvx(V(math.cos(a) * 2.9, math.sin(a) * 4.5, -4.75), CL.cvx.hull([(rng.uniform(-.5, .5), rng.uniform(-.5, .5), rng.uniform(-.3, .3)) for _ in range(9)]), M('#6a665e', .05))
        # niche up right with a small white statue (robed figure, blue sash)
        S.rs.cvx(V(2.2, 5.6, -5.0), CL.cvx.hull([(math.cos(a) * .7, 1 + math.sin(a) * 1.2, dz) for a in np.linspace(0, 2 * PI, 10)[:-1] for dz in (0, -.25)]), M('#1e1a18', .05))
        S.rs.cvx(V(2.2, 5.0, -4.9), _cyl(.22, 1.3, 8, .12), M('#f4f2ee', .2, .25))
        S.rs.ell(V(2.2, 6.45, -4.9), V(.14, .17, .14), M('#f4f2ee', .2, .25))
        box(S, (2.2, 5.5, -4.66), (.2, .03, .02), '#3a7ad8', .2, em=.3)
        add_light(S, (2.2, 5.8, -3.8), '#fff0d0', .8, 2.5)
        # basilica spire far away + trees + stars handled by look
        S.rs.cvx(V(-12, 6, -22), _cyl(1.5, 12, 6), M('#8a8a96', .05))
        S.rs.cvx(V(-12, 14, -22), _cyl(1.4, 5, 6, .05), M('#6a6a78', .05))
        for j in range(3): box(S, (-12, 4 + j * 2.5, -20.4), (.3, .6, .02), '#ffd890', .1, em=.6)
        for k in range(8): V4.tree_round(S, -16 + k * 4.5 if abs(-16 + k * 4.5) > 7 else 9 + k, -9 - (k % 2) * 2, 5.0, k + 30, '#2a4a32')
        # river + railing in front
        box(S, (0, .01, 5.6), (20, .01, 1.4), '#1a2a4a', .9)
        for k in range(17):
            box(S, (-8 + k, .6, 4.1), (.04, .6, .04), '#2a2a30', .5)
        box(S, (0, 1.2, 4.1), (8, .04, .04), '#2a2a30', .5)
    nc(S, far)
    candle_rack(S, (-4.4, 0, -2.6), t, 14, 1.4)
    candle_rack(S, (4.4, 0, -2.4), t + 1.3, 12, 1.2)
    for k in range(4): S.rs.cvx(V(-1.6 + k * 1.1, .06, -3.6), _cyl(.4, .12, 8), M('#3a3836', .05))   # stones at the cave mouth
    for k, x in enumerate((-6.6, 6.6)): SX.street_lamp2(S, x, 1.2, 5.0, 1.0, 1.0 if x < 0 else -1.0)
    add_beam(S, (0, 4.0, -4.6), (0, 0, .4), .8, 2.2, '#ffd08a', .18)
def grotto_ground():
    a = r3.hexc('#5a5852'); b = r3.hexc('#4e4c48')
    def f(x, z):
        k = _hash(np.floor(x / .7), np.floor(z / .7), 3.0)
        col = np.where((k > .5)[:, None], a[None], b[None]) * (.8 + .3 * k)[:, None]
        glow = np.exp(-((x + 4.4) ** 2 + (z + 2.2) ** 2) / 5) + np.exp(-((x - 4.4) ** 2 + (z + 2.0) ** 2) / 5)
        return (col * (.7 + .6 * glow)[:, None]).astype(np.float32)
    return f

# ====================================================================== head office
def office12(S, t=0.0, era='70'):
    V4.window_wall(S, -4.4, [(-4.4, 4.6, 1.6, 2.2), (4.4, 4.6, 1.6, 2.2)], col='#3e3a44' if era == 'now' else '#4a3a32', frame='#d8d0c0', curtains='#6a1a22' if era == '70' else None, motes_t=t)
    V4.side_walls(S, '#363240' if era == 'now' else '#3e3230'); V4.ceiling(S, 8.8, '#2a2630')
    _langhe(S, -6.0, t)
    def deco():
        tbox(S, (0, 6.8, -4.12), (1.6, .34, .03), '#ffffff', timg('fer_sgn2', lambda: _sign_img('FERRERO', (1000, 200), (200, 30, 36), (255, 250, 240), fs=120)), em=.5)
        SX.wall_clock2(S, (-2.2, 5.6, -4.18), 0, 9, 10)
        V4.dress_shelf(S, (-6.2, 0, -4.0), 1.4, 5, 3, '#4a2e1e')
        for k in range(3): box(S, (6.2, 2.0 + k * 1.0, -4.05), (1.2, .04, .3), '#5a3a22', .3)
        V4.cork_board(S, (2.2, 4.2, -4.14), .9, .6, 12) if era == '70' else None
    nc(S, deco)
    for k in range(3):
        for j in range(4):
            x = 5.4 + j * .5; y = 2.04 + k * 1.0
            (njar, lambda S_, p_, s_: kbar(S_, p_, s_ * 1.4), lambda S_, p_, s_: rocher(S_, p_, s_ * 1.6))[k](S, (x, y, -4.0), 1.2)
    box(S, (0, .62, -2.2), (1.6, .62, .55), '#3a2a22', .3)
    box(S, (0, 1.25, -2.2), (1.7, .04, .62), '#5a3a2a', .4)
    V3.rotary_phone(S, (-1.1, 1.29, -2.2), .3, '#18181e') if era == '70' else box(S, (-1.0, 1.33, -2.3), (.35, .04, .25), '#1a1c22', .6)
    box(S, (0, 1.31, -2.05), (.35, .02, .25), '#e8e0c8', .1)
    njar(S, (.7, 1.29, -2.4), 1.0); kegg(S, (1.1, 1.29, -2.3), 1.4); rocher(S, (1.35, 1.29, -2.1), 1.4)
    pendant(S, (0, 8.8, -1.4), 1.0, 1.0, '#ffe0b0', 3.4, '#2a2a30')
    SX.plant(S, (-4.8, 0, -3.2), 1.5, seed=7); SX.plant(S, (4.0, 0, -3.4), 1.4, seed=3)
    V4.floor_clutter(S, -7.2, -5.2, -.6, 1.4, 4, 43)
    add_beam(S, (-4.4, 5.0, -4.3), (-1.4, 0, .6), 1.3, 2.4, '#fff0d0', .22)
def office_ground(): return V4.rug_ground(('#4a3e38', '#443832'), ('#4a1e22', '#8a7040'), rx=(-3.0, 3.0), rz=(-1.2, 2.4))
