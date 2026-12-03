"""Origin Story ep11 — How was Pepsi created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e11')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import sets_v3 as V3
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e11/voice.wav'
TIM = json.load(open('/home/claude/c2e11/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e11/title_words.json'))
TITLE_W = ["HOW", "WAS", "PEPSI", "CREATED?"]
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
# ================================================================== ep11 Pepsi: wrappers + helpers
PH.update(caleb=.3, lady1=1.2, gent1=2.1, guth=.7, cokeman=1.9, kidn1=2.6, kidn2=.5, host75=1.4, taster1=2.2, taster2=.9, sovman=2.8, pepsiman=1.6, kidc1=.2, kidc2=1.5)
PBL = (60, 120, 255); PRD = (235, 60, 60)
def DR(c, lt, shake=0.0, mode='brad'):
    S = V4.scene_int(c, lt, shake); S.L.sun_col = S.L.sun_col * .6; C.drug(S, lt, mode); return S
def drd(S, dof=None): return done(S, C.drug_ground(), dof)
def OF(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); C.office(S, lt); return S
def ofd(S, dof=None): return done(S, C.office_ground(), dof)
def MK(c, lt, shake=0.0, era='75'):
    S = V4.scene_int(c, lt, shake); C.market(S, lt, era); return S
def mkd(S, dof=None): return done(S, C.market_ground(), dof)
def HB(c, lt, shake=0.0):
    S = V4.scene_out(c, lt, shake); C.harbor(S, lt); return S
def hbd(S, dof=None): return done(S, C.harbor_ground(), dof)
def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def bot_in(S, h, side='r', kind='pepsi', big=False, s=1.3):
    p = hand(h, side, (0, 0, .07)); hs = 1.45 if big else 1.0
    C.bottle(S, (p[0], p[1] - .40 * s * hs, p[2]), s, kind, None, big)
def can_in(S, h, side='r', kind='pepsi', s=1.3):
    p = hand(h, side, (0, 0, .07)); C.can(S, (p[0], p[1] - .14 * s, p[2]), s, kind)
def glass_in(S, h, side='r', s=1.3, fill=1.0):
    p = hand(h, side, (0, 0, .07)); C.glass(S, (p[0], p[1] - .13 * s, p[2]), s, fill)
def ST(P, st): return padd(P, I.settle(st, 0))
HOLDB = pz(armR=(2.3, .2, .5), handR='grab', head=(-.15, .1, 0), armL=(.4, .3, .6), handL='open')
FRONTB = pz(armR=(1.3, .1, 1.0), handR='grab', head=(.05, 0, 0))
CAL = (1.9, 0, -3.3); BEN = (-2.0, 0, -3.3); LAD = (1.0, 0, -.6); GEN = (2.8, 0, -.6)
GUP = (0, 0, -3.3); TAS = (-.5, 0, -2.85)

# ================================================================== s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.6, 3.2, 8.0), (.6, 2.6, -1), 40), ((-.2, 2.9, 6.6), (.6, 2.6, -1), 36), pb=1.0)
    S = DR(c, lt, mode='pepsi')
    T2 = TITLE_T[2]; T3 = TITLE_T[3]
    h = guy(S, 'caleb', (-.7, 0, .4), .3, P=A(lt, [(0, FRONTB), (T2, HOLDB)]), expr='excited' if lt > T2 else 'happy')
    bot_in(S, h, 'r', 'pepsi', True)
    h2 = guy(S, 'gent1', (1.3, 0, .2), -.3, P=A(lt, [(0, REST), (T3, pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.1, .5, 1.4), handL='open'))]), expr='shock' if lt > T3 else 'happy')
    glass_in(S, h2, 'r')
    img = drd(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 104, 470), ('WAS', WHT, 104, 590), ('PEPSI', PBL, 132, 730), ('CREATED?', WHT, 96, 870)]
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
        d.text((360, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st_, stroke_fill=(8, 12, 32, 255) if col != PBL else (230, 240, 255, 255))
    gl = lay.filter(ImageFilter.GaussianBlur(16))
    ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(PBL, np.float32); ga[..., 3] *= .55
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8)))
    pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if chroma > .5:
        c_ = int(chroma)
        img = np.dstack([np.roll(img[..., 0], c_, 1), img[..., 1], np.roll(img[..., 2], -c_, 1)])
    img = shakexy(img, shake, lt)
    img = flash(img, fl)
    if lt < .05: img = (img.astype(np.float32) * (lt / .05)).astype(np.uint8)
    if lt > T3 + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 11', YEL)], y=.73, k=(lt - T3 - .25) / .3)
    return img

# ================================================================== s01 Pepsi was first called... Brad's Drink. Seriously.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', "brad's", 1.3) - .12; t2 = Wd('s01', 'seriously', 2.7) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 5.6, 12.0), (1.0, 2.6, -2.5), 50), ((0, 3.4, 8.0), (1.4, 2.4, -2.5), 42), pb=1.0)
        S = DR(c, lt)
        h = guy(S, 'caleb', CAL, 0.0, P=ST(A(st, [(0, REST), (.3, FRONTB)]), st), expr='happy'); bot_in(S, h, 'r', 'brad')
        h2 = guy(S, 'lady1', LAD, -.35, P=pz(armL=(.3, .2, .5)), expr='happy', look=(.4, .1))
        img = drd(S)
        img = chips(img, [('1890s', YEL), ('USA', CYAN)], k=st / .3)
        return holo(img, S, (1.6, 4.9, -2.5), pan_big('PEPSI WAS FIRST CALLED', '???', None, CYAN, YEL, 'NAME', PBL, 76), (440, 140), k=(st - .3) / .3)
    if i == 1:
        c = ccu(CAL, k, .3, ty=.35); S = DR(c, lt)
        h = guy(S, 'caleb', CAL, 0.0, P=ST(A(st, [(0, FRONTB), (.12, HOLDB)]), st), expr='excited', talk=True); bot_in(S, h, 'r', 'brad')
        img = drd(S, dof=(2.7, .06))
        img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
        return holo(img, S, (CAL[0], 4.2, CAL[2]), pan_big('THE ORIGINAL NAME', "BRAD'S DRINK", None, ORG, YEL, '1893', YEL, 60), (480, 130), k=st / .2, col=ORG)
    c = ccu(LAD, k, -.35, ty=.33); S = DR(c, lt)
    h = guy(S, 'lady1', LAD, -.35, P=ST(A(st, [(0, REST), (.1, pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.3, -.3, 2.0), handL='open', head=(.05, .2, .1)))]), st),
            expr=I.expr_blend(st, [(0, 'sceptic'), (.5, 'laugh')]), talk=True)
    glass_in(S, h, 'r')
    img = drd(S, dof=(2.8, .06))
    return bubble(img, S, (LAD[0], 3.5, LAD[2]), 'SERIOUSLY?!', k=st / .2, col=YEL, sz=40)

# ================================================================== s02 1893 New Bern NC; pharmacist Caleb mixes sugar, water, spices, kola nuts at his soda fountain
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'pharmacist', 3.0) - .12; t2 = Wd('s02', 'mixes', 4.4) - .1; t3 = Wd('s02', 'kola', 6.2) - .3; t4 = Wd('s02', 'fountain', 7.4) - .5
    i, st, sd = sub(lt, [0, t1, t2, t3, t4]); k = st / sd
    if i == 0:
        c = cam(k, ((5.5, 4.2, 9.5), (-1.0, 3.0, -4.0), 48), ((3.0, 3.2, 7.0), (-1.0, 3.2, -4.4), 44), pb=1.0)
        S = DR(c, lt)
        guy(S, 'caleb', BEN, 0.0, P=pz(armL=(1.1, .1, 1.0), armR=(1.1, .1, 1.0), handL='flat', handR='flat', torso=(.15, 0)), expr='happy', look=(0, -.4))
        p, y, P = I.walk(st, .2, sd * .9, (4.0, 0, 1.6), GEN, -.4)
        guy(S, 'gent1', p, y, P=P, expr='happy')
        img = drd(S)
        img = datehit(img, '1893', st - .05, .3, YEL, 1.6)
        return chips(img, [('NEW BERN', CYAN), ('NORTH CAROLINA', ORG)], k=(st - .3) / .3)
    if i == 1:
        c = mid(k, BEN, .3, 5.2, 2.8, 38, 2.4); S = DR(c, lt)
        P = I.reach('caleb', BEN, 0.0, pz(handL='grab', head=(-.05, 0, 0)), 'l', (-2.6, 1.5, -2.45))
        h = guy(S, 'caleb', BEN, 0.0, P=ST(padd(P, pz(armR=(.9, .3, 1.2), handR='open')), st), expr='happy', talk=True)
        img = drd(S, dof=(5.0, .05))
        return holo(img, S, (BEN[0], 4.3, BEN[2]), pan_big('PHARMACIST', 'CALEB BRADHAM', 'New Bern drugstore', CYAN, WHT, 'RX', GRN, 48), (480, 140), k=st / .2)
    if i == 2:
        c = cam(k, ((-1.0, 3.0, .2), (-2.0, 1.6, -2.4), 42), ((-1.4, 2.8, -.2), (-1.9, 1.55, -2.35), 38), pb=1.0)
        S = DR(c, lt)
        a = lt * 5.0
        P = I.reach('caleb', BEN, 0.0, pz(handR='grab', handL='grab', head=(.35, 0, 0), torso=(.2, 0)), 'r', (-1.7 + .06 * math.cos(a), 1.78, -2.2 + .06 * math.sin(a)))
        P = I.reach('caleb', BEN, 0.0, P, 'l', (-2.3, 1.5, -2.5))
        h = guy(S, 'caleb', BEN, 0.0, P=P, expr='determined', look=(.3, -.6))
        I.prop_in_hand(S, h, 'r', 'spoon', '#c8ccd4', .5)
        img = drd(S, dof=(2.6, .05))
        def pan(Pn):
            Pn.header('SECRET RECIPE', ORG, '1893', YEL)
            rows = [('SUGAR', 'sweet', WHT), ('WATER', 'fizzy', CYAN), ('SPICES', 'vanilla...', ORG), ('KOLA NUTS', 'caffeine', GRN)]
            n = 1 + int(cl(st / max(sd + (t4 - t3), .5)) * 3.99)
            for j, r in enumerate(rows[:n]): Pn.row(54 + j * 36, r[0], r[1], r[2])
        return holo(img, S, None, pan, (480, 200), k=st / .2, col=ORG, beam=False)
    if i == 3:
        c = cam(k, ((-.6, 2.2, -.8), (-1.25, 1.3, -2.35), 36), ((-.9, 2.0, -1.2), (-1.25, 1.3, -2.35), 32), pb=1.0)
        S = DR(c, lt)
        guy(S, 'caleb', BEN, 0.0, P=I.reach('caleb', BEN, 0.0, pz(handR='grab', head=(.35, 0, 0), torso=(.2, 0)), 'r', (-1.25, 1.36, -2.35)), expr='happy', look=(.4, -.7))
        img = drd(S, dof=(1.6, .06))
        def pan(Pn):
            Pn.header('SECRET RECIPE', ORG, '1893', YEL)
            rows = [('SUGAR', 'sweet', WHT), ('WATER', 'fizzy', CYAN), ('SPICES', 'vanilla...', ORG), ('KOLA NUTS', 'caffeine', GRN)]
            for j, r in enumerate(rows): Pn.row(54 + j * 36, r[0], r[1], r[2])
        img = sparkle(img, S, (-1.2, 1.35, -2.35), st)
        return holo(img, S, None, pan, (480, 200), k=1.0, col=ORG, beam=False)
    c = cam(k, ((3.6, 3.4, 1.6), (1.8, 2.75, -2.6), 40), ((3.0, 3.2, 1.0), (1.8, 2.75, -2.6), 36), pb=1.0)
    S = DR(c, lt)
    P = I.reach('caleb', CAL, -.1, pz(handR='grab', handL='grab', head=(.15, -.2, 0)), 'r', (1.8, 2.02, -2.62))
    P = I.reach('caleb', CAL, -.1, P, 'l', (1.8, 1.6, -2.42))
    h = guy(S, 'caleb', CAL, -.1, P=ST(P, st), expr='happy', look=(-.2, -.4))
    glass_in(S, h, 'l', 1.2, cl(st / sd))
    if st > .2: S.rs.cap(V(1.8, 1.84, -2.42), V(1.8, 1.72, -2.42), .015, M('#3a160c', .5))
    img = drd(S, dof=(3.2, .05))
    return holo(img, S, (1.9, 4.0, -2.6), pan_big('SODA FOUNTAIN', 'FIZZ!', 'served by the glass', CYAN, CYAN, '5c', YEL, 70), (440, 140), k=st / .2, top=40)

# ================================================================== s03 Customers love it. He names it after himself: Brad's Drink.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'names', 1.5) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.4, 0, 2.8, 42, -.6, 1.9); S = DR(c, lt)
        sip = .5 + .5 * math.sin(st * 4)
        h = guy(S, 'lady1', LAD, .35, P=ST(pmix(pz(armR=(1.5, .1, 1.3), handR='grab'), pz(armR=(1.9, .05, 1.9), handR='grab', head=(-.2, 0, 0)), sip), st), expr='love')
        glass_in(S, h, 'r', 1.2, .7)
        h2 = guy(S, 'gent1', GEN, -.35, P=ST(A(st, [(0, REST), (.3, pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.15, .25, 1.35), handL='thumbs'))]), st), expr='laugh')
        glass_in(S, h2, 'r', 1.2, .5)
        img = drd(S)
        return holo(img, S, (1.9, 4.5, -.6), pan_big('CUSTOMERS', 'LOVE IT', None, PINK, PINK, '<3', PINK, 76), (420, 120), k=st / .25, col=PINK)
    c = mid(k, (1.9, 0, -.8), -.2, 6.6, 2.9, 44, 2.4); S = DR(c, lt)
    for nm, pp, yy, P in I.high_five('caleb', 'gent1', (1.9, 0, -.9), st, .45):
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
        if nm == 'caleb': bot_in(S, h, 'l', 'brad')
    img = drd(S)
    img = I.high_five_flash(img, st, .45)
    return holo(img, S, (1.9, 4.6, -.9), pan_big('NAMED AFTER HIMSELF', "BRAD'S DRINK", None, ORG, YEL, 'BRAD', ORG, 58), (480, 130), k=(st - .2) / .25, col=ORG)

# ================================================================== s04 1898 renames it Pepsi-Cola, helps your tummy digest
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'pepsi-cola', 2.0) - .2; t2 = Wd('s04', 'tummy', 4.0) - .5
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.6, 8.5), (0, 4.9, -4.2), 48), ((0, 4.6, 7.4), (-.2, 4.6, -4.2), 46), pb=1.0)
        S = DR(c, lt, mode='pepsi')
        guy(S, 'caleb', (-.6, 0, .3), .2, P=ST(A(st, [(0, REST), (.25, pz(armR=(2.3, .1, .5), handR='point', head=(-.4, .1, 0)))]), st), expr='excited')
        img = drd(S)
        return datehit(img, '1898', st - .05, .42, YEL, 1.4)
    if i == 1:
        c = ccu((-.6, 0, .3), k, .25, ty=.35); S = DR(c, lt, mode='pepsi')
        h = guy(S, 'caleb', (-.6, 0, .3), .2, P=ST(A(st, [(0, FRONTB), (.1, HOLDB)]), st), expr='excited', talk=True); bot_in(S, h, 'r', 'pepsi')
        img = drd(S, dof=(2.7, .06))
        img = sparkle(img, S, hand(h, 'r', (0, .1, .1)), st)
        return holo(img, S, (-.6, 4.2, .3), pan_big('NEW NAME', 'PEPSI-COLA', None, PBL, WHT, 'NEW', GRN, 66), (460, 120), k=st / .2, col=PBL)
    c = mid(k, GEN, -.3, 5.0, 2.7, 38, 2.45); S = DR(c, lt, mode='pepsi')
    rub = .05 * math.sin(st * 9)
    P = I.reach('gent1', GEN, -.3, pz(handL='open', handR='grab', armR=(1.2, .1, 1.0)), 'l', (GEN[0] - .05 + rub, 1.55, GEN[2] + .42))
    h = guy(S, 'gent1', GEN, -.3, P=P, expr='laugh', talk=False); glass_in(S, h, 'r', 1.2, .4)
    img = drd(S, dof=(2.8, .06))
    return holo(img, S, (GEN[0], 4.0, GEN[2]), pan_big('HIS CLAIM', 'HELPS DIGEST', 'from "dyspepsia" (tummy ache)', GRN, GRN, '?', YEL, 52), (440, 110), k=st / .2, col=GRN, top=20)

# ================================================================== s05 Pepsi grows fast. Hundreds of bottlers across America!
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'hundreds', 1.4) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.6, 3.2, 6.8), (.4, 2.3, -.2), 42), ((.6, 3.0, 5.8), (.4, 2.4, -.2), 38), pb=1.0)
        S = DR(c, lt, mode='pepsi')
        for nm, pp, yy, P in I.handshake('caleb', 'gent1', (.4, 0, -.2), st):
            h = guy(S, nm, pp, yy, P=P, expr='laugh')
            if nm == 'gent1': I.prop_in_hand(S, h, 'l', 'paper')
        img = drd(S)
        return holo(img, S, (.4, 4.6, -.2), pan_big('PEPSI GROWS', 'FAST', 'new bottlers sign up', GRN, GRN, 'DEAL', GRN, 76), (440, 140), k=st / .2, col=GRN)
    c = two(k, 10.0, .3, 2.9, 44, .2, .3); S = DR(c, lt, mode='pepsi')
    for nm, pp, yy, P in I.group_jump(['lady1', 'caleb', 'gent1'], (.3, 0, .2), st, .25):
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (.3, 0, -1.2), st, .3)
    img = drd(S)
    def pan(Pn):
        Pn.header('PEPSI BOTTLERS', GRN, 'USA', CYAN)
        Pn.big(Pn.w / 2, 100, 'HUNDREDS!' if st > sd * .5 else counter(1, 200, st, max(sd * .5, .3)), 60, YEL)
    return holo(img, S, (.3, 4.8, .2), pan, (440, 150), k=st / .2, col=GRN, top=30)

# ================================================================== s06 after WWI sugar prices go crazy; Caleb buys tons; price crashes
def sugar_graph(Pn, prog, crash):
    Pn.header('SUGAR PRICE', ORG, 'AFTER WW1', YEL)
    x0, y0, x1 = 30, 170, Pn.w - 30
    pts = []
    for j in range(41):
        f = j / 40
        if f > prog: break
        y = 150 - 110 * (f ** 2.2) if f < .7 else 150 - 110 * (.7 ** 2.2) - 30 * (f - .7) / .3
        if crash > 0 and f > .7: y = lerp(y, 160, cl(crash))
        pts.append((x0 + (x1 - x0) * f, y))
    if len(pts) > 1: Pn.line(pts, (RED if crash > 0 else GRN) + (255,), 5)
    Pn.big(Pn.w - 90, 70, 'CRASH!' if crash > .3 else 'UP UP UP', 30, RED if crash > .3 else GRN)
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'sugar', 1.6) - .25; t2 = Wd('s06', 'caleb', 3.6) - .15; t3 = Wd('s06', 'crashes', 6.2) - .45
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-4.0, 3.6, 7.0), (0, 2.4, -2.0), 46), ((-2.6, 3.0, 6.0), (0, 2.6, -2.0), 42), pb=1.0)
        S = DR(c, lt, mode='sugar')
        guy(S, 'caleb', (0, 0, .2), 0.0, P=ST(pz(armR=(.9, .3, 1.2), handR='open', armL=(.3, .2, .5)), st), expr='think', talk=True)
        img = drd(S)
        img = datehit(img, 'AFTER WW1', st - .05, .3, ORG, 1.2)
        return chips(img, [('1919-1920', YEL), ('SUGAR', WHT)], k=(st - .2) / .3)
    if i == 1:
        c = cam(k, ((1.4, 3.4, 4.6), (-.2, 3.0, -.4), 40), ((.9, 3.3, 3.9), (-.2, 3.05, -.4), 36), pb=1.0)
        S = DR(c, lt, mode='sugar')
        guy(S, 'caleb', (-.2, 0, -.4), .2, P=ST(A(st, [(0, REST), (.2, pz(armR=(2.2, .2, .6), handR='point', head=(-.2, .1, 0)))]), st), expr='shock')
        img = drd(S, dof=(4.0, .05))
        return holo(img, S, None, lambda Pn: sugar_graph(Pn, cl(st / sd * 1.3), 0), (520, 200), k=st / .2, col=ORG, beam=False)
    if i == 2:
        c = cam(k, ((-1.6, 3.4, 4.6), (-3.2, 2.7, -.8), 42), ((-2.0, 3.3, 4.0), (-3.2, 2.75, -.8), 38), pb=1.0); S = DR(c, lt, mode='sugar')
        p0 = (-3.0, 0, -.4); R0 = Ry(.5); SC = np.asarray(p0, np.float32) + R0 @ V(0, 1.65, .62)
        P = pz(handL='grab', handR='grab', torso=(-.06, 0), head=(-.1, .2, 0), lean=(-.05, 0.))
        P = I.reach('caleb', p0, .5, P, 'r', tuple(SC + R0 @ V(.36, 0, 0))); P = I.reach('caleb', p0, .5, P, 'l', tuple(SC + R0 @ V(-.36, 0, 0)))
        h = guy(S, 'caleb', p0, .5, P=ST(P, st), expr='excited', talk=True); C.sugar_sack(S, (SC[0], SC[1] - .336, SC[2]), .8, .5)
        img = drd(S, dof=(3.8, .05))
        return holo(img, S, None, pan_big('CALEB BUYS', 'TONS OF SUGAR', 'before it gets pricier', YEL, WHT, 'BIG BET', ORG, 50), (480, 140), k=st / .2, col=YEL, beam=False)
    c = ccu((-.2, 0, -.2), k, .3, ty=.36); S = DR(c, lt, mode='sugar', shake=.5 if st > .3 else 0)
    h = guy(S, 'caleb', (-.2, 0, -.2), .1, P=padd(SHOCK, pz(lean=(-.15 * ease(cl((st - .5) / .3)), 0.), bob=-.1 * ease(cl((st - .5) / .3)))), expr=I.expr_blend(st, [(0, 'nervous'), (.35, 'shock')]))
    img = drd(S, dof=(2.7, .06))
    img = sweat(img, S, h['head'], lt, 1, 3)
    return holo(img, S, None, lambda Pn: sugar_graph(Pn, 1.0, cl(st / .6)), (520, 200), k=1.0, col=RED, beam=False)

# ================================================================== s07 Pepsi goes bankrupt. Caleb goes back to his pharmacy.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'caleb', 1.6) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.8, 2.4, 6.0), (0, 1.6, -.2), 42), ((.3, 2.2, 4.8), (0, 1.6, -.2), 38), pb=1.0)
        S = DR(c, lt, mode='broke')
        guy(S, 'caleb', (0, 0, -.2), 0.0, P=I.kneel_sad(lt), expr='sad', ph=0)
        img = drd(S)
        img = grey(img, .45)
        img = chips(img, [('1923', RED), ('PEPSI', CYAN)], k=st / .3)
        return holo(img, S, (0, 3.6, -.2), pan_big('PEPSI GOES', 'BANKRUPT', None, RED, RED, '$0', RED, 58), (440, 120), k=(st - .2) / .2, col=RED)
    c = mid(k, BEN, -.3, 5.0, 2.8, 38, 2.4); S = DR(c, lt, mode='pharm')
    P = I.reach('caleb', BEN, 0.0, pz(handL='grab', handR='grab', head=(.25, 0, 0), torso=(.15, 0), shrug=-.3), 'l', (-2.3, 1.5, -2.5))
    P = I.reach('caleb', BEN, 0.0, P, 'r', (-1.7, 1.48, -2.2))
    guy(S, 'caleb', BEN, 0.0, P=P, expr='tired', look=(0, -.5))
    img = drd(S, dof=(5.0, .05))
    return holo(img, S, (BEN[0], 4.3, BEN[2]), pan_big('BACK TO', 'THE PHARMACY', 'Caleb mixes medicine again', CYAN, WHT, 'RX', GRN, 52), (480, 140), k=st / .2)

# ================================================================== s08 Candy boss Charles Guth buys Pepsi. Still losing money.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'buys', 1.8) - .15; t2 = Wd('s08', 'still', 2.8) - .25
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((2.5, 3.6, 8.0), (0, 2.6, -1.5), 46), ((1.2, 3.1, 6.5), (0, 2.5, -1.0), 42), pb=1.0)
        S = OF(c, lt)
        p, y, P = I.walk(st, 0, sd * .85, (-1.6, 0, .8), (-.4, 0, -.4), .2)
        h = guy(S, 'guth', p, y, P=pmix(P, pv(P, armR=(.35, .15, .5), handR='grab'), 1.0), expr='smug')
        I.prop_in_hand(S, h, 'r', 'box', '#c82a4a', .55)
        img = ofd(S)
        img = chips(img, [('1931', YEL), ('LOFT CANDY', PINK)], k=st / .3)
        return holo(img, S, (-.4, 4.4, -.4), pan_big('CANDY BOSS', 'CHARLES GUTH', 'Loft candy stores', PINK, WHT, 'BOSS', PINK, 52), (480, 140), k=(st - .2) / .25, col=PINK)
    if i == 1:
        c = ccu((-.4, 0, -.4), k, .3, ty=.35); S = OF(c, lt)
        h = guy(S, 'guth', (-.4, 0, -.4), .2, P=ST(A(st, [(0, FRONTB), (.1, HOLDB)]), st), expr='smug', talk=True); bot_in(S, h, 'r', 'pepsi')
        img = ofd(S, dof=(2.7, .06))
        return holo(img, S, (-.4, 4.2, -.4), pan_big('PEPSI', 'NEW OWNER', 'bought out of bankruptcy', GRN, WHT, 'SOLD', GRN, 62), (480, 140), k=st / .2, col=GRN)
    c = cam(k, ((.8, 3.0, 4.4), (0, 2.0, -2.6), 40), ((.4, 2.9, 3.6), (0, 2.0, -2.6), 36), pb=1.0)
    S = OF(c, lt)
    P = I.reach('guth', GUP, 0.0, pz(handL='flat', handR='flat', head=(.3, 0, 0), torso=(.12, 0), shrug=.4), 'l', (-.5, 1.32, -2.0))
    P = I.reach('guth', GUP, 0.0, P, 'r', (.5, 1.32, -2.0))
    h = guy(S, 'guth', GUP, 0.0, P=P, expr='nervous', look=(0, -.6))
    img = ofd(S, dof=(3.6, .05))
    img = sweat(img, S, h['head'], lt, 1, 2)
    def pan(Pn):
        Pn.header('PEPSI ACCOUNTS', RED, 'LOSING', RED)
        Pn.big(Pn.w / 2, 100, '-$' + counter(1000, 99000, st, max(sd, .3)), 58, RED)
    return holo(img, S, (0, 4.4, -2.4), pan, (440, 150), k=st / .2, col=RED)

# ================================================================== s09 Legend: offers to sell it to Coca-Cola... Coca-Cola says no thanks
GU2 = (-1.0, 0, -.3); CK2 = (1.0, 0, -.3)
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'and', 2.6) - .1; t2 = Wd('s09', 'no', 3.8) - .3
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.0, -.2, 2.9, 42, -.3, 0); S = OF(c, lt)
        P = I.reach('guth', GU2, 1.0, pz(handR='grab', head=(-.05, .2, 0), lean=(.08, 0.)), 'r', (-.2, 1.85, -.05))
        h = guy(S, 'guth', GU2, 1.0, P=ST(P, st), expr='nervous', smile=.5, talk=True); bot_in(S, h, 'r', 'pepsi')
        guy(S, 'cokeman', CK2, -1.0, P=ST(pz(armL=(.3, .2, .5)), st), expr='sceptic')
        img = ofd(S)
        img = chips(img, [('LEGEND SAYS', YEL)], k=st / .3)
        return holo(img, S, (0, 4.5, -.3), pan_big('FOR SALE', 'PEPSI', 'to Coca-Cola?', YEL, PBL, '?', YEL, 80), (420, 140), k=(st - .2) / .25, col=YEL)
    if i == 1:
        c = ccu(CK2, k, -.3, ty=.35); S = OF(c, lt)
        h = guy(S, 'cokeman', CK2, -.6, P=ST(A(st, [(0, REST), (.15, ARMS_CROSSED)]), st), expr='smug', talk=True)
        img = ofd(S, dof=(2.7, .06))
        return bubble(img, S, (CK2[0], 3.5, CK2[2]), 'NO THANKS.', k=(st - .1) / .2, col=RED, who='COCA-COLA', sz=40)
    c = ccu(GU2, k, .3, ty=.35); S = OF(c, lt)
    h = guy(S, 'guth', GU2, .5, P=ST(A(st, [(0, pz(armL=(1.2, .1, 1.0), handL='grab', handR='open')), (.15, padd(FACEPALM, pz(handL='grab', armL=(.9, .2, 1.0))))]), st), expr='sad')
    bot_in(S, h, 'l', 'pepsi')
    img = ofd(S, dof=(2.7, .06))
    return holo(img, S, (GU2[0], 4.2, GU2[2]), pan_big('COCA-COLA', 'SAYS NO', None, RED, RED, 'NOPE', RED, 74), (420, 120), k=st / .2, col=RED)

# ================================================================== s10 crazy trick: bigger bottle, twice the cola, same five cents
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'bigger', 2.0) - .3; t2 = Wd('s10', 'twice', 3.3) - .2; t3 = Wd('s10', 'same', 4.3) - .3
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((.0, 3.2, 5.0), (0, 2.4, -1.6), 42), ((-.5, 3.0, 4.2), (0, 2.5, -1.6), 38), pb=1.0)
        S = OF(c, lt)
        h = guy(S, 'guth', (0, 0, -.4), 0.0, P=ST(A(st, [(0, THINK), (.5, pz(armR=(2.4, .3, .4), handR='point', armL=(.9, .3, 1.2), handL='open', head=(-.2, 0, 0)))]), st),
                expr=I.expr_blend(st, [(0, 'think'), (.5, 'excited')]))
        img = ofd(S, dof=(3.6, .05))
        img = burst(img, 360, 360, st - .5, YEL)
        return holo(img, S, (0, 4.4, -.4), pan_big('NEW IDEA', 'A CRAZY TRICK', None, YEL, YEL, '!', YEL, 44), (440, 120), k=(st - .4) / .2, col=YEL)
    if i == 1:
        c = cam(k, ((.5, 2.6, 1.6), (0, 2.0, -1.9), 38), ((.2, 2.5, 1.2), (0, 2.05, -1.9), 36), pb=1.0)
        S = OF(c, lt)
        C.bottle(S, (-.2, 1.29, -1.85), 1.3, 'coke', None, False)
        gs = ease(cl(st / .4))
        C.bottle(S, (.2, 1.29, -1.85), 1.3, 'pepsi', None, gs > .5)
        img = ofd(S, dof=(2.4, .05))
        def pan(Pn):
            Pn.header('BOTTLE SIZE', CYAN, 'x2', GRN)
            Pn.row(60, 'USUAL BOTTLE', '6 OZ', WHT); Pn.row(100, 'PEPSI', '12 OZ', GRN)
        return holo(img, S, None, pan, (440, 150), k=st / .2, beam=False, top=40)
    if i == 2:
        c = mid(k, (0, 0, -.4), -.3, 5.4, 2.9, 40, 2.4); S = OF(c, lt)
        h = guy(S, 'guth', (0, 0, -.4), 0.0, P=ST(I.reach('guth', (0, 0, -.4), 0.0, pz(handR='grab', head=(.05, 0, 0)), 'r', (.15, 2.35, .2)), st), expr='laugh', talk=True); bot_in(S, h, 'r', 'pepsi', True)
        img = ofd(S, dof=(2.7, .06))
        img = sparkle(img, S, hand(h, 'r', (0, .2, .1)), st)
        return holo(img, S, (0, 4.3, -.4), pan_big('TWICE THE COLA', 'x2', None, GRN, GRN, '12 OZ', GRN, 90), (400, 120), k=st / .2, col=GRN, top=20)
    c = cam(k, ((.5, 2.3, -.3), (0, 1.4, -1.85), 30), ((.3, 2.1, -.6), (0, 1.4, -1.85), 26), pb=1.0)
    S = OF(c, lt); S.L.sun_col = S.L.sun_col * .55
    guy(S, 'guth', GUP, 0.0, P=I.reach('guth', GUP, 0.0, pz(handR='flat', head=(.35, 0, 0)), 'r', (.1, 1.32, -2.0)), expr='happy')
    spin = st * 8 * math.exp(-st * 1.5)
    C.nickel(S, (0, 1.425, -1.70), 1.9, Ry(spin + .6) @ Rx(PI / 2))
    img = ofd(S, dof=(1.9, .05))
    img = sparkle(img, S, (0, 1.4, -1.70), st)
    return holo(img, S, (0, 2.2, -1.70), pan_big('SAME PRICE', '5 CENTS', 'one nickel', YEL, YEL, '5c', YEL, 76), (420, 130), k=st / .2, col=YEL)

# ================================================================== s11 People go wild. "Twice as much for a nickel!"
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'twice', 1.2) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 9.0, .2, 2.7, 44, .4, .2); S = DR(c, lt, mode='pepsi')
        for nm, pp, yy, P in I.group_jump(['kidn1', 'lady1', 'kidn2'], (.2, 0, .3), st, .2):
            h = guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (.2, 0, -.6), st, .2)
        img = drd(S)
        return holo(img, S, (.2, 5.3, .3), pan_big('PEOPLE', 'GO WILD', None, PINK, YEL, 'WOW', PINK, 80), (420, 120), k=(st - .1) / .2, col=PINK)
    c = cam(k, ((.2, 2.5, 6.4), (0, 1.9, .2), 42), ((0, 2.4, 5.6), (0, 2.0, .2), 40), pb=1.0)
    S = DR(c, lt, mode='pepsi')
    for j, (nm, x, yw) in enumerate((('kidn1', -.6, .3), ('kidn2', .6, -.3))):
        h = guy(S, nm, (x, 0, .2), yw, P=ST(A(st, [(0, FRONTB), (.1 + .1 * j, pv(HOLDB, armR=(2.1 + .2 * math.sin(lt * 6 + j), .2, .5)))]), st), expr='laugh', talk=j == 0)
        bot_in(S, h, 'r', 'pepsi', True, 1.1)
    img = drd(S, dof=(4.6, .05))
    return holo(img, S, (0, 4.0, .2), pan_big('THE JINGLE', 'TWICE AS MUCH', 'for a nickel!', YEL, YEL, 'RADIO', CYAN, 44), (460, 140), k=st / .2, col=YEL)

# ================================================================== s12 1975 Pepsi Challenge: blindfolded taste two colas... many pick Pepsi
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'blindfolded', 2.2) - .15; t2 = Wd('s12', 'two', 3.6) - .3; t3 = Wd('s12', 'many', 5.0) - .4
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    HOST = (1.55, 0, -.75)
    if i == 0:
        c = cam(k, ((0, 4.6, 10.0), (0, 3.6, -3.5), 48), ((0, 3.4, 7.4), (0, 2.8, -2.5), 42), pb=1.0)
        S = MK(c, lt)
        guy(S, 'host75', HOST, -.6, P=ST(A(st, [(0, REST), (.3, HOLD_UP)]), st), expr='excited', talk=True)
        guy(S, 'taster1', TAS, 0.0, P=pz(armL=(.3, .2, .5)), expr='happy')
        img = mkd(S)
        img = datehit(img, '1975', st - .05, .3, YEL, 1.4)
        return holo(img, S, (0, 5.2, -2.0), pan_big('TV + STORES', 'THE PEPSI CHALLENGE', None, PBL, WHT, 'LIVE', RED, 34), (500, 120), k=(st - 1.3) / .25, col=PBL)
    if i == 1:
        c = ccu(TAS, k, .3, ty=.35); S = MK(c, lt)
        P = I.reach('taster1', TAS, 0.0, pz(handR='grab', head=(.05, 0, 0)), 'r', (-.5, 1.62, -1.8))
        h = guy(S, 'taster1', TAS, 0.0, P=P, expr='think', talk=False)
        C.blindfold(S, h['head'], 0.0)
        img = mkd(S, dof=(2.7, .06))
        return holo(img, S, (TAS[0], 4.1, TAS[2]), pan_big('THE RULE', 'BLINDFOLDED', 'no labels, no logos', CYAN, WHT, 'BLIND', CYAN, 58), (460, 140), k=st / .2)
    if i == 2:
        c = cam(k, ((0, 3.0, 1.9), (0, 2.3, -1.85), 46), ((0, 2.9, 1.5), (0, 2.3, -1.85), 44), pb=1.0)
        S = MK(c, lt)
        guy(S, 'taster1', TAS, 0.0, P=I.reach('taster1', TAS, 0.0, pz(handL='grab'), 'l', (-.5, 1.55, -1.8)), expr='think')
        img = mkd(S, dof=(2.7, .05))
        def pan(Pn):
            Pn.header('TASTE TEST', CYAN, '2 COLAS', YEL)
            Pn.big(Pn.w * .27, 100, 'COLA Q', 40, WHT); Pn.big(Pn.w / 2, 100, 'vs', 28, YEL); Pn.big(Pn.w * .73, 100, 'COLA M', 40, WHT)
        return holo(img, S, None, pan, (460, 150), k=st / .2, beam=False)
    c = mid(k, (.8, 0, -1.0), .2, 6.4, 2.9, 44, 2.4); S = MK(c, lt)
    for nm, pp, yy, P in I.high_five('taster1', 'host75', (.6, 0, -.6), st, .4):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = mkd(S)
    img = I.high_five_flash(img, st, .4)
    return holo(img, S, (.6, 4.6, -.6), pan_big('THE RESULT', 'MANY PICK PEPSI!', None, GRN, PBL, 'WIN', GRN, 38), (480, 130), k=(st - .2) / .25, col=GRN)

# ================================================================== s13 Coca-Cola panics. The Cola Wars begin!
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'the', 1.3) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu((0, 0, -.4), k, .3, ty=.36); S = OF(c, lt, shake=.6)
        h = guy(S, 'cokeman', (0, 0, -.4), 0.0, P=ST(A(st, [(0, REST), (.1, SCARED)]), st), expr='scared', mshape='wavy')
        img = ofd(S, dof=(2.7, .06))
        img = sweat(img, S, h['head'], lt, 1, 3); img = sweat(img, S, h['head'], lt + .5, -1, 2)
        return holo(img, S, (0, 4.2, -.4), pan_big('COCA-COLA', 'PANICS', None, RED, RED, '!!!', RED, 84), (420, 120), k=st / .2, col=RED)
    c = cam(k, ((0, 2.6, 5.4), (0, 2.3, -.4), 42), ((0, 2.6, 5.2), (0, 2.3, -.4), 40), pb=1.0)
    S = MK(c, lt, era='now', shake=.4)
    h = guy(S, 'pepsiman', (-.85, 0, -.4), .7, P=ST(pz(armR=(.75, .1, .8), handR='grab', armL=(.4, .6, 1.4), handL='fist', lean=(.1, 0.), head=(-.05, -.2, 0)), st), expr='determined')
    can_in(S, h, 'r', 'pepsi')
    h2 = guy(S, 'cokeman', (.85, 0, -.4), -.7, P=ST(pz(armR=(.75, .1, .8), handR='grab', armL=(.4, .6, 1.4), handL='fist', lean=(.1, 0.), head=(-.05, .2, 0)), st), expr='angry')
    can_in(S, h2, 'r', 'coke')
    img = mkd(S, dof=(4.6, .05))
    img = burst(img, 360, 600, st - .1, (255, 255, 255))
    def pan(Pn):
        Pn.header('IT BEGINS', YEL, 'WAR', RED)
        Pn.big(Pn.w / 2, 100, 'THE COLA WARS', 50, YEL)
    return holo(img, S, (0, 4.4, -.4), pan, (460, 150), k=st / .2, col=YEL)

# ================================================================== s14 1989: Pepsi trades soda with the Soviet Union, gets old warships... for scrap
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'trades', 1.5) - .2; t2 = Wd('s14', 'warships', 3.8) - .6; t3 = Wd('s14', 'scrap', 5.3) - .5
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-6.0, 6.0, 12.0), (0, 2.0, -8.0), 50), ((-3.0, 4.6, 10.0), (0, 2.2, -8.0), 46), pb=1.0)
        S = HB(c, lt)
        guy(S, 'pepsiman', (-.8, 0, .6), .3, P=pz(armL=(.3, .2, .5)), expr='happy')
        guy(S, 'sovman', (.9, 0, .4), -.3, P=HANDS_HIPS, expr='smug')
        img = hbd(S)
        img = datehit(img, '1989', st - .05, .3, YEL, 1.2)
        return chips(img, [('PEPSI', CYAN), ('SOVIET UNION', RED)], k=(st - .2) / .3)
    if i == 1:
        c = cam(k, ((-.6, 3.2, 6.6), (0, 2.3, 0), 42), ((.6, 3.0, 5.6), (0, 2.4, 0), 38), pb=1.0)
        S = HB(c, lt)
        for nm, pp, yy, P in I.handshake('pepsiman', 'sovman', (0, 0, 0), st):
            h = guy(S, nm, pp, yy, P=P, expr='laugh')
            if nm == 'pepsiman': can_in(S, h, 'l', 'pepsi')
        img = hbd(S)
        def pan(Pn):
            Pn.header('THE TRADE', YEL, 'DEAL', GRN)
            Pn.big(Pn.w * .27, 100, 'SODA', 44, PBL); Pn.big(Pn.w / 2, 100, '<>', 34, YEL); Pn.big(Pn.w * .73, 100, 'SHIPS', 44, WHT)
        return holo(img, S, (0, 4.6, 0), pan, (460, 150), k=st / .2, col=YEL)
    if i == 2:
        c = cam(k, ((-4.0, 4.0, 2.0), (-2.0, 1.6, -12.0), 44), ((2.0, 3.6, 1.5), (3.0, 1.6, -14.0), 42), pb=1.0)
        S = HB(c, lt)
        img = hbd(S)
        return holo(img, S, (0, 6.0, -12.0), pan_big('PEPSI GETS', 'OLD WARSHIPS', 'and submarines!', ORG, WHT, 'NAVY?!', ORG, 54), (480, 140), k=st / .2, col=ORG)
    c = ccu((-.6, 0, .4), k, .3, ty=.35); S = HB(c, lt)
    h = guy(S, 'pepsiman', (-.6, 0, .4), .2, P=ST(A(st, [(0, REST), (.1, SHRUG)]), st), expr='laugh', talk=True)
    img = hbd(S, dof=(2.7, .06))
    return holo(img, S, (-.6, 4.2, .4), pan_big('SOLD FOR', 'SCRAP', 'not a real navy :)', CYAN, WHT, 'LOL', YEL, 84), (420, 140), k=st / .2)

# ================================================================== s15 Today Pepsi is sold in more than 200 countries
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'more', 1.6) - .3
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.2, -.2, 2.8, 44, .3, 0); S = MK(c, lt, era='now')
        for j, (nm, x, yw) in enumerate((('kidc1', -.8, .35), ('kidc2', .8, -.35))):
            sip = .5 + .5 * math.sin(st * 4 + j * 2)
            P1 = I.reach(nm, (x, 0, .3), yw, pz(handR='grab', head=(-.2, 0, 0)), 'r', (x + .42 * math.sin(yw), 1.80, .3 + .42 * math.cos(yw)))
            h = guy(S, nm, (x, 0, .3), yw, P=ST(pmix(pz(armR=(.9, .1, 1.0), handR='grab'), P1, sip), st), expr='happy')
            can_in(S, h, 'r', 'pepsi', 1.2)
        img = mkd(S)
        return chips(img, [('TODAY', GRN), ('PEPSI', CYAN)], k=st / .3)
    c = mid(k, (0, 0, .2), 0, 7.2, 2.9, 44, 2.4); S = MK(c, lt, era='now')
    names = ['sovman', 'pepsiman', 'host75']; ps = [np.asarray((x, 0, .2), np.float32) for x in (-1.0, 0.0, 1.0)]
    for j, nm in enumerate(names):
        P = pz(handL='open', handR='open', armL=(2.6, .45, .4), armR=(2.6, .45, .4), head=(-.1, 0, 0))
        if j < 2: P = I.reach(nm, tuple(ps[j]), 0.0, P, 'r', tuple(ps[j + 1] + V(-.32, 2.40, -.10)))
        if j > 0: P = I.reach(nm, tuple(ps[j]), 0.0, P, 'l', tuple(ps[j - 1] + V(.32, 2.40, -.10)))
        P['_ia'] = 1.0; guy(S, nm, tuple(ps[j]), 0.0, P=P, expr='laugh')
    img = mkd(S)
    def pan(Pn):
        Pn.header('SOLD IN', GRN, 'WORLD', CYAN)
        Pn.big(Pn.w / 2, 100, counter(1, 200, st, max(sd * .7, .3)) + '+ COUNTRIES', 46, YEL)
    return holo(img, S, (0, 4.6, .2), pan, (460, 150), k=st / .2, col=GRN)

# ================================================================== s16 From Brad's Drink in a tiny pharmacy... to Coca-Cola's biggest rival
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'to', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 3.4, 6.6), (.9, 2.4, -1.5), 44), ((0, 3.0, 5.4), (.9, 2.5, -1.5), 40), pb=1.0)
        S = DR(c, lt)
        for nm, pp, yy, P in I.hug('caleb', 'lady1', (.9, 0, -.4), st, d=1.25):
            if nm == 'caleb':
                P = pv(P, head=(.05, 0, 0)); P = I.reach('caleb', pp, yy, P, 'r', (pp[0] + 1.45, 2.0, pp[2] - .2)); P = I.reach('caleb', pp, yy, P, 'l', (pp[0] + 1.45, 2.0, pp[2] + .2))
            if nm == 'lady1':
                P = pv(P, head=(-.1, 0, 0)); P = I.reach('lady1', pp, yy, P, 'r', (pp[0] - 1.45, 2.1, pp[2] - .2)); P = I.reach('lady1', pp, yy, P, 'l', (pp[0] - 1.45, 2.1, pp[2] + .2))
            guy(S, nm, pp, yy, P=P, expr='love')
        img = drd(S)
        img = grey(img, .25)
        return holo(img, S, (.9, 4.4, -.4), pan_big('1893', "BRAD'S DRINK", 'a tiny pharmacy', ORG, YEL, 'THEN', ORG, 58), (460, 140), k=st / .2, col=ORG)
    c = two(k, 7.4, .2, 3.0, 44, .2, 0); S = MK(c, lt, era='now')
    for nm, pp, yy, P in I.piggyback('cokeman', 'pepsiman', (0, 0, .2), st):
        if nm == 'pepsiman':
            pp = (0.0, 0, -.5); P = pv(P, legL=(-.7, 1.3), legR=(-.7, 1.3), bob=.75); P = I.reach('pepsiman', pp, yy, P, 'l', (.30, 2.45, .05)); P = pv(P, handL='open')
        else:
            P = pv(P, handL='open', handR='open'); P = I.reach('cokeman', pp, yy, P, 'r', (-.45, 1.6, -.15)); P = I.reach('cokeman', pp, yy, P, 'l', (.45, 1.6, -.15))
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
    img = mkd(S)
    def pan(Pn):
        Pn.header('NOW', GRN, 'RIVALS', RED)
        Pn.big(Pn.w * .28, 100, 'PEPSI', 46, PBL); Pn.big(Pn.w / 2, 100, 'vs', 28, YEL); Pn.big(Pn.w * .72, 100, 'COKE', 46, RED)
    return holo(img, S, (0, 5.2, .2), pan, (460, 150), k=st / .2, col=YEL)

# ================================================================== s17 sip a Pepsi, it almost belonged to Coke. What next? Comments.
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'remember', 1.4) - .1; t2 = Wd('s17', 'what', 3.4) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (0, 0, .2); c = ccu(p, k, .3, y=2.35, ty=.3); S = MK(c, lt, era='now')
        sip = ease(cl(st / .5))
        P1 = I.reach('kidc1', p, 0.0, pz(handR='grab', head=(-.2, 0, 0)), 'r', (.05, 1.80, .62))
        h = guy(S, 'kidc1', p, 0.0, P=ST(pmix(pz(armR=(.9, .1, 1.0), handR='grab'), P1, sip), st), expr='happy')
        can_in(S, h, 'r', 'pepsi', 1.2)
        img = mkd(S, dof=(2.7, .06))
        return chips(img, [('NEXT TIME', CYAN), ('SIP', PBL)], k=st / .3)
    if i == 1:
        c = two(k, 6.8, 0, 2.9, 42, -.3, 0); S = OF(c, lt)
        P = I.reach('guth', GU2, 1.0, pz(handR='grab', head=(-.05, .2, 0)), 'r', (-.2, 1.85, -.05))
        h = guy(S, 'guth', GU2, 1.0, P=P, expr='nervous'); bot_in(S, h, 'r', 'pepsi')
        guy(S, 'cokeman', CK2, -1.0, P=ARMS_CROSSED, expr='smug')
        img = ofd(S)
        img = grey(img, .3)
        return holo(img, S, (0, 4.5, -.3), pan_big('IT ALMOST BELONGED TO', 'COKE', None, RED, RED, '!', RED, 84), (460, 130), k=st / .2, col=RED)
    c = cam(k, ((0, 3.6, 10.6), (0, 2.4, .2), 48), ((0, 3.3, 10.0), (0, 2.5, .2), 46), pb=1.0)
    S = MK(c, lt, era='now')
    for j, (nm, x, yw) in enumerate((('caleb', -1.65, .35), ('guth', -.55, .12), ('host75', .55, -.12), ('kidc1', 1.65, -.35))):
        h = guy(S, nm, (x, 0, .2 + .2 * (j % 2)), yw, P=ST(pv(wave(lt + j * .4), handR='open'), st), expr='laugh')
    img = mkd(S)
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

