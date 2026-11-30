"""Origin Story ep7 — How were potato chips created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e07')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import sets_v3 as V3
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e07/voice.wav'
TIM = json.load(open('/home/claude/c2e07/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e07/title_words.json'))
TITLE_W = ['HOW', 'WERE', 'POTATO', 'CHIPS', 'CREATED?']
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

# ================================================================== Potato chips: sets, props, helpers
import chip_sets as C7
PH.update(george=.4, rich=1.7, waiter=2.6, guestw=1.3, historian=.7, grocer=2.0, laura=.9, wk1=2.2, wk2=1.1, herman=2.9, teen1=.3, teen2=1.9)
GEO = (-.9, 0, .5); RIC = (.9, 0, .5)
def KI(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); C7.kitchen53(S, lt, **kw); return S
def kdone(S, dof=None): return done(S, C7.wood_floor(), dof)
def DI(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); C7.dining53(S, lt, **kw); return S
def ddone(S, dof=None): return done(S, C7.dining_floor(), dof)
def LX(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.ALPINE, shake=shake, lt=lt); C7.lake_ext(S, lt, **kw); return S
def xdone(S, dof=None): return done(S, C7.lake_ground(), dof)
def ST(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); C7.store26(S, lt, **kw); return S
def sdone(S, dof=None): return done(S, C7.wood_floor(), dof)
def SC(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); C7.scudder(S, lt, **kw); return S
def cdone(S, dof=None): return done(S, C7.wood_floor('#7a6a52', '#6e5e48'), dof)
def RD(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.ALPINE, shake=shake, lt=lt); C7.road30(S, lt, **kw); return S
def rdone(S, dof=None): return done(S, C7.road_ground(), dof)
def OH(c, lt, shake=0.0):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); V3.office80(S, lt, view='night', cans=False); return S
def odone(S, dof=None): return done(S, V3.office80_floor(), dof)

def mid(k, p, side=0.0, dist=5.6, h=2.7, fov=40, ty=2.35):
    a = ((p[0] + side - .5, h + .25, p[2] + dist), (p[0], ty - .05, p[2]), fov + 2)
    b = ((p[0] + side + .4, h, p[2] + dist - 1.0), (p[0], ty, p[2]), fov)
    return cam(k, a, b, pb=1.0)
def two(k, dist=7.2, side=0.0, h=2.8, fov=42, z=.5):
    return cam(k, ((side - .8, h + .3, z + dist), (0, 2.3, z), fov + 2), ((side + .6, h, z + dist - 1.2), (0, 2.4, z), fov), pb=1.0)
def wide(k, key, set_):
    p, g, f = C7.CAMS7[set_][key]
    a = ((p[0] - .8, p[1] + .3, p[2] + .8), g, f + 2); b = ((p[0] + .8, p[1], p[2] - .6), g, f)
    return cam(k, a, b, pb=1.0)

def hold_plate(S, h, side='r', chips_=1.0, fries=0):
    p, R = in_hand(h, side, (0, -.02, .12)); C7.plate(S, (p[0], p[1] - .02, p[2]), .8, chips_, 3, fries)
def hold_chip(S, h, side='r'):
    p, R = in_hand(h, side, (0, .06, .12)); C7.chip(S, p, 1.6, 2)
def hold_bag(S, h, side='r', wax=False, col='#f0c030'):
    p, R = in_hand(h, side, (0, -.1, .1))
    if wax: C7.wax_bag(S, (p[0], p[1] - .28, p[2]), 1.1)
    else: C7.chip_bag(S, (p[0], p[1] - .28, p[2]), 1.0, col)
def hold_salt(S, h, side='r'):
    p, R = in_hand(h, side, (0, -.05, .06)); C7.salt_shaker(S, (p[0], p[1] - .1, p[2]), 1.3)
def hold_knife(S, h, side='r'):
    p, R = in_hand(h, side, (0, -.04, .2)); C7.knife(S, p, R @ Ry(PI / 2))
def hold_book(S, h, side='r'):
    p, R = in_hand(h, side, (0, .05, .12))
    S.rs.pbox(V(*p), V(.3, .4, .07), M('#7a2a2a', .3), R); S.rs.pbox(V(*p) + R @ V(.02, 0, .0), V(.28, .38, .075), M('#f0e8d0', .2), R)
def hold_iron(S, h, side='r'):
    p, R = in_hand(h, side, (0, -.25, .05)); C7.iron(S, p, 0.0, .6)
STIR = lambda t: pz(armR=(1.0 + .15 * math.sin(t * 6), .1 + .15 * math.cos(t * 6), .9), armL=(.6, .3, 1.2), handR='grab', handL='open', head=(.25, .2 * math.sin(t * 6), 0), torso=(.12, 0), twist=.1 * math.sin(t * 6))
EAT = pz(armR=(2.2, -.1, 1.8), handR='grab', head=(-.15, 0, 0), armL=(.3, .3, .5), lean=(-.03, 0.))
SERVE = pz(armR=(1.3, .2, .9), handR='flat', armL=(.4, .3, .6), head=(.05, 0, .05))
CHOP = lambda t: pz(armR=(1.1 + .25 * abs(math.sin(t * 9)), .1, .8), handR='grab', armL=(.9, .3, .9), handL='flat', head=(.35, 0, 0), torso=(.15, 0))
SALTP = lambda t: pz(armR=(2.6, .2, .3 + .2 * math.sin(t * 14)), handR='grab', armL=(.6, .5, .3), head=(.1, 0, 0), twist=.1, lean=(.04, 0.))
IRONP = lambda t: pz(armR=(1.0, .1 + .25 * math.sin(t * 5), .9), handR='grab', armL=(.7, .3, 1.0), handL='flat', head=(.15, .1 * math.sin(t * 5), 0), torso=(.18, 0))

# ================================================================== s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.4, 2.9, 7.6), (0, 2.6, 0), 40), ((-.3, 2.75, 6.4), (0, 2.6, 0), 36), pb=1.0)
    S = KI(c, lt)
    h = guy(S, 'george', GEO, .25, P=A(lt, [(0, SERVE), (TITLE_T[4], CHEER)]), expr='excited' if lt > TITLE_T[4] else 'smug'); hold_plate(S, h)
    guy(S, 'rich', RIC, -.25, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3))), (TITLE_T[4], SHOCK)]), expr='shock' if lt > TITLE_T[4] else 'sceptic', mouth=.6 if lt > TITLE_T[4] else 0)
    img = kdone(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    GOLD = (255, 200, 40)
    spec = [('HOW', WHT, 96, 440), ('WERE', WHT, 96, 545), ('POTATO', GOLD, 104, 660), ('CHIPS', GOLD, 112, 775), ('CREATED?', WHT, 90, 890)]
    shake = 0.0; fl = 0.0; chroma = 0.0
    for i, (txt, col, sz, y) in enumerate(spec):
        t0 = TITLE_T[i]
        if lt < t0 - .02: continue
        k = (lt - t0 + .02) / .16
        s = 2.6 - 1.6 * back(min(k, 1), 2.4) if k < 1 else 1.0 + .015 * math.sin(lt * 7 + i)
        dt = lt - t0 - .1
        if 0 < dt < .5:
            shake = max(shake, 16 * math.exp(-dt * 10) * (1.4 if i in (2, 3) else 1)); chroma = max(chroma, 10 * math.exp(-dt * 12))
        if -0.02 < lt - t0 < .12: fl = max(fl, .55 * (1 - (lt - t0 + .02) / .14))
        fz = int(sz * s); f = fnt(fz, 'black')
        x = 360; st = max(7, fz // 12)
        d.text((x + 6, y + 10), txt, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=st, stroke_fill=(0, 0, 0, 160))
        d.text((x, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st, stroke_fill=(8, 12, 32, 255))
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
    if lt > TITLE_T[4] + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 7', YEL)], y=.73, k=(lt - TITLE_T[4] - .25) / .3)
    return img

# ================================================================== s01 hook: invented to annoy a customer. legend.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'customer', 2.4) - .25; t2 = Wd('s01', 'least', 3.4) - .3
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = wide(k, 'main', 'kitchen53'); S = KI(c, lt)
        h = guy(S, 'george', (0, 0, .5), 0, P=A(st, [(0, REST), (.25, SERVE)]), expr='smug', talk=True); hold_plate(S, h)
        img = kdone(S)
        return holo(img, S, (0, 3.8, .5), pan_big('INVENTED TO...', 'ANNOY', 'someone. On purpose.', RED, RED, '1853', YEL, 76), (480, 170), k=(st - .2) / .3, col=RED)
    if i == 1:
        p = (.4, 0, .5); c = ccu(p, k, -.3)
        S = DI(c, lt)
        guy(S, 'rich', p, -.2, P=A(st, [(0, REST), (.1, ARMS_CROSSED)]), expr='angry')
        img = ddone(S, dof=(4.6, .06))
        return chips(img, [('A CUSTOMER', RED)], k=st / .3)
    p = (0, 0, .5); c = ccu(p, k, .3)
    S = KI(c, lt)
    guy(S, 'george', p, 0, P=A(st, [(0, REST), (.1, SHRUG)]), expr='smug', talk=True)
    img = kdone(S, dof=(4.6, .06))
    return holo(img, S, (0, 3.9, .5), pan_big('TRUE STORY?', 'LEGEND', 'at least...', ORG, WHT, '?', ORG, 72), (460, 150), k=st / .25, col=ORG)

# ================================================================== s02 1853 Saratoga Springs, Moon's Lake House
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'a', 3.4) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = wide(k, 'wide', 'lake_ext'); S = LX(c, lt)
        img = xdone(S)
        img = chips(img, [('1853', YEL)], k=st / .3)
        return holo(img, S, (0, 3.2, 0), pan_big('LOCATION', 'SARATOGA', 'Springs, New York', CYAN, WHT, 'USA', RED, 64), (500, 160), k=(st - .5) / .3)
    a, b = (-1.6, 0, 1.6), (-.6, 0, .4)
    p, mv = walk_in(st, 0, sd * .6, a, b)
    c = cam(k, ((1.2, 1.4, 7.6), (0, 3.6, -3), 48), ((.2, 1.2, 6.6), (0, 3.8, -3), 46), pb=1.0)
    S = LX(c, lt)
    guy(S, 'rich', p, PI * .85 if mv else .2, P=padd(walkp(lt) if mv else A(st, [(0, REST), (sd * .65, pv(POINT, handR='point'))]), pz()), expr='happy')
    p2 = (p[0] + 1.2, 0, p[2] + .2)
    guy(S, 'guestw', p2, PI * .85 if mv else -.2, P=walkp(lt + .3) if mv else A(st, [(0, REST), (sd * .7, CHEER)]), expr='excited')
    img = xdone(S)
    return holo(img, S, (0, 4.3, -1), pan_big('FANCY LAKE RESORT', "MOON'S", 'Lake House', GRN, WHT, 'RICH', YEL, 76), (480, 170), k=(st - .3) / .3, col=GRN)

# ================================================================== s03 chef George Crum, great cook, short temper
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'great', 2.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((2.0, 3.2, 4.4), (-.5, 2.5, -1.6), 44), ((1.4, 3.0, 3.8), (-.5, 2.5, -1.6), 40), pb=1.0)
        S = KI(c, lt)
        guy(S, 'george', (-.4, 0, -.9), 0, P=STIR(lt), expr='happy')
        img = kdone(S, dof=(4.6, .05))
        return holo(img, S, (-.4, 3.9, -1.6), pan_big('THE CHEF', 'GEORGE CRUM', 'Moon\'s Lake House', CYAN, WHT, 'CHEF', YEL, 56), (520, 160), k=(st - .2) / .3)
    p = (0, 0, .5); c = ccu(p, k, -.3)
    S = KI(c, lt)
    ts = Wd('s03', 'short', 1.2) - t1
    guy(S, 'george', p, 0, P=A(st, [(0, REST), (.1, THUMBS), (ts, pz(armL=(.5, .6, 1.6), armR=(.5, .6, 1.6), handL='fist', handR='fist', head=(-.1, 0, 0)))]), expr='happy' if st < ts else 'angry')
    img = kdone(S, dof=(4.6, .06))
    def pan(P):
        P.header('CHEF STATS', CYAN, 'LV 99', YEL)
        P.row(58, 'COOKING', 'GREAT', WHT, GRN)
        if st > ts - .1: P.row(98, 'TEMPER', 'SHORT!', WHT, RED)
    return holo(img, S, (0, 4.0, .5), pan, (440, 140), k=st / .25)

# ================================================================== s04 customer sends back his potatoes
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'too', 3.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.2, 3.0, 7.4), (.8, 2.4, -.3), 42), ((.2, 2.8, 6.4), (.8, 2.5, -.3), 40), pb=1.0)
        S = DI(c, lt)
        h = guy(S, 'rich', (1.2, 0, .5), -.3, P=A(st, [(0, REST), (.3, pv(SERVE, handR='flat', armR=(1.4, -.3, .6)))]), expr='sceptic')
        guy(S, 'waiter', (-.7, 0, .4), .5, P=A(st, [(0, REST), (.4, pz(armR=(1.3, .2, .9), handR='flat'))]), expr='nervous')
        C7.plate(S, (C7.T53[0] - .3, 1.16, C7.T53[2] + .3), .9, 0, 4, 1)
        img = ddone(S)
        return chips(img, [('ONE DAY...', CYAN), ('SENT BACK', RED)], k=st / .3)
    p = (.6, 0, .5); c = ccu(p, k, .3)
    S = DI(c, lt)
    guy(S, 'rich', p, -.2, P=padd(A(st, [(0, REST), (.1, pv(POINT, handR='point')), (1.2, FACEPALM), (2.2, pz(armL=(1.6, .9, .5), armR=(1.6, .9, .5), handL='open', handR='open'))]), pz()), expr='angry', talk=True)
    img = ddone(S, dof=(4.6, .06))
    ks = [Wd('s04', w, d) - t1 for w, d in (('thick', 3.3), ('soggy', 4.3), ('salty', 5.3))]
    def pan(P):
        P.header('COMPLAINTS', RED, 'ANGRY', RED)
        for j, a in enumerate(('TOO THICK', 'TOO SOGGY', 'NOT SALTY ENOUGH')):
            if st > ks[j] - .15:
                P.row(58 + j * 40, a, '', WHT)
                xmark(P, P.w - 50, 72 + j * 40, 11, RED, (st - ks[j] + .15) / .3)
    return holo(img, S, (.6, 3.9, .5), pan, (460, 190), k=st / .25, col=RED)

# ================================================================== s05 new batch, sent back again
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'sent', 1.3) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((1.8, 3.1, 4.2), (-.6, 2.5, -1.6), 44), ((1.2, 2.9, 3.6), (-.6, 2.5, -1.6), 40), pb=1.0)
        S = KI(c, lt)
        guy(S, 'george', (-.5, 0, -.9), 0, P=STIR(lt), expr='determined')
        img = kdone(S, dof=(4.2, .05))
        return chips(img, [('BATCH #2', YEL)], k=st / .25)
    a, b = (1.6, 0, .2), (-.6, 0, .6)
    p, mv = walk_in(st, 0, sd * .8, a, b)
    c = two(k, 7.0, .3); S = DI(c, lt)
    h = guy(S, 'waiter', p, -PI / 2 if mv else 0, P=padd(walkp(lt) if mv else REST, pz(armR=(1.3, .2, .9), handR='flat')), expr='sad'); hold_plate(S, h, 'r', 0, 1)
    guy(S, 'rich', (1.6, 0, -.1), -.4, P=ARMS_CROSSED, expr='angry')
    img = ddone(S)
    return holo(img, S, (0, 3.9, .2), pan_big('STATUS', 'SENT BACK', 'AGAIN!', RED, RED, 'x2', RED, 62), (460, 150), k=st / .2, col=RED)

# ================================================================== s06 petty, slices paper thin
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'he', 1.4) - .2; t2 = Wd('s06', 'see', 4.2) - .5
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (0, 0, .5); c = ccu(p, k, .3, d0=2.5, d1=2.2)
        S = KI(c, lt)
        guy(S, 'george', p, 0, P=A(st, [(0, REST), (.15, pz(armL=(.5, .6, 1.6), armR=(.9, .4, 1.5), handL='fist', handR='claw', head=(.12, 0, .1)))]), expr='smug', eyes='squint', browtilt=-.6)
        img = kdone(S, dof=(4.2, .06))
        return chips(img, [('PETTY MODE: ON', RED)], k=st / .25)
    if i == 1:
        c = cam(k, ((-.2, 3.1, 3.6), (-1.3, 2.3, -.7), 46), ((-.6, 2.9, 3.0), (-1.3, 2.2, -.7), 42), pb=1.0)
        S = KI(c, lt, potatoes=True)
        h = guy(S, 'george', (-1.4, 0, -1.0), .15, P=CHOP(lt), expr='determined'); hold_knife(S, h)
        C7.box(S, (-1.25, 1.2, -.15), (.7, .05, .38), '#8a6440', .25)
        for x in (-1.85, -.65):
            for z in (-.45, .15): C7.box(S, (x, .6, z), (.05, .6, .05), '#3a2a1e', .3)
        C7.box(S, (-1.25, 1.27, -.15), (.45, .025, .28), '#b88a5a', .2)
        C7.potato(S, (-1.0, 1.38, -.1), 1.2, 4)
        for j in range(int(cl(st / 1.6) * 9)): C7.chip(S, (-1.55 + .06 * j, 1.31 + .004 * j, -.2 + .03 * (j % 3)), 1.0, j)
        img = kdone(S, dof=(3.2, .05))
        return holo(img, S, (-1.4, 3.4, -1.5), pan_big('SLICE THICKNESS', 'PAPER', 'thin. very thin.', CYAN, WHT, '1 mm', YEL, 70), (480, 160), k=st / .25)
    p = (0, 0, .5); c = ccu(p, k, -.2, d0=2.4, d1=2.1)
    S = KI(c, lt)
    h = guy(S, 'george', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(2.3, -.3, 1.5), handR='grab', head=(-.05, .1, 0)))]), expr='excited', eyes='wide'); hold_chip(S, h)
    img = kdone(S, dof=(3.8, .06))
    return chips(img, [('SEE-THROUGH!', YEL)], k=st / .25)

# ================================================================== s07 fries rock hard, salt mountain, take that
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'dumps', 1.4) - .2; t2 = Wd('s07', 'take', 3.3) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((2.2, 2.9, 4.0), (-1.0, 2.5, -1.7), 42), ((1.6, 2.8, 3.4), (-1.0, 2.5, -1.7), 40), pb=1.0)
        S = KI(c, lt)
        guy(S, 'george', (-1.3, 0, -.9), .5, P=STIR(lt * 1.5), expr='angry')
        img = kdone(S, dof=(3.6, .05))
        return holo(img, S, (-.5, 3.4, -3.0), pan_big('FRY MODE', 'ROCK HARD', None, ORG, WHT, 'MAX', RED, 62), (460, 130), k=st / .25, col=ORG)
    if i == 1:
        c = cam(k, ((1.0, 2.6, 2.6), (1.2, 1.8, -1.8), 46), ((.6, 2.4, 2.0), (1.2, 1.9, -1.8), 42), pb=1.0)
        S = KI(c, lt)
        h = guy(S, 'george', (.6, 0, -.9), -.2, P=SALTP(lt), expr='angry'); hold_salt(S, h)
        C7.plate(S, (1.4, 1.27, -1.9), 1.0, 1.0, 7)
        C7.salt_fall(S, (h['hand_r'][0], h['hand_r'][1] - .2, h['hand_r'][2] + .05), lt, 1.0)
        for j in range(int(cl(st / 1.5) * 10)):
            S.rs.ell(V(1.4, 1.4 + j * .03, -1.9), V(.22 - j * .02, .03, .22 - j * .02), M('#ffffff', .3, .15))
        img = kdone(S, dof=(3.4, .05))
        def pan(P):
            P.header('SALT LEVEL', WHT, 'DANGER', RED)
            P.big(P.w / 2, 104, counter(1, 1000, st, 1.0, 'x{:,.0f}'), 62, WHT)
        return holo(img, S, (.6, 3.9, -1.2), pan, (440, 150), k=st / .25, col=RED)
    p = (0, 0, .5); c = cam(k, ((0, 1.2, 4.6), (0, 3.0, .5), 50), ((0, 1.1, 5.6), (0, 3.0, .5), 46), pb=1.0)
    S = KI(c, lt, shake=.05 * math.exp(-st * 4))
    guy(S, 'george', p, 0, P=padd(A(st, [(0, REST), (.05, FISTPUMP)]), jump(st, .05, .6, .4)), expr='laugh', browtilt=-.6)
    img = kdone(S)
    img = shakexy(img, 12 * math.exp(-st * 6), lt)
    return holo(img, S, (0, 4.1, .5), pan_big('REVENGE', 'TAKE THAT!', None, RED, YEL, '!!!', RED, 66), (440, 130), k=st / .15, col=RED)

# ================================================================== s08 one bite... crunch! loves them
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'crunch', 1.8) - .1; t2 = Wd('s08', 'loves', 3.0) - .25
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    p = (.4, 0, .5)
    if i == 0:
        c = ccu(p, k, -.3)
        S = DI(c, lt)
        h = guy(S, 'rich', p, -.1, P=A(st, [(0, REST), (.3, pz(armR=(1.9, -.2, 1.6), handR='grab', head=(.05, 0, 0)))]), expr='sceptic', browLR=(.4, -.2)); hold_chip(S, h)
        img = ddone(S, dof=(4.6, .06))
        return chips(img, [('ONE BITE...', CYAN)], k=st / .25)
    if i == 1:
        c = ccu(p, k, .2, d0=2.4, d1=2.2)
        S = DI(c, lt, shake=.04 * math.exp(-st * 5))
        h = guy(S, 'rich', p, -.1, P=pv(EAT, squash=.05 * math.exp(-st * 6)), expr='shock', eyes='wide', mouth=.4); hold_chip(S, h)
        img = ddone(S, dof=(4.2, .06))
        img = flash(img, .5 * math.exp(-st * 8), (255, 230, 160))
        img = shakexy(img, 10 * math.exp(-st * 7), lt)
        return bubble(img, S, (p[0], 3.5, p[2]), 'CRUNCH!', k=st / .12, sz=44, col=YEL)
    c = cam(k, ((-.6, 1.6, 6.0), (.4, 2.9, .5), 46), ((.6, 1.4, 5.0), (.4, 3.0, .5), 44), pb=1.0)
    S = DI(c, lt)
    h = guy(S, 'rich', p, -.1, P=padd(A(st, [(0, EAT), (.1, CHEER)]), bounce(lt, 1.8, .4)), expr='love'); hold_plate(S, h, 'l')
    img = ddone(S)
    return holo(img, S, (p[0], 4.2, p[2]), pan_big('REVIEW', '10/10', 'he LOVES them', PINK, WHT, 'WOW', PINK, 80), (440, 150), k=st / .2, col=PINK)

# ================================================================== s09 everybody wants Saratoga Chips
@shot('s09')
def s09(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = st / sd
    c = cam(k, ((-1.6, 3.2, 8.6), (0, 2.5, -.5), 46), ((.8, 3.0, 7.6), (0, 2.6, -.5), 44), pb=1.0)
    S = DI(c, lt)
    for j, (nm, x, z, yw) in enumerate((('guestw', -2.2, .2, .4), ('rich', -.7, .6, .1), ('waiter', .8, .5, -.1), ('george', 2.2, .1, -.4))):
        h = guy(S, nm, (x, 0, z), yw, P=padd(A(st, [(0, REST), (.1 + .12 * j, pv(HOLD_UP, handR='grab'))]), bounce(lt, 1.7, .3, j)), expr=('excited', 'laugh', 'happy', 'smug')[j])
        hold_plate(S, h)
    img = ddone(S)
    return holo(img, S, (0, 4.0, .3), pan_big('NEW HIT', 'SARATOGA', 'CHIPS', YEL, YEL, 'HOT', RED, 76), (480, 160), k=st / .25, col=YEL)

# ================================================================== s10 plot twist: historians, cookbook 1817
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'probably', 2.6) - .3; t2 = Wd('s10', 'english', 4.4) - .3
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    p = (0, 0, .5)
    if i == 0:
        c = mid(k, p, .3, 5.6)
        S = OH(c, lt, shake=.03 * math.exp(-st * 5))
        guy(S, 'historian', p, 0, P=A(st, [(0, REST), (.15, pv(POINT, handR='point'))]), expr='smug', talk=True)
        img = odone(S)
        img = flash(img, .45 * math.exp(-st * 7))
        return holo(img, S, (0, 3.9, .5), pan_big('WAIT A MINUTE', 'PLOT TWIST', None, ORG, YEL, '!', ORG, 64), (480, 130), k=st / .15, col=ORG)
    if i == 1:
        c = ccu(p, k, -.3)
        S = OH(c, lt)
        guy(S, 'historian', p, 0, P=A(st, [(0, REST), (.1, SHRUG)]), expr='sceptic', talk=True)
        img = odone(S, dof=(4.6, .06))
        return holo(img, S, (0, 3.9, .5), pan_big('HISTORIANS SAY', 'EXAGGERATED', 'probably', ORG, WHT, 'MYTH?', ORG, 50), (520, 150), k=st / .25, col=ORG)
    c = cam(k, ((-1.6, 2.7, 6.4), (0, 2.7, .5), 44), ((.6, 2.6, 5.4), (0, 2.8, .5), 42), pb=1.0)
    S = OH(c, lt)
    h = guy(S, 'historian', p, .1, P=A(st, [(0, REST), (.1, pz(armR=(1.9, .1, .9), handR='grab', armL=(.4, .3, .5), head=(.15, 0, 0)))]), expr='excited', talk=True); hold_book(S, h)
    img = odone(S, dof=(4.0, .06))
    ky = Wd('s10', 'eighteen', 6.2, 0) - t2
    def pan(P):
        P.header('ENGLISH COOKBOOK', CYAN, '1817', YEL)
        P.big(P.w / 2, 98, 'FRIED POTATO', 40, WHT)
        P.big(P.w / 2, 140, 'SHAVINGS', 40, YEL)
        if st > ky: P.text(P.w / 2, 178, '36 years before George!', 17, (190, 210, 240), 'mm', 'semi')
    return holo(img, S, (0, 4.0, .5), pan, (480, 200), k=st / .25)

# ================================================================== s11 Saratoga made chips famous; his own restaurant
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'and', 2.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.4, 2.6, 8.6), (0, 3.4, -3), 46), ((.8, 2.4, 7.6), (0, 3.6, -3), 44), pb=1.0)
        S = LX(c, lt)
        for j, (nm, x) in enumerate((('guestw', -1.8), ('rich', 0), ('waiter', 1.8))):
            h = guy(S, nm, (x, 0, .3 + .3 * (j % 2)), 0, P=padd(A(st, [(0, REST), (.1 + .1 * j, pv(HOLD_UP, handR='grab'))]), bounce(lt, 1.6, .3, j)), expr='excited'); hold_plate(S, h)
        img = xdone(S)
        return chips(img, [('SARATOGA', YEL), ('FAMOUS', GRN)], k=st / .25)
    c = cam(k, ((.6, 1.4, 7.0), (0, 3.6, -3), 46), ((-.2, 1.2, 6.2), (0, 3.8, -3), 44), pb=1.0)
    S = LX(c, lt, sign="CRUM'S")
    guy(S, 'george', (0, 0, .5), 0, P=padd(A(st, [(0, REST), (.15, HANDS_HIPS)]), pz()), expr='smug')
    img = xdone(S)
    return holo(img, S, (0, 4.2, .5), pan_big('HIS OWN RESTAURANT', "CRUM'S", 'Saratoga County', GRN, WHT, 'OPEN', GRN, 76), (500, 160), k=st / .25, col=GRN)

# ================================================================== s12 big problem: loose chips in barrels, stale
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'shops', 1.6) - .2; t2 = Wd('s12', 'by', 4.0) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (0, 0, .6); c = ccu(p, k, .3)
        S = ST(c, lt)
        guy(S, 'grocer', p, 0, P=A(st, [(0, REST), (.3, FACEPALM)]), expr='sad')
        img = sdone(S, dof=(4.6, .06))
        return chips(img, [('BIG PROBLEM', RED)], k=st / .25)
    if i == 1:
        c = cam(k, ((-.4, 3.0, 4.6), (-2.0, 1.6, -.9), 44), ((.2, 2.8, 3.8), (-2.0, 1.7, -.9), 42), pb=1.0)
        S = ST(c, lt)
        guy(S, 'grocer', (-1.2, 0, -.4), -1.0, P=STIR(lt), expr='happy')
        img = sdone(S, dof=(3.8, .05))
        return holo(img, S, (-2.2, 3.4, -.9), pan_big('HOW CHIPS WERE SOLD', 'LOOSE', 'scooped from barrels', ORG, WHT, '1900s', YEL, 76), (500, 160), k=st / .25, col=ORG)
    c = cam(k, ((-1.0, 2.6, 3.4), (-2.2, 1.4, -.9), 42), ((-1.6, 2.4, 2.8), (-2.3, 1.3, -.9), 38), pb=1.0)
    S = ST(c, lt, stale=1.0)
    guy(S, 'grocer', (-.6, 0, -.3), -.9, P=A(st, [(0, REST), (.2, pz(armL=(1.2, .3, .3), armR=(1.0, .6, 1.2), handL='flat', handR='open', head=(.1, -.3, 0), lean=(-.08, 0.)))]), expr='sad', mshape='wavy')
    img = sdone(S, dof=(3.2, .05))
    img = grey(img, .35)
    ks = [Wd('s12', w, d) - t2 for w, d in (('stale', 5.2), ('soggy', 5.8))]
    def pan(P):
        P.header('DAY 2', RED, 'YUCK', RED)
        for j, a in enumerate(('STALE', 'SOGGY')):
            if st > ks[j] - .15:
                P.row(58 + j * 40, a, '', WHT); xmark(P, P.w - 50, 72 + j * 40, 11, RED, (st - ks[j] + .15) / .3)
    return holo(img, S, (-1.6, 3.5, -.6), pan, (420, 150), k=st / .25, col=RED)

# ================================================================== s13 Laura Scudder 1926: iron wax paper bags, fill, seal
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'has', 2.4) - .2; t2 = Wd('s13', 'fill', 5.0) - .3
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (0, 0, .5); c = mid(k, p, .2)
        S = SC(c, lt)
        guy(S, 'laura', p, 0, P=A(st, [(0, REST), (.2, pv(TALK, handR='open'))]), expr='determined', talk=True)
        img = cdone(S)
        img = chips(img, [('1926', YEL), ('CALIFORNIA', ORG)], k=st / .25)
        return holo(img, S, (0, 3.8, .5), pan_big('MEET', 'LAURA SCUDDER', 'chip maker', CYAN, WHT, 'CEO', YEL, 52), (520, 150), k=(st - .4) / .25)
    if i == 1:
        c = cam(k, ((2.2, 3.4, 3.4), (-.2, 1.8, -1.6), 46), ((1.6, 3.2, 2.8), (-.2, 1.7, -1.6), 42), pb=1.0)
        S = SC(c, lt)
        h = guy(S, 'wk1', (-.2, 0, -1.25), 0, P=IRONP(lt), expr='determined'); hold_iron(S, h)
        img = cdone(S, dof=(3.2, .05))
        return chips(img, [('IRON', ORG), ('WAX PAPER', YEL), ('INTO BAGS', CYAN)], k=st / .25)
    p = (.5, 0, .5); c = two(k, 6.8, .2)
    S = SC(c, lt)
    h = guy(S, 'wk2', (-.9, 0, .5), .3, P=A(st, [(0, REST), (.15, pv(HOLD_UP, handR='grab'))]), expr='happy'); hold_bag(S, h, wax=True)
    h2 = guy(S, 'laura', (.9, 0, .5), -.3, P=A(st, [(0, REST), (.3, THUMBS)]), expr='smug')
    img = cdone(S)
    ks = [0.0, Wd('s13', 'seal', 6.6) - t2]
    def pan(P):
        P.header('THE METHOD', CYAN, '1926', YEL)
        P.row(58, '1  IRON INTO A BAG', 'OK', WHT, GRN)
        P.row(98, '2  FILL WITH CHIPS', 'OK', WHT, GRN)
        if st > ks[1] - .1: P.row(138, '3  SEAL IT SHUT', 'OK', YEL, GRN)
    return holo(img, S, (0, 3.9, .5), pan, (480, 180), k=st / .25)

# ================================================================== s14 fresh crunchy chips you could take anywhere
@shot('s14')
def s14(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = st / sd
    c = cam(k, ((0, 1.4, 6.4), (0, 3.0, .4), 48), ((0, 1.3, 5.4), (0, 3.2, .4), 46), pb=1.0)
    S = SC(c, lt)
    for j, nm in enumerate(('wk1', 'laura', 'wk2')):
        h = guy(S, nm, (-1.2 + 1.2 * j, 0, .5 - .1 * abs(j - 1)), (.3, 0, -.3)[j], P=padd(A(st, [(0, REST), (.1 + .1 * j, pv(CHEER, handR='grab'))]), bounce(lt, 1.8, .35, j)), expr=('laugh', 'excited', 'happy')[j])
        hold_bag(S, h, wax=True)
    img = cdone(S)
    def pan(P):
        P.header('SEALED BAG', GRN, 'NEW', GRN)
        P.row(58, 'FRESH', 'YES', WHT, GRN); P.row(98, 'CRUNCHY', 'YES', WHT, GRN)
        if st > sd * .55: P.row(138, 'TAKE IT ANYWHERE', 'YES', YEL, GRN)
    return holo(img, S, (0, 4.2, .4), pan, (460, 180), k=st / .2, col=GRN)

# ================================================================== s15 Herman Lay, trunk of his car; today best-selling
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'herman', 2.6) - .3; t2 = Wd('s15', 'trunk', 4.4) - .5; t3 = Wd('s15', 'today', 5.6) - .2
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        a, b = (-2.6, 0, 1.2), (-1.0, 0, .9)
        p, mv = walk_in(st, 0, sd * .8, a, b)
        c = wide(k, 'main', 'road30'); S = RD(c, lt, trunk=0.0)
        h = guy(S, 'herman', p, PI / 2 if mv else .2, P=padd(walkp(lt) if mv else REST, pz(armR=(.1, .2, .3))), expr='happy')
        img = rdone(S)
        return chips(img, [('1930s', YEL), ('SALESMAN', CYAN)], k=st / .25)
    if i == 1:
        p = (-1.0, 0, .9); c = ccu(p, k, .3)
        S = RD(c, lt, trunk=0.0)
        guy(S, 'herman', p, .1, P=A(st, [(0, REST), (.15, WAVE)]), expr='happy', talk=True)
        img = rdone(S, dof=(4.6, .06))
        return holo(img, S, (-1.0, 3.9, .9), pan_big('MEET', 'HERMAN LAY', 'Nashville, USA', CYAN, WHT, 'SALES', YEL, 60), (500, 150), k=st / .25)
    if i == 2:
        c = cam(k, ((-4.6, 3.3, 2.8), (-2.0, 2.0, -2.6), 44), ((-4.0, 3.1, 2.2), (-2.0, 1.9, -2.6), 40), pb=1.0)
        S = RD(c, lt, trunk=cl(st / .5))
        h = guy(S, 'herman', (-2.3, 0, -3.1), -.4, P=A(st, [(0, REST), (.3, pv(HOLD_UP, handR='grab'))]), expr='excited'); hold_bag(S, h)
        img = rdone(S, dof=(3.6, .05))
        return holo(img, S, (-1.2, 3.4, -1.9), pan_big('HIS SHOP', 'THE TRUNK', 'of his car', ORG, WHT, 'OPEN', GRN, 66), (480, 150), k=(st - .3) / .25, col=ORG)
    c = cam(k, ((-1.0, 2.8, 7.6), (0, 2.6, -1), 44), ((.8, 2.6, 6.6), (0, 2.7, -1), 42), pb=1.0)
    S = ST(c, lt, modern=True)
    h = guy(S, 'teen1', (-.9, 0, .5), .3, P=padd(A(st, [(0, REST), (.2, pv(HOLD_UP, handR='grab'))]), bounce(lt, 1.6, .3)), expr='excited'); hold_bag(S, h)
    h2 = guy(S, 'teen2', (.9, 0, .5), -.3, P=A(st, [(0, REST), (.35, pv(CHEER, handL='grab'))]), expr='laugh'); hold_bag(S, h2, 'l', col='#d83a2a')
    img = sdone(S)
    return holo(img, S, (0, 4.0, .5), pan_big("TODAY: LAY'S", 'No.1', 'best-selling chip brand', YEL, YEL, 'WORLD', CYAN, 90), (480, 170), k=st / .25, col=YEL)

# ================================================================== s16 from a chef's revenge to the world's favorite snack
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'to', 1.6) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        p = (0, 0, .5); c = ccu(p, k, -.3)
        S = KI(c, lt)
        h = guy(S, 'george', p, 0, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='grab'))]), expr='smug', browtilt=-.5); hold_salt(S, h)
        img = kdone(S, dof=(4.6, .06))
        return chips(img, [("A CHEF'S REVENGE", RED)], k=st / .25)
    c = cam(k, ((0, 1.6, 8.6), (0, 3.0, 0), 50), ((0, 2.0, 7.2), (0, 3.2, 0), 48), pb=1.0)
    S = LX(c, lt)
    for j, nm in enumerate(('teen1', 'george', 'laura', 'herman', 'teen2')):
        h = guy(S, nm, (-2.4 + 1.2 * j, 0, .5 - .3 * (j % 2)), (-.2 + .1 * j), P=padd(CHEER, bounce(lt, 1.7, .35, j)), expr=('laugh', 'excited', 'happy', 'excited', 'laugh')[j])
        if j in (0, 4): hold_bag(S, h)
    img = xdone(S)
    return holo(img, S, (0, 4.2, .3), pan_big("WORLD'S FAVORITE", 'SNACK', None, YEL, YEL, 'No.1', GRN, 86), (480, 140), k=st / .2, col=YEL)

# ================================================================== s17 ending + CTA
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'just', 2.6) - .3; t2 = Wd('s17', 'what', 4.4) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.0, -.3); S = DI(c, lt)
        guy(S, 'rich', RIC, -.3, P=A(st, [(0, REST), (.15, pv(POINT, handR='point')), (1.2, FACEPALM)]), expr='angry', talk=True)
        guy(S, 'george', GEO, .3, P=A(st, [(0, REST), (.3, ARMS_CROSSED)]), expr='sceptic')
        img = ddone(S)
        return chips(img, [('COMPLAINTS?', RED)], k=st / .25)
    if i == 1:
        p = (0, 0, .5); c = ccu(p, k, .3)
        S = KI(c, lt)
        h = guy(S, 'george', p, 0, P=A(st, [(0, REST), (.1, SERVE)]), expr='smug', browLR=(.5, -.3)); hold_plate(S, h)
        img = kdone(S, dof=(4.6, .06))
        return holo(img, S, (0, 3.9, .5), pan_big('PRO TIP', 'CRUNCHIER', 'just make it...', YEL, YEL, 'TIP', GRN, 62), (460, 150), k=st / .2, col=YEL)
    c = cam(k, ((-1.2, 3.1, 9.2), (0, 2.6, .4), 42), ((-.6, 2.9, 8.2), (0, 2.7, .4), 40), pb=1.0)
    S = KI(c, lt)
    guy(S, 'george', (-1.0, 0, .6), .3, P=padd(wave(lt), bounce(lt, 1.5, .3)), expr='laugh', talk=st < 2.0)
    h = guy(S, 'rich', (1.0, 0, .6), -.3, P=A(st, [(0, REST), (.2, pv(HOLD_UP, handR='grab'))]), expr='love'); hold_plate(S, h)
    img = kdone(S)
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 70, 'FOLLOW FOR MORE  +  COMMENT!', 18, YEL, 'mm', 'xb')
        P.text(P.w / 2, 98, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 120, P.w - 30, 158), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 139, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'mm' if False else 'lm', 'semi')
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

