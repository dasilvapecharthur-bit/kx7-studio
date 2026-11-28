"""Compte 2 — Origin Story — low-poly blocky characters, night city room, holographic UI panels."""
import sys, math, os, random
sys.path.insert(0, '/home/claude/c2e1')
from shadow import *
from gtalib import _m
import r3
import cvx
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
