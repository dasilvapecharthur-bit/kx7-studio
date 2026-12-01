"""Origin Story ep9 — How was Netflix created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e09')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import sets_v3 as V3
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e09/voice.wav'
TIM = json.load(open('/home/claude/c2e09/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e09/title_words.json'))
TITLE_W = ["HOW", "WAS", "NETFLIX", "CREATED?"]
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

# ================================================================== Netflix: sets, props, helpers (ep9, v4)
import sets_v4 as V4
import interact as I
import nflx_sets as N
import r3
PH.update(reed=.4, marc=1.7, clerk=2.6, antioco=1.3, exec9=.7, mailman=2.0, packer1=.9, packer2=2.4, mom9=1.1, kid9=.3, teen9=2.9, manager=1.6)
NR = (229, 9, 20); BY = (255, 204, 0); BB = (40, 110, 255)
REED = (-.9, 0, .5); MARC = (.9, 0, .5)
CLK = (1.6, 0, -1.25)          # clerk behind the counter (faces +z)
# ---- set wrappers
def VS(c, lt, shake=0.0, **kw):
    S = V4.scene_int(c, lt, shake); N.vstore(S, lt, **kw); return S
def vsdone(S, dof=None): return done(S, N.vstore_ground(), dof)
def HW(c, lt, shake=0.0, car=True):
    S = V3.scene_v3(c, N.HWY, shake=shake, lt=lt, look='day'); N.hwy(S, lt, car=car); return S
def hwdone(S, dof=None): return done(S, N.hwy_ground(CUR[0]), dof)
def OF(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); N.office98(S, lt); return S
def ofdone(S, dof=None): return done(S, N.office98_ground(), dof)
def BR(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); N.board00(S, lt); return S
def brdone(S, dof=None): return done(S, N.board00_ground(), dof)
def LV(c, lt, shake=0.0, tv=1.0):
    S = N.scene_night(c, lt, shake); N.living(S, lt, tv); return S
def lvdone(S, dof=None): return done(S, N.living_ground(), dof)
def PO(c, lt, shake=0.0, flag=0.0, door=0.0):
    S = V4.scene_out(c, lt, shake); S.look = dict(base='dusk', bg=.35, expo=.72); V4.porch98(S, lt, car=False)
    N.mailbox(S, (-2.7, 0, 1.4), .25, flag, door); return S
def podone(S, dof=None): return done(S, V4.porch_ground(), dof)
def SKY(c, lt, shake=0.0):
    S = V4.scene_out(c, lt, shake); N.outside_dallas(S, 6.0, lt); return S
def skydone(S, dof=None):
    g = r3.hexc('#8a8a80')
    return done(S, lambda x, z: np.tile(g[None], (len(x), 1)).astype(np.float32), dof)
def wide9(k, key, set_, pb=1.0):
    p, g, f = N.CAMS9[set_][key]
    a = ((p[0] - .8, p[1] + .3, p[2] + .8), g, f + 2); b = ((p[0] + .8, p[1], p[2] - .6), g, f)
    return cam(k, a, b, pb=pb)
def mid(k, p, side=0.0, dist=5.6, h=2.7, fov=40, ty=2.35):
    a = ((p[0] + side - .5, h + .25, p[2] + dist), (p[0], ty - .05, p[2]), fov + 2)
    b = ((p[0] + side + .4, h, p[2] + dist - 1.0), (p[0], ty, p[2]), fov)
    return cam(k, a, b, pb=1.0)
def two(k, dist=7.2, side=0.0, h=2.8, fov=42, z=.5, x=0.0):
    return cam(k, ((x + side - .8, h + .3, z + dist), (x, 2.3, z), fov + 2), ((x + side + .6, h, z + dist - 1.2), (x, 2.4, z), fov), pb=1.0)
def sitp(P, dy=0.0):
    return padd(P, dict(legL=(-1.45, -1.45), legR=(-1.45, -1.45), bob=-.6 + dy))
def car_pose(P): return sitp(P, .12)
def couch_pose(P): return padd(P, dict(legL=(-1.45, -1.25), legR=(-1.45, -1.25), bob=-.6 + .3))
def wheel_hands(nm, pos, P, t):
    """driver: both hands ON the steering wheel (wheel centre (-.75, 1.7, .55))"""
    s = .03 * math.sin(t * 1.7)
    P = I.reach(nm, pos, 0.0, P, 'l', (-1.0, 1.78 + s, .52)); P = I.reach(nm, pos, 0.0, P, 'r', (-.5, 1.78 - s, .52))
    P['handL'] = 'grab'; P['handR'] = 'grab'
    return P
# ---- props held in a hand
def hprop(S, h, side, kind, s=1.0):
    P_ = np.asarray(h['hand_' + side], np.float32); R = h['R_' + side]
    def at(x, y, z): return tuple(P_ + R @ V(x, y, z))
    if kind == 'vhs':
        N.vhs(S, at(0, -.02, .1 * s), R @ Rx(PI / 2), '#1a1a20', '#f4f0e0', s, 'APOLLO 13')
    elif kind == 'cd':
        N.cd_disc(S, at(0, .12, .06), R @ Rx(PI / 2), s)
    elif kind == 'env':
        N.cd_env(S, at(0, .1, .07), R, s)
    elif kind == 'redenv':
        N.dvd_env(S, at(0, .1, .07), R @ Rx(PI / 2), s)
def post_box(S, p, yaw=0.0):
    R = Ry(yaw); O = V(*p)
    S.rs.pbox(O + V(0, 1.1, 0), V(.5, .75, .45), M('#1e3a8a', .45), R)
    S.rs.cvx(O + V(0, 1.85, 0), V3._cyl(.5, .9, 12), M('#1e3a8a', .45), R @ Rz(PI / 2))
    for sx in (-1, 1): S.rs.pbox(O + R @ V(sx * .42, .2, 0), V(.06, .2, .4), M('#141a30', .3), R)
    S.rs.pbox(O + R @ V(0, 1.55, .46), V(.32, .04, .01), M('#101014', .3), R)
    S.rs.pbox(O + R @ V(0, 1.05, .46), V(.3, .18, .005), M('#e8e8ee', .2), R)
def plane(S, p, yaw=0.0, s=1.0):
    R = Ry(yaw); O = V(*p)
    S.rs.cap(O + R @ V(-4 * s, 0, 0), O + R @ V(4 * s, 0, 0), .55 * s, M('#f0f2f6', .5))
    S.rs.pbox(O + V(0, -.1 * s, 0), V(1.2, .08, 5.0) * s, M('#d8dce4', .5), R)
    S.rs.pbox(O + R @ V(-3.7 * s, .9 * s, 0), V(.6, .9, .06) * s, M('#c8282a', .4), R)
    S.rs.pbox(O + R @ V(-3.6 * s, 0, 0), V(.4, .05, 1.6) * s, M('#d8dce4', .5), R)
    for sz in (-1, 1): S.rs.cap(O + R @ V(.2 * s, -.45 * s, sz * 1.8 * s), O + R @ V(1.2 * s, -.45 * s, sz * 1.8 * s), .3 * s, M('#9aa0ac', .6))
    for j in range(8): S.rs.ell(O + R @ V((-2.5 + j * .65) * s, .2 * s, .52 * s), V(.1, .12, .02) * s, M('#1a2a4a', .6), R)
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
_UIPAL = [(180, 40, 60), (40, 90, 170), (220, 160, 40), (60, 140, 90), (130, 50, 140), (210, 90, 40), (40, 150, 160)]
def ui_draw(W, H, s, ox, oy, t, sel=0.0, press=0.0):
    im = Image.new('RGB', (W, H), (12, 12, 14)); d = ImageDraw.Draw(im)
    X = lambda x: x * s + ox; Y = lambda y: y * s + oy
    def R(x0, y0, x1, y1, r, **kw): d.rounded_rectangle((X(x0), Y(y0), X(x1), Y(y1)), max(1, r * s), **kw)
    def Tx(x, y, txt, sz, col, anc='lm', w='black'): d.text((X(x), Y(y)), txt, font=fnt(max(4, int(sz * s)), w), fill=col, anchor=anc)
    Tx(60, 62, 'NETFLIX', 76, NR)
    for j, m in enumerate(('Home', 'Movies', 'TV', 'Watch Now')): Tx(520 + j * 210, 66, m, 34, (230, 230, 230) if j == 3 else (150, 150, 155), 'lm', 'xb')
    d.rectangle((X(60), Y(130), X(1860), Y(560)), fill=(70, 18, 24))
    for j in range(6): d.rectangle((X(60 + j * 300), Y(130), X(360 + j * 300), Y(560)), fill=(70 + j * 12, 18 + j * 3, 26 + j * 4))
    d.polygon([(X(1050), Y(560)), (X(1350), Y(250)), (X(1650), Y(560))], fill=(150, 40, 46)); d.ellipse((X(1500), Y(190), X(1720), Y(410)), fill=(245, 175, 60))
    d.polygon([(X(1250), Y(560)), (X(1480), Y(330)), (X(1760), Y(560))], fill=(110, 26, 34))
    Tx(120, 250, 'WATCH NOW', 118, (255, 255, 255))
    Tx(124, 340, 'movies streamed instantly over the internet', 34, (225, 205, 205), 'lm', 'semi')
    pk = 1 - .12 * press
    bx0, by0, bx1, by1 = 120, 400, 440, 500
    cx_, cy_ = (bx0 + bx1) / 2, (by0 + by1) / 2
    R(cx_ - (cx_ - bx0) * pk, cy_ - (cy_ - by0) * pk, cx_ + (bx1 - cx_) * pk, cy_ + (by1 - cy_) * pk, 12, fill=(255, 255, 255) if press < .5 else (255, 225, 225))
    d.polygon([(X(160), Y(425)), (X(160), Y(475)), (X(205), Y(450))], fill=(10, 10, 10)); Tx(230, 451, 'PLAY', 52, (10, 10, 10))
    for r in range(2):
        y = 600 + r * 235; Tx(60, y + 10, ('Popular on Netflix', 'New Releases')[r], 32, (235, 235, 235), 'lm', 'xb')
        off = (t * (40 if r == 0 else -30)) % 300
        for k in range(9):
            x = 60 + k * 300 - off
            c = _UIPAL[(k + r * 3) % 7]
            hk = sel if (r == 0 and k == 2) else 0.0
            g = 14 * hk
            R(x - g, y + 40 - g, x + 270 + g, y + 210 + g, 10, fill=c, outline=(255, 255, 255) if hk > .05 else None, width=max(1, int(6 * s * hk)))
            if k % 3 == 0: d.ellipse((X(x + 150), Y(y + 70), X(x + 230), Y(y + 150)), fill=(250, 230, 150))
            elif k % 3 == 1: d.polygon([(X(x + 30), Y(y + 200)), (X(x + 130), Y(y + 80)), (X(x + 230), Y(y + 200))], fill=tuple(int(v * .6) for v in c))
            else: R(x + 40, y + 150, x + 230, y + 180, 6, fill=(250, 250, 250))
    return im
def ui_full(t, zx=.25, zy=.42, zoom=1.0, sel=0.0, press=0.0):
    """UI filling the vertical frame (height 1280 = UI height/zoom), centred on UI point (zx*1920, zy*1080)"""
    W, H = 720, 1280; s = H / 1080 * zoom
    ox = W / 2 - zx * 1920 * s; oy = H / 2 - zy * 1080 * s
    return np.array(ui_draw(W, H, s, ox, oy, t, sel, press))
def ui_on_tv(img, S, t, sel=0.0, press=0.0, a=1.0):
    """paste the crisp UI on the 3D TV screen quad (perspective warp)"""
    H, W = img.shape[:2]
    cs = [(-2.0, 4.12), (2.0, 4.12), (2.0, 1.88), (-2.0, 1.88)]
    pts = []
    for x, y in cs:
        px, py, dd = CL.projp(S, V(x, y, -3.975))
        if dd <= 0: return img
        pts.append((px, py))
    ui = np.asarray(ui_draw(1920, 1080, 1.0, 0, 0, t, sel, press))
    Mx = cv2.getPerspectiveTransform(np.float32([(0, 0), (1920, 0), (1920, 1080), (0, 1080)]), np.float32(pts))
    w = cv2.warpPerspective(ui, Mx, (W, H), flags=cv2.INTER_AREA)
    m = cv2.warpPerspective(np.ones((1080, 1920), np.float32), Mx, (W, H))[..., None] * a
    return (img * (1 - m) + w * m).astype(np.uint8)
def nfword(P, cx, cy, sz, txt='NETFLIX'):
    P.big(cx, cy, txt, sz, NR)
def late_pan(st, big='$40.00'):
    def f(P):
        P.header('LATE FEE', RED, 'OVERDUE', RED)
        P.big(P.w / 2, 108, big, 66, RED)
        P.text(P.w / 2, 160, 'for ONE movie', 17, (220, 220, 235), 'mm', 'semi')
    return f
def site98(P):
    P.rr((0, 0, P.w, P.h), 0, fill=(248, 246, 240, 255))
    P.rr((0, 0, P.w, 70), 0, fill=(20, 20, 24, 255)); P.text(30, 35, 'NETFLIX', 40, NR, 'lm', 'xb')
    P.text(P.w - 30, 35, '1998', 20, (200, 200, 200), 'rm', 'semi')
    cols = [(180, 40, 60), (40, 90, 170), (220, 160, 40), (60, 140, 90), (130, 50, 140)]
    for j in range(5): P.rr((30 + j * 120, 110, 130 + j * 120, 250), 6, fill=cols[j] + (255,))
    P.rr((30, 280, 330, 330), 8, fill=NR + (255,)); P.text(180, 305, 'RENT DVDs BY MAIL', 18, WHT, 'mm', 'xb')

# ================================================================== s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.6, 3.0, 7.8), (0, 2.6, 0), 40), ((-.3, 2.8, 6.4), (0, 2.6, 0), 36), pb=1.0)
    S = VS(c, lt)
    T2 = TITLE_T[2]; T3 = TITLE_T[3]
    h = guy(S, 'reed', (-.9, 0, .6), .3, P=A(lt, [(0, pv(HOLD_UP, handR='grab')), (T3, pv(SHOCK, handR='grab'))]), expr='shock' if lt > T3 else 'nervous'); hprop(S, h, 'r', 'vhs')
    guy(S, 'clerk', (.9, 0, .5), -.3, P=A(lt, [(0, ARMS_CROSSED), (T2, pv(POINT, handR='point'))]), expr='smug')
    img = vsdone(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 104, 470), ('WAS', WHT, 104, 590), ('NETFLIX', NR, 126, 720), ('CREATED?', WHT, 96, 860)]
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
        d.text((366, y + 10), txt, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 160))
        d.text((360, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st_, stroke_fill=(8, 12, 32, 255) if col != NR else (20, 0, 4, 255))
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
    if lt > T3 + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 9', YEL)], y=.73, k=(lt - T3 - .25) / .3)
    return img

# ================================================================== shared staging helpers (v5 quality pass)
from sets_c2 import box as sbox, tbox as stbox, timg as stimg, nc as snc
from light3 import add_light as _al
PH.update(cust1=2.2, cust2=.6)
CLK = (1.6, 0, -3.25)          # clerk BEHIND the counter (counter front z -1.85, back -2.75), faces +z
def _door_img():
    im = Image.new('RGB', (300, 520), (150, 200, 230)); d = ImageDraw.Draw(im)
    for y in range(520): d.line([(0, y), (300, y)], fill=(int(150 + 60 * y / 520), int(200 + 30 * y / 520), 235))
    d.rectangle((0, 0, 299, 519), outline=(40, 40, 50), width=18); d.rectangle((40, 250, 260, 300), fill=(200, 30, 40))
    d.text((150, 275), 'PUSH', font=fnt(40, 'black'), fill=(255, 255, 255), anchor='mm')
    return im
def _night_win():
    im = Image.new('RGB', (400, 300), (20, 30, 70)); d = ImageDraw.Draw(im)
    for y in range(300): d.line([(0, y), (400, y)], fill=(int(14 + 20 * y / 300), int(22 + 30 * y / 300), int(60 + 50 * y / 300)))
    rng = random.Random(3)
    for k in range(40): x, y = rng.uniform(0, 400), rng.uniform(0, 160); d.ellipse((x, y, x + 3, y + 3), fill=(230, 230, 255))
    d.ellipse((290, 30, 350, 90), fill=(250, 246, 220))
    for k in range(6): d.rectangle((k * 70, 220 - k % 3 * 20, k * 70 + 50, 300), fill=(10, 14, 30))
    for k in range(6): d.rectangle((k * 70 + 15, 240 - k % 3 * 20, k * 70 + 30, 255 - k % 3 * 20), fill=(255, 210, 120))
    d.rectangle((0, 0, 399, 299), outline=(230, 225, 210), width=14); d.line([(200, 0), (200, 300)], fill=(230, 225, 210), width=10)
    return im
def rev_wall(S, kind, z=5.2):
    """reverse-angle wall (sets are built to be seen from +z): a dressed wall at +z so reverse shots never look into the void"""
    R = Ry(PI)
    def f():
        col = dict(vstore='#26305a', office='#56504a', living='#3a2e38', board='#2a2e3a')[kind]
        S.rs.box(V(0, 4.5, z + .1), V(10.0, 4.6, .1), M(col, .2))
        sbox(S, (0, .18, z - .02), (10.0, .18, .03), '#1a1a22', .3)
        if kind == 'vstore':
            stbox(S, (-1.8, 3.2, z - .03), (4.6, 2.3, .04), '#ffffff', stimg('vhswall0', lambda: N._vhs_wall_img(5)), R=R, em=.1)
            for k in range(5): sbox(S, (-1.8, .95 + k * 1.15, z - .15), (4.7, .04, .18), '#7a5032', .2)
            stbox(S, (4.4, 2.7, z - .03), (1.2, 2.6, .04), '#ffffff', stimg('door_day', _door_img), R=R, em=.5)
            stbox(S, (-1.8, 6.4, z - .03), (1.5, .55, .04), '#ffffff', stimg('neonvid', N._neon_video), R=R, em=1.4)
        elif kind == 'office':
            stbox(S, (-2.0, 3.6, z - .03), (2.4, 1.6, .04), '#ffffff', stimg('dvdwall', N._dvd_wall_img), R=R, em=.06)
            stbox(S, (3.6, 4.4, z - .03), (1.6, 1.3, .04), '#ffffff', stimg('nightwin', _night_win), R=R, em=.6)
            sbox(S, (-6.2, 2.6, z - .05), (.9, 2.6, .05), '#6a4a32', .3)
        elif kind == 'living':
            stbox(S, (-3.0, 4.4, z - .03), (1.8, 1.4, .04), '#ffffff', stimg('nightwin', _night_win), R=R, em=.7)
            for sx in (-1, 1): sbox(S, (-3.0 + sx * 2.05, 4.4, z - .12), (.3, 2.0, .08), '#6a2a3a', .2)
            for j, c in enumerate(('#d8a050', '#5a8ab0', '#c86a5a')):
                sbox(S, (1.6 + j * 1.3, 4.6 + .3 * (j % 2), z - .05), (.45, .55, .03), '#e8dcc8', .3)
                sbox(S, (1.6 + j * 1.3, 4.6 + .3 * (j % 2), z - .09), (.36, .45, .01), c, .2, em=.15)
            S.rs.cap(V(5.6, 0, z - .8), V(5.6, 4.6, z - .8), .05, M('#c8a040', .7))
            S.rs.cvx(V(5.6, 4.5, z - .8), V3._cyl(.42, .55, 10, .28), M('#f4e4c0', .2, 1.3))
        elif kind == 'board':
            for j in range(10): sbox(S, (-9 + j * 2.0, 4.0, z - .03), (.95, 4.0, .02), ('#4a2e1e', '#42281a')[j % 2], .5)
            stbox(S, (-2.0, 5.4, z - .06), (1.7, .56, .04), '#ffffff', stimg('bbpanel', N._corp_panel), R=R, em=.35)
            for sx in (-1, 1): sbox(S, (3.6 + sx * .62, 2.5, z - .06), (.6, 2.5, .04), '#2a1a12', .4)
            SX.plant(S, (6.2, 0, z - .9), 2.0, seed=8)
    snc(S, f)
    if kind == 'vstore': _al(S, (-1.8, 6.0, z - 1.4), '#ff4ab0', .8, 3.5); _al(S, (4.4, 3.0, z - 1.2), '#cfe4ff', .6, 3.0)
    elif kind == 'office': _al(S, (3.6, 4.4, z - 1.2), '#8ab0ff', .6, 3.0)
    elif kind == 'living': _al(S, (5.6, 4.2, z - 1.2), '#ffd090', 1.0, 3.5); _al(S, (-3.0, 4.4, z - 1.2), '#6a8aff', .5, 3.0)
    elif kind == 'board': _al(S, (-2.0, 5.4, z - 1.4), '#ffe080', .6, 3.0)
def face_light(S, p, dz=-1.7, col='#ffe2c4', k=1.2, h=3.3, dx=.4):
    """soft key in front of a face for reverse angles (the set key comes from +z)"""
    _al(S, (p[0] + dx, h, p[2] + dz), col, k, 4.2)
def extras_store(S, lt, n=2):
    """customers browsing the VHS racks (background life)"""
    p = (-4.75, 0, -.38)
    P = I.reach('cust1', p, PI + .35, pz(head=(.1, -.1, 0), handR='grab', armL=(.3, .2, .5)), 'r', (-5.2, 2.05 + .1 * math.sin(lt * .8), -1.05))
    guy(S, 'cust1', p, PI + .35, P=P, expr='think', idle_amp=.6)
    if n > 1:
        p2 = (5.0, 0, .52); y2 = -.8 + .15 * math.sin(lt * .5)
        h = guy(S, 'cust2', p2, y2, P=pz(armR=(1.0, .1, 1.2), handR='grab', head=(.25, 0, 0), torso=(.08, 0)), expr='happy', idle_amp=.6)
        hprop(S, h, 'r', 'vhs', .9)
def disc_front(S, h, side='r', s=1.6, off=(0, .14, .06), tilt=.25):
    """a CD held up in front of the hand, face toward +z (camera), slightly tilted so it catches the light"""
    p = np.asarray(h['hand_' + side], np.float32) + V(*off)
    N.cd_disc(S, tuple(p), Rx(PI / 2 - tilt) @ Rz(.2), s)
    return tuple(p)
def tape_front(S, h, side='r', s=1.5, off=(0, .12, .1), tilt=.25):
    """VHS tape held up with its APOLLO 13 label facing the camera (+z)"""
    p = np.asarray(h['hand_' + side], np.float32) + V(*off); R = Rz(tilt)
    S.rs.pbox(V(*p), V(.2, .12, .035) * s, M('#1a1a20', .3), R)
    stbox(S, tuple(V(*p) + R @ V(0, .01 * s, .037 * s)), (.16 * s, .085 * s, .002), '#ffffff', stimg('vhslab_APOLLO 13', lambda: N._vhs_label('APOLLO 13')), R=R, faces=('+z',), em=.3)
    for sx in (-1, 1): S.rs.pbox(V(*p) + R @ V(sx * .1 * s, -.075 * s, .036 * s), V(.035, .02, .002) * s, M('#0a0a0c', .5), R)
    return tuple(p)
def env_front(S, h, side='l', s=1.3, off=(0, .1, .05), yaw=0.0):
    p = np.asarray(h['hand_' + side], np.float32) + V(*off)
    N.cd_env(S, tuple(p), Ry(yaw) @ Rz(.15), s)
def bulb(S, p, k):
    """idea light bulb popping above a head"""
    if k <= 0: return
    s = back(cl(k / .25), 2.4) if k < .25 else 1.0
    S.rs.ell(V(p[0], p[1] + .25 * s, p[2]), V(.26, .3, .26) * s, M('#fff2a0', .2, 2.2))
    S.rs.cvx(V(p[0], p[1] - .15 * s, p[2]), V3._cyl(.12 * s, .16 * s, 8), M('#b8bcc8', .7))
    _al(S, (p[0], p[1] + .3, p[2] + .4), '#fff0a0', 1.4 * s, 3.5)
def slam_x(img, cx, cy, st, sz=220, col=None):
    """huge red X slamming onto the frame"""
    if st < 0: return img
    col = col or RED
    k = cl(st / .12); s = 1.8 - .8 * back(k, 2.0) if k < 1 else 1.0
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = sz * s / 2; w = int(sz * .16 * s)
    for a, b in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
        d.line([(cx + a[0] * r + 6, cy + a[1] * r + 8), (cx + b[0] * r + 6, cy + b[1] * r + 8)], fill=(0, 0, 0, 140), width=w)
        d.line([(cx + a[0] * r, cy + a[1] * r), (cx + b[0] * r, cy + b[1] * r)], fill=col + (255,), width=w)
    img = np.array(Image.alpha_composite(pil, lay).convert('RGB'))
    return shakexy(img, 12 * math.exp(-st * 10), st) if st < .4 else img

def packers_front(S, lt, st, xs=(('packer1', -1.15), ('packer2', 1.05)), expr='determined'):
    for nm, x in xs:
        pos = (x, 0, -3.3)
        s_ = math.sin(lt * 5 + x * 3)
        P = pz(head=(.32, .1 * s_, 0), torso=(.15, 0), handR='grab', handL='flat', shrug=.15)
        P = I.reach(nm, pos, 0.0, P, 'r', (x + .3 + .12 * s_, 1.42 + .1 * abs(s_), -2.45))
        P = I.reach(nm, pos, 0.0, P, 'l', (x - .35, 1.3, -2.5))
        h = guy(S, nm, pos, 0.0, P=P, expr=expr)
        hp = np.asarray(h['hand_r'], np.float32)
        N.dvd_env(S, tuple(hp + V(0, .03, .05)), Ry(.3 * s_) @ Rx(.3), 1.0)
# ================================================================== s01 one late movie, $40 late
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'one', 2.0) - .15; t2 = Wd('s01', 'forty', 3.3) - .12
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.2, 7.6, 11.8), (0, 2.4, -1), 50), ((-.7, 3.4, 7.6), (-.2, 2.6, -.8), 42), pb=1.0)
        S = VS(c, lt)
        extras_store(S, lt)
        p, y, P = I.walk(st, 0, sd * .85, (-3.4, 0, 2.6), (-.6, 0, .4), -.25)
        P = pmix(P, pv(P, armR=(1.2, .1, .8), handR='grab'), 1.0)
        h = guy(S, 'reed', p, y, P=padd(P, I.settle(st, 0)), expr='nervous'); hprop(S, h, 'r', 'vhs')
        guy(S, 'clerk', CLK, -.2, P=A(st, [(0, REST), (.5, pv(wave(lt), handR='open'))]), expr='happy')
        img = vsdone(S)
        img = chips(img, [('1997', YEL), ('VIDEO STORE', PINK)], k=st / .3)
        return holo(img, S, (0, 4.6, -.6), pan_big('THIS COMPANY EXISTS', 'NETFLIX', 'because of...', NR, NR, '?', YEL, 72), (480, 160), k=(st - .3) / .3, col=RED)
    if i == 1:
        # insert: the tape in his hand + his nervous face
        p = (-.6, 0, .3)
        c = cam(k, ((-.75, 2.85, 3.6), (-.3, 2.65, .3), 40), ((-.55, 2.8, 3.1), (-.3, 2.7, .3), 38), pb=1.0)
        S = VS(c, lt)
        P = pz(head=(.05, -.2, .1), handR='grab', handL='open', armL=(.5, .4, 1.4), shrug=.4, torso=(.03, .05))
        P = I.reach('reed', p, 0.0, P, 'r', (-.15, 2.35 + .03 * math.sin(lt * 9), .95))
        h = guy(S, 'reed', p, 0.0, P=padd(P, I.settle(st, 0)), expr='nervous', look=(.6, -.1))
        tape_front(S, h, 'r', 1.6, (-.05, .14, .1), .3)
        img = vsdone(S, dof=(2.0, .05))
        img = sweat(img, S, h['head'], lt, -1, 2)
        return chips(img, [('ONE LATE MOVIE', RED)], k=st / .2)
    p = CLK
    c = cam(k, ((p[0] - .7, 2.95, p[2] + 3.4), (p[0], 2.3, p[2]), 40), ((p[0] - .35, 2.85, p[2] + 2.7), (p[0], 2.35, p[2]), 36), pb=1.0)
    S = VS(c, lt)
    guy(S, 'clerk', p, -.1, P=A(st, [(0, REST), (.05, pz(armR=(1.5, .1, .25), handR='flat', wristR=(-.9, 0.), armL=(.9, .4, 1.6), handL='fist', lean=(.06, 0), head=(-.05, 0, .08)))]), expr='smug', talk=True)
    img = vsdone(S, dof=(2.6, .06))
    img = burst(img, 360, 330, st - .05, (255, 90, 90))
    return holo(img, S, (p[0], 4.0, p[2]), late_pan(st), (440, 190), k=st / .15, col=RED)

# ================================================================== s02 1997 California, Reed returns Apollo 13, 6 weeks late
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'reed', 2.2) - .15; t2 = Wd('s02', 'apollo', 4.8) - .2; t3 = Wd('s02', 'six', 5.8) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-3.0, 5.0, 14.0), (0, 2.8, -2), 50), ((-1.0, 3.2, 10.0), (0, 2.8, -1), 44), pb=1.0)
        S = PO(c, lt)
        p, y, P = I.walk(st, 0, sd, (0, 0, -1.2), (.4, 0, 2.2), .1)
        h = guy(S, 'reed', p, y, P=pmix(P, pv(P, armR=(1.0, .1, .7), handR='grab'), 1.0), expr='happy'); hprop(S, h, 'r', 'vhs')
        img = podone(S)
        img = chips(img, [('1997', YEL), ('CALIFORNIA', CYAN)], k=st / .3)
        return holo(img, S, (.4, 4.6, .5), pan_big('CALIFORNIA, USA', '1997', None, CYAN, YEL, 'USA', CYAN, 80), (420, 140), k=(st - .3) / .3)
    if i == 1:
        p = (.3, 0, 1.6)
        c = cam(k, ((p[0] + 2.4, 3.0, p[2] + 4.0), (p[0], 2.6, p[2]), 40), ((p[0] + 1.2, 2.9, p[2] + 3.4), (p[0], 2.7, p[2]), 36), pb=1.0)
        S = PO(c, lt)
        P = A(st, [(0, pz(handR='grab', armL=(.2, .2, .4))), (.25, pz(handR='grab', armL=(2.3, .55, .5), handL='open', wristL=(-.3, 0.), head=(-.05, .15, .1), twist=-.15, lean=(-.03, 0)))])
        P = I.reach('reed', p, .35, P, 'r', (p[0] - .05, 2.05, p[2] + .55))
        h = guy(S, 'reed', p, .35, P=padd(P, padd(dict(armL=(0, 0, .25 * math.sin(lt * 9))), I.settle(st, 0))), expr='happy', talk=False); hprop(S, h, 'r', 'vhs', 1.2)
        img = podone(S, dof=(4.4, .05))
        return holo(img, S, (p[0], 4.2, p[2]), pan_big('MEET', 'REED HASTINGS', 'tech entrepreneur', CYAN, WHT, 'REED', YEL, 50), (480, 150), k=(st - .15) / .3)
    pos = (-1.4, 0, -1.6); yw = -.3
    c = cam(k, ((-.3, 3.05, 2.4), (-1.45, 2.45, -1.7), 40), ((-.55, 2.95, 1.9), (-1.45, 2.5, -1.7), 37), pb=1.0)
    S = VS(c, lt)
    P = pz(head=(.1, -.25, .05), torso=(.05, -.05), handL='grab', armR=(.35, .25, .9), handR='open', shrug=.5, twist=-.1)
    P = I.reach('reed', pos, yw, P, 'l', (-1.85, 1.55 - .08 * math.sin(lt * 2), -2.1))
    h = guy(S, 'reed', pos, yw, P=padd(P, I.settle(st, 0)), expr=I.expr_blend(st, [(0, 'nervous'), (1.0, 'scared')]), look=(-.5, -.2))
    hp = np.asarray(h['hand_l'], np.float32)
    N.vhs(S, tuple(hp + V(0, .02, -.08)), Ry(yw) @ Rx(-.3), '#1a1a20', '#f4f0e0', 1.2, 'APOLLO 13')
    img = vsdone(S, dof=(3.6, .05))
    img = sweat(img, S, h['head'], lt, 1, 3)
    def pan(P):
        P.header('APOLLO 13  (VHS)', YEL, 'OVERDUE', RED)
        w = 1 + int(cl((st - .2) / 1.0) * 5)
        P.big(P.w / 2, 104, '%d WEEK%s LATE' % (w, 'S' if w > 1 else ''), 44, RED if w > 4 else WHT)
        for j in range(6): P.rr((60 + j * 75, 150, 120 + j * 75, 170), 5, fill=(RED if j < w else (60, 70, 100)) + (255,))
    return holo(img, S, None, pan, (480, 190), k=st / .2, col=YEL, beam=False)

# ================================================================== s03 $40 charge, ouch, the story Reed loves to tell
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'ouch', 2.1) - .1; t2 = Wd('s03', 'at', 2.7) - .1; t3 = Wd('s03', 'story', 4.2) - .25
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        # over the shoulder: from behind Reed, toward the clerk who faces him
        rp = (1.05, 0, -.95)
        c = cam(k, ((-.6, 3.25, .75), (1.6, 2.45, -3.25), 40), ((-.4, 3.2, .4), (1.6, 2.5, -3.25), 37), pb=1.0)
        S = VS(c, lt)
        guy(S, 'clerk', CLK, -.15, P=A(st, [(0, REST), (.25, pz(armR=(1.45, .05, .3), handR='flat', wristR=(-.9, 0.), armL=(.3, .3, .6), lean=(.05, 0), head=(-.05, .1, .08)))]), expr='smug', talk=True)
        guy(S, 'reed', rp, PI + .2, P=pz(armR=(.4, .1, .3), handR='relax', armL=(.3, .2, .5), head=(.08, 0, 0)), expr='nervous')
        img = vsdone(S, dof=(4.3, .04))
        def pan(P):
            P.header('REGISTER', GRN, 'TOTAL', YEL)
            P.big(P.w / 2, 100, '$' + counter(0, 40, st, 1.6, '{:,.2f}'), 66, RED if st > 1.4 else WHT)
        return holo(img, S, (1.6, 4.2, -3.2), pan, (420, 160), k=st / .15, col=RED)
    if i == 1:
        p = (.2, 0, .1)
        c = cam(k, ((p[0] + .3, 2.8, p[2] + 3.6), (p[0], 2.5, p[2]), 40), ((p[0] + .1, 2.5, p[2] + 2.9), (p[0], 2.2, p[2]), 36), pb=1.0)
        S = VS(c, lt, shake=.6)
        h = guy(S, 'reed', p, .1, P=padd(SHOCK, I.fall_back(st, .15)), expr='shock', mshape='O', eyes='wide')
        img = vsdone(S, dof=(3.0, .06))
        hx, hy, _ = CL.projp(S, V(*h['head']))
        img = burst(img, hx, hy, st, (255, 230, 120), 22, .55, 120, 520)
        img = flash(img, .5 * (1 - st / .12) if st < .12 else 0)
        return bubble(img, S, (p[0], 3.5, p[2]), 'OUCH!', k=st / .1, col=RED)
    if i == 2:
        c = two(k, 7.4, .3, z=.4); S = OF(c, lt)
        guy(S, 'reed', (0, 0, .5), 0, P=A(st, [(0, REST), (.1, pz(armL=(1.6, .5, .6), armR=(1.4, .3, .9), handL='open', handR='open', shrug=.5, twist=.2, lean=(.04, 0)))]), expr='excited', talk=True)
        guy(S, 'packer1', (-1.25, 0, 2.4), 2.6, P=A(st, [(0, REST), (.4, pv(HANDS_HIPS))]), expr='happy')
        guy(S, 'packer2', (1.3, 0, 2.5), -2.6, P=pv(ARMS_CROSSED), expr='happy')
        img = ofdone(S)
        return chips(img, [("REED'S FAVORITE STORY", YEL)], k=st / .25)
    # reaction shot: the sceptical colleague (raised brow) while Reed keeps telling it behind
    p = (1.8, 0, 1.25)
    c = cam(k, ((p[0] + 1.0, 2.9, p[2] + 3.6), (p[0] - .3, 2.35, p[2]), 40), ((p[0] + .7, 2.85, p[2] + 3.1), (p[0] - .3, 2.4, p[2]), 37), pb=1.0)
    S = OF(c, lt)
    guy(S, 'reed', (0, 0, .5), .3, P=A(st, [(0, pz(armL=(1.6, .5, .6), armR=(1.4, .3, .9), handL='open', handR='open', shrug=.5)), (.9, pz(armR=(2.3, .4, .5), armL=(.6, .3, 1.0), handL='fist', handR='open'))]), expr='excited', talk=True)
    guy(S, 'packer2', p, -.35, P=A(st, [(0, ARMS_CROSSED), (.5, pz(armR=(1.3, -.2, 2.3), handR='fist', armL=(.9, -.35, 1.9), head=(.05, -.15, .12), twist=.1))]),
        expr=I.expr_blend(st, [(0, 'sceptic'), (.5, 'smug')]), browLR=(.6, -.3), look=(.5, 0))
    img = ofdone(S, dof=(3.4, .06))
    return holo(img, S, (p[0] - .3, 3.7, p[2]), pan_big('THE LEGEND', 'TRUE STORY?', 'at least... that\'s what Reed says', YEL, WHT, '?', YEL, 54), (500, 150), k=(st - .3) / .3, col=YEL)

# ================================================================== s04 Marc Randolph: long car rides, crazy ideas
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'says', 1.9) - .15; t2 = Wd('s04', 'long', 3.5) - .15; t3 = Wd('s04', 'crazy', 5.0) - .3
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.1, 3.15, 3.7), (-.75, 2.45, 0), 40), ((-1.6, 3.0, 3.0), (-.75, 2.5, 0), 36), pb=1.0)
        S = HW(c, lt)
        guy(S, 'marc', N.SEAT_D, 0.0, P=car_pose(wheel_hands('marc', N.SEAT_D, pz(head=(0, -.3 + .25 * math.sin(st * 2), 0)), lt)), expr='happy', talk=True)
        guy(S, 'reed', N.SEAT_P, 0.0, P=car_pose(pz(armR=(.4, .3, .6), armL=(.3, .2, .4), head=(0, -.3, 0))), expr='happy')
        img = hwdone(S, dof=(3.3, .05))
        return holo(img, S, (-.75, 3.9, 0), pan_big('CO-FOUNDER', 'MARC RANDOLPH', 'marketing guy', CYAN, WHT, 'MARC', YEL, 46), (480, 150), k=(st - .1) / .3)
    if i == 1:
        c = cam(k, ((-7.0, 18.0, 16.0), (0, 1.0, -1), 46), ((-3.0, 11.0, 9.0), (0, 1.2, 0), 46), pb=1.0)
        S = HW(c, lt)
        guy(S, 'marc', N.SEAT_D, 0.0, P=car_pose(wheel_hands('marc', N.SEAT_D, pz(), lt)), expr='happy')
        guy(S, 'reed', N.SEAT_P, 0.0, P=car_pose(pz(armR=(.4, .3, .6), armL=(2.4, .5, .4), handL='open')), expr='happy')
        img = hwdone(S)
        return chips(img, [('THE REAL STORY?', YEL)], k=st / .2)
    if i == 2:
        c = cam(k, ((2.2, 5.2, 8.6), (0, 2.1, 0), 40), ((1.2, 4.2, 7.0), (0, 2.2, 0), 38), pb=1.0)
        S = HW(c, lt)
        guy(S, 'marc', N.SEAT_D, 0.0, P=car_pose(wheel_hands('marc', N.SEAT_D, pz(head=(0, .35, 0)), lt)), expr='excited', talk=True)
        guy(S, 'reed', N.SEAT_P, 0.0, P=car_pose(A(st, [(0, pz(armR=(.4, .3, .6))), (.6, pz(armL=(1.25, -.25, 2.35), handL='fist', armR=(.4, .3, .6), head=(-.1, -.25, -.08)))])), expr='think')
        img = hwdone(S)
        img = chips(img, [('LONG CAR RIDES', CYAN), ('EVERY DAY', YEL)], k=st / .2)
        return bubble(img, S, (-.75, 3.3, 0), 'CUSTOM SHAMPOO?', k=(st - .3) / .2, col=PINK)
    c = cam(k, ((5.2, 3.2, 5.4), (0, 2.2, 0), 40), ((4.2, 3.0, 4.2), (0, 2.3, 0), 36), pb=1.0)
    S = HW(c, lt)
    guy(S, 'marc', N.SEAT_D, 0.0, P=car_pose(wheel_hands('marc', N.SEAT_D, pz(head=(0, .3, 0), torso=(-.1, 0)), lt)), expr='laugh', talk=True)
    P = A(st, [(0, pz()), (.2, pz(head=(-.25, -.35, 0), torso=(-.15, 0), armR=(.5, .4, 1.6), handR='open'))])
    P = I.reach('reed', N.SEAT_P, 0.0, P, 'l', (-.3, 2.2 + .04 * math.sin(lt * 14), 0.0))
    guy(S, 'reed', N.SEAT_P, 0.0, P=car_pose(P), expr='laugh')
    img = hwdone(S)
    def pan(P):
        P.header('CRAZY IDEAS', PINK, 'REAL LIST', YEL)
        for j, a in enumerate(('CUSTOM SHAMPOO', 'CUSTOM SURFBOARDS', 'DOG FOOD')):
            P.row(58 + j * 38, a, '', CYAN); xmark(P, P.w - 60, 70 + j * 38, 12, RED, (st - .3 * j) / .3)
    return holo(img, S, (0, 4.2, 0), pan, (460, 180), k=st / .2, col=PINK)

# ================================================================== s05 rent movies by mail; survive the post office?
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'by', 2.0) - .15; t2 = Wd('s05', 'but', 2.9) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.0, 3.05, 3.9), (.6, 2.4, 0), 40), ((.2, 2.95, 3.3), (.6, 2.45, 0), 37), pb=1.0)
        S = HW(c, lt)
        P = A(st, [(0, pz(armL=(1.25, -.25, 2.35), handL='fist', head=(-.1, -.2, -.08), armR=(.3, .2, .5))),
                   (.75, pz(armR=(2.0, .55, .5), handR='open', armL=(1.0, .5, .6), handL='open', head=(-.12, -.15, 0), squash=-.03))])
        guy(S, 'reed', N.SEAT_P, 0.0, P=car_pose(P), expr=I.expr_blend(st, [(0, 'think'), (.75, 'excited')]), talk=True, look=(.4, .4) if st < .75 else (0, 0))
        guy(S, 'marc', N.SEAT_D, 0.0, P=car_pose(wheel_hands('marc', N.SEAT_D, pz(head=(0, .3, 0)), lt)), expr='happy')
        img = hwdone(S, dof=(3.5, .05))
        return holo(img, S, (.75, 3.9, 0), pan_big('ONE IDEA', 'RENT MOVIES', None, YEL, WHT, 'IDEA', YEL, 60), (460, 130), k=(st - .5) / .25, col=YEL)
    if i == 1:
        c = cam(k, ((-1.95, 3.1, 3.5), (-.75, 2.55, 0), 38), ((-1.5, 3.0, 2.8), (-.75, 2.6, 0), 34), pb=1.0)
        S = HW(c, lt, shake=.3)
        P = wheel_hands('marc', N.SEAT_D, pz(head=(-.1, .3, 0), squash=-.04), lt)
        P = dict(P, armR=(2.1, .6, .5), handR='open')
        guy(S, 'marc', N.SEAT_D, 0.0, P=car_pose(P), expr='excited', talk=True, eyes='wide')
        img = hwdone(S, dof=(2.6, .05))
        img = crashzoom(img, cl(st / .12) * (1 - cl((st - .12) / .5)) * .6 + .0, .45, .42, .25)
        img = burst(img, 330, 520, st, (255, 230, 120), 20, .5)
        return bubble(img, S, (-.75, 3.4, 0), 'BY MAIL!', k=st / .1, col=YEL)
    c = cam(k, ((2.4, 3.0, 7.6), (-1.6, 2.4, 1.2), 44), ((1.0, 2.8, 6.0), (-1.8, 2.4, 1.2), 40), pb=1.0)
    S = PO(c, lt)
    pos = (-1.4, 0, 2.0)
    P = A(st, [(0, pv(REST, handR='grab', armR=(.6, .1, .5))), (.4, pz(armR=(2.5, .2, .6), handR='grab', torso=(-.1, .1), twist=.3)), (1.2, pz(armR=(1.6, -.6, .3), handR='open', torso=(.15, -.1), twist=-.3))])
    h = guy(S, 'mailman', pos, .3, P=P, expr='laugh')
    if st < 1.2: I.prop_in_hand(S, h, 'r', 'box', '#c89a5a', .7)
    else:
        a = cl((st - 1.2) / .6); bp = (pos[0] + .6 + 1.8 * a, 2.6 + 1.2 * a - 3.4 * a * a, pos[2] - .3)
        S.rs.pbox(V(*bp), V(.21, .15, .15), M('#c89a5a', .15), Rz(a * 6) @ Rx(a * 3))
    img = podone(S)
    return holo(img, S, (-1.4, 4.4, 2.0), pan_big('WOULD A DISC SURVIVE', 'THE POST OFFICE?', None, RED, WHT, '?!', RED, 44), (500, 140), k=(st - .1) / .25, col=RED)

# ================================================================== s06 mail a CD in a greeting-card envelope
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'in', 2.4) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        p = (0, 0, .5)
        c = cam(k, ((-.3, 2.85, 4.4), (.1, 2.55, .5), 40), ((-.15, 2.8, 3.8), (.1, 2.6, .5), 37), pb=1.0)
        S = OF(c, lt)
        P = A(st, [(0, pz(handR='grab', handL='grab')), (.15, pz(handR='grab', handL='grab', head=(.12, .1, .05), lean=(.04, 0), twist=.1))])
        P = I.reach('marc', p, 0.0, P, 'r', (.55, 2.4 + .04 * math.sin(lt * 3), 1.0))
        P = I.reach('marc', p, 0.0, P, 'l', (-.5, 1.75, .95))
        h = guy(S, 'marc', p, 0, P=padd(P, I.settle(st, 0)), expr='excited', talk=True, look=(-.3, -.4))
        dp = disc_front(S, h, 'r', 2.0, (0, .2, .1), .2)
        env_front(S, h, 'l', 1.2, (-.05, .05, .06))
        img = ofdone(S, dof=(3.5, .06))
        img = sparkle(img, S, dp, (st - .2) % 1.0)
        return holo(img, S, (0, 4.1, .5), pan_big('THE TEST', 'A MUSIC CD', 'Patsy Cline\'s greatest hits', CYAN, WHT, 'TEST', YEL, 56), (480, 150), k=(st - .2) / .3)
    # Marc slides the pink envelope into the blue post box slot (camera beside the box, Marc 3/4)
    bx = (-.6, 0, .3)
    c = cam(k, ((1.3, 3.0, 5.0), (-.95, 2.6, .8), 40), ((.9, 2.9, 4.4), (-.95, 2.65, .8), 37), pb=1.0)
    S = PO(c, lt)
    post_box(S, bx, 0.0)
    face_light(S, (-1.45, 0, 1.45), 1.4, '#ffe2c4', 1.2, 3.0, .4)
    pos = (-1.45, 0, 1.45)
    kk = cl(st / (sd * .75))
    P = pz(head=(.05, .25, -.08), handR='grab', armL=(.6, .3, 1.2), handL='open', torso=(.05, -.12), twist=.25)
    P = I.reach('marc', pos, 1.2, P, 'r', (-.78, 1.6, .98 - .14 * ease(kk)))
    h = guy(S, 'marc', pos, 1.2, P=P, expr=I.expr_blend(st, [(0, 'happy'), (1.2, 'excited')]), look=(.3, 0))
    if kk < .97:
        hp = np.asarray(h['hand_r'], np.float32)
        N.cd_env(S, tuple(hp + V(.06, .0, -.06)), Rx(-PI / 2 + .35), 1.25)
    img = podone(S, dof=(4.2, .05))
    def pan(P):
        P.header('GREETING CARD ENVELOPE', PINK, 'STAMP', RED)
        P.rr((150, 70, 450, 160), 6, fill=(246, 198, 214, 255)); P.poly([(150, 70), (450, 70), (300, 125)], fill=(228, 176, 196, 255))
        P.rr((395, 80, 440, 120), 3, fill=(200, 60, 50, 255)); P.text(417, 100, '32¢', 13, WHT, 'mm', 'xb')
        P.text(300, 182, "to Reed's house", 16, (200, 220, 255), 'mm', 'semi')
    return holo(img, S, None, pan, (480, 200), k=st / .2, col=PINK, beam=False)

# ================================================================== s07 arrives in one piece, not a scratch
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'not', 1.6) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        # insert: envelope goes into Reed's mailbox, the flag pops up
        mb = (-2.7, 0, 1.4)
        c = cam(k, ((-.9, 2.45, 4.9), (-2.75, 1.85, 1.55), 40), ((-1.1, 2.4, 4.5), (-2.75, 1.85, 1.55), 37), pb=1.0)
        fk = cl((st - .75) / .2)
        S = PO(c, lt, flag=back(fk, 2.5) if fk < 1 else 1.0, door=1.0 - cl((st - .9) / .25))
        pos = (-4.0, 0, 2.3); yw = 2.0
        a = cl(st / .7)
        P = I.reach('mailman', pos, yw, pz(head=(.25, 0, 0), handR='grab', armL=(.5, .3, .8), torso=(.1, 0)), 'r', (-2.72 - .1 * (1 - a), 1.62, 2.0 - .35 * a))
        h = guy(S, 'mailman', pos, yw, P=P, expr='happy')
        if a < .98:
            hp = np.asarray(h['hand_r'], np.float32)
            ep = (hp + V(.1, .05, .02)) * (1 - ease(a)) + V(-2.6, 1.62, 1.85) * ease(a)
            N.cd_env(S, tuple(ep), Ry(.5 * (1 - a)) @ Rx(-.5 - 1.0 * a), 1.4 - .4 * a)
        img = podone(S, dof=(3.3, .05))
        if st > .8: img = sparkle(img, S, (-2.46, 1.95, 1.3), st - .8, 5)
        return chips(img, [("REED'S MAILBOX", CYAN), ('DELIVERED', GRN)], k=st / .2)
    p = (0, 0, 1.2); c = cam(k, ((p[0] + .6, 3.1, p[2] + 4.2), (p[0], 2.75, p[2]), 40), ((p[0] + .2, 3.0, p[2] + 3.5), (p[0], 2.8, p[2]), 37), pb=1.0)
    S = PO(c, lt)
    h = guy(S, 'reed', p, .05, P=padd(A(st, [(0, pz(armR=(1.4, .1, .5), handR='grab')), (.15, pz(armR=(2.1, .35, .6), handR='grab', armL=(1.4, .8, 1.0), handL='fist', head=(-.1, 0, .08)))]), bounce(lt, 2.2, .25)), expr='laugh')
    dp = disc_front(S, h, 'r', 1.9, (0, .16, .08), .15)
    img = podone(S, dof=(3.8, .05))
    img = sparkle(img, S, dp, st % .9)
    hx, hy, _ = CL.projp(S, V(*dp))
    img = burst(img, hx, hy, st - .1, (180, 255, 180), 20, .6, 60, 360)
    return holo(img, S, (0, 4.8, p[2]), pan_big('THE CD ARRIVED', 'NOT A SCRATCH!', None, GRN, GRN, 'OK', GRN, 52), (480, 130), k=(st - .1) / .2, col=GRN)

# ================================================================== s08 first name: Kibble. dog food. Netflix
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'kibble', 1.3) - .2; t2 = Wd('s08', 'luckily', 3.0) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.4, 4.8, 2.6), (0, 4.5, -4.1), 40), ((.2, 4.6, 1.4), (0, 4.6, -4.1), 34), pb=1.0)
        S = OF(c, lt)
        img = ofdone(S, dof=(5.0, .04))
        return chips(img, [('NAME IDEAS', YEL), ('1997', CYAN)], k=st / .2)
    if i == 1:
        p = (.9, 0, .5); c = ccu(p, k, -.3); S = OF(c, lt)
        guy(S, 'marc', p, -.15, P=A(st, [(0, REST), (.1, pz(armR=(2.6, .2, .3), handR='fist', armL=(.6, .3, 1.2), handL='open', squash=-.04, lean=(-.05, 0)))]), expr='excited', talk=True)
        img = ofdone(S, dof=(4.6, .06))
        img = crashzoom(img, (1 - cl(st / .35)) * .5, .5, .5, .4)
        def pan(P):
            P.header('NAME #1', ORG, 'REALLY', RED)
            P.big(P.w / 2, 96, 'KIBBLE', 62, ORG)
            P.ell((P.w / 2 - 60, 140, P.w / 2 + 60, 178), fill=(160, 100, 60, 255)); P.ell((P.w / 2 - 50, 136, P.w / 2 + 50, 160), fill=(110, 70, 40, 255))
            P.text(P.w / 2, 194, 'like dog food', 15, (220, 220, 235), 'mm', 'semi')
        return holo(img, S, (p[0], 3.95, p[2]), pan, (420, 210), k=st / .2, col=ORG)
    c = cam(k, ((-.3, 3.2, 6.6), (0, 3.0, -.5), 42), ((.6, 3.0, 5.6), (0, 3.1, -.5), 38), pb=1.0)
    S = OF(c, lt)
    packers_front(S, lt, st, expr='happy')
    for nm, p, y, P in I.handshake('reed', 'marc', (0, 0, .5), st):
        guy(S, nm, p, y + (.35 if nm == 'reed' else -.35), P=P, expr='laugh' if nm == 'marc' else 'happy', talk=(nm == 'reed'))
    img = ofdone(S, dof=(5.6, .05))
    def pan(P):
        P.header('FINAL NAME', NR, 'DEAL', GRN)
        nfword(P, P.w / 2, 100, 70)
        P.text(P.w / 2, 150, 'NET (internet) + FLIX (movies)', 15, (220, 220, 235), 'mm', 'semi')
    return holo(img, S, (0, 4.5, .5), pan, (480, 170), k=(st - .3) / .25, col=RED)

# ================================================================== s09 April 1998 launch, < 1,000 movies on DVD
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'netflix', 1.6) - .2; t2 = Wd('s09', 'under', 2.7) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((1.4, 3.9, 3.4), (0, 2.0, -2.8), 44), ((.7, 3.3, 2.4), (0, 2.1, -2.8), 42), pb=1.0)
        S = OF(c, lt)
        packers_front(S, lt, st)
        img = ofdone(S)
        img = datehit(img, 'APRIL 1998', st, .3, YEL, 1.3)
        return chips(img, [('LAUNCH DAY', RED), ('NETFLIX.COM', NR)], k=(st - .9) / .25)
    if i == 1:
        c = cam(k, ((-3.4, 2.6, -.6), (-4.9, 1.95, -3.0), 40), ((-3.9, 2.3, -1.3), (-4.9, 1.95, -3.0), 32), pb=1.0)
        S = OF(c, lt)
        R = Ry(.2); P_ = V(-4.92, 1.98, -2.84)
        S.rs.pbox(P_, V(.5, .34, .02), M('#0c0d14', .5), R)
        S.box(P_ + R @ V(0, 0, .025), V(.46, .3, .004), R, '#ffffff', tex=world.img_tex, tp={'img': paint_tex('site98', site98)}, emissive=1.0)
        img = ofdone(S, dof=(2.4, .05))
        return holo(img, S, (-4.9, 3.0, -2.8), pan_big('ONLINE', 'NETFLIX.COM', 'is live!', GRN, NR, 'LIVE', GRN, 54), (460, 140), k=(st - .1) / .25, col=GRN)
    c = cam(k, ((-.3, 2.6, .5), (-.9, 2.75, -3.1), 40), ((-.1, 2.55, 0), (-.8, 2.8, -3.1), 38), pb=1.0)
    S = OF(c, lt)
    packers_front(S, lt, st, expr='happy')
    img = ofdone(S, dof=(3.2, .05))
    def pan(P):
        P.header('MOVIES ON DVD', CYAN, 'CATALOG', YEL)
        P.big(P.w / 2, 100, counter(0, 925, st, sd * .8), 64, WHT)
        P.text(P.w / 2, 148, 'under a thousand', 16, YEL, 'mm', 'xb')
    return holo(img, S, None, pan, (440, 170), k=st / .2, beam=False)

# ================================================================== s10 monthly price, NO late fees, keep it
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'one', 1.9) - .2; t2 = Wd('s10', 'and', 3.0) - .1; t3 = Wd('s10', 'keep', 4.6) - .2
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        p = (-.9, 0, .5); c = ccu(p, k, .3); S = OF(c, lt)
        h = guy(S, 'reed', p, .15, P=A(st, [(0, pz(armL=(1.25, -.25, 2.35), handL='fist', head=(-.1, -.2, -.08))), (1.05, pz(armR=(2.2, .7, .4), handR='open', armL=(1.6, .7, .4), handL='open', head=(-.2, 0, 0), squash=-.05, shrug=.6))]),
                expr=I.expr_blend(st, [(0, 'think'), (1.05, 'excited')]), talk=st > .8, look=(.2, .6) if st < 1.05 else (0, 0))
        bulb(S, (h['head'][0], h['head'][1] + .95, h['head'][2]), st - 1.0)
        img = ofdone(S, dof=(4.6, .06))
        if st > 1.0:
            x, y, d = CL.projp(S, V(h['head'][0], h['head'][1] + 1.1, h['head'][2]))
            img = burst(img, x, y, st - 1.0, (255, 240, 140), 16, .45, 40, 260)
        return holo(img, S, (p[0], 4.4, p[2]), pan_big('THEN COMES', 'THE BIG IDEA', None, YEL, YEL, 'IDEA', YEL, 52), (440, 130), k=(st - .5) / .2, col=YEL)
    if i == 1:
        c = two(k, 7.0, .2); S = OF(c, lt)
        packers_front(S, lt, st, expr='happy')
        h = guy(S, 'reed', REED, .3, P=A(st, [(0, REST), (.1, pz(armR=(2.3, .3, .4), handR='grab', armL=(1.0, .6, .8), handL='open', head=(-.1, 0, .05), lean=(-.03, 0)))]), expr='excited', talk=True)
        if st > .15: hprop(S, h, 'r', 'redenv', 1.3)
        guy(S, 'marc', MARC, -.3, P=A(st, [(0, REST), (.3, THUMBS)]), expr='happy')
        img = ofdone(S)
        def pan(P):
            P.header('SUBSCRIPTION', CYAN, 'NEW', GRN)
            P.big(P.w / 2, 96, 'ONE MONTHLY PRICE', 36, WHT)
            P.text(P.w / 2, 140, 'as many movies as you want', 16, YEL, 'mm', 'xb')
        return holo(img, S, (0, 4.2, .5), pan, (480, 160), k=st / .2)
    if i == 2:
        c = cam(k, ((.5, 3.0, 5.8), (0, 2.8, .5), 42), ((-.3, 2.8, 4.9), (0, 2.9, .5), 38), pb=1.0)
        S = OF(c, lt)
        for nm, p, y, P in I.high_five('reed', 'marc', (0, 0, .5), st, .45):
            guy(S, nm, p, y + (.3 if nm == 'reed' else -.3), P=P, expr='laugh')
        img = ofdone(S, dof=(5.0, .05))
        img = I.high_five_flash(img, st, .45)
        img = burst(img, 360, 520, st - .45, (255, 240, 160), 18, .45)
        def pan(P):
            P.header('LATE FEES', RED, 'GONE', GRN)
            P.text(P.w / 2, 100, '$40.00', 52, (200, 200, 210), 'mm', 'xb'); xmark(P, P.w / 2, 100, 40, RED, (st - .3) / .3)
            P.text(P.w / 2, 152, 'NO MORE LATE FEES', 18, GRN, 'mm', 'xb')
        return holo(img, S, (0, 4.6, .5), pan, (440, 170), k=st / .15, col=RED)
    # living room: mom hugs the red envelope, "keep it as long as you want" (reverse angle from the TV, lit)
    pos = (0, 0, 1.75)
    c = cam(k, ((.7, 2.9, -1.6), (0, 2.15, 1.8), 42), ((.4, 2.85, -1.2), (0, 2.2, 1.8), 39), pb=1.0)
    S = LV(c, lt, tv=1.0)
    rev_wall(S, 'living')
    face_light(S, pos, -1.6, '#ffd8b8', 1.5, 3.3, .6)
    _al(S, (-.8, 2.8, .2), '#ff6070', .8, 3.5)
    P = couch_pose(A(st, [(0, pz(handR='grab', handL='open')), (.3, pz(handR='grab', handL='grab', head=(0, .15, .18), torso=(-.12, 0), shrug=.4))]))
    P = I.reach('mom9', pos, PI, P, 'r', (-.2, 1.95, 1.3))
    P = I.reach('mom9', pos, PI, P, 'l', (.25, 1.9, 1.3))
    h = guy(S, 'mom9', pos, PI, P=P, expr='love')
    hp = np.asarray(h['hand_r'], np.float32)
    N.dvd_env(S, tuple(hp + V(.2, .02, -.08)), Ry(PI) @ Rx(PI / 2 - .35), 1.15)
    img = lvdone(S, dof=(3.2, .05))
    return chips(img, [('KEEP IT', GRN), ('AS LONG AS YOU WANT', YEL)], k=st / .2)

# ================================================================== s11 2000 losing money; fly to Texas; sell to Blockbuster for $50M
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'so', 2.9) - .15; t2 = Wd('s11', 'and', 4.0) - .1; t3 = Wd('s11', 'blockbuster', 6.1) - .2; t4 = Wd('s11', 'for', 8.5) - .15
    i, st, sd = sub(lt, [0, t1, t2, t3, t4]); k = st / sd
    if i == 0:
        c = two(k, 7.4, -.3); S = OF(c, lt)
        guy(S, 'reed', REED, .3, P=A(st, [(0, REST), (.6, pz(armL=(2.6, .2, 2.4), armR=(2.6, .2, 2.4), handL='open', handR='open', head=(.15, 0, 0), torso=(.1, 0), shrug=.6))]), expr=I.expr_blend(st, [(0, 'nervous'), (.6, 'scared')]))
        guy(S, 'marc', MARC, -.3, P=I.kneel_sad(st) if st > 1.2 else A(st, [(0, REST), (.2, pv(SLUMP))]), expr='sad')
        I.money_rain(S, (0, 6.0, .3), st * 1.4, 18, 5.0, 7)
        img = ofdone(S)
        img = datehit(img, '2000', st, .3, YEL, 1.0)
        def pan(P):
            P.header('NETFLIX MONEY', RED, 'LOSING', RED)
            pts = [(40 + j * 52, 70 + 18 * j + 10 * math.sin(j * 2)) for j in range(int(1 + 8 * cl((st - .9) / 1.2)))]
            if len(pts) > 1: P.line(pts, RED + (255,), 5)
            P.text(P.w - 40, 175, '-$$$', 22, RED, 'rm', 'xb')
        return holo(img, S, (0, 4.4, .5), pan, (460, 200), k=(st - 1.0) / .25, col=RED)
    if i == 1:
        c = cam(k, ((-2.0, 1.0, 8.0), (0, 12.0, -10), 60), ((-1.0, 1.2, 7.0), (2.0, 12.0, -10), 56), pb=1.0)
        S = SKY(c, lt)
        plane(S, (-14 + 22 * k, 11.0 + 1.5 * k, -6.0), .15, 1.6)
        img = skydone(S)
        return chips(img, [('FLIGHT TO', CYAN), ('DALLAS, TEXAS', YEL)], k=st / .2)
    if i == 2:
        c = cam(k, ((1.6, 3.6, 7.4), (-3.2, 2.5, 1.0), 46), ((1.8, 3.3, 6.4), (-.8, 2.5, .6), 42), pb=1.0)
        S = BR(c, lt)
        guy(S, 'antioco', (.6, 0, -.3), -.3, P=A(st, [(0, ARMS_CROSSED), (.8, HANDS_HIPS)]), expr='smug')
        guy(S, 'exec9', (2.1, 0, .1), -.5, P=pv(ARMS_CROSSED), expr='sceptic')
        for nm, a, b in (('reed', (-4.6, 0, 1.2), (-1.5, 0, 1.0)), ('marc', (-5.9, 0, 2.2), (-2.7, 0, 1.9))):
            p, y, P = I.walk(st, 0, sd * .9, a, b, 1.2)
            h = guy(S, nm, p, y, P=P, expr='determined')
            if nm == 'reed': I.prop_in_hand(S, h, 'l', 'bag', '#2a2a30')
        img = brdone(S)
        return holo(img, S, (.6, 4.5, -.3), pan_big('THE OFFER', 'SELL NETFLIX', 'the whole company', CYAN, WHT, 'DEAL?', YEL, 56), (480, 140), k=(st - .3) / .3)
    if i == 3:
        # the giant: low angle, power pose
        p = (0, 0, -.42)
        c = cam(k, ((-.8, 1.5, 2.9), (0, 2.9, -.6), 50), ((.5, 1.6, 2.5), (0, 3.0, -.6), 47), pb=1.0)
        S = BR(c, lt)
        P = A(st, [(0, HANDS_HIPS), (.35, pz(armL=(.15, .85, 1.7), handL='fist', wristL=(.6, 0.), armR=(1.2, .7, .6), handR='open', wristR=(-.4, 0.), torso=(-.12, 0), head=(-.18, .1, .06), lean=(-.06, 0), twist=-.15, squash=-.03))])
        guy(S, 'antioco', p, 0.0, P=P, expr='smug', look=(0, -.3))
        img = brdone(S, dof=(3.3, .05))
        def pan(P):
            P.header('BLOCKBUSTER', BY, 'THE GIANT', BY)
            P.big(P.w / 2, 98, 'VIDEO RENTAL KING', 34, WHT)
            P.text(P.w / 2, 142, 'thousands of stores', 16, BY, 'mm', 'xb')
        return holo(img, S, (0, 4.5, -.6), pan, (480, 160), k=st / .2, col=YEL)
    # Reed slides the offer across the table (camera over the table, faces clear)
    pos = (-.7, 0, -.15)
    c = cam(k, ((-1.9, 3.1, -3.6), (-.5, 2.75, -.3), 42), ((-1.6, 3.0, -3.3), (-.5, 2.8, -.3), 39), pb=1.0)
    S = BR(c, lt)
    rev_wall(S, 'board')
    face_light(S, pos, -1.6, '#ffe2c4', 1.3)
    a = ease(cl(st / .9))
    pp = (-.75, 1.285, -1.0 - .45 * a)
    P = pz(head=(.12, 0, 0), torso=(.25, 0), handR='flat', armL=(.4, .3, .8), handL='open', lean=(.05, 0))
    P = I.reach('reed', pos, PI, P, 'r', (pp[0] + .05, 1.36, pp[2] + .12))
    guy(S, 'reed', pos, PI, P=P, expr=I.expr_blend(st, [(0, 'determined'), (1.0, 'nervous')]), talk=True)
    guy(S, 'marc', (.5, 0, .25), PI - .25, P=pz(armL=(.9, -.35, 1.9), armR=(.95, -.35, 1.85), head=(.1, 0, 0)), expr='nervous')
    S.rs.pbox(V(*pp), V(.22, .004, .3), M('#f6f4ee', .2), Ry(.1))
    S.rs.pbox(V(pp[0], pp[1] + .005, pp[2] - .1), V(.15, .001, .02), M('#2a2a30', .2), Ry(.1))
    S.rs.pbox(V(pp[0], pp[1] + .005, pp[2] + .05), V(.12, .001, .015), M('#2a8a4a', .2), Ry(.1))
    img = brdone(S, dof=(3.1, .05))
    def pan(P):
        P.header('ASKING PRICE', GRN, 'OFFER', YEL)
        P.big(P.w / 2, 100, '$' + counter(0, 50_000_000, st, 1.0), 50, GRN)
    img = holo(img, S, None, pan, (500, 150), k=st / .15, col=GRN, beam=False)
    return burst(img, 360, 300, st - 1.0, (140, 255, 160), 18, .5)

# ================================================================== s12 boss barely stops laughing; answer: no
def big_laugh(st, ph=0.0, amp=1.0):
    """cartoony belly laugh: leaning back, both hands on the belly, shaking"""
    hh = .06 * amp * math.sin(st * 22 + ph); h2 = .08 * amp * math.sin(st * 3.1 + ph)
    return pz(armL=(.55, .55, 2.0), armR=(.6, .5, 1.9), handL='open', handR='open', torso=(-.28 + hh + h2, .06 * math.sin(st * 2.3)), head=(-.42 + hh * 1.5, .1 * math.sin(st * 2.0), .08),
              lean=(-.1 + h2 * .5, 0), shrug=.7 + 2 * hh, bob=-abs(hh), squash=-.02 + hh * .4, legL=(.1, .2), legR=(-.05, .1))
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'boss', 1.2) - .15; t2 = Wd('s12', 'barely', 1.8) + .55; t3 = Wd('s12', 'no', 4.3) - .35
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        p = (.9, 0, .9); c = ccu(p, k, -.35); S = BR(c, lt)
        guy(S, 'marc', p, .2, P=A(st, [(0, REST), (.1, pz(armL=(1.6, .6, 1.6), handL='open', head=(0, -.25, .1), lean=(.06, -.05)))]), expr='smug', talk=True, look=(.6, 0))
        img = brdone(S, dof=(4.6, .06))
        return chips(img, [("MARC'S VERSION", PINK)], k=st / .2)
    if i == 1:
        p = (0, 0, -.42)
        c = cam(k, ((.5, 2.6, 2.9), (0, 2.75, p[2]), 42), ((.2, 2.45, 2.2), (0, 2.8, p[2]), 36), pb=1.0)
        S = BR(c, lt)
        h = guy(S, 'antioco', p, 0.0, P=big_laugh(st), expr='laugh', mshape='laugh', eyes='closed')
        img = brdone(S, dof=(2.6, .05))
        img = tears(img, S, h['head'], st)
        img = bubble(img, S, (.3, 3.6, p[2]), 'HA HA HA!', k=st / .12, col=YEL)
        return holo(img, S, None, pan_big('BLOCKBUSTER\'S BOSS', 'LAUGHING', 'barely stopping', YEL, YEL, 'LOL', RED, 52), (460, 140), k=(st - .2) / .25, col=YEL, beam=False)
    if i == 2:
        # wide over Reed & Marc's shoulders: both Blockbuster bosses in stitches
        c = cam(k, ((-.2, 3.4, 4.6), (.3, 2.6, -.9), 44), ((.3, 3.3, 3.9), (.3, 2.65, -.9), 40), pb=1.0)
        S = BR(c, lt)
        h1 = guy(S, 'antioco', (-.5, 0, -.42), .2, P=big_laugh(st + 1.3, 0, 1.0), expr='laugh', mshape='laugh', eyes='closed')
        guy(S, 'exec9', (1.15, 0, -.4), -.25, P=padd(big_laugh(st, 1.7, .8), dict(torso=(.55, .1), head=(.3, -.2, -.1))), expr='laugh', mshape='laugh')
        guy(S, 'reed', (-.9, 0, 2.0), PI + .2, P=pz(armL=(.3, .2, .5), armR=(.35, .2, .4), head=(.05, .2, -.1), shrug=.3), expr='nervous')
        guy(S, 'marc', (1.0, 0, 2.2), PI - .25, P=pz(armL=(.9, -.35, 1.9), armR=(.95, -.35, 1.85), head=(0, -.2, .1)), expr='sceptic')
        img = brdone(S, dof=(4.6, .04))
        return tears(img, S, h1['head'], st)
    p = (0, 0, -.42); c = cam(k, ((0, 3.0, 3.2), (0, 2.85, p[2]), 40), ((0, 2.95, 1.7), (0, 2.85, p[2]), 30), pb=1.0)
    S = BR(c, lt, shake=.3 if st > .3 else 0)
    guy(S, 'antioco', p, 0.0, P=A(st, [(0, ARMS_CROSSED), (.3, pz(armR=(1.5, .3, .4), handR='flat', wristR=(-.9, 0.), armL=(.4, .3, 1.4), head=(0, .2 * math.sin(st * 9), 0)))]), expr='angry', talk=st > .3)
    img = brdone(S, dof=(2.6, .06))
    img = burst(img, 360, 450, st - .3, (255, 90, 90), 20, .5)
    return bubble(img, S, (0, 3.6, p[2]), 'NO.', k=(st - .3) / .1, col=RED)

# ================================================================== s13 2007 streaming (WAOUH: fly into the TV), no disc, no mailbox
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'streaming', 1.9) - .25; t2 = Wd('s13', 'no', 3.9) - .15; t3 = Wd('s13', 'mailbox', 4.9) - .25
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    fam = (('kid9', (-1.2, 0, 1.75)), ('mom9', (0, 0, 1.75)), ('teen9', (1.2, 0, 1.75)))
    if i == 0:
        c = cam(k, ((-3.4, 3.2, -1.1), (-.1, 2.1, 1.75), 46), ((-3.0, 3.0, -.7), (.1, 2.15, 1.75), 43), pb=1.0)
        S = LV(c, lt)
        rev_wall(S, 'living')
        face_light(S, (0, 0, 1.75), -1.7, '#ffd8c0', 1.4, 3.3, 0)
        for j, (nm, p) in enumerate(fam):
            P = couch_pose(A(st + j * .15, [(0, pz(armR=(.4, .5, 1.2), armL=(.4, .5, 1.2))), (.7, pz(armR=(1.7, .3, .5), armL=(1.0, .7, 1.3), handR='open' if j else 'grab', handL='open', head=(-.1, 0, 0)))]))
            h = guy(S, nm, p, PI + (j - 1) * .12, P=P, expr=('excited', 'happy', 'love')[j])
            if j == 0: I.prop_in_hand(S, h, 'r', 'phone')
        img = lvdone(S, dof=(4.2, .05))
        img = datehit(img, '2007', st, .3, YEL, 1.1)
        return chips(img, [('STREAMING', NR), ('WATCH NOW', YEL)], k=(st - .8) / .25)
    if i == 1:
        # WAOUH: the camera flies over the family and INTO the TV, the 2007 "Watch Now" screen fills the frame
        a = cl(st / 1.05); e = a * a * (3 - 2 * a)
        p0 = np.array((.5, 3.55, 4.6)); p1 = np.array((-.55, 3.05, -1.25))
        g0 = np.array((0, 2.6, -4.0)); g1 = np.array((-.55, 3.05, -4.0))
        pc = p0 + (p1 - p0) * (e ** 1.4); gc = g0 + (g1 - g0) * e
        uiT = lt
        if st < 1.05:
            S = LV(((tuple(pc)), tuple(gc), 44 - 6 * e), lt)
            _al(S, (1.5, 4.2, 3.6), '#ffc890', 1.3, 4.5); _al(S, (-1.5, 3.6, -1.0), '#ff5060', .9, 4.0)
            for j, (nm, p) in enumerate(fam):
                guy(S, nm, p, PI, P=couch_pose(pz(armR=(1.2 + .3 * j, .4, .6), handR='open', head=(-.15, 0, 0))), expr='excited')
            img = lvdone(S)
            img = ui_on_tv(img, S, uiT, 0.0, 0.0)
            img = flash(img, .25 * cl((st - .85) / .2))
            return img
        b = cl((st - 1.05) / (sd - 1.05))
        zx = lerp(.36, .14, ease(b)); zy = lerp(.48, .42, ease(b)); z = lerp(1.18, 1.9, ease(cl(b / .7)))
        press = cl((b - .62) / .12)
        img = ui_full(uiT, zx, zy, z, cl(b * 2), press)
        img = flash(img, .25 * (1 - cl((st - 1.05) / .2)))
        if press > 0:
            img = burst(img, 360, 600, (b - .62) * sd, (255, 255, 255), 24, .5, 80, 700)
            img = flash(img, .55 * cl((b - .7) / .25))
        return chips(img, [('OVER THE INTERNET', NR), ('PRESS PLAY', GRN)], k=(st - 1.15) / .25)
    if i == 2:
        p = (-1.2, 0, 1.75)
        c = cam(k, ((p[0] + .9, 2.45, p[2] - 3.3), (p[0] + .3, 1.95, p[2]), 42), ((p[0] + .7, 2.4, p[2] - 2.9), (p[0] + .3, 2.0, p[2]), 39), pb=1.0)
        S = LV(c, lt)
        rev_wall(S, 'living')
        face_light(S, p, -1.6, '#ffd8c0', 1.4, 3.1, .3)
        tk = .35
        P = couch_pose(A(st, [(0, pz(armR=(1.5, .2, .5), handR='grab', head=(.1, 0, 0))), (tk - .12, pz(armR=(2.4, -.3, 1.6), handR='grab', torso=(-.1, 0), twist=-.3)),
                              (tk, pz(armR=(2.6, .9, .2), handR='open', armL=(1.0, .7, 1.3), handL='open', shrug=.8, head=(-.1, .2, .1)))]))
        h = guy(S, 'kid9', p, PI, P=P, expr=I.expr_blend(st, [(0, 'sceptic'), (tk, 'laugh')]))
        if st < tk: hprop(S, h, 'r', 'cd', 1.3)
        else:
            a = st - tk; cp = (p[0] - .3 - 1.6 * a, 3.3 + 2.0 * a - 4 * a * a, p[2] + .3 + .8 * a)
            N.cd_disc(S, cp, Rx(a * 14) @ Rz(a * 9), 1.4)
        guy(S, 'mom9', (0, 0, 1.75), PI, P=couch_pose(pz(armL=(.6, .4, 1.5), handL='open', head=(-.05, -.35, 0))), expr='laugh')
        img = lvdone(S, dof=(3.2, .05))
        img = slam_x(img, 540, 380, st - .55, 150)
        return chips(img, [('NO DISC', RED)], k=st / .15)
    # no mailbox: the empty mailbox at dusk, red X slams
    c = cam(k, ((.4, 2.8, 6.2), (-2.7, 1.9, 1.4), 40), ((.1, 2.7, 5.7), (-2.7, 1.9, 1.4), 37), pb=1.0)
    S = PO(c, lt, flag=0.0, door=.6 + .1 * math.sin(lt * 3))
    img = podone(S, dof=(4.0, .05))
    img = grey(img, .3)
    img = slam_x(img, 360, 520, st - .25, 260)
    return chips(img, [('NO DISC', RED), ('NO MAILBOX', RED)], k=1.0)

# ================================================================== s14 2010 Blockbuster bankrupt; last store in Oregon
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'bankrupt', 2.3) - .2; t2 = Wd('s14', 'today', 3.2) - .15; t3 = Wd('s14', 'store', 4.9) - .2
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 3.9, 6.6), (.2, 2.3, -.2), 44), ((-.5, 3.4, 5.4), (0, 2.3, .2), 41), pb=1.0)
        S = VS(c, lt, closed=True)
        p, y, P = I.walk(st, .2, sd, (1.6, 0, -1.3), (-.4, 0, 1.0), .2)
        P = pmix(P, pv(P, armR=(.75, .3, 1.0), armL=(.75, .3, 1.0), handR='grab', handL='grab', head=(.08, 0, 0), shrug=-.3), 1.0)
        h = guy(S, 'clerk', p, y, P=P, expr='sad')
        hp = (np.asarray(h['hand_r'], np.float32) + np.asarray(h['hand_l'], np.float32)) / 2
        S.rs.pbox(V(*(hp + V(0, -.05, .12))), V(.42, .22, .3), M('#c89a5a', .15), Ry(y))
        for j in range(4): N.vhs(S, tuple(hp + V(-.25 + j * .17, .2, .12)), Ry(y) @ Rz(PI / 2), '#1a1a20', '#f4f0e0', .7)
        img = vsdone(S)
        img = grey(img, .4)
        img = datehit(img, '2010', st, .3, YEL, 1.0)
        return chips(img, [('BLOCKBUSTER', BB), ('STORE CLOSING', RED)], k=(st - .8) / .25)
    if i == 1:
        p = (0, 0, .6); c = cam(k, ((.8, 1.7, 4.0), (0, 2.45, p[2]), 42), ((.5, 1.65, 3.4), (0, 2.5, p[2]), 39), pb=1.0)
        S = VS(c, lt, closed=True)
        guy(S, 'clerk', p, .0, P=A(st, [(0, SLUMP), (.2, padd(FACEPALM, dict(torso=(.15, 0), shrug=-.2)))]), expr='sad')
        img = vsdone(S, dof=(2.6, .05))
        img = grey(img, .45)
        return holo(img, S, (0, 3.5, p[2]), pan_big('2010', 'BANKRUPT', None, RED, RED, 'END', RED, 70), (420, 130), k=st / .15, col=RED)
    if i == 2:
        # crane down onto the last one
        c = cam(k, ((-.8, 9.5, 10.5), (0, 2.6, -1.5), 50), ((-.9, 4.2, 7.6), (0, 2.8, -.8), 44), pb=1.0)
        S = VS(c, lt, last=True)
        extras_store(S, lt)
        guy(S, 'manager', (0, 0, .4), 0.0, P=padd(wave(lt), bounce(lt, 1.6, .25)), expr='happy')
        guy(S, 'teen9', (-1.7, 0, 1.0), .5, P=A(st, [(0, REST), (.4, pv(THUMBS))]), expr='excited')
        img = vsdone(S)
        return chips(img, [('TODAY', GRN), ('JUST ONE LEFT', YEL)], k=st / .25)
    c = cam(k, ((-1.2, 3.1, 5.2), (-.6, 2.3, .5), 42), ((-.5, 3.0, 4.6), (-.6, 2.35, .5), 40), pb=1.0)
    S = VS(c, lt, last=True)
    guy(S, 'manager', (0, 0, .4), -.15, P=padd(wave(lt), bounce(lt, 1.6, .25)), expr='happy', talk=True)
    guy(S, 'teen9', (-1.4, 0, .9), .45, P=A(st, [(0, pv(THUMBS)), (.6, pz(armR=(2.5, .4, .3), handR='fist', armL=(.4, .3, .6)))]), expr='excited')
    img = vsdone(S, dof=(3.8, .05))
    def pan(P):
        P.header('THE LAST BLOCKBUSTER', BY, '1 LEFT', RED)
        P.big(P.w / 2, 100, 'BEND, OREGON', 42, WHT)
        P.text(P.w / 2, 146, 'still open today', 16, BY, 'mm', 'xb')
    return holo(img, S, (0, 4.3, .4), pan, (480, 170), k=st / .25, col=YEL)

# ================================================================== s15 300M+ subscribers worldwide
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'more', 1.0) - .2; t2 = Wd('s15', 'subscribers', 2.7) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    ct = lt - t1
    def pan(P):
        P.header('SUBSCRIBERS', NR, 'WORLDWIDE', GRN)
        P.big(P.w / 2, 100, counter(0, 300_000_000, ct, 2.6) + '+', 46, WHT)
        P.text(P.w / 2, 148, 'more than 300 million', 16, YEL, 'mm', 'xb')
    if i == 0:
        img = ui_full(lt + 3, .12, .22, 2.8 - 1.5 * eout(st / sd), 0.0, 0.0)
        img = vign(img, .4)
        return chips(img, [('AND NETFLIX?', NR)], k=st / .15)
    if i == 1:
        c = cam(k, ((-3.6, 3.3, -1.6), (-.1, 2.5, 1.0), 48), ((-3.1, 3.1, -1.2), (.1, 2.55, 1.0), 45), pb=1.0)
        S = LV(c, lt)
        rev_wall(S, 'living')
        face_light(S, (0, 0, 1.0), -1.9, '#ffd8c0', 1.4, 3.6, 0)
        I.confetti(S, (0, 4.0, 1.2), ct, .1)
        for nm, p, y, P in I.group_jump(['kid9', 'mom9', 'teen9'], (0, 0, .88), ct, .15, yaw=PI):
            guy(S, nm, p, y, P=P, expr='laugh')
        img = lvdone(S)
        return holo(img, S, None, pan, (500, 170), k=st / .2, col=RED, beam=False)
    c = cam(k, ((3.4, 1.5, -1.6), (0, 2.9, 1.0), 52), ((2.9, 1.6, -1.2), (0, 3.0, 1.0), 49), pb=1.0)
    S = LV(c, lt)
    rev_wall(S, 'living')
    face_light(S, (0, 0, 1.0), -1.6, '#ffd8c0', 1.4, 3.2, 0)
    I.confetti(S, (0, 4.0, 1.2), ct, .1)
    for nm, p, y, P in I.group_jump(['kid9', 'mom9', 'teen9'], (0, 0, .88), ct, .15, yaw=PI):
        guy(S, nm, p, y, P=P, expr='laugh')
    img = lvdone(S, dof=(3.8, .04))
    img = sparkle(img, S, (0, 4.2, 1.0), st % .9, 8)
    return holo(img, S, None, pan, (500, 170), k=1.0, col=RED, beam=False)

# ================================================================== s16 from a $40 late fee to the biggest streaming service
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'to', 1.6) - .2; t2 = Wd('s16', 'service', 2.8) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (.2, 0, .1); c = cam(k, ((p[0] + .4, 3.0, p[2] + 3.4), (p[0], 2.85, p[2]), 40), ((p[0], 2.95, p[2] + 2.4), (p[0], 2.85, p[2]), 32), pb=1.0)
        S = VS(c, lt)
        guy(S, 'reed', p, .1, P=SHOCK, expr='shock', mshape='O', eyes='wide')
        img = vsdone(S, dof=(2.6, .06))
        img = grey(img, .7)
        return holo(img, S, (p[0], 3.95, p[2]), late_pan(st), (420, 170), k=st / .15, col=RED)
    def pan(P):
        P.header('BIGGEST STREAMING SERVICE', NR, '#1', GRN)
        nfword(P, P.w / 2, 100, 64)
        P.text(P.w / 2, 148, 'on the planet', 18, YEL, 'mm', 'xb')
    ct = lt - t1
    if i == 1:
        c = cam(k, ((-.6, 3.2, 5.2), (0, 2.9, .5), 40), ((.4, 3.05, 4.4), (0, 3.0, .5), 36), pb=1.0)
        S = OF(c, lt)
        I.confetti(S, (0, 4.5, 0), ct, .05)
        for nm, p, y, P in I.shoulders(['reed', 'marc'], (0, 0, .5), ct, gap=.95):
            guy(S, nm, p, y, P=P, expr='love' if nm == 'marc' else 'laugh')
        img = ofdone(S, dof=(4.4, .05))
        return holo(img, S, None, pan, (500, 170), k=st / .2, col=RED, beam=False)
    # crane up: the whole start-up cheering
    c = cam(k, ((-1.2, 3.4, 7.4), (0, 2.8, .3), 44), ((-.6, 7.6, 9.4), (0, 2.2, -.3), 48), pb=1.0)
    S = OF(c, lt)
    I.confetti(S, (0, 4.5, 0), ct, .05)
    for nm, p, y, P in I.shoulders(['reed', 'marc'], (0, 0, .5), ct, gap=.95):
        guy(S, nm, p, y, P=P, expr='love' if nm == 'marc' else 'laugh')
    for j, nm in enumerate(('packer1', 'packer2')):
        guy(S, nm, (-2.3 + 4.6 * j, 0, 1.1), (.4, -.4)[j], P=padd(CHEER, jump(st, .1 + .15 * j, .7, .6)), expr='laugh')
    img = ofdone(S)
    return holo(img, S, None, pan, (500, 170), k=1.0, col=RED, beam=False)

# ================================================================== s17 ending + CTA
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'maybe', 2.4) - .2; t2 = Wd('s17', 'what', 3.7) - .15; t3 = Wd('s17', 'tell', 5.1) - .2
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        # callback: over the clerk's shoulder, a teen returns a tape late
        tp = (1.35, 0, -.95)
        c = cam(k, ((2.25, 3.35, -4.0), (1.35, 2.7, -.95), 40), ((2.05, 3.25, -3.75), (1.35, 2.75, -.95), 36), pb=1.0)
        S = VS(c, lt)
        rev_wall(S, 'vstore')
        face_light(S, tp, -1.4, '#ffe2c4', 1.4, 3.2, 0)
        P = pz(head=(.12, -.1, -.08), torso=(.05, 0), handR='grab', armL=(.9, .7, 1.7), handL='open', shrug=.7)
        P = I.reach('teen9', tp, PI, P, 'r', (1.55, 1.95, -1.75))
        h = guy(S, 'teen9', tp, PI, P=P, expr='nervous', look=(.2, .2)); hprop(S, h, 'r', 'vhs', 1.2)
        guy(S, 'clerk', CLK, PI * 0 - .1, P=A(st, [(0, ARMS_CROSSED), (.6, pz(armR=(1.4, .1, .3), handR='flat', armL=(.9, -.35, 1.9)))]), expr='smug')
        img = vsdone(S, dof=(3.0, .05))
        img = sweat(img, S, h['head'], lt, 1, 2)
        return bubble(img, S, (1.4, 3.3, -.95), 'LATE AGAIN?', k=(st - .3) / .2, col=ORG)
    if i == 1:
        p = (0, 0, .5); c = ccu(p, k, .3); S = OF(c, lt)
        guy(S, 'reed', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(1.5, .35, .9), handR='thumbs', wristR=(0., -.3), armL=(.9, .5, 1.6), handL='open', head=(-.05, .1, .12), twist=.15))]), expr='smug', browLR=(.5, -.3), talk=True)
        img = ofdone(S, dof=(4.6, .06))
        return holo(img, S, (0, 3.9, .5), pan_big('PRO TIP', 'START A COMPANY', 'like Reed & Marc', YEL, YEL, 'TIP', GRN, 40), (500, 150), k=st / .2, col=YEL)
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 70, 'FOLLOW FOR MORE  +  COMMENT!', 18, YEL, 'mm', 'xb')
        P.text(P.w / 2, 98, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 120, P.w - 30, 158), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 139, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    ct = lt - t2
    if i == 2:
        c = cam(k, ((-1.0, 3.1, 7.8), (0, 2.9, .4), 42), ((-.5, 2.95, 7.0), (0, 2.95, .4), 40), pb=1.0)
        S = OF(c, lt)
        for nm, p, y, P in I.shoulders(['reed', 'marc'], (0, 0, .6), ct, gap=.95):
            guy(S, nm, p, y, P=P, expr='laugh')
        img = ofdone(S)
        return holo(img, S, None, pan, (520, 180), k=st / .3, col=YEL, beam=False)
    c = cam(k, ((.8, 3.5, 8.6), (0, 2.9, .2), 46), ((1.2, 3.9, 10.2), (0, 2.8, .0), 48), pb=1.0)
    S = OF(c, lt)
    for nm, p, y, P in I.shoulders(['reed', 'marc'], (0, 0, .6), ct, gap=.95):
        guy(S, nm, p, y, P=P, expr='laugh')
    for j, nm in enumerate(('packer1', 'packer2')):
        guy(S, nm, (-2.4 + 4.8 * j, 0, 1.0), (.4, -.4)[j], P=padd(pv(wave(lt + j)), bounce(lt, 1.8, .3, j)), expr='laugh')
    img = ofdone(S)
    return holo(img, S, None, pan, (520, 180), k=1.0, col=YEL, beam=False)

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

