"""lego_sets.py — Origin Story ep2 (How was LEGO created?) sets + props, same low-poly style as sets_c2.
y up, floor at y=0, sets seen from +z.  All background pieces no_cast (nc).
  workshop(S, t, fire=0, toys=0, era='1916'|'1932'|'1942', smoke=0)  ground workshop_floor(fire)   env WARM_INT (or FIRE_NIGHT)
      back wall z=-4.3, workbench x[-3.6,-.4] z~-2.6 top y=1.3, shelf of toys right x[1,4] z=-4.1; free x[-3,3] z[-1,2.5]
  village(S, t, night=False, burn=0)   ground village_ground(night, burn)   env DAY_DK / FIRE_NIGHT
      houses along z=-5..-8, workshop house at x=0 z=-5 (front z=-3.6); free x[-3,3] z[-2,3]
  plant_hall(S, t, machine=True)        ground hall_floor()   env HALL   (1940s factory with injection machine at (1.6,0,-2.2))
  toyshop(S, t)                        ground shop_floor()   env WARM_INT  counter z=-1.2 top y=1.45 x[-2.4,2.4]
  warehouse(S, t, fire=0)              ground hall_floor(fire)  shelves of wooden toys
  brick_city(S, t)                     ground city_floor()   env NIGHT (modern colourful brick city + giant tower)
Props: brick(S,p,col,nx,nz,yaw,s,tall), yoyo, duck, toycar, ladder, stool, ironing_board, saw, hammer, fire(S,p,t,k,w,seed), smoke(S,p,t,k)
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e02')
from c2lib import *
import c2lib as CL
import r3
import sets_c2 as SX
from sets_c2 import box, tbox, timg, nc, mat, hsh, _hash, tx_brick, tx_stripes, tx_check
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
FIRE_NIGHT = dict(sky=('#120604', '#3a120a'), sun=(-.4, .55, .7), sun_col='#ff9a4a', amb_col='#5a3a5a', fog=0.0, fogc='#200806')
GREY = dict(sky=('#2a2c30', '#5a5c62'), sun=(-.5, .7, .5), sun_col='#d8d4cc', amb_col='#7a7c86', fog=.004, fogc='#5a5c60')
HALL = dict(sky=('#1a1c22', '#3a3e48'), sun=(-.45, .7, .6), sun_col='#ffe6c0', amb_col='#8a8ea8', fog=0.0, fogc='#20222a')
DAYV = dict(sky=('#6aa8e8', '#e8f0f4'), sun=(-.5, .75, .45), sun_col='#fff0d8', amb_col='#a0b0c8', fog=.006, fogc='#d8e4ee')
BRICK_COLS = ['#d8282a', '#f2c418', '#1e5ac8', '#2a9a3a', '#f4f4f0', '#ff7a1a']

def fire_light(S, k=1.0):
    S.L.sun_col = r3.hexc('#ff9a48') * (1.0 + .5 * k)
    S.L.fill = r3.hexc('#5a3048') * .7
    S.L.bounce = r3.hexc('#a03a10') * .5 * k
def grey_light(S):
    S.L.sun_col = r3.hexc('#d8d4cc') * .95
    S.L.fill = r3.hexc('#80828c') * .7
def hall_light(S):
    S.L.sun_col = r3.hexc('#ffe2b8') * 1.1
    S.L.fill = r3.hexc('#7a80a0') * .7
    S.L.bounce = r3.hexc('#4a4038') * .35
def scene3(cam, env, roll=0.0, shake=0.0, lt=0.0, fire=1.0):
    if env in (FIRE_NIGHT, GREY, HALL, DAYV):
        S = sc(cam, env, roll=roll, shake=shake, lt=lt)
        if env is FIRE_NIGHT: fire_light(S, fire)
        elif env is GREY: grey_light(S)
        elif env is HALL: hall_light(S)
        else: SX.day_light(S)
        return S
    return SX.scene2(cam, env, roll=roll, shake=shake, lt=lt)

def _sh(h, k): return SX._shade(h, k)

# ====================================================================== bricks
def brick(S, p, col='#d8282a', nx=4, nz=2, yaw=0.0, s=.25, tall=1.0, em=0.0, tubes=False):
    """generic stud brick; p = bottom centre. stud pitch = s"""
    R = Ry(yaw); P_ = V(*p); h = s * 1.2 * tall
    S.rs.pbox(P_ + V(0, h / 2, 0), V(nx * s / 2 - .004, h / 2, nz * s / 2 - .004), M(col, .35, em), R)
    for i in range(nx):
        for j in range(nz):
            c = R @ V((i - (nx - 1) / 2) * s, 0, (j - (nz - 1) / 2) * s)
            S.rs.cap(P_ + c + V(0, h, 0), P_ + c + V(0, h + s * .2, 0), s * .3, M(col, .4, em))
def brick_stack(S, p, n=6, seed=1, s=.25, yaw=0.0):
    rng = random.Random(seed); y = 0.0
    for k in range(n):
        nx = rng.choice((2, 4, 4)); col = BRICK_COLS[rng.randrange(6)]
        brick(S, (p[0] + rng.uniform(-.06, .06) * s * 4, p[1] + y, p[2]), col, nx, 2, yaw + rng.choice((0, PI / 2)) * 0, s)
        y += s * 1.2

# ====================================================================== wooden toys / tools
def yoyo(S, p, col='#c8402a', s=1.0, yaw=0.0, string=0.0):
    R = Ry(yaw) @ Rx(PI / 2) ; P_ = V(*p)
    for sx in (-1, 1):
        S.rs.cvx(P_ + Ry(yaw) @ V(sx * .045 * s, 0, 0), CL.cvx.hull([(math.cos(a) * .12 * s, math.sin(a) * .12 * s, z) for a in np.linspace(0, 2 * PI, 9)[:-1] for z in (-.03 * s, .03 * s)]), M(col, .4), Ry(yaw) @ Ry(PI / 2))
    S.rs.cap(P_ + Ry(yaw) @ V(-.03 * s, 0, 0), P_ + Ry(yaw) @ V(.03 * s, 0, 0), .04 * s, M('#e8c890', .3))
    if string > 0: S.rs.cap(P_, P_ + V(0, string, 0), .006, M('#f0f0f0', .2))
def duck(S, p, yaw=0.0, s=1.0, col='#f2c418', wheels=True):
    R = Ry(yaw); P_ = V(*p)
    S.rs.cvx(P_ + V(0, .16 * s, 0), CL.cvx.hull([(x * s, y * s, z * s) for x in (-.09, .09) for (y, z) in ((-.06, -.2), (.08, -.22), (.1, .05), (-.06, .14), (.0, .16), (.12, -.1))]), M(col, .3), R)
    S.rs.cvx(P_ + R @ V(0, .34 * s, .1 * s), CL.cvx.hull([(math.cos(a) * .085 * s, math.sin(a) * .085 * s, z) for a in np.linspace(0, 2 * PI, 7)[:-1] for z in (-.07 * s, .07 * s)]) if False else CL.cvx.hull([(x * s, y * s, z * s) for x in (-.07, .07) for y in (-.07, .08) for z in (-.07, .07)] + [(0, .1 * s, 0)]), M(col, .3), R)
    S.rs.cvx(P_ + R @ V(0, .32 * s, .2 * s), CL.cvx.hull([(-.04 * s, .02 * s, 0), (.04 * s, .02 * s, 0), (-.04 * s, -.03 * s, 0), (.04 * s, -.03 * s, 0), (0, -.005 * s, .1 * s)]), M('#ff7a1a', .3), R)   # beak
    for sx in (-1, 1): S.rs.pbox(P_ + R @ V(sx * .072 * s, .36 * s, .14 * s), V(.008, .018, .018) * s, M('#141418', .3), R)
    if wheels:
        for sx in (-1, 1):
            for z in (-.12, .1): S.rs.cap(P_ + R @ V(sx * .1 * s, .05 * s, z * s), P_ + R @ V(sx * .13 * s, .05 * s, z * s), .05 * s, M('#6a3a20', .3))
def toycar(S, p, yaw=0.0, s=1.0, col='#2a6ac8'):
    R = Ry(yaw); P_ = V(*p)
    S.rs.pbox(P_ + V(0, .12 * s, 0), V(.12, .06, .24) * s, M(col, .3), R)
    S.rs.cvx(P_ + R @ V(0, .2 * s, -.03 * s), CL.cvx.hull([(x * s, y * s, z * s) for x in (-.1, .1) for (y, z) in ((0, -.14), (0, .12), (.1, -.08), (.1, .05))]), M(_sh(col, 1.15), .3), R)
    for sx in (-1, 1):
        for z in (-.15, .15): S.rs.cap(P_ + R @ V(sx * .12 * s, .06 * s, z * s), P_ + R @ V(sx * .15 * s, .06 * s, z * s), .06 * s, M('#1e1a16', .3))
def ladder(S, p, yaw=0.0, h=3.2, lean=.18, col='#c89a5a'):
    R = Ry(yaw) @ Rx(-lean); P_ = V(*p)
    for sx in (-1, 1): S.rs.pbox(P_ + R @ V(sx * .3, h / 2, 0), V(.04, h / 2, .03), M(col, .2), R)
    for k in range(int(h / .35)): S.rs.pbox(P_ + R @ V(0, .3 + k * .35, 0), V(.3, .025, .025), M(_sh(col, .9), .2), R)
def stool(S, p, yaw=0.0, col='#b07a44', s=1.0):
    R = Ry(yaw); P_ = V(*p)
    S.rs.cvx(P_ + V(0, .78 * s, 0), CL.cvx.hull([(math.cos(a) * .26 * s, y, math.sin(a) * .26 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (-.04 * s, .04 * s)]), M(col, .25), R)
    for a in (0, 2.1, 4.2):
        d = R @ V(math.cos(a) * .17 * s, 0, math.sin(a) * .17 * s)
        S.rs.cap(P_ + d + V(0, .75 * s, 0), P_ + d * 1.5, .03 * s, M(_sh(col, .85), .2))
def ironing_board(S, p, yaw=0.0, col='#d8c8a8', folded=True):
    R = Ry(yaw); P_ = V(*p)
    if folded:   # leaning against a wall
        S.rs.cvx(P_ + V(0, 1.0, 0), CL.cvx.hull([(x, y, z) for z in (-.02, .02) for (x, y) in ((-.2, -.95), (.2, -.95), (.2, .7), (0, 1.0), (-.2, .7))]), M(col, .2), R @ Rx(-.15))
        S.rs.cap(P_ + R @ V(-.12, .1, .1), P_ + R @ V(.12, 1.6, .2), .02, M('#6a4a2a', .3))
    else:
        S.rs.cvx(P_ + V(0, .95, 0), CL.cvx.hull([(x, y, z) for y in (-.02, .02) for (x, z) in ((-.2, -.95), (.2, -.95), (.2, .7), (0, 1.0), (-.2, .7))]), M(col, .2), R)
        for a in (-1, 1): S.rs.cap(P_ + R @ V(0, .93, a * .5), P_ + R @ V(0, 0, -a * .5), .025, M('#6a4a2a', .3))
def saw(S, p, R):
    S.rs.cvx(V(*p), CL.cvx.hull([(-.03, -.08, 0), (-.03, .08, 0), (.6, .02, 0), (.6, -.05, 0), (-.03, -.08, .006), (-.03, .08, .006), (.6, .02, .006), (.6, -.05, .006)]), M('#c8ccd4', .7), R)
    S.rs.pbox(V(*p) + R @ V(-.11, 0, 0), V(.08, .07, .02), M('#8a4a24', .3), R)
def hammer(S, p, R):
    S.rs.pbox(V(*p), V(.025, .22, .025), M('#a06a3a', .3), R)
    S.rs.pbox(V(*p) + R @ V(0, .22, 0), V(.1, .04, .04), M('#4a4c54', .7), R)
def plank(S, p, R, L=1.4, col='#c89a5a'):
    S.rs.pbox(V(*p), V(L / 2, .04, .12), M(col, .2), R)
def shavings(S, cx, cz, n=26, seed=2, r=1.4, col='#e8c890'):
    rng = random.Random(seed)
    def f():
        for k in range(n):
            x = cx + rng.uniform(-r, r); z = cz + rng.uniform(-r * .6, r * .6); a = rng.uniform(0, 6)
            S.rs.cvx(V(x, .03, z), CL.cvx.hull([(math.cos(b) * .09, .03 + .02 * math.sin(b * 2), math.sin(b) * .05) for b in np.linspace(0, 5, 6)] + [(0, 0, 0)]), M(_sh(col, .85 + .3 * rng.random()), .2), Ry(a))
    nc(S, f)

# ====================================================================== fire + smoke
def fire(S, p, t, k=1.0, w=1.0, seed=0, n=7):
    """faceted flickering flames (emissive), k = size 0..1+, w = spread"""
    if k <= .02: return
    rng = random.Random(seed)
    def f():
        for i in range(n):
            ph = rng.uniform(0, 6); x = p[0] + rng.uniform(-1, 1) * w * .6; z = p[2] + rng.uniform(-.4, .4) * w
            hh = k * (1.0 + .6 * rng.random()) * (1 + .22 * math.sin(t * 13 + ph) + .12 * math.sin(t * 23 + ph * 2))
            ww = .28 * k ** .5 * (.8 + .5 * rng.random()) * w ** .3
            tip = (.12 * math.sin(t * 9 + ph), hh, .05 * math.cos(t * 7 + ph))
            pts = [(math.cos(a) * ww, 0, math.sin(a) * ww) for a in np.linspace(0, 2 * PI, 6)[:-1]] + [(math.cos(a) * ww * .6, hh * .45, math.sin(a) * ww * .6) for a in np.linspace(.5, 2 * PI + .5, 5)[:-1]] + [tip]
            sh = CL.cvx.hull(pts); R = Ry(ph + t * .5)
            S.rs.cvx(V(x, p[1], z), sh, M('#ff5a14', .1, 1.5), R)
            pts2 = [(a * .55, b * .5, c * .55) for a, b, c in pts]
            S.rs.cvx(V(x, p[1] + .02, z + .08), CL.cvx.hull(pts2), M('#ffd040', .1, 2.0), R)
        for i in range(int(6 * k)):   # embers
            ph = rng.uniform(0, 6); u = (t * .7 + ph) % 1.0
            S.rs.pbox(V(p[0] + rng.uniform(-1, 1) * w + .3 * math.sin(t * 2 + ph), p[1] + u * 3.5 * k, p[2] + rng.uniform(-.3, .3)), V(.03, .03, .03), M('#ffb030', .1, 2.0), Rz(ph + t))
    nc(S, f)
def smoke(S, p, t, k=1.0, w=1.0, seed=3, n=6):
    if k <= .02: return
    rng = random.Random(seed)
    def f():
        for i in range(n):
            ph = rng.uniform(0, 1); u = (t * .25 + ph) % 1.0
            s = (.15 + u * .45) * k
            S.rs.pbox(V(p[0] + rng.uniform(-1, 1) * w + u * .8, p[1] + u * 4.5 * k, p[2] + rng.uniform(-.5, .5)), V(s, s, s), M(_sh('#2a2428', 1 - u * .3), .05), Ry(ph * 6 + t * .3) @ Rx(ph * 3))
    nc(S, f)

# ====================================================================== workshop interior
def _plank_wall(lp, n, col, tp, sz):
    y = lp[:, 1]; x = lp[:, 0]
    row = np.floor((y + 50) / .5)
    v = .85 + .25 * _hash(row, np.floor((x + 50) / 2.4 + row * .37), 3.0)
    gap = ((y + 50) / .5 - row) < .05
    c = np.asarray(r3.hexc(tp.get('c', '#7a4a2a')), np.float32)
    return np.where(gap[:, None], c[None] * .45, c[None] * v[:, None]).astype(np.float32)
def workshop(S, t=0.0, fire_k=0.0, toys=0, era='1916', smoke_k=0.0, burnt=0.0):
    wallc = '#7a4a2a' if burnt < .5 else '#2a1c16'
    def shell():
        S.rs.box(V(0, 5, -4.4), V(8, 5, .1), mat('#ffffff', .1, 0, _plank_wall, dict(c=wallc)))
        for x in (-7.2, 7.2): S.rs.box(V(x, 5, 0), V(.15, 5, 6), mat('#ffffff', .1, 0, _plank_wall, dict(c=_sh(wallc, .85))))
        box(S, (0, 9.6, 0), (8, .1, 6), '#3a2418')
        for x in range(-6, 7, 2): box(S, (x, 9.3, -.5), (.15, .22, 5.5), '#4a2a18', .2)
        for x in (-6.4, 6.4): box(S, (x, 5, -4.2), (.2, 5, .2), '#4a2a18', .2)
        # window (back wall), daylight or night
        wx = 3.8
        box(S, (wx, 5.2, -4.3), (1.3, 1.1, .04), '#ffe6b0' if era != '1942' else '#1a2a5a', .1, em=.9 if era != '1942' else .5)
        for d in (-1, 1): box(S, (wx + d * .65, 5.2, -4.25), (.04, 1.1, .05), '#3a2418')
        box(S, (wx, 5.2, -4.25), (1.3, .04, .05), '#3a2418')
        box(S, (wx, 4.05, -4.15), (1.45, .06, .2), '#5a3a22', .2)
        # wall tools rack behind bench
        box(S, (-2.0, 4.2, -4.25), (1.6, .9, .04), '#9a6a3e', .15)
        for k in range(5):
            S.rs.cap(V(-3.2 + k * .6, 4.9, -4.18), V(-3.2 + k * .6, 4.9, -4.0), .025, M('#3a3a40', .6))
        saw(S, (-3.0, 4.4, -4.15), Rz(-.3)); saw(S, (-1.1, 4.5, -4.15), Rz(.2) @ Ry(PI))
        hammer(S, (-2.1, 4.3, -4.12), Rz(.15)); hammer(S, (-1.7, 4.25, -4.12), Rz(-.2))
        for k in range(4): S.rs.pbox(V(-2.9 + k * .3, 3.75, -4.15), V(.03, .18, .02), M(('#c8ccd4', '#a06a3a')[k % 2], .5))
        # ladders + ironing boards leaning on the walls
        ladder(S, (-5.6, 0, -3.7), .2, 3.6); ladder(S, (-4.7, 0, -3.8), -.1, 3.2, col='#b8884a')
        ironing_board(S, (5.8, 0, -3.6), -.3); ironing_board(S, (6.4, 0, -3.0), -.9, '#c8b898')
        # shelf of toys (right)
        for k in range(3):
            y = 1.6 + k * 1.05
            box(S, (2.6, y, -3.95), (1.7, .05, .32), '#6a4428', .2)
        for k in range(2): box(S, (.9 + k * 3.4, 2.6, -3.95), (.06, 1.6, .3), '#5a3a22', .2)
        if toys:
            rng = random.Random(5)
            for k in range(3):
                y = 1.65 + k * 1.05
                for j in range(5):
                    x = 1.3 + j * .62; kind = (j + k) % 3
                    if kind == 0: duck(S, (x, y, -3.85), .4, .85, ('#f2c418', '#e8a020', '#f4d040')[j % 3])
                    elif kind == 1: toycar(S, (x, y, -3.85), PI / 2, 1.1, ('#2a6ac8', '#c8402a', '#3a8a3a')[j % 3])
                    else: yoyo(S, (x, y + .14, -3.85), ('#c8402a', '#2a6ac8', '#e8c040')[j % 3])
        else:
            for k in range(3):
                for j in range(4): box(S, (1.3 + j * .7, 1.75 + k * 1.05, -3.9), (.22, .1, .22), ('#c8a070', '#a87a4a')[j % 2], .2)
        # stools stacked + plank pile (left back)
        stool(S, (-6.0, 0, -1.6), .3); stool(S, (-6.0, .82, -1.6), 1.0, '#a87040')
        for k in range(5): plank(S, (5.6, .06 + k * .085, -1.4), Ry(1.45 + .03 * k), 2.6, ('#c89a5a', '#b8884a')[k % 2])
        # hanging lamp
        S.rs.cap(V(0, 9.5, -.5), V(0, 7.4, -.5), .015, M('#1a1a1a'))
        S.rs.cvx(V(0, 7.25, -.5), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((.12, .15), (.45, -.1))]), M('#3a4a3a', .4), None)
        S.rs.ell(V(0, 7.1, -.5), V(.12, .1, .12), M('#ffe0a0', .1, 1.5 if burnt < .5 else 0))
    nc(S, shell)
    # workbench (left) with planks, tools, shavings
    def bench():
        box(S, (-2.0, 1.25, -2.6), (1.8, .07, .6), '#a8743e', .25)
        for x in (-3.6, -.45):
            for z in (-3.05, -2.15): box(S, (x, .6, z), (.07, .6, .07), '#6a4428', .2)
        box(S, (-2.0, .35, -2.6), (1.7, .04, .5), '#7a5030', .2)
        plank(S, (-2.4, 1.36, -2.5), Ry(.08), 1.6)
        S.rs.pbox(V(-3.3, 1.45, -2.4), V(.12, .12, .2), M('#3a3a42', .6))   # vice
        hammer(S, (-1.0, 1.36, -2.3), Rz(PI / 2) @ Ry(.3))
        saw(S, (-1.7, 1.34, -2.75), Rx(PI / 2) @ Rz(.1))
        for k in range(6): S.rs.cvx(V(-2.9 + k * .35, 1.34, -2.2 + .1 * math.sin(k)), CL.cvx.hull([(math.cos(b) * .07, .02 * math.sin(b * 2), math.sin(b) * .04) for b in np.linspace(0, 5, 6)] + [(0, 0, 0)]), M('#f0d098', .2), Ry(k))
        if toys: duck(S, (-.9, 1.32, -2.75), .6, .9); toycar(S, (-2.0, 1.32, -2.9), .3, 1.1, '#c8402a')
    nc(S, bench)
    shavings(S, -1.6, -1.2, 22, 2, 2.0)
    # sawhorse + ladder in progress (mid-left)
    def horse():
        for z in (-.9, .1):
            S.rs.pbox(V(-4.6, .9, z), V(.6, .05, .06), M('#8a5a30', .2))
            for sx in (-1, 1): S.rs.cap(V(-4.6 + sx * .45, .88, z), V(-4.6 + sx * .6, 0, z + .2), .04, M('#7a4a28', .2))
        if era == '1916': ladder(S, (-4.6, 1.0, -.4), PI / 2, 2.4, lean=PI / 2 - .02)
        else: plank(S, (-4.6, 1.0, -.4), Ry(PI / 2) , 1.8)
    nc(S, horse)
    if fire_k > 0:
        fire(S, (-2.0, 1.32, -2.6), t, fire_k * 1.2, 1.6, 1, 6)
        fire(S, (2.6, 0, -3.6), t + 1, fire_k * 1.5, 2.0, 2, 6)
        fire(S, (-5.2, 0, -3.2), t + 2, fire_k * 1.3, 1.2, 3, 5)
    if smoke_k > 0: smoke(S, (0, 4.0, -3.0), t, smoke_k, 4.0)
def workshop_floor(fire_k=0.0, burnt=0.0):
    a = r3.hexc('#6a4428' if burnt < .5 else '#2a1e18'); b = r3.hexc('#5a3a22' if burnt < .5 else '#241812'); gap = r3.hexc('#2a160c')
    warm = r3.hexc('#ffb060'); fc = r3.hexc('#ff6a20'); sh = r3.hexc('#e8c890')
    def f(x, z):
        pl = np.floor((x + 50) / .55)
        var = .82 + .3 * _hash(pl, np.floor((z + 50) / 3.0 + pl * .3), 2.0)
        col = np.where((_hash(pl, 1.0, 4.0) > .5)[:, None], a[None], b[None]) * var[:, None]
        col = np.where((((x + 50) / .55 - pl) < .05)[:, None], gap[None], col)
        dust = (_hash(np.floor(x * 7), np.floor(z * 7), 9.0) > .9) & (np.abs(x + 1.6) < 2.2) & (np.abs(z + 1.2) < 1.4)
        col = np.where(dust[:, None], col * .5 + sh[None] * .35, col)
        g = np.exp(-((x) ** 2 / 6.0 + (z + .5) ** 2 / 4.0)) * .7 * (1 - burnt)
        col = col * (1 + g[:, None] * warm[None] * .9)
        if fire_k > 0:
            gf = np.exp(-((x) ** 2 / 14 + (z + 3) ** 2 / 6)) * 1.6 * fire_k
            col = col * (1 + gf[:, None] * fc[None])
        return col.astype(np.float32)
    return f

# ====================================================================== village (Billund)
def house(S, x, z, w=2.4, h=2.6, d=2.2, col='#e8d8b8', roof='#9a3a2a', lit=0.0, seed=0, yaw=0.0):
    R = Ry(yaw); P_ = V(x, 0, z)
    S.rs.pbox(P_ + V(0, h / 2, 0), V(w / 2, h / 2, d / 2), M(col, .1), R)
    S.rs.cvx(P_ + V(0, h, 0), CL.cvx.hull([(sx * (w / 2 + .2), 0, sz * (d / 2 + .25)) for sx in (-1, 1) for sz in (-1, 1)] + [(sx * (w / 2 + .2), w * .42, 0) for sx in (-1, 1)]), M(roof, .15), R)
    S.rs.pbox(P_ + R @ V(w * .25, h + w * .35, -d * .15), V(.15, .4, .15), M(_sh(col, .7), .1), R)    # chimney
    S.rs.pbox(P_ + R @ V(0, .7, d / 2 + .01), V(.3, .7, .03), M('#5a3420', .2), R)
    for sx in (-1, 1):
        wc = '#ffd890' if hsh(seed, sx) < lit else '#2a3448'
        S.rs.pbox(P_ + R @ V(sx * w * .3, h * .55, d / 2 + .01), V(.28, .3, .02), M(wc, .3, .9 if wc == '#ffd890' else 0), R)
        S.rs.pbox(P_ + R @ V(sx * w * .3, h * .55, d / 2 + .03), V(.3, .03, .02), M('#f0f0f0'), R)
def village(S, t=0.0, night=False, burn=0.0, sign=None):
    def bg():
        cols = ['#e8d8b8', '#f0e6d0', '#d8c0a0', '#c8d0c8', '#e8c8a8', '#f2ead8']
        for i, x in enumerate((-9, -6.2, 6.0, 9.0, 12, -12)):
            house(S, x, -6.5 - (i % 2) * 1.5, 2.6, 2.4 + .3 * (i % 3), 2.4, cols[i], ('#9a3a2a', '#7a2a22', '#5a4a3a')[i % 3], .8 if night else 0, i)
        for i, x in enumerate((-14, -4, 4, 15)):
            house(S, x, -14, 3.0, 2.8, 2.6, cols[(i + 2) % 6], '#6a2a22', .7 if night else 0, i + 9)
        for i, (x, z) in enumerate(((-3.6, -9), (3.6, -9.5), (-7.5, -3.5), (7.8, -3.0), (-11, -9), (10.5, -9))):
            SX.lowtree(S, x, z, 1.1, i, '#2a5a2a' if night else '#3f8a4a')
        # fence + cobbled lane
        SX.fence_wood(S, -9, -3.2, -2.4, 1.0)
        SX.fence_wood(S, 3.2, 9, -2.4, 1.0)
        # distant field / hills
        box(S, (0, .6, -26), (40, .6, .5), '#1a2a1a' if night else '#6a9a5a')
        for k in range(5): S.rs.ell(V(-24 + k * 12, 0, -30), V(9, 3.2 + k % 2, 3), M('#14201a' if night else '#5a8a5a', .05))
        if night:
            for k in range(30): S.rs.pbox(V(-20 + k * 1.4, 10 + 3 * hsh(k), -34), V(.04, .04, .04), M('#ffffff', .1, 1.0 if (t * 2 + k) % 3 > .3 else .2))
    nc(S, bg)
    # Ole's house + workshop (centre)
    house(S, 0, -5.0, 4.2, 3.0, 2.8, '#e6d2b0' if burn < .9 else '#3a2a22', '#8a3a28' if burn < .9 else '#2a1a14', 1.0 if night else 0, 42)
    if sign:
        tbox(S, (0, 3.0 + .55, -3.55), (1.2, .28, .04), '#ffffff', timg('sign_' + sign, lambda: SX._sign_img(sign, (512, 120), '#f4ead0', '#7a2a1a', fs=80, border='#7a2a1a')))
    if burn > 0:
        fire(S, (-1.2, 2.6, -4.6), t, burn * 1.8, 1.6, 4, 6); fire(S, (1.3, 0, -3.6), t + .5, burn * 1.6, 1.3, 5, 5)
        smoke(S, (0, 4.6, -5.2), t, burn, 2.0, 7)
def village_ground(night=False, burn=0.0):
    g1 = r3.hexc('#2a3a2a' if night else '#6aa04a'); g2 = r3.hexc('#243424' if night else '#5a9040')
    c1 = r3.hexc('#4a4450' if night else '#a89a88'); c2 = r3.hexc('#3a3440' if night else '#968878'); fc = r3.hexc('#ff6a20')
    def f(x, z):
        gr = np.where((_hash(np.floor(x * 2), np.floor(z * 2), 1.0) > .5)[:, None], g1[None], g2[None])
        lane = np.abs(x) < 2.6 + .0 * z
        road = (z > -2.3) & (z < 4)
        cb = np.where((((np.floor(x / .45) + np.floor(z / .3)) % 2) == 0)[:, None], c1[None], c2[None]) * (.9 + .2 * _hash(np.floor(x / .45), np.floor(z / .3), 3.0))[:, None]
        col = np.where((lane | road)[:, None], cb, gr)
        if burn > 0:
            gf = np.exp(-((x) ** 2 / 10 + (z + 4) ** 2 / 6)) * 1.8 * burn
            col = col * (1 + gf[:, None] * fc[None])
        return col.astype(np.float32)
    return f

# ====================================================================== 1940s factory hall + injection machine
def injection_machine(S, p, t=0.0, s=1.0, run=1.0, out_bricks=True):
    P_ = V(*p); R = Ry(0)
    g = '#3e5a4a'; g2 = '#2e4438'; st = '#8a8e96'
    S.rs.pbox(P_ + V(0, .5, 0) * s, V(2.4, .5, .7) * s, M(g2, .3))                      # base
    S.rs.pbox(P_ + V(.6, 1.45, 0) * s, V(1.5, .45, .55) * s, M(g, .35))                 # body
    S.rs.cap(P_ + V(-1.9, 1.6, 0) * s, P_ + V(-.9, 1.6, 0) * s, .32 * s, M(st, .7))     # barrel (injection cylinder)
    for k in range(5): S.rs.cap(P_ + V(-1.8 + k * .2, 1.6, 0) * s, P_ + V(-1.74 + k * .2, 1.6, 0) * s, .36 * s, M('#c86a2a', .4, .25 + .2 * math.sin(t * 4 + k)))   # heater bands
    S.rs.cvx(P_ + V(-1.4, 2.0, 0) * s, CL.cvx.hull([(x * s, y * s, z * s) for (x, z) in ((-.35, -.35), (.35, -.35), (.35, .35), (-.35, .35)) for y in (.8,)] + [(x * s, 0, z * s) for (x, z) in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))]), M('#6a7a72', .4))   # hopper
    for k in range(3): S.rs.ell(P_ + V(-1.4 + (k - 1) * .15, 2.8, (k % 2) * .1) * s, V(.08, .05, .08) * s, M(BRICK_COLS[k], .3))   # granules
    # tie bars + mould plates
    for y in (1.15, 1.75):
        for z in (-.35, .35): S.rs.cap(P_ + V(.0, y, z) * s, P_ + V(1.9, y, z) * s, .05 * s, M('#c8ccd4', .8))
    m = .15 * (1 + math.sin(t * 3 * run)) * run
    S.rs.pbox(P_ + V(.6 + m, 1.45, 0) * s, V(.12, .55, .55) * s, M('#5a5e66', .6))
    S.rs.pbox(P_ + V(1.9, 1.45, 0) * s, V(.15, .6, .6) * s, M('#4a4e56', .6))
    # control panel with gauges + lamp
    S.rs.pbox(P_ + V(1.0, 2.2, .45) * s, V(.5, .3, .08) * s, M('#2a2c30', .3))
    for k in range(3):
        S.rs.cap(P_ + V(.65 + k * .35, 2.25, .53) * s, P_ + V(.65 + k * .35, 2.25, .56) * s, .1 * s, M('#f0ece0', .4, .3))
        a = .8 * math.sin(t * 2 + k) * run
        S.rs.pbox(P_ + V(.65 + k * .35 + .04 * math.sin(a), 2.25 + .04 * math.cos(a), .57) * s, V(.008, .045, .005) * s, M('#c82020'), Rz(-a))
    S.rs.ell(P_ + V(1.45, 2.4, .5) * s, V(.06, .06, .06) * s, M('#40ff60' if run else '#ff3020', .2, 1.4 if (t * 2) % 1 < .6 else .4))
    # pipes + chute
    S.rs.cap(P_ + V(-2.2, 1.0, -.5) * s, P_ + V(-2.2, 4.0, -.5) * s, .08 * s, M('#6a6e76', .6))
    S.rs.cap(P_ + V(-2.2, 4.0, -.5) * s, P_ + V(2.2, 4.0, -.5) * s, .08 * s, M('#6a6e76', .6))
    S.rs.pbox(P_ + V(2.55, .75, .2) * s, V(.4, .05, .5) * s, M(st, .6), Rz(-.35))
    if out_bricks:
        for k in range(4): brick(S, (p[0] + (2.8 + .22 * k) * s, (.4 - .12 * k) * s + .02, p[2] + (.1 * (k % 2)) * s), BRICK_COLS[k], 2, 2, .3 * k, .16 * s)
    S.rs.pbox(P_ + V(3.2, .25, .2) * s, V(.45, .25, .45) * s, M('#7a5a3a', .2))   # bin
    for k in range(6): brick(S, (p[0] + (3.0 + .15 * (k % 3)) * s, .5 * s, p[2] + (.05 + .15 * (k // 3)) * s), BRICK_COLS[(k + 2) % 6], 2, 2, k, .14 * s)
def plant_hall(S, t=0.0, machine=True, crates=True):
    def shell():
        S.rs.box(V(0, 5, -4.6), V(9, 5, .1), mat('#ffffff', .1, 0, tx_brick, dict(bw=.6, bh=.25, mortar='#3a2a24')))
        for x in (-8, 8): box(S, (x, 5, 0), (.15, 5, 6), '#5a4a44', .1)
        for k in range(4):   # tall factory windows
            x = -6 + k * 4
            box(S, (x, 5.5, -4.48), (1.2, 2.0, .03), '#c8d8e8', .1, em=.55)
            for d in (-.6, 0, .6): box(S, (x + d, 5.5, -4.44), (.04, 2.0, .04), '#2a2c30')
            for d in (-1, 0, 1): box(S, (x, 5.5 + d, -4.44), (1.2, .04, .04), '#2a2c30')
        box(S, (0, 9.6, 0), (9, .1, 6), '#2a2c32')
        for x in range(-8, 9, 4): box(S, (x, 9.0, -.5), (.12, .3, 5.5), '#3a3c44', .4)
        for x in (-4, 4):
            S.rs.cap(V(x, 9.5, .5), V(x, 7.6, .5), .015, M('#1a1a1a'))
            S.rs.cvx(V(x, 7.45, .5), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((.1, .15), (.5, -.1))]), M('#4a5a4a', .4), None)
            S.rs.ell(V(x, 7.3, .5), V(.14, .1, .14), M('#ffe0a0', .1, 1.5))
        if crates:
            for k in range(6):
                x = -7 + (k % 3) * .95; y = .45 + (k // 3) * .9
                box(S, (x, y, -3.6), (.45, .45, .45), ('#a8784a', '#946a40')[k % 2], .2)
            box(S, (6.5, 1.2, -3.8), (1.0, 1.2, .4), '#3a4a3a', .3)   # cabinet
    nc(S, shell)
    if machine: injection_machine(S, (1.2, 0, -2.4), t)
def hall_floor(fire_k=0.0):
    a = r3.hexc('#4a4a50'); b = r3.hexc('#44444a'); ln = r3.hexc('#e8c020'); fc = r3.hexc('#ff6a20')
    def f(x, z):
        k = ((np.floor(x / 1.5) + np.floor(z / 1.5)) % 2) == 0
        col = np.where(k[:, None], a[None], b[None]) * (.9 + .15 * _hash(np.floor(x * 3), np.floor(z * 3), 2.0))[:, None]
        stripe = (np.abs(z + .9) < .06) & (np.abs(x) < 6)
        col = np.where(stripe[:, None], ln[None] * .8, col)
        if fire_k > 0:
            gf = np.exp(-((x) ** 2 / 16 + (z + 3) ** 2 / 6)) * 1.8 * fire_k
            col = col * (1 + gf[:, None] * fc[None])
        return col.astype(np.float32)
    return f

# ====================================================================== toy shop
def toyshop(S, t=0.0, bricks_on=True):
    def shell():
        S.rs.box(V(0, 5, -4.4), V(8, 5, .1), mat('#ffffff', .1, 0, tx_stripes, dict(cols=['#5a6a4a', '#4e5e42'], w=.5)))
        for x in (-7.2, 7.2): box(S, (x, 5, 0), (.15, 5, 6), '#4e5e42', .1)
        box(S, (0, 9.6, 0), (8, .1, 6), '#2a2418')
        tbox(S, (0, 6.4, -4.25), (2.2, .45, .05), '#ffffff', timg('legetoj', lambda: SX._sign_img('LEGETØJ', (720, 150), '#2a1a12', '#f2c418', fs=100, border='#f2c418')), em=.5)
        for k in range(3):
            y = 2.2 + k * 1.2
            box(S, (0, y, -4.0), (5.5, .05, .32), '#6a4428', .2)
            for j in range(9):
                x = -5 + j * 1.25; kind = (j + k) % 3
                if kind == 0: duck(S, (x, y + .05, -3.95), .3, .9, ('#f2c418', '#e8a020')[j % 2])
                elif kind == 1: toycar(S, (x, y + .05, -3.95), PI / 2, 1.2, ('#2a6ac8', '#c8402a', '#3a8a3a')[j % 3])
                else: yoyo(S, (x, y + .2, -3.95), ('#c8402a', '#2a6ac8', '#e8c040')[j % 3])
        for x in (-3.5, 3.5):
            S.rs.cap(V(x, 9.5, 0), V(x, 7.6, 0), .015, M('#1a1a1a'))
            S.rs.ell(V(x, 7.4, 0), V(.2, .14, .2), M('#ffe0a0', .1, 1.4))
        SX.plant(S, (6.2, 0, -3.2), 1.1, 3)
    nc(S, shell)
    # counter
    box(S, (0, .7, -1.4), (2.6, .7, .5), '#7a4a2a', .2)
    box(S, (0, 1.43, -1.4), (2.7, .05, .6), '#a8743e', .3)
    S.rs.pbox(V(-1.9, 1.7, -1.5), V(.32, .22, .28), M('#3a3a40', .5))   # register
    S.rs.pbox(V(-1.9, 1.98, -1.4), V(.22, .06, .02), M('#e8e0c0', .2, .4))
    if bricks_on:   # box of plastic bricks on the counter
        S.rs.pbox(V(.6, 1.6, -1.35), V(.45, .14, .32), M('#e8e0d0', .3))
        for k in range(6): brick(S, (.3 + (k % 3) * .3, 1.75, -1.5 + (k // 3) * .28), BRICK_COLS[k], 2, 2, .2 * k, .12)
def shop_floor():
    a = r3.hexc('#3a2a20'); b = r3.hexc('#e8dcc4')
    def f(x, z):
        k = ((np.floor(x / .8) + np.floor(z / .8)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32) * (1 + .4 * np.exp(-(x ** 2 + (z + 1) ** 2) / 8))[:, None]
    return f

# ====================================================================== warehouse full of wooden toys
def warehouse(S, t=0.0, fire_k=0.0):
    def shell():
        box(S, (0, 5, -6.0), (10, 5, .1), '#3a2a22', .1)
        box(S, (0, 9.8, 0), (10, .1, 8), '#1e1612')
        for x in range(-9, 10, 3): box(S, (x, 9.4, -1), (.15, .3, 7), '#3a2418', .2)
        for r_ in range(3):
            z = -5.2 + r_ * 0.0
            for col in range(4):
                x = -7.5 + col * 5
                for lv in range(4):
                    y = .2 + lv * 1.6
                    box(S, (x, y, -5.0), (2.1, .05, .6), '#5a3a22', .2)
                    for j in range(5):
                        box(S, (x - 1.6 + j * .8, y + .35, -5.0), (.33, .3, .45), ('#a8784a', '#946a40', '#b8885a')[(j + lv) % 3], .2)
                        if (j + lv + col) % 2 == 0: duck(S, (x - 1.6 + j * .8, y + .65, -4.75), .2, .55)
                for sx in (-1, 1): box(S, (x + sx * 2.1, 3.2, -5.0), (.07, 3.2, .62), '#4a2a18', .2)
        for k in range(8):
            x = -6 + k * 1.7
            box(S, (x, .4, -2.4 + (k % 2) * .6), (.4, .4, .4), ('#a8784a', '#946a40')[k % 2], .2)
            if k % 2: toycar(S, (x, .8, -2.4 + .6), .3 * k, 1.3, ('#2a6ac8', '#c8402a')[k % 4 // 2])
    nc(S, shell)
    if fire_k > 0:
        for j, x in enumerate((-6, -2.5, 1.5, 5.5)):
            fire(S, (x, 0, -4.4), t + j, fire_k * (1.6 + .5 * (j % 2)), 2.0, 10 + j, 6)
        smoke(S, (0, 4.5, -4.5), t, fire_k * 1.2, 5.0, 11, 8)

# ====================================================================== modern brick city (ending)
def brick_city(S, t=0.0, tower_n=14, build=1.0):
    def bg():
        rng = random.Random(7)
        for i in range(16):   # brick buildings: stacked bricks, lit
            x = -10 + i * 1.35; z = -5.5 - (i % 3) * 1.4; hN = 3 + (i * 7) % 6
            col = BRICK_COLS[i % 6]
            for k in range(hN):
                brick(S, (x, k * .5, z), col if k % 3 else _sh(col, .8), 2, 2, 0, .45 * .9)
            S.rs.pbox(V(x, hN * .5 * .6, z + .42), V(.18, hN * .5 * .25, .01), M('#ffe8a0', .2, .9))
        SX.city_outside(S, t, z0=-22, cars=False, plane=True)
    nc(S, bg)
    # giant tower (centre back)
    n = int(tower_n * build)
    for k in range(n):
        brick(S, (0, k * .6, -3.2), BRICK_COLS[k % 6], 4, 2, (k % 2) * PI / 2 * 0, .5)
    # small houses / bricks scattered in front
    for i, (x, z, c) in enumerate(((-2.8, -1.2, 0), (2.9, -1.5, 2), (-3.6, .8, 1), (3.4, 1.0, 3), (-1.6, 2.4, 5), (2.0, 2.6, 4))):
        brick(S, (x, 0, z), BRICK_COLS[c], 4, 2, .3 * i, .3)
        brick(S, (x, .36, z), BRICK_COLS[(c + 1) % 6], 2, 2, .3 * i, .3)
def city_floor():
    a = r3.hexc('#2a9a3a'); st = r3.hexc('#1e7a2c')
    def f(x, z):
        sx = np.abs(((x + 50) % .5) - .25) < .1; sz = np.abs(((z + 50) % .5) - .25) < .1
        col = np.where((sx & sz)[:, None], st[None] * 1.25, a[None] * (.9 + .1 * _hash(np.floor(x * 2), np.floor(z * 2), 1.0))[:, None])
        return col.astype(np.float32) * .8
    return f
