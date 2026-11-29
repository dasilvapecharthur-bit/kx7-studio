"""mcd_sets.py — Origin Story ep4 (How was McDonald's created?) sets + props, same low-poly style as sets_c2.
y up, floor y=0, seen from +z. Background pieces no_cast (nc). Plain text only, generic arches (no logo).
  stand(S, t, name="McDONALD'S", sub='HAMBURGERS 15c', arches=0, crowd=0, lit=1, dark=0, closed=0)
        ground stand_g()  env DUSK or NIGHT_STREET. Building front z=-4 (x[-4.2,4.2]), serving windows y[1.4,3.4],
        roof sign y~5.6, arches at x=+-5.2 (arches=1). Free zone x[-3,3] z[-2,2.5]. Road z>2.6.
  kitchen(S, t, grill=1, mixers=1)  ground kitchen_g()  env WARM_INT. back wall z=-4.4, steel counter z=-1.9 top y=1.45
        grill x[-3.2,-.8], fries x[.1,1.3], shake mixers x[2,3.4]. Free zone x[-3,3] z[-1,2.5]
  court(S, t, chalk=1.0)  ground court_g(chalk)  env DUSK. Green tennis court, chalk kitchen drawn on it z[-3,1], net z=-5
Props: burger(S,p,s), bag(S,p,s), multimixer(S,p,t,s,run), plate(S,p,s), shard(S,p,R)
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e04')
from c2lib import *
import c2lib as CL
import r3
import sets_c2 as SX
import coke_sets as CK
from sets_c2 import box, tbox, timg, nc, mat, _hash, tx_stripes, tx_check
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
DUSK = CK.DUSK
RED = '#d8282a'; YELA = '#f6c21a'; CREAM = '#f6f0e4'; STEEL = '#b8bcc8'

def scene4(cam, env, roll=0.0, shake=0.0, lt=0.0):
    return CK.scene3(cam, env, roll=roll, shake=shake, lt=lt)

# ---------------------------------------------------------------- props
def burger(S, p, s=1.0, R=None):
    O = V(*p); R = R if R is not None else Ry(0)
    S.rs.ell(O + R @ V(0, .04 * s, 0), V(.2, .05, .2) * s, M('#d8923a', .3), R)
    S.rs.ell(O + R @ V(0, .1 * s, 0), V(.21, .04, .21) * s, M('#5a2e18', .3), R)
    S.rs.ell(O + R @ V(0, .13 * s, 0), V(.22, .012, .22) * s, M('#f4c430', .3), R)
    S.rs.ell(O + R @ V(0, .19 * s, 0), V(.2, .08, .2) * s, M('#e0a048', .3), R)
    for k in range(4):
        a = k * 1.6
        S.rs.ell(O + R @ V(math.cos(a) * .09 * s, .26 * s, math.sin(a) * .09 * s), V(.015, .006, .01) * s, M('#f4ecd8', .2), R)
def bag(S, p, s=1.0, yaw=0.0):
    O = V(*p); R = Ry(yaw)
    box(S, O + V(0, .22 * s, 0), V(.16, .22, .1) * s, '#d8c49a', .15, R=R)
    box(S, O + R @ V(0, .26 * s, .101 * s), V(.07, .05, .002) * s, RED, .2, R=R)
def plate(S, p, s=1.0):
    S.rs.cvx(V(*p), CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 11)[:-1] for (r, y) in ((.14, 0), (.24, .04))]), M('#f4f2ee', .5))
def shard(S, p, R, s=1.0):
    S.rs.cvx(V(*p), CL.cvx.hull([(0, 0, 0), (.14 * s, 0, .03 * s), (.05 * s, 0, .12 * s), (.06 * s, .02 * s, .05 * s)]), M('#f4f2ee', .5), R)
def multimixer(S, p, t=0.0, s=1.0, run=1.0, n=5):
    O = V(*p)
    box(S, O + V(0, .04 * s, 0), V(.22 * n * .5 + .1, .04, .2) * s, '#d8dce4', .8)
    S.rs.cap(O + V(0, 0, -.14 * s), O + V(0, .85 * s, -.14 * s), .06 * s, M('#9aa0b0', .8))
    box(S, O + V(0, .9 * s, -.02 * s), V(.22 * n * .5 + .08, .08, .16) * s, '#46a0d8', .5)
    for j in range(n):
        x = (j - (n - 1) / 2) * .22 * s
        S.rs.cap(O + V(x, .82 * s, 0), O + V(x, .45 * s, 0), .012 * s, M(STEEL, .9))
        S.rs.cvx(O + V(x, .08 * s, 0), CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 8)[:-1] for (r, y) in ((.06, 0), (.085, .4))]), M('#e4e8f0', .9))
        if run: S.rs.ell(O + V(x, .5 * s, 0), V(.05, .02, .05) * s * (1 + .3 * math.sin(t * 40 + j)), M('#f8e8f0', .3))
def grill_top(S, p, t=0.0, w=1.2, n=6):
    O = V(*p)
    box(S, O + V(0, .02, 0), V(w, .02, .45), '#2a2a30', .7)
    rng = random.Random(2)
    for j in range(n):
        x = -w + .25 + j * (2 * w - .5) / max(n - 1, 1); z = rng.uniform(-.2, .2)
        S.rs.ell(O + V(x, .07, z), V(.14, .03, .14), M('#5a2e18', .3))
        ph = (t * .8 + j * .37) % 1
        S.rs.ell(O + V(x + .05 * math.sin(t + j), .25 + ph * 1.0, z), V(.1, .08, .1) * (.6 + ph), M('#eee8e8', .1, .22 * (1 - ph)))

# ---------------------------------------------------------------- the drive-in / walk-up stand
def _menu9():
    im = Image.new('RGB', (600, 700), (250, 246, 236)); d = ImageDraw.Draw(im)
    f = SX.fnt(SX.F_BLACK, 52); f2 = SX.fnt(SX.F_BLACK, 34)
    d.rectangle((0, 0, 600, 100), fill=(216, 40, 42)); d.text((300, 50), 'MENU', font=f, fill=(255, 255, 255), anchor='mm')
    rows = [('HAMBURGER', '15c'), ('CHEESEBURGER', '19c'), ('FRIES', '10c'), ('SHAKE', '20c'), ('COFFEE', '10c'), ('MILK', '10c'), ('ROOT BEER', '10c'), ('ORANGE', '10c'), ('POP', '10c')]
    for i, (a, b) in enumerate(rows):
        y = 140 + i * 62
        d.text((40, y), a, font=f2, fill=(40, 30, 30), anchor='lm'); d.text((560, y), b, font=f2, fill=(216, 40, 42), anchor='rm')
    return im
def stand(S, t=0.0, name="McDONALD'S", sub='HAMBURGERS 15c', arches=0, crowd=0, lit=1.0, closed=0, x0=0.0, bbq=False, sky_city=False):
    X = x0
    def shell():
        # back wall + side walls in red/white stripes
        S.rs.box(V(X, 2.2, -4.6), V(4.3, 2.2, .5), mat('#ffffff', .15, 0, tx_stripes, dict(cols=[CREAM, RED], w=.55)))
        box(S, (X, 4.5, -4.3), (4.6, .12, 1.0), '#f0ece0', .2)
        S.rs.box(V(X, 4.9, -4.5), V(4.0, .3, .6), M('#c82022', .3))
        # serving windows (warm lit interior) + mullions
        box(S, (X, 2.45, -4.08), (3.6, .95, .04), '#ffd890', .1, em=.95 * lit)
        for d in range(-3, 4): box(S, (X + d * 1.2, 2.45, -4.02), (.06, .97, .05), '#c8ccd4', .7)
        box(S, (X, 1.42, -3.75), (3.8, .05, .35), STEEL, .8)                         # counter ledge
        box(S, (X, .7, -4.05), (4.0, .7, .08), CREAM, .2)
        # roof sign
        tbox(S, (X, 5.75, -4.3), (2.9, .55, .08), '#ffffff', timg('sign_' + name, lambda: SX._sign_img(name, (1100, 210), (216, 40, 42), (255, 240, 200), fs=150, border=(246, 194, 26))), em=.55 * lit)
        for sx in (-1, 1): S.rs.cap(V(X + sx * 2.2, 4.9, -4.3), V(X + sx * 2.2, 5.3, -4.3), .05, M('#3a3a40', .5))
        if sub:
            tbox(S, (X + 3.3, 3.95, -3.85), (.9, .38, .05), '#ffffff', timg('sub_' + sub, lambda: SX._sign_img(sub, (600, 250), (250, 246, 236), (216, 40, 42), fs=86, border=(216, 40, 42))), em=.35 * lit)
        if closed:
            tbox(S, (X, 2.5, -3.95), (1.3, .45, .04), '#ffffff', timg('closed', lambda: SX._sign_img('CLOSED', (600, 210), (30, 30, 36), (255, 80, 70), fs=150, border=(255, 80, 70))), em=.6)
        # interior silhouettes behind the windows (cooks)
        if lit > .3 and not closed:
            for j, x in enumerate((-2.2, -.6, 1.0, 2.4)):
                SX.customer(S, (X + x, -.2, -4.5), 0, '#f4f4f0', t=t, ph=j, sit=False)
        SX.street_lamp2(S, X - 6.0, 1.6, 5.0, 1.0 * lit, 1.0)
        SX.street_lamp2(S, X + 6.0, 1.6, 5.0, 1.0 * lit, -1.0)
        if sky_city:
            for j in range(9):
                SX.building(S, (X - 16 + j * 4, 5 + (j * 37 % 5), -14), (1.8, 5 + (j * 37 % 5), 1.0), '#1a2244', seed=j, t=t)
        else:
            for j in range(7):
                CL_x = X - 12 + j * 4
                SX.lowtree(S, CL_x, -9 - (j % 2) * 2, 1.2 + .2 * (j % 3), j)
        if bbq:
            tbox(S, (X - 3.4, 3.95, -3.85), (.9, .38, .05), '#ffffff', timg('bbq', lambda: SX._sign_img('BBQ', (600, 250), (60, 30, 20), (255, 200, 120), fs=140, border=(255, 200, 120))), em=.4)
    nc(S, shell)
    if arches:
        def arch():
            for sx in (-1, 1):
                cx = X + sx * 5.2
                pts = [(cx + 1.1 * q, 6.6 * (1 - q * q), -3.6) for q in np.linspace(-1, 1, 11)]
                for a, b in zip(pts[:-1], pts[1:]):
                    S.rs.cap(V(*a), V(*b), .16, M(YELA, .4, .55 * lit))
        nc(S, arch)
    if crowd:
        def cr():
            cols = ('#5a2a3a', '#2a4a6a', '#4a5a2a', '#6a4a2a', '#3a3a6a', '#7a3a2a', '#2a5a5a', '#5a4a7a')
            for j in range(crowd):
                x = X - 3.6 + (j % 8) * 1.05 + .2 * math.sin(j * 3)
                z = -2.9 + (j // 8) * 1.0
                SX.customer(S, (x, 0, z), PI + .2 * math.sin(j), cols[j % 8], t=t, ph=j, sit=False)
        nc(S, cr)
def stand_g(t=0.0):
    return SX.street_ground(t)

# ---------------------------------------------------------------- kitchen (Speedee)
def kitchen(S, t=0.0, grill=1.0, mixers=1, menu=True):
    def shell():
        S.rs.box(V(0, 5, -4.6), V(8, 5, .2), mat('#ffffff', .2, 0, tx_check, dict(a='#f2f0ea', b='#e2dfd6', w=.35, ax=(0, 1))))
        box(S, (0, 1.0, -4.38), (8, .08, .05), RED, .3)
        for x in (-7.4, 7.4): box(S, (x, 5, 0), (.15, 5, 6), '#e8e4da', .1)
        box(S, (0, 9.6, 0), (8, .1, 6), '#d8d4ca')
        for x in (-3, 0, 3): S.rs.box(V(x, 9.4, -.5), V(1.2, .06, .3), M('#fff8e0', .1, 1.2))
        if menu: SX.framed(S, (-4.4, 5.6, -4.35), SX.pil2f(_menu9()), .9, 1.05, em=.3)
        # hood over grill
        box(S, (-2.0, 4.6, -3.6), (1.6, .35, .8), STEEL, .8)
        # shelves with buns + bags
        box(S, (3.6, 4.0, -4.2), (2.6, .05, .3), STEEL, .7)
        for j in range(10): bag(S, (1.4 + j * .45, 4.05, -4.15), .9)
    nc(S, shell)
    def ctr():
        box(S, (0, .7, -1.95), (3.8, .7, .5), '#c8ccd4', .7)
        box(S, (0, 1.42, -1.95), (3.9, .04, .55), '#e4e6ec', .9)
        for j in range(6): box(S, (-3.2 + j * 1.28, .7, -1.44), (.5, .55, .01), '#b0b4bc', .7)
    nc(S, ctr)
    if grill: grill_top(S, (-2.0, 1.46, -2.1), t, 1.15, 6)
    # fries basket
    box(S, (.7, 1.6, -2.1), (.5, .14, .3), '#c8ccd4', .8)
    for j in range(14):
        S.rs.pbox(V(.4 + (j % 7) * .09, 1.78 + .03 * (j // 7), -2.1 + .05 * math.sin(j)), V(.018, .08, .018), M('#f4c43a', .3), Rz(.3 * math.sin(j * 2)))
    if mixers: multimixer(S, (2.75, 1.46, -2.15), t, .9, 1)
    burger(S, (-.3, 1.46, -1.7), .9)
    for j in range(3): bag(S, (1.6 + j * .35, 1.46, -1.7), .8, .2 * j)
def kitchen_g():
    a = r3.hexc('#d8282a'); b = r3.hexc('#f2ece0')
    def f(x, z):
        k = ((np.floor(x / .6) + np.floor(z / .6)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32) * (.78 + .3 * np.exp(-(x ** 2 + (z + 1) ** 2) / 12))[:, None]
    return f

# ---------------------------------------------------------------- tennis court with chalk kitchen
CHALK = [  # (x0, z0, x1, z1, label) rectangles drawn on the court
    (-3.2, -2.9, -.9, -1.9, 'GRILL'), (-.6, -2.9, .9, -1.9, 'FRIES'), (1.2, -2.9, 3.2, -1.9, 'SHAKES'),
    (-3.2, -.6, 3.2, .1, 'WINDOW'), (-3.2, -1.6, -1.6, -1.0, 'BUNS')]
def court(S, t=0.0, chalk=1.0):
    def shell():
        for j in range(-8, 9):
            S.rs.cap(V(j * 1.2, 0, -7.5), V(j * 1.2, 3.2, -7.5), .04, M('#2a3a30', .5))
        S.rs.box(V(0, 1.6, -7.5), V(10, 1.6, .02), M('#2a4a3a', .2, 0))
        # net
        for x in (-5.4, 5.4): S.rs.cap(V(x, 0, -5), V(x, 1.1, -5), .05, M('#e8e8e8', .5))
        box(S, (0, .6, -5), (5.4, .5, .02), '#1a1a1e', .2)
        box(S, (0, 1.1, -5), (5.4, .05, .03), '#f4f4f0', .3)
        for j in range(8):
            SX.lowtree(S, -13 + j * 3.6, -10 - (j % 2) * 2.5, 1.4 + .2 * (j % 3), j + 3)
        SX.street_lamp2(S, -7.0, -6.6, 5.5, 1.0, 1.0)
        SX.street_lamp2(S, 7.0, -6.6, 5.5, 1.0, -1.0)
        # chalk bucket
        S.rs.cvx(V(3.8, 0, .9), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 8)[:-1] for (r, y) in ((.18, 0), (.22, .35))]), M('#3a6aa8', .4))
    nc(S, shell)
def court_g(chalk=1.0):
    gr = r3.hexc('#2e7a4e'); out_ = r3.hexc('#a84a34'); wh = r3.hexc('#f4f4ee'); ch = r3.hexc('#e8f0ff')
    def f(x, z):
        col = np.where(((np.abs(x) < 6.2) & (z > -11) & (z < 3.5))[:, None], gr[None], out_[None]).astype(np.float32)
        col = col * (.9 + .12 * _hash(np.floor(x * 2), np.floor(z * 2), 3.0))[:, None]
        ln = (np.abs(np.abs(x) - 6.0) < .06) | (np.abs(np.abs(x) - 4.6) < .05) | (np.abs(z - 3.3) < .06) | ((np.abs(x) < .04) & (z > -5) & (z < 3.3))
        col = np.where(ln[:, None], wh[None], col)
        if chalk > 0:
            n = len(CHALK); m = np.zeros(len(x), bool)
            for i, (x0, z0, x1, z1, _) in enumerate(CHALK):
                k = cl(chalk * n - i)
                if k <= 0: continue
                xe = x0 + (x1 - x0) * k
                edge = ((np.abs(x - x0) < .05) | (np.abs(x - xe) < .05)) & (z > z0) & (z < z1)
                edge |= ((np.abs(z - z0) < .05) | (np.abs(z - z1) < .05)) & (x > x0) & (x < xe)
                m |= edge
            col = np.where(m[:, None], ch[None] * 1.1, col)
        return col.astype(np.float32)
    return f
