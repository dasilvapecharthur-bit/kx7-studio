"""Ep9 'The Shadows' — living shadows via shadow-only casters, plates, cinema, projector room, lamp lever."""
import sys, math, random, os
sys.path.append('/home/claude/ep8')
from crystal import *
from crystal import _m
import r3
import numpy as np, cv2
from PIL import Image, ImageDraw
PI = math.pi
def lerp(a, b, t): return a + (b - a) * t

# ------------------------------------------------------------------ cast
C.CAST['mia'] = dict(top='#9a5ae0', pants='#2a3a6a', shoes='#ff6fa0', hair='#4a2616', pigtails=True, scale=.8, head_r=1.07, skin='#f2c29a')
C.CAST['bob'] = dict(top='#ffffff', pants='#3a3a48', shoes='#3a2a1a', hair='#b8562a', mustache=True, girth=1.22, scale=1.02)
C.CAST['mayor'] = dict(C.CAST['shop'])
DARK = '#0c0a12'
def shadow_cast(nm):
    k = 'sh_' + nm
    if k not in C.CAST:
        d = dict(C.CAST[nm])
        for key in ('skin', 'top', 'pants', 'shoes', 'sole', 'hair', 'hat', 'pom', 'cap', 'collar', 'tie', 'gloves'):
            if key not in d or d[key] is None: continue
            d[key] = DARK
        d['skin'] = DARK; d['top_tex'] = None; d['top_tp'] = None
        C.CAST[k] = d
    return k

# ------------------------------------------------------------------ shadow tricks (patch shadow map)
_sm0 = r3.shadow_map
def _sm(scene, L, center, half=40., N=1024, chars=None):
    ex = getattr(scene, 'no_cast', None); so = getattr(scene, 'sh_only', None)
    if ex or so:
        tmp = r3.Scene(); tmp.prims = [p for p in scene.prims if id(p) not in (ex or set())] + list(so or [])
        tmp.ground = scene.ground; scene = tmp
    half = min(half, SM_HALF[0]) if SM_HALF[0] else half
    return _sm0(scene, L, center, half, max(N, SM_N[0]), chars)
SM_HALF = [0]; SM_N = [2400]
r3.shadow_map = _sm

def grab(S, fn):
    """run fn() (which adds prims to S.rs) and return the newly added prims (removed from S)"""
    n0 = len(S.rs.prims); fn(); new = S.rs.prims[n0:]; return new
def caster_only(S, fn):
    """everything fn draws is INVISIBLE but casts a shadow"""
    new = grab(S, fn); del S.rs.prims[len(S.rs.prims) - len(new):]
    if not hasattr(S.rs, 'sh_only'): S.rs.sh_only = []
    S.rs.sh_only += new
def no_cast(S, fn):
    """everything fn draws is visible but casts NO shadow"""
    new = grab(S, fn)
    if not hasattr(S.rs, 'no_cast'): S.rs.no_cast = set()
    S.rs.no_cast |= {id(p) for p in new}
def strong_sun(S, k=1.5, fill=.55):
    S.L.sun_col = S.L.sun_col * k; S.L.fill = S.L.fill * fill; S.L.bounce = S.L.bounce * fill

def shadow_eyes(img, S, head, k=1.0, sz=7, col=(255, 255, 255), gap=.16):
    """2 glowing eyes where the head's shadow lands on the ground (y=0) along the sun"""
    if k <= 0: return img
    L = S.L.sun; P = np.asarray(head, f32)
    if L[1] < .05: return img
    G = P - L * (P[1] / L[1])
    side = np.cross(L, V(0, 1, 0)); n_ = np.linalg.norm(side)
    side = side / n_ if n_ > 1e-4 else V(1, 0, 0)
    im = img.copy()
    for s in (-1, 1):
        try:
            x, y, d = proj(S, G + side * gap * s)
        except Exception: continue
        r = max(3, int(sz * 6 / max(d, 1)))
        cv2.ellipse(im, (int(x), int(y)), (r, int(r * .7)), 0, 0, 360, col, -1, cv2.LINE_AA)
    glow = cv2.GaussianBlur(im, (0, 0), 6)
    out_ = cv2.addWeighted(im, 1, cv2.subtract(glow, img), .8, 0)
    return cv2.addWeighted(img, 1 - k, out_, k, 0)

def eyes3d(S, head_c, yaw=0.0, s=1.0, col='#f4f4ff', look=0.0):
    """glowing eyes for a standing shadow figure (drawn as emissive ellipsoids)"""
    R = Ry(yaw); P = np.asarray(head_c, f32)
    for sx in (-1, 1):
        S.rs.ell(P + R @ V(sx * .19 * s + look * .05, .03 * s, .47 * s), V(.09, .12, .04) * s, _m(col, .2, 1.0), R)

# ------------------------------------------------------------------ plates (AI painted, far plane, parallax)
_PL = {}
def plate9(S, name, center, w, h, yaw=0.0, k=1.0):
    pth = '/home/claude/ep11/plates/%s.png' % name
    if not os.path.exists(pth): pth = '/home/claude/ep9/plates/%s.png' % name
    if name not in _PL: im = cv2.cvtColor(cv2.imread(pth), cv2.COLOR_BGR2RGB).astype(np.float32) / 255; _PL[name] = np.dstack([im, np.ones(im.shape[:2], np.float32)])
    no_cast(S, lambda: S.box(V(*center), V(w, h, .05), Ry(yaw), '#ffffff', tex=world.img_tex, tp={'img': _PL[name]}, emissive=k))

# ------------------------------------------------------------------ props
def cake(S, p, s=1.0, bite=0.0):
    P = np.asarray(p, f32)
    S.rs.cap(P, P + V(0, .32 * s, 0), .42 * s, _m('#f6d6e8', .3))
    S.rs.cap(P + V(0, .34 * s, 0), P + V(0, .4 * s, 0), .44 * s, _m('#ff7aa8', .4))
    if bite < .5: S.rs.ell(P + V(0, .62 * s, 0), V(.1, .1, .1) * s, _m('#e8202a', .6))
def counter(S, x, z, w=1.6):
    S.rs.box(V(x, .55, z), V(w, .55, .45), _m('#f3e3c0', .2))
    S.rs.box(V(x, 1.12, z), V(w + .05, .04, .5), _m('#ff8fb0', .3))
def lamp_post(S, x, z, on=1.0, h=3.6):
    S.rs.cap(V(x, 0, z), V(x, h, z), .07, _m('#24343a', .5))
    S.rs.ell(V(x, h + .22, z), V(.24, .3, .24), _m('#fff2b0', .2, on))
    S.rs.box(V(x, h + .55, z), V(.28, .05, .28), _m('#24343a', .5))
def lamp_glow2d(img, S, x, z, on=1.0, h=3.6, col=(255, 220, 140)):
    if on <= .01: return img
    try: px, py, d = proj(S, V(x, h + .22, z))
    except Exception: return img
    if d <= 0: return img
    H_, W_ = img.shape[:2]; rad = max(20, 700 / max(d, 1))
    yy, xx = np.ogrid[0:H_, 0:W_]
    g = np.exp(-(((xx - px) / rad) ** 2 + ((yy - py) / rad) ** 2))
    return np.clip(img.astype(np.float32) + g[..., None] * np.array(col, np.float32) * .6 * on, 0, 255).astype(np.uint8)

def seats(S, rows=4, cols=8, z0=0.0, x0=0.0):
    for r in range(rows):
        for i in range(cols):
            x = x0 - (cols - 1) * .55 + i * 1.1; z = z0 + r * 1.3; y = r * .3
            S.rs.box(V(x, .35 + y, z), V(.45, .1, .4), _m('#a01a2a', .3))
            S.rs.box(V(x, .8 + y, z + .38), V(.45, .45, .07), _m('#a01a2a', .3))
            S.rs.box(V(x, .12 + y, z), V(.4, .12, .35), _m('#5a1018', .3))
        S.rs.box(V(x0, y - .05 + .0, z0 + r * 1.3), V(cols * .58, .05 + 0, .7), _m('#3a1a24', .4))
def seat_pos(r, i, cols=8, z0=0.0, x0=0.0):
    return (x0 - (cols - 1) * .55 + i * 1.1, .45 + r * .3, z0 + r * 1.3)

def wall_clock(S, p, hh=5, mm=59, ss=0.0, s=1.0, red=0.0):
    P = np.asarray(p, f32)
    S.rs.ell(P, V(.72, .72, .05) * s, _m('#3a2a1a', .5))
    S.rs.ell(P + V(0, 0, .05), V(.62, .62, .03) * s, _m('#fff6dc', .2, .25 + .5 * red))
    for k in range(12):
        a = k / 12 * 2 * PI
        S.rs.ell(P + V(math.sin(a) * .5 * s, math.cos(a) * .5 * s, .09), V(.04, .04, .02) * s, _m('#1a1a1a', .3))
    def hand(ang, L, r, col):
        q = P + V(math.sin(ang) * L * s, math.cos(ang) * L * s, .11)
        S.rs.cap(P + V(0, 0, .11), q, r * s, _m(col, .3))
    hand((hh % 12 + mm / 60) / 12 * 2 * PI, .32, .04, '#1a1a1a')
    hand(mm / 60 * 2 * PI, .5, .03, '#1a1a1a')
    hand(ss / 60 * 2 * PI, .55, .015, '#e8202a')

def lever(S, p, k=0.0, s=1.0):
    """giant red lamp lever: k 0 = up, 1 = pulled down"""
    P = np.asarray(p, f32)
    S.rs.box(P + V(0, .9 * s, 0), V(.45, .9, .25) * s, _m('#4a4a56', .7))
    S.rs.box(P + V(0, 1.5 * s, .26 * s), V(.3, .25, .02) * s, _m('#ffcc1a', .3, .3))
    a = lerp(-.9, .9, k)
    piv = P + V(0, 1.2 * s, .3 * s)
    tip = piv + V(0, math.cos(a) * 1.3 * s, math.sin(a) * 1.3 * s)
    S.rs.cap(piv, tip, .07 * s, _m('#bdbdc6', .9))
    S.rs.ell(tip, V(.2, .2, .2) * s, _m('#e8202a', .5, .2))
    return tip

def projector(S, p, s=1.0, on=1.0, t=0.0):
    P = np.asarray(p, f32)
    S.rs.box(P + V(0, 1.1 * s, 0), V(.9, .55, .6) * s, _m('#2a2a30', .7))
    S.rs.cap(P + V(0, 1.1 * s, .6 * s), P + V(0, 1.1 * s, 1.0 * s), .32 * s, _m('#3a3a44', .8))
    S.rs.cap(P + V(0, 1.1 * s, 1.0 * s), P + V(0, 1.1 * s, 1.04 * s), .26 * s, _m('#fff6c8', .2, on))
    for dx in (-.55, .55):
        c = P + V(dx * s, 2.2 * s, 0)
        S.rs.cap(c + V(0, 0, -.06), c + V(0, 0, .06), .55 * s, _m('#3a3a44', .8))
        for k in range(5):
            a = k / 5 * 2 * PI + t * 2
            S.rs.cap(c + V(math.cos(a) * .3 * s, math.sin(a) * .3 * s, .07), c + V(math.cos(a) * .3 * s, math.sin(a) * .3 * s, .08), .1 * s, _m('#1a1a20', .5))
    S.rs.box(P + V(0, .3 * s, 0), V(.5, .3, .45) * s, _m('#1d1d24', .5))

def door9(S, x, z, shake=0.0, t=0.0, col='#6a3a24'):
    dx = .04 * shake * math.sin(t * 60)
    S.rs.box(V(x - 1.15, 1.6, z), V(.12, 1.7, .25), _m('#3a2a1a', .4))
    S.rs.box(V(x + 1.15, 1.6, z), V(.12, 1.7, .25), _m('#3a2a1a', .4))
    S.rs.box(V(x, 3.35, z), V(1.27, .12, .25), _m('#3a2a1a', .4))
    S.rs.box(V(x + dx, 1.6, z), V(1.0, 1.6, .08), _m(col, .3))
    S.rs.ell(V(x + .75 + dx, 1.5, z + .1), V(.08, .08, .08), _m('#e8b84a', .8))
    plq = getimg('projplq', lambda: textimg(['PROJECTION'], (500, 120), '#ffe9b0', '#3a2a1a', '#1a1208', 70))
    S.box(V(x + dx, 2.75, z + .09), V(.7, .17, .01), None, '#ffffff', tex=world.img_tex, tp={'img': plq})

def movie_screen_img(kind='us', t=0.0):
    """what the cinema screen shows: our town / text"""
    if kind == 'swap':
        return screen_txt(['AT SUNRISE,', 'WE SWAP.'], size=(960, 540), bg='#06121a', fg='#bff4ff', fs=110)
    return None

def eyes2d(img, S, pos, yaw=0.0, h=2.62, sc_=1.0, k=1.0, sz=1.0, col=(240, 245, 255)):
    """glowing white eyes on a standing shadow figure (2D overlay at the projected eye spots)"""
    if k <= 0: return img
    R = Ry(yaw); P = np.asarray(pos, f32); im = img.copy()
    fwd = R @ V(0, 0, 1)
    camv = S.cam.pos - P; camv = camv / max(1e-6, np.linalg.norm(camv))
    if float(fwd @ camv) < .15: return img        # facing away: no eyes
    for sx in (-1, 1):
        try: x, y, d = proj(S, P + R @ (V(sx * .2, h, .58) * sc_))
        except Exception: continue
        r = max(2, int(95 * sz * sc_ / max(d, .5)))
        cv2.ellipse(im, (int(x), int(y)), (r, int(r * 1.3)), 0, 0, 360, col, -1, cv2.LINE_AA)
    glow = cv2.GaussianBlur(cv2.subtract(im, img), (0, 0), 7)
    res = cv2.add(im, (glow * .9).astype(np.uint8))
    return cv2.addWeighted(img, 1 - k, res, k, 0) if k < 1 else res
