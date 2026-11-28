"""Ep5 'GTA 6 broke my town' props: living room, couch, TV (glowing game screen), controller, headset, bus,
fire helmet, chef hat, candy bakery, power station + lever, lake + fishing rods, sepia/dark grades, cut helper."""
import sys, math, random
sys.path.insert(0, '/home/claude/ep8')
from ep5lib import *
from ep5lib import _m
from PIL import Image, ImageDraw, ImageFont
FB = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'

SITC = dict(legL=1.45, legR=1.45, kneeL=1.45, kneeR=1.45, armL=(1.25, .25, .5), armR=(1.25, .25, .5), bob=-.36)
def game_sit(t, ph=0., head=0.):
    """sitting, both hands forward on a controller, thumbs mashing"""
    s = math.sin(t * 17 + ph)
    return dict(SITC, armL=(1.05 + .05 * s, .35, 1.15), armR=(1.05 - .05 * s, .35, 1.15), head=(.08 * math.sin(t * 1.3 + ph), .12 + head, 0), lean=.15)

def cut(t, *marks):
    """index of the current sub-shot given cut times (relative)"""
    return sum(1 for m in marks if t >= m)

# ---------------------------------------------------------------- grades
def grade(img, tint, a):
    tint = np.array(tint, np.float32)
    return (img.astype(np.float32) * (1 - a) + tint * a).clip(0, 255).astype(np.uint8)
def sepia(img, a=.55):
    f = img.astype(np.float32); g = f @ np.array([.299, .587, .114], np.float32)
    s = np.stack([g * 1.07 + 20, g * .95 + 8, g * .75 - 10], -1)
    out = f * (1 - a) + s * a
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    v = 1 - .45 * (((xx - w / 2) / (w / 1.3)) ** 2 + ((yy - h / 2) / (h / 1.3)) ** 2)
    return (out * v[..., None]).clip(0, 255).astype(np.uint8)
def tvglow(img, k=.18):
    return grade(img, (90, 150, 255), k)

# ---------------------------------------------------------------- TV screen image (generic neon beach city, no logos)
_TVI = {}
def tv_img(mode='game', t=0.0, hearts=False):
    fr = int(t * 8) % 8
    key = (mode, fr if mode == 'game' else 0, hearts)
    if key in _TVI: return _TVI[key]
    W, H = 960, 540
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    if mode == 'off':
        d.rectangle((0, 0, W, H), fill=(12, 12, 18))
        d.line((60, 60, 220, 40), fill=(55, 55, 75), width=8)
    else:
        HY = int(H * .42)                                    # horizon
        for y in range(HY):
            k = y / HY
            d.line((0, y, W, y), fill=(int(70 + 150 * k), int(170 + 50 * k), int(240 - 40 * k)))
        d.ellipse((W * .62, HY * .25, W * .62 + 70, HY * .25 + 70), fill=(255, 245, 200))
        d.rectangle((0, HY, W, H), fill=(225, 210, 175))
        # pastel deco buildings on both sides of the avenue
        cols = [(255, 170, 200), (150, 230, 220), (255, 225, 150), (200, 180, 255), (255, 200, 160)]
        for side in (-1, 1):
            for i in range(6):
                f = 1 / (1 + i * .55)
                bw, bh = 260 * f, 300 * f
                x0 = W / 2 + side * (W * .5 * f + 10) - (bw if side < 0 else 0)
                d.rectangle((x0, HY - bh + 40 * f, x0 + bw, HY + 60 * f), fill=cols[(i + (side > 0)) % 5])
                for wy in range(int(HY - bh + 60 * f), int(HY + 40 * f), max(6, int(34 * f))):
                    for wx in range(int(x0 + 12 * f), int(x0 + bw - 14 * f), max(6, int(38 * f))):
                        d.rectangle((wx, wy, wx + 18 * f, wy + 14 * f), fill=(70, 120, 160))
        # road with perspective
        d.polygon([(W * .5 - 20, HY), (W * .5 + 20, HY), (W * 1.05, H), (-W * .05, H)], fill=(70, 72, 84))
        d.polygon([(W * .5 - 20, HY), (W * .5 - 30, HY), (-W * .2, H), (-W * .05, H)], fill=(225, 210, 175))
        d.polygon([(W * .5 + 20, HY), (W * .5 + 30, HY), (W * 1.2, H), (W * 1.05, H)], fill=(225, 210, 175))
        for k in range(8):                                   # moving lane dashes
            z = ((k + fr / 8) / 8)
            y0 = HY + (H - HY) * z ** 2; y1 = HY + (H - HY) * min(1, (z + .05)) ** 2
            w0 = 2 + 10 * z ** 2
            d.polygon([(W / 2 - w0, y0), (W / 2 + w0, y0), (W / 2 + w0 * 1.3, y1), (W / 2 - w0 * 1.3, y1)], fill=(255, 220, 80))
        # palm trees receding
        for side in (-1, 1):
            for i in range(5):
                z = 1 - i / 5
                px = W / 2 + side * (W * .58 * z ** 1.2 + 30); by = HY + (H - HY) * z ** 2; hh = 330 * z + 30
                d.line((px, by, px - side * 14 * z, by - hh), fill=(120, 80, 50), width=max(2, int(14 * z)))
                cx, cy = px - side * 14 * z, by - hh
                for a in range(7):
                    ang = -math.pi + a * math.pi / 6
                    d.line((cx, cy, cx + 90 * z * math.cos(ang), cy + 40 * z * math.sin(ang) + 30 * z), fill=(40, 150, 70), width=max(2, int(12 * z)))
        # a car ahead + player car
        d.rounded_rectangle((W * .56, HY + 40, W * .56 + 70, HY + 72), 10, fill=(40, 90, 200))
        bob = 3 * math.sin(fr * .8)
        cx, cy = W / 2, H * .80 + bob                       # player sports car from behind
        d.rounded_rectangle((cx - 150, cy - 70, cx + 150, cy + 40), 26, fill=(230, 40, 60))
        d.rounded_rectangle((cx - 100, cy - 120, cx + 100, cy - 60), 22, fill=(200, 30, 50))
        d.rounded_rectangle((cx - 85, cy - 112, cx + 85, cy - 70), 14, fill=(40, 50, 70))
        for sx in (-1, 1):
            d.rounded_rectangle((cx + sx * 150 - (30 if sx > 0 else 0), cy + 10, cx + sx * 150 + (0 if sx > 0 else 30), cy + 70), 10, fill=(20, 20, 24))
            d.rectangle((cx + sx * 110 - 25, cy - 40, cx + sx * 110 + 25, cy - 20), fill=(255, 60, 60))
        d.rectangle((cx - 50, cy - 5, cx + 50, cy + 20), fill=(240, 240, 240))
        # HUD: minimap, bars, money, wanted stars
        mx, my, mr = 95, H - 105, 75
        d.ellipse((mx - mr - 5, my - mr - 5, mx + mr + 5, my + mr + 5), fill=(20, 20, 20))
        d.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=(110, 150, 110))
        for k in range(-2, 3): d.line((mx + k * 28, my - mr + 8, mx + k * 28, my + mr - 8), fill=(220, 220, 220), width=5)
        d.line((mx - mr + 8, my + 10, mx + mr - 8, my + 10), fill=(220, 220, 220), width=5)
        d.polygon([(mx, my - 14), (mx - 10, my + 10), (mx + 10, my + 10)], fill=(255, 255, 255))
        d.rectangle((mx - 75, my + mr + 10, mx + 10, my + mr + 20), fill=(60, 200, 90))
        d.rectangle((mx + 14, my + mr + 10, mx + 75, my + mr + 20), fill=(60, 140, 230))
        f = ImageFont.truetype(FB, 40)
        d.text((W - 30, 92), '$1,250,000', font=f, fill=(90, 220, 110), anchor='ra', stroke_width=4, stroke_fill=(10, 30, 10))
        for i in range(5):
            d.polygon(star_poly(W - 230 + i * 46, 50, 19), fill=(255, 255, 255) if i < 2 else (70, 70, 80), outline=(10, 10, 10))
        if hearts:
            for (hx, hy, r) in ((W * .3, H * .35, 70), (W * .7, H * .3, 55), (W * .5, H * .2, 90)):
                pts = [(hx + r * 16 * math.sin(a) ** 3 / 16, hy - r * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in np.linspace(0, 6.283, 50)]
                d.polygon(pts, fill=(255, 70, 140))
    arr = np.asarray(im.convert('RGBA'), np.float32) / 255.
    _TVI[key] = arr
    return arr

def living_room(S, t, tv='game', wall='#ffd9a8', x0=0.0):
    """couch at z=0 facing +z?  No: couch faces -z toward the TV on the back wall; camera usually in front of TV side."""
    pass

def room_box(S, wall='#ffd9a8', w=9.0, d=8.0, h=7.0):
    S.box(V(0, h / 2, -d), V(w, h / 2, .3), None, wall, r=.1)
    S.box(V(-w, h / 2, 0), V(.3, h / 2, d), None, mixhex(wall, '#ffffff', .15) if False else '#ffcf96', r=.1)
    S.box(V(w, h / 2, 0), V(.3, h / 2, d), None, '#ffcf96', r=.1)
    # window with daylight on left wall
    S.box(V(-w + .35, 4.2, -2.5), V(.05, 1.3, 1.6), None, '#bfe6ff', r=.05, emissive=.4)
    # rug
    S.rs.ell(V(0, .02, 1.5), V(3.2, .02, 2.2), _m('#c8423a', .2))

def couch(S, x, z, yaw=0.0, w=2.8, col='#7fd6b4'):
    R = Ry(yaw); m = _m(col, .25); P = V(x, 0, z)
    S.rs.box(P + R @ V(0, .36, -.1), V(w, .26, .75), m, R)                    # seat base
    S.rs.box(P + R @ V(0, 1.2, -.8), V(w, .75, .22), m, R)                 # back
    for sx in (-1, 1): S.rs.box(P + R @ V(sx * (w + .15), .7, 0), V(.25, .45, .9), m, R)
    for k in range(int(w)):                                                 # cushions
        S.rs.ell(P + R @ V(-w + 1 + k * 2, .66, -.05), V(.92, .1, .68), _m(col, .3), R)

def tv(S, x, z, yaw=0.0, mode='game', t=0.0, s=1.0, hearts=False):
    R = Ry(yaw); P = V(x, 0, z)
    S.rs.box(P + R @ V(0, .55, 0), V(1.8 * s, .55, .45), _m('#4a3626', .4), R)        # stand
    S.rs.box(P + R @ V(0, 2.25 * s + .3, 0), V(1.75 * s, 1.0 * s, .08), _m('#16161c', .7), R)
    S.box(P + R @ V(0, 2.25 * s + .3, .1), V(1.62 * s, .9 * s, .02), R, '#ffffff', tex=world.img_tex, tp={'img': tv_img(mode, t, hearts)}, emissive=.95 if mode != 'off' else 0.)

def controller(S, p, yaw=0.0, s=1.0, tilt=.5):
    """proper gamepad: body, angled grips, two sticks, d-pad, 4 colored face buttons, shoulder triggers.
    s=1 -> ~1.0 wide (cartoon scale so the grips reach the hands)"""
    R = Ry(yaw) @ Rx(-tilt); p = np.asarray(p, f32)
    body = _m('#d9dde3', .5); dark = _m('#2a2d36', .5); grey = _m('#8a8f9c', .7)
    S.rs.ell(p, V(.36, .1, .2) * s, body, R)                                   # center body
    for sx in (-1, 1):
        S.rs.ell(p + R @ V(sx * .3, -.05, .1) * s, V(.17, .12, .26) * s, body, R @ Rz(sx * .35) @ Rx(.5))   # grips
        S.rs.ell(p + R @ V(sx * .27, .02, -.17) * s, V(.12, .06, .06) * s, dark, R)                     # triggers
    S.rs.cap(p + R @ V(-.13, .08, .06) * s, p + R @ V(-.13, .11, .06) * s, .04 * s, dark)            # sticks
    S.rs.cap(p + R @ V(.08, .08, .1) * s, p + R @ V(.08, .11, .1) * s, .04 * s, dark)
    S.rs.box(p + R @ V(-.22, .09, -.03) * s, V(.06, .012, .018) * s, dark, R)                        # d-pad
    S.rs.box(p + R @ V(-.22, .09, -.03) * s, V(.018, .012, .06) * s, dark, R)
    for (bx, bz, c) in ((.22, -.08, '#4ab0ff'), (.28, -.03, '#ff4a6b'), (.16, -.03, '#ffd23f'), (.22, .02, '#5ad86b')):
        S.rs.ell(p + R @ V(bx, .095, bz) * s, V(.04, .02, .04) * s, _m(c, .5, .6), R)
    S.rs.ell(p + R @ V(0, .09, -.08) * s, V(.04, .01, .02) * s, _m('#6ad0ff', .3, .9), R)      # light bar

def hand_ctrl(S, pos, yaw=0.0, scl=1.0):
    """controller held in front of the chest of a seated character at pos"""
    R = Ry(yaw)
    cp = np.asarray(pos, f32) + R @ V(0, .9 * scl, 1.05 * scl)
    controller(S, cp, yaw, 1.0 * scl, .85)


def headset(S, pos, yaw=0.0, top=2.95):
    R = Ry(yaw); P = np.asarray(pos, f32)
    for sx in (-1, 1):
        S.rs.ell(P + R @ V(sx * .66, top - .55, 0), V(.13, .24, .22), _m('#e02a5a', .6), R)
        S.rs.cap(P + R @ V(sx * .66, top - .4, 0), P + R @ V(sx * .3, top + .02, 0), .05, _m('#1c1c22', .6))
    S.rs.cap(P + R @ V(-.3, top + .02, 0), P + R @ V(.3, top + .02, 0), .05, _m('#1c1c22', .6))
    S.rs.cap(P + R @ V(-.66, top - .65, .1), P + R @ V(-.3, top - .95, .5), .03, _m('#1c1c22', .6))
    S.rs.ell(P + R @ V(-.3, top - .95, .5), V(.06, .06, .06), _m('#1c1c22', .6))

def fire_helmet(S, pos, yaw=0.0, top=3.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.ell(P + R @ V(0, top - .12, 0), V(.66, .38, .66), _m('#e02a2a', .7))
    S.rs.ell(P + R @ V(0, top - .38, -.1), V(.8, .06, .88), _m('#e02a2a', .7), R)
    S.rs.box(P + R @ V(0, top - .05, .55), V(.2, .22, .04), _m('#ffd23f', .9, .2), R)

def chef_hat(S, pos, yaw=0.0, top=2.3):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.cap(P + R @ V(0, top - .15, 0), P + R @ V(0, top + .15, 0), .38, _m('#ffffff', .2))
    for a in range(5):
        S.rs.ell(P + R @ V(math.cos(a * 1.26) * .25, top + .38, math.sin(a * 1.26) * .25), V(.25, .22, .25), _m('#ffffff', .2))

def sash_mayor(S, pos, yaw=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.box(P + R @ V(0, 1.38 * 1.25, .48), V(.62, .08, .04), _m('#d93a32', .4, .1), R @ Rz(.75))

def bus(S, x, z, yaw=0.0, t=0.0, driver='timmy', kids=3, dexpr='laugh', dex=None):
    """school bus with real window openings so the driver/kids are visible"""
    R = Ry(yaw); P = V(x, 0, z)
    def L(a, b, c): return P + R @ V(a, b, c)
    y = _m('#ffc21a', .7); blk = _m('#1c1c20', .4); glass = _m('#bfe6ff', .95, .05)
    Wd, Lz = 1.35, 3.6                                   # half width, half length of the cabin
    S.rs.box(L(0, 1.25, 0), V(Wd, .55, Lz), y, R)        # lower body
    S.rs.box(L(0, 3.12, 0), V(Wd + .02, .14, Lz + .02), y, R)   # roof
    S.rs.ell(L(0, 3.2, 0), V(Wd, .12, Lz), _m('#ffcf40', .7), R)
    for sx in (-1, 1):
        for k in range(7):                               # pillars between windows
            S.rs.box(L(sx * Wd, 2.4, -Lz + .1 + k * 1.18), V(.06, .62, .09), y, R)
        S.rs.box(L(sx * (Wd + .01), 1.55, 0), V(.02, .05, Lz), blk, R)    # black rub rails
        S.rs.box(L(sx * (Wd + .01), 1.05, 0), V(.02, .05, Lz), blk, R)
    S.rs.box(L(0, 2.4, -Lz), V(Wd, .62, .06), y, R)      # back wall
    S.rs.box(L(0, 2.45, -Lz - .01), V(Wd * .7, .4, .02), glass, R)
    # front: lower hood + windshield frame
    S.rs.box(L(0, 1.15, Lz + .9), V(Wd * .85, .45, .9), y, R)
    S.rs.box(L(0, 1.15, Lz + 1.81), V(.6, .3, .02), _m('#d8d8de', .9), R)                 # grille
    for sx in (-1, 1):
        S.rs.ell(L(sx * .9, 1.25, Lz + 1.82), V(.18, .18, .05), _m('#fff6c8', .5, .9), R)   # headlights
        S.rs.box(L(sx * (Wd - .06), 2.4, Lz), V(.07, .62, .07), y, R)                     # windshield pillars
    S.rs.box(L(0, 1.82, Lz), V(Wd, .06, .06), y, R)
    img = getimg('schoolbus', lambda: textimg(['SCHOOL BUS'], (512, 110), '#ffc21a', '#1c1c20', '#1c1c20', 72))
    S.box(L(0, 2.95, Lz + .03), V(1.0, .2, .03), R, '#ffc21a', tex=world.img_tex, tp={'img': img})
    # stop sign arm (left side)
    S.rs.ell(L(-Wd - .12, 2.0, Lz - 1.0), V(.04, .32, .32), _m('#e02020', .5, .2), R)
    # wheels in black arches
    for sx in (-1, 1):
        for zz in (Lz + .7, -Lz + 1.0):
            S.rs.ell(L(sx * (Wd - .05), .62, zz), V(.18, .62, .62), blk, R)
            S.rs.ell(L(sx * (Wd + .02), .62, zz), V(.06, .28, .28), _m('#d8d8de', .9), R)
    S.rs.box(L(0, .72, 0), V(Wd * .95, .1, Lz), blk, R)
    if driver:
        ch(S, driver, L(-.55, .95, Lz - .9), yaw, dict(SITC, armL=(1.1, .25, .9), armR=(1.1, .25, .9)), dexpr, ex=dex, sc=1.15)
        S.rs.ell(L(-.55, 1.85, Lz - .15), V(.3, .3, .04), _m('#2a2a2e', .4), R @ Rx(-1.1))
    for j in range(kids):
        ch(S, ['kid', 'sis', 'c14'][j % 3], L((-1) ** j * .55, .95, .8 - j * 1.4), yaw, dict(SITC, armL=(-.2, 2.6, .3), armR=(-.2, 2.6, .3)), 'laugh', sc=.95)

def candy_counter(S, x, z, h=2.3):
    S.rs.box(V(x, h / 2, z), V(2.6, h / 2, .6), _m('#ff9ec6', .4))
    S.rs.box(V(x, h + .06, z), V(2.75, .08, .75), _m('#ffffff', .3))
    cols = ['#ff4a6b', '#ffd23f', '#5ab8ff', '#7ccf55', '#c06bff', '#ff8a2a']
    r = random.Random(4)
    for k in range(14):
        cx = x - 2.2 + k * .34
        S.rs.ell(V(cx, h + .3 + r.random() * .2, z + r.uniform(-.3, .3)), V(.2, .2, .2), _m(cols[k % 6], .8, .1))
    for k in range(4):
        lollipop(S, (x - 1.8 + k * 1.2, h + .1, z - .3), 1.2)
    img = getimg('candyshop', lambda: textimg(['CANDY', 'BAKERY'], (512, 220), '#ffeefa', '#d0207a', '#a01a5a', 84))
    S.box(V(x, 5.4, z - 1.0), V(2.2, .9, .1), None, '#ffeefa', tex=world.img_tex, tp={'img': img})
    S.rs.box(V(x, 4.4, z - .4), V(2.9, .1, 1.1), r3.Mat('#ff6fb0', .2, 0, world.tex_awning), Rx(.25))
    for sx in (-1, 1): S.rs.box(V(x + sx * 2.7, 2.6, z - .9), V(.08, 2.6, .08), _m('#a01a5a', .4))

def ice_cream(S, p, s=1.0):
    p = np.asarray(p, f32)
    S.rs.cap(p, p + V(0, .9 * s, 0), .32 * s, _m('#e0a060', .3))
    for k, c in enumerate(('#ffeef4', '#ff9ec6', '#8a4a22')):
        S.rs.ell(p + V(0, (1.15 + k * .42) * s, 0), V(.45, .4, .45) * s, _m(c, .4))
    S.rs.ell(p + V(0, 2.25 * s, 0), V(.12, .12, .12) * s, _m('#e8202a', .6))

PS = (16.0, 0.0, -34.0)     # power station on the hill
def power_station(S, t=0.0, lit=True, lever=0.0):
    x, y, z = PS
    S.rs.ell(V(x, -4, z), V(22, 7.5, 16), _m('#79c35a', .1))                  # hill
    by = 3.2
    S.box(V(x, by + 3.2, z), V(5.5, 3.2, 3.5), None, '#c8ccd6', r=.3)
    for k in range(2):
        S.rs.cap(V(x - 3 + k * 2.4, by + 6, z - 1), V(x - 3 + k * 2.4, by + 11, z - 1), .7, _m('#a8acb6', .4))
        S.rs.ell(V(x - 3 + k * 2.4, by + 11.5 + .3 * math.sin(t * 2 + k), z - 1), V(1.1, .8, 1.1), _m('#f4f4f8', .1, .3))
    S.rs.ell(V(x + 3.6, by + 4.6, z + 3.55), V(.9, .9, .1), _m('#ffd23f' if lit else '#555560', .5, .9 if lit else 0))
    img = getimg('powerst', lambda: textimg(['POWER'], (420, 140), '#ffd23f', '#1a1a2a', '#3a3a3a', 96))
    S.box(V(x - 1.5, by + 5.3, z + 3.55), V(1.8, .6, .08), None, '#ffd23f', tex=world.img_tex, tp={'img': img})
    for k in range(5):                                                       # pylons down to town
        px, pz = x - 6 - k * 5, z + 6 + k * 5
        S.rs.cap(V(px, 0, pz), V(px, 8, pz), .18, _m('#7a7a88', .5))
        S.rs.box(V(px, 7.6, pz), V(1.4, .1, .1), _m('#7a7a88', .5))

def big_lever(S, p, k=0.0, s=1.0):
    """k: 0 = up (ON), 1 = pulled down (OFF)"""
    p = np.asarray(p, f32)
    S.rs.box(p + V(0, .8 * s, 0), V(.8, .8, .5) * s, _m('#5a5e6a', .6))
    S.rs.box(p + V(0, 1.2 * s, .52 * s), V(.5, .2, .02) * s, _m('#ff3a3a' if k < .5 else '#3aff6a', .4, .6))
    a = 1.5 * k
    base = p + V(0, 1.2 * s, .55 * s)
    tip = base + V(0, math.cos(a) * 1.6 * s, math.sin(a) * 1.6 * s)
    S.rs.cap(base, tip, .08 * s, _m('#c0c4cc', .9))
    S.rs.ell(tip, V(.22, .22, .22) * s, _m('#e8202a', .7))
    return tip

LAKE = (0.0, 0.0, 30.0)
def lake(S, t=0.0):
    x, y, z = LAKE
    S.rs.ell(V(x, -.1, z), V(14, .15, 9), _m('#3a9ad8', .95, .05))
    S.rs.ell(V(x, -.12, z), V(14.6, .12, 9.6), _m('#e8d49a', .1))
    for k in range(3):
        rr = 2 + ((t * .6 + k * .33) % 1) * 5
        for j in range(18):
            a = j / 18 * 6.283
            S.rs.ell(V(x + 2 + math.cos(a) * rr, .07, z - 3 + math.sin(a) * rr * .5), V(.12, .01, .05), _m('#ffffff', .2, .2))

def rod(S, hand, tip, line_to=None):
    hand = np.asarray(hand, f32); tip = np.asarray(tip, f32)
    S.rs.cap(hand, tip, .035, _m('#8a5a2b', .5))
    S.rs.ell(hand + (tip - hand) * .12, V(.08, .08, .08), _m('#3a3a44', .7))
    if line_to is not None:
        lt_ = np.asarray(line_to, f32)
        for k in range(10):
            a = tip + (lt_ - tip) * (k / 10) - V(0, .25 * math.sin(math.pi * k / 10), 0)
            b = tip + (lt_ - tip) * ((k + 1) / 10) - V(0, .25 * math.sin(math.pi * (k + 1) / 10), 0)
            S.rs.cap(a, b, .008, _m('#ffffff', .3, .3))
        S.rs.ell(lt_, V(.08, .1, .08), _m('#e8202a', .6))

def door(S, x, z, open_=0.0, col='#8a4a22', lightk=1.0):
    S.box(V(x, 2.2, z - .05), V(1.0, 2.2, .05), None, '#fff2c8', emissive=.8 * lightk)
    hinge = V(x - 1.0, 0, z)
    R = Ry(-1.7 * open_)
    S.rs.box(hinge + R @ V(1.0, 2.2, .06), V(1.0, 2.2, .06), _m(col, .4), R)
    S.rs.ell(hinge + R @ V(1.75, 2.1, .16), V(.08, .08, .08), _m('#ffd23f', .9), R)

# extra stickers
def _trophy():
    im, d = ST.canvas()
    ST.shape(d, [(300, 220), (724, 220), (690, 520), (512, 620), (334, 520)], ST.C('#ffd23f'))
    d.rounded_rectangle((440, 600, 584, 760), 20, fill=ST.C('#e0a820'), outline=ST.OL, width=ST.LW)
    d.rounded_rectangle((330, 760, 694, 860), 26, fill=ST.C('#8a5a2b'), outline=ST.OL, width=ST.LW)
    d.text((512, 400), '100%', font=ST.F(150), fill=ST.C('#ffffff'), anchor='mm', stroke_width=14, stroke_fill=ST.OL)
    return ST.finish(im)
def _fish():
    im, d = ST.canvas()
    ST.shape(d, ST.blob(480, 512, 300, 170, 64, .05, 3), ST.C('#5ab8ff'))
    ST.shape(d, [(760, 512), (920, 360), (920, 660)], ST.C('#3a8ad0'))
    ST.ell(d, (290, 440, 360, 510), ST.C('#ffffff'), 10); ST.ell(d, (315, 465, 345, 495), ST.C('#1a1a1a'), 4)
    return ST.finish(im)
def _cake():
    im, d = ST.canvas()
    d.rounded_rectangle((220, 520, 804, 820), 40, fill=ST.C('#ff9ec6'), outline=ST.OL, width=ST.LW)
    d.rounded_rectangle((300, 330, 724, 540), 36, fill=ST.C('#fff3d0'), outline=ST.OL, width=ST.LW)
    for k in range(3):
        x = 400 + k * 112
        d.rounded_rectangle((x - 16, 200, x + 16, 330), 8, fill=ST.C('#5ab8ff'), outline=ST.OL, width=10)
        ST.shape(d, ST.blob(x, 170, 26, 40, 24, .1, k), ST.C('#ffb020'))
    d.text((512, 680), '11', font=ST.F(170), fill=ST.C('#ffffff'), anchor='mm', stroke_width=14, stroke_fill=ST.OL)
    return ST.finish(im)
ST.MAKERS.update(trophy=_trophy, fish=_fish, cake=_cake)

def talk(t, sp=14, a=.55): return {'mouth': max(0., a * (.5 + .5 * math.sin(t * sp)))}

def empty_bakery(S, x, z, h=2.3):
    S.rs.box(V(x, h / 2, z), V(2.6, h / 2, .6), _m('#c8844a', .4))
    S.rs.box(V(x, h + .06, z), V(2.75, .08, .75), _m('#f4e8d0', .3))
    for k in range(5): S.rs.ell(V(x - 2.0 + k, h + .17, z), V(.42, .04, .25), _m('#e8e2d8', .2))
    S.rs.box(V(x, 4.6, z - .4), V(2.9, .1, 1.1), r3.Mat('#e8453a', .2, 0, world.tex_awning), Rx(.25))
    img = getimg('closedsign', lambda: textimg(['CLOSED', '(MISSION)'], (512, 220), '#fff2cf', '#c0201a', '#8a5a2b', 80))
    S.box(V(x, 5.5, z - 1.0), V(2.2, .9, .1), None, '#fff2cf', tex=world.img_tex, tp={'img': img})
    for sx in (-1, 1): S.rs.box(V(x + sx * 2.7, 2.6, z - .9), V(.08, 2.6, .08), _m('#8a5a2b', .4))
    for j in range(6):   # cobweb strands
        a = j / 5 * 1.57
        S.rs.cap(V(x + 2.6, 4.4, z - .3), V(x + 2.6 - math.cos(a) * 1.0, 4.4 - math.sin(a) * 1.0, z - .3), .012, _m('#ffffff', .2, .3))

# ======================================================================= v3 additions (director pass)
def screen_img(mode, t=0.0):
    """TV variants: 'bank' (5 stars, BANK facade, money bags), 'level' (LEVEL 40 burst), 'win' (MISSION COMPLETE 100%)"""
    fr = int(t * 8) % 8
    key = ('v3', mode, fr)
    if key in _TVI: return _TVI[key]
    base = (tv_img('game', t) * 255).astype(np.uint8)
    im = Image.fromarray(base).convert('RGB'); d = ImageDraw.Draw(im); W, H = im.size
    f = lambda sz: ImageFont.truetype(FB, sz)
    if mode == 'bank':
        d.rectangle((W * .25, H * .18, W * .75, H * .55), fill=(235, 230, 215))
        for k in range(5): d.rectangle((W * .29 + k * W * .095, H * .27, W * .29 + k * W * .095 + 22, H * .52), fill=(205, 200, 185))
        d.polygon([(W * .22, H * .18), (W * .5, H * .06), (W * .78, H * .18)], fill=(215, 210, 195))
        d.text((W * .5, H * .22), 'BANK', font=f(46), fill=(60, 60, 70), anchor='mm')
        for k in range(4):
            x = W * .2 + k * 160 + (fr * 9 % 40); y = H * .58 + (k % 2) * 30
            d.ellipse((x, y, x + 70, y + 70), fill=(205, 170, 110)); d.text((x + 35, y + 38), '$', font=f(40), fill=(60, 120, 40), anchor='mm')
        for i in range(5):
            c = (255, 60, 60) if (fr + i) % 2 else (70, 140, 255)
            d.polygon(star_poly(W - 230 + i * 46, 50, 21), fill=c, outline=(10, 10, 10))
    elif mode == 'level':
        cx, cy = W / 2, H * .42
        pts = []
        for k in range(32):
            r = 230 if k % 2 == 0 else 120
            a = k / 32 * 6.283 + fr * .05
            pts.append((cx + r * math.cos(a), cy + r * .7 * math.sin(a)))
        d.polygon(pts, fill=(255, 205, 40), outline=(160, 90, 0))
        d.text((cx, cy - 20), 'LEVEL', font=f(56), fill=(120, 40, 0), anchor='mm')
        d.text((cx, cy + 50), '40', font=f(110), fill=(255, 255, 255), anchor='mm', stroke_width=8, stroke_fill=(150, 60, 0))
    elif mode == 'win':
        d.rectangle((0, H * .2, W, H * .45), fill=(20, 20, 30))
        d.text((W / 2, H * .325), 'MISSION COMPLETE', font=f(70), fill=(255, 205, 40), anchor='mm')
        d.text((W / 2, H * .62), '100%', font=f(150), fill=(255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=(200, 40, 60))
    arr = np.asarray(im.convert('RGBA'), np.float32) / 255.
    _TVI[key] = arr
    return arr

def tv2(S, x, z, yaw=0.0, mode='game', t=0.0, s=1.0, stand=True):
    R = Ry(yaw); P = V(x, 0, z)
    if stand: S.rs.box(P + R @ V(0, .55, 0), V(1.8 * s, .55, .45), _m('#4a3626', .4), R)
    S.rs.box(P + R @ V(0, 2.25 * s + .3, 0), V(1.75 * s, 1.0 * s, .08), _m('#16161c', .7), R)
    img = tv_img(mode, t) if mode in ('game', 'off') else screen_img(mode, t)
    S.box(P + R @ V(0, 2.25 * s + .3, .1), V(1.62 * s, .9 * s, .02), R, '#ffffff', tex=world.img_tex, tp={'img': img}, emissive=.95 if mode != 'off' else 0.)

def full_screen(mode, t):
    """the game filling the whole vertical frame (centre crop of the 16:9 image) + HUD redrawn on top"""
    a = (tv_img(mode, t) if mode in ('game', 'off') else screen_img(mode, t))
    im = Image.fromarray((a[..., :3] * 255).astype(np.uint8))
    W, H = im.size; cw = int(H * 720 / 1280)
    x0 = int(W / 2 - cw / 2)
    im = im.crop((x0, 0, x0 + cw, H)).resize((720, 1280), Image.LANCZOS)
    arr = np.array(im)
    sl = (np.arange(1280) % 4 == 0)
    arr[sl] = (arr[sl] * .9).astype(np.uint8)
    if mode in ('game', 'bank'): arr = hud_overlay(arr, t)
    return arr

def hud_overlay(img, t):
    """GTA-like HUD drawn over a real-world frame (the '4K graphics' gag)"""
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    mx, my, mr = 110, H - 440, 85
    d.ellipse((mx - mr - 6, my - mr - 6, mx + mr + 6, my + mr + 6), fill=(20, 20, 20, 230))
    d.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=(110, 150, 110, 230))
    for k in range(-2, 3): d.line((mx + k * 30, my - mr + 8, mx + k * 30, my + mr - 8), fill=(230, 230, 230, 255), width=6)
    d.polygon([(mx, my - 16), (mx - 11, my + 11), (mx + 11, my + 11)], fill=(255, 255, 255, 255))
    d.rectangle((mx - 85, my + mr + 14, mx + 10, my + mr + 26), fill=(60, 200, 90, 255))
    d.rectangle((mx + 14, my + mr + 14, mx + 85, my + mr + 26), fill=(60, 140, 230, 255))
    d.text((W - 24, 70), '$1,250,000', font=ImageFont.truetype(FB, 46), fill=(90, 220, 110, 255), anchor='ra', stroke_width=5, stroke_fill=(10, 30, 10, 255))
    for i in range(5): d.polygon(star_poly(W - 250 + i * 48, 150, 20), fill=(255, 255, 255, 255) if i < 2 else (70, 70, 80, 255), outline=(10, 10, 10, 255))
    return np.array(pim.convert('RGB'))

def sat(img, k=1.15):
    f = img.astype(np.float32); g = f.mean(-1, keepdims=True)
    return (g + (f - g) * k).clip(0, 255).astype(np.uint8)

def party_hat(S, pos, top, yaw=0.0, s=1.0):
    P = np.asarray(pos, f32); R = Ry(yaw)
    n = 22
    for k in range(n):
        f = k / n; y0 = top + f * .8 * s; r = (.3 * (1 - f) + .03) * s
        S.rs.ell(P + R @ V(.12, y0, 0), V(r, .09 * s, r), _m('#ff4a6b' if (k // 4) % 2 == 0 else '#ffd23f', .4))
    S.rs.ell(P + R @ V(.12, top + .86 * s, 0), V(.1, .1, .1) * s, _m('#5ab8ff', .3))

def pizza_stack(S, p, n=4):
    p = np.asarray(p, f32)
    for k in range(n):
        S.rs.box(p + V(.03 * math.sin(k * 2), .06 + k * .13, .03 * math.cos(k)), V(.55, .06, .55), _m('#e8c48a', .3), Ry(.15 * math.sin(k * 3)))
    S.rs.ell(p + V(0, .14 + (n - 1) * .13, 0), V(.22, .015, .12), _m('#d8202a', .5))

def soda(S, p, col='#d8202a'):
    p = np.asarray(p, f32); S.rs.cap(p, p + V(0, .26, 0), .08, _m(col, .9))

def flour_sack(S, p, yaw=0.0):
    p = np.asarray(p, f32)
    S.rs.ell(p + V(0, .35, 0), V(.5, .38, .32), _m('#f4efe2', .15), Ry(yaw))
    img = getimg('flour', lambda: textimg(['FLOUR'], (256, 100), '#f4efe2', '#8a6a3a', '#f4efe2', 64))
    S.box(p + V(0, .4, .32) if abs(yaw) < .8 else p + V(.32, .4, 0), V(.3, .12, .01), Ry(yaw), '#f4efe2', tex=world.img_tex, tp={'img': img})

BAKX, BAKZ = 40.0, 0.0     # bakery interior set (away from the plaza)
def bakery_interior(S, t, full=False, tvmode='game'):
    x, z = BAKX, BAKZ
    S.box(V(x, 3.5, z - 5), V(7, 3.5, .2), None, '#f3d9b0', r=.05)
    S.box(V(x - 7, 3.5, z), V(.2, 3.5, 5), None, '#ecd0a2', r=.05)
    S.box(V(x + 7, 3.5, z), V(.2, 3.5, 5), None, '#ecd0a2', r=.05)
    for k in range(3):                                         # shelves on the back wall
        y = 2.0 + k * 1.3
        S.rs.box(V(x - 1.5, y, z - 4.55), V(4.2, .07, .45), _m('#a8683a', .4))
        if full:
            cols = ['#ff4a6b', '#ffd23f', '#5ab8ff', '#7ccf55', '#c06bff', '#ff8a2a']
            for j in range(9):
                cx = x - 5.2 + j * .9
                if (j + k) % 3 == 0: lollipop(S, (cx, y + .07, z - 4.5), .9)
                elif (j + k) % 3 == 1: S.rs.ell(V(cx, y + .32, z - 4.5), V(.3, .26, .3), _m(cols[(j + k) % 6], .8, .1))
                else:
                    for q in range(3): S.rs.ell(V(cx - .15 + q * .15, y + .16, z - 4.45 + .05 * q), V(.13, .1, .13), _m(cols[(j + q) % 6], .8, .1))
        else:
            for j in range(4): S.rs.ell(V(x - 4.5 + j * 2.2, y + .09, z - 4.5), V(.06, .02, .05), _m('#c89a5a', .2))   # crumbs
    S.rs.box(V(x - 1.0, 1.1, z - .2), V(3.0, 1.1, .6), _m('#c8844a' if not full else '#ff9ec6', .4))      # counter
    S.rs.box(V(x - 1.0, 2.26, z - .2), V(3.15, .08, .72), _m('#f4e8d0', .3))
    if not full:
        S.rs.ell(V(x - 2.5, 2.5, z - .2), V(.6, .2, .45), _m('#b8864a', .3))                 # empty basket
        img = getimg('soldout', lambda: textimg(['BREAD', 'SOLD OUT'], (300, 180), '#ffffff', '#c0201a', '#c0201a', 60))
        S.box(V(x + .4, 2.75, z + .1), V(.6, .36, .02), None, '#ffffff', tex=world.img_tex, tp={'img': img})
    # oven on the right with Bob's TV on top
    S.rs.box(V(x + 4.6, 1.4, z - 3.6), V(1.3, 1.4, 1.1), _m('#8a8f9c', .6))
    S.rs.box(V(x + 4.6, 1.3, z - 2.48), V(.9, .6, .02), _m('#2a2a34', .8))
    if not full:
        for j in range(6):
            a = j / 5 * 1.57
            S.rs.cap(V(x + 5.9, 2.8, z - 2.5), V(x + 5.9 - math.cos(a) * .8, 2.8 - math.sin(a) * .8, z - 2.5), .012, _m('#ffffff', .2, .3))
    S.rs.box(V(x, .01, z), V(7, .01, 5), _m('#e2c9a0', .2))

def bakery_front(S, t, closed=True, mias=False):
    x, z = 0.0, -6.0
    S.box(V(x, 3.2, z), V(4.0, 3.2, .3), None, '#f6c98a', r=.1)
    S.rs.box(V(x - 1.4, 2.1, z + .32), V(1.6, 1.0, .02), _m('#3a3e4a', .9, .05))            # dark window
    for k in range(3): S.rs.box(V(x - 1.4, 1.5 + k * .6, z + .34), V(1.4, .04, .03), _m('#a8683a', .4))   # empty shelves
    S.rs.box(V(x + 2.0, 1.6, z + .32), V(.8, 1.6, .03), _m('#8a4a22', .4))                  # door
    lines = ['BOB\'S BAKERY'] if not mias else ['MIA\'S CANDY', 'BAKERY']
    img = getimg('bfront' + str(mias), lambda: textimg(lines, (512, 160), '#fff2cf' if not mias else '#ffe0f0', '#7a3a1a' if not mias else '#d0207a', '#8a5a2b', 70))
    S.box(V(x, 5.3, z + .34), V(2.8, .7, .03), None, '#fff2cf', tex=world.img_tex, tp={'img': img})
    if closed:
        img2 = getimg('closed_r', lambda: textimg(['CLOSED'], (300, 120), '#d8202a', '#ffffff', '#ffffff', 80))
        S.box(V(x + 2.0, 2.1, z + .38), V(.55, .22, .02), None, '#d8202a', tex=world.img_tex, tp={'img': img2})
    S.rs.box(V(x, 3.9, z + .8), V(4.2, .08, .6), r3.Mat('#e8453a', .2, 0, world.tex_awning), Rx(.25))

def office(S, t):
    """mayor's office at night"""
    S.box(V(0, 3.5, -5), V(7, 3.5, .2), None, '#c8d6e8', r=.05)
    S.rs.box(V(1.8, 3.6, -4.78), V(1.5, 1.2, .03), _m('#1a2448', .9, .2))                # night window
    S.rs.ell(V(2.4, 4.1, -4.74), V(.35, .35, .02), _m('#fff6c8', .3, .9))
    S.rs.cap(V(-3.2, 0, -4.3), V(-3.2, 4.6, -4.3), .06, _m('#c0a060', .8))                  # flag
    for k in range(5): S.rs.box(V(-2.55, 4.3 - k * .18, -4.3), V(.6, .09, .02), _m('#d8202a' if k % 2 == 0 else '#ffffff', .3))
    S.rs.box(V(-2.55, 4.2, -4.29), V(.25, .25, .02), _m('#2a3a8a', .3))
    S.rs.ell(V(-1.8, 4.4, -4.76), V(.45, .45, .03), _m('#ffffff', .3))                       # clock 4:00
    S.rs.box(V(-1.8, 4.5, -4.72), V(.02, .16, .01), _m('#1a1a1a', .2)); S.rs.box(V(-1.69, 4.33, -4.72), V(.11, .02, .01), _m('#1a1a1a', .2), Rz(.5))
    S.rs.box(V(0, 1.35, -.9), V(2.4, .08, 1.0), _m('#7a4a24', .4))                            # desk top
    S.rs.box(V(0, .65, -.9), V(2.3, .65, .95), _m('#6a3a1a', .4))
    for k in range(9): S.rs.cap(V(1.6, 1.45 + k * .2, -.5), V(1.6, 1.6 + k * .2, -.5), .13, _m('#ffffff', .3))   # coffee tower
    S.rs.ell(V(1.6, 3.25, -.5), V(.13, .02, .13), _m('#5a3010', .3))
    S.rs.box(V(0, .01, 0), V(7, .01, 6), _m('#8a5a3a', .2))

def armchair_set(S, t):
    S.box(V(0, 3.5, -5), V(7, 3.5, .2), None, '#ffd6e0', r=.05)
    for k in range(14): S.rs.ell(V(-6 + k, 4.0 + (k % 3) * 1.1, -4.78), V(.18, .18, .02), _m('#ff8fb0', .3))   # wallpaper flowers
    m = _m('#f08aa8', .25)
    S.rs.box(V(0, .55, -1.2), V(1.3, .4, .9), m)
    S.rs.box(V(0, 1.6, -2.0), V(1.3, .95, .3), m)
    for sx in (-1, 1): S.rs.box(V(sx * 1.35, .95, -1.2), V(.28, .55, .9), m)
    for k in range(6): S.rs.ell(V(-.9 + k * .36, 1.9 + .3 * math.sin(k * 2), -1.68), V(.12, .12, .02), _m('#ffffff', .3))
    S.rs.box(V(2.4, .8, -1.0), V(.5, .8, .5), _m('#a86a3a', .4))                                 # side table, tea, lamp
    S.rs.ell(V(2.4, 1.68, -1.0), V(.45, .02, .45), _m('#ffffff', .3))
    S.rs.cap(V(2.3, 1.62, -1.0), V(2.3, 1.82, -1.0), .12, _m('#ffffff', .4))
    S.rs.cap(V(2.6, 1.62, -1.3), V(2.6, 2.8, -1.3), .04, _m('#c0a060', .7))
    S.rs.ell(V(2.6, 3.0, -1.3), V(.45, .35, .45), _m('#ffe9a8', .2, .8))
    S.rs.ell(V(-2.2, .4, -.8), V(.5, .3, .4), _m('#b8864a', .3))                                 # knitting basket
    S.rs.ell(V(-2.2, .75, -.8), V(.22, .22, .22), _m('#c06bff', .3))
    S.rs.box(V(0, .01, 0), V(7, .01, 6), _m('#c89a6a', .2))

def bedroom(S, t, wall='#2a2f5a'):
    S.box(V(0, 3.5, -5), V(7, 3.5, .2), None, wall, r=.05)
    S.rs.box(V(-2.4, 3.8, -4.78), V(1.1, .9, .03), _m('#0f1638', .9, .15))
    S.rs.ell(V(-2.1, 4.2, -4.74), V(.3, .3, .02), _m('#fff6c8', .3, .9))
    S.rs.box(V(0, .01, 0), V(7, .01, 6), _m('#4a3a5a', .2))

def clock_digital(S, p, txt='3:00'):
    img = getimg('clk' + txt, lambda: textimg([txt], (300, 140), '#101010', '#ff2a2a', '#101010', 100))
    S.rs.box(np.asarray(p, f32), V(.5, .25, .2), _m('#202024', .5))
    S.box(np.asarray(p, f32) + V(0, 0, .21), V(.42, .18, .01), None, '#101010', tex=world.img_tex, tp={'img': img}, emissive=.9)

def dock(S, lx, lz):
    for k in range(9): S.rs.box(V(lx - 4 + k, .55, lz - 9.0), V(.46, .08, 1.4), _m('#a8723a', .3))
    for sx in (-4.2, 4.2): S.rs.cap(V(lx + sx, -.6, lz - 7.7), V(lx + sx, .9, lz - 7.7), .12, _m('#7a5226', .3))

def glow_eyes(img, S, head_c, yaw=0.0, k=1.0):
    """soft TV-blue glow on the eyes: additive radial falloff + bright core"""
    out_ = img.astype(np.float32); H, W = img.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    for sx in (-1, 1):
        P = np.asarray(head_c, f32) + Ry(yaw) @ V(sx * .2, 0, .62)
        x, y, z = proj(S, P)
        r = 8 * k * 6 / max(1, z)
        d2 = ((xx - x) ** 2 + (yy - y) ** 2) / (r * r)
        g = np.exp(-d2 * .8)[..., None]
        core = np.exp(-d2 * 4)[..., None]
        out_ += g * np.array([60, 150, 255], np.float32) * 1.8 + core * np.array([220, 240, 255], np.float32) * 1.2
    return out_.clip(0, 255).astype(np.uint8)

def _lever_st():
    im, d = ST.canvas()
    d.rounded_rectangle((300, 600, 724, 880), 30, fill=ST.C('#5a5e6a'), outline=ST.OL, width=ST.LW)
    d.line([(512, 640), (680, 230)], fill=ST.OL, width=60); d.line([(512, 640), (680, 230)], fill=ST.C('#c0c4cc'), width=36)
    ST.ell(d, (610, 150, 760, 300), ST.C('#e8202a'))
    ST.shape(d, [(250, 200), (330, 200), (290, 330), (360, 330), (240, 520), (270, 380), (200, 380)], ST.C('#ffd23f'))
    return ST.finish(im)
ST.MAKERS.update(lever=_lever_st)

def sparkles2d(img, t, n=10, seed=3):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim, 'RGBA'); r_ = random.Random(seed)
    for i in range(n):
        x, y = r_.uniform(60, 660), r_.uniform(200, 900); ph = r_.random()
        k = max(0, math.sin((t * 2.5 + ph) * 6.283)); s_ = 10 + 30 * k
        d.polygon([(x, y - s_), (x + s_ * .22, y - s_ * .22), (x + s_, y), (x + s_ * .22, y + s_ * .22), (x, y + s_), (x - s_ * .22, y + s_ * .22), (x - s_, y), (x - s_ * .22, y - s_ * .22)], fill=(255, 255, 255, int(255 * k)))
    return np.array(pim.convert('RGB'))
