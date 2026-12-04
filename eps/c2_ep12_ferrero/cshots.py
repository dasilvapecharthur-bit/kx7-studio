"""Origin Story ep11 — How was Pepsi created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e12')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import sets_v3 as V3
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e12/voice.wav'
TIM = json.load(open('/home/claude/c2e12/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e12/title_words.json'))
TITLE_W = ["HOW", "WAS", "FERRERO", "CREATED?"]
CUR = [0.0]
SH = {}
def shot(n):
    def d(f): SH[n] = f; return f
    return d
ORDER = sorted(SHT.items(), key=lambda x: x[1])
def nxt(n):
    i = [m for m, _ in ORDER].index(n)
    return ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
def wt(shot_name, word, nth=0, default=None):
    st = SHT[shot_name]; en = nxt(shot_name); c = 0
    for w in WORDS:
        if w['t0'] is not None and st - 1e-6 <= w['t0'] < en + .3 and word.lower() == w['w'].lower().strip("'.,!?\""):
            if c == nth: return w['t0'] - st
            c += 1
    if default is not None: return default
    raise KeyError((shot_name, word))
def Wd(n, w, d=0.0, nth=0): return wt(n, w, nth, default=d)
def T(n, w=None, nth=0): return SHT[n] + (wt(n, w, nth) if w else 0)

# ------------------------------------------------------------------ helpers
def mouth(amp=1.0):
    try: return ML.talk_mouth(CUR[0], amp=amp, path=VOICE)['mouth']
    except Exception: return 0.0
def blink(seed):
    try: return ML.blink_amount(CUR[0], seed)
    except Exception: return 0.0
def spring(dt, f=2.6, z=.38):
    return ML.spring(dt, f, z) if dt > 0 else 0.0
PB = [2.0]
def cam(u, *keys, pb=None):
    """eased path through camera keys (pos, tgt, fov) + constant handheld float -> camera never still.
    pb: pull-back factor (camera distance x pb along the view axis; default PB)"""
    n = len(keys) - 1
    if n == 0: p, g, f = keys[0]
    else:
        x = cl(u, 0, .99999) * n; i = int(x); k = ease(x - i) if n > 1 else (u * .25 + ease(u) * .75)
        a, b = keys[i], keys[i + 1]
        p = tuple(lerp(a[0][j], b[0][j], k) for j in range(3)); g = tuple(lerp(a[1][j], b[1][j], k) for j in range(3)); f = lerp(a[2], b[2], k)
    pb = PB[0] if pb is None else pb
    p = tuple(g[j] + (p[j] - g[j]) * pb for j in range(3))
    t = CUR[0]
    p = (p[0] + .025 * math.sin(t * .9) + .01 * math.sin(t * 2.3), p[1] + .018 * math.sin(t * 1.3), p[2] + .015 * math.sin(t * .7))
    return (p, g, f)
def orbit(c, dist, a0, a1, h, k, fov=38, ty=0.0, d1=None):
    """camera orbiting/dollying around point c: angle a (0 = front +z), height h above c"""
    a = lerp(a0, a1, k); d = lerp(dist, d1 if d1 is not None else dist, ease(k))
    return ((c[0] + math.sin(a) * d, c[1] + h, c[2] + math.cos(a) * d), (c[0], c[1] + ty, c[2]), fov)
def sub(lt, cuts):
    """cuts: local start times of sub-shots (first 0). -> (index, local time in sub, sub duration)"""
    i = 0
    for j, c in enumerate(cuts):
        if lt >= c: i = j
    st = cuts[i]; en = cuts[i + 1] if i + 1 < len(cuts) else CUR_TN[0]
    return i, lt - st, max(en - st, .05)
CUR_TN = [1.0]

FOUND = dict(chad=(-1.5, 0, .9), steve=(0, 0, 1.2), jawed=(1.5, 0, .9))
PH = {'chad': 0.0, 'steve': 1.1, 'jawed': 2.3, 'ceo': 3.1}
def guy(S, nm, pos=None, yaw=None, P=None, talk=False, ph=None, idle_amp=1.0, **kw):
    pos = pos or FOUND[nm]
    if yaw is None: yaw = {'chad': .25, 'steve': 0.0, 'jawed': -.25}.get(nm, 0.0)
    ph = PH.get(nm, 0) if ph is None else ph
    base = padd(P if P is not None else REST, idle(CUR[0], ph, idle_amp))
    mo = kw.pop('mouth', None)
    if mo is None: mo = mouth(1.25) if talk else 0.0
    bl = kw.pop('blink', None)
    if bl is None: bl = blink(sum(map(ord, nm)))
    return person(S, nm, pos, yaw, base, mouth=mo, blink=bl, **kw)
def head_pt(nm, pos=None, up=3.1):
    p = pos or FOUND[nm]; return (p[0], p[1] + up, p[2])
def HEAD(p, y=2.78): return (p[0], y, p[2])
def done(S, gfn=None, dof=None):
    img = out(S, gfn or SX.office_floor2(CUR[0]), dof=dof)
    return sat(img, 1.06)
def scene(c, env=None, roll=0.0, shake=0.0):
    return night_scene(c, env or NIGHT, roll=roll, shake=shake, lt=CUR[0])
def gest(t, keys, f=2.8, z=.4):
    """springy keyed poses [(t, pose)] (overshoot + settle)"""
    cur = keys[0][1]
    for tk, pk in keys[1:]:
        if t >= tk:
            k = spring(t - tk, f, z)
            cur = pmix(cur, pk, k)
    return cur
def walk_in(t, t0, t1, a, b):
    """position along a->b between t0..t1 with ease, + walk cycle pose while moving"""
    k = cl((t - t0) / max(t1 - t0, .01))
    p = tuple(lerp(a[i], b[i], ease(k)) for i in range(3))
    moving = 0 < k < 1
    return p, moving
def yaw_to(a, b): return math.atan2(b[0] - a[0], b[2] - a[2])
def flash(img, k, col=(255, 255, 255)):
    if k <= 0: return img
    return np.clip(img.astype(np.float32) * (1 - k) + np.array(col, np.float32) * k, 0, 255).astype(np.uint8)
def shakexy(img, amp, t):
    if amp < .5: return img
    dx = int(amp * math.sin(t * 91)); dy = int(amp * math.cos(t * 77))
    return np.roll(np.roll(img, dx, 1), dy, 0)

# ---- desk / props (set pieces of the existing office: desk centre (-2.2, -1.4), top y = 1.01)
DESK = (-2.45, 1.065, -1.9); MON = (-2.5, 1.62, -1.92)
MASCOT_FG = (-.9, 1.85, 4.05)   # head of the big mascot on the foreground desk (office2 fg_desk=True)
SEAT = (-2.4, 0, -.95)     # office2: left desk CRT (-2.5,-2.25), keyboard (-2.45,-1.65), chair (-2.4,0,-.95)
def chair(S, p, yaw=PI):
    R = Ry(yaw); P_ = V(*p)
    S.rs.pbox(P_ + V(0, .74, 0), V(.32, .05, .3), M('#1a1c26', .2), R)
    S.rs.pbox(P_ + R @ V(0, 1.15, -.3), V(.3, .38, .04), M('#1a1c26', .2), R)
    S.rs.pbox(P_ + V(0, .38, 0), V(.04, .34, .04), M('#3a3c48', .5), R)
    for a in range(5):
        Rr = Ry(a * 1.2566)
        S.rs.pbox(P_ + Rr @ V(0, .05, .2), V(.03, .03, .2), M('#3a3c48', .5), Rr)
SIT = pz(legL=(-1.45, -1.45), legR=(-1.45, -1.45), bob=-.6)
def sitp(P): return padd(P, dict(legL=(-1.45, -1.45), legR=(-1.45, -1.45), bob=-.6))
def typing(t):
    s = math.sin(t * 17); s2 = math.sin(t * 13 + 1)
    return pz(armL=(1.25 + .06 * s, .08, 1.0 + .1 * s), armR=(1.25 + .06 * s2, .08, 1.0 + .1 * s2), head=(.18, 0, 0), torso=(.1, 0))
_TEX = {}
def paint_tex(key, draw_fn, size=(640, 400), bg=(8, 14, 30), t=0.0, static=True):
    if static and key in _TEX: return _TEX[key]
    im = Image.new('RGBA', (size[0] * 2, size[1] * 2), bg + (255,))
    P = CL.Painter(im, size[0], size[1], t)
    draw_fn(P)
    a = np.asarray(im.resize(size, Image.LANCZOS), np.float32) / 255
    if static: _TEX[key] = a
    return a
def screen(S, c, half, R, tex, k=1.0):
    S.box(V(*c), V(*half), R, '#ffffff', tex=world.img_tex, tp={'img': tex}, emissive=k)
def monitor(S, tex, pos=MON, yaw=0.0, k=1.0):
    R = Ry(yaw); P_ = V(*pos)
    S.rs.pbox(P_, V(.66, .42, .03), M('#0c0d14', .6), R)
    screen(S, P_ + R @ V(0, 0, .035), (.62, .38, .005), R, tex, k)
    S.rs.pbox(P_ + R @ V(0, -.5, -.02), V(.05, .12, .04), M('#0c0d14', .5), R)
def bill(S, p, R, s=1.0):
    S.rs.pbox(V(*p), V(.16, .075, .004) * s, M('#7ec08a', .2), R)
    S.rs.pbox(V(*p) + R @ V(0, 0, .005 * s), V(.05, .05, .002) * s, M('#3a7a4a', .2), R)
    for sx in (-1, 1): S.rs.pbox(V(*p) + R @ V(sx * .12 * s, 0, .005 * s), V(.02, .03, .002) * s, M('#3a7a4a', .2), R)
def slice_(S, p, R):
    S.rs.cvx(V(*p), CL.cvx.hull([(-.12, 0, 0), (.12, 0, 0), (0, 0, .3), (-.12, .03, 0), (.12, .03, 0), (0, .03, .3)]), M('#f0b040', .2), R)
    S.rs.cvx(V(*p) + R @ V(0, .031, .05), CL.cvx.hull([(-.09, 0, 0), (.09, 0, 0), (0, 0, .2), (0, .006, .05)]), M('#d84a2a', .3), R)
    S.rs.pbox(V(*p) + R @ V(0, .02, -.01), V(.13, .03, .03), M('#c88a40', .2), R)
def pizza_box(S, p, n=3, yaw=0.0):
    for i in range(n):
        S.rs.pbox(V(p[0], p[1] + .045 + i * .09, p[2]), V(.3, .04, .3), M('#e8d2a0' if i % 2 == 0 else '#dcc490', .15), Ry(yaw + .15 * i))
    S.rs.pbox(V(p[0], p[1] + .045 + (n - 1) * .09 + .042, p[2]), V(.14, .003, .1), M('#d0402a', .2), Ry(yaw + .15 * (n - 1)))
def camcorder(S, p, R):
    S.rs.pbox(V(*p), V(.09, .1, .17), M('#202024', .5), R)
    S.rs.pbox(V(*p) + R @ V(0, 0, .2), V(.06, .06, .05), M('#40404a', .6), R)
    S.rs.pbox(V(*p) + R @ V(.1, .04, .04), V(.01, .06, .08), M('#3a8aff', .3, .8), R)
    S.rs.pbox(V(*p) + R @ V(-.05, .12, -.08), V(.025, .015, .025), M('#ff2020', .3, 1.0 if (CUR[0] * 2) % 1 < .6 else .1), R)

# ---- panel painters (reference look)
def heart(P, cx, cy, r, col):
    P.ell((cx - r, cy - r * .9, cx, cy + r * .1), fill=col); P.ell((cx, cy - r * .9, cx + r, cy + r * .1), fill=col)
    P.poly([(cx - r * .97, cy - r * .25), (cx + r * .97, cy - r * .25), (cx, cy + r * 1.05)], fill=col)
def playbtn(P, cx, cy, w, col=(255, 40, 50)):
    h = w * .7
    P.rr((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h * .28, fill=col + (255,))
    P.poly([(cx - w * .12, cy - h * .25), (cx - w * .12, cy + h * .25), (cx + w * .2, cy)], fill=(255, 255, 255, 255))
def pan_big(head, big, sub=None, col=CYAN, bcol=WHT, right=None, rcol=None, bsz=64, unit=None, ucol=None, rows=()):
    def f(P):
        P.header(head, col, right, rcol)
        y = 58 + (P.h - 58 - 34 * len(rows) - (26 if sub else 0)) / 2
        if unit:
            tw = P.tlen(big, bsz); uw = P.tlen(unit, bsz * .38)
            x = P.w / 2 - (tw + 10 + uw) / 2
            P.text(x, y, big, bsz, bcol, 'lm'); P.text(x + tw + 10, y + bsz * .16, unit, bsz * .38, ucol or col, 'lm')
        else:
            P.big(P.w / 2, y, big, bsz, bcol)
        if sub: P.text(P.w / 2, y + bsz * .62 + 6, sub, 15, (190, 210, 240), 'mm', 'semi')
        for i, r in enumerate(rows):
            P.row(P.h - 20 - 34 * (len(rows) - i), *r)
    return f
def pan_rows(head, rows, col=CYAN, right=None, rcol=None, foot=None):
    def f(P):
        P.header(head, col, right, rcol)
        for i, r in enumerate(rows): P.row(54 + i * 38, *r)
        if foot: foot(P)
    return f



PH.update(dick=.4, mac=1.7, ray=2.6, carhop=3.3, cook1=.9, cook2=2.0, dad50=1.3, kid50=.7, mom50=2.2)
def pv(base, **kw):
    d = dict(base); d.update(kw); return d
def A(t, keys, lag=.07, f=2.8, z=.4):
    """expressive gesture: anticipation + spring + follow-through"""
    return follow(lambda u: gesta(u, keys, f, z), t, lag)
def ccu(p, k, side=.3, y=2.8, d0=2.9, d1=2.5, pb=2.0, fov=36, ty=.3):
    return cam(k, orbit(HEAD(p, y), d0, side, side * .4, .1, 0, fov, ty), orbit(HEAD(p, y), d1, side * .4, side * .1, .05, 1, fov - 2, ty + .02), pb=pb)
def grey(img, k=.75):
    g = img.astype(np.float32).mean(2, keepdims=True)
    return np.clip(img * (1 - k) + g * k * np.array([1.0, 1.0, 1.05]), 0, 255).astype(np.uint8)
def in_hand(h, side='r', off=(0, -.08, .05)):
    return tuple(h['hand_' + side] + h['R_' + side] @ V(*off)), h['R_' + side]
def xmark(P, x, y, s, col=RED, k=1.0):
    if k <= 0: return
    P.line([(x - s, y - s), (x - s + 2 * s * cl(k * 2), y - s + 2 * s * cl(k * 2))], col + (255,), s * .3)
    if k > .5: P.line([(x + s, y - s), (x + s - 2 * s * cl(k * 2 - 1), y - s + 2 * s * cl(k * 2 - 1))], col + (255,), s * .3)
def counter(v0, v1, st, dur, fmt='{:,.0f}'):
    return fmt.format(lerp(v0, v1, eout(st / dur)))

import sets_v4 as V4
import interact as I
import r3
import pepsi_sets as C
import choc_sets as CH
from sets_c2 import box as sbox, tbox as stbox, timg as stimg, nc as snc
from light3 import add_light as _al
def hprop(*a, **k): pass
def sparkle(img, S, p, st, n=6):
    """2D star glints around a 3D point (big moments)"""
    if st < 0 or st > .9: return img
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, dd = CL.projp(S, V(*p))
    if dd <= 0: return img
    for j in range(n):
        a = j * 2 * PI / n + st * 2; r = 40 + 160 * eout(st / .9)
        x = x0 + r * math.cos(a); y = y0 + r * math.sin(a); s = 18 * (1 - st / .9)
        d.polygon([(x, y - s), (x + s * .3, y), (x, y + s), (x - s * .3, y)], fill=(255, 250, 200, 230)); d.polygon([(x - s, y), (x, y + s * .3), (x + s, y), (x, y - s * .3)], fill=(255, 250, 200, 230))
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
def _pxu(S, p):
    """screen pos + pixels per world unit at 3D point p"""
    x0, y0, d = CL.projp(S, V(*p)); x1, y1, d1 = CL.projp(S, V(p[0], p[1] + .5, p[2]))
    return x0, y0, d, abs(y1 - y0) * 2
def _drop(d, x, y, r, col=(150, 210, 255, 235)):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col); d.polygon([(x - r * .85, y - r * .4), (x + r * .85, y - r * .4), (x, y - r * 2.3)], fill=col)
    d.ellipse((x - r * .45, y - r * .5, x - r * .05, y - r * .1), fill=(255, 255, 255, 230))
def sweat(img, S, head, t, side=1, n=2):
    """cartoon sweat drops sliding down beside the head (nervous)"""
    x0, y0, d, u = _pxu(S, head)
    if d <= 0: return img
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    for j in range(n):
        ph = (t * 1.1 + j * .5) % 1.0
        x = x0 + side * u * (.42 + .1 * j); y = y0 - u * (.25 - .1 * j) + u * .35 * ph
        r = u * (.05 + .015 * j) * (1 - .3 * ph)
        a = int(235 * (1 - ph ** 3))
        _drop(dr, x, y, r, (150, 210, 255, a))
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
def tears(img, S, head, t, yaw=0.0):
    """laughing tears squirting from both eyes"""
    x0, y0, d, u = _pxu(S, head)
    if d <= 0: return img
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    for sx in (-1, 1):
        for j in range(5):
            ph = (t * 1.8 + j / 5) % 1.0
            x = x0 + sx * u * (.18 + .55 * ph); y = y0 - u * .02 - u * .35 * ph + u * .9 * ph * ph
            _drop(dr, x, y, u * .045 * (1 - .4 * ph), (140, 205, 255, int(240 * (1 - ph))))
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
def datehit(img, txt, st, y=.33, col=None, dur=1.1):
    """kinetic typography: a huge date SLAMS in (scale overshoot + shake), holds, then flies up and fades"""
    if st < 0 or st > dur: return img
    col = col or YEL
    k = cl(st / .14); s = 2.4 - 1.4 * back(k, 2.2) if k < 1 else 1.0
    out_ = cl((st - dur + .25) / .25); s *= 1 + .3 * out_
    a = 1 - out_
    H, W = img.shape[:2]
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    fb = 170
    while fnt(fb, 'black').getlength(txt) > 640: fb -= 8
    fz = int(fb * s); f = fnt(fz, 'black'); cx = W / 2; cy = y * H - 60 * out_
    d.text((cx + 8, cy + 12), txt, font=f, fill=(0, 0, 0, int(150 * a)), anchor='mm', stroke_width=fz // 12, stroke_fill=(0, 0, 0, int(150 * a)))
    d.text((cx, cy), txt, font=f, fill=col + (int(255 * a),), anchor='mm', stroke_width=fz // 12, stroke_fill=(10, 12, 30, int(255 * a)))
    gl = lay.filter(ImageFilter.GaussianBlur(14)); ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(col, np.float32); ga[..., 3] *= .6
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8))); pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if st < .45: img = shakexy(img, 14 * math.exp(-max(st - .1, 0) * 9), st)
    return img
def burst(img, cx, cy, st, col=(255, 240, 180), n=18, dur=.5, r0=60, r1=520):
    """2D impact lines radiating from (cx, cy) in pixels (punchlines, big reveals)"""
    if st < 0 or st > dur: return img
    k = st / dur
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for j in range(n):
        a = j * 2 * PI / n + (j % 3) * .07
        ra = r0 + (r1 - r0) * eout(k) * (.7 + .3 * ((j * 7) % 5) / 4); rb = ra + 90 * (1 - k) + 30
        w = 7 * (1 - k) + 2
        d.line([(cx + ra * math.cos(a), cy + ra * math.sin(a)), (cx + rb * math.cos(a), cy + rb * math.sin(a))], fill=col + (int(255 * (1 - k)),), width=int(w))
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
def crashzoom(img, k, cx=.5, cy=.42, amt=.35):
    """2D snap zoom toward (cx, cy) (fraction of frame), k 0..1"""
    if k <= 0: return img
    H, W = img.shape[:2]; s = 1 + amt * k
    M_ = np.float32([[s, 0, (1 - s) * cx * W], [0, s, (1 - s) * cy * H]])
    return cv2.warpAffine(img, M_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def vign(img, k=.5):
    H, W = img.shape[:2]; y, x = np.ogrid[:H, :W]
    r = ((x - W / 2) / (W * .6)) ** 2 + ((y - H * .45) / (H * .6)) ** 2
    m = np.clip(1 - k * r, 0, 1)[..., None]
    return (img * m).astype(np.uint8)
# ---- streaming UI (2007 "Watch Now") drawn in vector so any zoom stays crisp: UI coords 1920 x 1080
def mid(k, p, side=0.0, dist=5.6, h=2.7, fov=40, ty=2.35):
    a = ((p[0] + side - .5, h + .25, p[2] + dist), (p[0], ty - .05, p[2]), fov + 2)
    b = ((p[0] + side + .4, h, p[2] + dist - 1.0), (p[0], ty, p[2]), fov)
    return cam(k, a, b, pb=1.0)
def two(k, dist=7.2, side=0.0, h=2.8, fov=42, z=.5, x=0.0):
    return cam(k, ((x + side - .8, h + .3, z + dist), (x, 2.3, z), fov + 2), ((x + side + .6, h, z + dist - 1.2), (x, 2.4, z), fov), pb=1.0)
# ================================================================== ep12 Ferrero: cast, wrappers + helpers
import ferrero_sets as F
PM.CAST.update({
 'michele70': dict(skin='#ecc09c', hair='#8a8680', top='#2a2e3a', pants='#22252e', shoes='#141418', glasses=True, hairstyle='slick', beard=None, tie='#1e2a5a', tuck=True, h=1.02, w=1.02, jaw=1.04, seed=613),
 'gio2':      dict(skin='#e8bc98', hair='#2a2420', top='#4a4e58', pants='#2a2c34', shoes='#141418', glasses=True, hairstyle='wavy', beard='stubble', bcol='#5a524a', tie='#8a1a2a', tuck=True, h=1.04, w=1.0, jaw=1.06, seed=614),
 'exec12':    dict(skin='#f0c8a8', hair='#c8a060', top='#1e2a4a', pants='#1e2a4a', shoes='#101014', glasses=False, hairstyle='wavy', beard=None, tie='#3a7ad8', tuck=True, h=1.0, w=1.0, jaw=1.04, seed=615),
 'kidf1':     dict(skin='#f0c8a4', hair='#6a3a1e', top='#e8a030', pants='#3a4a7a', shoes='#e8e8ea', glasses=False, hairstyle='long', beard=None, detail='crew', h=.78, w=.84, jaw=.86, seed=616),
 'kidf2':     dict(skin='#c89070', hair='#1a1410', top='#3a8ad8', pants='#4a3a2a', shoes='#d8282a', glasses=False, hairstyle='curly', beard=None, detail='crew', pattern='stripes', pcol='#f4f0e4', h=.8, w=.86, jaw=.88, seed=617),
 'rep1':      dict(skin='#e4b494', hair='#3a2a1e', top='#b89a6a', pants='#3a3436', shoes='#2a1a12', glasses=True, hairstyle='slick', beard=None, detail='zip', h=1.0, w=1.0, jaw=1.0, seed=618),
 'rep2':      dict(skin='#a8704e', hair='#1a1410', top='#6a2a3a', pants='#2a2a34', shoes='#1a1410', glasses=False, hairstyle='long', beard=None, detail='zip', h=.96, w=.94, jaw=.94, seed=619),
 'wkf1':      dict(skin='#e8b898', hair='#3a2a1e', top='#f4f2ec', pants='#e8e6e0', shoes='#3a3a40', glasses=False, hairstyle='wavy', beard=None, detail='crew', hat='toque', hatcol='#f6f4ee', h=.98, w=1.0, jaw=1.0, seed=620),
 'wkf2':      dict(skin='#c89070', hair='#1a1410', top='#f4f2ec', pants='#e8e6e0', shoes='#3a3a40', glasses=False, hairstyle='curly', beard='stubble', bcol='#1a1410', detail='crew', hat='toque', hatcol='#f6f4ee', h=1.02, w=1.04, jaw=1.04, seed=621),
 'cust12':    dict(skin='#e8b898', hair='#5a4a3a', top='#2a3a5a', pants='#2a3a5a', shoes='#101014', glasses=False, hairstyle='slick', beard='full', bcol='#5a4a3a', tie='#1a1a22', tuck=True, belly=1.2, h=1.04, w=1.08, jaw=1.08, seed=622),
})
PM.CAST['pietro']['top'] = '#ddd4c4'
PH.update(pietro=.3, giovanni=1.2, michele=2.1, michele70=.7, gio2=1.9, exec12=2.6, kidf1=.5, kidf2=1.4, rep1=2.2, rep2=.9, wkf1=2.8, wkf2=1.6, cust12=.2)
FRD = (220, 40, 46); GLD = (240, 190, 60)
def AL(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); F.alba46(S, lt); return S
def ald(S, dof=None): return done(S, F.alba_ground(), dof)
def PL(c, lt, prod='mix', shake=0.0):
    S = V4.scene_int(c, lt, shake); F.plant(S, lt, prod); return S
def pld(S, dof=None): return done(S, F.plant_ground(), dof)
def KR(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); F.kidroom(S, lt); return S
def krd(S, dof=None): return done(S, F.kid_ground(), dof)
def GR(c, lt, shake=0.0):
    S = V3.scene_v3(c, CL.NIGHT, shake=shake, lt=lt); night_light(S); F.grotto(S, lt); return S
def grd(S, dof=None): return done(S, F.grotto_ground(), dof)
def OF(c, lt, era='70', shake=0.0):
    S = V4.scene_int(c, lt, shake); F.office12(S, lt, era); return S
def ofd(S, dof=None): return done(S, F.office_ground(), dof)
def SH_(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); CH.shop(S, lt); return S
def shd(S, dof=None): return done(S, CH.shop_ground(), dof)
def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def pin(S, h, side, kind, s=1.4):
    p = hand(h, side, (0, 0, .07))
    if kind == 'jar': F.njar(S, (p[0], p[1] - .2 * s, p[2]), s)
    elif kind == 'rocher': F.rocher(S, (p[0], p[1] - .09 * s, p[2]), s)
    elif kind == 'egg': F.kegg(S, (p[0], p[1] - .1 * s, p[2]), s)
    elif kind == 'tictac': F.tictac(S, (p[0], p[1] - .1 * s, p[2]), s)
    elif kind == 'kbar': F.kbar(S, (p[0], p[1] - .03 * s, p[2]), s * .6, Ry(.4))
    elif kind == 'capsule': F.capsule(S, (p[0], p[1] - .06 * s, p[2]), s)
    elif kind == 'toy': F.toy(S, (p[0], p[1] - .03 * s, p[2]), s)
    elif kind == 'nut': F.hazelnut(S, (p[0], p[1] - .06 * s, p[2]), s)
    elif kind == 'candle':
        S.rs.cvx(V(p[0], p[1] + .05, p[2]), _cyl(.035, .36, 8), M('#f6f0e0', .2))
        S.rs.ell(V(p[0], p[1] + .3, p[2]), V(.025, .05, .025), M('#ffd060', .1, 1.8)); add_light(S, (p[0], p[1] + .4, p[2] + .3), '#ffb050', .6, 2.0)
    elif kind == 'mic':
        S.rs.cap(V(p[0], p[1] - .05, p[2]), V(p[0], p[1] + .22, p[2] + .06), .025, M('#1a1a1e', .5))
        S.rs.ell(V(p[0], p[1] + .27, p[2] + .07), V(.055, .055, .055), M('#3a3a40', .6))
from sets_v3 import _cyl
_ob = CL.Painter.big
def _big(s_, x, y, txt, sz=64, col=WHT, anchor='mm', glow=None):
    while sz > 14 and s_.tlen(txt, sz) > s_.w - 40: sz -= 2
    return _ob(s_, x, y, txt, sz, col, anchor, glow)
CL.Painter.big = _big
def hcam(k, nm, pos, yaw, P, side='r', off=(.5, .3, 2.1), fov=30, dy=-.08):
    h = I.hand_at(nm, P, side, pos, yaw); h = (float(h[0]), float(h[1]) + dy, float(h[2]))
    a = tuple(h[j] + off[j] for j in range(3)); b = tuple(h[j] + off[j] * .82 for j in range(3))
    return cam(k, (a, h, fov + 3), (b, h, fov), pb=1.0)
def hold2(nm, pos, yaw, y=1.3, fwd=.42, sp=.13, base=None):
    P = base or pz(handR='grab', handL='grab', head=(.3, 0, 0))
    R_ = Ry(yaw); c_ = np.asarray(pos, np.float32) + R_ @ V(0, y, fwd)
    P = I.reach(nm, pos, yaw, P, 'r', tuple(c_ + R_ @ V(-sp, 0, 0))); P = I.reach(nm, pos, yaw, P, 'l', tuple(c_ + R_ @ V(sp, 0, 0)))
    return P
def ST(P, st): return padd(P, I.settle(st, 0))
HOLDB = pz(armR=(2.3, .2, .5), handR='grab', head=(-.15, .1, 0), armL=(.4, .3, .6), handL='open')
FRONTB = pz(armR=(1.3, .1, 1.0), handR='grab', head=(.05, 0, 0))
FRONT2 = pz(armR=(1.0, .15, 1.25), handR='grab', armL=(1.0, -.15, 1.25), handL='grab', head=(.25, 0, 0))
BEN = (1.6, 0, -3.15); POT = (-1.9, 1.62, -2.5)

# ================================================================== s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.6, 3.2, 8.0), (.6, 2.6, -1), 40), ((-.2, 2.9, 6.6), (.6, 2.6, -1), 36), pb=1.0)
    S = PL(c, lt, 'rocher')
    T2 = TITLE_T[2]; T3 = TITLE_T[3]
    h = guy(S, 'michele70', (-.7, 0, .4), .3, P=A(lt, [(0, FRONTB), (T2, HOLDB)]), expr='excited' if lt > T2 else 'happy')
    pin(S, h, 'r', 'rocher', 2.2)
    h2 = guy(S, 'kidf2', (1.3, 0, .2), -.3, P=A(lt, [(0, REST), (T3, pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.1, .5, 1.4), handL='open'))]), expr='shock' if lt > T3 else 'happy')
    pin(S, h2, 'r', 'egg', 1.6)
    img = pld(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 104, 470), ('WAS', WHT, 104, 590), ('FERRERO', GLD, 132, 730), ('CREATED?', WHT, 96, 870)]
    shake = 0.0; fl = 0.0; chroma = 0.0
    for i, (txt, col, sz, y) in enumerate(spec):
        t0 = TITLE_T[i]
        if lt < t0 - .02: continue
        k = (lt - t0 + .02) / .16
        s = 2.6 - 1.6 * back(min(k, 1), 2.4) if k < 1 else 1.0 + .015 * math.sin(lt * 7 + i)
        dt = lt - t0 - .1
        if 0 < dt < .5:
            shake = max(shake, 16 * math.exp(-dt * 10) * (1.5 if i == 2 else 1)); chroma = max(chroma, 10 * math.exp(-dt * 12))
        if -0.02 < lt - t0 < .12: fl = max(fl, .55 * (1 - (lt - t0 + .02) / .14))
        fz = int(sz * s)
        while fnt(fz, 'black').getlength(txt) > 680: fz -= 4
        f = fnt(fz, 'black'); st_ = max(7, fz // 12)
        d.text((366, y + 10), txt, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 160))
        d.text((360, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st_, stroke_fill=(8, 12, 32, 255) if col != GLD else (60, 30, 10, 255))
    gl = lay.filter(ImageFilter.GaussianBlur(16))
    ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(GLD, np.float32); ga[..., 3] *= .55
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8)))
    pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if chroma > .5:
        c_ = int(chroma)
        img = np.dstack([np.roll(img[..., 0], c_, 1), img[..., 1], np.roll(img[..., 2], -c_, 1)])
    img = shakexy(img, shake, lt)
    img = flash(img, fl)
    if lt < .05: img = (img.astype(np.float32) * (lt / .05)).astype(np.uint8)
    if lt > T3 + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 12', YEL)], y=.73, k=(lt - T3 - .25) / .3)
    return img

# ================================================================== s01 one little chocolate shop -> giant candy empire
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'into', 3.0) - .12
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 5.6, 12.0), (.6, 2.6, -2.5), 50), ((0, 3.4, 7.6), (1.0, 2.4, -2.5), 42), pb=1.0)
        S = AL(c, lt)
        P = I.reach('pietro', BEN, 0.0, pz(handR='grab', head=(.3, 0, 0), torso=(.15, 0)), 'r', (1.95, 1.40, -2.3))
        h = guy(S, 'pietro', BEN, 0.0, P=ST(P, st), expr='happy', look=(0, -.5))
        pin(S, h, 'r', 'nut', 1.6)
        img = ald(S)
        img = chips(img, [('THE FERRERO FAMILY', YEL), ('ITALY', GRN)], k=st / .3)
        return holo(img, S, (1.4, 4.9, -1.2), pan_big('IT STARTED AS', 'ONE LITTLE SHOP', None, ORG, WHT, 'SMALL', ORG, 54), (460, 130), k=(st - .3) / .3, col=ORG)
    c = two(k, 10.0, .3, 3.0, 46, .3, .3); S = PL(c, lt, 'mix')
    for nm, pp, yy, P in I.group_jump(['wkf1', 'michele70', 'wkf2'], (.3, 0, .3), st, .3):
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (.3, 0, -1.0), st, .35)
    img = pld(S)
    return holo(img, S, (.3, 5.0, .3), pan_big('NOW', 'CANDY EMPIRE', 'Nutella · Kinder · Rocher', GRN, YEL, 'HUGE', GRN, 60), (480, 140), k=(st - .2) / .25, col=GRN, top=30)

# ================================================================== s02 1946 Alba, Italy. Pastry maker Pietro Ferrero starts a tiny sweets factory
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'pastry', 2.6) - .12; t2 = Wd('s02', 'starts', 4.2) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((5.5, 4.2, 9.5), (-1.0, 3.6, -5.0), 48), ((3.0, 3.6, 7.0), (-1.0, 3.8, -5.4), 44), pb=1.0)
        S = AL(c, lt)
        p, y, P = I.walk(st, .1, sd * .9, (3.6, 0, 1.6), (-.6, 0, -1.0), -.5)
        guy(S, 'pietro', p, y, P=P, expr='happy')
        img = ald(S)
        img = datehit(img, '1946', st - .05, .3, YEL, 1.5)
        return chips(img, [('ALBA', CYAN), ('ITALY', GRN)], k=(st - .3) / .3)
    if i == 1:
        a = lt * 5.0
        c = mid(k, (-1.45, 0, -1.95), -.7, 7.2, 3.3, 42, 2.0); S = AL(c, lt)
        P = I.reach('pietro', (-1.0, 0, -1.4), -.5, pz(handR='grab', handL='open', head=(.3, 0, 0), torso=(.2, 0), armL=(.8, .4, .9)), 'r', (-1.75 + .06 * math.cos(a), 1.78, -2.45 + .06 * math.sin(a)))
        h = guy(S, 'pietro', (-1.0, 0, -1.4), -.5, P=P, expr='determined', look=(-.3, -.5))
        I.prop_in_hand(S, h, 'r', 'spoon', '#8a5a34', .6)
        img = ald(S, dof=(5.0, .05))
        return holo(img, S, (-1.0, 4.4, -1.4), pan_big('PASTRY MAKER', 'PIETRO FERRERO', 'Alba, Piedmont', CYAN, WHT, 'CHEF', ORG, 46), (480, 140), k=st / .2)
    P = I.reach('pietro', BEN, 0.0, pz(handR='grab', handL='open', armL=(.4, .3, .6), head=(.4, 0, 0), torso=(.25, 0)), 'r', (1.95, 1.40, -2.35))
    c = mid(k, BEN, .7, 6.2, 3.0, 40, 1.9); S = AL(c, lt)
    h = guy(S, 'pietro', BEN, 0.0, P=P, expr='happy', look=(0, -.6))
    pin(S, h, 'r', 'nut', 1.6)
    img = ald(S, dof=(2.2, .06))
    return holo(img, S, None, pan_big('A TINY', 'SWEETS FACTORY', 'hazelnuts from the hills', ORG, YEL, '1946', YEL, 52), (460, 130), k=st / .2, col=ORG, beam=False)

# ================================================================== s03 Pietro dies 3 years later. brother Giovanni, then son Michele take over
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'his', 2.2) - .15; t2 = Wd('s03', 'then', 3.4) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.0, .2, 3.0, 42, -.2, .2); S = AL(c, lt)
        guy(S, 'michele', (-.6, 0, -.2), .1, P=I.kneel_sad(lt), expr='sad')
        P = I.reach('giovanni', (.45, 0, -.15), -.5, pz(head=(.3, 0, 0), handL='open'), 'r', (-.30, 1.62, .16))
        guy(S, 'giovanni', (.45, 0, -.15), -.5, P=P, expr='sad')
        img = ald(S)
        img = grey(img, .55)
        return holo(img, S, (.2, 4.4, -.3), pan_big('1949', 'PIETRO DIES', 'only 3 years later', CYAN, WHT, 'SAD', RED, 60), (440, 130), k=st / .25)
    if i == 1:
        c = ccu((.5, 0, .2), k, -.3, ty=.33); S = AL(c, lt)
        h = guy(S, 'giovanni', (.5, 0, .2), -.1, P=ST(A(st, [(0, REST), (.15, pz(armR=(1.6, .2, 1.4), handR='open', armL=(.5, .3, .6), head=(0, .1, 0)))]), st), expr='determined', talk=True)
        img = ald(S, dof=(2.8, .06))
        return holo(img, S, (.5, 4.2, .2), pan_big('HIS BROTHER', 'GIOVANNI', 'sells the sweets', CYAN, WHT, '1949', YEL, 60), (440, 130), k=st / .2)
    c = cam(k, ((-.6, 3.2, 6.6), (.2, 2.3, -.2), 42), ((.6, 3.0, 5.6), (.2, 2.4, -.2), 38), pb=1.0)
    S = AL(c, lt)
    for nm, pp, yy, P in I.handshake('giovanni', 'michele', (.2, 0, -.2), st):
        guy(S, nm, pp, yy, P=P, expr='happy' if nm == 'giovanni' else 'determined')
    img = ald(S)
    def pan(Pn):
        Pn.header('WHO RUNS FERRERO', CYAN, 'FAMILY', YEL)
        Pn.row(56, '1946', 'PIETRO', WHT); Pn.row(92, '1949', 'GIOVANNI (brother)', CYAN)
        if st > .3: Pn.row(128, '1957', 'MICHELE (son)', YEL)
    return holo(img, S, (.2, 4.7, -.2), pan, (460, 170), k=st / .2, top=30)

# ================================================================== s04 In 64 Michele launches Nutella. Huge hit! But he wants more.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'nutella', 2.0) - .25; t2 = Wd('s04', 'huge', 2.9) - .1; t3 = Wd('s04', 'but', 3.8) - .1
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.4, 9.5), (0, 4.6, -4.5), 50), ((0, 4.2, 7.8), (-.2, 3.8, -4.5), 46), pb=1.0)
        S = PL(c, lt, 'nutella')
        guy(S, 'michele', (-.6, 0, .3), .2, P=ST(A(st, [(0, REST), (.25, pz(armR=(2.3, .1, .5), handR='point', head=(-.4, .1, 0)))]), st), expr='excited')
        img = pld(S)
        return datehit(img, '1964', st - .05, .42, YEL, 1.4)
    if i == 1:
        c = ccu((-.6, 0, .3), k, .25, ty=.35); S = PL(c, lt, 'nutella')
        h = guy(S, 'michele', (-.6, 0, .3), .2, P=ST(pz(armR=(1.9, .1, .9), handR='grab', head=(-.1, .1, 0), armL=(.6, .3, .8), handL='open'), st), expr='excited', talk=True); pin(S, h, 'r', 'jar', 1.5)
        img = pld(S, dof=(2.7, .06))
        img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
        return holo(img, S, (-.6, 4.3, .3), pan_big('MICHELE LAUNCHES', 'NUTELLA', None, RED, WHT, 'NEW', GRN, 70), (460, 120), k=st / .2, col=RED)
    if i == 2:
        c = mid(k, (.4, 0, -.2), -.2, 6.8, 2.9, 44, 2.4); S = PL(c, lt, 'nutella')
        for nm, pp, yy, P in I.high_five('michele', 'wkf1', (.4, 0, -.2), st, .3):
            h = guy(S, nm, pp, yy, P=P, expr='laugh')
            if nm == 'michele': pin(S, h, 'l', 'jar', 1.3)
        img = pld(S)
        img = I.high_five_flash(img, st, .3)
        return holo(img, S, (.4, 4.7, -.2), pan_big('RESULT', 'HUGE HIT!', 'jars everywhere', GRN, GRN, 'WIN', GRN, 68), (440, 130), k=(st - .15) / .2, col=GRN)
    c = ccu((-.6, 0, .3), k, -.3, ty=.35); S = PL(c, lt, 'nutella')
    P = I.reach('michele', (-.6, 0, .3), .2, pz(handR='fist', head=(0, .2, .15), armL=(1.0, .2, 1.2), handL='grab'), 'r', (-.52, 2.72, .52))
    h = guy(S, 'michele', (-.6, 0, .3), .2, P=P, expr='think', look=(.5, .4))
    pin(S, h, 'l', 'jar', 1.3)
    img = pld(S, dof=(2.7, .06))
    return bubble(img, S, (-.6, 3.5, .3), 'MORE...', k=st / .2, col=YEL, sz=40)

# ================================================================== s05 1968 Kinder chocolate: extra milk, for kids. Kinder = children in German
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'bars', 2.5) - .12; t2 = Wd('s05', 'kids', 4.4) - .3; t3 = Wd('s05', 'kinder', 5.0, 1) - .12
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-3.0, 3.2, 3.2), (.6, 2.0, -2.1), 42), ((.2, 3.0, 4.6), (1.0, 1.8, -2.2), 40), pb=1.0)
        S = PL(c, lt, 'kinder')
        h = guy(S, 'wkf2', (1.2, 0, -2.85), 0.0, P=I.reach('wkf2', (1.2, 0, -2.85), 0.0, pz(handR='grab', head=(.35, 0, 0), torso=(.25, 0)), 'r', (1.35, 1.36, -2.15)), expr='happy', look=(0, -.6)); pin(S, h, 'r', 'kbar', 1.0)
        img = pld(S, dof=(3.0, .05))
        img = datehit(img, '1968', st - .05, .62, YEL, 1.5)
        return chips(img, [('KINDER', ORG), ('CHOCOLATE', CYAN)], k=(st - .3) / .3)
    if i == 1:
        P0 = pz(armR=(1.05, .1, 1.4), handR='grab', head=(.2, 0, 0))
        c = ccu((0, 0, -1.2), k, .3, y=2.45, ty=-.05); S = PL(c, lt, 'kinder')
        h = guy(S, 'michele', (0, 0, -1.2), 0.0, P=ST(P0, st), expr='happy', look=(0, -.4))
        pin(S, h, 'r', 'kbar', 1.7)
        img = pld(S, dof=(1.6, .06))
        def pan(Pn):
            Pn.header('KINDER BAR', ORG, '1968', YEL)
            Pn.row(56, 'EXTRA MILK', 'more than usual', WHT)
            if st > .5: Pn.row(92, 'MADE FOR', 'KIDS', GRN)
        return holo(img, S, None, pan, (440, 140), k=st / .2, col=ORG, beam=False)
    if i == 2:
        c = two(k, 8.4, 0, 2.6, 44, .3, -.35); S = PL(c, lt, 'kinder')
        h = guy(S, 'michele', (-1.3, 0, -.2), .5, P=ST(A(st, [(0, REST), (.1, pz(armR=(1.3, .3, 1.2), handR='grab', head=(.1, .3, 0)))]), st), expr='happy'); pin(S, h, 'r', 'kbar', 1.6)
        h2 = guy(S, 'kidf1', (.6, 0, .2), -.6, P=ST(A(st, [(0, REST), (.25, pz(armL=(1.4, -.2, 1.3), handL='grab', armR=(2.4, .4, .6), handR='open'))]), st), expr='excited')
        pin(S, h2, 'l', 'kbar', 1.4)
        img = pld(S)
        return bubble(img, S, (.6, 2.9, .2), 'YUM!', k=(st - .25) / .2, col=PINK, sz=40)
    c = ccu((.6, 0, .2), k, .2, y=2.3, ty=.3); S = PL(c, lt, 'kinder')
    h2 = guy(S, 'kidf1', (.6, 0, .2), -.2, P=ST(pz(armL=(.9, -.1, 1.0), handL='grab', armR=(1.0, .3, 1.2), handR='open'), st), expr='laugh', talk=True)
    pin(S, h2, 'l', 'kbar', 1.4)
    img = pld(S, dof=(2.6, .06))
    return holo(img, S, (.6, 3.4, .2), pan_big('IN GERMAN', 'KINDER = CHILDREN', None, CYAN, YEL, 'DE', ORG, 50), (480, 120), k=st / .2)

# ================================================================== s06 One year later: Tic Tac. A tiny mint in a tiny box.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'tic', 1.0) - .15; t2 = Wd('s06', 'a', 1.9) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((2.4, 3.6, 7.0), (0, 2.0, -2.1), 44), ((-.4, 3.0, 4.8), (-1.0, 1.8, -2.2), 40), pb=1.0)
        S = PL(c, lt, 'tictac')
        h = guy(S, 'wkf1', (-1.2, 0, -2.85), 0.0, P=I.reach('wkf1', (-1.2, 0, -2.85), 0.0, pz(handR='grab', head=(.3, 0, 0), torso=(.25, 0)), 'r', (-1.05, 1.38, -2.15)), expr='happy', look=(0, -.6)); pin(S, h, 'r', 'tictac', 1.2)
        img = pld(S)
        return datehit(img, '1969', st - .05, .62, YEL, 1.0)
    if i == 1:
        c = ccu((0, 0, .3), k, .3, ty=.35); S = PL(c, lt, 'tictac')
        sh = .06 * math.sin(st * 30) * (st < .6)
        h = guy(S, 'michele', (0, 0, .3), 0.0, P=ST(pz(armR=(1.9 + sh, .1, .9), handR='grab', head=(-.1, .1, 0), armL=(.6, .3, .8), handL='open'), st), expr='excited', talk=True)
        pin(S, h, 'r', 'tictac', 2.0)
        img = pld(S, dof=(2.7, .06))
        img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
        return holo(img, S, (0, 4.3, .3), pan_big('1969', 'TIC TAC', None, GRN, WHT, 'MINT', GRN, 80), (420, 120), k=st / .2, col=GRN)
    P0 = pz(armR=(1.45, .05, 1.1), handR='grab', head=(.25, 0, 0))
    c = ccu((0, 0, -1.4), k, .3, y=2.45, ty=.2); S = PL(c, lt, 'tictac')
    h = guy(S, 'michele', (0, 0, -1.4), 0.0, P=ST(P0, st), expr='happy', look=(0, -.5))
    pin(S, h, 'r', 'tictac', 2.0)
    img = pld(S, dof=(2.0, .06))
    return holo(img, S, None, pan_big('TINY MINT', 'TINY BOX', 'fits in a pocket', GRN, YEL, 'MINI', CYAN, 60), (440, 120), k=st / .2, col=GRN, beam=False, top=40)

# ================================================================== s07 wild idea: Easter only once a year... so why not an egg every day?
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'easter', 2.2) - .15; t2 = Wd('s07', 'so', 4.1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    MP = (0, 0, -1.0)
    if i == 0:
        c = mid(k, MP, .3, 5.6, 2.8, 40, 2.4); S = OF(c, lt)
        P = I.reach('michele70', MP, 0.0, pz(handR='fist', head=(0, .2, .2), armL=(.4, .3, .6)), 'r', (.14, 2.64, -.74))
        h = guy(S, 'michele70', MP, 0.0, P=ST(P, st), expr=I.expr_blend(st, [(0, 'think'), (Wd('s07', 'wild', 1.3) - .1, 'smug')]))
        img = ofd(S)
        return bubble(img, S, (0, 3.6, -1.0), 'WILD IDEA...', k=(st - .4) / .2, col=YEL, sz=38)
    if i == 1:
        c = cam(k, ((-1.4, 3.1, 4.8), (0, 2.3, -1.0), 42), ((-1.0, 2.9, 4.0), (0, 2.3, -1.0), 38), pb=1.0)
        S = OF(c, lt)
        h = guy(S, 'michele70', MP, .2, P=ST(pz(armL=(.9, -.2, .9), handL='grab', armR=(.5, .3, .6), head=(.15, .2, 0)), st), expr='sceptic', talk=True)
        pin(S, h, 'l', 'egg', 1.8)
        img = ofd(S, dof=(4.2, .05))
        def pan(Pn):
            Pn.header('EASTER EGGS', ORG, 'CALENDAR', CYAN)
            for m in range(12):
                x = 30 + m * ((Pn.w - 60) / 12); hot = m == 3
                Pn.rr((x, 50, x + (Pn.w - 60) / 12 - 6, 92), 6, fill=(255, 190, 60, 255) if hot else (40, 60, 100, 220))
            Pn.big(Pn.w / 2, 126, 'ONCE A YEAR', 30, YEL)
        return holo(img, S, (0, 5.3, -1.0), pan, (480, 160), k=st / .2, col=ORG, top=30)
    c = two(k, 7.2, 0, 2.8, 44, -.6, 0); S = OF(c, lt)
    jt = Wd('s07', 'egg', 5.4) - t2
    P = padd(pz(armL=(2.6, .5, .4), handL='grab', armR=(2.3, .2, .5), handR='open'), jump(st, max(jt, .2), .7, .5))
    h = guy(S, 'michele70', MP, 0.0, P=ST(P, st), expr='excited')
    pin(S, h, 'l', 'egg', 1.8)
    img = ofd(S)
    return holo(img, S, (0, 5.0, -1.0), pan_big('WHY NOT', 'AN EGG EVERY DAY?', None, YEL, YEL, '!', RED, 48), (500, 120), k=st / .2, col=YEL, top=30)

# ================================================================== s08 1974 Kinder Surprise: egg, yellow capsule, toy inside
KID1 = (-.7, 0, -.6); KID2 = (.9, 0, -.4)
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'chocolate', 2.7) - .12; t2 = Wd('s08', 'yellow', 3.5) - .1; t3 = Wd('s08', 'toy', 4.9) - .25
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((2.6, 4.2, 9.0), (0, 2.4, -2.0), 48), ((1.2, 3.4, 6.8), (0, 2.2, -2.0), 42), pb=1.0)
        S = KR(c, lt)
        h = guy(S, 'kidf2', KID1, .3, P=ST(A(st, [(0, REST), (.2, pz(armR=(1.4, .1, 1.2), handR='grab', armL=(1.4, -.1, 1.2), handL='open'))]), st), expr='excited'); pin(S, h, 'r', 'egg', 1.8)
        guy(S, 'kidf1', KID2, -.4, P=pz(armL=(.6, .3, .8), head=(.1, .3, 0)), expr='happy', look=(-.6, -.2))
        img = krd(S)
        img = datehit(img, '1974', st - .05, .62, YEL, 1.5)
        return holo(img, S, (0, 4.6, -.6), pan_big('NEW', 'KINDER SURPRISE', None, RED, WHT, 'EGG', ORG, 52), (460, 110), k=(st - .5) / .25, col=RED, top=40)
    if i == 1:
        c = ccu(KID1, k, .3, y=2.0, ty=-.05); S = KR(c, lt)
        h = guy(S, 'kidf2', KID1, .3, P=ST(pv(hold2('kidf2', KID1, .3, 1.35, .45, .02), handL='open'), st), expr='excited', look=(.2, -.4))
        pin(S, h, 'r', 'egg', 1.8)
        img = krd(S, dof=(2.2, .06))
        return chips(img, [('CHOCOLATE EGG', ORG)], k=st / .2)
    if i == 2:
        P0 = hold2('kidf2', KID1, .3, 1.4, .45, .2)
        c = ccu(KID1, k, .3, y=2.0, ty=-.05); S = KR(c, lt)
        h = guy(S, 'kidf2', KID1, .3, P=ST(P0, st), expr='shock', look=(0, -.4))
        pr = hand(h, 'r', (0, 0, .07)); pl = hand(h, 'l', (0, 0, .07))
        mpt = ((pr[0] + pl[0]) / 2, (pr[1] + pl[1]) / 2 - .12, (pr[2] + pl[2]) / 2)
        F.kegg(S, mpt, 2.0, cl(st / .4), Ry(.3))
        img = krd(S, dof=(2.3, .06))
        return chips(img, [('CHOCOLATE EGG', ORG), ('YELLOW CAPSULE', YEL)], k=1.0)
    c = ccu(KID1, k, .3, y=2.35, ty=.3); S = KR(c, lt)
    h = guy(S, 'kidf2', KID1, .3, P=ST(A(st, [(0, FRONTB), (.15, HOLDB)]), st), expr='laugh', talk=True)
    pin(S, h, 'r', 'toy', 3.2)
    h2 = guy(S, 'kidf1', KID2, -.4, P=pz(armL=(1.6, -.3, 1.8), handL='open', armR=(1.6, .3, 1.8), handR='open'), expr='excited')
    img = krd(S, dof=(2.6, .06))
    img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
    return holo(img, S, (KID1[0], 3.5, KID1[2]), pan_big('INSIDE', 'A TOY!', None, YEL, YEL, '!', RED, 80), (400, 120), k=st / .2, col=YEL)

# ================================================================== s09 kids go crazy. In America it's banned: old law forbids toys in candy
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'but', 1.2) - .12; t2 = Wd('s09', 'an', 3.2) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 8.0, .2, 2.6, 44, -.2, .1); S = KR(c, lt)
        for nm, pp, yy, P in I.group_jump(['kidf1', 'kidf2'], (.1, 0, -.2), st, .1, gap=1.3):
            h = guy(S, nm, pp, yy, P=pv(P, handR='grab'), expr='laugh')
            pin(S, h, 'r', 'egg' if nm == 'kidf1' else 'toy', 1.8 if nm == 'kidf1' else 3.0)
        I.confetti(S, (.1, 0, -1.0), st, .15)
        img = krd(S)
        return bubble(img, S, (.1, 3.2, -.2), 'CRAZY!', k=(st - .2) / .2, col=PINK, sz=44)
    if i == 1:
        c = mid(k, (.8, 0, -.6), .2, 6.0, 2.8, 42, 2.4); S = SH_(c, lt)
        guy(S, 'cust12', (.8, 0, -.6), -.2, P=ST(A(st, [(0, REST), (.3, pz(armR=(2.0, .2, 1.4), handR='point', armL=(.4, .3, .5), head=(0, -.1, 0)))]), st), expr='angry', talk=True)
        img = shd(S)
        img = chips(img, [('USA', CYAN)], k=st / .2)
        def pan(Pn):
            Pn.header('KINDER SURPRISE', RED, 'USA', CYAN)
            Pn.big(Pn.w / 2, 98, 'BANNED', 66, RED)
            xmark(Pn, Pn.w - 60, 98, 26, RED, (st - .4) / .3)
        return holo(img, S, (.8, 4.7, -.6), pan, (440, 140), k=(st - Wd('s09', 'banned', 2.5) + t1 + .1) / .2, col=RED)
    c = two(k, 8.6, -.2, 2.8, 44, -.4, .1); S = SH_(c, lt)
    P = I.reach('cust12', (1.0, 0, -.5), -.5, pz(handR='grab', armL=(1.6, .2, 1.4), handL='open', head=(.1, -.2, 0)), 'r', (.2, 2.2, -.2))
    h = guy(S, 'cust12', (1.0, 0, -.5), -.5, P=P, expr='angry')
    pin(S, h, 'r', 'egg', 1.8)
    guy(S, 'kidf2', (-.8, 0, -.2), .4, P=I.kneel_beg(lt), expr='sad')
    img = shd(S)
    def pan(Pn):
        Pn.header('OLD U.S. FOOD LAW', ORG, '1938', YEL)
        Pn.row(58, 'NO TOYS', 'hidden inside candy', WHT)
    return holo(img, S, (.2, 4.6, -.3), pan, (460, 110), k=st / .2, col=ORG, top=40)

# ================================================================== s10 1982 Ferrero Rocher: hazelnut, cream, wafer, chocolate, wrapped in gold
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'a', 2.5) - .12; t2 = Wd('s10', 'wrapped', 5.1) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.4, 9.5), (0, 3.4, -4.0), 50), ((.6, 3.2, 6.4), (0, 2.0, -2.1), 42), pb=1.0)
        S = PL(c, lt, 'rocher')
        guy(S, 'michele70', (-.9, 0, -.6), .4, P=ST(A(st, [(0, REST), (.3, pz(armR=(1.6, .3, 1.4), handR='point', head=(.2, .2, 0)))]), st), expr='excited')
        h = guy(S, 'wkf2', (1.2, 0, -2.85), 0.0, P=I.reach('wkf2', (1.2, 0, -2.85), 0.0, pz(handR='grab', head=(.35, 0, 0), torso=(.25, 0)), 'r', (1.35, 1.38, -2.15)), expr='happy', look=(0, -.6)); pin(S, h, 'r', 'rocher', 1.2)
        img = pld(S)
        img = datehit(img, '1982', st - .05, .62, YEL, 1.4)
        return holo(img, S, (0, 4.8, -1.0), pan_big('NEW', 'FERRERO ROCHER', None, GLD, GLD, 'GOLD', YEL, 52), (480, 110), k=(st - 1.0) / .25, col=YEL, top=40)
    if i == 1:
        P0 = pz(armR=(1.45, .05, 1.1), handR='grab', head=(.25, 0, 0))
        c = ccu((0, 0, -1.4), k, .3, y=2.45, ty=.2); S = PL(c, lt, 'rocher')
        h = guy(S, 'michele70', (0, 0, -1.4), 0.0, P=ST(P0, st), expr='happy', look=(0, -.5))
        pin(S, h, 'r', 'rocher', 2.2)
        img = pld(S, dof=(2.2, .06))
        def pan(Pn):
            Pn.header('INSIDE A ROCHER', YEL, '1982', YEL)
            rows = [('HAZELNUT', 'whole', ORG), ('CREAM', 'hazelnut', WHT), ('WAFER', 'crispy', YEL), ('CHOCOLATE', '+ nut bits', ORG)]
            n = 1 + int(cl(st / max(sd, .5)) * 3.99)
            for j, r in enumerate(rows[:n]): Pn.row(54 + j * 34, r[0], r[1], r[2])
        return holo(img, S, None, pan, (460, 200), k=st / .2, col=YEL, beam=False, top=30)
    c = ccu((0, 0, .3), k, .3, ty=.35); S = PL(c, lt, 'rocher')
    h = guy(S, 'michele70', (0, 0, .3), 0.0, P=ST(A(st, [(0, FRONTB), (.1, HOLDB)]), st), expr='love')
    pin(S, h, 'r', 'rocher', 2.6)
    img = pld(S, dof=(2.7, .06))
    img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
    return chips(img, [('WRAPPED IN GOLD', YEL)], k=st / .2)

# ================================================================== s11 name? Michele very religious. Rocher = rock, like the grotto of Lourdes
GM = (0, 0, .4)
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'michele', .7) - .12; t2 = Wd('s11', 'rocher', 2.5) - .12; t3 = Wd('s11', 'grotto', 4.8) - .4
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = ccu((0, 0, .3), k, -.3, ty=.35); S = PL(c, lt, 'rocher')
        h = guy(S, 'michele70', (0, 0, .3), 0.0, P=ST(pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.1, -.3, 1.6), handL='open', head=(0, .2, .1)), st), expr='think', talk=True)
        pin(S, h, 'r', 'rocher', 2.4)
        img = pld(S, dof=(2.7, .06))
        return bubble(img, S, (0, 3.6, .3), 'THE NAME?', k=st / .2, col=CYAN, sz=40)
    if i == 1:
        c = cam(k, ((-1.4, 2.4, 6.0), (0, 2.6, -2.0), 44), ((-.6, 2.6, 5.0), (0, 2.8, -2.0), 40), pb=1.0)
        S = GR(c, lt)
        h = guy(S, 'michele70', GM, PI * .0, P=ST(pz(armR=(1.3, .1, 1.0), handR='grab', head=(-.1, 0, 0)), st), expr='love', look=(0, .3))
        pin(S, h, 'r', 'candle', 1.0)
        img = grd(S)
        return holo(img, S, (0, 4.6, .4), pan_big('MICHELE WAS', 'VERY RELIGIOUS', None, CYAN, WHT, 'FAITH', YEL, 54), (460, 120), k=(st - .2) / .2)
    if i == 2:
        c = ccu(GM, k, .35, ty=.35); S = GR(c, lt)
        h = guy(S, 'michele70', GM, 0.0, P=ST(pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.6, -.2, 1.4), handL='open'), st), expr='happy', talk=True)
        pin(S, h, 'r', 'rocher', 2.4)
        img = grd(S, dof=(2.7, .06))
        return holo(img, S, (0, 4.3, .4), pan_big('IN FRENCH', 'ROCHER = ROCK', None, YEL, YEL, 'FR', CYAN, 56), (460, 120), k=st / .2, col=YEL)
    c = cam(k, ((2.0, 4.0, 11.0), (0, 3.4, -4.0), 50), ((0, 3.0, 8.4), (0, 3.6, -4.0), 44), pb=1.0)
    S = GR(c, lt)
    h = guy(S, 'michele70', GM, PI, P=pz(armR=(1.3, .1, 1.0), handR='grab', head=(-.25, 0, 0)), expr='love')
    pin(S, h, 'r', 'candle', 1.0)
    img = grd(S)
    return holo(img, S, (0, 6.4, -4.6), pan_big('THE FAMOUS GROTTO', 'LOURDES', 'France', CYAN, WHT, 'FR', YEL, 72), (460, 130), k=st / .25, top=40)

# ================================================================== s12 almost never gave interviews. let the candy do the talking
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'he', 2.2) - .12
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.6, 0, 2.8, 44, -.2, 0); S = OF(c, lt)
        p, y, P = I.walk(st, 0, sd * .9, (-.4, 0, -.6), (2.2, 0, 1.0), .9)
        P = padd(P, pz(armL=(2.0, -.3, 1.2), handL='flat', head=(0, -.5, 0)))
        guy(S, 'michele70', p, y, P=P, expr='sceptic')
        for j, (nm, x) in enumerate((('rep1', -1.6), ('rep2', -2.6))):
            pp = (x + st * .6, 0, .4 + .4 * j)
            P2 = padd(walkp(st * 1.2 + j), pz(armR=(1.5, .1, 1.3), handR='grab'))
            h2 = guy(S, nm, pp, 1.2, P=P2, expr='excited', talk=True)
            pin(S, h2, 'r', 'mic', 1.0)
        img = ofd(S)
        return holo(img, S, (0, 4.8, 0), pan_big('INTERVIEWS?', 'ALMOST NEVER', None, RED, RED, 'NO', RED, 64), (440, 120), k=(st - .3) / .2, col=RED, top=40)
    c = ccu((0, 0, .2), k, .3, ty=.35); S = OF(c, lt)
    h = guy(S, 'michele70', (0, 0, .2), 0.0, P=ST(A(st, [(0, FRONTB), (.15, HOLDB)]), st), expr='smug')
    pin(S, h, 'r', 'rocher', 2.4)
    img = ofd(S, dof=(2.7, .06))
    img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
    return bubble(img, S, tuple(np.add(hand(h, 'r'), (0, .55, 0))), 'TASTE ME!', k=(st - .3) / .2, col=YEL, sz=40, who='THE CANDY')

# ================================================================== s13 richest man in Italy
@shot('s13')
def s13(u, lt, Tn):
    c = two(cl(lt / Tn), 10.2, .3, 2.7, 46, .2, .3); S = OF(c, lt, 'now')
    for nm, pp, yy, P in I.group_jump(['wkf1', 'michele70', 'wkf2'], (.2, 0, .3), lt, .3):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (.2, 0, -1.0), lt, .3)
    I.money_rain(S, (.2, 0, -.2), lt)
    img = ofd(S)
    return holo(img, S, (.2, 5.0, .3), pan_big('MICHELE FERRERO', 'RICHEST IN ITALY', None, GRN, YEL, '#1', GRN, 50), (480, 120), k=(lt - .5) / .2, col=GRN, top=30)

# ================================================================== s14 2018 son Giovanni buys Nestle's American candy business for $2.8B
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'his', 1.0) - .12; t2 = Wd('s14', 'buys', 2.0) - .1; t3 = Wd('s14', 'for', 4.1) - .1
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.0, 9.5), (0, 4.4, -4.2), 48), ((0, 4.0, 7.6), (0, 3.6, -4.2), 44), pb=1.0)
        S = OF(c, lt, 'now')
        guy(S, 'gio2', (-.4, 0, .2), .2, P=ST(A(st, [(0, REST), (.3, pz(armR=(1.7, .2, 1.2), handR='open', head=(0, .2, 0)))]), st), expr='happy')
        img = ofd(S)
        return datehit(img, '2018', st - .05, .4, YEL, 1.0)
    if i == 1:
        c = ccu((-.4, 0, .2), k, .3, ty=.33); S = OF(c, lt, 'now')
        h = guy(S, 'gio2', (-.4, 0, .2), .1, P=ST(pz(armR=(1.3, .1, 1.0), handR='grab', armL=(.5, .3, .6), head=(0, .1, 0)), st), expr='smug', talk=True)
        I.prop_in_hand(S, h, 'r', 'paper')
        img = ofd(S, dof=(2.8, .06))
        return holo(img, S, (-.4, 4.2, .2), pan_big("MICHELE'S SON", 'GIOVANNI FERRERO', None, CYAN, WHT, 'CEO', YEL, 46), (480, 120), k=st / .2)
    if i == 2:
        c = cam(k, ((-.6, 3.2, 6.6), (.2, 2.3, -.4), 42), ((.6, 3.0, 5.6), (.2, 2.4, -.4), 38), pb=1.0)
        S = OF(c, lt, 'now')
        for nm, pp, yy, P in I.handshake('gio2', 'exec12', (.2, 0, -.4), st):
            h = guy(S, nm, pp, yy, P=P, expr='laugh' if nm == 'gio2' else 'happy')
            if nm == 'exec12': I.prop_in_hand(S, h, 'l', 'paper')
        img = ofd(S)
        def pan(Pn):
            Pn.header('THE DEAL', GRN, 'USA', CYAN)
            Pn.row(56, 'BUYS', "NESTLE'S U.S. CANDY", WHT)
        return holo(img, S, (.2, 4.7, -.4), pan, (480, 110), k=st / .2, col=GRN, top=30)
    c = two(k, 11.2, .2, 2.6, 44, .1, .2); S = OF(c, lt, 'now')
    for nm, pp, yy, P in I.group_jump(['gio2', 'exec12'], (.2, 0, .1), st, .15, gap=1.9):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (.2, 0, -1.0), st, .2)
    img = ofd(S)
    def pan(Pn):
        Pn.header('PRICE', GRN, '2018', YEL)
        Pn.big(Pn.w / 2, 100, '$' + counter(.1, 2.8, st, max(sd * .7, .3), '{:.1f}') + ' BILLION', 52, YEL)
    return holo(img, S, (.2, 5.0, .1), pan, (480, 150), k=st / .2, col=GRN, top=30)

# ================================================================== s15 still owned by the same family, sold in 170+ countries
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'and', 2.8) - .12
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.8, 3.4, 8.4), (0, 2.4, 0), 44), ((.6, 3.2, 7.0), (0, 2.5, 0), 40), pb=1.0)
        S = OF(c, lt, 'now')
        for j, (nm, x) in enumerate((('gio2', -.9), ('michele70', 0.0), ('wkf1', .9))):
            P = pz(handL='open', handR='open', armL=(.4, .3, .6), armR=(.4, .3, .6), head=(-.1, 0, 0))
            if j < 2: P = I.reach(nm, (x, 0, .1), 0.0, P, 'r', (x + .66, 2.40, -.04))
            if j > 0: P = I.reach(nm, (x, 0, .1), 0.0, P, 'l', (x - .66, 2.40, -.04))
            guy(S, nm, (x, 0, .1), 0.0, P=P, expr='happy')
        img = ofd(S)
        return holo(img, S, (0, 4.8, .1), pan_big('STILL OWNED BY', 'THE SAME FAMILY', None, CYAN, WHT, 'FAMILY', YEL, 48), (480, 120), k=(st - .2) / .2, top=30)
    c = two(k, 8.0, -.2, 2.9, 44, .2, .2); S = SH_(c, lt)
    for nm, pp, yy, P in I.high_five('kidf1', 'kidf2', (.2, 0, .1), st, .4):
        P = I.reach(nm, pp, yy, P, 'r', (.2, 2.45, .4))
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
        if nm == 'kidf1': pin(S, h, 'l', 'rocher', 1.6)
        else: pin(S, h, 'l', 'kbar', .8)
    img = shd(S)
    img = I.high_five_flash(img, st, .4)
    def pan(Pn):
        Pn.header('SOLD IN', GRN, 'WORLD', CYAN)
        Pn.big(Pn.w / 2, 100, counter(1, 170, st, max(sd * .7, .3)) + '+ COUNTRIES', 50, YEL)
    return holo(img, S, (.2, 4.4, .1), pan, (480, 150), k=st / .2, col=GRN, top=30)

# ================================================================== s16 From a tiny pastry shop in Alba... to Nutella, Kinder and Rocher
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'to', 2.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 3.4, 6.6), (.9, 2.4, -1.5), 44), ((0, 3.0, 5.4), (.9, 2.5, -1.5), 40), pb=1.0)
        S = AL(c, lt)
        for nm, pp, yy, P in I.hug('pietro', 'giovanni', (.9, 0, -.4), st, d=1.25):
            if nm == 'pietro':
                P = pv(P, head=(.05, 0, 0)); P = I.reach('pietro', pp, yy, P, 'r', (pp[0] + 1.45, 1.62, pp[2] - .22)); P = I.reach('pietro', pp, yy, P, 'l', (pp[0] + 1.45, 1.62, pp[2] + .22))
            if nm == 'giovanni':
                P = pv(P, head=(-.1, 0, 0)); P = I.reach('giovanni', pp, yy, P, 'r', (pp[0] - 1.45, 2.36, pp[2] - .2)); P = I.reach('giovanni', pp, yy, P, 'l', (pp[0] - 1.45, 2.36, pp[2] + .2))
            guy(S, nm, pp, yy, P=P, expr='love')
        img = ald(S)
        img = grey(img, .25)
        return holo(img, S, (.9, 4.4, -.4), pan_big('1946', 'TINY PASTRY SHOP', 'Alba, Italy', ORG, YEL, 'THEN', ORG, 52), (460, 140), k=st / .2, col=ORG)
    c = two(k, 7.4, .2, 3.0, 44, .2, 0); S = PL(c, lt, 'mix')
    for j, (nm, x) in enumerate((('wkf2', -.9), ('michele70', 0.0), ('wkf1', .9))):
        P = pz(handL='open', handR='open', armL=(.4, .3, .6), armR=(.4, .3, .6), head=(-.1, 0, 0))
        if j < 2: P = I.reach(nm, (x, 0, .2), 0.0, P, 'r', (x + .66, 2.40, .06))
        if j > 0: P = I.reach(nm, (x, 0, .2), 0.0, P, 'l', (x - .66, 2.40, .06))
        guy(S, nm, (x, 0, .2), 0.0, P=P, expr='laugh')
    h = guy(S, 'kidf2', (0, 0, 1.05), 0.0, P=pz(armR=(1.3, .1, 1.0), handR='grab'), expr='laugh'); pin(S, h, 'r', 'kbar', .9)
    img = pld(S)
    def pan(Pn):
        Pn.header('NOW', GRN, 'FERRERO', RED)
        Pn.big(Pn.w * .2, 100, 'NUTELLA', 30, RED if st > 0 else WHT)
        if st > Wd('s16', 'kinder', 2.8) - t1: Pn.big(Pn.w * .5, 100, 'KINDER', 30, ORG)
        if st > Wd('s16', 'rocher', 3.5) - t1: Pn.big(Pn.w * .8, 100, 'ROCHER', 30, YEL)
    return holo(img, S, (0, 5.4, .2), pan, (480, 150), k=st / .2, col=YEL, top=30)

# ================================================================== s17 next time you unwrap a golden Rocher, think of Lourdes. What next? comments
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'think', 2.1) - .1; t2 = Wd('s17', 'what', 3.3) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu((0, 0, -1.0), k, .3, y=2.0, ty=-.05); S = KR(c, lt)
        h = guy(S, 'kidf1', (0, 0, -1.0), 0.0, P=ST(hold2('kidf1', (0, 0, -1.0), 0.0), st), expr='excited', look=(0, -.5))
        pr = hand(h, 'r', (0, 0, .07)); pl = hand(h, 'l', (0, 0, .07))
        F.rocher(S, ((pr[0] + pl[0]) / 2, (pr[1] + pl[1]) / 2 - .12, (pr[2] + pl[2]) / 2), 1.8, True, cl(st / 1.2))
        img = krd(S, dof=(2.3, .06))
        return chips(img, [('NEXT TIME', CYAN), ('UNWRAP', YEL)], k=st / .3)
    if i == 1:
        c = cam(k, ((0, 3.2, 7.6), (0, 3.4, -4.0), 46), ((0, 3.6, 6.4), (0, 4.0, -4.0), 42), pb=1.0)
        S = GR(c, lt)
        h = guy(S, 'michele70', GM, PI, P=pz(armR=(1.3, .1, 1.0), handR='grab', head=(-.25, 0, 0)), expr='love')
        pin(S, h, 'r', 'candle', 1.0)
        img = grd(S)
        return chips(img, [('THINK OF', CYAN), ('LOURDES', YEL)], k=st / .2)
    c = cam(k, ((0, 3.6, 12.4), (0, 2.4, .2), 50), ((0, 3.3, 11.8), (0, 2.5, .2), 48), pb=1.0)
    S = PL(c, lt, 'mix')
    for j, (nm, x, yw) in enumerate((('pietro', -2.1, .35), ('michele70', -.7, .12), ('gio2', .7, -.12), ('kidf1', 2.1, -.35))):
        guy(S, nm, (x, 0, .2 + .2 * (j % 2)), yw, P=ST(pv(wave(lt + j * .4), handR='open'), st), expr='laugh')
    img = pld(S)
    return holo(img, S, (0, 4.8, .3), pan_big('WHAT SHOULD WE EXPLAIN NEXT?', 'COMMENTS', 'tell me below', YEL, YEL, '?', CYAN, 70), (500, 140), k=st / .2, col=YEL)
# ------------------------------------------------------------------ transitions + frame
TRANS = {}
_TR = ['whip', 'zoom', 'whipL', 'zoom']
for _i, (_n, _s) in enumerate(ORDER):
    if _i: TRANS[_n] = _TR[_i % 4]
TR_LEN = {'whip': .16, 'whipL': .16, 'zoom': .18}
def at(t):
    i = 0
    for j, (n, s) in enumerate(ORDER):
        if s <= t + 1e-6: i = j
    st = ORDER[i][1]; en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    return ORDER[i][0], (t - st), en - st
def frame(t):
    CUR[0] = t; CL.CUR_T[0] = t
    n, lt, T_ = at(t)
    CUR_TN[0] = T_
    img = SH[n](min(lt / T_, 1.0), lt, T_)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
    return img

