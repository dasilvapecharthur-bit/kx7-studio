"""sets_v4.py — v4 sets (Arthur 30/11 night): MORE DETAIL, REAL SEE-THROUGH WINDOWS, more objects.
Conventions as sets_v3 (y up, floor 0, people ~3.2 tall facing +z, camera on +z).  Free zone x[-3,3] z[-1.2,2.5].

Building blocks (reuse them for every new interior):
  window_wall(S, z, openings, x0=-8, x1=8, h=9, col, tex, frame, sill=True, curtains=None, glare=True)
        a back wall built AROUND real openings: you see the outside 3D world through them (frames, mullions,
        sill, soft glass glare strips, optional curtains).  openings = [(cx, cy, w, h), ...] (centre + half sizes)
  outside_campus(S, z0, t)       palm trees, sandstone arcade with red tile roofs, lawn, bikes, lamp posts (Stanford-like)
  outside_suburb(S, z0, t)       houses with lit windows, trees, picket fences, parked car, street lamps
  outside_city(S, z0, t)         (night) = sets_c2.city_outside
  dress_shelf(S, p, w, seed)     wall shelf crowded with books, boxes, a plant, a trophy, binders
  desk_clutter(S, p, seed)       papers, mug, pens, sticky notes, snack, cables on a desk top
  cable_run(S, a, b)             sagging cables on the floor
  floor_rug(...)                 use rug_ground()
Interiors are lit with env INT_DAY (warm practicals inside, blue daylight outside) and S.look = LOOK_INT.

Google sets (ep8, 01/12):
  dorm96(S, t)      Stanford dorm/lab 1996: window wall onto the campus, 3 desks with CRTs, the LEGO-brick disk case
                    (10 hard drives, coloured bricks), pizza boxes, posters, bunk bed, desk lamps.  CAMS4['dorm96']
  garage98(S, t)    Menlo Park garage 1998: open roller door onto the suburb street, desks on blue carpet,
                    washer + dryer, whiteboard 'GOOGLE!', ping-pong table, boxes, hanging bulbs.   CAMS4['garage98']
  porch98(S, t)     early morning porch of a Stanford professor's house: steps, columns, door light, sports car.  CAMS4['porch98']
  gplex(S, t)       big colourful 2000s campus office: glass window wall onto a sunny campus, lava lamps,
                    bean bags, primary-colour pods, a slide, big screens.   CAMS4['gplex']
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e07')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
import sets_v3 as V3
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, tx_brick, tx_stripes, _shade, F_BLACK
from sets_v3 import _cyl, pendant, pine, crate
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
INT_DAY = dict(sky=('#3a8ef0', '#cfe8ff'), sun=(-.45, .72, .55), sun_col='#fff0d8', amb_col='#b8a088', fog=0.0, fogc='#d8e8ff')
LOOK_INT = dict(base='warm', bg=.08, haze=('#2a1e18', .008, 4.0), expo=.84)
OUT_DAY = V3.TROPIC
def scene_int(cam, lt=0.0, shake=0.0):
    S = V3.scene_v3(cam, INT_DAY, shake=shake, lt=lt)
    SX.warm_light(S); S.L.sun_col = r3.hexc('#fff0d8') * 1.15
    S.look = LOOK_INT; return S
def scene_out(cam, lt=0.0, shake=0.0):
    return V3.scene_v3(cam, OUT_DAY, shake=shake, lt=lt)

# ====================================================================== building blocks
def window_wall(S, z, openings, x0=-8.0, x1=8.0, h=9.0, col='#6a5a4a', tex=None, frame='#e8e2d4', sill=True, curtains=None, glare=True, th=.2,
                shafts=(1.2, 4.5), motes=True, motes_t=0.0):
    """wall plane at depth z (thickness th) with rectangular holes; everything is no_cast"""
    ops = sorted(openings, key=lambda o: o[0])
    m = tex or mat(col, .05)
    def wall():
        # vertical strips between openings (full height) + pieces above/below each opening
        xs = [x0] + [v for (cx, cy, w, hh) in ops for v in (cx - w, cx + w)] + [x1]
        for i in range(0, len(xs), 2):
            a, b = xs[i], xs[i + 1]
            if b - a > .01: S.rs.box(V((a + b) / 2, h / 2, z), V((b - a) / 2, h / 2, th), m)
        for (cx, cy, w, hh) in ops:
            lo = cy - hh; hi = cy + hh
            if lo > .01: S.rs.box(V(cx, lo / 2, z), V(w, lo / 2, th), m)
            if h - hi > .01: S.rs.box(V(cx, (h + hi) / 2, z), V(w, (h - hi) / 2, th), m)
            # frame + mullions
            for sx in (-1, 1): box(S, (cx + sx * (w - .06), cy, z + th), (.07, hh, .06), frame, .3)
            box(S, (cx, cy + hh - .06, z + th), (w, .07, .06), frame, .3); box(S, (cx, cy - hh + .06, z + th), (w, .07, .06), frame, .3)
            box(S, (cx, cy, z + th * .5), (.035, hh, .035), frame, .3)
            box(S, (cx, cy + hh * .25, z + th * .5), (w, .035, .035), frame, .3)
            if sill: box(S, (cx, lo - .04, z + th + .12), (w + .12, .05, .2), frame, .25)
            if glare:     # two thin diagonal glints on the glass: reads as glass, still see-through
                for k, (ox, wd) in enumerate(((-.35, .05), (.1, .025))):
                    box(S, (cx + ox * w, cy, z + .02), (wd * .6, hh * .85, .003), '#ffffff', .1, em=.12, R=Rz(.35))
            if curtains:
                for sx in (-1, 1):
                    for j in range(3):
                        box(S, (cx + sx * (w + .15 + j * .1), cy + .2, z + th + .25), (.07, hh + .3, .05), _shade(curtains, .85 + .1 * j), .05, R=Ry(.3 * j * sx))
                box(S, (cx, cy + hh + .45, z + th + .25), (w + .5, .04, .04), '#3a3a40', .5)
    nc(S, wall)
    # v4.2 trims: baseboard + crown moulding + picture rail along the wall (reads as a finished, real room)
    def trims():
        tc = _shade(col, .62)
        box(S, ((x0 + x1) / 2, .14, z + th + .03), ((x1 - x0) / 2, .14, .04), tc, .3)
        box(S, ((x0 + x1) / 2, h - .18, z + th + .05), ((x1 - x0) / 2, .18, .07), _shade(col, 1.15), .2)
        box(S, ((x0 + x1) / 2, h - .42, z + th + .02), ((x1 - x0) / 2, .03, .03), tc, .3)
        for (cx, cy, w, hh) in ops:   # outlet near the openings
            box(S, (cx + w + .45, .55, z + th + .01), (.06, .09, .01), '#ecebe6', .3)
    nc(S, trims)
    if shafts:
        for (cx, cy, w, hh) in ops:
            add_beam(S, (cx, cy + hh * .3, z + .05), (cx + shafts[0], 0.0, z + shafts[1]), min(w, hh) * .8, min(w, hh) * 1.5, '#fff0d0', .26)
            add_light(S, (cx, cy, z + 1.2), '#fff2dc', .9, 3.5)
    if motes:
        dust_motes(S, ((ops[0][0] - ops[0][2], .5, z + .3), (ops[-1][0] + ops[-1][2], ops[0][1] + ops[0][3], z + 3.5)), motes_t, 40)
def dust_motes(S, bounds, t=0.0, n=40, seed=3):
    """tiny glowing dust specks drifting in the light (inside a box (lo, hi)) — very cheap, adds air/depth"""
    rng = random.Random(seed); lo, hi = np.asarray(bounds[0], np.float32), np.asarray(bounds[1], np.float32)
    def f():
        for i in range(n):
            u = np.array([rng.random(), rng.random(), rng.random()], np.float32)
            ph = rng.uniform(0, 6.28)
            p = lo + (hi - lo) * u + V(.15 * math.sin(t * .4 + ph), .2 * math.sin(t * .25 + ph * 2), .1 * math.cos(t * .3 + ph))
            S.rs.ell(V(*p), V(.018, .018, .018), M('#fff4d8', .1, .9 + .5 * math.sin(t * 2 + ph)))
    nc(S, f)
def string_lights(S, a, b, n=14, sag=.35, t=0.0, cols=('#ffcf6a', '#ff7a5a', '#7ad8ff', '#a8ff7a', '#ff8ad8')):
    """fairy lights between two points (warm colourful bulbs that really light the wall)"""
    a = np.asarray(a, np.float32); b = np.asarray(b, np.float32)
    def f():
        SX.cable(S, tuple(a), tuple(b), sag, '#1a1a1e', .008, 8)
        for i in range(n):
            k = (i + .5) / n; p = a + (b - a) * k + V(0, -sag * 4 * k * (1 - k) - .05, 0)
            fl = .8 + .2 * math.sin(t * 3 + i * 1.7)
            S.rs.ell(V(*p), V(.045, .06, .045), M(cols[i % len(cols)], .2, 1.6 * fl))
    nc(S, f)
    for i in range(0, n, max(1, n // 3)):
        k = (i + .5) / n; p = a + (b - a) * k + V(0, -sag * 4 * k * (1 - k) - .2, .3)
        add_light(S, tuple(p), cols[i % len(cols)], .55, 2.2)
def cork_board(S, p, w=1.1, h=.75, seed=4):
    rng = random.Random(seed)
    def f():
        box(S, p, (w, h, .03), '#b8865a', .1)
        box(S, (p[0], p[1], p[2] - .01), (w + .06, h + .06, .025), '#5a3a22', .2)
        for i in range(9):
            x = p[0] + rng.uniform(-w * .8, w * .8); y = p[1] + rng.uniform(-h * .7, h * .7)
            box(S, (x, y, p[2] + .035), (rng.uniform(.1, .17), rng.uniform(.08, .13), .004), rng.choice(('#f6f4ee', '#ffe45a', '#ff8ac0', '#7ae8ff', '#ffffff')), .1, R=Rz(rng.uniform(-.2, .2)))
            S.rs.ell(V(x, y + .08, p[2] + .045), V(.015, .015, .015), M(rng.choice(('#d82a2a', '#2a5ad8', '#2a9a4a')), .5))
    nc(S, f)
def floor_clutter(S, x0, x1, z0, z1, n=8, seed=6):
    """things lying around near the walls: book stacks, a backpack, a trash bin, sneakers, a cardboard box"""
    rng = random.Random(seed)
    for i in range(n):
        x = rng.uniform(x0, x1); z = rng.uniform(z0, z1); k = rng.random()
        if k < .3:
            for j in range(rng.randint(2, 5)): box(S, (x, .06 + j * .1, z), (.22, .045, .16), rng.choice(('#a83a2a', '#2a4a8a', '#e8c040', '#3a7a4a', '#5a2a5a')), .2, R=Ry(rng.uniform(-.4, .4)))
        elif k < .5: box(S, (x, .3, z), (.3, .3, .3), '#c89a5a', .1, R=Ry(rng.uniform(0, 1)))
        elif k < .65: SX.trash_bin(S, (x, 0, z))
        elif k < .8:
            S.rs.cvx(V(x, 0, z), cvx.hull([(sx * .25, y, sz * .14) for sx in (-1, 1) for sz in (-1, 1) for y in (0, .55)] + [(0, .65, 0)]), M(rng.choice(('#2a4a6a', '#8a2a2a', '#3a3a40')), .15), Ry(rng.uniform(0, 3)))
        else:
            for sx in (-.1, .1): box(S, (x + sx, .07, z), (.07, .07, .16), '#f4f4f0', .3, R=Ry(.3))
def gable_roof(S, c, w, d, h, col='#5a3a2e', wall='#e8dcc8', over=.35, th=.14):
    """closed gable roof: two roof slabs that MEET at the ridge + filled triangular gable ends (no open/unfinished roof).
    c = centre of the roof base (top of the walls), w = half width (x), d = half depth (z), h = ridge height above c."""
    import cvx as _cv
    cx, cy, cz = c
    S.rs.cvx(V(cx, cy, cz), _cv.hull([(sx * w, 0, sz * d) for sx in (-1, 1) for sz in (-1, 1)] + [(0, h, sz * d) for sz in (-1, 1)]), M(wall, .05))
    for sx in (-1, 1):
        S.rs.cvx(V(cx, cy, cz), _cv.hull([(sx * (w + over), -over * h / w, sz * (d + over)) for sz in (-1, 1)] + [(0, h, sz * (d + over)) for sz in (-1, 1)] +
                                          [(sx * (w + over), -over * h / w + th, sz * (d + over)) for sz in (-1, 1)] + [(0, h + th, sz * (d + over)) for sz in (-1, 1)]), M(col, .08))
def tree_round(S, x, z, h=5.0, seed=1, col='#3f8a4a'):
    rng = random.Random(seed); O = V(x, 0, z)
    box(S, O + V(0, h * .25, 0), V(.16, h * .25, .16), '#6a4a2e', .1)
    for k in range(4):
        S.rs.cvx(O + V(rng.uniform(-.6, .6), h * (.55 + .12 * k), rng.uniform(-.5, .5)), cvx.hull([(math.cos(a) * h * .28, math.sin(b) * h * .2, math.sin(a) * h * .28) for a in np.linspace(0, 2 * PI, 7)[:-1] for b in (-1.2, 0, 1.2)]), M(_shade(col, rng.uniform(.85, 1.15)), .05))
def palm(S, x, z, h=7.0, seed=1):
    rng = random.Random(seed); O = V(x, 0, z); lean = rng.uniform(-.15, .15)
    for k in range(8):
        y = k * h / 8
        S.rs.cvx(O + V(lean * y, y, 0), _cyl(.2 - .012 * k, h / 8 + .02, 7, .18 - .012 * k), M('#8a6a4a' if k % 2 else '#7a5c40', .1))
    top = O + V(lean * h, h, 0)
    for k in range(8):
        a = k / 8 * 2 * PI
        R = Ry(a) @ Rx(.55 + .2 * (k % 2))
        S.rs.cvx(top + R @ V(0, 0, 1.1), cvx.hull([(-.3, 0, -1.1), (.3, 0, -1.1), (0, .04, 1.3), (0, -.05, 0)]), M(('#3a8a4a', '#2f7a40')[k % 2], .05), R)
def bike(S, p, yaw=0.0, col='#c8302a'):
    R = Ry(yaw); O = V(*p)
    for dx in (-.55, .55):
        S.rs.cvx(O + R @ V(dx, .38, 0), cvx.hull([(0, math.cos(a) * .36, math.sin(a) * .36) for a in np.linspace(0, 2 * PI, 11)[:-1]] + [(.03, 0, 0), (-.03, 0, 0)]), M('#1a1a1e', .3), R @ Ry(PI / 2))
    S.rs.cap(O + R @ V(-.55, .4, 0), O + R @ V(0, .8, 0), .03, M(col, .5)); S.rs.cap(O + R @ V(.55, .4, 0), O + R @ V(0, .8, 0), .03, M(col, .5))
    S.rs.cap(O + R @ V(0, .8, 0), O + R @ V(.45, 1.0, 0), .03, M(col, .5))
    box(S, O + R @ V(-.1, .9, 0), (.12, .03, .06), '#1a1a1e', .2, R=R)
def outside_campus(S, z0=-8.0, t=0.0):
    def f():
        # sandstone arcade with red tile roof (long, behind)
        z = z0 - 6.0
        box(S, (0, 2.6, z), (16, 2.6, 1.2), '#d8bc8a', .05)
        box(S, (0, 5.5, z + .2), (16.5, .35, 1.6), '#b8502e', .05, R=Rx(-.12))
        for k in range(13):
            x = -14 + k * 2.33
            S.rs.box(V(x, 1.6, z + 1.25), V(.85, 1.6, .05), mat('#3a2a1e', .1))
            S.rs.ell(V(x, 3.2, z + 1.25), V(.85, .5, .06), M('#3a2a1e', .1))
        for k in range(4): box(S, (-9 + k * 6, 4.0, z + 1.22), (.5, .7, .04), '#ffe8b0', .2, em=.35)
        box(S, (6, 5.0, z - 3), (3.0, 5.0, 3.0), '#d4b684', .05)            # tower (Hoover-like)
        box(S, (6, 10.6, z - 3), (2.2, .6, 2.2), '#b8502e', .05)
        for k in range(14):
            x = -15 + k * 2.3 + (1.0 if k % 2 else 0); zz = z0 - 1.5 - (k % 3) * 1.3
            if abs(x) < 1.0: continue
            palm(S, x, zz, 6.0 + (k % 3), k)
        for k in range(3): tree_round(S, -10 + k * 9, z0 - 2.5, 5.5, k + 3)
        for k in range(5): bike(S, (-4.5 + k * .9, 0, z0 - .8), .2, ('#c8302a', '#2a6ac8', '#e8c040', '#2a8a5a', '#222222')[k])
        for x in (-6.5, 6.5):
            S.rs.cap(V(x, 0, z0 - 1.0), V(x, 3.6, z0 - 1.0), .06, M('#2a2a2a', .5)); S.rs.ell(V(x, 3.7, z0 - 1.0), V(.18, .25, .18), M('#fff0c0', .3, .6))
    nc(S, f)
def outside_suburb(S, z0=-8.0, t=0.0, night=False):
    def f():
        rng = random.Random(4)
        for k in range(5):
            x = -14 + k * 7; z = z0 - 7.0 - (k % 2) * 1.5
            col = ('#e8dcc8', '#c8d8e0', '#e8c8a8', '#d8e4d0', '#f0e0d8')[k]
            box(S, (x, 2.0, z), (2.8, 2.0, 2.2), col, .05)
            gable_roof(S, (x, 4.0, z), 2.8, 2.2, 1.9, '#5a3a2e', col)
            for wx in (-1.6, 1.6): box(S, (x + wx, 2.2, z + 2.22), (.45, .5, .03), '#ffe2a0' if night else '#8ab4d8', .5, em=.9 if night else .15)
            box(S, (x, 1.1, z + 2.22), (.45, 1.1, .03), '#6a3a2a', .2)
            for j in range(6): box(S, (x - 2.5 + j, .45, z + 3.6), (.05, .45, .04), '#f4f4f0', .1)
            box(S, (x, .7, z + 3.6), (2.8, .04, .03), '#f4f4f0', .1)
            tree_round(S, x + 3.6, z + 1.0, rng.uniform(4.5, 6.5), k)
        box(S, (0, .01, z0 - 2.8), (30, .01, 1.6), '#4a4a50', .1)        # street
        SX.car2005(S, (3.5, 0, z0 - 2.6), 0.0, '#8a2a2a', 0.0, .9)
        for x in (-7, 7):
            S.rs.cap(V(x, 0, z0 - 1.0), V(x, 4.0, z0 - 1.0), .06, M('#2a2a2a', .5)); S.rs.ell(V(x, 4.1, z0 - 1.0), V(.18, .25, .18), M('#fff0c0', .3, 1.0 if night else .3))
    nc(S, f)
def dress_shelf(S, p, w=1.6, seed=1, n=3, col='#5a3a22'):
    rng = random.Random(seed); x0, y0, z0 = p
    for r in range(n):
        y = y0 + r * .75
        box(S, (x0, y, z0), (w, .035, .25), col, .2)
        x = x0 - w + .08
        while x < x0 + w - .15:
            k = rng.random()
            if k < .55:
                bw = rng.uniform(.04, .09); bh = rng.uniform(.22, .34)
                box(S, (x + bw, y + .035 + bh, z0), (bw, bh, .18), rng.choice(('#a83a2a', '#2a4a8a', '#e8c040', '#3a7a4a', '#d8d0c0', '#5a2a5a', '#e86a2a')), .15, R=Rz(rng.uniform(-.06, .06)))
                x += bw * 2 + .01
            elif k < .7:
                box(S, (x + .14, y + .17, z0), (.14, .14, .16), rng.choice(('#c89a5a', '#8a8a92', '#e8e4da')), .1); x += .32
            elif k < .8:
                S.rs.cvx(V(x + .12, y + .035, z0), _cyl(.1, .14, 7, .12), M('#c8643a', .2)); S.rs.ell(V(x + .12, y + .3, z0), V(.16, .16, .16), M('#3f9a4a', .05)); x += .28
            elif k < .88:
                S.rs.cvx(V(x + .08, y + .035, z0), _cyl(.06, .05, 7), M('#c8a040', .8)); S.rs.cvx(V(x + .08, y + .085, z0), _cyl(.025, .14, 6), M('#c8a040', .8)); S.rs.ell(V(x + .08, y + .26, z0), V(.07, .06, .07), M('#e8c050', .8)); x += .2
            else:
                for j in range(3): box(S, (x + .06 + j * .09, y + .2, z0), (.04, .17, .17), ('#2a2a30', '#c8302a', '#2a5aa8')[j], .3)
                x += .3
def desk_clutter(S, p, seed=1, w=.9):
    rng = random.Random(seed); x0, y0, z0 = p
    SX.papers(S, (x0 - w * .5, y0, z0 + .05), 3, seed)
    SX.mug(S, (x0 + w * .6, y0, z0 - .1), rng.choice(('#f2f2f2', '#d8382a', '#2a6ac8')))
    for j in range(3): S.rs.cap(V(x0 + w * .3 + j * .04, y0 + .01, z0 + .15), V(x0 + w * .3 + j * .04 + .15, y0 + .01, z0 + .2), .012, M(('#2a5aa8', '#c8302a', '#1a1a1e')[j], .3))
    for j in range(rng.randint(1, 3)):
        box(S, (x0 - w * .2 + j * .12, y0 + .005, z0 + .3), (.05, .003, .05), rng.choice(('#ffe45a', '#ff8ac0', '#7ae8ff')), .05)
    box(S, (x0 + w * .1, y0 + .04, z0 - .15), (.09, .04, .06), rng.choice(('#e8302a', '#f0c030')), .3)
def cable_run(S, a, b, n=3, seed=2):
    rng = random.Random(seed)
    for k in range(n):
        o = V(0, 0, rng.uniform(-.08, .08))
        SX.cable(S, tuple(V(*a) + o), tuple(V(*b) + o), rng.uniform(.0, .05), ('#141418', '#2a2a30', '#3a3a6a')[k % 3], .015, 5)
def ceiling(S, h=8.8, col='#d8d0c0'):
    nc(S, lambda: box(S, (0, h + .1, 0), (8, .1, 5), col, .05))
def side_walls(S, col='#6a5a4a', h=9.0):
    nc(S, lambda: [box(S, (x, h / 2, 0), (.15, h / 2, 5), col, .05) for x in (-8, 8)])
def rug_ground(base=('#7a5a3e', '#6e5036'), rug=('#2a4a8a', '#c8a040'), rx=(-2.8, 2.8), rz=(-1.4, 2.4), tile=False):
    a = r3.hexc(base[0]); b = r3.hexc(base[1]); r1 = r3.hexc(rug[0]); r2 = r3.hexc(rug[1])
    def f(x, z):
        if tile:
            k = ((np.floor(x / .8) + np.floor(z / .8)) % 2) == 0
        else:
            iz = np.floor(z / .45); k = ((np.floor((x + _hash(iz, 1.0, 2.0) * 3) / 2.2) + iz) % 2) == 0
        col = np.where(k[:, None], a[None], b[None]) * (.9 + .15 * _hash(np.floor(x * 3), np.floor(z * 3), 1.0))[:, None]
        inr = (x > rx[0]) & (x < rx[1]) & (z > rz[0]) & (z < rz[1])
        border = inr & ((x < rx[0] + .25) | (x > rx[1] - .25) | (z < rz[0] + .25) | (z > rz[1] - .25))
        col = np.where(inr[:, None], r1[None] * (.95 + .08 * ((np.floor(x / .35) + np.floor(z / .35)) % 2))[:, None], col)
        col = np.where(border[:, None], r2[None], col)
        return col.astype(np.float32)
    return f

# ====================================================================== GOOGLE props
LEGO_COLS = ('#d8282a', '#2a5ad8', '#f0c020', '#2a9a4a', '#f4f4f0', '#1a1a1e')
def lego_case(S, p, s=1.0, drives=10, t=0.0, open_=True):
    """the 1996 LEGO-brick disk enclosure: coloured brick walls, 10 drives in slots, blinking LEDs"""
    x0, y0, z0 = p; rng = random.Random(9)
    W, D, H = .55 * s, .38 * s, 1.0 * s
    bh = .095 * s; bw = .16 * s
    for r in range(int(H / bh)):
        y = y0 + bh / 2 + r * bh
        off = (r % 2) * bw / 2
        for side in (-1, 1):
            xx = -W + off
            while xx < W - .01:
                box(S, (x0 + xx + bw / 2, y, z0 + side * D), (bw / 2 - .004, bh / 2 - .003, .03 * s), rng.choice(LEGO_COLS[:4]), .35)
                xx += bw
        for side in (-1, 1):
            zz = -D + off
            while zz < D - .01:
                box(S, (x0 + side * W, y, z0 + zz + bw / 2), (.03 * s, bh / 2 - .003, bw / 2 - .004), rng.choice(LEGO_COLS[:4]), .35)
                zz += bw
    for k in range(int(W * 2 / bw)):               # studs on top
        for j in (-1, 1):
            S.rs.cvx(V(x0 - W + bw / 2 + k * bw, y0 + H, z0 + j * D), _cyl(.035 * s, .03 * s, 6), M(rng.choice(LEGO_COLS[:4]), .35))
    for k in range(drives):
        y = y0 + .1 * s + k * .085 * s
        box(S, (x0, y, z0 + .02), (W - .05, .03 * s, D - .02), '#8a8e96', .7)
        box(S, (x0 + W * .7, y, z0 + D + .002), (.015, .012, .004), '#50ff70', .2, em=1.2 if (t * 3 + k * .37) % 1 < .5 else .1)
    SX.cable(S, (x0 - W, y0 + .4 * s, z0 - D), (x0 - W - .6, .02, z0 - D - .2), .1, '#2a2a30', .02, 4)
def pizza_boxes(S, p, n=3, seed=1):
    SX.pizza_stack(S, p, n, 0.3, seed)
def whiteboard_txt(S, p, txt_lines, w=1.4, h=.9, yaw=0.0):
    def mk():
        im = Image.new('RGB', (700, 450), (246, 246, 242)); d = ImageDraw.Draw(im)
        fs = [86, 40, 40, 40]
        y = 60
        for i, ln in enumerate(txt_lines):
            f = CL.fnt(fs[min(i, 3)], 'black' if i == 0 else 'semi')
            col = [(66, 133, 244), (219, 68, 55), (244, 180, 0), (15, 157, 88)][i % 4] if i == 0 else (40, 40, 60)
            if i == 0:
                x = 350 - d.textlength(ln, font=f) / 2
                for j, ch in enumerate(ln):
                    d.text((x, y), ch, font=f, fill=[(66, 133, 244), (219, 68, 55), (244, 180, 0), (66, 133, 244), (15, 157, 88), (219, 68, 55)][j % 6])
                    x += d.textlength(ch, font=f)
                y += 120
            else:
                d.text((40, y), ln, font=f, fill=col); y += 62
        d.rectangle((2, 2, 697, 447), outline=(150, 150, 160), width=6)
        return im
    tbox(S, p, (w, h, .03), '#ffffff', timg('wb_' + '|'.join(txt_lines), mk), R=Ry(yaw), em=.1)
def washer(S, p, yaw=0.0, dryer=False, t=0.0):
    R = Ry(yaw); O = V(*p)
    box(S, O + R @ V(0, .9, 0), (.6, .9, .6), '#eceae4', .4, R=R)
    box(S, O + R @ V(0, 1.72, -.45), (.6, .1, .08), '#d8d6d0', .4, R=R)
    S.rs.cvx(O + R @ V(0, .8, .6), _cyl(.36, .04, 14), M('#8a8e96', .8), R @ Rx(PI / 2))
    S.rs.cvx(O + R @ V(0, .8, .62), _cyl(.28, .03, 14), M('#3a5a7a' if not dryer else '#2a2a30', .9, .1), R @ Rx(PI / 2))
    for k in range(3): box(S, O + R @ V(-.4 + k * .15, 1.72, -.36), (.04, .04, .02), ('#d83a2a', '#3a3a40', '#3a3a40')[k], .5, R=R)
def lava_lamp(S, p, col='#ff4a8a', t=0.0, s=1.0):
    O = V(*p)
    S.rs.cvx(O, _cyl(.14 * s, .25 * s, 8, .08 * s), M('#c8ccd4', .8))
    S.rs.cvx(O + V(0, .25 * s, 0), _cyl(.08 * s, .55 * s, 8, .13 * s), M(col, .3, .55))
    for k in range(3):
        y = .35 + ((t * .12 + k * .33) % 1) * .4
        S.rs.ell(O + V(.02 * math.sin(t + k), y * s, 0), V(.05, .07, .05) * s, M('#ffe060', .3, 1.2))
    S.rs.cvx(O + V(0, .8 * s, 0), _cyl(.08 * s, .12 * s, 8, .04 * s), M('#c8ccd4', .8))
    add_light(S, O + V(0, .6 * s, .3), col, .7, 1.8)
def bean_bag(S, p, col='#d8282a', s=1.0):
    S.rs.cvx(V(*p), cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 10)[:-1] for (y, r) in ((0, .55), (.3, .6), (.55, .35))]), M(col, .15))
def big_screen(S, p, w=1.6, h=.9, t=0.0, kind='search'):
    def mk():
        im = Image.new('RGB', (640, 360), (250, 250, 252)); d = ImageDraw.Draw(im)
        if kind == 'search':
            f = CL.fnt(96, 'black'); x = 320 - d.textlength('Google', font=f) / 2
            for j, ch in enumerate('Google'):
                d.text((x, 70), ch, font=f, fill=[(66, 133, 244), (219, 68, 55), (244, 180, 0), (66, 133, 244), (15, 157, 88), (219, 68, 55)][j]); x += d.textlength(ch, font=f)
            d.rounded_rectangle((90, 210, 550, 260), 25, outline=(200, 200, 210), width=4)
        else:
            d.rectangle((0, 0, 640, 360), fill=(18, 24, 40))
            for k in range(30):
                yy = 20 + k * 11; d.line((20, yy, 20 + (k * 97) % 520, yy), fill=(80, 220, 140) if k % 3 else (120, 170, 255), width=5)
        return im
    box(S, V(p[0], p[1], p[2] - .04), (w + .06, h + .06, .03), '#16161c', .6)
    tbox(S, p, (w, h, .01), '#ffffff', timg('bigscr_' + kind, mk), em=1.0)
    add_light(S, V(p[0], p[1], p[2] + .8), '#cfe0ff', .8, 3.0)

# ====================================================================== GOOGLE sets
def dorm96(S, t=0.0, lego=True, screens=('code', 'site', 'code')):
    window_wall(S, -4.4, [(-3.6, 4.4, 1.7, 1.9), (3.6, 4.4, 1.7, 1.9)], col='#5a6a7a', tex=mat('#5a6a7a', .05, 0, tx_stripes, dict(cols=['#5a6a7a', '#526272'], w=.4)), curtains='#c8a050', motes_t=t)
    string_lights(S, (-7.6, 7.6, -4.1), (7.6, 7.6, -4.1), 22, .5, t)
    cork_board(S, (-6.0, 5.6, -4.15), .9, .6, 2)
    floor_clutter(S, -7.0, -4.8, -3.6, -.4, 6, 3); floor_clutter(S, 6.0, 7.2, -1.0, 1.5, 4, 8)
    side_walls(S, '#56636f'); ceiling(S, 8.8, '#cfc8b8')
    outside_campus(S, -6.0, t)
    def deco():
        tbox(S, (0, 5.2, -4.18), (1.1, 1.4, .02), '#ffffff', timg('poster_net96', lambda: _sign_img('WWW', (400, 520), (20, 30, 70), (120, 220, 255), fs=150, sub='1996', subcol=(255, 210, 90))), em=.15)
        dress_shelf(S, (-6.2, 1.5, -4.0), 1.4, 3)
        dress_shelf(S, (6.2, 1.5, -4.0), 1.4, 5)
        SX.wall_clock2(S, (0, 7.6, -4.18), 0, 3, 40)
    nc(S, deco)
    # desks along the back with CRTs
    for j, x in enumerate((-2.6, 0.0, 2.6)):
        box(S, (x, 1.2, -2.6), (1.15, .06, .6), '#8a6a48', .25)
        for sx in (-1, 1): box(S, (x + sx * 1.05, .6, -2.6), (.06, .6, .55), '#5a4030', .2)
        SX.crt_monitor(S, (x - .1, 1.26, -2.8), .0, screens[j % 3], t, j + 1, 1.15)
        SX.keyboard(S, (x - .1, 1.27, -2.2))
        desk_clutter(S, (x + .55, 1.26, -2.55), j + 3, .5)
        SX.pc_tower(S, (x + .85, 0, -2.4), 0.0, t, seed=j)
        SX.office_chair(S, (x, 0, -1.4), PI + .2 * (j - 1), seat=('#2a4a8a', '#8a2a2a', '#2a6a4a')[j])
    if lego: lego_case(S, (4.9, 0, -2.3), 1.2, 10, t)
    cable_run(S, (-2.0, .02, -2.4), (4.4, .02, -2.2), 3)
    SX.pizza_stack(S, (-4.6, 0, -1.6), 4, .3, 2)
    SX.pizza_box(S, (-1.3, 1.26, -2.3), .4, .6, .9)
    SX.desk_lamp(S, (-3.4, 1.26, -2.9), .5, 1.0)
    SX.desk_lamp(S, (3.3, 1.26, -2.9), -.5, 1.0)
    SX.plant(S, (-6.4, 0, -2.0), 1.5, seed=2)
    pendant(S, (0, 8.8, -1.2), 1.0, 1.0, '#ffe0b0', 4.0, '#2a3a4a')
    add_beam(S, (-3.6, 5.6, -4.3), (-1.0, 0, .5), 1.4, 2.4, '#fff0d0', .22)
    add_beam(S, (3.6, 5.6, -4.3), (1.4, 0, .5), 1.4, 2.4, '#fff0d0', .2)
def dorm_ground(): return rug_ground(('#6a6a72', '#62626a'), ('#8a2a2a', '#d8b050'), tile=True)

def garage98(S, t=0.0, door=1.0):
    # back wall = the open roller door onto the street (big opening) + side window
    window_wall(S, -4.4, [(-1.0, 2.6, 3.0, 2.6), (5.2, 4.2, 1.2, 1.2)], col='#c8c0b0', tex=mat('#c8c0b0', .05, 0, tx_brick, dict(mortar='#8a8478', bw=.6, bh=.3)), frame='#f4f2ec', glare=False, motes_t=t)
    cork_board(S, (3.2, 5.0, -4.15), 1.0, .65, 5)
    floor_clutter(S, 3.6, 7.2, -3.6, -2.4, 6, 4)
    string_lights(S, (-7.6, 7.4, -3.0), (7.6, 7.4, -3.0), 20, .6, t, ('#ffcf6a',))
    def door_():
        k = door
        for j in range(4): box(S, (-1.0, 5.15 - j * .3 * (1 - k) - .02, -4.3), (3.0, .14, .05), '#e8e6e0', .3)
        box(S, (-1.0, 5.45, -4.2), (3.2, .1, .3), '#8a8e96', .5)
        for x in (-4.1, 2.1): box(S, (x, 2.6, -4.25), (.08, 2.6, .1), '#8a8e96', .5)
    nc(S, door_)
    side_walls(S, '#bab2a2'); ceiling(S, 8.0, '#a8a090')
    outside_suburb(S, -6.0, t)
    def deco():
        dress_shelf(S, (6.0, 1.4, -3.9), 1.6, 8, 4, '#8a8e96')
        for k in range(4):
            for j in range(2): box(S, (5.6 + j * .6, .35 + k * .0, -3.6), (.28, .3, .28), '#c89a5a', .1)
        tbox(S, (-6.4, 4.4, -.5), (.02, .9, 1.3), '#ffffff', timg('wb_side', lambda: _sign_img('GOOGLE!', (700, 450), (246, 246, 242), (66, 133, 244), fs=120, sub='search the whole web', subcol=(219, 68, 55))), R=Ry(PI / 2), faces=('+z',), em=.1)
    nc(S, deco)
    washer(S, (-5.8, 0, -3.3), 0.0, False, t); washer(S, (-4.5, 0, -3.3), 0.0, True, t)
    for j, (x, z) in enumerate(((-2.2, -1.8), (2.4, -1.8))):
        box(S, (x, 1.2, z), (1.2, .06, .6), '#e8e4da', .3)
        for sx in (-1, 1):
            for sz in (-1, 1): S.rs.cap(V(x + sx * 1.1, 0, z + sz * .5), V(x + sx * 1.1, 1.15, z + sz * .5), .04, M('#8a8e96', .6))
        SX.crt_monitor(S, (x - .2, 1.26, z - .2), 0.0, ('site', 'code')[j], t, j + 4, 1.1)
        SX.keyboard(S, (x - .2, 1.27, z + .35))
        desk_clutter(S, (x + .6, 1.26, z), j + 7, .5)
        SX.office_chair(S, (x, 0, z + 1.0), PI, seat='#2a4a8a')
    # ping-pong table on the right, half visible
    box(S, (5.6, 1.0, 0.6), (1.4, .05, .8), '#1e5a3a', .3); box(S, (5.6, 1.15, 0.6), (.02, .12, .82), '#f4f4f0', .1)
    for sx in (-1, 1): box(S, (5.6 + sx * 1.2, .5, .6), (.06, .5, .6), '#3a3a40', .3)
    lego_case(S, (-4.2, 0, -.6), .9, 10, t)
    cable_run(S, (-2.0, .02, -1.6), (2.0, .02, -1.6), 2)
    for x in (-2.0, 2.2):
        nc(S, lambda x=x: S.rs.cap(V(x, 8.0, -1.0), V(x, 6.8, -1.0), .012, M('#101014', .3)))
        S.rs.ell(V(x, 6.7, -1.0), V(.1, .14, .1), M('#fff2cc', .2, 1.6))
        add_light(S, (x, 6.4, -.8), '#ffd9a0', 1.4, 3.8)
        add_beam(S, (x, 6.6, -1.0), (x, 0, -.6), .1, 2.0, '#ffe0b0', .3)
    add_beam(S, (-1.0, 4.8, -4.4), (-.5, 0, 1.5), 2.6, 3.4, '#fff4dc', .22)
def garage_ground(): return rug_ground(('#9a968e', '#928e86'), ('#2a4a8a', '#3a5a9a'), rx=(-4.0, 4.0), rz=(-3.2, 1.6), tile=True)

def porch98(S, t=0.0, car=True):
    """early-morning porch: house facade z=-3.4 with door + windows, 3 steps down to the path, columns, lamp"""
    def house():
        box(S, (0, 4.5, -4.6), (8.0, 4.5, .2), '#e8dcc8', .05)
        box(S, (0, 9.4, -3.8), (8.5, .3, 1.6), '#5a3a2e', .1, R=Rx(-.25))
        for x in (-5.5, 5.5):
            box(S, (x, 3.6, -4.38), (1.0, 1.2, .03), '#ffe2a0', .4, em=.8)
            for d in (-.5, .5): box(S, (x + d, 3.6, -4.35), (.04, 1.2, .04), '#f4f0e6', .2)
            for sx in (-1, 1): box(S, (x + sx * 1.3, 3.6, -4.35), (.25, 1.3, .05), '#2a4a6a', .2)
        box(S, (0, 2.0, -4.38), (.8, 2.0, .05), '#6a2a2a', .3)
        S.rs.ell(V(.55, 1.9, -4.3), V(.05, .05, .05), M('#d8b040', .8))
        box(S, (0, 4.3, -4.36), (1.0, .2, .05), '#f4f0e6', .2)
        box(S, (0, .55, -3.0), (6.0, .55, 1.6), '#b8aa98', .1)                 # porch deck
        for k in range(3): box(S, (0, .18 * k + .09, -1.2 - .4 * (2 - k)), (1.6, .09 + .09 * k, .25), '#a89a88', .1)
        for x in (-5.5, -2.0, 2.0, 5.5): S.rs.cap(V(x, 1.1, -1.6), V(x, 6.0, -1.6), .14, M('#f4f0e6', .2))
        box(S, (0, 6.1, -2.8), (6.2, .2, 1.4), '#e8e2d4', .1)
        for k in range(3): tree_round(S, -10 + k * 10, -9.0, 6.0, k + 11)
        palm(S, 9.0, -6.0, 7.0, 3)
    nc(S, house)
    S.rs.cvx(V(-1.7, 4.4, -4.2), _cyl(.15, .4, 6, .1), M('#fff0c0', .3, 1.4)); add_light(S, (-1.7, 4.0, -3.6), '#ffd090', 1.4, 3.5)
    for k in range(3): SX.plant(S, (-4.5 + k * 4.5, 1.1, -2.6), 1.0, seed=k + 3)
    if car:
        SX.car2005(S, (4.4, 0, 1.4), -.2, '#c8c8cc', 0.0, 1.0)
def porch_ground():
    g1 = r3.hexc('#5a9a4a'); g2 = r3.hexc('#4c8e40'); path = r3.hexc('#c8bca8')
    def f(x, z):
        n = _hash(np.floor(x / 1.2), np.floor(z / 1.2), 4.0)
        col = np.where((n < .5)[:, None], g1[None], g2[None])
        col = np.where(((np.abs(x) < 1.4) & (z > -1.5))[:, None], path[None] * (.9 + .1 * n)[:, None], col)
        col = np.where(((x > 2.4) & (z > -.6) & (z < 3.4))[:, None], r3.hexc('#5a5a60')[None], col)
        return col.astype(np.float32)
    return f

def gplex(S, t=0.0):
    window_wall(S, -4.4, [(-4.6, 4.5, 2.2, 3.2), (0.0, 4.5, 2.0, 3.2), (4.6, 4.5, 2.2, 3.2)], col='#f4f2ec', frame='#2a2a30', sill=False, motes_t=t)
    floor_clutter(S, -7.2, -5.6, -3.6, -2.0, 4, 9)
    side_walls(S, '#f0eee8'); ceiling(S, 9.0, '#f4f2ec')
    outside_campus(S, -6.0, t)
    cols = ('#4285f4', '#db4437', '#f4b400', '#0f9d58')
    def deco():
        for k, c in enumerate(cols): box(S, (-7.85, 2.0 + k * 1.6, 0), (.05, .7, 4.8), c, .2)
    nc(S, deco)
    for k, (x, z) in enumerate(((-3.0, -1.6), (3.2, -1.7), (-5.2, .4), (5.4, .2))):
        bean_bag(S, (x, 0, z), cols[k], 1.0)
    lava_lamp(S, (-1.6, 1.26, -2.8), '#ff4a8a', t); lava_lamp(S, (1.7, 1.26, -2.8), '#4aa8ff', t + 2)
    box(S, (0, 1.2, -2.8), (2.4, .06, .5), '#f4f2ec', .3)
    for sx in (-1, 1): box(S, (sx * 2.2, .6, -2.8), (.08, .6, .45), cols[sx + 1], .3)
    big_screen(S, (0, 3.2, -4.15), 1.5, .85, t, 'search')
    for k in range(4):
        S.rs.ell(V(-6 + k * 4, 8.6, -1.0), V(.6, .12, .6), M('#f4f2ec', .3, 1.2))
        add_light(S, (-6 + k * 4, 8.0, -.8), '#fff4e0', 1.0, 4.0)
    # slide from a mezzanine (right)
    box(S, (6.4, 4.0, -2.6), (1.2, .1, 1.2), '#4285f4', .3)
    for k in range(10):
        a = k / 10
        box(S, (6.4 - a * 2.6, 4.0 - a * 3.8, -1.4 + a * 1.0), (.5, .05, .55), '#f4b400', .4, R=Rz(.9))
    SX.plant(S, (-6.6, 0, -3.4), 2.0, seed=5); SX.plant(S, (6.8, 0, 1.6), 1.8, seed=6)
def gplex_ground(): return rug_ground(('#d8d4cc', '#d0ccc4'), ('#4285f4', '#f4b400'), tile=True)

CAMS4 = {
    'dorm96': dict(main=((0, 2.8, 8.0), (0, 2.6, -2), 42), desk=((1.8, 2.8, 1.2), (-.2, 1.7, -2.6), 46), lego=((3.0, 2.4, 1.0), (4.9, 1.0, -2.3), 40), wide=((-2.6, 4.4, 11.0), (0, 3.2, -3), 50)),
    'garage98': dict(main=((0, 2.8, 8.0), (0, 2.6, -2), 42), door=((1.5, 2.2, 6.5), (-1.0, 3.0, -6), 48), wide=((2.6, 4.2, 11.0), (0, 3.0, -3), 50)),
    'porch98': dict(main=((0, 2.6, 9.0), (0, 2.6, -2), 44), wide=((3.0, 4.0, 14.0), (0, 3.0, -3), 50)),
    'gplex': dict(main=((0, 2.8, 8.0), (0, 2.8, -2), 42), wide=((-2.6, 4.6, 11.5), (0, 3.4, -3), 52)),
}
SETS4 = {'dorm96': (dorm96, dorm_ground, 'int'), 'garage98': (garage98, garage_ground, 'int'), 'porch98': (porch98, porch_ground, 'out'), 'gplex': (gplex, gplex_ground, 'int')}
def demo(name, cam='main', t=1.0, people=True):
    fn, g, kind = SETS4[name]
    S = scene_int(CAMS4[name][cam], t) if kind == 'int' else scene_out(CAMS4[name][cam], t)
    CL.CUR_T[0] = t; fn(S, t)
    if people:
        person(S, 'steve', (-.9, 0, .6), .25, REST, expr='happy'); person(S, 'jawed', (.9, 0, .4), -.3, THUMBS, expr='excited')
    return out(S, g())
