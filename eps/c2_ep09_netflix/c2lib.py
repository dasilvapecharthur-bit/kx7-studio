"""Compte 2 — Origin Story — low-poly blocky characters, night city room, holographic UI panels."""
import sys, math, os, random
sys.path.insert(0, '/home/claude/c2e09')
from shadow import *
from gtalib import _m
import r3
import cvx
import light3                     # v3 lighting (30/11): rim + practical lights + haze + filmic grade (LIGHT3=0 = old look)
from light3 import add_light, add_beam
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
PI = math.pi
_out0 = out
def big_no_cast(S, lim=2.2):
    """big set pieces (walls, window frame, plates) don't cast shadows: the warm key on faces is never blocked by the set"""
    if not hasattr(S.rs, 'no_cast'): S.rs.no_cast = set()
    for p in S.rs.prims:
        if p[0] == 'box' and float(np.max(p[3])) > lim: S.rs.no_cast.add(id(p))
        elif p[0] == 'cvx' and float(np.ptp(p[3].V, 0).max()) > 2 * lim: S.rs.no_cast.add(id(p))
def out(S, gfn=None, **kw):
    big_no_cast(S)
    S.lt3 = CUR_T[0]
    return _out0(S, gfn, **kw)
f32 = np.float32
FB = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
def lerp(a, b, t): return a + (b - a) * t
def cl(x, a=0., b=1.): return min(max(x, a), b)
def ease(t): t = cl(t); return t * t * (3 - 2 * t)
def eout(t): t = cl(t); return 1 - (1 - t) ** 3
def back(t, s=1.7):
    t = cl(t); t -= 1; return t * t * ((s + 1) * t + s) + 1

# ------------------------------------------------------------------ blocky character
from person import person, CAST as CAST2, shade as _pshade
def blocky(S, nm, pos, yaw=0.0, P=None, **kw):
    """kept for compatibility: low-poly faceted person (see person.py)"""
    return person(S, nm, pos, yaw, P, **kw)
def M(c, gl=.12, em=0.): return _m(c, gl, em)

def _shade(h, k):
    c = r3.hexc(h) * k; c = np.clip(c, 0, 1)
    return '#%02x%02x%02x' % tuple(int(x * 255) for x in c)

# ------------------------------------------------------------------ poses
REST = dict(armL=(0.04, .15, .28), armR=(0.04, .15, .28), legL=(0., 0.), legR=(0., 0.), head=(0., 0., 0.), torso=(0., 0.), bob=0.)
# v2 optional keys (person.py): neutral values used when mixing / adding poses
REST2 = dict(handL='relax', handR='relax', wristL=(0., 0.), wristR=(0., 0.), shrug=0., twist=0., squash=0., lean=(0., 0.),
             footL=(0., 0.), footR=(0., 0.), hair=(0., 0.), grip=0.)
def _rv(key): return REST.get(key, REST2.get(key))
def _hp(v):
    from person import hand_params
    return hand_params(v)
def pz(**k):
    d = dict(REST); d.update(k); return d
def pmix(a, b, k):
    o = {}
    for key in set(a) | set(b):
        x = a.get(key, _rv(key)); y = b.get(key, _rv(key))
        if x is None or y is None: o[key] = y if x is None else x; continue
        if key in ('handL', 'handR'):
            if isinstance(x, str) and x == y: o[key] = x; continue
            x = _hp(x); y = _hp(y)
        if isinstance(x, tuple) or isinstance(y, tuple):
            if not isinstance(x, tuple): x = (x, x)
            if not isinstance(y, tuple): y = (y, y)
            o[key] = tuple(lerp(p, q, k) for p, q in zip(x, y))
        else: o[key] = lerp(x, y, k)
    return o
def padd(a, b):
    o = dict(a)
    for key, v in b.items():
        x = o.get(key, _rv(key))
        if isinstance(v, str) or isinstance(x, str) or x is None: o[key] = v; continue
        if isinstance(v, tuple) or isinstance(x, tuple):
            if not isinstance(x, tuple): x = (x, x)
            if not isinstance(v, tuple): v = (v, v)
            o[key] = tuple(p + q for p, q in zip(x, v))
        else: o[key] = x + v
    return o
def idle(t, ph=0.0, amp=1.0):
    s = math.sin(t * 1.7 + ph); s2 = math.sin(t * .9 + ph * 2)
    return dict(bob=.012 * s * amp, torso=(.015 * s2 * amp, .012 * s * amp), head=(.03 * s2 * amp, .06 * math.sin(t * .6 + ph) * amp, .02 * s * amp),
                armL=(.03 * s * amp, .02 * s2 * amp, .03 * s * amp), armR=(.03 * s2 * amp, .02 * s * amp, .03 * s2 * amp),
                shrug=.035 * s * amp, twist=.03 * math.sin(t * .7 + ph) * amp,
                hair=(-.025 * math.cos(t * .6 + ph) * amp, -.015 * math.cos(t * .9 + ph * 2) * amp))
def walkp(t, sp=1.0, amp=.5):
    p = t * 7.5 * sp
    s = math.sin(p); c = math.cos(p)
    return dict(legL=(amp * s, max(0, -math.sin(p - .6)) * .7), legR=(-amp * s, max(0, math.sin(p - .6)) * .7),
                armL=(-amp * .8 * s, .12, .35 + .15 * max(0, -s)), armR=(amp * .8 * s, .12, .35 + .15 * max(0, s)),
                bob=abs(c) * .06 - .03, torso=(.07, .03 * s), head=(-.03, -.05 * s, .02 * s), twist=-.12 * s * amp / .5,
                footL=(.25 * max(0, -s), .35 * max(0, s)), footR=(.25 * max(0, s), .35 * max(0, -s)),
                shrug=.04 * abs(c), hair=(.03 * s, -.05 * abs(c) + .02), lean=(.05 * amp, 0))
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
# poses v2: same names, bigger silhouettes, asymmetry, a line of action, hands + shoulders + twist
TALK = pz(armR=(.95, .3, 1.2), armL=(.25, .18, .45), handR='open', wristR=(-.3, .3), torso=(.04, .05), twist=.12, head=(-.04, -.08, .06), shrug=(0., .15))
SHRUG = pz(armL=(.45, 1.0, 1.5), armR=(.45, 1.0, 1.5), handL='open', handR='open', wristL=(-.5, 0.), wristR=(-.5, 0.), head=(0, 0, .18), shrug=1.0, torso=(-.04, .06), lean=(-.03, 0.))
POINT = pz(armR=(1.55, .08, .05), handR='point', armL=(.15, .2, .5), twist=-.28, torso=(.06, 0), lean=(.06, 0.), head=(-.05, -.12, 0), legR=(.15, .1), legL=(-.1, 0.))
CHEER = pz(armL=(2.8, .4, .25), armR=(2.8, .4, .25), handL='fist', handR='fist', head=(-.3, 0, 0), torso=(-.1, 0), squash=-.06, shrug=.6)
FACEPALM = pz(armR=(1.7, -.25, 2.2), handR='open', wristR=(.3, 0.), head=(.4, 0, .1), torso=(.18, .05), shrug=(.2, .5), armL=(.1, .15, .5))
SHOCK = pz(armL=(1.05, .7, 1.6), armR=(1.05, .7, 1.6), handL='open', handR='open', head=(-.15, 0, 0), torso=(-.12, 0), shrug=.9, lean=(-.08, 0.), squash=-.04)
SLUMP = pz(armL=(-.05, .02, .1), armR=(-.05, .02, .1), head=(.3, 0, .05), torso=(.22, 0), shrug=-.5, squash=.03)
TYPE = pz(armL=(1.2, .05, .9), armR=(1.2, .05, .9), head=(.25, 0, 0), torso=(.12, 0), handL='flat', handR='flat', wristL=(.3, 0.), wristR=(.3, 0.), shrug=.2)
FILM = pz(armL=(1.45, .25, 1.6), armR=(1.45, -.05, 1.35), head=(.0, 0, 0), handL='grab', handR='grab', twist=-.08, shrug=.25)
HOLD_UP = pz(armL=(2.2, .35, .9), armR=(2.2, .35, .9), head=(-.2, 0, 0), handL='open', handR='open', wristL=(-.4, 0.), wristR=(-.4, 0.), shrug=.35, torso=(-.06, 0), squash=-.03)
THINK = pz(armR=(1.3, -.2, 2.3), armL=(.7, .2, 1.6), head=(-.1, .2, .12), handR='fist', handL='relax', twist=.1, torso=(0, .06), shrug=(0., .2))
WAVE = pz(armR=(2.6, .5, .5), handR='open', head=(0, 0, .1), shrug=(0., .3), torso=(0, -.06))
THUMBS = pz(armR=(1.15, .25, 1.35), handR='thumbs', wristR=(0., -.3), head=(-.05, 0, .1), twist=.12, shrug=(0., .2))
FISTPUMP = pz(armR=(1.9, .2, 2.2), handR='fist', armL=(.2, .2, .4), handL='fist', torso=(.08, -.08), twist=.2, squash=.05, legR=(.25, .45), head=(.08, 0, -.1))
ARMS_CROSSED = pz(armL=(.9, -.35, 1.9), armR=(.95, -.35, 1.85), handL='relax', handR='relax', head=(-.08, 0, .06), shrug=.15, lean=(-.04, 0.))
HANDS_HIPS = pz(armL=(.15, .85, 1.7), armR=(.15, .85, 1.7), handL='fist', handR='fist', wristL=(.6, 0.), wristR=(.6, 0.), head=(-.1, 0, .05), lean=(-.04, 0.))
SCARED = pz(armL=(1.2, .3, 2.2), armR=(1.2, .3, 2.2), handL='open', handR='open', shrug=1.0, head=(.12, 0, 0), torso=(.1, 0), squash=.06, lean=(-.12, 0.), legL=(.1, .3), legR=(.1, .3))
def wave(t):
    p = dict(WAVE); s = math.sin(t * 12)
    p['armR'] = (2.6, .5 + .35 * s, .5 + .3 * s); p['wristR'] = (0., .3 * math.sin(t * 12 - .8)); p['hair'] = (.02 * s, 0.); return p
def talkp(t, ph=0.0):
    s = math.sin(t * 5 + ph); s2 = math.sin(t * 3.1 + ph)
    p = dict(TALK); p['armR'] = (.8 + .25 * s, .25 + .1 * s2, 1.1 + .3 * s); p['head'] = (.05 * s2, .08 * s, .04 * s)
    p['wristR'] = (-.3 + .25 * math.sin(t * 5 + ph - .7), .3); p['twist'] = .12 + .06 * s2; p['shrug'] = (0., .12 + .1 * max(0, s))
    p['hair'] = (.03 * s, .02 * s2); return p

# ---- secondary motion helpers (v2)
def bounce(t, f=2.0, amp=1.0, ph=0.0):
    """happy hop / dance bounce: dict(bob, squash, legs) -> padd() onto a pose"""
    h = abs(math.sin(math.pi * f * t + ph))
    land = (1 - h) ** 4
    return dict(bob=.14 * h * amp, squash=(.1 * land - .05 * h) * amp, legL=(0., .35 * land * amp), legR=(0., .35 * land * amp),
                hair=(0., -.06 * math.cos(math.pi * f * t + ph) * amp), shrug=.2 * h * amp)
def jump(t, t0, dur=.7, h=.7):
    """anticipation crouch (t0-.2..t0) -> stretch in the air -> squash on landing (t0+dur) -> settle. padd() it."""
    u = t - t0
    if u < -.2 or u > dur + .35: return {}
    if u < 0:
        k = ease((u + .2) / .2)
        return dict(bob=-.18 * k, squash=.14 * k, legL=(-.35 * k, .7 * k), legR=(-.35 * k, .7 * k), torso=(.18 * k, 0), shrug=-.3 * k, armL=(-.4 * k, .1, .3), armR=(-.4 * k, .1, .3))
    if u < dur:
        x = u / dur; y = 4 * x * (1 - x)
        st = max(0., 1 - x * 2.5)
        return dict(bob=h * y, squash=-.12 * st + .02 * (1 - st), legL=(.2 * y, .5 * y), legR=(-.1 * y, .8 * y), footL=(.5 * y, 0.), footR=(.5 * y, 0.),
                    armL=(2.2 * st + .5, .4, .3), armR=(2.2 * st + .5, .4, .3), hair=(0., -.08 * (1 - y)), shrug=.6 * st)
    k = spring(u - dur, 3.0, .35) if True else 1
    w = 1 - min(1., k)
    lnd = math.exp(-(u - dur) * 9)
    return dict(bob=-.16 * lnd, squash=.16 * lnd, legL=(-.3 * lnd, .6 * lnd), legR=(-.3 * lnd, .6 * lnd), torso=(.15 * lnd, 0), hair=(0., .08 * lnd))
def spring(dt, f=2.6, z=.38):
    if dt <= 0: return 0.0
    from motionlib import spring as _sp
    return _sp(dt, f, z)
def gesta(t, keys, f=2.8, z=.4, ant=.25, d=.16):
    """like gest() but with ANTICIPATION: before each key the pose moves the other way (ant) for d seconds,
    then springs (overshoot + settle). keys [(t, pose)]"""
    cur = keys[0][1]
    for tk, pk in keys[1:]:
        if t >= tk:
            cur = pmix(cur, pk, spring(t - tk, f, z))
        elif t >= tk - d:
            cur = pmix(cur, pk, -ant * math.sin(math.pi * .5 * (t - tk + d) / d))
            break
        else: break
    return cur
def follow(fn, t, lag=.07, k=1.0):
    """overlap / follow-through: pose fn(t) whose forearms, wrists and hair trail behind the motion of fn.
    fn: callable t -> pose (e.g. lambda u: gest(u, keys))"""
    p = dict(fn(t)); q = fn(t - lag); q2 = fn(t - 2 * lag)
    for a, w in (('armL', 'wristL'), ('armR', 'wristR')):
        if a in p and a in q:
            x, y = p[a], q[a]
            p[a] = (x[0], x[1], x[2] + (y[2] - x[2]) * .6 * k + (y[0] - x[0]) * .25 * k)
            wp = p.get(w, (0., 0.)); vel = (q2[a][0] - x[0]) if a in q2 else 0.
            p[w] = (wp[0] + .5 * k * vel, wp[1])
    hp = p.get('head', (0, 0, 0)); hq = q.get('head', (0, 0, 0)); tq = q.get('torso', (0, 0)); tp_ = p.get('torso', (0, 0))
    bq = q.get('bob', 0.); bp = p.get('bob', 0.)
    hr = p.get('hair', (0., 0.))
    p['hair'] = (cl(hr[0] + k * (2.0 * (hq[1] - hp[1]) + 1.5 * (hq[2] - hp[2]) + 1.0 * (tq[1] - tp_[1])), -.08, .08),
                 cl(hr[1] + k * (1.2 * (hq[0] - hp[0]) + 2.5 * (bp - bq)), -.06, .06))
    return p
def look_at(src, dst):
    """head yaw/pitch to look from src (head pos) to dst (world point) for a character facing +z with yaw 0"""
    dx, dy, dz = dst[0] - src[0], dst[1] - src[1], dst[2] - src[2]
    return (-math.atan2(dy, math.hypot(dx, dz)) * .8, math.atan2(dx, dz) * .8, 0.)
# ------------------------------------------------------------------ sets
NIGHT = dict(sky=('#070b22', '#1a2558'), sun=(-.62, .5, .6), sun_col='#ffd2a8', amb_col='#5a6ab8', fog=0.0, fogc='#0a1030')
def night_scene(cam, env=None, roll=0.0, shake=0.0, lt=0.0):
    S = sc(cam, env or NIGHT, roll=roll, shake=shake, lt=lt)
    if (env or NIGHT) is NIGHT: night_light(S)
    return S
def night_light(S):
    S.L.sun_col = r3.hexc('#ffd8b8') * 1.25        # warm key (desk lamp / city glow)
    S.L.fill = r3.hexc('#4a5aa8') * .55            # cool navy ambient
    S.L.bounce = r3.hexc('#2a3060') * .35

_IMG = {}
def pimg(name):
    if name not in _IMG:
        pth = '/home/claude/c2e09/plates/%s.png' % name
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
    a = r3.hexc('#151a30'); b = r3.hexc('#12172b'); out_ = r3.hexc('#050816')
    def f(x, z):
        k = (np.floor(x / .45 + np.floor(z / 2.2) * .5) % 2 == 0)      # dark wood planks
        col = np.where(k[:, None], a[None], b[None])
        return np.where((z < -3.05)[:, None], out_[None], col).astype(np.float32)
    return f

# ------------------------------------------------------------------ 2D: holographic UI (reference look)
# dark translucent navy cards, thin bright cyan border + soft glow, Montserrat ExtraBold labels,
# capsule waveform bars, chips row under the caption, light beam from the panel down to its subject.
from PIL import ImageFilter
_FV = {}
MONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
INTER = {'reg': '/usr/share/fonts/opentype/inter/Inter-Regular.otf', 'med': '/usr/share/fonts/opentype/inter/Inter-Medium.otf',
         'semi': '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 'bold': '/usr/share/fonts/opentype/inter/Inter-Bold.otf'}
def fnt(sz, w='xb'):
    """w: xb/black/bold (Montserrat) or reg/med/semi (Inter)"""
    sz = max(4, int(round(sz))); key = (sz, w)
    if key not in _FV:
        if w in INTER and w != 'bold':
            _FV[key] = ImageFont.truetype(INTER[w], sz)
        else:
            f = ImageFont.truetype(MONT, sz); f.set_variation_by_name({'xb': 'ExtraBold', 'black': 'Black', 'bold': 'Bold', 'semib': 'SemiBold'}.get(w, 'ExtraBold')); _FV[key] = f
    return _FV[key]
def font(sz): return fnt(sz, 'xb')
CYAN = (94, 226, 255); CYAN2 = (170, 244, 255)
NAVY = (7, 14, 32)
GRN = (64, 220, 120); RED = (255, 72, 88); PINK = (255, 96, 170); YEL = (255, 206, 64); ORG = (255, 140, 60); WHT = (255, 255, 255)
SS2 = 2      # panel supersampling

class Painter:
    """draw panel content in 1x coords; renders at SS2x"""
    def __init__(s, im, w, h, t=0.0):
        s.im = im; s.d = ImageDraw.Draw(im, 'RGBA'); s.w = w; s.h = h; s.k = SS2; s.t = t
    def _b(s, b): return tuple(v * s.k for v in b)
    def text(s, x, y, txt, sz, col=WHT, anchor='la', w='xb', a=255):
        s.d.text((x * s.k, y * s.k), txt, font=fnt(sz * s.k, w), fill=tuple(col[:3]) + (a,), anchor=anchor)
    def tlen(s, txt, sz, w='xb'): return s.d.textlength(txt, font=fnt(sz * s.k, w)) / s.k
    def rr(s, b, r=8, fill=None, ol=None, wd=1.5):
        s.d.rounded_rectangle(s._b(b), int(r * s.k), fill=fill, outline=ol, width=max(1, int(wd * s.k)))
    def rect(s, b, fill): s.d.rectangle(s._b(b), fill=fill)
    def ell(s, b, fill=None, ol=None, wd=1): s.d.ellipse(s._b(b), fill=fill, outline=ol, width=max(1, int(wd * s.k)))
    def poly(s, pts, fill): s.d.polygon([(x * s.k, y * s.k) for x, y in pts], fill=fill)
    def line(s, pts, fill, wd=2): s.d.line([(x * s.k, y * s.k) for x, y in pts], fill=fill, width=max(1, int(wd * s.k)), joint='curve')
    # ---- building blocks of the reference panels
    def label(s, x, y, txt, col=CYAN, sz=13): s.text(x, y, txt.upper(), sz, col, 'lm', 'xb')
    def header(s, txt, col=CYAN, right=None, rcol=None, y=22, icon=True):
        x = 20
        if icon:
            s.ell((x, y - 5, x + 10, y + 5), fill=col + (255,)); x += 18
        s.label(x, y, txt, col, 13)
        if right:
            tw = s.tlen(right, 12, 'xb') + 20
            s.rr((s.w - 20 - tw, y - 11, s.w - 20, y + 11), 6, fill=(255, 255, 255, 18), ol=(rcol or col) + (200,), wd=1.2)
            s.text(s.w - 20 - tw / 2, y, right, 12, rcol or col, 'mm', 'xb')
        s.rect((20, y + 18, s.w - 20, y + 19), (94, 226, 255, 50))
    def wave(s, x0, yc, x1, hh, col=CYAN, seed=0, live=1.0, n=None, dots=True):
        n = n or int((x1 - x0) / 9)
        rng = random.Random(seed)
        for i in range(n):
            x = x0 + i * (x1 - x0) / n
            base = .35 + .65 * abs(math.sin(i * 1.7 + seed) * math.sin(i * .53 + seed * 2))
            a = base * (.55 + .45 * abs(math.sin(s.t * 9 * live + i * 1.3))) if live else base
            if dots and rng.random() < .18 and live < .5:
                s.ell((x + 1, yc - 1.6, x + 4.2, yc + 1.6), fill=col + (230,)); continue
            hgt = max(2.2, a * hh)
            s.rr((x, yc - hgt, x + 4.4, yc + hgt), 2.2, fill=col + (255,))
    def wrow(s, y, label, col=CYAN, live=1.0, seed=0, hh=24):
        s.rr((20, y, s.w - 20, y + hh * 2 + 10), 9, fill=(255, 255, 255, 8), ol=col + (230,), wd=1.6)
        s.label(36, y + hh + 5, label, col, 13)
        s.wave(150, y + hh + 5, s.w - 40, hh * .62, col, seed, live)
    def row(s, y, a, b='', col=CYAN, icon=None, hgt=30, bold=False):
        s.rr((20, y, s.w - 20, y + hgt), 6, fill=(255, 255, 255, 10), ol=(255, 255, 255, 30), wd=1)
        x = 32
        if icon: s.rr((x, y + hgt / 2 - 5, x + 12, y + hgt / 2 + 5), 2, fill=icon + (255,)); x += 22
        s.text(x, y + hgt / 2, a, 14, WHT, 'lm', 'semi' if not bold else 'xb')
        if b: s.text(s.w - 32, y + hgt / 2, b, 14, col, 'rm', 'xb')
    def pill(s, x, y, txt, col=CYAN, sz=14, fill=(255, 255, 255, 14)):
        tw = s.tlen(txt, sz, 'xb')
        s.rr((x, y, x + tw + 22, y + sz + 14), 8, fill=fill, ol=col + (255,), wd=1.8)
        s.text(x + 11, y + (sz + 14) / 2, txt, sz, WHT, 'lm', 'xb')
        return tw + 30
    def big(s, x, y, txt, sz=64, col=WHT, anchor='mm', glow=None):
        s.text(x, y, txt, sz, col, anchor, 'xb')

def _rr_mask(W, H, b, r, fill=True, wd=2, k=1):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    if fill: d.rounded_rectangle(b, r, fill=255)
    else: d.rounded_rectangle(b, r, outline=255, width=wd)
    return m

def _comp(img, rgba, x0, y0):
    """alpha-composite a float RGBA patch (0..1) onto uint8 img at x0,y0 (clipped)"""
    H, W = img.shape[:2]; h, w = rgba.shape[:2]
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya: return img
    p = rgba[ya - y0:yb - y0, xa - x0:xb - x0]
    dst = img[ya:yb, xa:xb].astype(np.float32)
    a = p[..., 3:4]
    img[ya:yb, xa:xb] = np.clip(dst * (1 - a) + p[..., :3] * 255 * a, 0, 255).astype(np.uint8)
    return img
def _add(img, rgb, x0, y0):
    H, W = img.shape[:2]; h, w = rgb.shape[:2]
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya: return img
    img[ya:yb, xa:xb] = np.clip(img[ya:yb, xa:xb].astype(np.float32) + rgb[ya - y0:yb - y0, xa - x0:xb - x0], 0, 255).astype(np.uint8)
    return img

def beam_cone(img, top_l, top_r, bot, col=CYAN, k=1.0, t=0.0, bw=26):
    """light cone from the panel bottom edge down to the subject (additive, gradient + dust)"""
    if k <= .01: return img
    H, W = img.shape[:2]
    x0 = int(max(0, min(top_l[0], bot[0] - bw) - 20)); x1 = int(min(W, max(top_r[0], bot[0] + bw) + 20))
    y0 = int(max(0, top_l[1])); y1 = int(min(H, bot[1] + 10))
    if x1 <= x0 or y1 <= y0 + 4: return img
    m = Image.new('L', (x1 - x0, y1 - y0), 0); d = ImageDraw.Draw(m)
    d.polygon([(top_l[0] - x0, top_l[1] - y0), (top_r[0] - x0, top_r[1] - y0), (bot[0] + bw - x0, bot[1] - y0), (bot[0] - bw - x0, bot[1] - y0)], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(4)), np.float32) / 255
    yy = np.linspace(0, 1, y1 - y0, dtype=np.float32)[:, None]
    g = (1 - yy) ** 1.6 * .55 + .08
    a = m * g * k
    c = np.array(col, np.float32) * .55 + 255 * .45
    rgb = a[..., None] * c[None, None] * .9
    # dust motes rising in the beam
    rng = random.Random(7)
    for i in range(26):
        u = rng.random(); v = (rng.random() - t * .25 * rng.uniform(.5, 1.5)) % 1
        yy_ = int(v * (y1 - y0 - 1)); xx_ = int(u * (x1 - x0 - 1))
        if m[yy_, xx_] > .5:
            r_ = rng.choice((1, 1, 2))
            rgb[max(0, yy_ - r_):yy_ + r_, max(0, xx_ - r_):xx_ + r_] += 150 * k * (1 - v * .6)
    return _add(img, rgb, x0, y0)

def card(img, x0, y0, w, h, draw_fn=None, col=CYAN, k=1.0, t=0.0, fill=NAVY, falpha=.86, r=14, glow=1.0, wd=2.2, u=1.0):
    """the reference panel: glow + translucent navy fill + thin bright border + content"""
    if k <= .01 or w < 6 or h < 6: return img
    H, W = img.shape[:2]
    pad = 26
    PW, PH = int(w) + 2 * pad, int(h) + 2 * pad
    K = SS2
    # glow (blurred border), additive
    gm = _rr_mask(PW, PH, (pad, pad, pad + w, pad + h), r, False, 6)
    gm = np.asarray(gm.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
    img = _add(img, gm[..., None] * np.array(col, np.float32)[None, None] * .85 * glow * k, int(x0) - pad, int(y0) - pad)
    pan = Image.new('RGBA', (int(w * K), int(h * K)), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pan)
    pd.rounded_rectangle((0, 0, w * K - 1, h * K - 1), r * K, fill=fill + (int(255 * falpha),))
    if draw_fn is not None:
        lay = Image.new('RGBA', pan.size, (0, 0, 0, 0))
        P = Painter(lay, w / u, h / u, t); P.k = K * u
        draw_fn(P)
        pan = Image.alpha_composite(pan, lay)
    # border on top
    bl = Image.new('RGBA', pan.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    bd.rounded_rectangle((0, 0, w * K - 1, h * K - 1), r * K, outline=tuple(int(c * .45 + 255 * .55) for c in col) + (255,), width=int(wd * K))
    pan = Image.alpha_composite(pan, bl)
    pan = pan.resize((int(w), int(h)), Image.LANCZOS)
    a = np.asarray(pan, np.float32) / 255
    a[..., 3] *= cl(k * 1.5)
    return _comp(img, a, int(x0), int(y0))

def projp(S, P):
    x, y, d = proj(S, P)
    return x, y, d
TOP_SAFE = 215     # captions (y~92) + chips row (y~165) live above this
def holo(img, S, anchor, draw_fn, size=(600, 300), k=1.0, dy=-50, beam_=True, col=CYAN, center=None, top=None, beam=None, t=None):
    """reference panel floating above a 3D anchor (or at a screen position), light beam down to the anchor.
    draw_fn(P) paints content with a Painter in panel coords (size)."""
    if beam is not None: beam_ = beam
    if k <= .01: return img
    t = CUR_T[0] if t is None else t
    H, W = img.shape[:2]
    ax = ay = None
    if anchor is not None:
        anchor = (anchor[0], anchor[1] + HOLO_DY, anchor[2])
        ax, ay, d = projp(S, V(*anchor))
        if d <= 0: ax = ay = None
    U = 1.15
    w0, h0 = min(size[0] * U, W - 40), size[1] * U
    if center is not None:
        cx, cy = center[0] * W, center[1] * H
    elif ax is not None:
        cx, cy = W / 2, ay + dy - h0 / 2
    else:
        cx, cy = W / 2, TOP_SAFE + h0 / 2
    if top is not None: cy = top + h0 / 2
    s = back(k) if k < 1 else 1.0
    w, h = w0 * max(s, .05), h0 * max(s, .05)
    cx = cl(cx, w / 2 + 12, W - w / 2 - 12); cy = cl(cy, h / 2 + TOP_SAFE, H - h / 2 - 10)
    x0, y0 = cx - w / 2, cy - h / 2
    if beam_ and ax is not None and ay > y0 + h + 20:
        img = beam_cone(img, (cx - w * .36, y0 + h - 2), (cx + w * .36, y0 + h - 2), (ax, ay), col, cl(k * 1.5), t)
    if s < .6:
        return card(img, x0, y0, w, h, None, col, k, t)
    if (w, h) != (w0, h0):
        # draw at full size then scale (pop animation)
        tmp = np.zeros((int(h0) + 2, int(w0) + 2, 3), np.uint8)
        return card(img, x0, y0, w, h, (lambda P: _scaled(P, draw_fn, w / w0)), col, k, t, u=U)
    return card(img, x0, y0, w, h, draw_fn, col, k, t, u=U)
def _scaled(P, fn, s):
    big = Image.new('RGBA', (int(P.w / s * P.k), int(P.h / s * P.k)), (0, 0, 0, 0))
    Q = Painter(big, P.w / s, P.h / s, P.t); Q.k = P.k; fn(Q)
    P.im.alpha_composite(big.resize(P.im.size, Image.LANCZOS))
CUR_T = [0.0]
HOLO_DY = .15

def chips(img, items, y=.128, k=1.0):
    """row of badges under the caption: dark fill, coloured border + glow, round icon (check / number), heavy caps"""
    if not items: return img
    H, W = img.shape[:2]
    sz = 17; hgt = 36; gap = 10
    tmp = ImageDraw.Draw(Image.new('L', (4, 4)))
    ws = [tmp.textlength(t.upper(), font=fnt(sz, 'xb')) + 58 for t, c in items]
    tot = sum(ws) + gap * (len(ws) - 1)
    x = (W - tot) / 2; yy = y * H
    for i, ((t, c), w) in enumerate(zip(items, ws)):
        kk = cl(k * 3 - i * .4) if k < 1 else 1.0
        if kk <= 0: continue
        def dr(P, t=t, c=c, i=i):
            P.ell((10, hgt / 2 - 10, 30, hgt / 2 + 10), fill=c + (255,))
            if c in (GRN,):
                P.line([(14.5, hgt / 2), (18.5, hgt / 2 + 4), (25.5, hgt / 2 - 4)], (8, 30, 16, 255), 2.6)
            else:
                P.text(20, hgt / 2 + .5, str(i + 1), 12, NAVY, 'mm', 'black')
            P.text(38, hgt / 2 + 1, t.upper(), sz, WHT, 'lm', 'xb')
        img = card(img, x, yy - (1 - back(kk)) * 10, w, hgt, dr, c, kk, r=9, glow=.75, wd=2.0, falpha=.9)
        x += w + gap
    return img

def bubble(img, S, anchor, txt, k=1.0, sz=26, col=CYAN, dy=-40, who=None, wave_=False, w=None):
    """speech bubble like the reference: small header (who), bold white text, cyan border + glow, tail to the speaker"""
    if k <= .01: return img
    ax, ay, d0 = projp(S, V(*anchor))
    if d0 <= 0: return img
    H, W = img.shape[:2]
    lines = txt.split('\n') if txt else []
    tmp = ImageDraw.Draw(Image.new('L', (4, 4)))
    tw = max([tmp.textlength(l, font=fnt(sz, 'xb')) for l in lines] + [0])
    bw = w or max(tw + 36, 220 if wave_ else 120)
    bh = (len(lines) * sz * 1.2 + 22 if lines else 0) + (22 if who else 0) + (40 if wave_ else 0) + 6
    s = back(k)
    x0 = cl(ax - bw * .5, 12, W - bw - 12); y0 = max(TOP_SAFE, ay + dy - bh - 26)
    # tail
    tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).line([(ax, ay + dy - 4), (cl(ax, x0 + 30, x0 + bw - 30), y0 + bh)], fill=255, width=3)
    tl = np.asarray(tl, np.float32)[..., None] / 255 * cl(k * 1.5)
    img = np.clip(img.astype(np.float32) + tl * np.array(CYAN2, np.float32)[None, None] * .9, 0, 255).astype(np.uint8)
    def dr(P):
        y = 12
        if who: P.label(18, y + 6, who, col, 12); y += 20
        if wave_: P.wave(70 if not who else 18, y + 14, bw - 18, 14, col, 3, 1.0); y += 34
        for i, l in enumerate(lines): P.text(18, y + i * sz * 1.2, l, sz, WHT, 'la', 'xb')
    sw, sh = bw * max(s, .05), bh * max(s, .05)
    if s < .97:
        return card(img, x0 + (bw - sw) / 2, y0 + (bh - sh), sw, sh, None, col, k, r=12)
    return card(img, x0, y0, bw, bh, dr, col, k, r=12)

def tag(img, x, y, txt, col=CYAN, sz=20, k=1.0, light=False):
    """standalone label card (e.g. 'ELEVENLABS : 22 $/MOIS' style)"""
    tmp = ImageDraw.Draw(Image.new('L', (4, 4)))
    tw = tmp.textlength(txt, font=fnt(sz, 'xb'))
    w, h = tw + 32, sz + 24
    s = back(k) if k < 1 else 1.0
    def dr(P): P.text(16, h / 2 + 1, txt, sz, (20, 20, 30) if light else WHT, 'lm', 'xb')
    return card(img, x - w * s / 2, y - h * s / 2, w * s, h * s, dr if s > .95 else None, col, k, r=10, fill=(245, 245, 250) if light else NAVY, falpha=.96 if light else .88)

def ctext(d, xy, txt, sz, col=(255, 255, 255), anchor='mm', stroke=0, scol=(0, 0, 0)):
    d.text(xy, txt, font=font(sz), fill=col, anchor=anchor, stroke_width=stroke, stroke_fill=scol)
