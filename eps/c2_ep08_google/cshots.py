"""Origin Story ep8 — How was Google created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e08')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import sets_v3 as V3
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e08/voice.wav'
TIM = json.load(open('/home/claude/c2e08/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e08/title_words.json'))
TITLE_W = ["HOW", "WAS", "GOOGLE", "CREATED?"]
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

# ================================================================== Google: sets, props, helpers (ep8, v4)
import sets_v4 as V4
import interact as I
PH.update(larry=.4, sergey=1.7, sean=2.6, andy=1.3, exboss=.7, stud1=2.0, stud2=.9)
LAR = (-.9, 0, .5); SER = (.9, 0, .5)
GCOL = [(66, 133, 244), (219, 68, 55), (244, 180, 0), (66, 133, 244), (15, 157, 88), (219, 68, 55)]
def DO(c, lt, shake=0.0, **kw):
    S = V4.scene_int(c, lt, shake); kw.setdefault('screens', ('code', 'code', 'code')); V4.dorm96(S, lt, **kw); return S
def dodone(S, dof=None): return done(S, V4.dorm_ground(), dof)
def GA(c, lt, shake=0.0, **kw):
    S = V4.scene_int(c, lt, shake); V4.garage98(S, lt, **kw); return S
def gadone(S, dof=None): return done(S, V4.garage_ground(), dof)
def PO(c, lt, shake=0.0, **kw):
    S = V4.scene_out(c, lt, shake); S.look = dict(base='dusk', bg=.35, expo=.72); V4.porch98(S, lt, **kw); return S
def podone(S, dof=None): return done(S, V4.porch_ground(), dof)
def GP(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); V4.gplex(S, lt); return S
def gpdone(S, dof=None): return done(S, V4.gplex_ground(), dof)
def EX(c, lt, shake=0.0):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); V3.office80(S, lt, view='alps', cans=False)
    V4.string_lights(S, (-7.6, 7.4, -3.9), (7.6, 7.4, -3.9), 18, .5, lt, ('#ffcf6a',))
    V4.floor_clutter(S, -7.0, -4.6, -3.4, -1.0, 4, 12)
    return S
def exdone(S, dof=None): return done(S, V3.office80_floor(), dof)
def campus_ground():
    g1 = r3.hexc('#5a9a4a'); g2 = r3.hexc('#4e9042'); path = r3.hexc('#d8c8a8')
    def f(x, z):
        n = SX._hash(np.floor(x / 1.3), np.floor(z / 1.3), 7.0)
        col = np.where((n < .5)[:, None], g1[None], g2[None])
        col = np.where(((np.abs(z - .4) < 1.3) | (np.abs(x - 2.5) < 1.0))[:, None], path[None] * (.92 + .08 * n)[:, None], col)
        return col.astype(np.float32)
    return f
def CA(c, lt, shake=0.0):
    S = V4.scene_out(c, lt, shake)
    V4.outside_campus(S, -3.5, lt)
    for x in (-4.6, 4.8): V4.bike(S, (x, 0, -1.2), .4, '#2a6ac8' if x < 0 else '#c8302a')
    for x in (-7.5, 7.5): V4.palm(S, x, -2.6, 7.5, int(abs(x)))
    return S
def cadone(S, dof=None): return done(S, campus_ground(), dof)
import r3

def mid(k, p, side=0.0, dist=5.6, h=2.7, fov=40, ty=2.35):
    a = ((p[0] + side - .5, h + .25, p[2] + dist), (p[0], ty - .05, p[2]), fov + 2)
    b = ((p[0] + side + .4, h, p[2] + dist - 1.0), (p[0], ty, p[2]), fov)
    return cam(k, a, b, pb=1.0)
def two(k, dist=7.2, side=0.0, h=2.8, fov=42, z=.5, x=0.0):
    return cam(k, ((x + side - .8, h + .3, z + dist), (x, 2.3, z), fov + 2), ((x + side + .6, h, z + dist - 1.2), (x, 2.4, z), fov), pb=1.0)
def wide(k, key, set_):
    p, g, f = V4.CAMS4[set_][key]
    a = ((p[0] - .8, p[1] + .3, p[2] + .8), g, f + 2); b = ((p[0] + .8, p[1], p[2] - .6), g, f)
    return cam(k, a, b, pb=1.0)
def gword(P, cx, cy, sz, txt='Google'):
    x = cx - P.tlen(txt, sz) / 2
    for j, ch in enumerate(txt):
        P.text(x, cy, ch, sz, GCOL[j % 6], 'lm', 'xb'); x += P.tlen(ch, sz)
def drives(S):
    for j in range(3): S.rs.pbox(V(4.6 + .3 * j, 1.32, -2.3), V(.03, .14, .3), M('#8a8e96', .7), Rx(0))
def site_tex(kind, st=0.0):
    def f(P):
        if kind == 'backrub':
            P.rr((0, 0, P.w, P.h), 0, fill=(236, 232, 222, 255))
            P.text(P.w / 2, 90, 'BackRub', 70, (120, 60, 40), 'mm', 'xb')
            P.rr((120, 190, P.w - 120, 236), 6, fill=(255, 255, 255, 255), ol=(90, 90, 100, 255), wd=3)
            P.text(P.w / 2, 300, 'Stanford University  -  1996', 22, (90, 90, 100), 'mm', 'semi')
        else:
            P.rr((0, 0, P.w, P.h), 0, fill=(250, 250, 252, 255))
            n = len('google.com'); m = int(cl(st / 1.0) * n)
            P.rr((60, 80, P.w - 60, 140), 12, fill=(255, 255, 255, 255), ol=(160, 160, 170, 255), wd=3)
            P.text(84, 110, 'www.' + 'google.com'[:m] + ('|' if (st * 3) % 1 < .5 else ''), 34, (30, 30, 40), 'lm', 'xb')
            if st > 1.2: gword(P, P.w / 2, 260, 90)
    return f
def typing_at(nm, pos, yaw, kb, t):
    """both hands ON the keyboard (IK) with small finger taps"""
    P = pz(head=(.3, 0, 0), torso=(.12, 0), handL='flat', handR='flat')
    s = .02 * math.sin(t * 17); s2 = .02 * math.sin(t * 13 + 1)
    P = I.reach(nm, pos, yaw, P, 'r', (kb[0] + .2, kb[1] + .06 + abs(s), kb[2]))
    P = I.reach(nm, pos, yaw, P, 'l', (kb[0] - .2, kb[1] + .06 + abs(s2), kb[2]))
    return P
def cheque_pan(st):
    def f(P):
        P.rr((14, 52, P.w - 14, P.h - 14), 10, fill=(236, 244, 230, 255), ol=(90, 140, 90, 255), wd=2)
        P.text(34, 78, 'PAY TO THE ORDER OF', 13, (60, 90, 60), 'lm', 'semi')
        P.text(34, 108, 'Google Inc.', 30, (20, 30, 60), 'lm', 'xb')
        P.text(P.w - 34, 108, '$100,000', 34, (20, 120, 50), 'rm', 'xb')
        P.text(34, 148, 'AUG 1998', 13, (60, 90, 60), 'lm', 'semi')
        P.line([(P.w - 200, 150), (P.w - 160, 140), (P.w - 120, 152), (P.w - 60, 138)], (30, 30, 80, 255), 3)
        P.header('THE CHECK', GRN, '1998', YEL)
    return f

# ================================================================== s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.4, 2.9, 7.6), (0, 2.6, 0), 40), ((-.3, 2.75, 6.4), (0, 2.6, 0), 36), pb=1.0)
    S = DO(c, lt)
    T3 = TITLE_T[3]
    guy(S, 'larry', LAR, .3, P=A(lt, [(0, REST), (TITLE_T[2], pv(POINT, handR='point')), (T3, CHEER)]), expr='excited' if lt > T3 else 'smug')
    guy(S, 'sergey', SER, -.3, P=A(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3))), (T3, SHOCK)]), expr='shock' if lt > T3 else 'sceptic')
    img = dodone(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 104, 470), ('WAS', WHT, 104, 590), ('GOOGLE', None, 124, 720), ('CREATED?', WHT, 96, 860)]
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
        fz = int(sz * s); f = fnt(fz, 'black'); st_ = max(7, fz // 12)
        if col is None:
            tw = d.textlength(txt, font=f); x = 360 - tw / 2
            for j, ch in enumerate(txt):
                d.text((x + 6, y + 10), ch, font=f, fill=(0, 0, 0, 160), anchor='lm', stroke_width=st_, stroke_fill=(0, 0, 0, 160))
                d.text((x, y), ch, font=f, fill=GCOL[j] + (255,), anchor='lm', stroke_width=st_, stroke_fill=(8, 12, 32, 255)); x += d.textlength(ch, font=f)
        else:
            d.text((366, y + 10), txt, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 160))
            d.text((360, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st_, stroke_fill=(8, 12, 32, 255))
    gl = lay.filter(ImageFilter.GaussianBlur(16))
    ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(CYAN, np.float32); ga[..., 3] *= .55
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8)))
    pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if chroma > .5:
        c_ = int(chroma)
        img = np.dstack([np.roll(img[..., 0], c_, 1), img[..., 1], np.roll(img[..., 2], -c_, 1)])
    img = shakexy(img, shake, lt)
    img = flash(img, fl)
    if lt < .05: img = (img.astype(np.float32) * (lt / .05)).astype(np.uint8)
    if lt > T3 + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 8', YEL)], y=.73, k=(lt - T3 - .25) / .3)
    return img

# ================================================================== s01 college project, terrible name BackRub
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'terrible', 2.3) - .3; t2 = Wd('s01', 'backrub', 3.4) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = wide(k, 'main', 'dorm96'); S = DO(c, lt)
        p, y, P = I.walk(st, 0, 1.0, (-2.2, 0, .9), (-.6, 0, .5), .3)
        h = guy(S, 'larry', p, y, P=padd(P, I.settle(st, 0)), expr='happy', talk=True); I.prop_in_hand(S, h, 'l', 'book', '#2a4a8a')
        guy(S, 'sergey', (1.0, 0, .4), -.3, P=A(st, [(0, REST), (.4, pv(wave(lt), handR='open'))]), expr='excited')
        img = dodone(S)
        img = chips(img, [('1996', YEL), ('STANFORD', RED)], k=st / .3)
        return holo(img, S, (0, 3.9, .4), pan_big('IT STARTED AS', 'A COLLEGE PROJECT', 'two PhD students', CYAN, WHT, 'SCHOOL', YEL, 44), (500, 150), k=(st - .25) / .3)
    if i == 1:
        p = (.4, 0, .5); c = ccu(p, k, -.3); S = DO(c, lt)
        guy(S, 'sergey', p, -.2, P=A(st, [(0, REST), (.1, FACEPALM)]), expr=I.expr_blend(st, [(0, 'sceptic'), (.2, 'tired')]))
        img = dodone(S, dof=(4.6, .06))
        return chips(img, [('TERRIBLE NAME', RED)], k=st / .25)
    c = cam(k, ((.6, 3.0, 1.0), (-.1, 1.85, -2.8), 40), ((.3, 2.8, .4), (-.1, 1.85, -2.8), 34), pb=1.0)
    S = DO(c, lt, screens=('code', 'code', 'code'))
    monitor(S, paint_tex('backrub', site_tex('backrub')), (-.1, 1.75, -2.45), 0.0)
    img = dodone(S, dof=(3.2, .05))
    return holo(img, S, (-.1, 2.9, -2.4), pan_big('ITS FIRST NAME', 'BACKRUB', 'yes, really.', RED, RED, '1996', YEL, 80), (480, 160), k=st / .2, col=RED)

# ================================================================== s02 1995 Stanford, Sergey shows Larry around
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'a', 2.6) - .2; t2 = Wd('s02', 'larry', 5.0) - .25
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.5, 3.4, 10.5), (0, 3.6, -3), 50), ((.6, 3.0, 9.0), (0, 3.8, -3), 46), pb=1.0)
        S = CA(c, lt)
        for j, nm in enumerate(('stud1', 'stud2')):
            p, y, P = I.walk(st + j * .5, 0, 3.0, (-3.5 + 7 * j, 0, .8 - 1.4 * j), (3.5 - 7 * j, 0, .6 - 1.4 * j))
            h = guy(S, nm, p, y, P=P, expr='happy'); I.prop_in_hand(S, h, 'r', 'book', ('#7a2a2a', '#2a5a3a')[j])
        img = cadone(S)
        img = chips(img, [('1995', YEL)], k=st / .3)
        return holo(img, S, (0, 4.6, -1), pan_big('CALIFORNIA', 'STANFORD', 'University', RED, WHT, 'USA', CYAN, 70), (480, 160), k=(st - .3) / .3, col=RED)
    if i == 1:
        c = two(k, 9.6, .3, x=-.4)
        S = CA(c, lt)
        ps, ys, Ps = I.walk(st, 0, sd * .8, (-1.6, 0, .9), (.8, 0, .5), -.4)
        Ps = pmix(Ps, pv(POINT, handR='point', armR=(1.6, -.6, .2)), cl((st - sd * .6) / .3))
        guy(S, 'sergey', ps, ys, P=Ps, expr='excited', talk=True)
        pl, yl, Pl = I.walk(st, .2, sd, (-2.9, 0, 1.0), (-.9, 0, .6), .5)
        h = guy(S, 'larry', pl, yl, P=Pl, expr='nervous'); I.prop_in_hand(S, h, 'l', 'bag', '#3a3a48')
        img = cadone(S)
        return holo(img, S, (.9, 4.1, .5), pan_big('CAMPUS TOUR GUIDE', 'SERGEY BRIN', 'student, 21', CYAN, WHT, 'GUIDE', YEL, 56), (500, 150), k=(st - .2) / .3)
    c = cam(k, ((-1.6, 3.0, 6.4), (-.2, 2.6, .5), 42), ((-1.2, 2.9, 5.6), (-.2, 2.7, .5), 38), pb=1.0)
    S = CA(c, lt)
    for nm, p, y, P in I.handshake('larry', 'sergey', (0, 0, .5), st):
        guy(S, nm, p, y, P=P, expr='happy' if nm == 'sergey' else 'nervous', talk=(nm == 'sergey'))
    img = cadone(S, dof=(5.2, .05))
    return holo(img, S, (-.6, 4.1, .5), pan_big('THE NEW GUY', 'LARRY PAGE', 'new student, 22', GRN, WHT, 'NEW', GRN, 56), (480, 150), k=(st - .1) / .3, col=GRN)

# ================================================================== s03 they argue; perfect start for a friendship
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'perfect', 1.9) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.8, -.2); S = CA(c, lt)
        Pl = A(st, [(0, REST), (.1, pv(POINT, handR='point')), (.9, pz(armL=(.8, .6, 1.4), armR=(.8, .6, 1.4), handL='open', handR='open', shrug=.8))])
        Ps = A(st, [(0, REST), (.4, HANDS_HIPS), (1.2, pv(POINT, handR='point'))])
        guy(S, 'larry', (-1.35, 0, .5), .55, P=padd(Pl, pz()), expr='angry', talk=st < .9)
        guy(S, 'sergey', (1.35, 0, .5), -.55, P=padd(Ps, pz()), expr='angry', talk=st >= .9)
        img = cadone(S)
        img = bubble(img, S, (-1.35, 3.5, .5), 'WRONG!', k=st / .2, col=RED)
        if st > .9: img = bubble(img, S, (1.35, 3.5, .5), 'NO, YOU!', k=(st - .9) / .2, col=ORG)
        return chips(img, [('ARGUE ABOUT EVERYTHING', RED)], k=st / .25)
    c = cam(k, ((-.5, 3.0, 6.4), (0, 2.5, .5), 42), ((.4, 2.8, 5.4), (0, 2.6, .5), 38), pb=1.0)
    S = CA(c, lt)
    for nm, p, y, P in I.shoulders(['larry', 'sergey'], (0, 0, .5), st):
        guy(S, nm, p, y, P=P, expr='laugh')
    img = cadone(S, dof=(5.4, .05))
    return holo(img, S, (0, 4.1, .5), pan_big('PERFECT START FOR A', 'FRIENDSHIP', None, PINK, PINK, 'BFF', YEL, 70), (480, 140), k=st / .25, col=PINK)

# ================================================================== s04 Larry's idea: rank pages by links, like votes
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'rank', 1.6) - .2; t2 = Wd('s04', 'like', 4.6) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (0, 0, .5); c = ccu(p, k, .3); S = DO(c, lt)
        guy(S, 'larry', p, 0, P=A(st, [(0, THINK), (sd * .6, pz(armR=(2.6, .3, .3), handR='point', armL=(.5, .4, .8), head=(-.15, 0, 0)))]),
            expr=I.expr_blend(st, [(0, 'think'), (sd * .6, 'excited')]), talk=True)
        img = dodone(S, dof=(4.6, .06))
        return holo(img, S, (0, 3.9, .5), pan_big("LARRY'S IDEA", 'WILD', None, YEL, YEL, 'IDEA', YEL, 80), (420, 130), k=(st - .2) / .25, col=YEL)
    if i == 1:
        c = cam(k, ((3.8, 3.6, 1.4), (-.2, 1.8, -1.9), 46), ((3.4, 3.3, .9), (-.2, 1.8, -1.9), 42), pb=1.0)
        S = DO(c, lt)
        kb = (-.1, 1.27, -2.2); pos = (-.1, 0, -1.35)
        guy(S, 'larry', pos, PI + .1, P=padd(sitp(typing_at('larry', pos, PI + .1, (-.1, 1.87, -2.2), lt)), pz(legL=(-1.25, -1.6), legR=(-1.25, -1.6))), expr='determined')
        img = dodone(S, dof=(3.6, .05))
        def pan(P):
            P.header('PAGE RANK', CYAN, 'LINKS', GRN)
            cx = [90, 230, 370, 510]; cy = 150
            for j, x in enumerate(cx):
                P.rr((x - 45, cy - 30, x + 45, cy + 30), 8, fill=(255, 255, 255, 30), ol=CYAN + (255,), wd=2)
                P.text(x, cy, 'PAGE', 13, WHT, 'mm', 'xb')
            kk = cl(st / (sd * .8))
            for j, x in enumerate((90, 230, 510)):
                if kk > j * .3: P.line([(x, cy - 32), (370, cy - 32 - 40 * (1 - abs(x - 370) / 400)), (370, cy - 32)], GRN + (255,), 3)
            P.text(370, 210, 'MOST LINKED = #1', 15, YEL, 'mm', 'xb')
        return holo(img, S, (-.1, 3.4, -2.2), pan, (580, 230), k=st / .25)
    c = two(k, 7.0, .2); S = DO(c, lt)
    guy(S, 'larry', LAR, .3, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='open'))]), expr='excited', talk=True)
    guy(S, 'sergey', SER, -.3, P=A(st, [(0, REST), (.3, THUMBS)]), expr='happy')
    img = dodone(S)
    def pan(P):
        P.header('LINKS = VOTES', GRN, 'RANKING', YEL)
        for j, (a, n) in enumerate((('PAGE A', 9), ('PAGE B', 5), ('PAGE C', 2))):
            v = int(n * cl(st / .8)); P.row(58 + j * 38, '#%d  %s' % (j + 1, a), '%d votes' % v, GRN if j == 0 else CYAN)
    return holo(img, S, (0, 4.0, .5), pan, (460, 180), k=st / .2, col=GRN)

# ================================================================== s05 dorm room, hard drives in LEGO case
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'on', 2.0) - .2; t2 = Wd('s05', 'lego', 4.0) - .4
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = wide(k, 'wide', 'dorm96'); S = DO(c, lt)
        for nm, x in (('larry', -.1), ('sergey', 2.5)):
            pos = (x, 0, -1.35); kb = (x - .1, 1.27, -2.2)
            guy(S, nm, pos, PI + .1, P=padd(sitp(typing_at(nm, pos, PI + .1, (x - .1, 1.87, -2.2), lt + x)), pz(legL=(-1.25, -1.6), legR=(-1.25, -1.6))), expr='determined')
        img = dodone(S)
        return holo(img, S, (0, 4.8, -2.0), pan_big('SEARCH ENGINE HQ', 'A DORM ROOM', None, CYAN, WHT, 'ROOM 360', YEL, 50), (480, 130), k=(st - .2) / .3)
    if i == 1:
        c = cam(k, ((2.2, 3.3, 2.4), (5.2, 2.0, -1.8), 50), ((2.6, 3.1, 1.8), (5.2, 2.0, -1.8), 46), pb=1.0)
        S = DO(c, lt); drives(S)
        pos = (6.3, 0, -1.7); y = -PI / 2 - .25
        P = I.reach('larry', pos, y, pz(head=(.35, 0, 0), torso=(.2, 0), handR='grab', handL='open', armL=(.4, .3, .5)), 'r', (5.4, 1.55 + .3 * (1 - cl(st / .8)), -2.0))
        h = guy(S, 'larry', pos, y, P=P, expr='happy'); hp = np.asarray(h['hand_r']); S.rs.pbox(V(hp[0], hp[1] - .12, hp[2]), V(.03, .14, .3), M('#8a8e96', .7), Ry(0))
        img = dodone(S, dof=(3.4, .05))
        return chips(img, [('CHEAP HARD DRIVES', CYAN), ('x10', YEL)], k=st / .25)
    c = cam(k, ((3.0, 2.6, 1.2), (4.9, 1.1, -2.3), 40), ((3.6, 2.2, .3), (4.9, 1.1, -2.3), 34), pb=1.0)
    S = DO(c, lt); drives(S)
    img = dodone(S, dof=(3.0, .05))
    return holo(img, S, (4.9, 2.9, -2.3), pan_big('THE CASE IS MADE OF', 'LEGO BRICKS', 'real story', YEL, YEL, 'LEGO', RED, 64), (500, 150), k=st / .2, col=YEL)

# ================================================================== s06 eats the internet, slows Stanford's network
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'slows', 1.9) - .25
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.4, 3.1, 2.6), (-.1, 1.9, -2.6), 40), ((.2, 2.9, 1.6), (-.1, 1.9, -2.6), 34), pb=1.0)
        S = DO(c, lt)
        img = dodone(S, dof=(3.8, .05))
        def pan(P):
            P.header('DATA DOWNLOADED', RED, 'HUNGRY', RED)
            v = counter(10, 9999, st, sd)
            P.big(P.w / 2, 110, v + ' GB', 54, YEL)
            P.rr((40, 150, P.w - 40, 172), 8, fill=(255, 255, 255, 20)); P.rr((40, 150, 40 + (P.w - 80) * cl(st / sd), 172), 8, fill=RED + (255,))
        return holo(img, S, (-.1, 3.0, -2.4), pan, (460, 190), k=st / .2, col=RED)
    c = two(k, 7.2, -.3, z=.6); S = CA(c, lt)
    h = guy(S, 'stud1', (-1.0, 0, .6), .3, P=A(st, [(0, pv(HOLD_UP, handR='grab')), (.6, pv(HOLD_UP, handR='grab', armL=(1.6, .9, .5), handL='open'))]), expr='angry', talk=False)
    I.prop_in_hand(S, h, 'r', 'laptop')
    h2 = guy(S, 'stud2', (1.0, 0, .6), -.3, P=A(st, [(0, REST), (.3, pv(SHRUG))]), expr='tired'); I.prop_in_hand(S, h2, 'l', 'phone')
    img = cadone(S)
    def pan(P):
        P.header('STANFORD NETWORK', RED, 'SLOW', RED)
        P.big(P.w / 2, 100, 'LOADING' + '.' * (int(lt * 3) % 4), 40, WHT)
        P.rr((40, 140, P.w - 40, 160), 8, fill=(255, 255, 255, 20)); P.rr((40, 140, 40 + (P.w - 80) * .08 * (1 + math.sin(lt)), 160), 8, fill=RED + (255,))
    return holo(img, S, (0, 4.0, .6), pan, (460, 180), k=st / .2, col=RED)

# ================================================================== s07 new name: googol = 1 + 100 zeros
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'a', 1.2) - .2; t2 = Wd('s07', "that's", 3.4) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.0, .3); S = DO(c, lt)
        guy(S, 'larry', LAR, .3, P=A(st, [(0, REST), (.1, THINK)]), expr='think')
        guy(S, 'sergey', SER, -.3, P=A(st, [(0, REST), (.2, FACEPALM)]), expr='tired')
        img = dodone(S)
        return holo(img, S, (0, 4.0, .5), pan_big('BACKRUB?', 'NEW NAME NEEDED', None, RED, WHT, '!!', RED, 38), (480, 120), k=st / .2, col=RED)
    if i == 1:
        c = two(k, 8.6, -.2); S = DO(c, lt)
        p, y, P = I.walk(st, 0, .9, (2.6, 0, 1.2), (1.1, 0, .7), -.5)
        P = pmix(P, pv(HOLD_UP, handR='grab'), cl((st - .8) / .3))
        h = guy(S, 'sean', p, y, P=P, expr='excited', talk=True); I.prop_in_hand(S, h, 'r', 'paper')
        guy(S, 'larry', (-1.0, 0, .5), .5, P=A(st, [(0, REST), (.6, pz(armL=(.6, .3, 1.2), armR=(.6, .3, 1.2)))]), expr='happy')
        img = dodone(S)
        img = bubble(img, S, (1.1, 3.6, .7), '"GOOGOL"?', k=(st - .7) / .2, col=YEL)
        return chips(img, [('A FRIEND', GRN)], k=st / .25)
    p = (0, 0, .5); c = ccu(p, k, -.3); S = DO(c, lt)
    h = guy(S, 'sean', p, -.1, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='grab'))]), expr='smug', talk=True); I.prop_in_hand(S, h, 'r', 'paper')
    img = dodone(S, dof=(4.6, .06))
    def pan(P):
        P.header('GOOGOL =', YEL, 'MATH', CYAN)
        n = int(cl(st / (sd * .8)) * 100)
        P.big(P.w / 2, 96, '1' + '0' * min(n, 16) + ('...' if n > 16 else ''), 30, WHT)
        P.text(P.w / 2, 150, '1 followed by %d zeros' % n, 18, YEL, 'mm', 'xb')
    return holo(img, S, (0, 3.9, .5), pan, (500, 180), k=st / .2, col=YEL)

# ================================================================== s08 misspelled: Google. typo stays forever
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'google', 1.4) - .3; t2 = Wd('s08', 'the', 2.6) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.2, 3.2, .9), (-.1, 1.75, -2.45), 40), ((.1, 3.0, .2), (-.1, 1.75, -2.45), 34), pb=1.0)
        S = DO(c, lt, screens=('code', 'code', 'code'))
        monitor(S, paint_tex('type', site_tex('type', st), static=False, t=st), (-.1, 1.75, -2.45), 0.0)
        img = dodone(S, dof=(3.2, .05))
        return chips(img, [('MISSPELLED', RED)], k=st / .25)
    if i == 1:
        c = cam(k, ((.3, 2.7, .2), (-.1, 1.85, -2.6), 34), ((.1, 2.5, -.6), (-.1, 1.85, -2.6), 30), pb=1.0)
        S = DO(c, lt, screens=('code', 'code', 'code'))
        monitor(S, paint_tex('type2', site_tex('type', 2.0)), (-.1, 1.75, -2.45), 0.0)
        img = dodone(S, dof=(2.4, .04))
        def pan(P):
            P.header('THE NAME', CYAN, 'TYPO', RED)
            P.text(P.w / 2 - 110, 100, 'GOOGOL', 34, (200, 200, 210), 'mm', 'xb')
            xmark(P, P.w / 2 - 110, 100, 22, RED, st / .3)
            if st > .25: gword(P, P.w / 2 + 120, 100, 40)
        return holo(img, S, (-.1, 2.7, -2.4), pan, (500, 160), k=st / .15)
    c = cam(k, ((.4, 3.0, 5.8), (0, 2.7, .5), 42), ((-.3, 2.8, 4.9), (0, 2.8, .5), 38), pb=1.0)
    S = DO(c, lt)
    for nm, p, y, P in I.high_five('larry', 'sergey', (0, 0, .5), st, .35):
        if abs(st - .35) < .35: P = I.reach(nm, p, y, P, 'r', (0.0, 3.6, .5))
        guy(S, nm, p, y, P=P, expr='laugh')
    img = dodone(S, dof=(5.0, .05))
    img = I.high_five_flash(img, st, .35)
    return holo(img, S, (0, 4.2, .5), pan_big('THE TYPO STAYS', 'FOREVER', None, GRN, YEL, 'GOOGLE', GRN, 76), (460, 130), k=(st - .2) / .25, col=GRN)

# ================================================================== s09 1998 porch demo, $100k check to Google Inc.
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'writes', 3.5) - .3; t2 = Wd('s09', 'made', 5.6) - .5
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = wide(k, 'main', 'porch98'); S = PO(c, lt)
        h = guy(S, 'larry', (-1.0, 0, .3), .5, P=pz(armR=(1.2, .1, .7), armL=(.35, -.15, .3), handR='grab', handL='open', head=(.1, .2, 0)), expr='nervous', talk=True); I.prop_in_hand(S, h, 'r', 'laptop')
        guy(S, 'sergey', (-1.9, 0, .1), .4, P=A(st, [(0, REST), (.5, pv(POINT, handR='point'))]), expr='excited')
        guy(S, 'andy', (1.2, 0, .5), -.6, P=A(st, [(0, ARMS_CROSSED), (sd * .7, THINK)]), expr=I.expr_blend(st, [(0, 'sceptic'), (sd * .7, 'think')]))
        img = podone(S)
        img = chips(img, [('1998', YEL), ('A DEMO', CYAN)], k=st / .3)
        return holo(img, S, (1.2, 4.1, .5), pan_big('THE INVESTOR', 'ANDY B.', 'tech billionaire', CYAN, WHT, 'RICH', GRN, 64), (460, 140), k=(st - .5) / .3)
    if i == 1:
        p = (.3, 0, .5); c = ccu(p, k, .3); S = PO(c, lt)
        P = A(st, [(0, REST), (.1, pz(head=(.4, 0, 0), torso=(.1, 0), handL='flat', handR='grab'))])
        P = I.reach('andy', p, -.1, P, 'l', (.12, 2.05, 1.0)); P = I.reach('andy', p, -.1, P, 'r', (.38 + .05 * math.sin(st * 14), 2.12, 1.0))
        h = guy(S, 'andy', p, -.1, P=P, expr='smug')
        S.rs.pbox(V(.25, 2.08, 1.0), V(.24, .12, .006), M('#e4f0dc', .2), Rx(-1.1))
        hr = np.asarray(h['hand_r']); S.rs.cap(V(*hr), V(*(hr + np.array([-.04, -.13, .03]))), .015, M('#202030', .5))
        img = podone(S, dof=(4.6, .06))
        return holo(img, S, (.3, 3.9, .5), pan_big('HE WRITES A CHECK', '$100,000', None, GRN, GRN, '$$$', YEL, 80), (460, 130), k=st / .2, col=GRN)
    c = two(k, 7.8, .2); S = PO(c, lt)
    h = guy(S, 'andy', (.9, 0, .5), -.5, P=pv(HOLD_UP, handR='grab', armR=(1.4, -.4, .4)), expr='happy', talk=False); I.prop_in_hand(S, h, 'r', 'paper', '#e4f0dc')
    guy(S, 'larry', (-.9, 0, .5), .5, P=A(st, [(0, REST), (.2, pz(armL=(.6, .3, 1.2), armR=(.6, .3, 1.2)))]), expr='shock')
    img = podone(S)
    return holo(img, S, (0, 4.1, .5), cheque_pan(st), (540, 200), k=st / .2, col=GRN)

# ================================================================== s10 Google Inc. doesn't exist yet
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'they', 2.2) - .25
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        p = (0, 0, .5); c = ccu(p, k, -.3); S = PO(c, lt)
        h = guy(S, 'larry', p, 0, P=A(st, [(0, pv(HOLD_UP, handR='grab')), (.6, pv(SHOCK, handR='grab'))]), expr=I.expr_blend(st, [(0, 'happy'), (.6, 'shock')]))
        I.prop_in_hand(S, h, 'r', 'paper', '#e4f0dc')
        img = podone(S, dof=(4.6, .06))
        def pan(P):
            P.header('SEARCHING COMPANY...', RED, 'ERROR', RED)
            P.big(P.w / 2, 90, 'GOOGLE INC.', 40, WHT)
            if st > .6: P.text(P.w / 2, 140, "DOESN'T EXIST YET", 22, RED, 'mm', 'xb')
        return holo(img, S, (0, 3.9, .5), pan, (460, 170), k=st / .2, col=RED)
    c = two(k, 6.8, -.2); S = PO(c, lt)
    h = guy(S, 'sergey', (.9, 0, .5), -.4, P=padd(SHOCK, I.fall_back(st, .15)), expr='shock')
    h2 = guy(S, 'larry', (-.9, 0, .5), .4, P=pv(SHRUG, handR='grab'), expr='nervous'); I.prop_in_hand(S, h2, 'r', 'paper', '#e4f0dc')
    img = podone(S)
    return holo(img, S, (-.9, 4.0, .5), pan_big('CASH IT?', "CAN'T!", None, RED, RED, 'NOPE', RED, 80), (420, 120), k=st / .2, col=RED)

# ================================================================== s11 create company, garage, washer, ping-pong, dreams
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'move', 1.6) - .25; t2 = Wd('s11', 'a', 4.0, 1) - .2; t3 = Wd('s11', 'big', 6.0) - .3
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = two(k, 6.8, .2); S = PO(c, lt)
        h = guy(S, 'larry', (-.9, 0, .5), .4, P=A(st, [(0, REST), (.1, pz(armR=(1.1, .1, 1.2), handR='grab', head=(.35, 0, 0), torso=(.15, 0)))]), expr='determined')
        I.prop_in_hand(S, h, 'r', 'paper')
        guy(S, 'sergey', (.9, 0, .5), -.4, P=A(st, [(0, REST), (.3, THUMBS)]), expr='happy')
        img = podone(S)
        return holo(img, S, (0, 4.0, .5), pan_big('SEPT 1998', 'GOOGLE INC.', 'company created', GRN, WHT, 'NEW', GRN, 60), (480, 140), k=st / .2, col=GRN)
    if i == 1:
        c = wide(k, 'door', 'garage98'); S = GA(c, lt)
        p, y, P = I.walk(st, 0, sd, (-.2, 0, -3.2), (-.2, 0, -.4), .2)
        bc = (p[0], 1.95, p[2] + .45); S.rs.pbox(V(*bc), V(.3, .22, .22), M('#c89a5a', .15), Ry(y))
        P = pv(P, handR='flat', handL='flat')
        P = I.reach('larry', p, y, P, 'r', (bc[0] - .32, bc[1], bc[2])); P = I.reach('larry', p, y, P, 'l', (bc[0] + .32, bc[1], bc[2]))
        h = guy(S, 'larry', p, y, P=P, expr='excited')
        img = gadone(S)
        img = chips(img, [("A FRIEND'S GARAGE", CYAN), ('MENLO PARK', YEL)], k=st / .3)
        return img
    if i == 2:
        if st < sd / 2: c = cam(k * 2, ((-1.8, 3.2, 3.4), (-4.4, 2.2, -2.6), 50), ((-2.2, 3.0, 2.8), (-4.4, 2.2, -2.6), 46), pb=1.0)
        else: c = cam((st - sd / 2) / (sd / 2), ((3.0, 3.0, 3.8), (5.6, 1.1, .6), 44), ((3.4, 2.8, 3.2), (5.6, 1.1, .6), 40), pb=1.0)
        S = GA(c, lt)
        pos = (-3.8, 0, -2.1)
        P = I.reach('sergey', pos, -1.2, pz(handR='flat', head=(.2, 0, 0)), 'r', (-4.6, 2.1, -3.0))
        guy(S, 'sergey', pos, -1.2, P=P, expr='laugh')
        img = gadone(S, dof=(3.2, .05))
        return holo(img, S, (-5.0, 3.4, -3.3), pan_rows('THE OFFICE', [('WASHING MACHINE', 'YES', GRN), ('PING-PONG TABLE', 'YES', GRN)], CYAN, 'GARAGE', YEL), (460, 160), k=st / .2)
    c = cam(k, ((.6, 3.2, 6.6), (0, 2.8, .4), 42), ((-.3, 3.0, 5.6), (0, 3.0, .4), 38), pb=1.0)
    S = GA(c, lt)
    for nm, p, y, P in I.piggyback('larry', 'sergey', (0, 0, .4), st):
        if nm == 'larry':
            P = I.reach('larry', p, y, P, 'r', (p[0] - .35, 2.45, p[2] + .35)); P = I.reach('larry', p, y, P, 'l', (p[0] + .35, 2.45, p[2] + .35))
        guy(S, nm, p, y, P=P, expr='laugh')
    img = gadone(S, dof=(5.6, .05))
    return holo(img, S, (0, 4.8, .4), pan_big('AND...', 'BIG DREAMS', None, PINK, YEL, 'DREAM', PINK, 56), (460, 130), k=st / .2, col=PINK)

# ================================================================== s12 plot twist: try to sell Google to Excite < $1M
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'they', 2.2) - .3; t2 = Wd('s12', 'for', 5.0) - .3
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.4, 8.6), (0, 2.8, 0), 46), ((0, 3.1, 7.4), (0, 2.8, 0), 42), pb=1.0)
        S = GA(c, lt)
        guy(S, 'larry', (-.9, 0, .4), .3, P=padd(SHOCK, pz()), expr='shock')
        guy(S, 'sergey', (.9, 0, .4), -.3, P=SCARED, expr='scared')
        img = gadone(S)
        img = flash(img, .5 * cl(1 - st / .15))
        return holo(img, S, (0, 4.1, .4), pan_big('1999', 'PLOT TWIST', None, RED, RED, '!!', YEL, 60), (440, 120), k=st / .15, col=RED)
    if i == 1:
        c = two(k, 10.2, .3, x=0.0); S = EX(c, lt)
        h = guy(S, 'larry', (-1.2, 0, .5), .5, P=pv(HOLD_UP, handR='grab', armR=(1.3, -.3, .5)), expr='nervous', talk=False); I.prop_in_hand(S, h, 'r', 'paper')
        guy(S, 'sergey', (-2.4, 0, .2), .5, P=A(st, [(0, REST), (.3, pz(armL=(.6, .3, 1.2), armR=(.6, .3, 1.2)))]), expr='nervous')
        guy(S, 'exboss', (1.3, 0, .5), -.6, P=A(st, [(0, ARMS_CROSSED), (.8, THINK)]), expr='sceptic')
        img = exdone(S)
        return holo(img, S, (1.3, 4.3, .5), pan_big('THE BUYER', 'EXCITE', 'big search company', ORG, WHT, '1999', YEL, 70), (480, 140), k=(st - .2) / .3, col=ORG)
    p = (.2, 0, .5); c = ccu(p, k, .3); S = EX(c, lt)
    guy(S, 'exboss', p, -.1, P=A(st, [(0, THINK), (.6, pz(armR=(1.4, .3, .7), handR='open', head=(-.1, 0, -.1)))]), expr='sceptic')
    img = exdone(S, dof=(4.6, .06))
    def pan(P):
        P.header('FOR SALE', RED, 'GOOGLE', YEL)
        P.big(P.w / 2, 100, 'UNDER $1,000,000', 40, GRN)
        P.text(P.w / 2, 148, 'the whole company', 16, (190, 210, 240), 'mm', 'semi')
    return holo(img, S, (.2, 3.9, .5), pan, (500, 170), k=st / .2, col=RED)

# ================================================================== s13 Excite says no thanks
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'no', 1.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.0, -.2); S = EX(c, lt)
        guy(S, 'exboss', (1.0, 0, .5), -.4, P=ARMS_CROSSED, expr='smug')
        guy(S, 'larry', (-1.0, 0, .5), .4, P=kneel_p(st), expr='sad')
        img = exdone(S)
        return img
    p = (0, 0, .5); c = ccu(p, k, -.2); S = EX(c, lt)
    guy(S, 'exboss', p, 0, P=A(st, [(0, ARMS_CROSSED), (.1, pz(armR=(1.5, .3, .4), handR='open', armL=(.4, .3, 1.4), head=(0, .25 * math.sin(st * 9), 0)))]), expr='smug', talk=True)
    img = exdone(S, dof=(4.6, .06))
    return bubble(img, S, (0, 3.7, .5), 'NO THANKS.', k=st / .15, col=RED)
def kneel_p(t): return I.kneel_beg(t)

# ================================================================== s14 oops: Google worth > $2 trillion
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'google', .8) - .25
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        p = (0, 0, .5); c = ccu(p, k, .3); S = EX(c, lt)
        guy(S, 'exboss', p, 0, P=A(st, [(0, REST), (.05, FACEPALM)]), expr='sad')
        img = exdone(S, dof=(4.6, .06))
        return chips(img, [('OOPS.', RED)], k=st / .15)
    c = cam(k, ((-.6, 3.0, 9.4), (0, 3.0, .3), 46), ((.5, 2.8, 8.2), (0, 3.2, .3), 42), pb=1.0)
    S = GP(c, lt)
    I.money_burst(S, (0, 2.6, -2.2), st, .3)
    for nm, p, y, P in I.group_jump(['sean', 'larry', 'sergey', 'stud2'], (0, 0, .4), st, .3):
        guy(S, nm, p, y, P=P, expr='laugh')
    img = gpdone(S)
    def pan(P):
        P.header('GOOGLE IS NOW WORTH', GRN, 'TODAY', YEL)
        v = lerp(0, 2.0, eout(cl(st / 1.4)))
        P.big(P.w / 2, 100, '$%.1f TRILLION+' % v, 44, GRN)
    return holo(img, S, (0, 4.9, .4), pan, (500, 150), k=st / .2, col=GRN)

# ================================================================== s15 billions of searches; verb in dictionary
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'its', 3.0) - .25
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 8.0, .2); S = GP(c, lt)
        h = guy(S, 'stud1', (-.9, 0, .6), .3, P=pz(armR=(1.3, .1, 1.5), handR='grab', head=(.3, 0, 0)), expr='happy'); I.prop_in_hand(S, h, 'r', 'phone')
        h2 = guy(S, 'stud2', (.9, 0, .6), -.3, P=pz(armR=(.9, .25, .5), armL=(.4, -.1, .3), handR='grab', handL='open', head=(.4, 0, 0)), expr='happy'); I.prop_in_hand(S, h2, 'r', 'laptop')
        img = gpdone(S)
        def pan(P):
            P.header('SEARCHES TODAY', CYAN, 'LIVE', RED)
            P.big(P.w / 2, 100, counter(1, 8_500_000_000, st, sd * 1.3), 40, WHT)
            P.text(P.w / 2, 148, 'billions. every. day.', 16, YEL, 'mm', 'xb')
        return holo(img, S, (0, 4.1, .6), pan, (500, 170), k=st / .2)
    p = (0, 0, .5); c = ccu(p, k, .3); S = GP(c, lt)
    h = guy(S, 'sean', p, 0, P=pz(armR=(.8, .15, .6), armL=(.4, -.1, .3), handR='grab', handL='open', head=(.3, 0, 0)), expr='excited', talk=True)
    I.prop_in_hand(S, h, 'r', 'book', '#2a4a8a')
    img = gpdone(S, dof=(4.6, .06))
    def pan(P):
        P.header('DICTIONARY', YEL, 'VERB', GRN)
        P.text(40, 80, 'google', 38, WHT, 'lm', 'xb')
        P.text(40, 118, '(verb) to search the web', 18, (200, 220, 255), 'lm', 'semi')
    return holo(img, S, (0, 3.9, .5), pan, (480, 150), k=st / .2, col=YEL)

# ================================================================== s16 from BackRub to most visited website
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'to', 1.2) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 2.8, .4), (-.1, 1.85, -2.6), 34), ((.1, 2.6, -.4), (-.1, 1.85, -2.6), 30), pb=1.0)
        S = DO(c, lt, screens=('code', 'code', 'code'))
        monitor(S, paint_tex('backrub', site_tex('backrub')), (-.1, 1.75, -2.45), 0.0)
        img = dodone(S, dof=(2.4, .04))
        return chips(img, [('1996: BACKRUB', ORG)], k=st / .2)
    c = wide(k, 'wide', 'gplex'); S = GP(c, lt)
    I.confetti(S, (0, 3.0, .5), st, .1)
    for j, nm in enumerate(('stud1', 'larry', 'sergey', 'sean', 'stud2')):
        guy(S, nm, (-2.4 + 1.2 * j, 0, .6 - .3 * (j % 2)), (-.2 + .1 * j), P=padd(CHEER, bounce(lt, 1.7, .35, j)), expr=('laugh', 'excited', 'happy', 'excited', 'laugh')[j])
    img = gpdone(S)
    return holo(img, S, (0, 4.4, .3), pan_big('MOST VISITED WEBSITE', 'ON THE PLANET', None, YEL, YEL, '#1', GRN, 48), (500, 140), k=st / .2, col=YEL)

# ================================================================== s17 ending + CTA
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'just', 2.6) - .3; t2 = Wd('s17', 'what', 4.4) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.6, -.3); S = DO(c, lt)
        guy(S, 'stud1', (.85, 0, .5), -.4, P=padd(pv(POINT, handR='point'), bounce(lt, 2.2, .2)), expr='laugh', mshape='laugh')
        h = guy(S, 'larry', (-1.0, 0, .5), .4, P=pv(HOLD_UP, handR='grab', armR=(1.3, -.2, .6)), expr='nervous'); I.prop_in_hand(S, h, 'r', 'paper')
        img = dodone(S)
        return bubble(img, S, (.85, 3.6, .5), 'HA! A TYPO!', k=st / .2, col=ORG)
    if i == 1:
        p = (0, 0, .5); c = ccu(p, k, .3); S = DO(c, lt)
        guy(S, 'larry', p, 0, P=A(st, [(0, REST), (.1, pv(POINT, handR='point', armR=(2.4, .3, .3)))]), expr='smug', browLR=(.5, -.3), talk=True)
        img = dodone(S, dof=(4.6, .06))
        return holo(img, S, (0, 3.9, .5), pan_big('PRO TIP', 'BILLION-DOLLAR IDEA', 'it\'s not a typo, it\'s a...', YEL, YEL, 'TIP', GRN, 34), (500, 150), k=st / .2, col=YEL)
    c = cam(k, ((-1.2, 3.1, 9.2), (0, 2.6, .4), 42), ((-.6, 2.9, 8.2), (0, 2.7, .4), 40), pb=1.0)
    S = DO(c, lt)
    guy(S, 'larry', (-1.0, 0, .6), .3, P=padd(wave(lt), bounce(lt, 1.5, .3)), expr='laugh', talk=st < 2.0)
    guy(S, 'sergey', (1.0, 0, .6), -.3, P=padd(THUMBS, bounce(lt, 1.5, .3, 1)), expr='love')
    img = dodone(S)
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 70, 'FOLLOW FOR MORE  +  COMMENT!', 18, YEL, 'mm', 'xb')
        P.text(P.w / 2, 98, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 120, P.w - 30, 158), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 139, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    return holo(img, S, (0, 4.3, .6), pan, (520, 180), k=st / .3, col=YEL)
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

