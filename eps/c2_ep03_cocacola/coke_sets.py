"""coke_sets.py — Origin Story ep3 (How was Coca-Cola created?) sets + props, same low-poly style as sets_c2.
y up, floor y=0, seen from +z. Background pieces no_cast (nc). Generic red cans/bottles, plain text only (no logos).
  pharmacy(S, t, kettle=1, customers=0, fizz=0)  ground pharm_floor()  env WARM_INT
      back wall z=-4.4 with apothecary shelves; soda fountain counter x[-3.4,1.2] z=-1.9 top y=1.45 (taps at x -2.6..-.6);
      stove + brass kettle at (2.6,0,-2.6) (kettle top ~y 2.2); free zone x[-3,3] z[-1,2.5]
  jacobs_ext(S, t)                      ground street_g()   env DUSK   facade z=-4, sign "JACOBS' PHARMACY", gas lamps
  writing_desk(S, p, t, write=1)        desk top y=1.2 with the "Coca-Cola" paper (cursive-like font, plain text)
  office1890(S, t, coupons=1)           ground wood_floor()  env WARM_INT  desk x[-1.6,1.6] z=-1.6 top y=1.25, safe right
  bottling(S, t, run=1)                 ground hall_floor()  env HALL   conveyor along x at z=-1.4, top y=1.25, bottles moving +x
  beach(S, t)  ground sand_g()  env DAY2 ; train_plate(S, t) ground street_g() env DUSK
  vault(S, t, open_=1, glow=1)          ground vault_floor()  env VAULT  round door at z=-4, recipe paper on a pedestal (0,1.6,-2.6)
  street85(S, t, crowd=1)               ground street_g()  env NIGHT_STREET  buildings z=-6, protest signs
Props: can(S,p,col,yaw,s,txt), bottle(S,p,s,col), glass_cup(S,p,fill,s), jug(S,p,s), kettle(S,p,t,s), sign_board(S,p,txt,yaw,t),
       phone(S,p,yaw,ring,t), letters_pile(S,p,n,seed), tv85(S,p,yaw,img), podium(S,p,txt)
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e03')
from c2lib import *
import c2lib as CL
import r3
import sets_c2 as SX
from sets_c2 import box, tbox, timg, nc, mat, _hash, tx_stripes, tx_check
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PI = math.pi
DUSK = dict(sky=('#1a1440', '#e0805a'), sun=(-.5, .45, .7), sun_col='#ffc890', amb_col='#6a5a9a', fog=.006, fogc='#5a4a70')
HALL = dict(sky=('#1a1c22', '#3a3e48'), sun=(-.45, .7, .6), sun_col='#ffe6c0', amb_col='#8a8ea8', fog=0.0, fogc='#20222a')
VAULT = dict(sky=('#06080e', '#141a28'), sun=(-.4, .6, .7), sun_col='#ffe8c0', amb_col='#3a4a6a', fog=0.0, fogc='#06080e')
DAY2 = SX.DAY2
COKE = '#c8102e'; BRASS = '#c8963a'; WOOD = '#6a3e22'; WOOD2 = '#8a5430'
CURSIVE = '/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio-Italic[wght].ttf'
SERIF = '/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio-Italic[wght].ttf'

def scene3(cam, env, roll=0.0, shake=0.0, lt=0.0):
    if env in (DUSK, HALL, VAULT):
        S = sc(cam, env, roll=roll, shake=shake, lt=lt)
        if env is DUSK:
            S.L.sun_col = r3.hexc('#ffc08a') * 1.05; S.L.fill = r3.hexc('#6a5a9a') * .75
        elif env is HALL:
            S.L.sun_col = r3.hexc('#ffe2b8') * 1.1; S.L.fill = r3.hexc('#7a80a0') * .7; S.L.bounce = r3.hexc('#4a4038') * .35
        else:
            S.L.sun_col = r3.hexc('#ffe0b0') * 1.15; S.L.fill = r3.hexc('#3a4a7a') * .65
        return S
    return SX.scene2(cam, env, roll=roll, shake=shake, lt=lt)

def _font(path, sz):
    try:
        f = ImageFont.truetype(path, sz)
        try: f.set_variation_by_axes([700])
        except Exception: pass
        return f
    except Exception: return CL.fnt(sz, 'xb')
def script_img(txt='Coca-Cola', size=(720, 300), bg=(242, 232, 206), fg=(176, 20, 36), k=1.0):
    """paper with the name in a plain cursive-like italic font (NOT the trademark logo). k = how much is written (0..1)"""
    im = Image.new('RGB', size, bg); d = ImageDraw.Draw(im)
    for y in range(40, size[1], 34): d.line((20, y, size[0] - 20, y), fill=(220, 206, 176), width=2)
    f = _font(CURSIVE, 150)
    lay = Image.new('L', size, 0); dl = ImageDraw.Draw(lay)
    dl.text((size[0] / 2, size[1] / 2), txt, font=f, fill=255, anchor='mm')
    w = int(size[0] * cl(k))
    m = np.array(lay); m[:, w:] = 0
    col = Image.new('RGB', size, fg)
    im.paste(col, (0, 0), Image.fromarray(m))
    return im

# ====================================================================== props
def can(S, p, col=COKE, yaw=0.0, s=1.0, txt=None, R=None):
    """generic soda can, p = bottom centre"""
    R = R if R is not None else Ry(yaw); P_ = V(*p)
    n = 9
    body = CL.cvx.hull([(math.cos(a) * .1 * s, y * s, math.sin(a) * .1 * s) for a in np.linspace(0, 2 * PI, n)[:-1] for y in (.02, .3)])
    S.rs.cvx(P_ + R @ V(0, 0, 0), body, M(col, .45), R)
    S.rs.cvx(P_, CL.cvx.hull([(math.cos(a) * .085 * s, y * s, math.sin(a) * .085 * s) for a in np.linspace(0, 2 * PI, n)[:-1] for y in (0, .02, .3, .33)]), M('#c8ccd4', .7), R)
    S.rs.pbox(P_ + R @ V(0, .17 * s, .095 * s), V(.06 * s, .035 * s, .01 * s), M('#f4f0ea', .3), R)   # white band (plain)
def bottle(S, p, s=1.0, col='#5a8a6a', liquid='#3a1a12', R=None):
    """contour-ish glass bottle (generic), p = bottom centre"""
    R = R if R is not None else Ry(0); P_ = V(*p)
    prof = [(0, .07), (.08, .075), (.2, .062), (.3, .075), (.42, .05), (.55, .03), (.6, .03)]
    pts = [(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 8)[:-1] for (y, r) in prof]
    S.rs.cvx(P_, CL.cvx.hull(pts), M(col, .8, .05), R)
    S.rs.cvx(P_ + R @ V(0, .01 * s, 0), CL.cvx.hull([(math.cos(a) * .06 * s, y * s, math.sin(a) * .06 * s) for a in np.linspace(0, 2 * PI, 7)[:-1] for y in (0, .3)]), M(liquid, .5), R)
    S.rs.cvx(P_ + R @ V(0, .6 * s, 0), CL.cvx.hull([(math.cos(a) * .036 * s, y * s, math.sin(a) * .036 * s) for a in np.linspace(0, 2 * PI, 7)[:-1] for y in (0, .03)]), M('#d8c040', .6), R)
def glass_cup(S, p, fill=1.0, s=1.0, fizz=0.0, t=0.0):
    P_ = V(*p)
    S.rs.cvx(P_, CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 8)[:-1] for (y, r) in ((0, .06), (.26, .085))]), M('#c8e0e8', .9, .08))
    if fill > 0:
        S.rs.cvx(P_ + V(0, .015 * s, 0), CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 8)[:-1] for (y, r) in ((0, .052), (.23 * fill, .052 + .024 * fill))]), M('#4a1a10', .5, .05))
        S.rs.cvx(P_ + V(0, (.015 + .23 * fill) * s, 0), CL.cvx.hull([(math.cos(a) * (.075 * s), y * s, math.sin(a) * .075 * s) for a in np.linspace(0, 2 * PI, 8)[:-1] for y in (0, .02)]), M('#e8c8a0', .3))
    if fizz > 0:
        rng = random.Random(int(p[0] * 100))
        for k in range(5):
            ph = rng.random(); y = ((t * .8 + ph) % 1) * .3 * s
            S.rs.ell(P_ + V(rng.uniform(-.04, .04) * s, .04 * s + y, rng.uniform(-.04, .04) * s), V(.012, .012, .012) * s, M('#ffffff', .2, .6 * fizz))
def jug(S, p, s=1.0, yaw=0.0, R=None):
    R = R if R is not None else Ry(yaw); P_ = V(*p)
    prof = [(0, .14), (.1, .2), (.32, .2), (.44, .12), (.52, .06), (.58, .06)]
    S.rs.cvx(P_, CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for (y, r) in prof]), M('#d8c8a8', .35), R)
    S.rs.cvx(P_, CL.cvx.hull([(math.cos(a) * .205 * s, y * s, math.sin(a) * .205 * s) for a in np.linspace(0, 2 * PI, 9)[:-1] for y in (.0, .1)]), M('#7a5a3a', .3), R)
    S.rs.cap(P_ + R @ V(.12 * s, .48 * s, 0), P_ + R @ V(.24 * s, .3 * s, 0), .025 * s, M('#d8c8a8', .3))
    S.rs.cvx(P_ + R @ V(0, .58 * s, 0), CL.cvx.hull([(math.cos(a) * .05 * s, y * s, math.sin(a) * .05 * s) for a in np.linspace(0, 2 * PI, 6)[:-1] for y in (0, .06)]), M('#a07a4a', .3), R)
def kettle(S, p, t=0.0, s=1.0, bub=1.0):
    """big brass kettle with bubbling dark syrup, p = bottom centre"""
    P_ = V(*p)
    S.rs.cvx(P_, CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 11)[:-1] for (y, r) in ((0, .4), (.15, .55), (.6, .6), (.75, .55))]), M(BRASS, .75))
    S.rs.cvx(P_ + V(0, .74 * s, 0), CL.cvx.hull([(math.cos(a) * r * s, y * s, math.sin(a) * r * s) for a in np.linspace(0, 2 * PI, 11)[:-1] for (y, r) in ((0, .6), (.05, .62))]), M('#e0b060', .8))
    S.rs.cvx(P_ + V(0, .6 * s, 0), CL.cvx.hull([(math.cos(a) * .53 * s, y * s, math.sin(a) * .53 * s) for a in np.linspace(0, 2 * PI, 10)[:-1] for y in (0, .14)]), M('#3a140a', .5, .1))
    for sx in (-1, 1): S.rs.cap(P_ + V(sx * .62 * s, .62 * s, 0), P_ + V(sx * .72 * s, .5 * s, 0), .04 * s, M('#8a6a2a', .6))
    if bub > 0:
        rng = random.Random(3)
        for k in range(7):
            ph = rng.random(); a = rng.uniform(0, 2 * PI); r = rng.uniform(0, .4)
            ph2 = (t * 1.6 + ph) % 1
            S.rs.ell(P_ + V(math.cos(a) * r * s, (.75 + .05 * ph2) * s, math.sin(a) * r * s), V(.06, .05, .06) * s * (.4 + ph2), M('#6a2a16', .6, .1))
        for k in range(4):   # steam
            ph = ((t * .5 + k * .25) % 1)
            S.rs.ell(P_ + V(.15 * math.sin(k * 2 + t), (.9 + ph * 1.4) * s, .1 * math.cos(k)), V(.18, .14, .18) * s * (.5 + ph), M('#e8e0e0', .1, .25 * (1 - ph) * bub))
    # stirring paddle
    S.rs.cap(P_ + V(.15 * math.sin(t * 2), .7 * s, .15 * math.cos(t * 2)), P_ + V(.35 * math.sin(t * 2), 1.5 * s, .3), .03 * s, M('#8a5a30', .2))
def stove(S, p, t=0.0):
    P_ = V(*p)
    box(S, P_ + V(0, .5, 0), (.75, .5, .6), '#24242a', .5)
    box(S, P_ + V(0, 1.02, 0), (.8, .03, .65), '#34343c', .6)
    box(S, P_ + V(0, .4, .61), (.3, .2, .02), '#ff7a20', .2, em=1.0 + .4 * math.sin(t * 9))
    S.rs.cap(P_ + V(.5, 1.0, -.4), P_ + V(.5, 5.0, -.4), .1, M('#2a2a30', .5))
def jar(S, p, col, s=1.0, lab=True):
    P_ = V(*p)
    S.rs.cvx(P_, CL.cvx.hull([(math.cos(a) * .11 * s, y * s, math.sin(a) * .11 * s) for a in np.linspace(0, 2 * PI, 7)[:-1] for y in (0, .32)]), M('#d8e8e8', .8, .05))
    S.rs.cvx(P_ + V(0, .02, 0), CL.cvx.hull([(math.cos(a) * .09 * s, y * s, math.sin(a) * .09 * s) for a in np.linspace(0, 2 * PI, 7)[:-1] for y in (0, .22)]), M(col, .4))
    S.rs.cvx(P_ + V(0, .32 * s, 0), CL.cvx.hull([(math.cos(a) * .08 * s, y * s, math.sin(a) * .08 * s) for a in np.linspace(0, 2 * PI, 7)[:-1] for y in (0, .06)]), M('#3a2a1a', .3))
    if lab: S.rs.pbox(P_ + V(0, .15 * s, .1 * s), V(.06, .05, .005) * s, M('#f0e6c8', .2))
def tap(S, p):
    P_ = V(*p)
    S.rs.cap(P_, P_ + V(0, .5, 0), .05, M('#d8d8e0', .8))
    S.rs.cap(P_ + V(0, .5, 0), P_ + V(0, .5, .22), .04, M('#d8d8e0', .8))
    S.rs.cap(P_ + V(0, .5, .22), P_ + V(0, .38, .25), .03, M('#d8d8e0', .8))
    S.rs.ell(P_ + V(0, .62, 0), V(.06, .06, .06), M('#2a1a10', .4))
def sign_board(S, p, txt, yaw=0.0, t=0.0, col='#f4f0e4', fg='#c8102e', w=.9, h=.5, pole=1.3, ph=0.0):
    """protest sign on a stick, p = hand-ish point (bottom of the stick)"""
    R = Ry(yaw) @ Rz(.08 * math.sin(t * 4 + ph)); P_ = V(*p)
    S.rs.cap(P_, P_ + R @ V(0, pole, 0), .03, M('#a07a4a', .2))
    tbox(S, P_ + R @ V(0, pole + h, 0), (w, h, .02), '#ffffff', timg('sg_' + txt, lambda: SX._sign_img(txt, (512, int(512 * h / w)), col, fg, fs=90)), R, faces=('+z', '-z'))
def phone(S, p, yaw=0.0, ring=0.0, t=0.0):
    R = Ry(yaw); P_ = V(*p); sh = .02 * math.sin(t * 60) * ring
    box(S, P_ + V(sh, .06, 0), (.16, .06, .12), '#c8282a', .5, R=R)
    S.rs.cap(P_ + R @ V(-.14, .16 + sh * 2, 0), P_ + R @ V(.14, .16 - sh * 2, 0), .045, M('#c8282a', .5))
def letters_pile(S, p, n=18, seed=3, s=1.0):
    rng = random.Random(seed)
    for k in range(n):
        a = rng.uniform(0, 2 * PI); r = rng.uniform(0, .6) * s
        S.rs.pbox(V(p[0] + math.cos(a) * r, p[1] + .02 + k * .018 * s, p[2] + math.sin(a) * r * .7), V(.16, .006, .1) * s, M(('#f4f0e4', '#e8dcc0', '#f0e0e0')[k % 3], .2), Ry(rng.uniform(0, PI)))
        if k % 4 == 0: S.rs.pbox(V(p[0] + math.cos(a) * r, p[1] + .03 + k * .018 * s, p[2] + math.sin(a) * r * .7), V(.03, .003, .03) * s, M('#c8282a', .2), Ry(rng.uniform(0, PI)))
def tv85(S, p, yaw=0.0, img=None, k=1.0):
    R = Ry(yaw); P_ = V(*p)
    box(S, P_, (.7, .55, .45), '#5a4a3a', .3, R=R)
    if img is not None: tbox(S, P_ + R @ V(-.1, 0, .46), (.48, .4, .01), '#ffffff', img, R, em=k)
    for j in range(2): S.rs.ell(P_ + R @ V(.52, .2 - j * .2, .46), V(.05, .05, .02), M('#c8c8c8', .6))
    S.rs.cap(P_ + R @ V(-.2, .55, 0), P_ + R @ V(-.5, 1.1, 0), .012, M('#c8c8d0', .8)); S.rs.cap(P_ + R @ V(.2, .55, 0), P_ + R @ V(.5, 1.1, 0), .012, M('#c8c8d0', .8))
def podium(S, p, txt='NEW', col='#c8102e'):
    P_ = V(*p)
    box(S, P_ + V(0, .6, 0), (.5, .6, .35), '#2a2c38', .3)
    tbox(S, P_ + V(0, .8, .36), (.42, .2, .01), '#ffffff', timg('pod_' + txt, lambda: SX._sign_img(txt, (420, 200), col, '#ffffff', fs=90)))
    for sx in (-.15, .15): S.rs.cap(P_ + V(sx, 1.2, .1), P_ + V(sx * 1.3, 1.5, .3), .015, M('#1a1a1a', .5)); S.rs.ell(P_ + V(sx * 1.3, 1.52, .32), V(.04, .05, .04), M('#3a3a40', .5))

# ====================================================================== 1886 pharmacy interior
def _plank(lp, n, col, tp, sz):
    y = lp[:, 1]; x = lp[:, 0]
    row = np.floor((y + 50) / .45)
    v = .85 + .22 * _hash(row, np.floor((x + 50) / 2.2 + row * .37), 3.0)
    gap = ((y + 50) / .45 - row) < .05
    c = np.asarray(r3.hexc(tp.get('c', '#5a3420')), np.float32)
    return np.where(gap[:, None], c[None] * .45, c[None] * v[:, None]).astype(np.float32)
JARC = ['#8a2a2a', '#2a6a4a', '#c8963a', '#3a4a8a', '#6a3a6a', '#c86a2a', '#4a7a2a']
def pharmacy(S, t=0.0, kettle_on=1.0, customers=0, fizz=0.0, sign=True, dark=0.0):
    def shell():
        S.rs.box(V(0, 5, -4.5), V(8.5, 5, .1), mat('#ffffff', .1, 0, tx_stripes, dict(cols=['#3a4a3a', '#34432f'], w=.4)))
        for x in (-7.5, 7.5): box(S, (x, 5, 0), (.15, 5, 6), '#34432f', .1)
        box(S, (0, 9.6, 0), (8.5, .1, 6), '#2a1a12')
        for x in range(-6, 7, 2): box(S, (x, 9.3, -.5), (.15, .2, 5.5), '#3a2416', .2)
        # apothecary shelves with jars (back wall)
        for k in range(4):
            y = 2.3 + k * .95
            box(S, (-.8, y, -4.15), (5.6, .05, .3), WOOD2, .3)
            for j in range(16):
                x = -6.0 + j * .7
                jar(S, (x, y + .05, -4.1), JARC[(j * 3 + k) % 7], .95 + .2 * ((j + k) % 2))
        for x in (-6.5, 4.8): box(S, (x, 3.8, -4.15), (.08, 2.2, .32), WOOD, .2)
        if sign:
            tbox(S, (-.8, 6.75, -4.3), (2.6, .38, .05), '#ffffff', timg('pharm_sign', lambda: SX._sign_img('PHARMACY  ·  ATLANTA', (900, 130), '#2a1a12', '#e8c070', fs=78, border='#c8963a')), em=.4)
        # gas lamps
        for x in (-3.5, 2.0):
            S.rs.cap(V(x, 9.5, -.5), V(x, 7.6, -.5), .015, M('#1a1a1a'))
            S.rs.cvx(V(x, 7.4, -.5), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 8)[:-1] for (r, y) in ((.08, .2), (.25, -.15))]), M('#e8d8a8', .3, 1.2 * (1 - dark)))
        # window with night/dusk outside, left wall
        box(S, (-7.3, 4.5, -1.0), (.05, 1.6, 1.2), '#2a3a6a', .1, em=.5)
        for d in (-1, 0, 1): box(S, (-7.25, 4.5, -1.0 + d * .6), (.05, 1.6, .04), '#2a1a12')
        # wall clock + poster
        SX.wall_clock2(S, (4.2, 6.6, -4.35), 0, 9, 15, .9)
        SX.plant(S, (6.6, 0, -3.6), 1.0, 2)
        # barrels and crates
        for k, (x, z) in enumerate(((5.6, -1.8), (6.4, -.8), (-6.4, -2.4))):
            S.rs.cvx(V(x, 0, z), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 9)[:-1] for (y, r) in ((0, .42), (.5, .5), (1.0, .42))]), M('#7a4a2a', .2))
            for y in (.15, .85): S.rs.cvx(V(x, y, z), CL.cvx.hull([(math.cos(a) * .48, yy, math.sin(a) * .48) for a in np.linspace(0, 2 * PI, 9)[:-1] for yy in (0, .06)]), M('#3a3a40', .5))
    nc(S, shell)
    # soda fountain counter (marble top) with taps, glasses, jug
    def counter():
        box(S, (-1.1, .7, -1.9), (2.3, .7, .5), WOOD, .25)
        for j in range(6): box(S, (-3.0 + j * .76, .7, -1.38), (.3, .55, .02), WOOD2, .2)
        box(S, (-1.1, 1.43, -1.9), (2.4, .05, .6), '#e8e4dc', .5)
        box(S, (-1.6, 1.75, -2.3), (1.3, .28, .15), '#d8d0c0', .6)
        for j in range(4): tap(S, (-2.6 + j * .65, 1.75, -2.2))
        S.rs.pbox(V(.6, 1.75, -2.0), V(.3, .25, .25), M('#3a3a40', .6))   # register
        S.rs.pbox(V(.6, 2.06, -1.9), V(.2, .07, .02), M('#e8e0c0', .2, .4))
    nc(S, counter)
    for j in range(4): glass_cup(S, (-2.9 + j * .5, 1.48, -1.6), 1.0 if j % 2 == 0 else 0.0, 1.0, fizz, t + j)
    jug(S, (.0, 1.48, -1.8), .8)
    stove(S, (2.8, 0, -2.6), t)
    if kettle_on: kettle(S, (2.8, 1.05, -2.6), t, 1.0, kettle_on)
    for x in (-2.6, -1.4, -.2):   # stools
        S.rs.cap(V(x, 0, -.95), V(x, .9, -.95), .04, M('#2a2a30', .6))
        S.rs.cvx(V(x, .9, -.95), CL.cvx.hull([(math.cos(a) * .26, y, math.sin(a) * .26) for a in np.linspace(0, 2 * PI, 8)[:-1] for y in (0, .1)]), M('#8a1a1a', .3))
    if customers:
        rng = random.Random(4)
        def cus():
            for j, (x, z, yw) in enumerate(((-5.2, -.4, .6), (5.0, .2, -.7), (-4.6, 1.4, .9), (4.4, 1.6, -1.0))[:customers]):
                SX.customer(S, (x, 0, z), yw, ('#5a2a3a', '#2a4a6a', '#4a5a2a', '#6a4a2a')[j], sit=False, t=t, ph=j)
        nc(S, cus)
def pharm_floor():
    a = r3.hexc('#2a2420'); b = r3.hexc('#d8ccb4')
    def f(x, z):
        k = ((np.floor(x / .7) + np.floor(z / .7)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32) * (.75 + .35 * np.exp(-(x ** 2 + (z + 1) ** 2) / 10))[:, None]
    return f
def wood_floor():
    a = r3.hexc('#5a3820'); g = r3.hexc('#2a180c')
    def f(x, z):
        row = np.floor(x / .45); v = .82 + .25 * _hash(row, np.floor(z / 2.0 + row * .3), 1.0)
        gap = (x / .45 - row) < .05
        return np.where(gap[:, None], g[None], a[None] * v[:, None]).astype(np.float32)
    return f

# ====================================================================== Frank's desk (script logo)
def writing_desk(S, p, t=0.0, write=1.0, yaw=0.0):
    R = Ry(yaw); P_ = V(*p)
    box(S, P_ + R @ V(0, 1.16, 0), (1.1, .05, .55), WOOD2, .3, R=R)
    for sx in (-1, 1):
        box(S, P_ + R @ V(sx * .95, .58, 0), (.1, .58, .5), WOOD, .2, R=R)
    tbox(S, P_ + R @ V(0, 1.215, .08), (.42, .18, .005), '#ffffff', timg('script_%d' % int(write * 20), lambda: script_img(k=write)), R @ Rx(-PI / 2), faces=('+z',))
    S.rs.ell(P_ + R @ V(.75, 1.26, -.2), V(.08, .06, .08), M('#141418', .4))   # inkwell
    S.rs.cap(P_ + R @ V(.75, 1.3, -.2), P_ + R @ V(.85, 1.6, -.1), .01, M('#e8e0d0', .2))
    for k in range(3): S.rs.pbox(P_ + R @ V(-.75, 1.23 + k * .03, -.1), V(.2, .012, .28), M(('#e8dcc0', '#d8c8a0')[k % 2], .2), R @ Ry(.1 * k))
    S.rs.ell(P_ + R @ V(-.6, 1.5, -.35), V(.12, .14, .12), M('#ffd890', .1, 1.3))   # oil lamp
    S.rs.cvx(P_ + R @ V(-.6, 1.21, -.35), CL.cvx.hull([(math.cos(a) * .12, y, math.sin(a) * .12) for a in np.linspace(0, 2 * PI, 7)[:-1] for y in (0, .15)]), M(BRASS, .6), R)

# ====================================================================== Jacobs' Pharmacy street, dusk
def jacobs_ext(S, t=0.0, lit=1.0):
    def shell():
        S.rs.box(V(0, 4.5, -4.5), V(7, 4.5, .5), mat('#ffffff', .1, 0, SX.tx_brick, dict(c='#7a3a2a')) if hasattr(SX, 'tx_brick') else M('#7a3a2a'))
        tbox(S, (-.6, 5.4, -3.95), (3.4, .5, .06), '#ffffff', timg('jacobs', lambda: SX._sign_img("JACOBS' PHARMACY", (1000, 150), '#1a2a22', '#e8c070', fs=92, border='#c8963a')), em=.5)
        box(S, (-1.2, 2.4, -3.98), (2.8, 1.6, .04), '#ffc878', .1, em=.95 * lit)   # shop window
        for d in (-2, -1, 0, 1, 2): box(S, (-1.2 + d * 1.1, 2.4, -3.92), (.05, 1.6, .05), '#2a1a12')
        box(S, (-1.2, .55, -3.9), (2.9, .55, .12), '#3a2a1a', .2)
        for j in range(7): jar(S, (-3.4 + j * .7, 1.12, -3.75), JARC[j % 7], 1.3)
        box(S, (3.3, 2.0, -3.96), (.8, 2.0, .05), '#3a2016', .2)   # door
        box(S, (3.3, 2.6, -3.9), (.55, .8, .02), '#ffc878', .1, em=.7 * lit)
        SX._awning(S, -4.2, 1.8, 4.2, -3.9, 1.0, ('#2a5a3a', '#f0e8d0'))
        for k in range(3):   # upstairs windows
            box(S, (-3.5 + k * 3.2, 7.0, -3.96), (.7, .8, .04), '#ffd890' if k != 1 else '#2a3050', .1, em=.6)
        SX.building(S, (-11, 5, -6), (3.5, 5, 1), '#5a3a3a', 2, t, .4)
        SX.building(S, (11, 4.5, -6), (3.5, 4.5, 1), '#4a3a4a', 3, t, .4)
        for x in (-5.6, 5.6):   # gas street lamps
            S.rs.cap(V(x, 0, 1.2), V(x, 3.6, 1.2), .06, M('#1a1a1e', .5))
            S.rs.cvx(V(x, 3.6, 1.2), CL.cvx.hull([(math.cos(a) * r, y, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 7)[:-1] for (r, y) in ((.12, 0), (.22, .35), (.06, .55))]), M('#ffd890', .2, 1.5))
        # horse cart silhouette right
        box(S, (7.2, 1.0, 1.6), (1.1, .35, .6), '#5a3a22', .2)
        for z in (1.0, 2.2): S.rs.cvx(V(7.2, .55, z), CL.cvx.hull([(0, math.cos(a) * .55, math.sin(a) * .55) for a in np.linspace(0, 2 * PI, 9)[:-1]] + [(.06, 0, 0), (-.06, 0, 0)]), M('#3a2418', .2))
    nc(S, shell)
def street_g(t=0.0): return SX.street_ground(t)

# ====================================================================== Candler's office 1891
def office1890(S, t=0.0, coupons=1):
    def shell():
        S.rs.box(V(0, 5, -4.4), V(8, 5, .1), mat('#ffffff', .1, 0, _plank, dict(c='#5a3420')))
        for x in (-7.2, 7.2): box(S, (x, 5, 0), (.15, 5, 6), '#4a2c1a', .1)
        box(S, (0, 9.6, 0), (8, .1, 6), '#2a1a10')
        box(S, (0, 1.2, -4.25), (8, .05, .08), '#3a2010')
        # big window with dusk city
        box(S, (-3.2, 5.2, -4.28), (1.6, 1.8, .04), '#e09060', .1, em=.7)
        for d in (-1, 0, 1): box(S, (-3.2 + d * .8, 5.2, -4.22), (.05, 1.8, .05), '#2a1a12')
        box(S, (-3.2, 5.2, -4.22), (1.6, .05, .05), '#2a1a12')
        framed = SX.framed
        framed(S, (2.4, 5.8, -4.3), SX.pil2f(SX._sign_img('DRINK  5¢', (400, 300), '#c8102e', '#f4f0e4', fs=90)), .8, .6)
        SX.bookshelf(S, (5.6, 0, -3.9), 0, 1.2, 3.0, 4, 9)
        SX.wall_clock2(S, (.2, 6.9, -4.3), 0, 4, 40, .8)
        # safe
        box(S, (-5.6, .9, -3.6), (.7, .9, .6), '#2a2e3a', .6)
        S.rs.ell(V(-5.6, 1.1, -2.98), V(.14, .14, .04), M(BRASS, .8))
    nc(S, shell)
    box(S, (0, 1.2, -1.7), (1.7, .06, .75), '#5a2e18', .4)
    for sx in (-1, 1): box(S, (sx * 1.25, .6, -1.7), (.38, .6, .65), '#4a2614', .3)
    if coupons:
        rng = random.Random(7)
        for s_ in range(6):
            x = -1.3 + s_ * .5; n = 4 + (s_ * 3) % 6
            for k in range(n):
                S.rs.pbox(V(x + rng.uniform(-.02, .02), 1.27 + k * .028, -1.6 + rng.uniform(-.02, .02)), V(.2, .012, .1), M(('#f4e8c8', '#e8d4a0')[k % 2], .2), Ry(rng.uniform(-.15, .15)))
            S.rs.pbox(V(x, 1.28 + n * .028, -1.6), V(.08, .004, .04), M('#c8102e', .2), Ry(0))
    S.rs.pbox(V(1.2, 1.4, -2.0), V(.22, .15, .2), M('#2a2a30', .5))   # ink + stamp
    glass_cup(S, (-1.4, 1.26, -2.0), 1.0)

# ====================================================================== bottling line 1899
def bottling(S, t=0.0, run=1.0):
    def shell():
        S.rs.box(V(0, 5, -5), V(9, 5, .1), mat('#ffffff', .1, 0, SX.tx_brick, dict(c='#6a3a2a')) if hasattr(SX, 'tx_brick') else M('#6a3a2a'))
        for x in (-8.5, 8.5): box(S, (x, 5, 0), (.15, 5, 7), '#5a3226', .1)
        box(S, (0, 9.6, 0), (9, .1, 7), '#2a2622')
        for k in range(3):
            box(S, (-5 + k * 5, 6.0, -4.9), (1.3, 1.5, .04), '#c8d8f0', .1, em=.55)
            for d in (-1, 0, 1): box(S, (-5 + k * 5 + d * .65, 6.0, -4.85), (.04, 1.5, .05), '#2a2622')
        tbox(S, (0, 8.2, -4.9), (3.4, .45, .05), '#ffffff', timg('bottling', lambda: SX._sign_img('BOTTLING WORKS  1899', (1000, 130), '#1a1a1e', '#f0e0b0', fs=84, border='#c8963a')), em=.4)
        for x in (-4, 0, 4):
            S.rs.cap(V(x, 9.5, -1.4), V(x, 7.8, -1.4), .015, M('#1a1a1a'))
            S.rs.ell(V(x, 7.6, -1.4), V(.22, .14, .22), M('#ffe0a0', .1, 1.4))
        # crates of bottles stacked
        for k, (x, z, n) in enumerate(((-6.8, -3.5, 3), (-5.6, -3.6, 2), (6.4, -3.4, 3), (6.6, -1.8, 2))):
            for j in range(n):
                box(S, (x, .3 + j * .62, z), (.55, .3, .4), '#8a5a30', .2)
                for b in range(3): S.rs.cap(V(x - .3 + b * .3, .6 + j * .62, z), V(x - .3 + b * .3, .75 + j * .62, z), .05, M('#5a8a6a', .6))
    nc(S, shell)
    # conveyor
    box(S, (0, 1.15, -1.4), (6.5, .08, .35), '#2a2a30', .6)
    for x in np.arange(-6, 6.5, 1.5):
        box(S, (x, .55, -1.15), (.06, .55, .06), '#3a3a42', .5); box(S, (x, .55, -1.65), (.06, .55, .06), '#3a3a42', .5)
    off = (t * .9 * run) % .6
    for j in range(22):
        x = -6.2 + j * .6 + off
        if x > 6.3: continue
        bottle(S, (x, 1.23, -1.4), 1.5, '#5a8a6a', '#3a1a12' if x > -1.0 else '#8aa8a0')
    # filling machine over the line
    box(S, (-1.0, 2.6, -1.4), (.7, .5, .5), '#5a5e6a', .6)
    for k in range(3): S.rs.cap(V(-1.4 + k * .4, 2.1, -1.4), V(-1.4 + k * .4, 1.9 + .06 * math.sin(t * 8 + k), -1.4), .04, M('#c8ccd4', .8))
    S.rs.cap(V(-1.0, 3.1, -1.4), V(-1.0, 9.4, -1.4), .08, M('#3a3e48', .5))
    S.rs.ell(V(-1.0, 2.75, -.88), V(.08, .08, .03), M('#ff3020', .3, 1.0 if (t * 2) % 1 < .5 else .2))
def hall_floor():
    a = r3.hexc('#4a4a50'); b = r3.hexc('#3e3e44')
    def f(x, z):
        k = ((np.floor(x / 1.2) + np.floor(z / 1.2)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32) * (.8 + .3 * np.exp(-(x ** 2 + (z + 1) ** 2) / 12))[:, None]
    return f

# ====================================================================== montage: beach + train
def beach(S, t=0.0):
    def shell():
        S.rs.box(V(0, -.5, -40), V(80, .5, 30), M('#2a8ad8', .6, .1))   # sea
        for k in range(5): S.rs.pbox(V(-12 + k * 6 + 1.5 * math.sin(t + k), .02, -9.5), V(1.2, .02, .08), M('#e8f4ff', .2, .5))
        SX.palm(S, -5.6, -3.0, 6.0, 1, t); SX.palm(S, 6.0, -4.0, 5.5, 2, t)
        for x, col in ((-2.8, '#e8322f'), (3.2, '#2a6ad8')):
            S.rs.cap(V(x, 0, -2.2), V(x, 3.0, -2.2), .04, M('#f0f0f0', .3))
            S.rs.cvx(V(x, 3.0, -2.2), CL.cvx.hull([(math.cos(a) * 1.4, -.35, math.sin(a) * 1.4) for a in np.linspace(0, 2 * PI, 9)[:-1]] + [(0, .25, 0)]), M(col, .3))
        box(S, (-2.4, .2, -1.6), (.9, .03, .45), '#f4d040', .2)   # towel
        box(S, (2.4, .4, -1.0), (.5, .4, .35), '#e0e4ec', .4)   # cooler
    nc(S, shell)
    for j in range(5): bottle(S, (2.1 + j * .15, .8, -1.0 - .05 * j), .9)
def sand_g():
    a = r3.hexc('#f0d8a0'); b = r3.hexc('#e4c88a')
    def f(x, z):
        v = .92 + .12 * np.sin(x * 1.3 + np.sin(z * .7) * 2) * np.cos(z * 1.1)
        return (a[None] * v[:, None]).astype(np.float32)
    return f
def train_plate(S, t=0.0, x0=0.0):
    def shell():
        for k in range(3):
            x = x0 - 9 + k * 7.6
            box(S, (x, 2.4, -3.5), (3.6, 1.6, 1.4), ('#2a4a3a', '#6a2a22', '#2a4a3a')[k], .3)
            box(S, (x, 4.05, -3.5), (3.7, .12, 1.45), '#1a1a1e', .3)
            for w in range(4): box(S, (x - 2.6 + w * 1.75, 2.9, -2.08), (.5, .45, .02), '#ffd890', .1, em=.8)
            for sx in (-2.4, 2.4): S.rs.cvx(V(x + sx, .55, -2.1), CL.cvx.hull([(math.cos(a) * .5, math.sin(a) * .5 + .0, 0) for a in np.linspace(0, 2 * PI, 9)[:-1]] + [(0, 0, -.08)]), M('#1a1a1e', .5))
        tbox(S, (x0 - 1.4, 3.4, -2.05), (1.2, .3, .02), '#ffffff', timg('train_sign', lambda: SX._sign_img('ICE COLD 5¢', (500, 120), '#c8102e', '#f4f0e4', fs=70)))
        box(S, (0, .1, -3.4), (14, .1, .2), '#3a3a40', .6)
    nc(S, shell)

# ====================================================================== vault
def vault(S, t=0.0, open_=1.0, glow=1.0):
    def shell():
        S.rs.box(V(0, 5, -4.6), V(8, 5, .1), M('#3a3e48', .5))
        for x in (-7.2, 7.2): box(S, (x, 5, 0), (.15, 5, 6), '#2e323c', .4)
        box(S, (0, 9.6, 0), (8, .1, 6), '#1a1c22')
        for k in range(6):   # wall rivets / panels
            for j in range(3): box(S, (-6 + k * 2.4, 2 + j * 2.6, -4.48), (1.0, 1.1, .03), '#454a56', .6)
    nc(S, shell)
    # round vault door ring at the back wall, door swung open on the right
    ring = [(math.cos(a) * 2.6, 3.0 + math.sin(a) * 2.6) for a in np.linspace(0, 2 * PI, 17)[:-1]]
    for (x, y) in ring: box(S, (x, y, -4.35), (.55, .55, .2), '#8a8e98', .8)
    a = -1.4 * open_
    R = Ry(a); hinge = V(2.6, 3.0, -4.1)
    S.rs.cvx(hinge + R @ V(-2.4, 0, .25), CL.cvx.hull([(math.cos(b) * 2.3, math.sin(b) * 2.3, z) for b in np.linspace(0, 2 * PI, 17)[:-1] for z in (-.25, .25)]), M('#a8acb6', .85), R @ Rx(PI / 2) @ Rx(-PI / 2))
    for k in range(6):
        b = k * PI / 3 + t * .2
        S.rs.cap(hinge + R @ V(-2.4, 0, .55), hinge + R @ V(-2.4 + math.cos(b) * .9, math.sin(b) * .9, .55), .07, M('#d8dce4', .9))
    S.rs.ell(hinge + R @ V(-2.4, 0, .58), V(.3, .3, .1), M(BRASS, .9))
    # pedestal + glowing recipe
    box(S, (0, .8, -2.6), (.45, .8, .45), '#2a2c34', .5)
    box(S, (0, 1.62, -2.6), (.55, .04, .55), '#4a4e5a', .6)
    tbox(S, (0, 2.1, -2.6), (.4, .5, .01), '#ffffff', timg('recipe', _recipe_img), Rx(-.15), em=.6 + .6 * glow)
    S.rs.ell(V(0, 2.1, -2.75), V(.7, .8, .1), M('#ffe080', .1, .5 * glow))
    # lasers
    for k in range(3):
        y = .6 + k * .5
        S.rs.cap(V(-4, y, -1.2 + k * .3), V(4, y + .1, -1.6 + k * .3), .012, M('#ff3030', .1, 2.0 * glow))
def _recipe_img():
    im = Image.new('RGB', (400, 500), (240, 226, 190)); d = ImageDraw.Draw(im)
    f = _font(CURSIVE, 44); g = _font(CURSIVE, 26)
    d.text((200, 50), 'Merchandise 7X', font=f, fill=(120, 30, 20), anchor='mm')
    for k in range(9):
        y = 120 + k * 40
        d.text((40, y), '????  ·  ' + '?' * (4 + (k * 3) % 5), font=g, fill=(80, 50, 30), anchor='lm')
    d.rectangle((8, 8, 392, 492), outline=(150, 100, 40), width=6)
    return im
def vault_floor():
    a = r3.hexc('#2a2e38'); b = r3.hexc('#22262e')
    def f(x, z):
        k = ((np.floor(x / 1.0) + np.floor(z / 1.0)) % 2) == 0
        return np.where(k[:, None], a[None], b[None]).astype(np.float32) * (.8 + .6 * np.exp(-(x ** 2 + (z + 2.6) ** 2) / 4))[:, None]
    return f

# ====================================================================== 1985 street protest
PROTEST = ['BRING BACK OLD COKE', 'WE WANT THE ORIGINAL', 'OLD COKE OR NOTHING', 'NO NEW COKE!']
def street85(S, t=0.0, crowd=1):
    def shell():
        for k, (x, w, h, col) in enumerate(((-9, 3, 7, '#3a3a5a'), (-3, 2.8, 9, '#4a3a4a'), (3, 3, 8, '#34405e'), (9, 3, 6.5, '#4a3a3a'))):
            SX.building(S, (x, h, -6), (w, h, 1), col, k + 4, t, .5)
        tbox(S, (-3, 3.2, -4.95), (2.0, .4, .05), '#ffffff', timg('store85', lambda: SX._sign_img('SODA · SNACKS', (700, 140), '#1a1a2a', '#ff5a8a', fs=80)), em=.9)
        SX.street_lamp2(S, -6.0, .6, 5.0); SX.street_lamp2(S, 6.0, .6, 5.0)
        SX.car2005(S, (8.0, 0, 3.0), PI / 2, '#a8402a')
    nc(S, shell)
    if crowd:
        def cr():
            rng = random.Random(9)
            for j in range(9):
                x = -6 + j * 1.5 + rng.uniform(-.3, .3); z = -3.4 + rng.uniform(-.4, .4)
                SX.customer(S, (x, 0, z), rng.uniform(-.3, .3), ('#a83a3a', '#2a6ad8', '#e8a020', '#3a8a4a', '#8a3aa8')[j % 5], sit=False, t=t * 2, ph=j)
                if j % 2 == 0: sign_board(S, (x + .3, 1.9 + .1 * math.sin(t * 5 + j), z + .2), PROTEST[(j // 2) % 4], 0, t, ph=j, w=.7, h=.35, pole=1.0)
        nc(S, cr)
