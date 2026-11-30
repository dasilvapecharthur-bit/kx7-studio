"""sets_v3.py — reusable sets built for LIGHTING v3 (30/11).  Optional: import it when the story fits.
Same low-poly style as sets_c2 (y up, floor y=0, characters ~3.2 tall facing +z, seen from +z).
Every set places its own practical lights (add_light) and light beams (add_beam), so light3 gives pools,
glow, shafts and rim light for free.  Background pieces are no_cast (fast).

  thai_street(S, t, cart=True, tuktuk=True, shop_txt='PHARMACY')   env TROPIC   ground thai_ground()
        Bangkok shophouse street by day: facade line z=-4.5 (open shop fronts, awnings, signs, AC units, balconies),
        sidewalk z[-4.5,1.6], curb z=1.7, road z>1.9, power poles + sagging cables, palms, food cart, tuk-tuk.
        Free zone x[-3,3] z[-2.5,1.4].  CAMS['thai_street'] main / low / wide / shop.
  tonic_lab(S, t, bottles=1.0, kettle=1.0)   env WARM_INT (look 'warm')   ground lab_floor()
        1970s Thai tonic pharmacy / small factory: back wall z=-4.2 with bottle shelves, workbench z=-2.4 (top y 1.25),
        steaming kettle (x=3.2), crates, ceiling fans, two pendant lamps with light cones, window x=-6 with a sun shaft.
        Free zone x[-3,3] z[-1.2,2.5].  CAMS['tonic_lab'] main / bench / wide.
  alpine(S, t, chalet=True)   env ALPINE   ground alpine_ground()
        Austrian Alps meadow by day: snowy peaks z<-40, pine forests, wooden chalet (x=5, z=-8), fence, flowers.
        Free zone x[-3,3] z[-1,3].  CAMS['alpine'] main / low / wide.
  office80(S, t, view='alps'|'night', lamp=1.0)   env WARM_INT   ground office80_floor()
        1980s marketing office: wood panelling, big window (z=-4) on the Alps (or a night town), desk z=-1.9 (top y 1.2)
        with rotary phone, typewriter, papers, ashtray-free; filing cabinet, plant, poster boards, desk lamp + ceiling lamp.
        Free zone x[-3,3] z[-1,2.5].  CAMS['office80'] main / desk / wide.
Props: amber_bottle(S,p,s,label), crate(S,p,n), kettle(S,p,t), fan(S,p,t), pendant(S,p,on,beam), pine(S,x,z,h),
       peak(S,x,z,h,w), tuktuk(S,p,yaw,col), food_cart(S,p,yaw,t), power_pole(S,x,z), rotary_phone(S,p), typewriter(S,p)
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e07')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, tx_brick, tx_stripes, _shade, F_BLACK
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
f32 = np.float32
TROPIC = dict(sky=('#2c86f0', '#fff0d4'), sun=(-.42, .78, .45), sun_col='#fff0d0', amb_col='#a8c0e0', fog=.0, fogc='#e8e4d8')
ALPINE = dict(sky=('#2f7ef0', '#e4f2ff'), sun=(-.55, .62, .55), sun_col='#fff4e4', amb_col='#9ab8e8', fog=.0, fogc='#d8ecff')
WARM_INT = SX.WARM_INT

def scene_v3(cam, env, roll=0.0, shake=0.0, lt=0.0, look=None):
    """scene2 + v3 look.  look=None -> auto ('day' for TROPIC/ALPINE, 'warm' for WARM_INT)."""
    S = sc(cam, env, roll=roll, shake=shake, lt=lt)
    if env is TROPIC or env is ALPINE:
        S.L.sun_col = r3.hexc(env['sun_col']) * 1.3; S.L.fill = r3.hexc(env['amb_col']) * .62
        S.L.bounce = r3.hexc('#e8c898') * .25
    elif env is WARM_INT:
        SX.warm_light(S)
    elif env is NIGHT:
        night_light(S)
    if look is not None: S.look = look
    return S

def _cyl(r, h, n=8, r2=None):
    r2 = r if r2 is None else r2
    return cvx.hull([(math.cos(a) * rr, y, math.sin(a) * rr) for a in np.linspace(0, 2 * PI, n + 1)[:-1] for (y, rr) in ((0, r), (h, r2))])

# ====================================================================== props
def amber_bottle(S, p, s=1.0, label='#e8c040', cap='#d8282a'):
    O = V(*p)
    S.rs.cvx(O, _cyl(.075 * s, .2 * s), M('#6a3410', .7, .12))
    S.rs.cvx(O + V(0, .2 * s, 0), _cyl(.075 * s, .07 * s, 8, .035 * s), M('#6a3410', .7, .12))
    S.rs.cvx(O + V(0, .27 * s, 0), _cyl(.038 * s, .04 * s), M(cap, .5))
    box(S, O + V(0, .1 * s, .072 * s), V(.055, .05, .004) * s, label, .2)
    box(S, O + V(0, .1 * s, .077 * s), V(.022, .022, .002) * s, '#c81e1e', .2)
def crate(S, p, n=6, yaw=0.0, col='#a8743a', seed=1):
    O = V(*p); R = Ry(yaw)
    box(S, O + R @ V(0, .2, 0), V(.45, .2, .32), col, .1, R=R)
    for dz in (-.32, .32): box(S, O + R @ V(0, .3, dz), V(.47, .03, .02), _shade(col, .7), .1, R=R)
    for i in range(n):
        x = -.33 + (i % 3) * .33; z = -.15 + (i // 3) * .3
        amber_bottle(S, O + R @ V(x, .4, z), .9)
def kettle(S, p, t=0.0, s=1.0, steam=True):
    O = V(*p)
    S.rs.cvx(O, _cyl(.55 * s, .9 * s, 10, .6 * s), M('#b8bcc4', .8))
    S.rs.cvx(O + V(0, .9 * s, 0), _cyl(.6 * s, .12 * s, 10, .3 * s), M('#9a9ea8', .8))
    for a in range(3):
        aa = a / 3 * 2 * PI
        S.rs.cap(O + V(math.cos(aa) * .45 * s, 0, math.sin(aa) * .45 * s), O + V(math.cos(aa) * .5 * s, -.0, math.sin(aa) * .5 * s) - V(0, .0, 0), .04 * s, M('#2a2a30'))
    S.rs.ell(O + V(0, .35 * s, 0), V(.62, .12, .62) * s, M('#ff6a20', .2, .9))       # burner glow
    add_light(S, O + V(0, .3 * s, .6 * s), '#ff8a3a', 1.3, 2.0)
    if steam:
        for j in range(5):
            ph = (t * .5 + j / 5) % 1
            S.rs.ell(O + V(math.sin(j * 2.1 + t) * .15, (1.1 + ph * 1.6) * s, .1 * math.cos(j)), V(.18, .14, .18) * s * (.6 + ph), M('#f4f0ea', .05, .25 * (1 - ph)))
def fan(S, p, t=0.0, s=1.0):
    O = V(*p)
    S.rs.cap(O, O - V(0, .6 * s, 0), .025, M('#2a2a30'))
    q = O - V(0, .6 * s, 0)
    S.rs.ell(q, V(.12, .08, .12) * s, M('#c8b890', .5))
    a0 = t * 7
    for k in range(4):
        R = Ry(a0 + k * PI / 2)
        box(S, q + R @ V(.55 * s, -.02, 0), V(.48, .012, .09) * s, '#6a4a2a', .3, R=R)
def pendant(S, p, on=1.0, beam=1.0, col='#ffd9a0', drop=1.6, shade='#1e4a3a'):
    """hanging lamp with a cone shade: warm pool + visible cone of light to the floor"""
    O = V(*p)
    nc(S, lambda: S.rs.cap(O, O - V(0, drop, 0), .012, M('#101014', .3)))
    q = O - V(0, drop, 0)
    S.rs.cvx(q - V(0, .32, 0), _cyl(.42, .32, 10, .08), M(shade, .5))
    S.rs.ell(q - V(0, .3, 0), V(.14, .08, .14), M('#fff2cc', .2, 1.5 * on))
    if on > .05:
        add_light(S, q - V(0, .6, 0), col, 1.6 * on, 3.4)
        if beam: add_beam(S, q - V(0, .32, 0), V(q[0], 0, q[2]), .35, 1.9, col, .45 * on * beam)
def pine(S, x, z, h=4.0, seed=1, col='#2a6a46', snow=0.0):
    rng = random.Random(seed); O = V(x, 0, z)
    box(S, O + V(0, h * .12, 0), V(.12, h * .12, .12) * (h / 4), '#5a3a22', .1)
    for i in range(3):
        y0 = h * (.18 + i * .25); r = h * (.32 - i * .08); hh = h * .38
        c = _shade(col, rng.uniform(.85, 1.15) * (1 + .08 * i))
        S.rs.cvx(O + V(0, y0, 0), cvx.hull([(math.cos(a) * r, 0, math.sin(a) * r) for a in np.linspace(0, 2 * PI, 8)[:-1] + rng.uniform(0, 1)] + [(0, hh, 0)]), M(c, .05))
        if snow:
            S.rs.cvx(O + V(0, y0 + hh * .55, 0), cvx.hull([(math.cos(a) * r * .45, 0, math.sin(a) * r * .45) for a in np.linspace(0, 2 * PI, 7)[:-1]] + [(0, hh * .46, 0)]), M('#f4f8ff', .1))
def peak(S, x, z, h=18.0, w=14.0, seed=1, rock='#6a7890', snow='#f6faff'):
    """faceted mountain with a snow cap (no_cast, far background)"""
    rng = random.Random(seed)
    pts = [(math.cos(a) * w * rng.uniform(.75, 1.1), 0, math.sin(a) * w * .6 * rng.uniform(.75, 1.1)) for a in np.linspace(0, 2 * PI, 10)[:-1]]
    top = (rng.uniform(-.15, .15) * w, h, 0)
    mid = [(px * rng.uniform(.4, .55) + top[0] * .5, h * rng.uniform(.42, .58), pz * rng.uniform(.4, .55)) for (px, _, pz) in pts[::2]]
    def f():
        S.rs.cvx(V(x, 0, z), cvx.hull(pts + mid + [top]), M(rock, .05))
        cap = [(px * .34 + top[0] * .66, h * .64 + rng.uniform(-.6, .6), pz * .34) for (px, _, pz) in pts] + [top]
        S.rs.cvx(V(x, .05, z), cvx.hull([(a * 1.03, b, c * 1.03) for a, b, c in cap] + [(top[0], h + .05, 0)]), M(snow, .15))
    nc(S, f)
def tuktuk(S, p, yaw=0.0, col='#2a8a5a', roof='#1a3a6a'):
    O = V(*p); R = Ry(yaw)
    def P(x, y, z): return O + R @ V(x, y, z)
    box(S, P(0, .55, -.2), (.6, .3, .75), col, .4, R=R)                 # cabin floor/body
    box(S, P(0, .5, .85), (.32, .28, .35), col, .4, R=R)                 # nose
    box(S, P(0, 1.85, -.1), (.68, .05, .95), roof, .3, R=R)              # roof
    for sx in (-1, 1): S.rs.cap(P(sx * .62, .85, -.9), P(sx * .62, 1.82, -.9), .03, M('#c8ccd4', .7))
    for sx in (-1, 1): S.rs.cap(P(sx * .3, .85, .55), P(sx * .55, 1.82, .5), .03, M('#c8ccd4', .7))
    box(S, P(0, 1.3, .55), (.3, .28, .02), '#a8d8f0', .9, R=R)          # windscreen
    box(S, P(0, .95, -.55), (.55, .2, .3), '#c8302a', .2, R=R)           # seat
    for (x, z) in ((-.6, -.6), (.6, -.6), (0, 1.0)):
        S.rs.cvx(P(x, .0, z) + R @ V(0, .25, 0), cvx.hull([(-.07, math.cos(a) * .25, math.sin(a) * .25) for a in np.linspace(0, 2 * PI, 9)[:-1]] + [(.07, math.cos(a) * .25, math.sin(a) * .25) for a in np.linspace(0, 2 * PI, 9)[:-1]]), M('#141418', .3), R)
    S.rs.ell(P(0, .65, 1.2), V(.09, .09, .04), M('#fff4c0', .2, .8))
def food_cart(S, p, yaw=0.0, t=0.0, umb=('#e83a2a', '#f6f0e4')):
    O = V(*p); R = Ry(yaw)
    def P(x, y, z): return O + R @ V(x, y, z)
    box(S, P(0, .8, 0), (.9, .4, .45), '#c8ccd4', .7, R=R)
    box(S, P(0, 1.25, 0), (.92, .05, .47), '#e8e4d8', .3, R=R)
    for i, x in enumerate((-.5, 0, .5)):
        S.rs.ell(P(x, 1.36, .05), V(.2, .07, .2), M(('#e8a040', '#d8582a', '#f0d060')[i], .4))
    for x in (-.8, .8): S.rs.cap(P(x, 0, .35), P(x, .4, .35), .05, M('#141418'))
    S.rs.cap(P(0, 1.3, 0), P(0, 2.6, 0), .03, M('#d8d8dc', .6))
    for k in range(8):
        a = k / 8 * 2 * PI
        box(S, P(0, 2.55, 0) + R @ Ry(a) @ V(0, -.12, .55), (.25, .02, .55), umb[k % 2], .15, R=R @ Ry(a) @ Rx(-.32))
    for j in range(3):
        ph = (t * .6 + j / 3) % 1
        S.rs.ell(P(-.2 + .2 * j, 1.5 + ph * .9, .05), V(.12, .1, .12) * (.6 + ph), M('#f4f0ea', .05, .2 * (1 - ph)))
def power_pole(S, x, z, h=7.5):
    S.rs.cap(V(x, 0, z), V(x, h, z), .1, M('#8a8a84', .2))
    for y in (h - .3, h - .8):
        box(S, (x, y, z), (.7, .05, .05), '#5a5a58', .2)
def _cables(S, x0, x1, z, h=7.0, n=5, seed=2):
    rng = random.Random(seed)
    def f():
        for i in range(n):
            y = h - .2 - i * .18; sag = rng.uniform(.4, 1.0)
            SX.cable(S, (x0, y, z + rng.uniform(-.3, .3)), (x1, y - rng.uniform(-.2, .2), z + rng.uniform(-.3, .3)), sag, '#101012', .018, 7)
    nc(S, f)
def rotary_phone(S, p, yaw=0.0, col='#c8302a'):
    O = V(*p); R = Ry(yaw)
    S.rs.cvx(O, cvx.hull([(sx * .16, 0, sz * .14) for sx in (-1, 1) for sz in (-1, 1)] + [(sx * .1, .12, sz * .08) for sx in (-1, 1) for sz in (-1, 1)]), M(col, .5), R)
    S.rs.ell(O + R @ V(0, .13, .05), V(.07, .015, .07), M('#f4f0ea', .4), R)
    box(S, O + R @ V(0, .17, -.02), V(.2, .035, .045), col, .5, R=R)
    for sx in (-1, 1): S.rs.ell(O + R @ V(sx * .18, .17, -.02), V(.05, .04, .06), M(col, .5), R)
def typewriter(S, p, yaw=0.0, col='#2a3a4a'):
    O = V(*p); R = Ry(yaw)
    box(S, O + R @ V(0, .09, 0), V(.32, .09, .24), col, .4, R=R)
    box(S, O + R @ V(0, .2, -.14), V(.36, .05, .06), '#1a1a1e', .5, R=R)
    box(S, O + R @ V(0, .32, -.17), V(.2, .14, .005), '#f4f0e4', .1, R=R @ Rx(-.25))
    for i in range(3):
        box(S, O + R @ V(0, .17, .02 + i * .07), V(.26, .012, .025), '#d8d4c8', .3, R=R @ Rx(.3))

# ====================================================================== textures
def _shopsign(txt, bg, fg):
    return lambda: _sign_img(txt, (640, 140), bg, fg, F_BLACK, 84, border=fg)
def _poster80():
    im = Image.new('RGB', (360, 500), '#1a2a5a'); d = ImageDraw.Draw(im)
    d.rectangle((0, 330, 360, 500), fill='#c8302a')
    d.ellipse((110, 90, 250, 230), fill='#e8c040')
    d.text((180, 400), 'GIVES YOU', font=SX.fnt(F_BLACK, 40), fill='#ffffff', anchor='mm')
    d.text((180, 450), 'ENERGY', font=SX.fnt(F_BLACK, 44), fill='#ffffff', anchor='mm')
    return im
def _chart80():
    im = Image.new('RGB', (420, 300), '#f4f0e4'); d = ImageDraw.Draw(im)
    for i, h in enumerate((40, 70, 60, 110, 150, 210)):
        d.rectangle((40 + i * 60, 260 - h, 80 + i * 60, 260), fill='#2a5aa8')
    d.line((30, 260, 400, 260), fill='#1a1a1a', width=4); d.line((30, 30, 30, 260), fill='#1a1a1a', width=4)
    return im

# ====================================================================== 1. THAI STREET (day)
SHOP_COLS = ('#7ac8b0', '#f0a888', '#f4e4b0', '#e8c060', '#a8c8e8', '#e89aa8')
def thai_street(S, t=0.0, cart=True, tuktuk_=True, shop_txt='PHARMACY'):
    rng = random.Random(4)
    signs = [(shop_txt, '#c81e1e', '#ffe14a'), ('NOODLES', '#1e5ac8', '#ffffff'), ('GOLD', '#e8c040', '#8a1a1a'),
             ('TONIC', '#1e8a4a', '#ffffff'), ('TEA', '#f4f0e4', '#c81e1e'), ('RADIO', '#2a2a40', '#7ae8ff'), ('SHOES', '#e86a2a', '#ffffff')]
    def shell():
        for i, x in enumerate(np.arange(-14.4, 14.5, 3.6)):
            col = SHOP_COLS[(i + 2) % len(SHOP_COLS)]; hh = 4.6 + (i % 3) * .7
            box(S, (x, hh, -5.2), (1.78, hh, .7), col, .05)                                    # shophouse block
            box(S, (x, hh * 2 + .12, -5.0), (1.85, .12, .8), _shade(col, .8), .1)              # roof ledge
            box(S, (x + 1.8, hh, -4.45), (.06, hh, .06), _shade(col, .75), .1)                 # pilaster
            # ground floor: open shop front (dark recess, warm interior light)
            box(S, (x, 1.45, -4.6), (1.5, 1.45, .12), '#2a2018', .1)
            box(S, (x, 1.2, -4.48), (1.42, 1.15, .02), '#5a3a22', .1, em=.15)
            for k in range(4):                                                                  # goods on shelves
                box(S, (x - 1.0 + k * .65, .9 + (k % 2) * .5, -4.42), (.22, .16, .05), rng.choice(('#e8c040', '#d8582a', '#4a9ad8', '#f4f0e4', '#5ab86a')), .2)
            box(S, (x, 2.95, -4.45), (1.6, .07, .2), _shade(col, .7), .2)                      # shutter box
            box(S, (x, 2.75, -4.4), (1.5, .2, .03), '#a8acb4', .5)                              # rolled shutter
            # sign band
            st, bg, fg = signs[i % len(signs)]
            tbox(S, (x, 3.45, -4.38), (1.55, .34, .05), '#ffffff', timg('ts_' + st, _shopsign(st, bg, fg)), em=.25)
            # upper floors: windows with shutters, AC units, little balconies with plants
            for fl in range(1, int(hh * 2 / 3.0)):
                y = 3.0 * fl + 1.6
                if y > hh * 2 - .6: break
                for wx in (-.75, .75):
                    box(S, (x + wx, y, -4.48), (.42, .62, .03), '#1e2a3a', .8)
                    box(S, (x + wx, y, -4.45), (.48, .68, .015), _shade(col, .78), .1)
                    if (i + fl) % 2: box(S, (x + wx + .5, y, -4.4), (.06, .62, .03), '#2a7a6a', .2)
                if (i + fl) % 3 == 0:
                    box(S, (x + .75, y - .8, -4.2), (.35, .22, .25), '#e8e8ea', .4)               # AC unit
                    box(S, (x + .75, y - .8, -3.96), (.25, .15, .01), '#4a4a50', .2)
                else:
                    box(S, (x, y - .78, -4.1), (1.2, .05, .35), _shade(col, .7), .2)              # balcony
                    for k in range(3): box(S, (x - .7 + k * .7, y - .55, -4.1), (.16, .22, .16), '#3a9a4a', .05, R=Ry(k))
        # far skyline in the haze
        for k in range(9):
            SX.building(S, (-36 + k * 9, 9 + (k % 3) * 4, -45), (3.5, 9 + (k % 3) * 4, 3), '#c8d0dc', seed=k, em=0.0, p=0, glass='#7a90b0', shade=.4)
    nc(S, shell)
    # awnings in front of the shops (cast shadows on the sidewalk: nice day contrast)
    for i, x in enumerate(np.arange(-14.4, 14.5, 3.6)):
        if i % 2 == 0:
            SX._awning(S, x - 1.6, x + 1.6, 3.05, -4.35, 1.3, (('#e8322f', '#f6f0e4'), ('#2a7ad8', '#f6f0e4'), ('#2a9a5a', '#f6f0e4'))[i % 3])
    # poles + cables
    for x in (-10.5, -4.6, 6.4): power_pole(S, x, 1.3)
    _cables(S, -16, 16, 1.3, 7.1, 6, 2)
    _cables(S, -16, 16, -3.9, 6.2, 3, 5)
    # palms / plants / props
    for x, h in ((-6.8, 6.5), (7.6, 7.0)): SX.palm(S, x, .6, h, int(x * 3), t)
    for x in (-4.4, 3.6, 5.2): SX.plant(S, (x, 0, -3.6), 1.2, seed=int(x * 10))
    for x in (-2.4, 2.6): crate(S, (x, 0, -3.7), 3, .2, seed=int(x))
    if cart: food_cart(S, (-4.2, 0, -2.2), .3, t)
    if tuktuk_: tuktuk(S, (4.6, 0, 3.2), -PI / 2 + .35)
    # festive flag strings across the street
    def flags():
        for z0, y0 in ((-1.0, 6.4), (2.6, 6.0)):
            for k in range(26):
                x = -13 + k * 1.0; y = y0 - .9 * math.sin(PI * (k / 25))
                box(S, (x, y, z0), (.18, .22, .01), ('#e8322f', '#ffd23f', '#2a7ad8', '#2a9a5a', '#ff7ab0')[k % 5], .2, R=Rz(.785))
            SX.cable(S, (-13, y0, z0), (13, y0, z0), .9, '#2a2a2a', .01, 9)
    nc(S, flags)
    SX.street_lamp2(S, -11.5, 1.2, 5.5, 0.0)
def thai_ground(t=0.0):
    tA = r3.hexc('#c8beb0'); tB = r3.hexc('#bcb2a4'); seam = r3.hexc('#8a8278'); asp = r3.hexc('#5a5c64')
    curb = r3.hexc('#e8e4dc'); lane = r3.hexc('#f0d060')
    def f(x, z):
        ix = np.floor(x / .9); iz = np.floor(z / .9)
        tc = np.where(((ix + iz) % 2 == 0)[:, None], tA[None], tB[None]) * (.9 + .16 * _hash(ix, iz, 3.0))[:, None]
        tc = np.where((((x - ix * .9) < .04) | ((z - iz * .9) < .04))[:, None], seam[None], tc)
        rc = asp[None] * (.86 + .18 * _hash(np.floor(x * 2), np.floor(z * 2), 1.0))[:, None]
        ln = (np.abs(z - 6.5) < .09) & (((x + 50) % 3.0) < 1.6)
        rc = np.where(ln[:, None], lane[None], rc)
        col = np.where((z < 1.65)[:, None], tc, rc)
        col = np.where(((z >= 1.65) & (z < 1.9))[:, None], curb[None], col)
        # puddle-dark stains + shop spill
        st = _hash(np.floor(x / 2.3), np.floor(z / 1.7), 9.0) < .12
        col = np.where((st & (z > 2))[:, None], col * .8, col)
        return col.astype(np.float32)
    return f

# ====================================================================== 2. TONIC LAB (warm interior)
def tonic_lab(S, t=0.0, bottles=1.0, kettle_=1.0, fans=True):
    def shell():
        S.rs.box(V(0, 4.5, -4.4), V(8, 4.5, .2), mat('#b8a888', .05, 0, tx_stripes, dict(cols=['#b8a888', '#ab9a7c'], w=.35)))
        box(S, (0, .6, -4.15), (8, .6, .05), '#4a6a5a', .15)                              # green wainscot
        for x in (-8, 8): box(S, (x, 4.5, 0), (.2, 4.5, 5), '#c8b890', .05)
        box(S, (0, 9.0, 0), (8, .2, 5), '#3a3026', .05)
        for x in (-5.5, -1.8, 1.8, 5.5): box(S, (x, 8.6, 0), (.15, .25, 5), '#5a4030', .1)  # beams
        # shelves with bottles along the back wall
        for sx in (-4.6, 4.6):
            for k in range(4):
                y = 1.6 + k * .85
                box(S, (sx, y, -4.0), (2.4, .04, .3), '#6a4428', .2)
                if bottles:
                    for j in range(13):
                        amber_bottle(S, (sx - 2.2 + j * .37, y + .04, -3.95), .95, ('#e8c040', '#f4f0e4', '#e86a2a')[(j + k) % 3])
        # window on the left wall (sun shaft comes through it)
        box(S, (-7.85, 4.4, -1.0), (.05, 1.6, 1.5), '#fff4d8', .1, em=1.2)
        for d in (-.75, .75): box(S, (-7.8, 4.4, -1.0 + d), (.06, 1.6, .05), '#3a2a1e', .3)
        box(S, (-7.8, 4.4, -1.0), (.06, .05, 1.5), '#3a2a1e', .3)
        framed_cal = timg('cal80', SX._calendar_img)
        SX.framed(S, (0, 5.4, -4.15), framed_cal, .5, .6, frame='#3a2a1e', em=.1)
        SX.wall_clock2(S, (2.6, 6.4, -4.17), 0, 4, 20)
    nc(S, shell)
    # workbench with glassware
    box(S, (0, 1.2, -2.4), (3.2, .06, .55), '#7a5432', .25)
    for x in (-3.0, 3.0):
        for z in (-2.85, -1.95): box(S, (x, .6, z), (.06, .6, .06), '#3a2a1e', .3)
    box(S, (0, .35, -2.4), (3.1, .04, .5), '#5a3e24', .2)
    for j in range(7): amber_bottle(S, (-2.6 + j * .32, 1.26, -2.55), 1.0, ('#e8c040', '#f4f0e4')[j % 2])
    for j, x in enumerate((-.4, .3, 1.0)):
        S.rs.cvx(V(x, 1.26, -2.2), _cyl(.12, .35, 8, .05), M('#c8e8f0', .9, .1))
        S.rs.cvx(V(x, 1.28, -2.2), _cyl(.1, .14, 8, .08), M(('#e8a030', '#d84a2a', '#f0d060')[j], .5, .35))
    SX.papers(S, (2.2, 1.26, -2.3), 3)
    if kettle_: kettle(S, (4.6, 0, -2.6), t, 1.1)
    for x, n in ((-5.6, 6), (-4.8, 3), (5.8, 6)): crate(S, (x, 0, -1.2), n, .3 * x)
    crate(S, (-5.6, .4, -1.2), 6, .1)
    if fans:
        nc(S, lambda: [fan(S, (x, 8.8, .5), t + x) for x in (-2.5, 2.5)])
    pendant(S, (-1.6, 8.8, -1.5), 1.0, 1.0, drop=4.0)
    pendant(S, (1.8, 8.8, -1.5), 1.0, 1.0, drop=4.0)
    add_beam(S, (-7.8, 4.6, -1.0), (-1.0, 0.0, 1.0), 1.4, 2.2, '#ffe2a8', .28)            # sun shaft from the window
    add_light(S, (-6.0, 3.0, -.5), '#ffe8c0', 1.4, 4.5)
def lab_floor():
    a = r3.hexc('#8a6a4a'); b = r3.hexc('#7a5c40'); seam = r3.hexc('#4a3424')
    def f(x, z):
        iz = np.floor(z / .45); off = _hash(iz, 1.0, 2.0) * 3
        ix = np.floor((x + off) / 2.2)
        col = np.where((((ix + iz) % 2) == 0)[:, None], a[None], b[None]) * (.88 + .2 * _hash(ix, iz, 5.0))[:, None]
        col = np.where(((z - iz * .45) < .03)[:, None], seam[None], col)
        g = np.exp(-((x + 1.0) ** 2 / 5 + (z - 1.0) ** 2 / 3)) * .35                    # sun patch from the window
        return (col * (1 + g[:, None] * r3.hexc('#ffd8a0')[None])).astype(np.float32)
    return f

# ====================================================================== 3. ALPINE MEADOW (day)
def alpine(S, t=0.0, chalet=True, snow_trees=False):
    peak(S, -30, -95, 34, 26, 1); peak(S, 8, -110, 42, 30, 2); peak(S, 46, -95, 30, 24, 3)
    peak(S, -60, -120, 40, 30, 4, '#7a88a0'); peak(S, 30, -70, 18, 18, 5, '#6a7a6a', '#eef4ff')
    def forest():
        rng = random.Random(3)
        for k in range(46):
            x = rng.uniform(-40, 40); z = rng.uniform(-55, -14)
            if abs(x) < 6 and z > -20: continue
            pine(S, x, z, rng.uniform(4, 8), k, ('#24583c', '#2a6a46', '#1e4a34')[k % 3], snow_trees)
    nc(S, forest)
    for x, z, h in ((-6.5, -3, 5.5), (-8.5, -6, 6.5), (7.5, -2.5, 5.0), (9.5, -5, 6.0)): pine(S, x, z, h, int(x * 7), '#2a6a46', snow_trees)
    if chalet:
        O = V(5.5, 0, -9.5)
        def ch():
            box(S, O + V(0, 1.6, 0), V(3.0, 1.6, 2.4), '#e8e0d0', .05)
            box(S, O + V(0, 3.9, 0), V(3.0, .7, 2.4), '#8a5430', .05)
            for sx in (-1, 1):
                box(S, O + V(sx * 1.7, 5.0, 0), V(1.9, .12, 2.8), '#5a3a22', .1, R=Rz(-sx * .62))
            box(S, O + V(0, 3.2, 2.5), V(2.8, .08, .35), '#6a4428', .2)                       # balcony
            for k in range(9): box(S, O + V(-2.6 + k * .65, 3.55, 2.8), V(.05, .3, .04), '#6a4428', .1)
            for k in range(6): box(S, O + V(-2.5 + k, 3.62, 2.75), V(.18, .12, .1), ('#e8322f', '#ff8ac0')[k % 2], .2)
            for sx in (-1.6, 1.6): box(S, O + V(sx, 1.7, 2.42), V(.45, .55, .03), '#2a3a4a', .8)
            box(S, O + V(0, 1.1, 2.42), V(.5, 1.1, .03), '#5a3a22', .2)
        nc(S, ch)
    SX.fence_wood(S, -9, 9, -5.2, 1.0, 1.2)
    rng = random.Random(8)
    for k in range(40):
        x = rng.uniform(-8, 8); z = rng.uniform(-4.5, 4)
        if abs(x) < 3.2 and -1.5 < z < 3.5: continue
        box(S, (x, .08, z), (.05, .05, .05), rng.choice(('#ffffff', '#ffd23f', '#ff7ab0', '#a87aff')), .2, R=Ry(k))
    for p in ((-4.2, 0, -1.5), (4.6, 0, 1.2)): SX.rock(S, p, 1.0, int(p[0]), '#9a9a92')
def alpine_ground():
    g1 = r3.hexc('#5aa84a'); g2 = r3.hexc('#4c9a40'); path = r3.hexc('#c8b48a')
    def f(x, z):
        n = _hash(np.floor(x / 1.3), np.floor(z / 1.3), 4.0)
        col = np.where((n < .5)[:, None], g1[None], g2[None]) * (.9 + .2 * _hash(np.floor(x * 2), np.floor(z * 2), 2.0))[:, None]
        pw = np.abs(x - .3 * np.sin(z * .25)) < 1.1 + .1 * np.sin(z)
        col = np.where((pw & (z > -12))[:, None], path[None] * (.9 + .15 * n)[:, None], col)
        far = np.clip((-z - 15) / 40, 0, 1)
        col = col * (1 - far[:, None] * .25) + r3.hexc('#7aa868')[None] * (far[:, None] * .25)
        return col.astype(np.float32)
    return f

# ====================================================================== 4. 1980s OFFICE (warm interior, Alps window)
def office80(S, t=0.0, view='alps', lamp=1.0, cans=True):
    def shell():
        wm = mat('#6a4428', .1, 0, tx_stripes, dict(cols=['#6a4428', '#5e3c22'], w=.28))
        for c, h in (((0, .8, -4.2), (8, .8, .15)), ((0, 7.8, -4.2), (8, 1.2, .15)), ((-5.8, 4.5, -4.2), (2.2, 4.5, .15)), ((5.8, 4.5, -4.2), (2.2, 4.5, .15))):
            S.rs.box(V(*c), V(*h), wm)
        for x in (-8, 8): S.rs.box(V(x, 4.5, 0), V(.15, 4.5, 5), mat('#6a4428', .1, 0, tx_stripes, dict(cols=['#6a4428', '#5e3c22'], w=.28, axis=2)))
        box(S, (0, 9.0, 0), (8, .15, 5), '#d8d0c0', .05)
        box(S, (0, .25, -4.0), (8, .25, .05), '#3a2416', .2)
        # window frame (opening x[-3.6,3.6] y[1.6,6.6]) in front of the wall
        mc = '#e8e4d8'
        box(S, (0, 1.55, -4.0), (3.8, .1, .25), mc, .3); box(S, (0, 6.65, -4.0), (3.8, .1, .15), mc, .3)
        for x in (-3.7, 0, 3.7): box(S, (x, 4.1, -4.0), (.08, 2.55, .12), mc, .3)
        box(S, (0, 4.6, -4.0), (3.7, .05, .1), mc, .3)
        # poster boards + sales chart
        tbox(S, (-5.7, 4.6, -3.98), (1.05, 1.45, .03), '#ffffff', timg('poster80', _poster80), em=.12)
        tbox(S, (5.6, 4.4, -3.98), (1.3, .95, .03), '#ffffff', timg('chart80', _chart80), em=.12)
        SX.wall_clock2(S, (5.6, 6.6, -4.0), 0, 10, 10)
    nc(S, shell)
    # the view: sky + mountains + town (big emissive backdrop, cut out by the window)
    if view == 'alps':
        def vw():
            tbox(S, (0, 6.5, -30), (26, 16, .1), '#ffffff', timg('alps_view', _alps_view), em=.62)
        nc(S, vw)
        add_beam(S, (-2.0, 6.2, -4.0), (1.0, 0.0, .5), 1.6, 2.6, '#fff0d0', .22)
    else:
        SX.city_outside(S, t, -18.0, .8)
    # desk + stuff
    box(S, (0, 1.2, -1.9), (2.2, .07, .8), '#4a2e1c', .35)
    for sx in (-1, 1): box(S, (sx * 1.6, .6, -1.9), (.55, .6, .72), '#3a2416', .2)
    rotary_phone(S, (-1.3, 1.27, -1.7), .3)
    typewriter(S, (.2, 1.27, -2.0), -.1)
    SX.papers(S, (1.3, 1.27, -1.8), 4)
    SX.mug(S, (1.8, 1.27, -2.2), '#f2f2f2')
    for j in (range(3) if cans else ()):
        can_ = (1.0 + j * .18, 1.27, -2.35)
        S.rs.cvx(V(*can_), _cyl(.06, .2, 8), M(('#2a5ad8', '#c8ccd4', '#2a5ad8')[j], .7))
    SX.desk_lamp(S, (-1.9, 1.27, -2.3), .6, lamp)
    SX.office_chair(S, (0, 0, -.6), PI, seat='#6a2a2a')
    # filing cabinet, plant, coat stand
    box(S, (-6.4, 1.3, -3.4), (.55, 1.3, .55), '#8a8e96', .5)
    for k in range(4): box(S, (-6.4, .4 + k * .62, -2.84), (.45, .26, .02), '#9a9ea6', .5)
    SX.plant(S, (6.4, 0, -3.2), 1.7, seed=5)
    S.rs.cap(V(-5.0, 0, -3.6), V(-5.0, 3.6, -3.6), .05, M('#3a2416', .3))
    S.rs.ell(V(-5.0, 3.2, -3.5), V(.35, .6, .2), M('#2a3a5a', .1))
    SX.ceiling_lamp(S, (0, 8.9, .5), lamp, 1.2)
def _alps_view():
    W_, H_ = 1600, 1000
    im = Image.new('RGB', (W_, H_), '#7ab8f0'); d = ImageDraw.Draw(im)
    for y in range(H_):
        k = y / H_
        c = tuple(int(a + (b - a) * k) for a, b in zip((58, 132, 232), (220, 238, 255)))
        d.line((0, y, W_, y), fill=c)
    rng = random.Random(5)
    for (cx, h, w, col) in ((300, 520, 420, '#7a88a8'), (820, 640, 480, '#6a7898'), (1300, 520, 420, '#7a88a8'), (1050, 380, 360, '#5a7a6a')):
        base = 820
        d.polygon([(cx - w, base), (cx - w * .3, base - h * .6), (cx, base - h), (cx + w * .35, base - h * .55), (cx + w, base)], fill=col)
        d.polygon([(cx - w * .22, base - h * .72), (cx, base - h), (cx + w * .2, base - h * .74), (cx + w * .05, base - h * .66), (cx - w * .08, base - h * .7)], fill='#f6faff')
    d.rectangle((0, 800, W_, H_), fill='#4c8a3c')
    for k in range(60):
        x = rng.uniform(0, W_); y = rng.uniform(790, 900); s = rng.uniform(20, 45)
        d.polygon([(x - s * .5, y + s), (x, y - s), (x + s * .5, y + s)], fill=rng.choice(('#24583c', '#1e4a34', '#2a6a46')))
    for k in range(14):
        x = rng.uniform(100, 1500); y = rng.uniform(880, 960)
        d.rectangle((x, y, x + 46, y + 32), fill='#f0e8d8'); d.polygon([(x - 6, y), (x + 23, y - 22), (x + 52, y)], fill='#8a3a2a')
    return im
def office80_floor():
    a = r3.hexc('#7a2a2a'); b = r3.hexc('#6a2424'); out_ = r3.hexc('#3a6a3a')
    def f(x, z):
        k = (np.floor(x / .6) + np.floor(z / .6)) % 2 == 0
        col = np.where(k[:, None], a[None], b[None]) * (.92 + .12 * _hash(np.floor(x * 4), np.floor(z * 4), 1.0))[:, None]
        rug = (np.abs(x) < 2.8) & (z > -1.6) & (z < 2.4)
        col = np.where(rug[:, None], r3.hexc('#2a4a6a')[None] * (.95 + .1 * ((np.floor(x / .3) + np.floor(z / .3)) % 2))[:, None], col)
        return np.where((z < -4.1)[:, None], out_[None], col).astype(np.float32)
    return f

CAMS3 = {
    'thai_street': dict(main=((0, 2.6, 9.0), (0, 2.6, -3), 44), low=((-1.5, 1.0, 7.0), (0, 3.4, -3), 48),
                        wide=((2.0, 4.2, 15.0), (0, 3.6, -4), 50), shop=((-3.0, 2.4, 4.5), (-1.0, 2.2, -4.4), 46)),
    'tonic_lab': dict(main=((0, 2.8, 8.0), (0, 2.4, -2), 42), bench=((1.8, 2.6, 2.4), (0, 1.5, -2.4), 46),
                      wide=((3.0, 4.6, 11.5), (0, 3.0, -3), 50)),
    'alpine': dict(main=((0, 2.4, 9.0), (0, 3.0, -6), 44), low=((-1.0, .9, 7.0), (0, 4.0, -8), 50),
                   wide=((1.0, 4.0, 15.0), (0, 5.0, -12), 52)),
    'office80': dict(main=((0, 2.8, 7.5), (0, 2.5, -2.5), 42), desk=((-1.8, 2.5, 1.8), (0, 1.4, -2.0), 46),
                     wide=((2.6, 4.2, 11.0), (0, 3.2, -3), 50)),
}
GROUNDS = {'thai_street': thai_ground, 'tonic_lab': lab_floor, 'alpine': alpine_ground, 'office80': office80_floor}
SETS = {'thai_street': (thai_street, TROPIC), 'tonic_lab': (tonic_lab, WARM_INT), 'alpine': (alpine, ALPINE), 'office80': (office80, WARM_INT)}

def demo(name, cam='main', t=0.0, people=True):
    """quick preview: python3 -c "import sets_v3 as V3, cv2; cv2.imwrite('/tmp/x.png', V3.demo('thai_street')[..., ::-1])" """
    fn, env = SETS[name]
    S = scene_v3(CAMS3[name][cam], env, lt=t)
    CL.CUR_T[0] = t
    fn(S, t)
    if people:
        person(S, 'steve', (-.9, 0, .6), .25, REST, expr='happy')
        person(S, 'jawed', (.9, 0, .4), -.3, THUMBS, expr='excited')
    return out(S, GROUNDS[name]() if name != 'thai_street' else thai_ground(t))
