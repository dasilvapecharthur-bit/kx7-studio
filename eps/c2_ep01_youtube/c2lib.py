"""Compte 2 — Origin Story — low-poly blocky characters, night city room, holographic UI panels."""
import sys, math, os, random
sys.path.insert(0, '/home/claude/c2e1')
from shadow import *
from gtalib import _m
import r3
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
PI = math.pi
f32 = np.float32
FB = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
def lerp(a, b, t): return a + (b - a) * t
def cl(x, a=0., b=1.): return min(max(x, a), b)
def ease(t): t = cl(t); return t * t * (3 - 2 * t)
def eout(t): t = cl(t); return 1 - (1 - t) ** 3
def back(t, s=1.7):
    t = cl(t); t -= 1; return t * t * ((s + 1) * t + s) + 1

# ------------------------------------------------------------------ blocky character
CAST2 = {
 'chad':  dict(skin='#e9b48f', hair='#b07a3c', top='#3d6fd8', pants='#2b2f45', shoes='#1c1c22', glasses=False, curls=False, h=1.0, w=1.0, stub=False),
 'steve': dict(skin='#e8c09a', hair='#15151a', top='#e04a3a', pants='#30303a', shoes='#f2f2f2', glasses=False, curls=False, spiky=True, h=.97, w=.96),
 'jawed': dict(skin='#c99068', hair='#2a1a12', top='#2f9e6a', pants='#3a3a48', shoes='#22222a', glasses=True, curls=True, h=.99, w=.95),
 'ceo':   dict(skin='#f0c8a4', hair='#8a8a90', top='#20232e', pants='#20232e', shoes='#101014', glasses=True, curls=False, tie='#e8402a', h=1.03, w=1.05),
 'girl':  dict(skin='#f3c9a2', hair='#7a3e1e', top='#ff6f9e', pants='#3a3a68', shoes='#ffffff', glasses=False, long=True, h=.93, w=.9),
 'kid':   dict(skin='#d7a07a', hair='#3a2416', top='#ffcf33', pants='#3a4a8a', shoes='#ff4a4a', glasses=False, h=.78, w=.88),
}
def M(c, gl=.12, em=0.): return _m(c, gl, em)
def Rx_(a): return Rx(a)
def Rz_(a): return Rz(a)

def _limb(S, J, R, L, hw, hd, col, Yw):
    """box limb hanging from joint J (world), local rotation R, length L"""
    Rt = Yw @ R
    c = J + Rt @ V(0, -L / 2, 0)
    S.rs.box(c, V(hw, L / 2, hd), M(col), Rt)
    return J + Rt @ V(0, -L, 0), Rt

def blocky(S, nm, pos, yaw=0.0, P=None, mouth=0.0, blink=0.0, look=(0, 0), smile=0.0, brow=0.0, eyes='normal'):
    """P: pose dict: armL/armR=(pitch, roll, elbow), legL/legR=(pitch, knee), head=(pitch,yaw,roll), torso=(pitch,roll), bob"""
    c = CAST2[nm]; P = P or {}
    sc = c.get('h', 1.0); wd = c.get('w', 1.0)
    Yw = Ry(yaw)
    O = V(*pos) + V(0, P.get('bob', 0.0), 0)
    def W(p): return O + Yw @ (V(*p) * sc)
    # legs
    hipy = .92
    for sx, key in ((-1, 'legL'), (1, 'legR')):
        pit, kn = P.get(key, (0.0, 0.0))
        J = W((sx * .17 * wd, hipy, 0))
        K, Rk = _limb(S, J, Rx(pit), .46 * sc, .13 * sc * wd, .15 * sc, c['pants'], Yw)
        F, Rf = _limb(S, K, Rx(pit) @ Rx(-kn), .44 * sc, .125 * sc * wd, .14 * sc, c['pants'], Yw)
        S.rs.box(F + (Yw @ Rx(pit - kn)) @ V(0, .06 * sc, .07 * sc), V(.14 * sc * wd, .07 * sc, .21 * sc), M(c['shoes'], .3), Yw @ Rx(pit - kn))
    tp, tr = P.get('torso', (0.0, 0.0))
    Rt = Yw @ Rx(tp) @ Rz(tr)
    hip = W((0, hipy, 0))
    ch_ = hip + Rt @ V(0, .5 * sc, 0)
    S.rs.box(ch_, V(.4 * sc * wd, .5 * sc, .23 * sc), M(c['top'], .1), Rt)
    if c.get('tie'):
        S.rs.box(ch_ + Rt @ V(0, .1 * sc, .235 * sc), V(.06 * sc, .3 * sc, .01), M(c['tie'], .3), Rt)
        S.rs.box(ch_ + Rt @ V(0, .38 * sc, .235 * sc), V(.12 * sc, .1 * sc, .012), M('#f4f4f4', .2), Rt)
    # arms
    for sx, key in ((-1, 'armL'), (1, 'armR')):
        a = P.get(key, (0.0, .08, .15))
        pit, rol, elb = a[0], a[1], a[2]
        J = hip + Rt @ V(sx * .49 * sc * wd, .9 * sc, 0)
        Rl = Rt @ Rx(-pit) @ Rz(sx * rol)
        E = J + Rl @ V(0, -.36 * sc, 0)
        S.rs.box(J + Rl @ V(0, -.18 * sc, 0), V(.11 * sc, .2 * sc, .12 * sc), M(c['top'], .1), Rl)
        Rf = Rl @ Rx(-elb)
        Hn = E + Rf @ V(0, -.34 * sc, 0)
        S.rs.box(E + Rf @ V(0, -.15 * sc, 0), V(.1 * sc, .17 * sc, .11 * sc), M(c['skin'], .1), Rf)
        S.rs.box(Hn, V(.1 * sc, .09 * sc, .1 * sc), M(c['skin'], .1), Rf)
    # head
    hp, hy, hr = P.get('head', (0.0, 0.0, 0.0))
    Rh = Rt @ Ry(hy) @ Rx(hp) @ Rz(hr)
    neck = hip + Rt @ V(0, 1.0 * sc, 0)
    S.rs.box(neck + Rt @ V(0, .05 * sc, 0), V(.12 * sc, .08 * sc, .12 * sc), M(c['skin']), Rt)
    hc = neck + Rh @ V(0, .42 * sc, 0)
    hs = sc * 1.0
    def Hd(p): return hc + Rh @ (V(*p) * hs)
    S.rs.box(hc, V(.36, .38, .33) * hs, M(c['skin'], .08), Rh)
    S.rs.box(Hd((0, -.05, .34)), V(.05, .07, .04) * hs, M(c['skin'], .08), Rh)   # nose
    for sx in (-1, 1): S.rs.box(Hd((sx * .37, -.02, 0)), V(.04, .09, .07) * hs, M(c['skin'], .08), Rh)   # ears
    # eyes
    op = cl(1 - blink)
    ink = '#121018'
    for sx in (-1, 1):
        ex_ = sx * .15 + look[0] * .03
        if eyes == 'wide':
            S.rs.box(Hd((sx * .15, .06, .335)), V(.085, .09, .01) * hs, M('#ffffff', .3), Rh)
            S.rs.box(Hd((ex_, .05 + look[1] * .02, .345)), V(.04, .045 * max(op, .15), .01) * hs, M(ink, .4), Rh)
        else:
            S.rs.box(Hd((ex_, .05 + look[1] * .02, .335)), V(.05, .06 * max(op, .12), .012) * hs, M(ink, .4), Rh)
        # brows
        S.rs.box(Hd((sx * .15, .2 + brow * .03, .335)), V(.085, .022, .015) * hs, M(c['hair'], .1), Rh @ Rz(sx * brow * .25))
    # mouth
    mo = cl(mouth)
    if mo > .06:
        S.rs.box(Hd((0, -.2, .333)), V(.1 + .03 * mo, .025 + .07 * mo, .012) * hs, M('#5a1420', .2), Rh)
        S.rs.box(Hd((0, -.2 - .05 * mo, .336)), V(.07, .02 * mo, .01) * hs, M('#e06070', .2), Rh)
    else:
        w = .11 + .03 * smile
        S.rs.box(Hd((0, -.2, .333)), V(w, .018, .012) * hs, M('#5a1420', .2), Rh)
        if smile > .2:
            for sx in (-1, 1): S.rs.box(Hd((sx * w, -.18, .333)), V(.025, .03, .012) * hs, M('#5a1420', .2), Rh)
    # glasses (chunky square frames)
    if c.get('glasses'):
        g = '#141418'
        for sx in (-1, 1):
            cx_ = sx * .16
            S.rs.box(Hd((cx_, .17, .355)), V(.13, .025, .02) * hs, M(g, .5), Rh)
            S.rs.box(Hd((cx_, -.06, .355)), V(.13, .025, .02) * hs, M(g, .5), Rh)
            S.rs.box(Hd((cx_ - .11, .055, .355)), V(.025, .1, .02) * hs, M(g, .5), Rh)
            S.rs.box(Hd((cx_ + .11, .055, .355)), V(.025, .1, .02) * hs, M(g, .5), Rh)
            S.rs.box(Hd((sx * .335, .12, .18)), V(.018, .02, .17) * hs, M(g, .5), Rh)
        S.rs.box(Hd((0, .1, .355)), V(.04, .02, .02) * hs, M(g, .5), Rh)
    # hair
    hcol = c['hair']
    S.rs.box(Hd((0, .43, -.02)), V(.39, .09, .37), M(hcol, .1), Rh)
    S.rs.box(Hd((0, .2, -.33)), V(.38, .25, .06), M(hcol, .1), Rh)
    for sx in (-1, 1): S.rs.box(Hd((sx * .37, .25, -.08)), V(.04, .17, .26), M(hcol, .1), Rh)
    S.rs.box(Hd((0, .36, .3)), V(.37, .05, .07), M(hcol, .1), Rh)
    rng = random.Random(sum(map(ord, nm)))
    if c.get('curls'):
        for i in range(16):
            p = (rng.uniform(-.34, .34), rng.uniform(.42, .6), rng.uniform(-.34, .28))
            s = rng.uniform(.08, .13)
            S.rs.box(Hd(p), V(s, s, s), M(_shade(hcol, rng.uniform(.85, 1.2)), .1), Rh @ Ry(rng.uniform(0, 1.5)) @ Rx(rng.uniform(0, 1)))
    elif c.get('spiky'):
        for i in range(9):
            p = (rng.uniform(-.3, .3), .55, rng.uniform(-.3, .25))
            S.rs.box(Hd(p), V(.07, .1, .07), M(hcol, .1), Rh @ Rz(rng.uniform(-.5, .5)) @ Rx(rng.uniform(-.4, .2)))
    else:
        S.rs.box(Hd((-.1, .52, .2)), V(.27, .07, .16), M(hcol, .1), Rh @ Rz(.15))
    if c.get('long'):
        S.rs.box(Hd((0, -.1, -.3)), V(.4, .45, .09), M(hcol, .1), Rh)
        for sx in (-1, 1): S.rs.box(Hd((sx * .4, -.05, -.08)), V(.05, .38, .2), M(hcol, .1), Rh)
    return dict(head=hc, hand_r=None)

def _shade(h, k):
    c = r3.hexc(h) * k; c = np.clip(c, 0, 1)
    return '#%02x%02x%02x' % tuple(int(x * 255) for x in c)

# ------------------------------------------------------------------ poses
REST = dict(armL=(0.0, .1, .15), armR=(0.0, .1, .15), legL=(0., 0.), legR=(0., 0.), head=(0., 0., 0.), torso=(0., 0.), bob=0.)
def pz(**k):
    d = dict(REST); d.update(k); return d
def pmix(a, b, k):
    o = {}
    for key in set(a) | set(b):
        x = a.get(key, REST.get(key)); y = b.get(key, REST.get(key))
        if isinstance(x, tuple): o[key] = tuple(lerp(p, q, k) for p, q in zip(x, y))
        else: o[key] = lerp(x, y, k)
    return o
def padd(a, b):
    o = dict(a)
    for key, v in b.items():
        x = o.get(key, REST.get(key))
        o[key] = tuple(p + q for p, q in zip(x, v)) if isinstance(v, tuple) else x + v
    return o
def idle(t, ph=0.0, amp=1.0):
    s = math.sin(t * 1.7 + ph); s2 = math.sin(t * .9 + ph * 2)
    return dict(bob=.012 * s * amp, torso=(.015 * s2 * amp, .012 * s * amp), head=(.03 * s2 * amp, .06 * math.sin(t * .6 + ph) * amp, .02 * s * amp),
                armL=(.03 * s * amp, .02 * s2 * amp, .03 * s * amp), armR=(.03 * s2 * amp, .02 * s * amp, .03 * s2 * amp))
def walkp(t, sp=1.0, amp=.5):
    p = t * 7.5 * sp
    s = math.sin(p)
    return dict(legL=(amp * s, max(0, -math.sin(p - .6)) * .7), legR=(-amp * s, max(0, math.sin(p - .6)) * .7),
                armL=(-amp * .8 * s, .1, .3), armR=(amp * .8 * s, .1, .3), bob=abs(math.cos(p)) * .06 - .03, torso=(.06, .03 * s), head=(-.03, 0, .02 * s))
def keyp(t, keys, f=3.0, z=.45):
    """springy keyed poses: keys [(t, pose)]; spring between targets"""
    from motionlib import spring
    cur = keys[0][1]
    for i in range(1, len(keys)):
        tk, pk = keys[i]
        if t >= tk:
            k = spring(t - tk, f, z)
            cur = pmix(cur, pk, k) if k < 1.6 else pk
    return cur
TALK = pz(armR=(.9, .25, 1.1), armL=(.2, .15, .3))
SHRUG = pz(armL=(.5, .9, 1.4), armR=(.5, .9, 1.4), head=(0, 0, .12))
POINT = pz(armR=(1.5, .05, .05))
CHEER = pz(armL=(2.7, .3, .2), armR=(2.7, .3, .2), head=(-.25, 0, 0))
FACEPALM = pz(armR=(1.7, -.25, 2.2), head=(.35, 0, 0), torso=(.12, 0))
SHOCK = pz(armL=(1.0, .6, 1.6), armR=(1.0, .6, 1.6), head=(-.12, 0, 0), torso=(-.08, 0))
SLUMP = pz(armL=(-.05, .02, .1), armR=(-.05, .02, .1), head=(.22, 0, 0), torso=(.15, 0))
TYPE = pz(armL=(1.2, .05, .9), armR=(1.2, .05, .9), head=(.25, 0, 0), torso=(.12, 0))
FILM = pz(armL=(1.45, .25, 1.6), armR=(1.45, -.05, 1.35), head=(.0, 0, 0))
HOLD_UP = pz(armL=(2.2, .35, .9), armR=(2.2, .35, .9), head=(-.15, 0, 0))
THINK = pz(armR=(1.3, -.2, 2.3), armL=(.7, .2, 1.6), head=(-.1, .2, .1))
WAVE = pz(armR=(2.6, .5, .5))
def wave(t): p = dict(WAVE); p['armR'] = (2.6, .5 + .35 * math.sin(t * 12), .5 + .3 * math.sin(t * 12)); return p
def talkp(t, ph=0.0):
    s = math.sin(t * 5 + ph); s2 = math.sin(t * 3.1 + ph)
    p = dict(TALK); p['armR'] = (.8 + .25 * s, .25 + .1 * s2, 1.1 + .3 * s); p['head'] = (.05 * s2, .08 * s, .04 * s); return p

# ------------------------------------------------------------------ sets
NIGHT = dict(sky=('#070b22', '#1a2558'), sun=(.35, .75, .45), sun_col='#ffd2a8', amb_col='#5a6ab8', fog=0.0, fogc='#0a1030')
def night_scene(cam, env=None, roll=0.0, shake=0.0, lt=0.0):
    S = sc(cam, env or NIGHT, roll=roll, shake=shake, lt=lt)
    return S

_IMG = {}
def pimg(name):
    if name not in _IMG:
        pth = '/home/claude/c2e1/plates/%s.png' % name
        im = cv2.cvtColor(cv2.imread(pth), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
        _IMG[name] = np.dstack([im, np.ones(im.shape[:2], np.float32)])
    return _IMG[name]
def plate(S, name, center, w, h, yaw=0.0, k=1.0):
    no_cast(S, lambda: S.box(V(*center), V(w, h, .05), Ry(yaw), '#ffffff', tex=world.img_tex, tp={'img': pimg(name)}, emissive=k))

def office(S, t, city='city', lamp=1.0, desk=True, pizza=True):
    """room: back wall at z=-3 with a huge window (city plate behind), floor, desk with monitor"""
    # city plate far behind the window
    plate(S, city, (0, 7.5, -16), 13.0, 13.0 * 16 / 9 / 1.0 * .78, k=1.0)
    wc = '#1b2140'
    # window frame: wall pieces around opening x[-4.5,4.5] y[.9,7.5]
    S.rs.box(V(0, .45, -3), V(9, .45, .15), M(wc))
    S.rs.box(V(0, 9.5, -3), V(9, 2.0, .15), M(wc))
    S.rs.box(V(-7.5, 5, -3), V(3, 5, .15), M(wc)); S.rs.box(V(7.5, 5, -3), V(3, 5, .15), M(wc))
    for x in (-4.5, -1.5, 1.5, 4.5): S.rs.box(V(x, 4.2, -2.95), V(.07, 3.3, .1), M('#0c0f22', .4))
    S.rs.box(V(0, 4.2, -2.95), V(4.6, .06, .1), M('#0c0f22', .4))
    # side walls
    S.rs.box(V(-6.2, 5, 2), V(.15, 5, 5), M('#161a36')); S.rs.box(V(6.2, 5, 2), V(.15, 5, 5), M('#161a36'))
    if desk:
        S.rs.box(V(-2.2, .95, -1.4), V(1.5, .06, .7), M('#3b2a22', .3))
        for dx in (-1.35, 1.35):
            for dz in (-.55, .55): S.rs.box(V(-2.2 + dx, .47, -1.4 + dz), V(.05, .47, .05), M('#1a1a20'))
        S.rs.box(V(-2.2, 1.55, -1.75), V(.62, .4, .04), M('#101018', .6))
        S.rs.box(V(-2.2, 1.55, -1.70), V(.56, .34, .01), M('#5ab8ff', .2, .9 + .1 * math.sin(t * 7)))
        S.rs.box(V(-2.2, 1.1, -1.75), V(.06, .12, .05), M('#101018'))
        S.rs.box(V(-2.2, 1.03, -1.2), V(.45, .02, .15), M('#22222a', .4))
        # mug
        S.rs.box(V(-1.1, 1.13, -1.3), V(.09, .12, .09), M('#f2f2f2', .3))
    if pizza:
        S.rs.box(V(1.9, .5, -1.2), V(.8, .5, .6), M('#2a2f55', .2))
        for k in range(3): S.rs.box(V(1.9 + .05 * k, 1.05 + .07 * k, -1.2), V(.42, .035, .42), M('#e8d2a0', .2), Ry(.2 * k))
        S.rs.box(V(1.9, 1.29, -1.2), V(.42, .02, .42), M('#c88a40', .2), Ry(.4))
    # warm desk lamp light pool via emissive lamp
    S.rs.box(V(-3.3, 1.35, -1.5), V(.1, .3, .1), M('#202028'))
    S.rs.box(V(-3.15, 1.68, -1.45), V(.18, .08, .12), M('#ffd27a', .2, 1.2 * lamp), Rz(.4))

def floor_office():
    return plaza_fn('#20264a', '#1c2244', '#20264a', ext=1000, size=1.2)

# ------------------------------------------------------------------ 2D: holographic UI panels
_F = {}
def font(sz):
    if sz not in _F: _F[sz] = ImageFont.truetype(FB, sz)
    return _F[sz]
CYAN = (90, 230, 255)
def projp(S, P):
    x, y, d = proj(S, P)
    return x, y, d
def holo(img, S, anchor, draw_fn, size=(420, 260), k=1.0, dy=-60, beam=True, col=CYAN, center=None):
    """panel floating above a 3D anchor point with a light beam down to it. draw_fn(draw, w, h) paints content."""
    if k <= .01: return img
    H, W = img.shape[:2]
    if center is None:
        ax, ay, d = projp(S, V(*anchor))
        if d <= 0: return img
        cx, cy = ax, ay + dy - size[1] / 2
    else:
        cx, cy = center[0] * W, center[1] * H; ax, ay = cx, cy + size[1] / 2 + 140
    s = back(k) if k < 1 else 1.0
    w, h = int(size[0] * max(s, .05)), int(size[1] * max(s, .05))
    cx = cl(cx, w / 2 + 14, W - w / 2 - 14); cy = cl(cy, h / 2 + 215, H - h / 2 - 10)
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    base = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    a = int(255 * cl(k * 2))
    if beam and center is None:
        bw = w * .42
        poly = [(cx - bw / 2, y0 + h), (cx + bw / 2, y0 + h), (ax + 26, ay), (ax - 26, ay)]
        bl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
        bd.polygon(poly, fill=col + (int(70 * a / 255),))
        bl = bl.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(6))
        lay = Image.alpha_composite(lay, bl); dr = ImageDraw.Draw(lay)
    # glow
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    gd.rounded_rectangle((x0 - 4, y0 - 4, x0 + w + 4, y0 + h + 4), 22, outline=col + (int(200 * a / 255),), width=10)
    gl = gl.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(9))
    lay = Image.alpha_composite(lay, gl); dr = ImageDraw.Draw(lay)
    dr.rounded_rectangle((x0, y0, x0 + w, y0 + h), 18, fill=(8, 16, 40, int(225 * a / 255)), outline=col + (a,), width=4)
    if s > .6 and draw_fn:
        pan = Image.new('RGBA', (size[0], size[1]), (0, 0, 0, 0)); pd = ImageDraw.Draw(pan)
        draw_fn(pd, size[0], size[1], pan)
        pan = pan.resize((w, h))
        if a < 255:
            al = np.array(pan)[..., 3].astype(np.float32) * a / 255; pa = np.array(pan); pa[..., 3] = al.astype(np.uint8); pan = Image.fromarray(pa)
        lay.alpha_composite(pan, (x0, y0))
    base = Image.alpha_composite(base, lay)
    return np.array(base.convert('RGB'))

def ctext(d, xy, txt, sz, col=(255, 255, 255), anchor='mm', stroke=0, scol=(0, 0, 0)):
    d.text(xy, txt, font=font(sz), fill=col, anchor=anchor, stroke_width=stroke, stroke_fill=scol)
def chip(d, x, y, txt, col=(90, 230, 120), sz=22):
    f = font(sz); tw = d.textlength(txt, font=f)
    d.rounded_rectangle((x, y, x + tw + 44, y + sz + 18), 10, fill=(8, 16, 40, 230), outline=col + (255,), width=3)
    d.ellipse((x + 10, y + 9 + sz * .1, x + 10 + sz * .8, y + 9 + sz * .9), fill=col + (255,))
    d.text((x + 34, y + 9), txt, font=f, fill=(255, 255, 255, 255))
    return tw + 54
def chips(img, items, y=.112):
    """row of badges at the top (under captions)"""
    pil = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pil)
    f = font(22); tot = sum(d.textlength(t, font=f) + 54 for t, c in items) - 10
    x = (720 - tot) / 2
    for t, c in items: x += chip(d, x, y * 1280, t, c)
    return np.array(pil.convert('RGB'))
def bubble(img, S, anchor, txt, k=1.0, sz=30, col=CYAN, dy=-40):
    if k <= .01: return img
    ax, ay, d0 = projp(S, V(*anchor))
    if d0 <= 0: return img
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s = back(k); f = font(int(sz * max(s, .1)))
    lines = txt.split('\n'); tw = max(d.textlength(l, font=f) for l in lines); th = len(lines) * sz * 1.2 * s
    x0 = cl(ax - tw / 2 - 18, 10, 710 - tw - 36); y0 = ay + dy - th - 30
    d.rounded_rectangle((x0, y0, x0 + tw + 36, y0 + th + 24), 14, fill=(8, 16, 40, 235), outline=col + (255,), width=3)
    d.polygon([(ax - 12, y0 + th + 22), (ax + 12, y0 + th + 22), (ax, y0 + th + 44)], fill=col + (255,))
    for i, l in enumerate(lines): d.text((x0 + 18, y0 + 12 + i * sz * 1.2 * s), l, font=f, fill=(255, 255, 255, 255))
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
