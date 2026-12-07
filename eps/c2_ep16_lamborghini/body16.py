
# ================================================================== ep16 Lamborghini (v5 "PERCER"): cast, props, sets, shots
import mine_sets as MS
import cvx as CVX
from sets_v3 import _cyl, pendant
from sets_c2 import mat as smat, tx_brick
PM.CAST.update({
 'ferru':  dict(skin='#e8b894', hair='#1e1610', top='#f2eee4', pants='#3a3e4a', shoes='#2a1e16', glasses=False, hairstyle='slick', beard=None, tie='#2a3a6a', tuck=True, h=1.0, w=1.04, jaw=1.08, seed=1601),
 'enzo':   dict(skin='#e4b898', hair='#d8d8dc', top='#22242c', pants='#22242c', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#a81e22', tuck=True, belly=1.08, h=1.05, w=1.06, jaw=1.12, seed=1602),
 'farmer': dict(skin='#c48a62', hair='#3a2818', top='#6a8a4a', pants='#4a3a2a', shoes='#2a2018', glasses=False, hairstyle='curly', beard='stubble', bcol='#3a2818', detail='crew', hat='fedora', hatcol='#5a4030', h=.98, w=1.04, jaw=1.04, seed=1603),
 'wk1':    dict(skin='#dca888', hair='#2a1a14', top='#2a4a7a', pants='#2a4a7a', shoes='#1a1a20', glasses=False, hairstyle='wavy', beard=None, detail='crew', h=.97, w=1.0, jaw=1.0, seed=1604),
 'wk2':    dict(skin='#c89070', hair='#141210', top='#2a4a7a', pants='#2a4a7a', shoes='#1a1a20', glasses=False, hairstyle='curly', beard='stubble', bcol='#141210', detail='crew', h=.95, w=.98, jaw=.98, seed=1605),
 'kid1':   dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.82, w=.86, jaw=.88, seed=1606),
 'kid2':   dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.8, w=.84, jaw=.86, seed=1607),
})
PH.update(ferru=.3, enzo=1.4, farmer=2.2, wk1=.8, wk2=1.7, kid1=.5, kid2=1.9)

def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def ST(P, st): return padd(P, I.settle(st, 0))
def _wheel(S, c, r, w, R, tyre='#141416', rim='#c8ccd4'):
    S.rs.cvx(c, CVX.hull([(math.cos(a) * r, math.sin(a) * r, zz) for a in np.linspace(0, 2 * PI, 13)[:-1] for zz in (-w, w)]), M(tyre, .3), R)
    S.rs.cvx(c + R @ V(0, 0, w + .005), CVX.hull([(math.cos(a) * r * .55, math.sin(a) * r * .55, zz) for a in np.linspace(0, 2 * PI, 11)[:-1] for zz in (-.01, .01)]), M(rim, .85), R)

# ---------------- props (generic designs, no real logos)
def sportscar(S, p, yaw=0.0, col='#d81e1e', hood=0.0, s=1.0):
    """generic 1960s GT coupe, front = local +x, ~4.2 long, roof 1.45; hood (front) opens upward"""
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ (V(x, y, z) * s)
    body = [(-2.1, .32, -.85), (-2.1, .32, .85), (2.1, .32, -.8), (2.1, .32, .8), (2.15, .62, -.75), (2.15, .62, .75),
            (1.9, .82, -.8), (1.9, .82, .8), (.55, .98, -.85), (.55, .98, .85), (-1.4, 1.02, -.85), (-1.4, 1.02, .85),
            (-2.1, .9, -.8), (-2.1, .9, .8)]
    S.rs.cvx(O, CVX.hull([tuple(np.array(q) * s) for q in body]), M(col, .75), R)
    cab = [(.5, .96, -.7), (.5, .96, .7), (-1.3, 1.0, -.72), (-1.3, 1.0, .72), (-.1, 1.34, -.58), (-.1, 1.34, .58), (-.85, 1.34, -.58), (-.85, 1.34, .58)]
    S.rs.cvx(O, CVX.hull([tuple(np.array(q) * s) for q in cab]), M('#1e2a3a', .95), R)
    sbox(S, P(-.48, 1.35, 0), V(.38, .02, .56) * s, col, .75, R=R)
    for sx, sz in ((1.35, 1), (1.35, -1), (-1.35, 1), (-1.35, -1)):
        _wheel(S, P(sx, .36, sz * .78), .36 * s, .13 * s, R)
    for sz in (-1, 1):
        S.rs.ell(P(2.05, .72, sz * .55), V(.06, .09, .12) * s, M('#fff4d0', .4, .6), R)
        sbox(S, P(-2.1, .75, sz * .6), V(.02, .05, .14) * s, '#ff3020', .3, em=.8, R=R)
    sbox(S, P(2.16, .48, 0), V(.02, .08, .4) * s, '#1a1a1e', .5, R=R)
    if hood > 0:
        a = hood * 1.15
        Rh = R @ Rz(a)
        hinge = P(.55, .99, 0)
        sbox(S, hinge + Rh @ V(.68, .02, 0) * s, V(.7, .025, .72) * s, col, .75, R=Rh)
        # engine bay: dark pit + engine block + round clutch housing
        sbox(S, P(1.25, .86, 0), V(.62, .1, .6) * s, '#202024', .3, R=R)
        sbox(S, P(1.2, .98, 0), V(.42, .1, .3) * s, '#7a7a82', .7, R=R)
        for j in range(4): S.rs.cvx(P(.95 + j * .17, 1.08, 0), _cyl(.05 * s, .06 * s, 8), M('#c8ccd4', .8), R)
def tractor(S, p, yaw=0.0, col='#2a62c8', s=1.0):
    """generic small 1950s tractor, front = local +x; big rear wheels, seat at -x"""
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ (V(x, y, z) * s)
    sbox(S, P(.35, 1.05, 0), V(.95, .32, .34) * s, col, .6, R=R)                 # hood
    sbox(S, P(1.3, 1.05, 0), V(.04, .3, .3) * s, '#c8ccd4', .8, R=R)               # grille
    sbox(S, P(-.65, .9, 0), V(.35, .3, .38) * s, '#3a3a40', .5, R=R)              # gearbox
    sbox(S, P(-.8, 1.32, 0), V(.22, .05, .24) * s, '#1a1a1e', .4, R=R)            # seat
    sbox(S, P(-1.0, 1.5, 0), V(.04, .2, .22) * s, '#1a1a1e', .4, R=R)
    S.rs.cap(P(-.3, 1.3, 0), P(-.45, 1.75, 0), .025 * s, M('#2a2a2e', .5))
    S.rs.cvx(P(-.46, 1.76, 0), _cyl(.17 * s, .03 * s, 12), M('#1a1a1e', .5), R @ Rz(.5))
    S.rs.cap(P(.8, 1.35, .2), P(.8, 2.05, .2), .045 * s, M('#2a2a2e', .6))      # exhaust
    for sz in (-1, 1):
        _wheel(S, P(-.75, .72, sz * .62), .72 * s, .2 * s, R, rim='#e8b830')
        _wheel(S, P(.95, .4, sz * .45), .4 * s, .1 * s, R, rim='#e8b830')
        sbox(S, P(-.75, 1.5, sz * .62), V(.6, .04, .24) * s, col, .6, R=R)       # fenders
        S.rs.ell(P(1.28, 1.25, sz * .22), V(.04, .07, .07) * s, M('#fff4d0', .4, .5), R)
def armytruck(S, p, yaw=0.0):
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ V(x, y, z)
    sbox(S, P(1.2, 1.0, 0), V(.6, .35, .55), '#4a5a36', .6, R=R)
    sbox(S, P(.25, 1.35, 0), V(.4, .7, .62), '#4a5a36', .6, R=R)
    sbox(S, P(.62, 1.6, 0), V(.03, .28, .52), '#2a3a4a', .9, R=R)
    sbox(S, P(-1.35, 1.05, 0), V(1.15, .3, .66), '#3e4c2e', .6, R=R)
    sbox(S, P(-1.35, 1.85, 0), V(1.15, .5, .68), '#6a6a4a', .2, R=R)             # canvas
    sbox(S, P(.8, 1.62, .4), V(.25, .25, .02), '#f0ece0', .2, R=R)                 # white star patch (generic)
    for x, z in ((1.25, .66), (1.25, -.66), (-.9, .7), (-.9, -.7), (-1.9, .7), (-1.9, -.7)):
        _wheel(S, P(x, .45, z), .45, .14, R)
def clutch(S, p, R=None, s=1.0):
    R = R if R is not None else Rx(PI / 2)
    S.rs.cvx(V(*p), _cyl(.2 * s, .025 * s, 16), M('#8a5a32', .2), R)
    S.rs.cvx(V(*p) + R @ V(0, .02 * s, 0), _cyl(.13 * s, .02 * s, 14), M('#c8ccd4', .85), R)
    S.rs.cvx(V(*p) + R @ V(0, .035 * s, 0), _cyl(.045 * s, .03 * s, 8), M('#6a6a72', .6), R)
def smoke(S, p, t, n=7, seed=2):
    rng = random.Random(seed)
    for i in range(n):
        ph = (t * .7 + i / n) % 1.0
        q = V(p[0] + rng.uniform(-.3, .3) + ph * .4, p[1] + ph * 2.2, p[2] + rng.uniform(-.2, .2))
        r = .18 + ph * .45
        S.rs.ell(q, V(r, r * .85, r), M(('#b8b8bc', '#d0d0d4', '#a8a8ae')[i % 3], .05))

# ---------------- sets
SUNENV = dict(V3.TROPIC, sun=(.42, .78, .45))
def cypress(S, x, z, h=5.5):
    S.rs.ell(V(x, h * .55, z), V(.55, h * .5, .55), M('#2a5a2e', .05))
    S.rs.cap(V(x, 0, z), V(x, .6, z), .12, M('#4a3020', .2))
def hills(S, z=-26.0):
    def f():
        for k in range(6):
            x = -30 + k * 12
            S.rs.ell(V(x, -2.0, z - (k % 2) * 4), V(9.0, 7.0 + (k % 3), 4.0), M(('#6a9a4a', '#5a8e42', '#7aa452')[k % 3], .03))
        for k in range(8): cypress(S, -18 + k * 5.2, z + 6 + (k % 2), 4.0 + (k % 3))
    snc(S, f)
def yard16(S, t=0.0, car=True, tr=True, hood=1.0):
    """bright Italian factory courtyard 1960s: ochre facade with windows + gate, cypresses + hills behind, cobbles"""
    def back():
        sbox(S, (0, 3.0, -6.2), (12, 3.0, .25), '#e2b264', .05)
        sbox(S, (0, 6.1, -6.0), (12.2, .18, .45), '#b8603a', .1)
        for x in (-8.4, -5.6, 5.6, 8.4):
            for y in (2.1, 4.5):
                sbox(S, (x, y, -5.93), (.75, .8, .03), '#5a7a9a', .7, em=.05)
                sbox(S, (x, y, -5.9), (.04, .8, .04), '#f4ecd8', .2); sbox(S, (x, y, -5.9), (.75, .04, .04), '#f4ecd8', .2)
                sbox(S, (x, y - .86, -5.85), (.85, .06, .1), '#f4ecd8', .2)
        sbox(S, (0, 2.0, -5.95), (2.0, 2.0, .05), '#7a5236', .3)
        S.rs.cvx(V(0, 4.0, -5.95), _cyl(2.0, .06, 16), M('#e8c888', .1), Rx(PI / 2))
        sbox(S, (0, 4.75, -5.88), (1.6, .3, .04), '#f4ecd8', .2)
        for x in (-3.2, 3.2): S.rs.cap(V(x, 0, -5.7), V(x, 5.6, -5.7), .05, M('#2a2a2e', .5))
        for x, c in ((-3.2, '#2a8a3a'), (3.2, '#c82a2a')): sbox(S, (x + .4, 5.2, -5.7), (.4, .28, .01), c, .2)
        for k in range(5): cypress(S, -11 + k * 5.5, -9.0, 6.0 + (k % 2))
    snc(S, back)
    hills(S)
    if tr: tractor(S, (-3.0, 0, -2.6), .5, '#2a62c8', 1.15)
    if car: sportscar(S, (1.9, 0, -3.3), -.35, '#d81e1e', hood, 1.0)
def yard_ground():
    a = r3.hexc('#c8b49a'); b = r3.hexc('#b8a48a')
    def f(x, z):
        n = _hash(np.floor(x / .9), np.floor(z / .6), 7.0)
        col = np.where((n < .5)[:, None], a[None], b[None]) * (.92 + .1 * n)[:, None]
        return col.astype(np.float32)
    return f
from sets_c2 import _hash
def YD(c, lt, **kw):
    S = V3.scene_v3(c, SUNENV, lt=lt, look='day'); S.look = dict(base='day', expo=1.12, amb=.72); yard16(S, lt, **kw); return S
def ydd(S, dof=None): return done(S, yard_ground(), dof)

def field16(S, t=0.0):
    def f():
        V4.gable_roof(S, (-6.5, 3.0, -9.0), 3.0, 2.4, 2.0, '#b8603a', '#f0dcb0')
        sbox(S, (-6.5, 1.5, -9.0), (3.0, 1.5, 2.4), '#f0dcb0', .05)
        for wx in (-7.6, -5.4): sbox(S, (wx, 1.8, -6.58), (.4, .45, .03), '#5a7a9a', .5)
        sbox(S, (6.0, 1.6, -10.0), (2.2, 1.6, 2.0), '#c8a070', .05)
        V4.gable_roof(S, (6.0, 3.2, -10.0), 2.2, 2.0, 1.6, '#8a4a2a', '#c8a070')
        for k in range(6): V4.tree_round(S, -14 + k * 5.6, -13.0, 5.0 + (k % 2), k + 40)
        for k in range(9): sbox(S, (-8 + k * 2, .5, -5.0), (.05, .5, .05), '#8a6a4a', .2)
        sbox(S, (0, .8, -5.0), (9, .04, .03), '#8a6a4a', .2)
        for k in range(10): S.rs.ell(V(-9 + k * 2.1, .35, -6.5 + (k % 3) * .3), V(.5, .35, .5), M('#d8b040', .05))
    snc(S, f)
    hills(S, -30.0)
def field_ground():
    a = r3.hexc('#8a6a42'); b = r3.hexc('#7a9a42')
    def f(x, z):
        k = (np.floor(x / 1.1) % 2) == 0
        col = np.where(k[:, None], a[None], b[None])
        col = np.where((z > -1.5)[:, None], r3.hexc('#9a8a6a')[None] * np.ones_like(col), col)
        return col.astype(np.float32)
    return f
def FD(c, lt):
    S = V3.scene_v3(c, SUNENV, lt=lt, look='day'); field16(S, lt); return S
def fdd(S, dof=None): return done(S, field_ground(), dof)

def shop16(S, t=0.0, mode='car', hood=1.0):
    """1950s workshop: brick back wall with 2 windows onto the hills + big open door, pegboard of tools, workbench, pendants"""
    V4.window_wall(S, -4.4, [(-4.8, 4.2, 1.4, 1.5), (4.8, 4.2, 1.4, 1.5), (0.0, 2.8, 2.4, 2.8)], col='#9a5a3e',
                   tex=smat('#9a5a3e', .05, 0, tx_brick, dict(mortar='#5a3a2a', bw=.6, bh=.3)), frame='#3a4a3a', glare=False, motes_t=t)
    V4.side_walls(S, '#7a5a44'); V4.ceiling(S, 8.4, '#5a4a3a')
    def out():
        sbox(S, (0, .01, -8.0), (20, .01, 3.5), '#c8b49a', .05)
        for k in range(4): cypress(S, -6 + k * 4, -10.0, 5.0)
    snc(S, out); hills(S, -22.0)
    def deco():
        sbox(S, (-6.0, 3.6, -4.15), (1.3, .9, .03), '#c8a06a', .1)
        for j in range(5):
            S.rs.cap(V(-6.9 + j * .45, 3.2, -4.1), V(-6.9 + j * .45, 4.1, -4.1), .03, M('#8a8e96', .8))
        for j in range(3): sbox(S, (-6.4 + j * .5, 4.35, -4.08), (.15, .05, .02), '#c83a2a', .3)
        V4.dress_shelf(S, (6.2, 1.6, -4.0), 1.4, 61, 3, '#5a4a3a')
        for k in range(3): S.rs.cvx(V(5.6 + k * .55, 0, -3.4), _cyl(.24, .7, 10), M(('#c83a2a', '#3a5a8a', '#4a4a50')[k], .3))
        sbox(S, (-5.8, 1.15, -3.3), (1.2, .06, .55), '#6a4a2e', .3)
        for sx in (-1, 1): sbox(S, (-5.8 + sx * 1.1, .55, -3.3), (.06, .55, .45), '#4a3424', .3)
        V4.desk_clutter(S, (-5.8, 1.21, -3.3), 62, .8)
        for k in range(3): _wheel(S, V(6.6, .3 + k * .32, -1.4), .3, .12, Rx(PI / 2))
    snc(S, deco)
    if mode == 'truck': armytruck(S, (0, 0, -1.6), 0.0)
    elif mode == 'car': sportscar(S, (.2, 0, -1.9), 0.0, '#d81e1e', hood)
    elif mode == 'both':
        sportscar(S, (1.6, 0, -2.1), -.15, '#d81e1e', hood, .9); tractor(S, (-2.4, 0, -2.0), .3, '#2a62c8', 1.0)
    for x in (-2.6, 2.6): pendant(S, (x, 8.4, -1.0), 1.0, 1.0, '#ffd9a0', 2.2, '#2a3a2a')
    add_beam(S, (0, 5.6, -4.4), (.6, 0, 1.0), 2.4, 3.0, '#fff4dc', .12)
def shop_ground(): return V4.rug_ground(('#8a847a', '#827c72'), ('#6a5a4a', '#625244'), rx=(-.1, .1), rz=(-.1, .1), tile=True)
def SH6(c, lt, mode='car', hood=1.0, shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=.7); shop16(S, lt, mode, hood); return S
def shd(S, dof=None): return done(S, shop_ground(), dof)

def office16(S, t=0.0):
    """Enzo's office: big window on the courtyard + hills, dark wood desk, trophies, a red model car, framed race photos"""
    V4.window_wall(S, -4.4, [(0, 4.4, 3.6, 2.3)], col='#6a3a2a', frame='#f0e8d8', sill=True, curtains='#a81e22', glare=False, motes_t=t)
    V4.side_walls(S, '#5a3428'); V4.ceiling(S, 8.8, '#d8ccb8')
    def out():
        sbox(S, (0, 2.5, -9.0), (10, 2.5, .2), '#e2b264', .05)
        for k in range(5): sbox(S, (-6 + k * 3, 2.4, -8.78), (.6, .7, .03), '#5a7a9a', .6)
        for k in range(4): cypress(S, -6 + k * 4, -11.0, 6.0)
    snc(S, out); hills(S, -26.0)
    def deco():
        for x in (-6.0, 6.0):
            sbox(S, (x, 4.6, -4.15), (.8, .6, .03), '#c8a040', .4)
            sbox(S, (x, 4.6, -4.12), (.68, .48, .02), ('#3a5a7a', '#7a3a2a')[x > 0], .2)
        for k in range(4):
            x = -6.6 + k * .45
            S.rs.cvx(V(x, 1.65, -3.6), _cyl(.1, .3, 8, .14), M('#e8c040', .9))
            S.rs.cvx(V(x, 1.4, -3.6), _cyl(.06, .25, 6), M('#e8c040', .9))
        sbox(S, (-6.2, .7, -3.6), (1.2, .7, .4), '#3a2418', .3)
    snc(S, deco)
    sbox(S, (0, 1.15, -2.2), (2.4, .07, .9), '#3a2418', .5)
    for sx in (-1, 1): sbox(S, (sx * 2.1, .55, -2.2), (.15, .55, .75), '#24160e', .3)
    sportscar(S, (1.2, 1.22, -2.3), -.4, '#d81e1e', 0.0, .14)
    sbox(S, (-1.2, 1.25, -2.1), (.35, .03, .25), '#f4f0e6', .1)
    S.rs.ell(V(-.4, 1.3, -2.4), V(.14, .08, .1), M('#1a1a1e', .5))
    for x in (-3.4, 3.4): pendant(S, (x, 8.8, -1.0), 1.0, 1.0, '#ffe0b0', 4.6, '#2a2a30')
def office_ground(): return V4.rug_ground(('#4a3428', '#422e24'), ('#8a1e22', '#c8963a'), rx=(-3.6, 3.6), rz=(-2.8, 2.4))
def OF6(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=.72); office16(S, lt); return S
def ofd(S, dof=None): return done(S, office_ground(), dof)

CARCOLS = ('#f0a01a', '#3ab84a', '#f0d020', '#d81e1e', '#2a6ae0', '#f4f4f0')
def hall16(S, t=0.0, mode='63', spin=0.0):
    """bright factory / showroom: 3 tall windows onto the hills, steel beams, glossy floor, cars"""
    V4.window_wall(S, -4.6, [(-4.8, 4.6, 2.0, 3.4), (0.0, 4.6, 2.0, 3.4), (4.8, 4.6, 2.0, 3.4)], col='#e8e4dc', frame='#2a2a30', sill=False, glare=False, motes_t=t)
    V4.side_walls(S, '#d8d4cc'); V4.ceiling(S, 9.4, '#c8c4bc')
    def out():
        sbox(S, (0, .01, -9.0), (24, .01, 4), '#c8b49a', .05)
        for k in range(5): cypress(S, -8 + k * 4, -10.5, 5.5)
    snc(S, out); hills(S, -24.0)
    def beams():
        for x in (-5.5, -1.8, 1.8, 5.5): sbox(S, (x, 9.0, 0), (.12, .2, 5), '#3a3a40', .5)
    snc(S, beams)
    for x in (-3.6, 0.0, 3.6): pendant(S, (x, 9.4, -.6), 1.0, 1.0, '#fff2d8', 4.0, '#2a2a30')
    if mode == '63':
        for j, (x, z, yw) in enumerate(((-2.3, -2.9, .35), (2.4, -3.0, -.35))):
            sportscar(S, (x, 0, z), yw, ('#9aa0a8', '#f0a01a')[j], (0, 1.0)[j], 1.0)
        sbox(S, (-6.6, 1.1, -1.0), (.6, .05, .9), '#5a5a62', .5)
        for k in range(3): _wheel(S, V(6.8, .3 + k * .32, -.8), .3, .12, Rx(PI / 2))
    elif mode == 'miura':
        S.rs.cvx(V(0, 0, -1.4), _cyl(2.6, .14, 24), M('#2a2a30', .8))
        sportscar(S, (0, .14, -1.4), spin, '#f08a10', 0.0, 1.05)
    elif mode == 'now':
        for j, (x, z, yw) in enumerate(((-4.6, -2.6, .5), (4.6, -2.6, -.5), (-2.2, -3.6, .3), (2.2, -3.6, -.3))):
            sportscar(S, (x, 0, z), yw, CARCOLS[j], 0.0, 1.0)
    elif mode == 'trac':
        tractor(S, (-2.0, 0, -2.0), .45, '#2a62c8', 1.2)
        sportscar(S, (2.6, 0, -2.4), -.5, '#f0d020', 0.0, 1.0)
def hall_ground():
    a = r3.hexc('#b4b0a8'); b = r3.hexc('#aaa69e')
    def f(x, z):
        k = ((np.floor(x / 1.6) + np.floor(z / 1.6)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32)
    return f
def HL(c, lt, mode='63', spin=0.0):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.7); hall16(S, lt, mode, spin); return S
def hld(S, dof=None): return done(S, hall_ground(), dof)

_ob = CL.Painter.big
def _big(s_, x, y, txt, sz=64, col=WHT, anchor='mm', glow=None):
    while sz > 14 and s_.tlen(txt, sz) > s_.w - 40: sz -= 2
    return _ob(s_, x, y, txt, sz, col, anchor, glow)
CL.Painter.big = _big
def hooktext(img, lines, lt, col=YEL, y=.17, settle=True):
    H_, W_ = img.shape[:2]; k = W_ / 720.0
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s = 1.0 + (.06 * math.exp(-lt * 6) if settle else 0) + .012 * math.sin(lt * 5)
    yy = H_ * y
    for j, (txt, c) in enumerate(lines):
        fz = int(92 * k * s)
        while fnt(fz, 'black').getlength(txt) > W_ * .9: fz -= 4
        f = fnt(fz, 'black'); st_ = max(8, fz // 10)
        d.text((W_ / 2 + 5 * k, yy + 8 * k), txt, font=f, fill=(0, 0, 0, 170), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 170))
        d.text((W_ / 2, yy), txt, font=f, fill=c + (255,), anchor='mm', stroke_width=st_, stroke_fill=(12, 10, 28, 255))
        yy += fz * 1.12
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))

FR0 = (-.3, 0, .5)        # Ferruccio in the courtyard (hook)
EZ0 = (1.0, 0, -4.6)      # Enzo behind, laughing
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright sunny courtyard; Ferruccio big in frame, furious, holding up the broken clutch disc;
    behind him Enzo laughs and points; red sports car with open hood + blue tractor in the background"""
    c = c or cam(k, ((.1, 2.6, 4.2), (.05, 2.05, -.8), 42), ((0, 2.58, 3.8), (.05, 2.1, -.8), 41), pb=1.0)
    S = YD(c, lt, car=False); sportscar(S, (1.0, 0, -2.8), -.35, '#d81e1e', 1.0, 1.0)
    P = pz(handR='grab', armL=(.5, .4, 1.4), handL='fist', head=(-.05, .2, 0), shrug=.5, lean=(-.03, 0.))
    P = I.reach('ferru', FR0, .3, P, 'r', (FR0[0] + .45, 1.9, FR0[2] + .55))
    h = guy(S, 'ferru', FR0, .3, P=P, expr='angry', mouth=.55)
    hp = np.asarray(h['hand_r'], np.float32); clutch(S, tuple(hp + V(0, .27, .02)), Rx(PI / 2 - .15), 1.3)
    guy(S, 'enzo', EZ0, -.45, P=pz(armR=(1.5, -.1, .2), handR='point', armL=(.9, .2, 1.6), handL='open', head=(-.2, .2, .1), shrug=.4, lean=(-.06, 0.)), expr='laugh')
    img = ydd(S, dof=(2.5, .04))
    if hook: img = hooktext(img, [('FERRARI', WHT), ('INSULTED HIM?!', YEL)], lt if tl is None else tl, y=.095, settle=False)
    return img

# ================================================================== s01 Enzo Ferrari insulted a tractor maker... and that tractor maker got revenge.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'and', 2.5) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0: return hook_shot(lt, k)
    c = cam(k, ((-1.1, 2.6, 4.4), (-1.1, 2.2, -2.4), 44), ((-.8, 2.5, 3.7), (-1.1, 2.3, -2.4), 42), pb=1.0)
    S = YD(c, lt, hood=0.0)
    P = pz(armR=(2.3, .3, 1.3), handR='fist', armL=(.3, .3, .6), handL='fist', head=(-.1, 0, 0), torso=(.05, 0))
    guy(S, 'ferru', (-1.1, 0, -.6), .1, P=ST(P, st), expr='determined')
    img = ydd(S, dof=(3.2, .05))
    return holo(img, S, (-1.1, 4.0, -.6), pan_big('', 'REVENGE', None, RED, RED, '', None, 96), (420, 120), k=st / .12, col=RED, top=10)

# ================================================================== s02 Italy, after World War Two. Ferruccio Lamborghini rebuilds old army trucks.
FT = (1.6, 0, -.2)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'ferruccio', 1.7) - .1; t2 = Wd('s02', 'rebuilds', 2.9) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.8, 4.0, 7.4), (.8, 2.5, -1.4), 46), ((.9, 3.6, 6.4), (.9, 2.45, -1.4), 44), pb=1.0)
        S = SH6(c, lt, 'truck')
        h = guy(S, 'ferru', FT, -.6, P=pz(armR=(.9, .2, 1.4), handR='grab', head=(.1, 0, 0)), expr='happy')
        hp = np.asarray(h['hand_r'], np.float32); S.rs.cap(V(*(hp + V(0, -.06, 0))), V(*(hp + V(.05, .34, 0))), .03, M('#c8ccd4', .85))
        img = shd(S)
        return datehit(img, 'ITALY', st - .02, .2, YEL, 1.4)
    if i == 1:
        c = ccu(FT, k, -.3, y=2.75, ty=.05); S = SH6(c, lt, 'truck')
        h = guy(S, 'ferru', FT, -.35, P=ST(pz(armR=(1.6, .3, 1.5), handR='grab', armL=(.4, .3, .6), head=(-.1, .2, 0)), st), expr='smug', talk=True)
        hp = np.asarray(h['hand_r'], np.float32); S.rs.cap(V(*(hp + V(0, -.06, 0))), V(*(hp + V(.05, .34, 0))), .03, M('#c8ccd4', .85))
        img = shd(S, dof=(2.7, .05))
        return holo(img, S, (FT[0], 4.0, FT[2]), pan_big('', 'LAMBORGHINI', None, YEL, YEL, '', None, 80), (440, 120), k=st / .12, col=YEL, top=10)
    c = cam(k, ((.6, 2.7, 3.9), (1.9, 2.1, -1.0), 42), ((.9, 2.6, 3.4), (1.9, 2.1, -1.0), 40), pb=1.0); S = SH6(c, lt, 'truck')
    P = pz(handR='grab', handL='flat', torso=(.35, 0), head=(.3, 0, 0), legL=(.1, .2), legR=(-.15, .3))
    P = I.reach('ferru', (2.3, 0, -1.0), -1.0, P, 'r', (1.65, 1.38 + .05 * math.sin(lt * 9), -1.35))
    P = I.reach('ferru', (2.3, 0, -1.0), -1.0, P, 'l', (1.7, 1.36, -1.75))
    h = guy(S, 'ferru', (2.3, 0, -1.0), -1.0, P=P, expr='determined', look=(0, -.5))
    S.rs.cap(V(*hand(h, 'r', (0, 0, -.05))), V(*hand(h, 'r', (0, .02, .28))), .028, M('#c8ccd4', .85))
    img = shd(S, dof=(2.4, .06))
    return holo(img, S, (.6, 3.4, -1.6), pan_big('', 'ARMY TRUCKS', None, GRN, WHT, '', None, 84), (440, 120), k=st / .12, col=GRN, top=10)

# ================================================================== s03 He turns them into cheap tractors for farmers... and gets rich. Very rich.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'and', 3.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 3.0, 6.2), (0, 2.0, -1.4), 44), ((.4, 2.8, 5.2), (0, 2.1, -1.4), 42), pb=1.0); S = FD(c, lt)
        tractor(S, (0, 0, -2.6), .1, '#2a62c8', 1.2)
        for nm, pp, yy, P in I.handshake('ferru', 'farmer', (0, 0, -.6), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        img = fdd(S)
        return holo(img, S, (0, 4.4, -.6), pan_big('', 'CHEAP TRACTORS', None, CYAN, WHT, '', None, 78), (480, 120), k=st / .12, top=10)
    c = two(k, 7.4, 0, 2.8, 44, -.4, 0); S = FD(c, lt)
    tractor(S, (-2.6, 0, -2.8), .3, '#2a62c8', 1.1); tractor(S, (2.8, 0, -3.0), -.3, '#2a62c8', 1.1)
    for nm, pp, yy, P in I.group_jump(['farmer', 'ferru'], (0, 0, -.4), st, .1, gap=2.1):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, 0, -2.2), st, .1, n=60, power=.8)
    img = fdd(S)
    return holo(img, S, (0, 4.6, -.4), pan_big('', 'VERY RICH', None, GRN, GRN, '', None, 96), (420, 120), k=(st - .9) / .12, col=GRN, top=10)

# ================================================================== s04 So he buys the dream car. A red Ferrari. Then another one.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'then', 2.5) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.6, 2.7, 3.1), (-.6, 2.5, -2.0), 42), ((-1.8, 2.7, 2.6), (-.7, 2.55, -2.0), 40), pb=1.0); S = YD(c, lt, tr=False, car=False); sportscar(S, (1.0, 0, -2.6), 0.0, '#d81e1e', 0.0)
        P = pz(handR='flat', armL=(1.3, .4, 1.0), handL='open', head=(-.1, .2, 0))
        P = I.reach('ferru', (-1.0, 0, -1.25), .6, P, 'r', (-.55, 1.0, -1.7))
        guy(S, 'ferru', (-1.0, 0, -1.25), .6, P=P, expr='love')
        img = ydd(S, dof=(3.2, .05))
        return holo(img, S, (.0, 4.0, -1.4), pan_big('', 'RED FERRARI', None, RED, WHT, '', None, 84), (440, 120), k=(st - .9) / .12, col=RED, top=10)
    c = two(k, 7.6, 0, 2.9, 44, -1.2, 0); S = YD(c, lt, car=False, tr=False)
    sportscar(S, (-2.6, 0, -2.6), .25, '#d81e1e', 0.0); sportscar(S, (2.6, 0, -2.6), -.25, '#d81e1e', 0.0)
    for nm, pp, yy, P in I.group_jump(['ferru'], (0, 0, -.6), st, .15):
        guy(S, nm, pp, yy, P=P, expr='excited')
    img = ydd(S)
    return bubble(img, S, (0, 3.4, -.6), 'x2!', k=st / .1, col=YEL, sz=44)

# ================================================================== s05 But the clutch keeps breaking. Again. And again.
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'again', 2.1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.6, 2.6, 3.8), (.6, 2.3, -2.2), 42), ((-2.2, 2.5, 3.2), (.6, 2.35, -2.2), 40), pb=1.0)
        S = YD(c, lt, tr=False, car=False); sportscar(S, (1.0, 0, -2.8), 0.0, '#d81e1e', 0.0)
        smoke(S, (2.2, 1.0, -2.8), lt, n=9)
        guy(S, 'ferru', (.2, 0, -.9), -.5, P=ST(SHOCK, st), expr='shock', eyes='wide')
        img = ydd(S)
        return holo(img, S, (.2, 4.0, -.9), pan_big('', 'CLUTCH BROKEN', None, RED, WHT, '', None, 78), (460, 120), k=(st - .5) / .12, col=RED, top=10)
    c = ccu((.2, 0, -.9), k, .3, y=1.7, ty=.1, d0=2.9, d1=2.6); S = YD(c, lt, tr=False, car=False); sportscar(S, (1.0, 0, -2.8), 0.0, '#d81e1e', 0.0)
    smoke(S, (1.6, 1.0, -2.8), lt, n=9)
    P = I.kneel_sad(lt); P['head'] = (-.15, 0, 0)
    guy(S, 'ferru', (.2, 0, -.9), .3, P=P, expr='sad')
    img = ydd(S, dof=(2.6, .05))
    return bubble(img, S, (.2, 2.6, -.9), 'AGAIN?!', k=st / .08, col=RED, sz=44)

# ================================================================== s06 So Ferruccio opens it up himself... and can't believe his eyes.
FE = (2.9, 0, -1.1)
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'and', 2.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((3.0, 3.4, 3.8), (2.0, 1.8, -1.5), 44), ((2.6, 3.2, 3.2), (2.0, 1.8, -1.5), 42), pb=1.0); S = SH6(c, lt, 'car', 1.0)
        P = pz(handR='grab', handL='grab', torso=(.4, 0), head=(.3, 0, 0))
        F0 = (2.8, 0, -1.9); P['handL'] = 'flat'; P['torso'] = (.65, 0)
        P = I.reach('ferru', F0, -1.57, P, 'r', (1.75, 1.2 + .04 * math.sin(lt * 10), -1.8))
        P = I.reach('ferru', F0, -1.57, P, 'l', (1.8, .99, -2.25))
        h = guy(S, 'ferru', F0, -1.57, P=P, expr='determined', look=(0, -.5))
        S.rs.cap(V(*hand(h, 'r', (0, 0, -.05))), V(*hand(h, 'r', (0, .02, .28))), .028, M('#c8ccd4', .85))
        return shd(S, dof=(2.8, .05))
    c = ccu(FE, k, -.35, y=2.75, ty=.05); S = SH6(c, lt, 'car', 1.0)
    h = guy(S, 'ferru', FE, -.5, P=ST(pz(armR=(1.75, .3, 1.3), handR='grab', armL=(1.05, .7, 1.6), handL='open', head=(-.15, 0, 0), shrug=.8, lean=(-.06, 0.)), st), expr='shock', eyes='wide')
    clutch(S, tuple(np.asarray(h['hand_r'], np.float32) + V(0, .26, .02)), Rx(PI / 2 - .25), 1.2)
    img = shd(S, dof=(2.6, .05))
    return holo(img, S, (FE[0], 4.0, FE[2]), pan_big('', 'WHAT?!', None, YEL, YEL, '', None, 96), (360, 120), k=(st - .5) / .1, col=YEL, top=10)

# ================================================================== s07 It's basically the same part he puts in his tractors. Just way more expensive.
F7 = (0, 0, -.3)
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'just', 2.45) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    P = pz(handR='grab', handL='grab', head=(-.1, 0, 0), shrug=.3)
    P = I.reach('ferru', F7, 0.0, P, 'r', (F7[0] + .55, 1.85, F7[2] + .5))
    P = I.reach('ferru', F7, 0.0, P, 'l', (F7[0] - .55, 1.85, F7[2] + .5))
    if i == 0:
        c = cam(k, ((0, 2.6, 4.7), (0, 2.45, -.3), 42), ((0, 2.55, 4.2), (0, 2.5, -.3), 40), pb=1.0); S = SH6(c, lt, 'both', 0.0)
        h = guy(S, 'ferru', F7, 0.0, P=ST(P, st), expr='sceptic', look=(0, -.3))
        hr = np.asarray(h['hand_r'], np.float32); hl = np.asarray(h['hand_l'], np.float32); clutch(S, tuple(hr + V(0, .25, .02)), Rx(PI / 2 - .2), 1.15); clutch(S, tuple(hl + V(0, .25, .02)), Rx(PI / 2 - .2), 1.15)
        img = shd(S, dof=(2.7, .05))
        return holo(img, S, (0, 4.25, -.3), pan_big('', 'SAME PART', None, CYAN, WHT, '', None, 90), (420, 120), k=(st - .6) / .12, top=10)
    c = cam(k, ((.9, 2.6, 4.5), (0, 2.5, -.3), 42), ((.6, 2.6, 4.0), (0, 2.55, -.3), 40), pb=1.0); S = SH6(c, lt, 'both', 0.0)
    h = guy(S, 'ferru', F7, 0.0, P=ST(P, st), expr='angry')
    hr = np.asarray(h['hand_r'], np.float32); hl = np.asarray(h['hand_l'], np.float32); clutch(S, tuple(hr + V(0, .25, .02)), Rx(PI / 2 - .2), 1.15); clutch(S, tuple(hl + V(0, .25, .02)), Rx(PI / 2 - .2), 1.15)
    img = shd(S, dof=(2.5, .05))
    def pan(Pn):
        Pn.big(Pn.w / 2, 70, '$ x10 PRICE', 74, RED)
    return holo(img, S, (0, 4.25, -.3), pan_big('', '$$$ PRICE', None, RED, RED, '', None, 92), (420, 120), k=st / .1, col=RED, top=10)

# ================================================================== s08 Furious, he goes to complain to Enzo Ferrari.
EZ = (.9, 0, -3.55)        # Enzo behind his desk (desk front z ~ -1.3)
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'to', 1.6, 1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((1.0, 3.0, 5.6), (-1.8, 2.3, -.4), 46), ((.6, 2.9, 4.8), (-1.5, 2.35, -.4), 44), pb=1.0); S = OF6(c, lt)
        p, yw, P = I.walk(st, 0, sd * .95, (-3.4, 0, .4), (-1.3, 0, -.4), -.9)
        guy(S, 'ferru', p, yw, P=padd(P, pz(armR=(.4, .3, .9), handR='fist', armL=(.4, .3, .9), handL='fist')), expr='angry')
        img = ofd(S)
        return holo(img, S, (-1.3, 4.1, -.4), pan_big('', 'FURIOUS', None, RED, RED, '', None, 96), (400, 120), k=st / .12, col=RED, top=10)
    c = two(k, 9.0, -.5, 2.9, 46, -1.4, -.3); S = OF6(c, lt)
    guy(S, 'ferru', (-1.3, 0, -.4), -.55, P=ST(pz(armR=(1.2, .2, .3), handR='point', armL=(.4, .3, .9), handL='fist', lean=(.06, 0.), twist=-.15), st), expr='angry', talk=True)
    PE = pz(handR='flat', handL='flat', torso=(.15, 0)); PE = I.reach('enzo', EZ, -.2, PE, 'r', (1.3, 1.27, -2.9)); PE = I.reach('enzo', EZ, -.2, PE, 'l', (.5, 1.27, -2.9))
    guy(S, 'enzo', EZ, -.2, P=PE, expr='sceptic')
    img = ofd(S)
    return holo(img, S, (.9, 4.5, -3.3), pan_big('', 'ENZO FERRARI', None, RED, WHT, '', None, 80), (460, 120), k=(st - .2) / .12, col=RED, top=10)

# ================================================================== s09 And, the way Ferruccio told it, Enzo basically says: stick to your tractors.
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'enzo', 1.7) - .1; t2 = Wd('s09', 'stick', 3.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu((-1.3, 0, -.4), k, .3, y=2.75, ty=.05); S = OF6(c, lt)
        guy(S, 'ferru', (-1.3, 0, -.4), -.3, P=ST(pz(armR=(.9, .3, 1.6), handR='open', armL=(.3, .3, .6), head=(0, .2, 0)), st), expr='sceptic', talk=True)
        img = ofd(S, dof=(2.7, .05))
        return holo(img, S, (-1.3, 4.0, -.4), pan_big('', 'HIS VERSION', None, CYAN, WHT, '', None, 84), (420, 120), k=(st - .4) / .12, top=10)
    if i == 1:
        c = ccu(EZ, k, -.3, y=2.85, ty=.1); S = OF6(c, lt)
        guy(S, 'enzo', EZ, .1, P=ST(pz(armR=(.9, .2, 1.7), handR='open', armL=(.4, .3, .7), head=(-.15, .2, .1), lean=(-.05, 0.)), st), expr='smug', talk=True)
        return ofd(S, dof=(2.8, .05))
    c = cam(k, ((0, 3.0, .2), (EZ[0], 2.75, EZ[2]), 42), ((.2, 3.0, -.3), (EZ[0], 2.8, EZ[2]), 40), pb=1.0); S = OF6(c, lt)
    guy(S, 'enzo', EZ, -.25, P=ST(pz(armR=(1.45, -.05, .1), handR='point', armL=(.9, .2, 1.6), handL='open', head=(-.2, .2, .1), shrug=.4, lean=(.04, 0.)), st), expr='laugh')
    img = ofd(S, dof=(2.4, .05))
    return holo(img, S, (EZ[0], 4.2, EZ[2]), pan_big('', 'STICK TO TRACTORS!', None, RED, WHT, '', None, 70), (520, 120), k=st / .1, col=RED, top=10)

# ================================================================== s10 Rude. And a very bad idea.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'and', .45) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu((-1.3, 0, -.4), k, -.25, y=2.75, ty=.05, d0=2.6, d1=2.4); S = OF6(c, lt)
        guy(S, 'ferru', (-1.3, 0, -.4), -.2, P=ST(pz(armR=(.5, .3, 1.8), handR='fist', armL=(.5, .3, 1.8), handL='fist', shrug=.6, head=(-.05, 0, 0)), st), expr='angry', mouth=.4)
        img = ofd(S, dof=(2.5, .05))
        return bubble(img, S, (-1.3, 3.3, -.4), 'RUDE.', k=st / .08, col=RED, sz=44)
    c = cam(k, ((-1.0, 3.0, 3.2), (-2.4, 2.4, -2.0), 44), ((-1.2, 2.9, 2.7), (-2.4, 2.45, -2.0), 42), pb=1.0); S = OF6(c, lt)
    slam = cl((st - .3) / .08)
    PS = (-3.0, 0, -1.7)
    P = pz(handR='fist', handL='fist', torso=(.3 * slam, 0), head=(-.15, 0, 0))
    P = I.reach('ferru', PS, 1.2, P, 'r', (-2.15, 1.95 - .7 * slam, -2.0))
    guy(S, 'ferru', PS, 1.2, P=P, expr='determined', mouth=.3)
    img = ofd(S)
    img = shakexy(img, 14 * math.exp(-max(0, st - .38) * 7) if st > .38 else 0, lt)
    return holo(img, S, (-3.0, 4.2, -1.7), pan_big('', 'BAD IDEA', None, YEL, YEL, '', None, 92), (420, 120), k=(st - .35) / .1, col=YEL, top=10)

# ================================================================== s11 In 1963, Ferruccio opens his own car factory, not far from Ferrari's.
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'ferruccio', 1.2) - .1; t2 = Wd('s11', 'not', 3.1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.0, 9.0), (0, 2.6, -2.0), 50), ((0, 4.4, 7.8), (0, 2.5, -2.0), 48), pb=1.0); S = HL(c, lt, '63')
        h = guy(S, 'wk1', (-2.0, 0, -.6), .4, P=pz(armR=(.9, .2, 1.4), handR='grab'), expr='happy'); hp = np.asarray(h['hand_r'], np.float32); S.rs.cap(V(*(hp + V(0, -.06, 0))), V(*(hp + V(.05, .34, 0))), .03, M('#c8ccd4', .85))
        h = guy(S, 'wk2', (2.2, 0, -.8), -.4, P=pz(armR=(1.0, .3, 1.2), handR='grab'), expr='happy'); hp = np.asarray(h['hand_r'], np.float32); S.rs.cap(V(*(hp + V(0, -.06, 0))), V(*(hp + V(.05, .34, 0))), .03, M('#c8ccd4', .85))
        img = hld(S)
        return datehit(img, '1963', st - .02, .2, YEL, 1.2)
    if i == 1:
        c = two(k, 6.6, 0, 2.9, 42, -.4, 0); S = HL(c, lt, '63')
        for nm, pp, yy, P in I.handshake('ferru', 'wk1', (0, 0, -.4), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        img = hld(S)
        return holo(img, S, (0, 4.4, -.4), pan_big('', 'HIS OWN FACTORY', None, CYAN, WHT, '', None, 74), (480, 120), k=st / .12, top=10)
    c = cam(k, ((1.8, 2.7, 3.2), (.2, 2.7, -.4), 42), ((1.4, 2.7, 2.7), (.2, 2.75, -.4), 40), pb=1.0); S = HL(c, lt, '63')
    guy(S, 'ferru', (0, 0, -.4), .35, P=ST(pz(armR=(1.55, .5, .1), handR='point', armL=(.4, .3, .6), head=(-.05, .3, 0)), st), expr='smug')
    img = hld(S, dof=(2.9, .05))
    return holo(img, S, (0, 4.0, -.4), pan_big('', 'NEXT TO FERRARI', None, RED, WHT, '', None, 74), (480, 120), k=st / .12, col=RED, top=10)

def pan_shield(Pn):
    cx = Pn.w / 2
    Pn.poly([(cx - 50, 20), (cx + 50, 20), (cx + 50, 80), (cx, 110), (cx - 50, 80)], fill=(232, 192, 64, 255))
    Pn.ell((cx - 28, 45, cx + 28, 85), fill=(20, 20, 24, 255))
    Pn.poly([(cx - 28, 52), (cx - 44, 30), (cx - 18, 46)], fill=(20, 20, 24, 255)); Pn.poly([(cx + 28, 52), (cx + 44, 30), (cx + 18, 46)], fill=(20, 20, 24, 255))
    Pn.big(cx, 150, 'RAGING BULL', 64, YEL)
# ================================================================== s12 His logo? A raging bull. Because his star sign is Taurus.
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'because', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu((0, 0, -.4), k, .3, y=2.75, ty=.05); S = HL(c, lt, '63')
        guy(S, 'ferru', (0, 0, -.4), .1, P=ST(pz(armR=(.5, .4, 1.9), handR='claw', armL=(.5, .4, 1.9), handL='claw', head=(-.1, 0, 0), shrug=.5, lean=(.06, 0.)), st), expr='angry', mouth=.7)
        img = hld(S, dof=(2.7, .05))
        return holo(img, S, (0, 3.9, -.4), pan_shield, (440, 200), k=(st - .7) / .12, col=YEL, top=10)
    c = two(k, 5.6, .2, 2.9, 40, -.4, 0); S = HL(c, lt, '63')
    guy(S, 'ferru', (0, 0, -.4), 0.0, P=ST(pz(armR=(1.0, -.5, 1.9), handR='thumbs', armL=(.3, .3, .6), head=(-.1, 0, .1)), st), expr='smug')
    img = hld(S)
    return holo(img, S, (0, 4.2, -.4), pan_big('', 'TAURUS', None, YEL, WHT, '', None, 96), (400, 120), k=(st - .9) / .12, col=YEL, top=10)

# ================================================================== s13 Three years later, his Miura shocks the world. People call it the first supercar.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'people', 2.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        # WAOUH: the camera sweeps round the orange supercar on a spinning turntable under spotlights
        c = cam(k, ((4.4, 4.0, 5.4), (0, .9, -1.4), 46), ((-4.2, 3.4, 5.0), (0, .9, -1.4), 44), pb=1.0)
        S = HL(c, lt, 'miura', lt * .5)
        add_beam(S, (0, 8.8, -1.4), (0, .2, -1.4), .2, 2.4, '#ffffff', .45)
        img = hld(S, dof=(3.4, .04))
        img = datehit(img, '3 YEARS LATER', st - .02, .2, WHT, 1.0)
        return img
    c = cam(k, ((0, 3.4, 9.4), (0, 1.8, -.6), 46), ((0, 3.2, 8.4), (0, 1.9, -.6), 44), pb=1.0); S = HL(c, lt, 'miura', lt * .5)
    guy(S, 'wk1', (1.15, 0, 1.6), -.3, P=ST(SHOCK, st), expr='shock'); guy(S, 'wk2', (0, 0, -4.3), 0.0, P=ST(SHOCK, st), expr='shock')
    guy(S, 'ferru', (-1.15, 0, 1.6), .3, P=pz(armR=(2.4, .3, .4), handR='open', armL=(2.4, .3, .4), handL='open'), expr='excited')
    img = hld(S)
    return holo(img, S, (0, 4.6, 1.2), pan_big('', 'FIRST SUPERCAR', None, YEL, YEL, '', None, 80), (480, 120), k=st / .12, col=YEL, top=10)

# ================================================================== s14 Today, Lamborghini sells over ten thousand supercars every single year.
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'over', 1.5) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.2, 8.6), (0, 1.3, -2.8), 48), ((0, 3.0, 7.6), (0, 1.35, -2.8), 46), pb=1.0); S = HL(c, lt, 'now')
        img = hld(S)
        return datehit(img, 'TODAY', st - .02, .2, YEL, 1.0)
    c = two(k, 7.0, 0, 2.7, 44, -.3, 0); S = HL(c, lt, 'now')
    for nm, pp, yy, P in I.group_jump(['kid1', 'kid2'], (0, 0, -.3), st, .05, gap=1.3):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, 0, -1.6), st, .05, n=50, power=.8)
    img = hld(S)
    def pan(Pn): Pn.big(Pn.w / 2, 75, counter(100, 10000, st, max(sd * .7, .3)) + '+ / YEAR', 60, GRN)
    return holo(img, S, (0, 4.8, -.3), pan, (500, 140), k=st / .12, col=GRN, top=10)

# ================================================================== s15 And yes... you can still buy a Lamborghini tractor.
@shot('s15')
def s15(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = st / sd
    c = cam(k, ((-.4, 3.0, 5.4), (-.4, 2.1, -1.6), 44), ((.2, 2.8, 4.6), (-.4, 2.2, -1.6), 42), pb=1.0); S = HL(c, lt, 'trac')
    guy(S, 'kid1', (-.1, 0, -.2), .2, P=ST(pz(armR=(1.0, -.4, 1.9), handR='thumbs', armL=(.4, .3, .6), head=(-.1, 0, .1)), st), expr='laugh')
    img = hld(S)
    return holo(img, S, (-1.6, 4.6, -2.0), pan_big('', 'STILL TRACTORS', None, CYAN, WHT, '', None, 80), (460, 120), k=(st - .8) / .12, top=10)

# ================================================================== s16 And it all started because... -> LOOP to frame 0
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'started', .55) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(FR0, k, -.3, y=2.75, ty=.1); S = YD(c, lt)
        guy(S, 'ferru', FR0, .25, P=ST(pz(armR=(1.1, .9, .3), handR='open', armL=(.4, .3, .6), head=(0, -.3, 0)), st), expr='smug', look=(-.6, 0))
        return ydd(S, dof=(2.8, .05))
    kk = cl(st / sd)
    c = cam(kk, ((.2, 2.65, 4.6), (.05, 2.0, -.8), 43), ((.1, 2.6, 4.2), (.05, 2.05, -.8), 42), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
