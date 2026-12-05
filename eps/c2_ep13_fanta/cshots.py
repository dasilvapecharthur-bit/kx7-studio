"""Origin Story ep11 — How was Pepsi created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e13')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import sets_v3 as V3
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e13/voice.wav'
TIM = json.load(open('/home/claude/c2e13/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e13/title_words.json'))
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
# ================================================================== v5 NATIVE 1080 output (05/12): rend.out downsampled every frame to 720x1280.
# With NATIVE=1 the 3D frame stays at the render size (RSCALE 1.5 -> 1080x1920); 2D overlays written for a 720 canvas
# are drawn on a 720 copy and blended back (upscaled) only where they changed, so the 3D stays native-sharp.
import os as _os2
NATIVE = _os2.environ.get('NATIVE') == '1'
if NATIVE:
    import rend as _rend
    def _native_out(S, gfn=None, **kw):
        if gfn is not False: S.draw_ground(gfn or _rend.plaza_fn())
        im = S.finish(**kw)
        try: S.W, S.H = 720, 1280          # overlays project in 720 coordinates
        except Exception: pass
        return im
    CL._out0 = _native_out
    import light3 as _l3
    _l3.eng.OUT_W, _l3.eng.OUT_H = _rend.W_, _rend.H_
def _ov(fn):
    def w(img, *a, **k):
        H_, W_ = img.shape[:2]
        if W_ == 720: return fn(img, *a, **k)
        small = cv2.resize(img, (720, 1280), interpolation=cv2.INTER_AREA)
        o = fn(small.copy(), *a, **k)
        d = (np.abs(o.astype(np.int16) - small.astype(np.int16)).max(2) > 3).astype(np.float32)
        if not d.any(): return img
        d = cv2.dilate(d, np.ones((5, 5), np.uint8))
        up = cv2.resize(o, (W_, H_), interpolation=cv2.INTER_LANCZOS4)
        m = cv2.GaussianBlur(cv2.resize(d, (W_, H_), interpolation=cv2.INTER_LINEAR), (0, 0), 1.2)[..., None]
        return np.clip(img * (1 - m) + up * m, 0, 255).astype(np.uint8)
    return w
holo = _ov(holo); chips = _ov(chips); bubble = _ov(bubble); datehit = _ov(datehit); sparkle = _ov(sparkle)
# ================================================================== ep13 Fanta (v5 "PERCER"): cast, wrappers, helpers
import fanta_sets as F
from sets_v3 import _cyl, crate
PM.CAST.update({
 'max':     dict(skin='#ecc4a4', hair='#3a2a20', top='#4a4e58', pants='#2e3038', shoes='#141418', glasses=True, hairstyle='slick', beard=None, tie='#8a1a22', tuck=True, belly=1.1, h=1.0, w=1.04, jaw=1.08, seed=701),
 'knipp':   dict(skin='#f0c8a8', hair='#c8904a', top='#8a7a5a', pants='#4a4236', shoes='#2a1a12', glasses=False, hairstyle='wavy', beard=None, tie='#2a5a8a', tuck=True, h=1.0, w=.96, jaw=.98, seed=702),
 'wkm1':    dict(skin='#e8b898', hair='#2a1e16', top='#4a5a6a', pants='#3a4250', shoes='#2a2420', glasses=False, hairstyle='spiky', beard='stubble', bcol='#2a1e16', detail='crew', sleeves='rolled', h=1.02, w=1.06, jaw=1.06, seed=703),
 'wkm2':    dict(skin='#d8a07a', hair='#6a4a2a', top='#5a4a3a', pants='#3a3430', shoes='#2a2420', glasses=False, hairstyle='curly', beard=None, detail='crew', sleeves='rolled', h=.98, w=1.0, jaw=1.0, seed=704),
 'mom43':   dict(skin='#f0c8a8', hair='#8a5a2a', top='#7a3a3a', pants='#4a3a3a', shoes='#2a1a12', glasses=False, hairstyle='long', beard=None, detail='crew', pattern='checks', pcol='#8a4a44', h=.96, w=.94, jaw=.92, seed=705),
 'kid43':   dict(skin='#f0c8a4', hair='#c8a060', top='#3a5a7a', pants='#4a3a2a', shoes='#2a1a12', glasses=False, hairstyle='wavy', beard=None, detail='crew', h=.78, w=.84, jaw=.86, seed=706),
 'exec45':  dict(skin='#f0c8a8', hair='#6a6a70', top='#22242c', pants='#22242c', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#c8102e', tuck=True, h=1.04, w=1.0, jaw=1.08, seed=707),
 'ital':    dict(skin='#d8a07a', hair='#1a1410', top='#f4f2ec', pants='#3a4a6a', shoes='#3a2a1e', glasses=False, hairstyle='curly', beard='full', bcol='#1a1410', detail='crew', sleeves='rolled', h=1.0, w=1.04, jaw=1.04, seed=708),
 'ital2':   dict(skin='#e4b494', hair='#3a2a1e', top='#e8a030', pants='#2a2c34', shoes='#3a2a1e', glasses=False, hairstyle='long', beard=None, detail='crew', h=.96, w=.94, jaw=.94, seed=709),
 'kidnow':  dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.82, w=.86, jaw=.88, seed=710),
 'kidnow2': dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.8, w=.84, jaw=.86, seed=711),
})
PH.update(max=.3, knipp=1.4, wkm1=2.2, wkm2=.8, mom43=1.7, kid43=.5, exec45=2.6, ital=1.1, ital2=2.0, kidnow=.6, kidnow2=1.9)
WHEYC = (232, 228, 200); ORNG = (255, 138, 20)
def LB(c, lt, shake=0.0, vat_fill=1.0):
    S = V4.scene_int(c, lt, shake); F.lab40(S, lt, vat_fill); return S
def lbd(S, dof=None): return done(S, F.lab_ground(), dof)
def PL(c, lt, mode='coke', shake=0.0):
    S = V4.scene_int(c, lt, shake); F.plant40(S, lt, mode); return S
def pld(S, mode='coke', dof=None): return done(S, F.plant_ground(mode), dof)
def OF(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); F.office40(S, lt); return S
def ofd(S, dof=None): return done(S, F.office_ground(), dof)
def KT(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); F.kitchen43(S, lt); return S
def ktd(S, dof=None): return done(S, F.kitchen_ground(), dof)
def SN(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); F.shop_now(S, lt); return S
def snd(S, dof=None): return done(S, F.shop_ground(), dof)
def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def jug(S, p, tilt=0.0, s=1.0):
    """small milk jug full of whey, base centre p, tilted around z (spout toward +x)"""
    R = Rz(-tilt)
    S.rs.cvx(V(*p) + R @ V(0, 0, 0), _cyl(.09 * s, .24 * s, 10, .1 * s), M('#9aa6b4', .35), R)
    S.rs.cvx(V(*p) + R @ V(0, .241 * s, 0), _cyl(.095 * s, .01, 10), M(F.WHEY, .3), R)
    sx = 1 if tilt >= 0 else -1
    S.rs.ell(V(*p) + R @ V(sx * .09 * s, .23 * s, 0), V(.03, .015, .025) * s, M('#9aa6b4', .35), R)
    return tuple(V(*p) + R @ V(sx * .11 * s, .24 * s, 0))
def pin(S, h, side, kind, s=.95, col=None):
    p = hand(h, side, (0, 0, .07))
    if kind == 'fanta': F.fbottle(S, (p[0], p[1] - .2 * s, p[2]), s, col or F.FAN40, 'FANTA')
    elif kind == 'orange': F.fbottle(S, (p[0], p[1] - .2 * s, p[2]), s, F.FORANGE, 'FANTA')
    elif kind == 'coke': F.fbottle(S, (p[0], p[1] - .2 * s, p[2]), s, '#3a1e12', None)
    elif kind == 'fruit': S.rs.ell(V(p[0], p[1] - .02, p[2]), V(.1, .1, .1) * s, M(F.FORANGE, .4))
    elif kind == 'apple':
        for j in range(4): S.rs.ell(V(p[0] + .05 * math.cos(j * 1.7), p[1] + .03 * (j % 2), p[2] + .05 * math.sin(j * 1.7)), V(.06, .045, .06) * s, M(('#c8a050', '#a8783a', '#d8b860', '#8a3a2a')[j], .2))
    elif kind == 'glass':
        S.rs.cvx(V(p[0], p[1] - .02, p[2]), _cyl(.06 * s, .16 * s, 10, .05 * s), M('#d8e8ec', .9))
        S.rs.cvx(V(p[0], p[1] - .05, p[2]), _cyl(.052 * s, .1 * s, 10, .045 * s), M(F.FAN40, .5))
    elif kind == 'spoon':
        S.rs.cap(V(p[0], p[1] - .05, p[2]), V(p[0] + .02, p[1] + .2, p[2] + .08), .02, M('#c8ccd4', .8))
        S.rs.ell(V(p[0] + .02, p[1] + .22, p[2] + .09), V(.035, .012, .045), M('#c8ccd4', .8))
def ST(P, st): return padd(P, I.settle(st, 0))
HOLDB = pz(armR=(2.3, .2, .5), handR='grab', head=(-.15, .1, 0), armL=(.4, .3, .6), handL='open')
FRONTB = pz(armR=(1.3, .1, 1.0), handR='grab', head=(.05, 0, 0))
BEN = (1.6, 0, -3.15)          # behind the lab bench, facing camera
BOT = (1.75, 1.26, -2.2)       # the bottle being filled on the bench
_ob = CL.Painter.big
def _big(s_, x, y, txt, sz=64, col=WHT, anchor='mm', glow=None):
    while sz > 14 and s_.tlen(txt, sz) > s_.w - 40: sz -= 2
    return _ob(s_, x, y, txt, sz, col, anchor, glow)
CL.Painter.big = _big
def hooktext(img, lines, lt, col=YEL, y=.17, settle=True):
    """v5 hook text, top third, visible from frame 0 (no fade-in), slight breathing scale"""
    H_, W_ = img.shape[:2]; k = W_ / 720.0
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s = 1.0 + (.06 * math.exp(-lt * 6) if settle else 0) + .012 * math.sin(lt * 5)
    yy = H_ * y
    for j, (txt, c) in enumerate(lines):
        fz = int(92 * k * s)
        while fnt(fz, 'black').getlength(txt) > W_ * .9: fz -= 4
        f = fnt(fz, 'black'); st_ = max(8, fz // 10)
        d.text((W_ / 2 + 5 * k, yy + 8 * k), txt, font=f, fill=(0, 0, 0, 170), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 170))
        d.text((W_ / 2, yy), txt, font=f, fill=c + (255,), anchor='mm', stroke_width=st_, stroke_fill=(12, 10, 28, 255))
        yy += fz * 1.12
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
def pour_shot(lt, k, hook=True, dur=2.4, c=None, tl=None):
    """FRAME 0 / LOOP shot: Max pours cloudy whey from a metal jug into a FANTA bottle held in his left hand"""
    c = c or cam(k, ((1.95, 3.15, .55), (1.8, 2.5, -2.6), 31), ((1.88, 3.1, .15), (1.8, 2.5, -2.6), 29), pb=1.0)
    S = LB(c, lt)
    tilt = 2.0 + .1 * math.sin(lt * 2.0)
    P = I.reach('max', BEN, 0.0, pz(handR='grab', handL='grab', head=(.3, .05, 0), torso=(.08, 0)), 'r', (2.0, 2.6, -2.25))
    P = I.reach('max', BEN, 0.0, P, 'l', (1.62, 1.88, -2.2))
    h = guy(S, 'max', BEN, 0.0, P=P, expr='determined', look=(-.1, -.7))
    hl = hand(h, 'l', (0, 0, .07)); base = (hl[0], hl[1] - .2, hl[2])
    F.fbottle(S, base, 1.0, F.WHEY, 'FANTA', fill=.35 + .1 * math.sin(lt))
    hp = hand(h, 'r', (0, -.04, .06))
    lip = jug(S, (hp[0] + .06, hp[1] - .1, hp[2]), -tilt, 1.15)
    S.rs.cap(V(*lip), V(base[0], base[1] + .52, base[2]), .022, M(F.WHEY, .3, .15))
    img = lbd(S, dof=(3.0, .05))
    if hook: img = hooktext(img, [('MADE FROM', WHT), ('CHEESE?!', YEL)], lt if tl is None else tl, y=.1, settle=False)
    return img

# ================================================================== s01 This soda was made from cheese leftovers... and you've probably drunk it.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'and', 2.38) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        return pour_shot(lt, k)
    c = ccu((0, 0, .3), k, .6, y=2.25, ty=.15); S = SN(c, lt)
    sip = ease(cl(st / .5))
    P1 = I.reach('kidnow', (0, 0, .3), 0.0, pz(handR='grab', head=(-.25, 0, 0)), 'r', (.08, 1.96, .70))
    h = guy(S, 'kidnow', (0, 0, .3), 0.0, P=ST(pmix(pz(armR=(.9, .1, 1.0), handR='grab'), P1, sip), st), expr=I.expr_blend(st, [(0, 'happy'), (.9, 'shock')]))
    hp = np.asarray(hand(h, 'r', (0, 0, .06)), np.float32); Rb = Rx(-(.3 + .65 * sip))
    F.fbottle(S, tuple(hp + Rb @ V(0, -.2, 0)), 1.0, F.FORANGE, 'FANTA', R=Rb)
    return snd(S, dof=(2.7, .06))

# ================================================================== s02 It's Fanta. And it only exists because Coca-Cola got cut off.
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'and', 1.0) - .1; t2 = Wd('s02', 'cut', 3.2) - .25
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu((0, 0, .3), k, -.3, y=2.25, ty=.15); S = SN(c, lt)
        h = guy(S, 'kidnow', (0, 0, .3), 0.0, P=ST(A(st, [(0, FRONTB), (.08, HOLDB)]), st), expr='laugh', talk=True)
        pin(S, h, 'r', 'orange', .95)
        img = snd(S, dof=(2.7, .06))
        img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
        return img
    if i == 1:
        c = two(k, 7.6, .2, 2.9, 44, -.2, .2); S = PL(c, lt, 'coke')
        h = guy(S, 'max', (-.6, 0, -.6), .3, P=ST(A(st, [(0, REST), (.2, pz(armR=(1.5, .2, 1.2), handR='grab', armL=(.4, .3, .6), head=(0, .2, 0)))]), st), expr='smug')
        pin(S, h, 'r', 'coke', .9)
        guy(S, 'wkm1', (1.2, 0, -2.85), 0.0, P=I.reach('wkm1', (1.2, 0, -2.85), 0.0, pz(handR='grab', head=(.35, 0, 0), torso=(.25, 0)), 'r', (1.35, 1.36, -2.15)), expr='happy', look=(0, -.6))
        img = pld(S, 'coke')
        return img
    c = ccu((-.6, 0, -.6), k, .3, ty=.3); S = PL(c, lt, 'stop')
    h = guy(S, 'max', (-.6, 0, -.6), .2, P=ST(pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.4, -.3, 1.8), handL='open', head=(0, .1, .1)), st), expr='shock')
    pin(S, h, 'r', 'coke', .9)
    img = pld(S, 'stop', dof=(2.7, .06))
    img = flash(img, .5 * max(0, 1 - st / .15), (255, 60, 60))
    return holo(img, S, (-.6, 4.0, -.6), pan_big('', 'CUT OFF', None, RED, RED, '', None, 90), (420, 120), k=st / .12, col=RED)

# ================================================================== s03 1940. Germany. Max Keith runs Coca-Cola's factories there.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'max', 1.7) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 5.6, 12.0), (0, 2.8, -2.5), 50), ((0, 3.6, 8.4), (0, 2.6, -2.2), 44), pb=1.0)
        S = PL(c, lt, 'coke')
        p, y, P = I.walk(st, 0, sd * .95, (-3.0, 0, 1.0), (-.6, 0, .2), .2)
        guy(S, 'max', p, y, P=P, expr='smug')
        for nm, x in (('wkm1', 1.2), ('wkm2', -1.3)):
            guy(S, nm, (x, 0, -2.85), 0.0, P=I.reach(nm, (x, 0, -2.85), 0.0, pz(handR='grab', head=(.35, 0, 0), torso=(.25, 0)), 'r', (x + .15, 1.36, -2.15)), expr='happy', look=(0, -.6))
        img = pld(S, 'coke')
        return datehit(img, '1940 · GERMANY', st - .05, .2, YEL, 1.6)
    c = ccu((-.6, 0, .2), k, .3, ty=.3); S = PL(c, lt, 'coke')
    h = guy(S, 'max', (-.6, 0, .2), .2, P=ST(A(st, [(0, REST), (.15, pz(armR=(1.6, .2, 1.4), handR='open', armL=(.5, .3, .6), head=(0, .1, 0)))]), st), expr='smug', talk=True)
    img = pld(S, 'coke', dof=(2.8, .06))
    return img

# ================================================================== s04 Then the war blocks the secret syrup from America. No syrup... no Coke.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'no', 2.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.9, 2.05, 2.6), (0, 2.35, -1.6), 44), ((.6, 2.0, 2.0), (0, 2.3, -1.6), 40), pb=1.0)
        S = OF(c, lt)
        P = I.reach('max', (0, 0, -1.2), 0.0, pz(handR='grab', handL='grab', head=(.15, 0, 0), torso=(.05, 0)), 'r', (.27, 1.98, -.72))
        P = I.reach('max', (0, 0, -1.2), 0.0, P, 'l', (-.27, 1.98, -.72))
        h = guy(S, 'max', (0, 0, -1.2), 0.0, P=P, expr=I.expr_blend(st, [(0, 'think'), (.9, 'shock')]), look=(0, -.5))
        tp = (np.asarray(h['hand_r']) + np.asarray(h['hand_l'])) / 2
        F.tbox(S, (tp[0], tp[1] + .17, tp[2] + .04), (.28, .19, .004), '#ffffff', F.timg('telegram', F._tele), R=np.eye(3, dtype=np.float32), faces=('+z',), em=.1)
        return ofd(S, dof=(3.2, .05))
    c = ccu((0, 0, -.2), k, .3, y=1.85, ty=-.1); S = PL(c, lt, 'stop')
    P = pv(I.kneel_sad(lt), head=(-.1, 0, 0)); P = I.reach('max', (0, 0, -.2), 0.0, P, 'r', (.16, 2.05, .28)); P = I.reach('max', (0, 0, -.2), 0.0, P, 'l', (-.18, 2.05, .26))
    guy(S, 'max', (0, 0, -.2), 0.0, P=P, expr='sad')
    img = pld(S, 'stop')
    img = grey(img, .35)
    return holo(img, S, (0, 2.9, -.2), pan_big('', 'NO SYRUP = NO COKE', None, RED, RED, '', None, 90), (440, 130), k=st / .15, col=RED)

# ================================================================== s05 His factories could close. So Max grabs whatever is left.
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'so', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.0, 10.0), (0, 3.0, -3.0), 48), ((0, 4.2, 8.6), (0, 2.6, -3.0), 44), pb=1.0)
        S = PL(c, lt, 'stop')
        for nm, x, yw in (('wkm1', -1.0, .3), ('wkm2', 1.0, -.3)):
            guy(S, nm, (x, 0, -.4), yw, P=pz(armL=(.3, .2, .4), armR=(.3, .2, .4), shrug=-.4, head=(.25, 0, 0)), expr='sad')
        img = pld(S, 'stop'); img = grey(img, .3)
        return img
    c = mid(k, BEN, .5, 6.2, 3.0, 40, 2.0); S = LB(c, lt)
    P = I.reach('max', BEN, 0.0, pz(handR='grab', handL='grab', head=(.35, 0, 0), torso=(.2, 0)), 'r', (2.05, 1.62, -2.35))
    P = I.reach('max', BEN, 0.0, P, 'l', (.85, 1.95, -2.35))
    h = guy(S, 'max', BEN, 0.0, P=ST(P, st), expr='determined', look=(0, -.5))
    pin(S, h, 'r', 'apple', 1.3)
    return lbd(S, dof=(5.5, .05))

# ================================================================== s06 Whey, the watery leftover from making cheese. Apple scraps from cider presses.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'apple', 2.6) - .12
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu((1.6, 0, -1.46), k, .3, y=2.6, ty=.0); S = LB(c, lt)
        P = I.reach('max', (1.6, 0, -1.46), 0.0, pz(handR='grab', armL=(.5, .3, .7), handL='open', head=(.1, .1, 0)), 'r', (1.85, 2.0, -.96))
        h = guy(S, 'max', (1.6, 0, -1.46), 0.0, P=ST(P, st), expr='sceptic', look=(.4, -.3))
        hp = hand(h, 'r', (0, -.08, .06)); jug(S, (hp[0] - .02, hp[1] - .16, hp[2]), .25 + .1 * math.sin(lt * 3), 1.3)
        img = lbd(S, dof=(2.8, .06))
        return holo(img, S, (1.6, 4.0, -1.46), pan_big('', 'CHEESE WATER', None, CYAN, WHT, '', None, 66), (460, 120), k=st / .15)
    c = ccu((1.6, 0, -1.46), k, -.3, y=2.6, ty=.0); S = LB(c, lt)
    P = I.reach('max', (1.6, 0, -1.46), 0.0, pz(handL='grab', armR=(.5, .3, .7), handR='open', head=(.1, -.1, 0)), 'l', (1.35, 2.0, -.96))
    h = guy(S, 'max', (1.6, 0, -1.46), 0.0, P=ST(P, st), expr='sceptic', look=(-.4, -.3))
    pin(S, h, 'l', 'apple', 1.5)
    img = lbd(S, dof=(2.8, .06))
    return img

# ================================================================== s07 He later called it "the leftovers of leftovers." Yum.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'yum', 2.9) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        a = lt * 4.0
        MX = (-.9, 0, -1.8)
        c = mid(k, MX, .4, 4.6, 3.0, 38, 2.25); S = LB(c, lt)
        P = I.reach('max', MX, 0.0, pz(handL='grab', handR='open', armR=(.5, .3, .7), head=(.1, 0, 0), torso=(.12, 0)), 'l', (-1.5 + .15 * math.cos(a), 1.95, -2.3 + .15 * math.sin(a)))
        h = guy(S, 'max', MX, 0.0, P=P, expr='smug', look=(.1, -.1), talk=True)
        hp = np.asarray(h['hand_l'], np.float32); tip = V(hp[0] - .12, 1.30, hp[2] - .08); S.rs.cap(V(*hp) + V(0, .1, 0), tip, .025, M('#8a6a4a', .6)); S.rs.ell(tip, V(.1, .04, .1), M('#8a6a4a', .6))
        img = lbd(S, dof=(4.2, .05))
        return img
    c = ccu((.6, 0, .3), k, .3, ty=.3); S = LB(c, lt)
    P1 = I.reach('wkm2', (.6, 0, .3), 0.0, pz(handR='grab', head=(-.1, 0, 0)), 'r', (.82, 2.3, .78))
    h = guy(S, 'wkm2', (.6, 0, .3), 0.0, P=ST(P1, st), expr=I.expr_blend(st, [(0, 'happy'), (.25, 'scared')]))
    pin(S, h, 'r', 'glass', 1.3)
    img = lbd(S, dof=(2.7, .06))
    return bubble(img, S, (.6, 3.6, .3), 'YUM...?', k=(st - .1) / .15, col=YEL, sz=44)

# ================================================================== s08 It needs a name. Max tells his team: use your imagination! In German: Fantasie.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'max', 1.0) - .1; t2 = Wd('s08', 'in', 3.6) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 8.0, 0, 2.9, 44, -.2, 0); S = OF(c, lt)
        h = guy(S, 'max', (0, 0, -.6), 0.0, P=ST(pz(armR=(1.3, .1, 1.0), handR='grab', head=(0, .1, 0)), st), expr='think')
        pin(S, h, 'r', 'fanta', .95)
        guy(S, 'knipp', (1.5, 0, -.2), -.5, P=pz(armL=(.6, .3, .8), head=(.1, .3, 0)), expr='think', look=(-.6, 0))
        guy(S, 'wkm1', (-1.5, 0, -.3), .5, P=pz(armR=(.9, .5, 1.6), handR='fist', head=(0, -.2, .2)), expr='think', look=(.6, 0))
        img = ofd(S)
        return img
    if i == 1:
        c = ccu((0, 0, -.6), k, .3, ty=.33); S = OF(c, lt)
        h = guy(S, 'max', (0, 0, -.6), 0.0, P=ST(A(st, [(0, REST), (.1, pz(armR=(2.0, .3, .9), handR='open', armL=(2.0, -.3, .9), handL='open', head=(0, .2, -.1)))]), st), expr='excited', talk=True)
        img = ofd(S, dof=(2.8, .06))
        return img
    c = ccu((0, 0, -.6), k, -.3, ty=.33); S = OF(c, lt)
    h = guy(S, 'max', (0, 0, -.6), 0.0, P=ST(pz(armR=(1.6, .2, 1.3), handR='open', armL=(.5, .3, .6), head=(0, .1, 0)), st), expr='happy', talk=True)
    img = ofd(S, dof=(2.8, .06))
    return holo(img, S, (0, 4.0, -.6), pan_big('', 'FANTASIE', None, YEL, YEL, '', None, 90), (440, 120), k=st / .15, col=YEL)

# ================================================================== s09 A salesman shouts: "Fanta!"
@shot('s09')
def s09(u, lt, Tn):
    c = mid(cl(lt / Tn), (.4, 0, -.4), -.4, 6.0, 2.9, 42, 2.4); S = OF(c, lt)
    t0 = Wd('s09', 'fanta', 1.0)
    Ph = {nm: I.reach(nm, pp, yy, P, 'r', (.4, 2.92, -.15)) for nm, pp, yy, P in I.high_five('knipp', 'max', (.4, 0, -.4), t0 + 1, t0, d=1.35)}
    for nm, pp, yy, P in I.high_five('knipp', 'max', (.4, 0, -.4), lt, t0, d=1.35):
        Pup = pv(P, armR=(2.8, .6, .25), handR='open', armL=(.2, .3, .4))
        P = pmix(P, Pup, ease(cl((lt - (t0 - .65)) / .35))) if lt < t0 - .3 else pmix(Pup, Ph[nm], ease(cl((lt - (t0 - .3)) / .3)))
        guy(S, nm, pp, yy, P=P, expr='laugh' if lt > t0 - .1 else 'excited', talk=(nm == 'knipp'))
    img = ofd(S)
    img = I.high_five_flash(img, lt, t0)
    return bubble(img, S, (-.2, 3.7, -.4), 'FANTA!', k=(lt - t0 + .05) / .08, col=ORG, sz=56)

# ================================================================== s10 And people actually love it. In '43, they buy three million cases.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'in', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 9.6, .3, 2.9, 46, .2, .3); S = PL(c, lt, 'fanta')
        for nm, pp, yy, P in I.group_jump(['wkm1', 'max', 'knipp'], (.3, 0, .3), st, .2, gap=1.3):
            h = guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (.3, 0, -1.0), st, .25)
        img = pld(S, 'fanta')
        return img
    c = cam(k, ((0, 3.4, 6.0), (0, 2.0, -2.1), 42), ((.8, 3.0, 4.2), (0, 2.3, -2.1), 38), pb=1.0)
    S = PL(c, lt, 'fanta')
    for j in range(min(12, 1 + int(12 * cl(st / (sd * .7))))): crate(S, (-1.6 + (j % 4) * 1.0, (j // 4) * .44, -1.0), 6, 0.0)
    MXc = (.45, 0, .2); B = (.38, 1.6, .645)
    P = I.reach('max', MXc, -.15, pz(handR='grab', handL='grab', head=(.1, 0, 0)), 'r', (.70, 1.6, .69)); P = I.reach('max', MXc, -.15, P, 'l', (.06, 1.6, .60))
    h = guy(S, 'max', MXc, -.15, P=P, expr='laugh'); S.rs.pbox(V(*B), V(.28, .2, .2), M('#a8743a', .15), Ry(-.15))
    img = pld(S, 'fanta')
    def pan(Pn):
                Pn.big(Pn.w / 2, 100, counter(10000, 3000000, st, max(sd * .75, .3)) + ' (1943)', 70, YEL)
    return holo(img, S, (0, 4.6, -1.0), pan, (480, 150), k=st / .15, col=GRN, top=30)

# ================================================================== s11 Sugar is so rare that families pour Fanta into their soup... just to sweeten it.
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'pour', 1.5) - .2; t2 = Wd('s11', 'just', 3.1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    MOM = (-1.0, 0, -1.6)
    if i == 0:
        c = two(k, 7.6, 0, 2.8, 44, -.6, 0); S = KT(c, lt)
        guy(S, 'mom43', MOM, -.5, P=pz(armL=(.6, .3, .8), head=(.2, -.2, 0)), expr='sad', look=(-.3, -.4))
        guy(S, 'kid43', (1.0, 0, -.4), -.3, P=pz(armR=(.5, .3, .6), head=(.1, 0, 0)), expr='sad')
        img = ktd(S)
        return img
    if i == 1:
        # WAOUH: mom behind the stove pours Fanta into the soup (front medium shot, slow push-in)
        MP2 = (-2.0, 0, -3.45)
        c = cam(k, ((-1.2, 3.0, 1.2), (-2.0, 2.15, -2.7), 42), ((-1.5, 2.85, .5), (-2.0, 2.1, -2.7), 38), pb=1.0)
        S = KT(c, lt)
        P = I.reach('mom43', MP2, 0.0, pz(handR='grab', armL=(.6, .3, .8), head=(.4, 0, 0), torso=(.15, 0)), 'r', (-1.52, 2.42, -2.4))
        h = guy(S, 'mom43', MP2, 0.0, P=P, expr='happy', look=(-.2, -.8))
        hp = np.asarray(hand(h, 'r', (0, 0, .05)), np.float32)
        R = Rz(2.1)
        base = hp + R @ V(0, -.2, 0)
        F.fbottle(S, tuple(base), 1.0, F.FAN40, 'FANTA', R=R)
        mth = base + R @ V(0, .52, 0)
        S.rs.cap(V(*mth), V(-2.0, 1.86, -2.45), .025, M(F.FAN40, .4, .2))
        img = ktd(S, dof=(3.6, .05))
        return hooktext(img, [('FANTA IN SOUP?!', ORNG)], st, ORNG, .17)
    c = ccu((1.0, 0, -.4), k, .3, y=1.9, ty=.15); S = KT(c, lt)
    P1 = I.reach('kid43', (1.0, 0, -.4), -.3, pz(handR='grab', head=(.05, 0, 0)), 'r', (1.10, 1.80, -.10))
    h = guy(S, 'kid43', (1.0, 0, -.4), -.3, P=ST(P1, st), expr=I.expr_blend(st, [(0, 'sceptic'), (.35, 'laugh')]))
    pin(S, h, 'r', 'spoon', 1.8)
    img = ktd(S, dof=(2.6, .06))
    return img

# ================================================================== s12 After the war, Coca-Cola takes its factories back. Fanta disappears.
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'fanta', 2.7) - .12
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.6, 3.2, 6.6), (.2, 2.3, -.4), 42), ((.6, 3.0, 5.6), (.2, 2.4, -.4), 38), pb=1.0)
        S = OF(c, lt)
        for nm, pp, yy, P in I.handshake('exec45', 'max', (.2, 0, -.4), st):
            if nm == 'exec45': P = I.reach(nm, pp, yy, P, 'l', (-.5, 2.0, .05))
            h = guy(S, nm, pp, yy, P=P, expr='smug' if nm == 'exec45' else 'nervous')
            if nm == 'exec45': S.rs.pbox(V(*hand(h, 'l', (0, .12, .06))), V(.2, .28, .004), M('#f6f4ee', .2))
        img = ofd(S)
        return img
    c = ccu(BEN, k, .3, y=2.45, ty=.1); S = LB(c, lt)
    fade = cl(1 - (st - .4) / .6)
    h = guy(S, 'max', BEN, 0.0, P=ST(pz(armR=(1.3, .1, 1.1), handR='grab' if fade > .05 else 'open', head=(.2, 0, 0)), st), expr='sad', look=(0, -.5))
    if fade > .05: pin(S, h, 'r', 'fanta', .95 * (.4 + .6 * fade))
    img = lbd(S, dof=(2.8, .06))
    img = grey(img, .5)
    return img

# ================================================================== s13 Until Italy brings it back in '55, with real oranges.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'with', 2.0) - .12
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.0, 10.4), (0, 3.0, -4.0), 48), ((.4, 3.4, 7.6), (0, 2.6, -2.5), 44), pb=1.0)
        S = PL(c, lt, 'naples')
        h = guy(S, 'ital', (-.7, 0, .2), .3, P=ST(A(st, [(0, REST), (.3, HOLDB)]), st), expr='excited'); pin(S, h, 'r', 'orange', .95)
        guy(S, 'ital2', (1.4, 0, -2.85), 0.0, P=I.reach('ital2', (1.4, 0, -2.85), 0.0, pz(handR='grab', head=(.35, 0, 0), torso=(.25, 0)), 'r', (1.55, 1.36, -2.15)), expr='happy', look=(0, -.6))
        img = pld(S, 'naples')
        return datehit(img, '1955 · ITALY', st - .05, .2, YEL, 1.6)
    c = two(k, 9.0, 0, 2.8, 44, .1, .2); S = PL(c, lt, 'naples')
    for nm, pp, yy, P in I.group_jump(['ital', 'ital2'], (.1, 0, .2), st, .1, gap=2.5):
        h = guy(S, nm, pp, yy, P=pv(P, handR='grab'), expr='laugh')
        pin(S, h, 'r', 'fruit' if nm == 'ital2' else 'orange', 1.4)
    I.confetti(S, (.1, 0, -.8), st, .15)
    img = pld(S, 'naples')
    return img

# ================================================================== s14 Today, Fanta comes in more than a hundred flavors around the world.
@shot('s14')
def s14(u, lt, Tn):
    c = two(cl(lt / Tn), 5.6, -.2, 2.7, 40, .2, .2); S = SN(c, lt)
    for nm, pp, yy, P in I.high_five('kidnow', 'kidnow2', (.2, 0, .2), lt, .6):
        kk = ease(cl((lt - .3) / .3)); kd = ease(cl((lt - 1.3) / .35)); Pt = I.reach(nm, pp, yy, P, 'r', (.2, 2.5, .5)); P = pmix(pmix(pz(armL=(.2, .3, .4), handR='open', head=(-.1, 0, 0)), Pt, kk), pv(Pt, armR=(1.3, .1, 1.0), head=(.1, 0, 0)), kd)
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
        pin(S, h, 'l', 'fanta', .9, ('#c828a0' if nm == 'kidnow2' else F.FORANGE))
    img = snd(S)
    img = I.high_five_flash(img, lt, .6)
    def pan(Pn):
                Pn.big(Pn.w / 2, 100, counter(1, 100, lt, max(Tn * .6, .3)) + '+ FLAVORS', 60, YEL)
    return holo(img, S, (.2, 4.6, .2), pan, (460, 150), k=lt / .15, col=GRN, top=30)

# ================================================================== s15 So next time you sip an orange Fanta, remember... -> LOOP to frame 0
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'remember', 1.9) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu((0, 0, .3), k, .6, y=2.25, ty=.15); S = SN(c, lt)
        sip = ease(cl(st / .6))
        P1 = I.reach('kidnow', (0, 0, .3), 0.0, pz(handR='grab', head=(-.25, 0, 0)), 'r', (.08, 1.96, .70))
        h = guy(S, 'kidnow', (0, 0, .3), 0.0, P=ST(pmix(pz(armR=(.9, .1, 1.0), handR='grab'), P1, sip), st), expr='happy')
        hp = np.asarray(hand(h, 'r', (0, 0, .06)), np.float32); Rb = Rx(-(.3 + .65 * sip))
        F.fbottle(S, tuple(hp + Rb @ V(0, -.2, 0)), 1.0, F.FORANGE, 'FANTA', R=Rb)
        return snd(S, dof=(2.7, .06))
    # LOOP: camera lands exactly on frame 0; same tilt/fill (lt - Tn) and hook text for the last 0.55 s
    kk = cl(st / sd)
    c = cam(kk, ((2.05, 3.3, 1.1), (1.8, 2.55, -2.6), 35), ((1.95, 3.15, .55), (1.8, 2.5, -2.6), 31), pb=1.0)
    return pour_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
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

