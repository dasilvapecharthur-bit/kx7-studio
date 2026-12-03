"""choc_sets.py — Origin Story ep10 (Chocolate). v4 sets, same conventions as sets_v4
(y up, floor y=0, people ~3.2 tall facing +z, camera on +z). Free zone x[-3,3] z[-1.2,2.5].
  aztec(S,t,throne)   Aztec market plaza by day: stepped pyramid + temple, market stalls with cacao bean baskets,
                      metate grinding stone (top y 1.0 at (-1.6,-1.6)), clay pots, turkey, palms, volcano.
                      throne=True: stone dais + throne at (0,0,-2.4) (seat y 1.25), feather fans, gold goblets.
  court(S,t)          1600s Spanish palace room: window wall (arches) onto a sunny castle town, long table with
                      white cloth (top y 1.25, z -1.6..-2.6), silver chocolate pot, cups, sugar bowl, candles, tapestries.
  works(S,t,view,mode) 1800s chocolate workshop: brick, window wall onto a town ('town') or Alps ('alps'),
                      screw press (centre-left x -1.9 z -2.4), workbench (top y 1.25 at z -2.3, x 0.4..3.2) with molds,
                      bars, copper pot on stove; mode 'press'|'fry'|'swiss'|'conche'|'factory'.
  shop(S,t)           modern candy shop: shelves of colourful chocolate bars, counter, neon sign, window onto street.
  farm(S,t)           cacao farm (Ivory Coast/Ghana): cacao trees with pods, beans drying on mats, hut, palms.
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e11')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
import sets_v3 as V3
import sets_v4 as V4
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, fnt, F_BLACK
from sets_v3 import _cyl, pendant, crate
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
CHOC = '#4a2a1a'; CHOC2 = '#6a3a22'; MILK = '#8a5232'; GOLD = '#e8b830'

# ====================================================================== small props
def beans(S, p, r=.35, n=26, seed=1, col='#5a2e1a'):
    rng = random.Random(seed)
    for k in range(n):
        a = rng.uniform(0, 2 * PI); d = r * math.sqrt(rng.random()); hh = (1 - d / r) * r * .45
        S.rs.ell(V(p[0] + math.cos(a) * d, p[1] + hh + .03, p[2] + math.sin(a) * d), V(.06, .035, .045), M(('#5a2e1a', '#6a3a22', '#4a2414')[k % 3], .3), Ry(rng.uniform(0, PI)))
def basket(S, p, r=.42, seed=1, full=True):
    S.rs.cvx(V(p[0], p[1] + .2, p[2]), _cyl(r, .4, 10, r * .8), M('#b08a4a', .1))
    S.rs.cvx(V(p[0], p[1] + .38, p[2]), _cyl(r * 1.04, .05, 10), M('#8a6a34', .1))
    if full: beans(S, (p[0], p[1] + .36, p[2]), r * .85, 22, seed)
def bean(S, p, s=1.0, R=None):
    S.rs.ell(V(*p), V(.07, .04, .05) * s, M('#5a2e1a', .35), R if R is not None else np.eye(3, dtype=np.float32))
def pod(S, p, s=1.0, col='#e8a030', R=None):
    R = R if R is not None else np.eye(3, dtype=np.float32)
    S.rs.cvx(V(*p), cvx.hull(np.array([(math.cos(a) * .11 * (1 - abs(y) ** 2) * s, y * .22 * s, math.sin(a) * .11 * (1 - abs(y) ** 2) * s)
                                       for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (-.95, -.5, 0, .5, .95)], np.float32)), M(col, .3), R)
def clay_pot(S, p, s=1.0, foam=True, col='#a8583a'):
    S.rs.cvx(V(p[0], p[1] + .22 * s, p[2]), _cyl(.2 * s, .44 * s, 10, .14 * s), M(col, .1))
    S.rs.cvx(V(p[0], p[1] + .46 * s, p[2]), _cyl(.16 * s, .06 * s, 10), M('#8a4a2e', .1))
    if foam: S.rs.ell(V(p[0], p[1] + .48 * s, p[2]), V(.14, .05, .14) * s, M('#c89a6a', .2))
def cup(S, p, s=1.0, col='#f4f0e8', choc=True, gold=False):
    c = GOLD if gold else col
    S.rs.cvx(V(p[0], p[1] + .1 * s, p[2]), _cyl(.085 * s, .2 * s, 10, .065 * s), M(c, .7 if gold else .3))
    if choc: S.rs.cvx(V(p[0], p[1] + .195 * s, p[2]), _cyl(.075 * s, .01, 10), M('#5a2e18', .4))
def goblet(S, p, s=1.0):
    S.rs.cvx(V(p[0], p[1] + .02 * s, p[2]), _cyl(.08 * s, .04 * s, 10), M(GOLD, .8))
    S.rs.cap(V(p[0], p[1], p[2]), V(p[0], p[1] + .16 * s, p[2]), .02 * s, M(GOLD, .8))
    S.rs.cvx(V(p[0], p[1] + .25 * s, p[2]), _cyl(.05 * s, .2 * s, 10, .11 * s), M(GOLD, .85))
    S.rs.cvx(V(p[0], p[1] + .34 * s, p[2]), _cyl(.1 * s, .01, 10), M('#6a3a1c', .4))
def choc_pot(S, p, s=1.0):
    """silver Spanish chocolatera with a wooden molinillo sticking out"""
    S.rs.cvx(V(p[0], p[1] + .25 * s, p[2]), _cyl(.17 * s, .5 * s, 10, .12 * s), M('#c8ccd4', .85))
    S.rs.cvx(V(p[0], p[1] + .52 * s, p[2]), _cyl(.13 * s, .06 * s, 10), M('#a8acb4', .85))
    S.rs.cap(V(p[0] + .16 * s, p[1] + .4 * s, p[2]), V(p[0] + .34 * s, p[1] + .3 * s, p[2]), .03 * s, M('#6a4024', .3))
    S.rs.cap(V(p[0], p[1] + .5 * s, p[2]), V(p[0] + .03, p[1] + .85 * s, p[2]), .02 * s, M('#8a5a2a', .2))
def sugar_bowl(S, p, s=1.0):
    S.rs.cvx(V(p[0], p[1] + .08 * s, p[2]), _cyl(.12 * s, .16 * s, 10, .09 * s), M('#f4f0e8', .5))
    S.rs.ell(V(p[0], p[1] + .17 * s, p[2]), V(.1, .05, .1) * s, M('#ffffff', .2))
def candle(S, p, s=1.0, t=0.0):
    S.rs.cvx(V(p[0], p[1] + .02, p[2]), _cyl(.08 * s, .04, 8), M(GOLD, .8))
    S.rs.cap(V(p[0], p[1], p[2]), V(p[0], p[1] + .3 * s, p[2]), .03 * s, M('#f4ecd8', .2))
    fl = 1 + .15 * math.sin(t * 17 + p[0] * 5)
    S.rs.ell(V(p[0], p[1] + .36 * s, p[2]), V(.025, .05 * fl, .025) * s, M('#ffd070', .1, 3.0))
def bar(S, p, s=1.0, R=None, wrap='#8a1a2a', label='#f4e4b0', open_=.5):
    """chocolate bar: brown squares + wrapper on half"""
    R = R if R is not None else np.eye(3, dtype=np.float32)
    O = V(*p)
    S.rs.pbox(O, V(.2, .02, .1) * s, M(CHOC2, .45), R)
    for i in range(4):
        for j in range(2):
            S.rs.pbox(O + R @ (V(-.15 + i * .1, .025, -.05 + j * .1) * s), V(.042, .012, .042) * s, M('#5a301c', .5), R)
    if wrap:
        S.rs.pbox(O + R @ (V(.2 - .2 * open_, 0, 0) * s), V(.2 * open_ + .005, .03, .105) * s, M(wrap, .3), R)
        S.rs.pbox(O + R @ (V(.2 - .2 * open_, .031, 0) * s), V(.2 * open_ * .7, .002, .06) * s, M(label, .2), R)
def mold(S, p, filled=1.0, yaw=0.0):
    R = Ry(yaw)
    S.rs.pbox(V(*p), V(.34, .03, .18), M('#8a8e96', .8), R)
    for i in range(3):
        S.rs.pbox(V(*p) + R @ V(-.22 + i * .22, .025, 0), V(.09, .01 * filled + .002, .13), M(CHOC2 if filled > .1 else '#5a5e66', .5), R)
def turkey(S, p, yaw=0.0, t=0.0):
    R = Ry(yaw); O = V(*p); b = .03 * math.sin(t * 6)
    S.rs.ell(O + V(0, .55, 0), V(.28, .26, .34), M('#4a3626', .1), R)
    for j in range(7):
        a = -1.1 + j * .37
        S.rs.ell(O + R @ V(math.sin(a) * .3, .78 + math.cos(a) * .25, -.3), V(.09, .3, .03), M(('#6a4a2e', '#8a6a3e', '#3a2a1e')[j % 3], .1), R @ Rz(-a))
    S.rs.cap(O + R @ V(0, .7, .25), O + R @ V(0, .98 + b, .32), .06, M('#7a6a62', .1))
    S.rs.ell(O + R @ V(0, 1.02 + b, .36), V(.07, .07, .08), M('#6a8ab0', .2), R)
    S.rs.ell(O + R @ V(0, .95 + b, .42), V(.03, .06, .02), M('#c82a2a', .2), R)
    S.rs.pbox(O + R @ V(0, 1.02 + b, .45), V(.02, .015, .03), M('#e8b040', .3), R)
    for sx in (-1, 1): S.rs.cap(O + R @ V(sx * .1, 0, 0), O + R @ V(sx * .1, .35, 0), .025, M('#c89a6a', .2))
def metate(S, p, yaw=0.0, paste=1.0):
    """grinding stone on 3 legs, sloped top y ~ p.y+1.0, with a mano roller + cacao paste"""
    R = Ry(yaw); O = V(*p)
    S.rs.pbox(O + V(0, .92, 0), V(.55, .08, .32), M('#6a6660', .1), R @ Rx(-.12))
    for sx, sz in ((-1, -1), (1, -1), (0, 1)): S.rs.pbox(O + R @ V(sx * .42, .42, sz * .22), V(.07, .44, .07), M('#5a5650', .1), R)
    S.rs.ell(O + R @ V(0, 1.0, .05), V(.4, .03, .22) * paste, M('#4a2414', .5), R @ Rx(-.12))
    beans(S, (p[0] - .35, p[1] + 1.0, p[2] - .1), .14, 8, 3)
def pyramid(S, c, s=1.0):
    def f():
        for k in range(6):
            w = (9 - k * 1.3) * s; h = 1.4 * s
            box(S, (c[0], c[1] + h * (k + .5), c[2]), (w, h * .5, w * .8), ('#c8b890', '#bcac84')[k % 2], .05)
            box(S, (c[0], c[1] + h * (k + 1) - .05, c[2]), (w + .1, .08, w * .8 + .1), '#a89870', .05)
        for k in range(14):
            box(S, (c[0], c[1] + (k + .5) * .6 * s, c[2] + (9.4 - k * .55) * s * .8), (1.3 * s, .3 * s, .3 * s), ('#a89878', '#9a8a6c')[k % 2], .05)
        for sx in (-1, 1): box(S, (c[0] + sx * 1.45 * s, c[1] + 4.2 * s, c[2] + 5.6 * s), (.15 * s, .25 * s, 3.6 * s), '#c83a2a', .1, R=Rx(.75))
        top = c[1] + 8.4 * s
        box(S, (c[0], top + 1.2 * s, c[2]), (2.2 * s, 1.2 * s, 1.8 * s), '#e8dcc0', .05)
        box(S, (c[0], top + 2.6 * s, c[2]), (2.5 * s, .25 * s, 2.0 * s), '#c83a2a', .1)
        box(S, (c[0], top + 3.1 * s, c[2]), (2.0 * s, .3 * s, 1.6 * s), '#2a6a8a', .1)
        box(S, (c[0], top + .7 * s, c[2] + 1.81 * s), (.6 * s, .7 * s, .02), '#1a1210', .1)
    nc(S, f)
def stall(S, x, z, cl=('#d84a2a', '#f4e4c0'), seed=1, t=0.0):
    def f():
        for sx in (-1, 1):
            for sz in (-1, 1): S.rs.cap(V(x + sx * 1.1, 0, z + sz * .7), V(x + sx * 1.1, 2.9, z + sz * .7), .06, M('#7a5a3a', .1))
        for j in range(6):
            box(S, (x - 1.0 + j * .4, 3.0 + .04 * math.sin(t * 2 + j), z), (.2, .04, .85), cl[j % 2], .1, R=Rx(.18))
        box(S, (x, .7, z), (1.15, .06, .65), '#8a6a44', .1)
    nc(S, f)
    basket(S, (x - .55, .76, z), .3, seed); basket(S, (x + .35, .76, z + .1), .26, seed + 4)
    clay_pot(S, (x + .85, .76, z - .2), .8)
def volcano(S, x, z, h=22, w=26):
    def f():
        S.rs.cvx(V(x, h / 2, z), _cyl(w / 2, h, 12, w * .12), M('#7a8aa0', .05))
        S.rs.cvx(V(x, h - .5, z), _cyl(w * .13, 1.2, 12, w * .1), M('#f0f4fa', .1))
    nc(S, f)

# ====================================================================== Aztec plaza
def aztec(S, t=0.0, throne=False, stalls=True):
    volcano(S, -26, -70, 30, 36); volcano(S, 30, -80, 26, 30)
    pyramid(S, (0, 0, -24), 1.25)
    def far():
        rng = random.Random(4)
        for k in range(10):
            x = -26 + k * 5.6 + rng.uniform(-1, 1); z = -12 - rng.uniform(0, 4)
            box(S, (x, 1.4, z), (1.8, 1.4, 1.4), ('#e0d0a8', '#d4c49c', '#e8dcc0')[k % 3], .05)
            box(S, (x, 2.9, z), (1.95, .12, 1.55), '#a85a3a', .1)
    nc(S, far)
    for x, z, h, sd in ((-9, -6, 8, 1), (9.5, -5, 9, 2), (-12, 1, 7.5, 3), (12, 2, 8, 4), (-6.5, -10, 9, 5), (6, -11, 8.5, 6)):
        nc(S, lambda x=x, z=z, h=h, sd=sd: V4.palm(S, x, z, h, sd))
    if stalls:
        stall(S, -4.6, -3.2, ('#d84a2a', '#f4e4c0'), 1, t); stall(S, 4.6, -3.0, ('#2a8a7a', '#f0d070'), 5, t)
        stall(S, -6.8, 1.2, ('#e8a030', '#6a3a8a'), 9, t)
        turkey(S, (5.6, 0, -1.4), -.6, t); turkey(S, (6.4, 0, -2.0), -.3, t + 1)
        metate(S, (-1.9, 0, -1.9), .2)
        clay_pot(S, (-.8, 0, -1.9), 1.2); clay_pot(S, (-1.2, 0, -2.5), 1.0, False, '#8a4a2a')
        basket(S, (2.0, 0, -2.2), .45, 11); basket(S, (2.8, 0, -1.7), .38, 12)
    if throne:
        box(S, (0, .35, -2.6), (2.4, .35, 1.3), '#b8a880', .05)
        box(S, (0, .72, -2.6), (2.2, .04, 1.2), '#4a1e1a', .1)
        box(S, (0, 1.05, -2.8), (.75, .34, .5), '#5a4a3a', .05)
        box(S, (0, 2.2, -3.25), (.8, 1.5, .1), '#5a4a3a', .05)
        def fans():
            for j in range(11):
                a = -1.3 + j * .26
                box(S, (math.sin(a) * 1.6, 2.4 + math.cos(a) * 1.6, -3.4), (.13, .7, .03), ('#2a9a6a', '#e8b830', '#c82a2a', '#2a6ad8')[j % 4], .2, R=Rz(-a))
        nc(S, fans)
        for sx in (-1, 1):
            S.rs.cap(V(sx * 2.0, 0, -2.0), V(sx * 2.0, 2.2, -2.0), .1, M('#6a4a2a', .1))
            fl = 1 + .2 * math.sin(t * 13 + sx)
            S.rs.ell(V(sx * 2.0, 2.4, -2.0), V(.18, .32 * fl, .18), M('#ffb040', .1, 1.8))
            add_light(S, (sx * 2.0, 2.6, -1.7), '#ffa040', .6, 3.0)
        for j in range(5): goblet(S, (-1.6 + j * .2, .74, -1.8 + (j % 2) * .15), 1.2)
        clay_pot(S, (1.4, .74, -1.9), 1.1)
def aztec_ground():
    a = r3.hexc('#c8b48c'); b = r3.hexc('#bca880'); ln = r3.hexc('#9a8a68')
    def f(x, z):
        n = _hash(np.floor(x / 1.3), np.floor(z / .9), 2.0)
        col = np.where((n < .5)[:, None], a[None], b[None]) * (.92 + .08 * n)[:, None]
        edge = ((np.abs((x / 1.3) % 1 - .5) > .47) | (np.abs((z / .9) % 1 - .5) > .45))
        col = np.where(edge[:, None], ln[None], col)
        return col.astype(np.float32)
    return f

# ====================================================================== Spanish court
def _castle_view(S, z0):
    def f():
        rng = random.Random(7)
        for k in range(14):
            x = -20 + k * 3.1; h = rng.uniform(2, 5)
            box(S, (x, h / 2, z0 - 6 - rng.uniform(0, 4)), (1.3, h / 2, 1.2), ('#e8d8b8', '#d8c4a0', '#f0e4c8')[k % 3], .05)
            box(S, (x, h + .3, z0 - 6), (1.45, .3, 1.35), '#b0583a', .1, R=Rz(.0))
        for x in (-6, 7):
            S.rs.cvx(V(x, 6, z0 - 14), _cyl(1.6, 12, 10), M('#d8c8a8', .05))
            S.rs.cvx(V(x, 13, z0 - 14), _cyl(1.9, 2.2, 10, .1), M('#5a6a8a', .1))
        for k in range(8):
            S.rs.ell(V(-24 + k * 7, 0, z0 - 26), V(6, 5 + (k % 3), 3), M(('#7a9a5a', '#6a8a4e')[k % 2], .05))
    nc(S, f)
def _tapestry(col):
    def mk():
        im = Image.new('RGB', (300, 520), col); d = ImageDraw.Draw(im)
        d.rectangle((10, 10, 289, 509), outline=(230, 190, 80), width=10)
        for k in range(5): d.ellipse((110, 40 + k * 95, 190, 120 + k * 95), outline=(230, 190, 80), width=6)
        d.polygon([(150, 160), (200, 260), (150, 360), (100, 260)], outline=(240, 210, 110), width=8)
        return im
    return mk
def court(S, t=0.0):
    V4.window_wall(S, -4.4, [(-4.6, 4.6, 1.3, 2.4), (0.0, 4.6, 1.3, 2.4), (4.6, 4.6, 1.3, 2.4)], col='#5a2a2a', frame='#d8c090', curtains='#8a1a2a', motes_t=t)
    V4.side_walls(S, '#4a2426'); V4.ceiling(S, 9.0, '#3a2a22')
    _castle_view(S, -6.0)
    def deco():
        for x in (-2.3, 2.3): tbox(S, (x, 4.8, -4.15), (.8, 1.4, .03), '#ffffff', timg('tap%d' % (x > 0), _tapestry((120, 30, 40) if x < 0 else (30, 50, 110))), em=.05)
        for x in (-7.82, ):
            tbox(S, (x, 4.4, -1.0), (.03, 1.3, 1.0), '#ffffff', timg('tapL', _tapestry((40, 80, 60))), R=Ry(PI / 2), faces=('+z',), em=.05)
        box(S, (0, .5, -4.1), (8, .5, .1), '#2a1414', .2)
    nc(S, deco)
    # long table (white cloth): top y 1.25, z -1.6..-2.6
    box(S, (0, 1.22, -2.1), (3.0, .04, .55), '#b8ab94', .15)
    box(S, (0, .95, -1.56), (3.0, .3, .01), '#ece6d6', .1)
    for sx in (-1, 1):
        for sz in (-1, 1): box(S, (sx * 2.7, .6, -2.1 + sz * .4), (.07, .6, .07), '#4a2a1a', .2)
    choc_pot(S, (-.2, 1.26, -2.2), 1.1)
    sugar_bowl(S, (.45, 1.26, -2.3), 1.2)
    for j, x in enumerate((-2.2, -1.4, 1.3, 2.2)): cup(S, (x, 1.26, -1.85 - .2 * (j % 2)), 1.1)
    for x in (-2.7, 2.7): candle(S, (x, 1.26, -2.35), 1.2, t)
    # chandelier
    S.rs.cap(V(0, 9, -1.0), V(0, 7.2, -1.0), .03, M('#2a2018', .5))
    S.rs.cvx(V(0, 7.1, -1.0), _cyl(.9, .08, 10), M(GOLD, .8))
    for j in range(6):
        a = j * PI / 3
        candle(S, (math.cos(a) * .85, 7.14, -1.0 + math.sin(a) * .85), 1.0, t + j)
    add_light(S, (0, 6.6, -.6), '#ffcf80', 1.3, 5.0)
    add_beam(S, (0, 4.8, -4.3), (0, 0, .8), 1.0, 2.2, '#fff0d0', .2)
    for sx in (-1, 1):
        V4.dress_shelf(S, (sx * 6.2, 0, -3.8), 1.4, 5 + sx, 3, '#4a2a1a')
        SX.plant(S, (sx * 6.9, 0, -.6), 1.7, seed=4 + sx)
def court_ground(): return V4.rug_ground(('#6a3a2a', '#62342a'), ('#7a1a2a', '#d8b050'), rx=(-3.4, 3.4), rz=(-1.4, 2.6), tile=True)

# ====================================================================== 1800s workshop
def _town_view(S, z0, t=0.0):
    def f():
        rng = random.Random(12)
        for k in range(12):
            x = -18 + k * 3.3; h = rng.uniform(3, 6); z = z0 - 4 - rng.uniform(0, 3)
            box(S, (x, h / 2, z), (1.5, h / 2, 1.2), ('#8a4a3a', '#a85a40', '#7a5a4a', '#c8b8a0')[k % 4], .05)
            box(S, (x, h + .5, z), (1.6, .5, 1.3), '#3a3a44', .1)
            S.rs.cap(V(x + .7, h, z), V(x + .7, h + 1.6, z), .2, M('#6a3a2a', .1))
            for j in range(2): box(S, (x - .6 + j * 1.2, h * .6, z + 1.22), (.25, .35, .02), '#ffd890', .1, em=.5)
        for k in range(6):
            yy = 8 + k * 1.4 + (t * .6 % 1.4)
            S.rs.ell(V(-14 + k * 6 + .7, yy, z0 - 6), V(.7, .5, .5), M('#c8c8cc', .05))
    nc(S, f)
def _alps_view(S, z0):
    def f():
        for k, (x, h, w) in enumerate(((-18, 22, 18), (-4, 28, 20), (12, 24, 18), (26, 20, 16))):
            V3.peak(S, x, z0 - 40, h, w, k + 3)
        for k in range(16): V3.pine(S, -20 + k * 2.7, z0 - 8 - (k % 3) * 2, 5 + (k % 4), k + 40, '#2a5a3a')
        box(S, (0, .02, z0 - 6), (30, .02, 6), '#7aa858', .05)
    nc(S, f)
def press(S, p, t=0.0, run=1.0):
    """1828 screw press: iron frame, big screw + cross handle, pressing plate going down, cocoa butter dripping"""
    O = V(*p); y = .18 * (.5 + .5 * math.sin(t * 2.2)) * run
    box(S, (p[0], .5, p[2]), (.9, .5, .55), '#3a3a40', .4)
    for sx in (-1, 1): box(S, (p[0] + sx * .8, 1.9, p[2]), (.1, 1.4, .12), '#2a2a30', .5)
    box(S, (p[0], 3.3, p[2]), (.95, .14, .16), '#2a2a30', .5)
    S.rs.cap(O + V(0, 2.0 - y, 0), O + V(0, 3.45, 0), .07, M('#8a8a90', .8))
    a = PI / 2 + .6 * math.sin(t * 1.5 * run)
    S.rs.cap(O + V(math.cos(a) * .9, 2.75 - y, -math.sin(a) * .9), O + V(-math.cos(a) * .9, 2.75 - y, math.sin(a) * .9), .04, M('#5a5a60', .7))
    box(S, (p[0], 1.95 - y, p[2]), (.6, .07, .4), '#6a6a70', .6)
    box(S, (p[0], 1.3, p[2]), (.62, .3, .42), '#5a3a22', .3)
    S.rs.cvx(V(p[0] + .7, 1.0, p[2] + .45), _cyl(.18, .3, 10), M('#c8c8cc', .7))
    S.rs.cvx(V(p[0] + .7, 1.12, p[2] + .45), _cyl(.16, .02, 10), M('#f0d890', .3))
    S.rs.cap(V(p[0] + .62, 1.1, p[2] + .42), V(p[0] + .66, 1.0 + .04 * math.sin(t * 5), p[2] + .44), .02, M('#f0d890', .3))
def conche(S, p, t=0.0):
    """Lindt's conche: long stone trough with a roller going back and forth, chocolate waves"""
    box(S, (p[0], .55, p[2]), (1.3, .55, .5), '#7a7a80', .2)
    box(S, (p[0], 1.12, p[2]), (1.2, .03, .4), '#5a301c', .5)
    x = .8 * math.sin(t * 3.0)
    S.rs.cap(V(p[0] + x, 1.2, p[2] - .35), V(p[0] + x, 1.2, p[2] + .35), .16, M('#9a9aa0', .8))
    S.rs.cap(V(p[0] + x, 1.2, p[2]), V(p[0], 2.4, p[2] - .6), .04, M('#4a4a50', .7))
    S.rs.cap(V(p[0], 0, p[2] - .6), V(p[0], 2.4, p[2] - .6), .07, M('#4a4a50', .7))
    S.rs.cvx(V(p[0], 2.4, p[2] - .6), _cyl(.4, .08, 12), M('#5a5a60', .7), Rx(PI / 2) @ Rz(t * 3))
    for k in range(4):
        S.rs.ell(V(p[0] - 1 + k * .55 + .1 * math.sin(t * 4 + k), 1.15, p[2]), V(.22, .04, .3), M('#5a301c', .6))
def stove(S, p, t=0.0):
    box(S, (p[0], .55, p[2]), (.5, .55, .45), '#2a2a2e', .4)
    box(S, (p[0], .5, p[2] + .46), (.25, .18, .01), '#ff7a20', .1, em=1.6 + .4 * math.sin(t * 11))
    S.rs.cvx(V(p[0], 1.35, p[2]), _cyl(.36, .5, 12, .3), M('#c8703a', .8))
    S.rs.cvx(V(p[0], 1.6, p[2]), _cyl(.32, .02, 12), M('#5a2e18', .5))
    add_light(S, (p[0], .7, p[2] + .9), '#ff8a30', .45, 2.5)
def works(S, t=0.0, view='town', mode='press'):
    V4.window_wall(S, -4.4, [(-4.4, 4.5, 1.4, 1.8), (4.4, 4.5, 1.4, 1.8)], col='#6a3a2e', frame='#d8d0c0', curtains=None, motes_t=t)
    V4.side_walls(S, '#5a342a'); V4.ceiling(S, 8.8, '#4a3a2e')
    if view == 'alps': _alps_view(S, -6.0)
    else: _town_view(S, -6.0, t)
    def deco():
        for k in range(12):
            for j in range(3): box(S, (-1.2 + j * 1.2 + (k % 2) * .6, .3 + k * .62, -4.18), (.56, .27, .02), ('#4e2c24', '#56302a', '#482820')[(k + j) % 3], .05)
        for x in (-7.82, 7.82):
            for k in range(6): box(S, (x, 1.8 + k * .5, -2.0), (.02, .06, 1.2), '#4a2e1e', .2)
        sign = dict(press='VAN HOUTEN  1828', fry='J.S. FRY & SONS', swiss='D. PETER  VEVEY', conche='R. LINDT  BERN', factory='CHOCOLATE FACTORY')[mode]
        tbox(S, (0, 7.2, -4.15), (2.0, .34, .03), '#ffffff', timg('sgn_' + mode, lambda: _sign_img(sign, (1000, 170), (30, 20, 14), (232, 190, 90), fs=90)), em=.35)
        SX.wall_clock2(S, (5.8, 6.6, -4.18), 0, 4, 20)
    nc(S, deco)
    # bench right: top y 1.25 z -2.3 x .4..3.2
    box(S, (1.8, 1.22, -2.3), (1.4, .04, .5), '#8a5a34', .2)
    for sx in (-1, 1): box(S, (1.8 + sx * 1.3, .6, -2.3), (.06, .6, .45), '#5a3a22', .2)
    if mode in ('fry', 'factory', 'swiss', 'conche'):
        mold(S, (1.0, 1.29, -2.2), 1.0, .1); mold(S, (2.0, 1.29, -2.35), .0 if mode == 'fry' else 1.0, -.05)
        for j in range(4): bar(S, (2.6 + (j % 2) * .1, 1.28 + j * .045, -2.1), 1.0, Ry(.2 * j), '#8a1a2a' if mode != 'swiss' else '#2a5aa8', '#f4e4b0', .6)
    else:
        for j in range(3): V3.amber_bottle(S, (.8 + j * .3, 1.26, -2.45), .9, '#e8d8a0', '#5a3a22')
        S.rs.cvx(V(2.2, 1.34, -2.2), _cyl(.3, .16, 12, .26), M('#c8c8cc', .6))
        S.rs.ell(V(2.2, 1.42, -2.2), V(.24, .07, .24), M('#6a3a22', .7))
    if mode == 'swiss':
        S.rs.cvx(V(3.0, 1.45, -2.4), _cyl(.16, .4, 10, .14), M('#e8e8ec', .4))
        tbox(S, (3.0, 1.45, -2.23), (.12, .1, .01), '#ffffff', timg('milklab', lambda: _sign_img('MILK', (240, 160), (240, 240, 236), (40, 90, 170), fs=70)), em=.1)
    # left: the machine
    if mode == 'press': press(S, (-1.9, 0, -2.6), t)
    elif mode == 'conche': conche(S, (-1.6, 0, -2.4), t)
    else: stove(S, (-1.9, 0, -2.5), t)
    # sacks + crates
    for j, (x, z) in enumerate(((-5.6, -2.6), (-6.3, -1.4), (5.7, -2.8), (6.4, -1.6))):
        S.rs.ell(V(x, .55, z), V(.5, .58, .42), M('#b89a6a', .05), Ry(j))
        if j % 2 == 0: beans(S, (x, 1.05, z), .25, 10, j)
    crate(S, (6.6, 0, -3.6), 6, .1); crate(S, (-6.8, 0, -3.5), 6, -.1)
    V4.floor_clutter(S, -7.2, -5.0, -.6, 1.6, 4, 21); V4.floor_clutter(S, 5.2, 7.2, -.6, 1.6, 4, 22)
    pendant(S, (-1.6, 8.8, -1.2), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a'); pendant(S, (2.0, 8.8, -1.4), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a')
    add_beam(S, (-4.4, 5.0, -4.3), (-1.6, 0, .6), 1.2, 2.2, '#fff0d0', .2)
    add_beam(S, (4.4, 5.0, -4.3), (1.6, 0, .6), 1.2, 2.2, '#fff0d0', .18)
def works_ground(): return V4.rug_ground(('#6a5a4a', '#625244'), ('#5a3a22', '#8a6a3a'), rx=(-3.0, 3.0), rz=(-1.2, 2.4))

# ====================================================================== modern candy shop
def _bars_img(seed=1, w=1400, h=700, rows=5):
    rng = random.Random(seed)
    im = Image.new('RGB', (w, h), (40, 30, 34)); d = ImageDraw.Draw(im)
    pal = [(200, 30, 50), (40, 90, 200), (240, 190, 40), (120, 40, 140), (230, 110, 30), (30, 140, 90), (90, 50, 30), (240, 240, 240)]
    rh = h / rows
    for r in range(rows):
        y0 = int(r * rh + 10); y1 = int((r + 1) * rh - 22)
        x = 8
        while x < w - 60:
            bw = rng.randint(46, 80); c = rng.choice(pal)
            d.rectangle((x, y0, x + bw, y1), fill=c)
            d.rectangle((x + 6, (y0 + y1) // 2 - 10, x + bw - 6, (y0 + y1) // 2 + 10), fill=(250, 240, 220))
            x += bw + 6
        d.rectangle((0, y1 + 4, w, y1 + 20), fill=(120, 80, 50))
    return im
def shop(S, t=0.0):
    V4.window_wall(S, -4.4, [(5.0, 4.0, 1.6, 2.2)], col='#3a2a3a', frame='#e8e2d4', curtains=None, motes_t=t)
    V4.side_walls(S, '#3a2a36'); V4.ceiling(S, 8.6, '#2a2028')
    V4.outside_suburb(S, -6.0, t)
    def deco():
        tbox(S, (-1.8, 4.0, -4.15), (3.6, 2.6, .03), '#ffffff', timg('barwall', _bars_img), em=.12)
        tbox(S, (-1.8, 7.4, -4.15), (1.8, .4, .03), '#ffffff', timg('chocsign', lambda: _sign_img('CHOCOLATE', (1000, 220), (20, 10, 14), (255, 90, 160), fs=150)), em=1.2)
        tbox(S, (-7.82, 4.0, -1.0), (.03, 2.4, 2.2), '#ffffff', timg('barwall2', lambda: _bars_img(5)), R=Ry(PI / 2), faces=('+z',), em=.1)
    nc(S, deco)
    add_light(S, (-1.8, 7.0, -3.2), '#ff6ab0', 1.0, 4.0)
    # counter (top y 1.3, z -1.9..-2.7) with bars + register
    box(S, (2.2, .64, -2.3), (1.6, .64, .45), '#6a2a3a', .25)
    box(S, (2.2, 1.3, -2.3), (1.7, .04, .5), '#b8ab98', .3)
    for j in range(6): bar(S, (1.0 + j * .3, 1.35, -2.0), 1.0, Ry(.3 * (j % 3) - .3), ('#c82a3a', '#2a5ad8', '#e8a020', '#8a2a8a')[j % 4], '#f4e4b0', 1.0)
    S.rs.pbox(V(3.4, 1.55, -2.4), V(.3, .22, .25), M('#2a2a30', .5))
    V4.string_lights(S, (-7.6, 7.6, -4.1), (7.6, 7.6, -4.1), 22, .5, t)
    pendant(S, (2.2, 8.6, -1.8), 1.0, 1.0, '#ffe0b0', 3.4, '#8a1a3a')
    add_beam(S, (5.0, 4.0, -4.3), (2.4, 0, .6), 1.3, 2.4, '#fff0d0', .2)
    SX.plant(S, (-6.6, 0, -.4), 1.6, seed=9)
    V4.floor_clutter(S, 5.6, 7.2, -.8, 1.6, 4, 31)
def shop_ground(): return V4.rug_ground(('#e8e0d8', '#ded6ce'), ('#8a2a4a', '#f0c040'), rx=(-3.0, 3.0), rz=(-1.2, 2.6), tile=True)

# ====================================================================== cacao farm
def cacao_tree(S, x, z, h=4.2, seed=1, t=0.0, pods=True):
    rng = random.Random(seed)
    def f():
        S.rs.cap(V(x, 0, z), V(x, h * .55, z), .18, M('#6a4a32', .1))
        for k in range(3):
            a = rng.uniform(0, 2 * PI)
            S.rs.cap(V(x, h * .5, z), V(x + math.cos(a) * 1.0, h * .75, z + math.sin(a) * .8), .09, M('#6a4a32', .1))
        for k in range(7):
            a = k * 2 * PI / 7; r = rng.uniform(.9, 1.6)
            S.rs.ell(V(x + math.cos(a) * r, h * .82 + rng.uniform(-.3, .5) + .03 * math.sin(t * 2 + k), z + math.sin(a) * r * .8), V(1.0, .6, .9), M(('#2a6a3a', '#357a42', '#2e7040')[k % 3], .1))
    nc(S, f)
    if pods:
        for k in range(5):
            a = k * 1.3 + seed
            pod(S, (x + math.cos(a) * .2, .9 + k * .38, z + math.sin(a) * .2), 1.0, ('#e8a030', '#c85a2a', '#d8c030', '#a8402a')[k % 4], Rz(.2 * math.cos(a)) @ Rx(.2 * math.sin(a)))
def farm(S, t=0.0):
    for k, (x, z) in enumerate(((-4.6, -3.2), (4.4, -3.6), (-7.0, -.4), (7.2, -.8), (-2.2, -7.0), (2.6, -7.6), (-8.4, -6.4), (8.6, -6.0), (0, -11))):
        cacao_tree(S, x, z, 4.4 + (k % 3) * .4, k + 3, t, pods=k < 4)
    for x, z, h, sd in ((-12, -10, 9, 1), (11, -12, 10, 2), (-15, -2, 8, 3), (15, -3, 9, 4)):
        nc(S, lambda x=x, z=z, h=h, sd=sd: V4.palm(S, x, z, h, sd))
    def hut():
        box(S, (-9, 1.4, -14), (2.2, 1.4, 1.8), '#c89a6a', .05)
        V4.gable_roof(S, (-9, 2.8, -14), 2.6, 2.2, 1.6, '#8a7a4a', '#c89a6a')
    nc(S, hut)
    # drying mat with beans (raised table, top y .8 at z -1.8)
    box(S, (0, .78, -2.0), (1.6, .04, .6), '#c8a868', .1)
    for sx in (-1, 1):
        for sz in (-1, 1): S.rs.cap(V(sx * 1.5, 0, -2.0 + sz * .5), V(sx * 1.5, .76, -2.0 + sz * .5), .04, M('#6a4a2e', .1))
    for j in range(3): beans(S, (-1.0 + j * 1.0, .82, -2.0), .45, 26, j + 40, '#6a3a22')
    basket(S, (2.4, 0, -1.6), .45, 50)
    for j in range(4): pod(S, (2.9 + j * .15, .12, -1.0 - j * .1), 1.0, ('#e8a030', '#c85a2a')[j % 2], Rz(PI / 2) @ Ry(j))
def farm_ground():
    g1 = r3.hexc('#7a5a3a'); g2 = r3.hexc('#6e5034'); gr = r3.hexc('#5a8a3a')
    def f(x, z):
        n = _hash(np.floor(x / 1.1), np.floor(z / 1.1), 6.0)
        col = np.where((n < .5)[:, None], g1[None], g2[None])
        col = np.where(((np.abs(x) > 3.5) | (z < -5))[:, None], gr[None] * (.9 + .1 * n)[:, None], col)
        return col.astype(np.float32)
    return f
