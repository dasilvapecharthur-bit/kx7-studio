"""chip_sets.py — Origin Story ep7 (potato chips).  v3-lit sets, same conventions as sets_v3
(y up, floor y=0, people ~3.2 tall facing +z, camera on +z).  Free zone x[-3,3] z[-1.2,2.5] unless noted.
  kitchen53(S,t,fry,salt)   1853 resort kitchen: brick wall, iron stove w/ fire + frying pot, work table (top y 1.2, z -2.2)
  dining53(S,t)             Moon's Lake House dining room: lake windows, white-cloth tables, chandeliers. Table T53 at (2.0,-.6)
  lake_ext(S,t)             exterior: white lake house with veranda + sign, lake, pines (env ALPINE)
  store26(S,t,modern)       country store: barrels of loose chips, counter, shelves; modern=True -> chip-bag aisle
  scudder(S,t)              1926 workshop: tables with wax paper sheets, irons, sealed bags
  road30(S,t,trunk)         1930s country road: black car w/ open trunk full of chip tins, store, poles, fields (env ALPINE)
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e07')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
import sets_v3 as V3
import sets_v4 as V4R
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, tx_brick, tx_stripes, _shade, F_BLACK
from sets_v3 import _cyl, pendant, pine, crate, power_pole
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
ALPINE = V3.ALPINE; WARM_INT = V3.WARM_INT
T53 = (2.0, 0, -.6)            # dining table centre (top y 1.15)
CHIPC = ('#f0c860', '#e8b448', '#f4d478', '#dca040')

# ------------------------------------------------------------------ props
def chip(S, p, s=1.0, seed=0):
    rng = random.Random(seed)
    R = Ry(rng.uniform(0, 6)) @ Rx(rng.uniform(-.6, .6)) @ Rz(rng.uniform(-.6, .6))
    S.rs.ell(V(*p), V(.09, .012, .07) * s, M(CHIPC[seed % 4], .35, .08), R)
def chip_pile(S, p, r=.3, n=24, h=.18, seed=1, s=1.0):
    rng = random.Random(seed)
    for i in range(n):
        a = rng.uniform(0, 2 * PI); d = r * math.sqrt(rng.random())
        y = h * (1 - d / max(r, 1e-3)) * rng.uniform(.3, 1.0)
        chip(S, (p[0] + math.cos(a) * d, p[1] + y + .02, p[2] + math.sin(a) * d), s, seed * 31 + i)
def plate(S, p, s=1.0, chips_=0, seed=2, fries=0):
    O = V(*p)
    S.rs.cvx(O, _cyl(.34 * s, .03 * s, 12, .38 * s), M('#f6f4ee', .5))
    if chips_: chip_pile(S, (p[0], p[1] + .03, p[2]), .26 * s, int(14 * chips_), .14 * s, seed, s)
    if fries:
        rng = random.Random(seed)
        for i in range(9):
            R = Ry(rng.uniform(0, 3.1))
            box(S, O + V(rng.uniform(-.18, .18), .07 + .03 * (i % 3), rng.uniform(-.14, .14)), V(.16, .04, .04) * s, '#e8c070', .3, R=R)
def potato(S, p, s=1.0, seed=0):
    rng = random.Random(seed)
    S.rs.ell(V(*p), V(.14, .1, .11) * s * rng.uniform(.85, 1.15), M('#b88a58', .1), Ry(rng.uniform(0, 3)))
def potato_pile(S, p, n=10, seed=3):
    rng = random.Random(seed)
    for i in range(n):
        potato(S, (p[0] + rng.uniform(-.35, .35), p[1] + .1 + .12 * (i // 5), p[2] + rng.uniform(-.25, .25)), 1.0, seed + i)
def sack(S, p, s=1.0, col='#b8986a'):
    S.rs.cvx(V(*p), cvx.hull([(math.cos(a) * .36 * s, y, math.sin(a) * .3 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (0, .7 * s)] + [(0, .85 * s, 0)]), M(col, .05))
def barrel(S, p, s=1.0, chips_=1.0, seed=1, label=None):
    O = V(*p)
    S.rs.cvx(O, _cyl(.42 * s, .55 * s, 10, .5 * s), M('#8a5a32', .15))
    S.rs.cvx(O + V(0, .55 * s, 0), _cyl(.5 * s, .5 * s, 10, .42 * s), M('#7e5230', .15))
    for y in (.12, .5, .95):
        S.rs.cvx(O + V(0, y * s, 0), _cyl(.47 * s if y == .5 else .45 * s, .05 * s, 10), M('#3a3a40', .5))
    if chips_ > 0: chip_pile(S, (p[0], p[1] + 1.02 * s, p[2]), .36 * s, int(20 * chips_), .16 * s, seed, s * 1.1)
    if label:
        tbox(S, O + V(0, .62 * s, .5 * s), V(.28, .12, .01) * s, '#ffffff', timg('lab_' + label, lambda: _sign_img(label, (256, 110), (236, 224, 196), (60, 30, 20), fs=60)))
def chip_bag(S, p, s=1.0, col='#f0c030', yaw=0.0, txt='CHIPS', R=None):
    R = R if R is not None else Ry(yaw); O = V(*p)
    S.rs.cvx(O, cvx.hull([(sx * .2 * s, y * s, sz * (.06 if y in (0, .56) else .1) * s) for sx in (-1, 1) for sz in (-1, 1) for y in (0, .1, .46, .56)]), M(col, .45, .05), R)
    tbox(S, O + R @ V(0, .3 * s, .1 * s), V(.15, .1, .005) * s, '#ffffff', timg('bag_' + txt + col, lambda: _sign_img(txt, (200, 130), r3hex(col), (200, 30, 30), fs=56)), R=R)
    box(S, O + R @ V(0, .55 * s, 0), V(.21, .015, .065) * s, _shade(col, .75), .3, R=R)
def r3hex(c):
    c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
def wax_bag(S, p, s=1.0, R=None, fill=1.0):
    R = R if R is not None else Ry(0); O = V(*p)
    S.rs.cvx(O, cvx.hull([(sx * .17 * s, y * s, sz * .07 * s) for sx in (-1, 1) for sz in (-1, 1) for y in (0, .5)]), M('#efe6c8', .7, .06), R)
    box(S, O + R @ V(0, .52 * s, 0), V(.17, .03, .02) * s, '#d8cba0', .5, R=R)
    if fill: box(S, O + R @ V(0, .2 * s, .071 * s), V(.12, .14, .003) * s, '#d8b050', .3, R=R)
def iron(S, p, yaw=0.0, hot=1.0):
    R = Ry(yaw); O = V(*p)
    S.rs.cvx(O, cvx.hull([(-.16, 0, -.1), (-.16, 0, .1), (.2, 0, 0), (-.16, .1, -.09), (-.16, .1, .09), (.16, .1, 0)]), M('#2a2a30', .6), R)
    S.rs.cap(O + R @ V(-.1, .2, 0), O + R @ V(.08, .2, 0), .035, M('#5a3a22', .3))
    for x in (-.1, .08): S.rs.cap(O + R @ V(x, .1, 0), O + R @ V(x, .2, 0), .02, M('#2a2a30', .6))
    if hot: S.rs.ell(O + V(0, .005, 0), V(.16, .01, .09), M('#ff6a2a', .2, .5 * hot), R)
def knife(S, p, R):
    box(S, V(*p), V(.16, .005, .025), '#d8dce4', .9, R=R)
    box(S, V(*p) + R @ V(-.22, 0, 0), V(.07, .015, .02), '#3a2416', .3, R=R)
def salt_shaker(S, p, s=1.0):
    S.rs.cvx(V(*p), _cyl(.07 * s, .18 * s, 8, .06 * s), M('#e8eef4', .8, .05))
    S.rs.cvx(V(*p) + V(0, .18 * s, 0), _cyl(.06 * s, .06 * s, 8, .03 * s), M('#c8ccd4', .9))
def salt_fall(S, p, t, k=1.0):
    if k <= 0: return
    for j in range(14):
        ph = (t * 2.2 + j / 14) % 1
        S.rs.ell(V(p[0] + .08 * math.sin(j * 2.3), p[1] - ph * .7, p[2] + .06 * math.cos(j * 1.7)), V(.018, .018, .018), M('#ffffff', .2, .4))
def fry_pot(S, p, t=0.0, s=1.0, bub=1.0):
    O = V(*p)
    S.rs.cvx(O, _cyl(.45 * s, .45 * s, 12, .5 * s), M('#1e1e22', .5))
    S.rs.cvx(O + V(0, .4 * s, 0), _cyl(.46 * s, .03 * s, 12), M('#d8a030', .7, .25))
    for sx in (-1, 1): box(S, O + V(sx * .55 * s, .38 * s, 0), V(.08, .03, .05) * s, '#1e1e22', .4)
    if bub:
        for j in range(8):
            ph = (t * 3 + j / 8) % 1
            a = j * 2.4
            S.rs.ell(O + V(math.cos(a) * .3 * s, (.44 + .04 * ph) * s, math.sin(a) * .3 * s), V(.04, .03, .04) * s * (.5 + ph), M('#ffe8a0', .6, .2))
        for j in range(4):
            ph = (t * .7 + j / 4) % 1
            S.rs.ell(O + V(math.sin(j * 1.9 + t) * .15, (.7 + ph * 1.3) * s, .1 * math.cos(j)), V(.17, .13, .17) * s * (.6 + ph), M('#f4f0ea', .05, .2 * (1 - ph)))
def candle(S, p, t=0.0):
    O = V(*p)
    S.rs.cvx(O, _cyl(.07, .04, 8), M('#c8a050', .8))
    S.rs.cvx(O + V(0, .04, 0), _cyl(.03, .25, 6), M('#f6f0e0', .2))
    fl = .8 + .2 * math.sin(t * 17 + p[0] * 5)
    S.rs.ell(O + V(0, .33, 0), V(.025, .05, .025), M('#ffd070', .1, 1.8 * fl))
    add_light(S, O + V(0, .4, .1), '#ffb860', .6 * fl, 1.6)
def oil_lamp(S, p, t=0.0, drop=1.4):
    O = V(*p)
    nc(S, lambda: S.rs.cap(O, O - V(0, drop, 0), .012, M('#2a2018', .3)))
    q = O - V(0, drop, 0)
    S.rs.cvx(q - V(0, .4, 0), _cyl(.16, .4, 8, .12), M('#fff0c8', .3, 1.1 + .1 * math.sin(t * 11)))
    S.rs.cvx(q - V(0, .48, 0), _cyl(.2, .08, 8), M('#8a6a3a', .7))
    add_light(S, q - V(0, .5, .2), '#ffc070', 1.5, 3.6)
    add_beam(S, q - V(0, .45, 0), V(q[0], 0, q[2]), .25, 1.6, '#ffc888', .3)
def car30(S, p, yaw=0.0, col='#18181e', trunk=0.0, load=True):
    """1930s sedan, length along local x (front +x); trunk at -x opens upward"""
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ V(x, y, z)
    box(S, P(.2, .7, 0), V(1.5, .28, .62), col, .6, R=R)                       # body
    box(S, P(1.15, .98, 0), V(.55, .2, .42), col, .6, R=R)                     # hood
    box(S, P(1.72, .9, 0), V(.04, .3, .38), '#b8bcc4', .9, R=R)                # grille
    box(S, P(-.15, 1.32, 0), V(.75, .36, .6), col, .6, R=R)                    # cabin
    box(S, P(-.15, 1.36, 0), V(.7, .22, .615), '#2a3a50', .9, R=R)             # windows
    box(S, P(.62, 1.36, 0), V(.03, .24, .56), '#2a3a50', .9, R=R)
    for sx, sz in ((1.15, 1), (1.15, -1), (-.9, 1), (-.9, -1)):
        S.rs.cvx(P(sx, .38, sz * .55), cvx.hull([(math.cos(a) * .38, math.sin(a) * .38, zz) for a in np.linspace(0, 2 * PI, 11)[:-1] for zz in (-.13, .13)]), M('#141416', .3), R)
        S.rs.cvx(P(sx, .38, sz * .69), _cyl(.16, .02, 8), M('#c8ccd4', .8), R @ Rx(PI / 2))
        box(S, P(sx, .78, sz * .6), V(.45, .06, .16), col, .6, R=R)            # fenders
    for sz in (-1, 1): S.rs.ell(P(1.72, 1.08, sz * .45), V(.06, .13, .13), M('#fff4d0', .4, .5), R)
    box(S, P(-1.32, .98, 0), V(.32, .26, .55), col, .6, R=R)                   # trunk body
    if trunk > 0:
        a = trunk * 1.6
        box(S, P(-1.32, 1.24, 0) + R @ Rz(-a) @ V(-.32, .0, 0) + R @ V(.32 - .0, 0, 0) * 0, V(.33, .03, .56), col, .6, R=R @ Rz(a))
        if load:
            for j in range(6):
                chip_bag(S, P(-1.5 + (j % 3) * .2, 1.05, -.3 + (j // 3) * .45), .7, ('#f0c030', '#e8e0c8')[j % 2], R=R @ Ry(PI / 2))
    else:
        box(S, P(-1.32, 1.26, 0), V(.33, .03, .56), col, .6, R=R)

# ------------------------------------------------------------------ shells
def _room(S, wall=('#5a3a2a', '#4e3222'), wains='#3a2a1e', ceil='#2a2018', brick=False):
    def f():
        if brick: S.rs.box(V(0, 4.5, -4.4), V(8, 4.5, .2), mat('#7a4a32', .05, 0, tx_brick, dict(mortar='#4a2e20')))
        else: S.rs.box(V(0, 4.5, -4.4), V(8, 4.5, .2), mat(wall[0], .05, 0, tx_stripes, dict(cols=list(wall), w=.35)))
        box(S, (0, .7, -4.15), (8, .7, .05), wains, .15)
        for x in (-8, 8): box(S, (x, 4.5, 0), (.2, 4.5, 5), _shade(wall[0], .9), .05)
        box(S, (0, 9.0, 0), (8, .2, 5), ceil, .05)
        for x in (-5.5, -1.8, 1.8, 5.5): box(S, (x, 8.6, 0), (.15, .25, 5), '#3a2a1e', .1)
    nc(S, f)
def _window_left(S, z=-1.0):
    def f():
        box(S, (-7.85, 4.4, z), (.05, 1.6, 1.5), '#fff4d8', .1, em=1.2)
        for d in (-.75, .75): box(S, (-7.8, 4.4, z + d), (.06, 1.6, .05), '#3a2a1e', .3)
        box(S, (-7.8, 4.4, z), (.06, .05, 1.5), '#3a2a1e', .3)
    nc(S, f)
    add_beam(S, (-7.8, 4.6, z), (-1.0, 0.0, 1.0), 1.4, 2.2, '#ffe2a8', .26)
    add_light(S, (-6.0, 3.0, z + .5), '#ffe8c0', 1.3, 4.5)
def wood_floor(c1='#6a4a32', c2='#5e4028', patch=True):
    a = r3.hexc(c1); b = r3.hexc(c2); seam = r3.hexc('#3a2618')
    def f(x, z):
        iz = np.floor(z / .45); off = _hash(iz, 1.0, 2.0) * 3
        ix = np.floor((x + off) / 2.2)
        col = np.where((((ix + iz) % 2) == 0)[:, None], a[None], b[None]) * (.88 + .2 * _hash(ix, iz, 5.0))[:, None]
        col = np.where(((z - iz * .45) < .03)[:, None], seam[None], col)
        if patch:
            g = np.exp(-((x + 1.0) ** 2 / 5 + (z - 1.0) ** 2 / 3)) * .3
            col = col * (1 + g[:, None] * r3.hexc('#ffd8a0')[None])
        return col.astype(np.float32)
    return f

# ------------------------------------------------------------------ 1. kitchen 1853
def kitchen53(S, t=0.0, fry=1.0, salt=0.0, potatoes=True):
    _room(S, brick=True, ceil='#241a12')
    def back():
        for sx in (-5.0, 5.0):
            for k in range(3):
                y = 2.2 + k * 1.0
                box(S, (sx, y, -4.0), (1.9, .04, .3), '#5a3a22', .2)
                for j in range(6):
                    S.rs.cvx(V(sx - 1.6 + j * .62, y + .04, -3.95), _cyl(.17, .28, 8, .14), M(('#c87a3a', '#e8e0d0', '#6a7a8a')[(j + k) % 3], .5))
        for j, x in enumerate((-2.6, -2.0, -1.4, 1.4, 2.0, 2.6)):      # copper pans on the wall
            S.rs.cvx(V(x, 5.3 + .2 * (j % 2), -4.12), _cyl(.28, .06, 10), M('#c8783a', .8, .05), Rx(PI / 2))
        SX.wall_clock2(S, (0, 7.0, -4.17), 0, 7, 15)
    nc(S, back)
    # iron stove with fire (centre back)
    box(S, (0, 1.0, -3.4), (1.6, 1.0, .7), '#24242a', .5)
    box(S, (0, 2.02, -3.4), (1.65, .04, .74), '#3a3a40', .6)
    fl = .85 + .15 * math.sin(t * 13) * math.sin(t * 7.3)
    box(S, (-.7, .7, -2.68), (.45, .3, .02), '#ff7a20', .2, em=1.6 * fl)
    box(S, (.7, .7, -2.68), (.45, .3, .02), '#ff7a20', .2, em=1.4 * fl)
    add_light(S, (0, 1.0, -2.2), '#ff8a3a', 1.6 * fl, 3.2)
    nc(S, lambda: S.rs.cap(V(.9, 2.05, -3.8), V(.9, 9, -3.8), .18, M('#2a2a30', .4)))
    fry_pot(S, (-.5, 2.06, -3.35), t, 1.0, fry)
    S.rs.cvx(V(.8, 2.06, -3.3), _cyl(.32, .35, 10, .34), M('#5a5a62', .7))
    # work table
    box(S, (0, 1.2, -2.0), (3.2, .06, .5), '#8a6440', .25)
    for x in (-3.0, 3.0):
        for z in (-2.4, -1.6): box(S, (x, .6, z), (.06, .6, .06), '#3a2a1e', .3)
    box(S, (-1.6, 1.29, -1.95), (.55, .03, .35), '#b88a5a', .2)           # cutting board
    knife(S, (-1.5, 1.33, -1.9), Ry(.3))
    if potatoes: potato_pile(S, (-2.5, 1.26, -2.0), 9)
    plate(S, (1.6, 1.27, -1.9), 1.0, 0)
    salt_shaker(S, (2.5, 1.26, -2.0), 1.3)
    sack(S, (-5.2, 0, -1.6), 1.2); sack(S, (-4.4, 0, -2.4), 1.0, '#a8885a')
    potato_pile(S, (-4.8, 0, -.8), 8, 9)
    crate(S, (5.2, 0, -1.6), 0, .3, '#8a5a32')
    oil_lamp(S, (-1.8, 8.8, -1.4), t, 4.2); oil_lamp(S, (1.9, 8.8, -1.4), t + 1, 4.2)
    _window_left(S)
    if salt: salt_fall(S, (2.5, 2.4, -1.9), t, salt)

# ------------------------------------------------------------------ 2. dining room 1853
def _lake_view():
    W_, H_ = 1600, 900
    im = Image.new('RGB', (W_, H_)); d = ImageDraw.Draw(im)
    for y in range(H_):
        k = y / H_
        d.line((0, y, W_, y), fill=tuple(int(a + (b - a) * k) for a, b in zip((70, 140, 230), (240, 220, 190))))
    rng = random.Random(4)
    d.polygon([(0, 520), (300, 430), (600, 470), (900, 410), (1250, 460), (1600, 420), (1600, 560), (0, 560)], fill='#3a6a5a')
    for k in range(90):
        x = rng.uniform(0, W_); y = rng.uniform(470, 560); s = rng.uniform(18, 40)
        d.polygon([(x - s * .45, y + s), (x, y - s), (x + s * .45, y + s)], fill=rng.choice(('#24583c', '#1e4a34', '#2a6a46')))
    d.rectangle((0, 560, W_, H_), fill='#4a8ab8')
    for k in range(40):
        y = rng.uniform(580, 880); x = rng.uniform(0, W_)
        d.line((x, y, x + rng.uniform(40, 140), y), fill='#a8d0e8', width=3)
    return im
def dining53(S, t=0.0, guests=False):
    _room(S, wall=('#2e4a3e', '#284236'), wains='#3a2416', ceil='#2a2018')
    def back():
        tbox(S, (0, 4.6, -30), (24, 13, .1), '#ffffff', timg('lake_view', _lake_view), em=.75)
    nc(S, back)
    def frames():
        for x in (-4.8, 0, 4.8):                     # tall window openings cut visually with dark frames
            for sx in (-1, 1): box(S, (x + sx * 1.25, 4.4, -4.15), (.12, 2.6, .12), '#e8e0d0', .3)
            box(S, (x, 7.05, -4.15), (1.37, .12, .12), '#e8e0d0', .3); box(S, (x, 1.75, -4.15), (1.37, .1, .14), '#e8e0d0', .3)
            box(S, (x, 4.4, -4.15), (.04, 2.6, .08), '#e8e0d0', .3); box(S, (x, 4.4, -4.15), (1.25, .04, .08), '#e8e0d0', .3)
        for x in (-2.4, 2.4): box(S, (x, 4.4, -4.25), (1.0, 2.9, .05), '#2e4a3e', .05)
        for sx in (-1, 1): SX.framed(S, (sx * 2.4, 5.0, -4.15), timg('paint53', _painting), .55, .4, frame='#a07a3a', em=.12)
    nc(S, frames)
    S.look = 'warm'
    # window cut: punch the wall by drawing bright planes in front (the backdrop shows through these 'glass' panes)
    def glass():
        for x in (-4.8, 0, 4.8):
            tbox(S, (x, 4.4, -4.18), (1.25, 2.6, .01), '#ffffff', timg('lakepane%d' % int(x), lambda x=x: _lake_view().crop((int(600 + x * 60), 200, int(1000 + x * 60), 900))), em=.8)
    nc(S, glass)
    add_beam(S, (0, 6.0, -4.1), (.8, 0, .5), 1.4, 2.6, '#fff0d0', .2)
    def table(c, plate_=True):
        box(S, (c[0], 1.1, c[2]), (.85, .05, .65), '#f4f2ea', .15)
        box(S, (c[0], .75, c[2]), (.86, .35, .66), '#ece8dc', .1)
        candle(S, (c[0] - .3, 1.15, c[2] - .2), t)
        if plate_: plate(S, (c[0] + .15, 1.16, c[2] + .1), .9, 0)
    for c in ((-5.0, 0, -2.2), (5.2, 0, -2.4), (-2.2, 0, -3.0)): table(c)
    table(T53, False)
    for c in ((-5.2, 0, -2.2),): pass
    pendant(S, (-2.8, 8.8, -1.5), 1.0, .8, '#ffd9a0', 3.8, '#c8a050'); pendant(S, (2.8, 8.8, -1.0), 1.0, .8, '#ffd9a0', 3.8, '#c8a050')
    SX.plant(S, (-6.5, 0, -3.4), 1.6, seed=3); SX.plant(S, (6.6, 0, -3.4), 1.5, seed=4)
    if guests:
        SX.customer(S, (-5.0, 0, -1.4), PI, '#5a3a6a', sit=False, t=t)
def _painting():
    im = Image.new('RGB', (300, 220), '#3a5a6a'); d = ImageDraw.Draw(im)
    d.rectangle((0, 140, 300, 220), fill='#4a7a9a'); d.polygon([(0, 140), (90, 70), (170, 140)], fill='#2a4a3a'); d.polygon([(120, 140), (220, 60), (300, 140)], fill='#34584a')
    d.ellipse((220, 20, 260, 60), fill='#f0d8a0'); return im
def dining_floor(): return wood_floor('#5a3a26', '#4e321e', False)

# ------------------------------------------------------------------ 3. lake house exterior
def lake_ext(S, t=0.0, crowd=0, sign="MOON'S LAKE HOUSE"):
    O = V(-2.0, 0, -9.5)
    def house():
        box(S, O + V(0, 2.4, 0), V(5.2, 2.4, 2.2), '#ece6d8', .05)
        box(S, O + V(0, 6.2, 0), V(5.2, 1.4, 2.2), '#e4ded0', .05)
        V4R.gable_roof(S, tuple(O + V(0, 7.6, 0)), 5.2, 2.2, 2.4, '#3a5a4a', '#e4ded0')
        box(S, O + V(0, 4.9, 2.9), V(5.5, .1, .8), '#5a4a3a', .1)                       # veranda roof
        for k in range(8): S.rs.cap(O + V(-5.0 + k * 1.43, 0, 3.55), O + V(-5.0 + k * 1.43, 4.85, 3.55), .09, M('#f4f0e6', .2))
        box(S, O + V(0, .35, 2.9), V(5.5, .35, .8), '#6a5a4a', .1)
        for k in range(9): box(S, O + V(-4.6 + k * 1.15, 1.2, 3.55), V(.04, .5, .04), '#f4f0e6', .1)
        box(S, O + V(0, 1.72, 3.55), V(5.4, .05, .05), '#f4f0e6', .1)
        for x in (-3.6, -1.2, 1.2, 3.6):
            for y in (2.6, 6.2): box(S, O + V(x, y, 2.22), V(.45, .7, .03), '#ffe2a0', .3, em=.5)
        tbox(S, O + V(0, 5.6, 3.7), V(2.6, .45, .05), '#ffffff', timg('sign_' + sign, lambda: _sign_img(sign, (900, 160), (40, 60, 50), (240, 220, 160), fs=90)))
    nc(S, house)
    for x, z, h in ((-9.5, -6, 6.5), (-11, -10, 7.5), (6.5, -6.5, 6.0), (8.5, -10, 7.0), (-7.5, -2.0, 5.0), (7.2, -1.5, 5.2)): pine(S, x, z, h, int(x * 7 + z), '#2a6a46')
    def forest():
        rng = random.Random(5)
        for k in range(40):
            x = rng.uniform(-45, 45); z = rng.uniform(-60, -30)
            pine(S, x, z, rng.uniform(5, 9), k, ('#24583c', '#2a6a46', '#1e4a34')[k % 3])
    nc(S, forest)
    SX.fence_wood(S, -9, 9, -4.6, 1.0)
    for x in (-2.4, 2.6): S.rs.cap(V(x, 0, -4.0), V(x, 3.4, -4.0), .06, M('#2a2a2a', .4))
    for x in (-2.4, 2.6): S.rs.ell(V(x, 3.5, -4.0), V(.18, .25, .18), M('#ffe0a0', .3, .7))
def lake_ground():
    g1 = r3.hexc('#5aa84a'); g2 = r3.hexc('#4c9a40'); path = r3.hexc('#c8b48a'); w1 = r3.hexc('#3a7ab0'); w2 = r3.hexc('#5a9ac8')
    def f(x, z):
        n = _hash(np.floor(x / 1.3), np.floor(z / 1.3), 4.0)
        col = np.where((n < .5)[:, None], g1[None], g2[None]) * (.9 + .2 * _hash(np.floor(x * 2), np.floor(z * 2), 2.0))[:, None]
        pw = (np.abs(x) < 1.3) & (z > -6.5)
        col = np.where(pw[:, None], path[None] * (.9 + .15 * n)[:, None], col)
        water = (z < -24) | ((x > 9) & (z < -12))
        wc = np.where((_hash(np.floor(x * 1.5), np.floor(z * 4), 7.0) < .15)[:, None], w2[None], w1[None])
        return np.where(water[:, None], wc, col).astype(np.float32)
    return f

# ------------------------------------------------------------------ 4. country store
def store26(S, t=0.0, modern=False, barrels=True, stale=0.0):
    _room(S, wall=('#3e3228', '#382c22'), wains='#2a1e16')
    def shelves():
        for sx in (-4.6, 4.6):
            for k in range(4):
                y = 1.7 + k * .9
                box(S, (sx, y, -4.0), (2.4, .04, .32), '#5a3a22', .2)
                for j in range(9):
                    if modern:
                        chip_bag(S, (sx - 2.1 + j * .52, y + .04, -3.95), .85, ('#f0c030', '#d83a2a', '#2a8ad8', '#3aa84a')[(j + k) % 4])
                    else:
                        S.rs.cvx(V(sx - 2.1 + j * .52, y + .04, -3.95), _cyl(.16, .34, 8), M(('#c8402a', '#e8d8a0', '#3a6a8a', '#a8743a')[(j + k) % 4], .4))
        tbox(S, (0, 6.6, -4.15), (2.4, .45, .05), '#ffffff', timg('store_sign' + str(modern), lambda: _sign_img('SUPERMARKET' if modern else 'GENERAL STORE', (900, 170), (40, 50, 70) if modern else (90, 40, 30), (255, 220, 120), fs=90)))
    nc(S, shelves)
    # counter + register
    box(S, (0, .7, -2.6), (2.6, .7, .45), '#6a4428', .2)
    box(S, (0, 1.43, -2.6), (2.7, .04, .5), '#4a2e1c', .3)
    if not modern:
        box(S, (1.6, 1.75, -2.7), (.35, .3, .3), '#b8943a', .8)
        box(S, (1.6, 2.12, -2.75), (.3, .08, .2), '#e8e0c8', .5)
        S.rs.cvx(V(-1.2, 1.47, -2.6), _cyl(.25, .5, 10, .2), M('#c8e0e8', .9, .08))
    else:
        for j in range(5): chip_bag(S, (-1.8 + j * .5, 1.47, -2.6), .8, ('#f0c030', '#d83a2a', '#2a8ad8')[j % 3])
    if barrels and not modern:
        for (x, z, sd) in ((-2.4, -.9, 1), (2.5, -1.1, 2), (-4.6, -1.6, 3)):
            barrel(S, (x, 0, z), 1.0, 1.0, sd, 'CHIPS' if sd < 3 else None)
        if stale:   # flies over stale chips
            for j in range(4):
                a = t * (5 + j) + j
                S.rs.ell(V(-2.4 + .4 * math.cos(a), 1.6 + .25 * math.sin(a * 1.3), -.9 + .3 * math.sin(a)), V(.03, .03, .03), M('#101014', .3))
    pendant(S, (-1.8, 8.8, -1.2), 1.0, 1.0, drop=4.0, shade='#2a3a2a'); pendant(S, (1.9, 8.8, -1.2), 1.0, 1.0, drop=4.0, shade='#2a3a2a')
    _window_left(S)

# ------------------------------------------------------------------ 5. Scudder workshop 1926
def scudder(S, t=0.0, bags=1.0):
    _room(S, wall=('#4a5a5a', '#425252'), wains='#2a3a3a', ceil='#2a2a26')
    def back():
        for sx in (-4.6, 4.6):
            for k in range(3):
                y = 2.0 + k * 1.0
                box(S, (sx, y, -4.0), (2.2, .04, .32), '#5a3a22', .2)
                for j in range(8):
                    wax_bag(S, (sx - 1.9 + j * .55, y + .04, -3.95), .9)
        tbox(S, (0, 6.4, -4.15), (2.0, .5, .05), '#ffffff', timg('scud_sign', lambda: _sign_img('POTATO CHIPS', (800, 200), (240, 230, 200), (140, 40, 30), fs=100, sub='CALIFORNIA 1926', subcol=(60, 60, 60))))
        SX.wall_clock2(S, (3.0, 6.9, -4.17), 0, 9, 5)
    nc(S, back)
    for zc in (-2.2,):
        box(S, (0, 1.2, zc), (3.2, .06, .5), '#8a6a48', .25)
        for x in (-3.0, 3.0):
            for z in (zc - .4, zc + .4): box(S, (x, .6, z), (.06, .6, .06), '#3a2a1e', .3)
        for j in range(4): box(S, (-2.4 + j * .55, 1.27, zc + .05), (.22, .005, .3), '#f4ecd0', .6, R=Ry(.1 * j))     # wax sheets
        iron(S, (-.2, 1.26, zc), .3)
        if bags:
            for j in range(5): wax_bag(S, (.6 + j * .45, 1.26, zc - .1), 1.0)
        chip_pile(S, (2.8, 1.27, zc), .3, 16, .16, 5)
    crate(S, (-5.2, 0, -1.4), 0, .2, '#8a5a32'); crate(S, (-5.2, .4, -1.4), 0, .1, '#8a5a32')
    barrel(S, (5.0, 0, -1.4), 1.0, 1.0, 7)
    pendant(S, (-1.6, 8.8, -1.4), 1.0, 1.0, drop=4.0); pendant(S, (1.8, 8.8, -1.4), 1.0, 1.0, drop=4.0)
    _window_left(S)

# ------------------------------------------------------------------ 6. 1930s country road
def road30(S, t=0.0, trunk=1.0, car=True):
    def bg():
        rng = random.Random(6)
        for k in range(30):
            x = rng.uniform(-50, 50); z = rng.uniform(-60, -25)
            pine(S, x, z, rng.uniform(4, 8), k, ('#3a6a3a', '#2a5a3a')[k % 2])
        # store with sign
        O = V(4.5, 0, -9.0)
        box(S, O + V(0, 2.2, 0), V(3.2, 2.2, 1.8), '#b85a3a', .05)
        box(S, O + V(0, 4.6, 0), V(3.4, .2, 2.0), '#4a3a2a', .1)
        tbox(S, O + V(0, 3.6, 1.82), V(2.4, .45, .03), '#ffffff', timg('groc30', lambda: _sign_img('GROCERY', (700, 140), (240, 230, 200), (40, 40, 40), fs=90)))
        box(S, O + V(-.8, 1.3, 1.82), V(.5, 1.3, .02), '#3a2a1e', .2); box(S, O + V(1.4, 1.6, 1.82), V(.8, .6, .02), '#ffe0a0', .3, em=.4)
    nc(S, bg)
    for x in (-8.0, 8.5): power_pole(S, x, -5.0, 7.0)
    SX.fence_wood(S, -10, 1.0, -4.6, 1.0)
    if car: car30(S, (.4, 0, -1.9), 0.0, '#18181e', trunk)
def road_ground():
    g1 = r3.hexc('#7aa84a'); g2 = r3.hexc('#6a9a40'); dirt = r3.hexc('#b89a6a'); wheat = r3.hexc('#d8b860')
    def f(x, z):
        n = _hash(np.floor(x / 1.3), np.floor(z / 1.3), 4.0)
        col = np.where((n < .5)[:, None], g1[None], g2[None])
        col = np.where(((z < -12) & ((np.floor(x / 6) % 2) == 0))[:, None], wheat[None] * (.9 + .1 * n)[:, None], col)
        rd = (z > -3.6) & (z < -.2)
        col = np.where(rd[:, None], dirt[None] * (.88 + .15 * _hash(np.floor(x * 3), np.floor(z * 3), 1.0))[:, None], col)
        return col.astype(np.float32)
    return f

CAMS7 = {
    'kitchen53': dict(main=((0, 2.8, 8.0), (0, 2.4, -2), 42), stove=((1.6, 3.2, 2.6), (-.4, 2.2, -3.3), 46), wide=((3.0, 4.6, 11.5), (0, 3.0, -3), 50)),
    'dining53': dict(main=((0, 2.8, 8.0), (0, 2.5, -2), 42), wide=((-3.0, 4.4, 11.5), (0, 3.2, -3), 50)),
    'lake_ext': dict(main=((0, 2.6, 9.0), (0, 3.4, -6), 46), wide=((2.0, 4.6, 16.0), (-1.0, 4.4, -9), 52)),
    'store26': dict(main=((0, 2.8, 8.0), (0, 2.4, -2), 42), wide=((3.0, 4.6, 11.5), (0, 3.0, -3), 50)),
    'scudder': dict(main=((0, 2.8, 8.0), (0, 2.4, -2), 42), bench=((1.8, 2.8, 2.6), (0, 1.4, -2.2), 46), wide=((3.0, 4.6, 11.5), (0, 3.0, -3), 50)),
    'road30': dict(main=((0, 2.6, 9.0), (0, 2.6, -3), 44), wide=((3.0, 4.2, 14.0), (0, 3.0, -5), 50)),
}
