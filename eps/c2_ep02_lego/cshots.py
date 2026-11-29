"""Origin Story ep2 — How was LEGO created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e02')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import motionlib as ML
import lego_sets as LS
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e02/voice.wav'
TIM = json.load(open('/home/claude/c2e02/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = [0.08, 0.32, 0.68, 1.2]
TITLE_W = ['HOW', 'WAS', 'LEGO', 'CREATED?']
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

# ================================================================== s00 title: word-by-word slams
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.4, 2.9, 5.2), (0, 2.7, 0), 40), ((-.3, 2.75, 4.2), (0, 2.7, 0), 36), pb=1.5)
    S = LS.scene3(c, SX.WARM_INT, lt=lt)
    LS.workshop(S, lt, toys=1)
    LS.brick_stack(S, (-1.3, 0, 1.2), 5, 3, .3); LS.brick_stack(S, (1.4, 0, 1.0), 4, 8, .3)
    guy(S, 'ole', (0, 0, .4), 0.0, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3), head=(-.1, 0, 0))), (TITLE_T[3], SHOCK)]), eyes='wide' if lt > TITLE_T[3] else 'normal', mouth=.6 if lt > TITLE_T[3] else 0)
    img = done(S, LS.workshop_floor())
    img = (img.astype(np.float32) * .42).astype(np.uint8)   # dark backdrop
    # each word slams in on its onset, previous words stay
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 96, 455), ('WAS', WHT, 96, 560), ('LEGO', (255, 206, 40), 132, 685), ('CREATED?', WHT, 92, 815)]
    lastk = 0; shake = 0.0; fl = 0.0; chroma = 0.0
    for i, (txt, col, sz, y) in enumerate(spec):
        t0 = TITLE_T[i]
        if lt < t0 - .02: continue
        k = (lt - t0 + .02) / .16
        s = 2.6 - 1.6 * back(min(k, 1), 2.4) if k < 1 else 1.0 + .015 * math.sin(lt * 7 + i)
        dt = lt - t0 - .1
        if 0 < dt < .5:
            shake = max(shake, 16 * math.exp(-dt * 10) * (1.4 if i == 2 else 1)); chroma = max(chroma, 10 * math.exp(-dt * 12))
        if -0.02 < lt - t0 < .12: fl = max(fl, .55 * (1 - (lt - t0 + .02) / .14))
        fz = int(sz * s); f = fnt(fz, 'black')
        x = 360
        st = max(7, fz // 12)
        d.text((x + 6, y + 10), txt, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=st, stroke_fill=(0, 0, 0, 160))
        d.text((x, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st, stroke_fill=(8, 12, 32, 255))
    gl = lay.filter(ImageFilter.GaussianBlur(16))
    ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(CYAN, np.float32); ga[..., 3] *= .55
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8)))
    pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if chroma > .5:   # chromatic split on impact
        c_ = int(chroma)
        img = np.dstack([np.roll(img[..., 0], c_, 1), img[..., 1], np.roll(img[..., 2], -c_, 1)])
    img = shakexy(img, shake, lt)
    img = flash(img, fl)
    if lt < .05: img = (img.astype(np.float32) * (lt / .05)).astype(np.uint8)
    if lt > TITLE_T[3] + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 2', YEL)], y=.73, k=(lt - TITLE_T[3] - .25) / .3)
    return img

# ================================================================== LEGO story: helpers
FOUND.update(ole=(0, 0, .6), godtfred=(1.4, 0, 1.0), karl=(-1.4, 0, 1.0), kristine=(1.6, 0, .4), godtfred_adult=(1.2, 0, .8), shop=(0, 0, -2.4), worker=(-2.2, 0, .4))
PH.update(ole=.4, godtfred=1.7, karl=2.6, kristine=3.3, godtfred_adult=.9, shop=2.0, worker=1.3)
WS_ENV = SX.WARM_INT
def WS(c, lt, env=None, shake=0.0, fire_k=0.0, burnt=0.0, **kw):
    S = LS.scene3(c, env or SX.WARM_INT, shake=shake, lt=lt, fire=max(fire_k, .3))
    LS.workshop(S, lt, fire_k=fire_k, burnt=burnt, **kw)
    return S
def wfloor(fire_k=0.0, burnt=0.0): return LS.workshop_floor(fire_k, burnt)
def grey(img, k=.75):
    g = img.astype(np.float32).mean(2, keepdims=True)
    return np.clip(img * (1 - k) + g * k * np.array([1.0, 1.0, 1.04]), 0, 255).astype(np.uint8)
def hammering(t, sp=9.0):
    s = max(0, math.sin(t * sp))
    return pz(armR=(1.1 + .7 * s, .1, .6 + .5 * s), armL=(1.0, .15, .9), head=(.2, 0, 0), torso=(.08, 0))
def sawing(t):
    s = math.sin(t * 8)
    return pz(armR=(1.15 + .15 * s, .05, .5 + .45 * s), armL=(1.0, .2, 1.1), head=(.25, 0, 0), torso=(.12, 0))
def run_p(t): return walkp(t * 1.9, 1.0, .85)
def in_hand(h, side='r'):
    return tuple(h['hand_' + side] + h['R_' + side] @ V(0, -.08, .04)), h['R_' + side]
def flames_icon(P, x, y, s, col):
    P.poly([(x - s * .5, y + s * .5), (x + s * .5, y + s * .5), (x + s * .35, y - s * .1), (x + s * .1, y + s * .05), (x, y - s * .6), (x - s * .2, y - s * .05), (x - s * .4, y - s * .2)], fill=col + (255,))
def pan_fire(n, sub_=None):
    def f(P):
        P.header('DISASTER', RED, 'FIRE %d/3' % n, RED)
        P.big(P.w / 2 - 60, 108, 'FIRE #%d' % n, 62, RED)
        for j in range(3):
            flames_icon(P, P.w - 150 + j * 46, 108, 38, RED if j < n else (70, 80, 100))
        if sub_: P.text(P.w / 2, 158, sub_, 16, (230, 210, 210), 'mm', 'semi')
    return f
def fire_post(img, st, n=1):
    img = flash(img, .5 * cl(1 - st / .15), (255, 160, 60))
    return shakexy(img, 12 * math.exp(-st * 4), CUR[0])
def brick_icon(P, x, y, w, h, col, studs=4, tubes=False):
    sw = w / studs
    P.rr((x, y, x + w, y + h), 4, fill=col + (255,))
    for j in range(studs): P.rr((x + j * sw + sw * .2, y - h * .22, x + j * sw + sw * .8, y + 2), 3, fill=col + (255,))
    if tubes:
        P.rect((x + 4, y + h * .35, x + w - 4, y + h - 2), (20, 26, 44, 255))
        for j in range(studs - 1): P.ell((x + (j + 1) * sw - sw * .28, y + h * .4, x + (j + 1) * sw + sw * .28, y + h - 2), fill=col + (255,))
TIMELINE = []

# ================================================================== s01 hook: three fires
@shot('s01')
def s01(u, lt, Tn):
    tt = Wd('s01', 'three', 2.73) - .2; ty = Wd('s01', 'yes', 3.84) - .1
    i, st, sd = sub(lt, [0, tt, ty]); k = st / sd
    if i == 0:   # push in to Ole at the bench, a brick tower grows on the bench
        p = (-1.2, 0, -1.2)
        c = cam(k, ((1.8, 3.6, 7.0), (-1.0, 2.2, -1.6), 44), ((.6, 3.1, 4.6), (-1.1, 2.3, -1.6), 40), pb=1.0)
        S = WS(c, lt, toys=1)
        h = guy(S, 'ole', p, .5, P=gest(lt, [(0, REST), (.4, pz(armR=(1.3, .2, 1.0), armL=(1.0, .2, .9)))]), smile=.6)
        n = int(cl(st / 1.6) * 6) + 1
        for j in range(n): LS.brick(S, (-.5, 1.32 + j * .3 * 1.2 * .8, -2.4), LS.BRICK_COLS[j % 6], 4, 2, .2, .2)
        img = done(S, wfloor())
        return holo(img, S, (-.6, 3.0, -2.2), pan_big("WORLD'S MOST FAMOUS TOY", 'LEGO', 'the plastic brick', YEL, YEL, 'No.1', YEL, 84), (540, 200), k=(lt - .3) / .35, col=YEL)
    if i == 1:   # flash: village burning at night, '3 FIRES'
        c = cam(k, ((0, 3.2, 9.5), (0, 3.4, -4.5), 48), ((.6, 2.8, 8.2), (0, 3.6, -4.5), 46), pb=1.0)
        S = LS.scene3(c, LS.FIRE_NIGHT, shake=.04, lt=lt); LS.village(S, lt, True, 1.0)
        img = done(S, LS.village_ground(True, 1.0), dof=(9, .08))
        def pan(P):
            P.header('ORIGIN', RED, 'TRUE STORY', RED)
            P.big(P.w / 2 - 50, 104, '3 FIRES', 66, RED)
            for j in range(3): flames_icon(P, P.w - 130 + j * 40, 104, 32, ORG if st > j * .18 else (70, 80, 100))
        return fire_post(holo(img, S, None, pan, (520, 170), k=st / .25, col=RED, top=250), st)
    p = (0, 0, .8)   # "Yes. Three." Ole close-up, 3 fingers
    c = cam(k, orbit(HEAD(p, 2.6), 2.3, .3, .1, .1, 0, 36, .3), orbit(HEAD(p, 2.6), 1.9, .1, 0, .05, 1, 34, .32), pb=2.0)
    S = WS(c, lt, toys=1)
    guy(S, 'ole', p, .1, P=gest(st, [(0, REST), (.05, pz(armR=(2.2, .3, .5), armL=(.3, .2, .5), head=(-.05, .1, 0)))]), brow=.6, eyes='wide')
    img = done(S, wfloor())
    img = holo(img, S, (p[0], 3.1, p[2]), pan_big('FIRES', '3', 'yes, three', RED, RED, 'x3', ORG, 96), (360, 190), k=st / .2, col=RED)
    return chips(img, [('3 FIRES', RED), ('1 BRICK', YEL)])

# ================================================================== s02 Denmark 1916, carpenter
@shot('s02')
def s02(u, lt, Tn):
    to = Wd('s02', 'ole', 2.04) - .15; tl = Wd('s02', 'ladders', 4.43) - .25
    i, st, sd = sub(lt, [0, to, tl]); k = st / sd
    if i == 0:   # Billund village, crane down
        c = cam(k, ((-1.5, 6.5, 11), (0, 3.6, -5), 46), ((.5, 3.2, 9.0), (0, 2.6, -4), 44), pb=1.0)
        S = LS.scene3(c, LS.DAYV, lt=lt); LS.village(S, lt, sign='OLE KIRK')
        p, mv = walk_in(lt, .2, 1.6, (-2.2, 0, 1.0), (-.8, 0, 0))
        guy(S, 'ole', p, PI / 2 - .3 if mv else .2, P=walkp(lt) if mv else REST)
        img = done(S, LS.village_ground(), dof=(10, .06))
        img = holo(img, S, None, pan_big('BILLUND, DENMARK', '1916', 'a small village', CYAN, WHT, 'YEAR', YEL, 96), (500, 220), k=st / .3, top=250)
        return img
    if i == 1:   # Ole profile close-up in the workshop
        p = (0, 0, .6)
        c = cam(k, orbit(HEAD(p, 2.6), 2.5, -.45, -.25, .1, 0, 38, .45), orbit(HEAD(p, 2.6), 2.0, -.25, -.1, .05, 1, 36, .5), pb=2.3)
        S = WS(c, lt)
        h = guy(S, 'ole', p, -.15, P=gest(st, [(0, REST), (.1, pz(armR=(1.0, .2, 1.3), armL=(.3, .2, .4)))]), smile=.7, talk=False)
        hp, R_ = in_hand(h); LS.hammer(S, hp, R_ @ Rx(PI / 2))
        img = done(S, wfloor())
        def pan(P):
            P.header('PROFILE', ORG, 'CARPENTER', ORG)
            P.rr((20, 52, 92, 124), 10, fill=ORG + (60,), ol=ORG + (255,), wd=1.6); P.text(56, 88, 'O', 34, WHT, 'mm', 'black')
            P.text(108, 72, 'OLE KIRK CHRISTIANSEN', 21, WHT, 'lm', 'xb')
            P.text(108, 102, 'Carpenter  •  Billund, Denmark', 14, (190, 210, 240), 'lm', 'semi')
            P.wave(108, 124, P.w - 30, 6, ORG, 2, 0.0, dots=True)
        img = holo(img, S, (p[0], 3.4, p[2]), pan, (560, 150), k=st / .3, col=ORG)
        return chips(img, [('DENMARK', CYAN), ('1916', YEL)])
    # hammering a ladder at the sawhorse; list of products
    p = (-4.6, 0, -1.7)
    c = cam(k, ((-2.6, 3.4, 5.0), (-4.5, 2.0, -.8), 42), ((-3.4, 3.1, 4.4), (-4.5, 2.1, -.8), 40), pb=1.0)
    S = WS(c, lt)
    h = guy(S, 'ole', p, .2, P=hammering(lt))
    hp, R_ = in_hand(h); LS.hammer(S, hp, R_ @ Rx(PI / 2))
    img = done(S, wfloor())
    tst = Wd('s02', 'stools', 4.88) - tl; tir = Wd('s02', 'ironing', 5.49) - tl
    def pan(P):
        P.header('HE MAKES', ORG, 'WOOD', ORG)
        for j, (a, t_) in enumerate((('Ladders', 0), ('Stools', tst), ('Ironing boards', tir))):
            if st > t_ - .1: P.row(54 + j * 38, a, 'HANDMADE', ORG, ORG)
    return holo(img, S, (-4.6, 3.2, .4), pan, (500, 176), k=st / .3, col=ORG)

# ================================================================== s03 1924: the boys + fire #1
@shot('s03')
def s03(u, lt, Tn):
    tn = Wd('s03', 'while', 3.31) - .1; tb = Wd('s03', 'burn', 4.89) - .15; ta = Wd('s03', 'and', 5.89, 1) - .1
    if ta < tb + .6: ta = tb + .9
    i, st, sd = sub(lt, [0, tn, tb, ta]); k = st / sd
    kg, kk = (.6, 0, 1.2), (-.8, 0, 1.4)
    if i == 0:   # the boys throw wood shavings
        c = cam(k, ((.6, 2.2, 5.4), (-.1, 1.6, 1.0), 42), ((-.2, 2.0, 4.6), (-.1, 1.6, 1.1), 40), pb=1.6)
        S = WS(c, lt, toys=0, era='1932')
        th = abs(math.sin(lt * 4))
        guy(S, 'godtfred', kg, -.6, P=pz(armL=(1.0 + 1.4 * th, .3, .3), armR=(.6, .2, .4)), smile=1, mouth=.4)
        guy(S, 'karl', kk, .6, P=pz(armR=(1.0 + 1.4 * (1 - th), .3, .3), armL=(.5, .2, .4)), smile=1, mouth=.5)
        rng = random.Random(3)
        for j in range(16):
            ph = rng.random(); uu = (lt * .9 + ph) % 1
            S.rs.cvx(V(lerp(-.8, .6, rng.random()), .6 + 1.5 * math.sin(uu * PI), 1.3 + rng.uniform(-.3, .3)), CL.cvx.hull([(math.cos(b) * .07, .015 * math.sin(b * 2), math.sin(b) * .04) for b in np.linspace(0, 5, 6)] + [(0, 0, 0)]), M('#f0d098', .2), Ry(j + lt * 3) @ Rx(lt * 2 + j))
        img = done(S, wfloor())
        img = holo(img, S, (0, 2.35, 1.2), pan_big('THE BOYS', 'WOOD SHAVINGS', 'favourite toy', ORG, WHT, 'PLAY', ORG, 44), (480, 150), k=(lt - .9) / .3, col=ORG)
        return chips(img, [('1924', YEL), ('2 BOYS', CYAN)], k=lt / .3)
    if i == 1:   # parents nap (wide, cosy), a spark near the shavings
        c = cam(k, ((.6, 4.2, 6.8), (1.4, 1.2, -.4), 46), ((.2, 4.6, 6.2), (1.2, 1.2, -.5), 46), pb=1.0)
        S = WS(c, lt, era='1932')
        LS.stool(S, (2.6, 0, .2)); LS.stool(S, (3.4, 0, -.2))
        guy(S, 'ole', (2.4, 0, -1.4), -.4, P=sitp(SLUMP), blink=1.0)
        guy(S, 'kristine', (3.4, 0, -1.0), -.6, P=sitp(SLUMP), blink=1.0)
        guy(S, 'godtfred', kg, -.4, P=pz(armL=(1.2, .2, .6)), smile=.8)
        guy(S, 'karl', kk, .3, P=pz(armR=(1.2, .2, .6)), smile=.8)
        LS.fire(S, (-.1, 0, .9), lt, .25 * cl(st / sd), .4, 9, 3)
        img = done(S, wfloor())
        return bubble(img, S, (2.9, 3.2, -1.2), 'Zzz...', k=st / .25, sz=30, col=CYAN)
    if i == 2:   # FIRE #1 in the workshop
        c = cam(k, ((0, 2.6, 6.5), (0, 2.3, -1), 44), ((0, 2.3, 5.2), (0, 2.5, -1), 42), pb=1.0)
        fk = .4 + .8 * cl(st / .8)
        S = WS(c, lt, env=LS.FIRE_NIGHT, fire_k=fk, era='1932', smoke_k=fk * .6)
        guy(S, 'godtfred', (.6, 0, 1.6), .2, P=gest(st, [(0, REST), (.05, SHOCK)], 3.4, .3), eyes='wide', mouth=.8)
        guy(S, 'karl', (-.8, 0, 1.7), -.2, P=gest(st, [(0, REST), (.1, SHOCK)], 3.4, .3), eyes='wide', mouth=.8)
        LS.fire(S, (0, 0, .3), lt, fk, 1.6, 12, 5)
        img = done(S, wfloor(fk))
        return fire_post(holo(img, S, None, pan_fire(1, 'house + workshop burn down'), (520, 180), k=st / .2, col=RED, top=240), st, 1)
    # village: house AND workshop burn, boys run out
    c = cam(k, ((-2.0, 2.6, 8.5), (0, 3.0, -4.5), 46), ((-1.0, 2.4, 7.4), (0, 3.4, -4.5), 44), pb=1.0)
    S = LS.scene3(c, LS.FIRE_NIGHT, shake=.03, lt=lt); LS.village(S, lt, True, .7 + .5 * cl(st / sd))
    for nm, p0, dx in (('godtfred', (-.4, 0, -2.6), 1.0), ('karl', (.4, 0, -2.4), -.3)):
        p = (p0[0] + dx * st, 0, p0[2] + st * 2.4)
        guy(S, nm, p, .2 * dx, P=run_p(lt + dx), eyes='wide', mouth=.7)
    guy(S, 'ole', (2.4, 0, 1.0), -.6, P=gest(st, [(0, REST), (.1, SHOCK)]), eyes='wide', mouth=.8)
    img = done(S, LS.village_ground(True, 1.0), dof=(8, .08))
    tw = Wd('s03', 'workshop', 6.3) - ta
    it = [('HOUSE', RED)] + ([('+ WORKSHOP', RED)] if st > tw - .2 else [])
    img = chips(img, it, k=st / .2)
    return shakexy(img, 6, lt)

# ================================================================== s04 rebuild, then the Depression
@shot('s04')
def s04(u, lt, Tn):
    tg = Wd('s04', 'great', 1.73) - .2; tn = Wd('s04', 'nobody', 3.21) - .15
    i, st, sd = sub(lt, [0, tg, tn]); k = st / sd
    if i == 0:   # Ole rebuilds: sawing, new planks
        p = (-2.0, 0, -1.3)
        c = cam(k, ((.8, 2.6, 3.0), (-2.0, 2.0, -1.6), 42), ((.3, 3.0, 2.4), (-2.0, 2.1, -1.8), 40), pb=1.2)
        S = WS(c, lt)
        h = guy(S, 'ole', p, PI * .85, P=sawing(lt))
        hp, R_ = in_hand(h); LS.saw(S, hp, R_ @ Rz(-PI / 2))
        img = done(S, wfloor())
        return chips(img, [('REBUILT', GRN), ('1925', YEL)], k=st / .3)
    if i == 1:   # grey village: the Great Depression
        c = cam(k, ((1.0, 2.6, 8.4), (0, 2.6, -4), 44), ((-.4, 2.8, 7.4), (0, 2.6, -4), 42), pb=1.0)
        S = LS.scene3(c, LS.GREY, lt=lt); LS.village(S, lt, sign='OLE KIRK')
        guy(S, 'worker', (-1.2, 0, -1.2), .3, P=SLUMP, brow=-.6, smile=-1)
        guy(S, 'kristine', (1.1, 0, -1.4), -.3, P=SLUMP, brow=-.5, smile=-1)
        img = grey(done(S, LS.village_ground(), dof=(8, .06)), .8)
        return holo(img, S, None, pan_big('WORLD CRISIS', 'GREAT DEPRESSION', 'from 1929', RED, WHT, 'CRASH', RED, 40), (540, 150), k=st / .25, col=RED, top=250)
    p = (0, 0, .5)   # Ole alone, no customers
    c = cam(k, ((0, 5.6, 6.0), (0, 1.4, 0), 44), ((.5, 6.2, 6.8), (0, 1.3, 0), 46), pb=1.0)
    S = WS(c, lt)
    LS.ladder(S, (1.6, 0, -.2), 0, 3.0); LS.stool(S, (-1.4, 0, .6)); LS.ironing_board(S, (2.6, 0, .2), -.4)
    guy(S, 'ole', p, 0, P=gest(st, [(0, REST), (.1, SLUMP)]), brow=-.6, smile=-1)
    img = grey(done(S, wfloor()), .7)
    img = holo(img, S, (p[0], 3.1, p[2]), pan_big('FURNITURE SALES', '0', 'nobody buys', RED, RED, 'ZERO', RED, 90), (420, 190), k=st / .25, col=RED)
    return chips(img, [('DEPRESSION', RED), ('NO BUYERS', RED)])

# ================================================================== s05 cheap wooden toys
@shot('s05')
def s05(u, lt, Tn):
    ty, td, tc = Wd('s05', 'yo-yos', 2.05) - .15, Wd('s05', 'ducks', 2.63) - .1, Wd('s05', 'little', 3.25) - .1
    i, st, sd = sub(lt, [0, ty, td, tc]); k = st / sd
    it = [(n, col) for n, col, t_ in (('YO-YOS', RED, ty), ('DUCKS', YEL, td), ('CARS', CYAN, tc)) if lt > t_ + .1]
    if i == 0:   # Ole carves a duck, idea!
        p = (0, 0, .6)
        c = cam(k, orbit(HEAD(p, 2.4), 2.8, .4, .15, .2, 0, 38, .1), orbit(HEAD(p, 2.4), 2.3, .15, .0, .15, 1, 36, .15), pb=1.6)
        S = WS(c, lt, toys=1)
        h = guy(S, 'ole', p, 0, P=gest(st, [(0, REST), (.1, pz(armR=(1.3, .1, 1.0), armL=(1.2, .1, 1.1), head=(.15, 0, 0)))]), smile=1)
        LS.duck(S, (h['hand_r'][0] - .12, h['hand_r'][1] - .05, h['hand_r'][2] + .05), .4, 1.0)
        img = done(S, wfloor())
        return holo(img, S, (p[0], 3.1, p[2]), pan_big('NEW PLAN', 'CHEAP WOODEN TOYS', None, GRN, WHT, 'IDEA', GRN, 38), (520, 120), k=st / .25, col=GRN)
    if i == 1:   # yo-yo spinning on its string (insert)
        c = cam(k, ((.5, 2.4, 1.2), (0, 2.0, -2.2), 40), ((-.2, 2.2, .7), (0, 2.0, -2.2), 38), pb=1.0)
        S = WS(c, lt, toys=1)
        LS.yoyo(S, (0, 2.6 - .7 * abs(math.sin(lt * 3)), -2.2), '#c8402a', 1.1, lt * 8, .7 * abs(math.sin(lt * 3)))
        img = done(S, wfloor())
        return chips(img, it or [('YO-YOS', RED)], k=st / .2)
    if i == 2:   # ducks waddle across the bench
        c = cam(k, ((-1.2, 1.9, -.7), (-1.6, 1.4, -2.5), 42), ((-1.9, 1.8, -1.0), (-1.7, 1.4, -2.5), 40), pb=1.0)
        S = WS(c, lt, toys=0)
        for j in range(3): LS.duck(S, (-2.4 + j * .5 + st * .4, 1.32, -2.4 + .05 * math.sin(lt * 9 + j)), PI / 2 + .2 * math.sin(lt * 9 + j), 1.2, ('#f2c418', '#e8a020', '#f4d040')[j])
        img = done(S, wfloor(), dof=(1.6, .06))
        return chips(img, it, k=1)
    # little cars roll; Ole pushes one, wide low
    p = (.4, 0, .4)
    c = cam(k, ((2.8, 1.2, 4.0), (0, 1.3, 0), 44), ((2.0, 1.1, 3.4), (0, 1.4, 0), 42), pb=1.0)
    S = WS(c, lt, toys=1)
    for j in range(3): LS.toycar(S, (-1.6 + j * .9 + st * 1.4, 0, 1.4 + j * .4), PI / 2, 2.2, ('#2a6ac8', '#c8402a', '#3a8a3a')[j])
    guy(S, 'ole', p, .5, P=gest(st, [(0, REST), (.1, pz(armR=(.9, .1, .2), armL=(.6, .2, .4)))]), smile=1)
    img = done(S, wfloor())
    return chips(img, it, k=1)

# ================================================================== s06 LEGO = leg godt
@shot('s06')
def s06(u, lt, Tn):
    tl = Wd('s06', 'leg', 2.65) - .25
    i, st, sd = sub(lt, [0, tl]); k = st / sd
    tlego = Wd('s06', 'lego', 1.2) - .1
    if i == 0:   # a LEGO sign goes up on the house
        c = cam(k, ((0, 2.6, 6.8), (0, 3.4, -4), 42), ((0, 2.9, 5.8), (0, 3.4, -4), 40), pb=1.0)
        S = LS.scene3(c, LS.DAYV, lt=lt); LS.village(S, lt, sign='LEGO' if lt > tlego else 'OLE KIRK')
        guy(S, 'ole', (-1.0, 0, -1.6), .3, P=gest(lt, [(0, REST), (tlego, pz(armR=(2.4, .3, .3), head=(-.15, .1, 0)))]), smile=1, talk=False)
        img = done(S, LS.village_ground(), dof=(8, .06))
        img = flash(img, .4 * cl(1 - (lt - tlego) / .15) if lt > tlego else 0)
        return holo(img, S, (0, 4.4, -3.6), pan_big('COMPANY NAME', 'LEGO', None, YEL, YEL, '1934', YEL, 84), (420, 150), k=(lt - tlego) / .25, col=YEL)
    # leg godt = play well: kids play with the toys
    c = cam(k, orbit((0, 1.2, 1.2), 5.6, -.35, .25, 1.2, 0, 42, .5), orbit((0, 1.2, 1.2), 5.2, .25, .45, 1.1, 1, 40, .6), pb=1.0)
    S = WS(c, lt, toys=1)
    guy(S, 'godtfred', (.7, 0, 1.0), -.5, P=padd(CHEER, dict(bob=.1 * abs(math.sin(lt * 7)))), smile=1)
    guy(S, 'karl', (-.7, 0, 1.2), .5, P=wave(lt), smile=1)
    LS.toycar(S, (-.2 + .5 * math.sin(lt * 2), 0, 1.9), PI / 2 * math.cos(lt * 2), 2.0, '#c8402a')
    LS.duck(S, (.3, 0, 2.2), lt, 1.6)
    img = done(S, wfloor())
    tp = Wd('s06', 'play', 3.38) - tl
    def pan(P):
        P.header('DANISH', YEL, 'MEANING', YEL)
        P.text(P.w / 2, 86, 'LEG GODT', 46, YEL, 'mm', 'black')
        if st > tp - .15: P.text(P.w / 2, 140, '=  PLAY WELL', 34, WHT, 'mm', 'black')
    return holo(img, S, (0, 2.5, 1.1), pan, (500, 176), k=st / .25, col=YEL)

# ================================================================== s07 1942: fire #2
@shot('s07')
def s07(u, lt, Tn):
    tf = Wd('s07', 'fire', 1.39) - .1; tb = Wd('s07', 'whole', 3.0) - .15
    i, st, sd = sub(lt, [0, tf, tb]); k = st / sd
    if i == 0:   # quiet night, factory
        c = cam(k, ((2.0, 3.0, 9.0), (0, 3.0, -5), 44), ((1.2, 2.8, 8.0), (0, 3.0, -5), 42), pb=1.0)
        S = LS.scene3(c, NIGHT, lt=lt); LS.village(S, lt, True, sign='LEGO')
        img = done(S, LS.village_ground(True), dof=(9, .06))
        return holo(img, S, None, pan_big('NIGHT', '1942', 'the LEGO factory', CYAN, WHT, 'YEAR', YEL, 96), (460, 200), k=st / .3, top=250)
    if i == 1:   # FIRE #2 inside: toy shelves burn
        c = cam(k, ((1.4, 2.4, 3.6), (1.8, 2.6, -3.6), 46), ((1.0, 2.2, 2.6), (1.8, 2.7, -3.6), 42), pb=1.0)
        fk = .5 + .7 * cl(st / .7)
        S = WS(c, lt, env=LS.FIRE_NIGHT, fire_k=fk, toys=1, era='1942', smoke_k=fk * .5)
        img = done(S, wfloor(fk))
        return fire_post(holo(img, S, None, pan_fire(2, 'the factory burns'), (520, 180), k=st / .2, col=RED, top=240), st, 2)
    # wide: the whole factory burns to the ground, Ole + workers run in
    c = cam(k, ((-1.5, 2.2, 9.0), (0, 3.4, -4.5), 48), ((-.6, 2.6, 7.6), (0, 3.8, -4.5), 46), pb=1.0)
    S = LS.scene3(c, LS.FIRE_NIGHT, shake=.04, lt=lt); LS.village(S, lt, True, 1.1 + .4 * cl(st / sd))
    guy(S, 'ole', (-1.0, 0, 1.2), PI, P=gest(st, [(0, REST), (.1, SHOCK)]), eyes='wide')
    guy(S, 'worker', (1.0, 0, 1.6), PI + .3, P=gest(st, [(0, REST), (.2, SHOCK)]), eyes='wide')
    img = done(S, LS.village_ground(True, 1.2), dof=(8, .08))
    img = chips(img, [('FIRE #2', RED), ('TO THE GROUND', ORG)], k=st / .2)
    return shakexy(img, 7, lt)

# ================================================================== s08 almost quits, rebuilds again
@shot('s08')
def s08(u, lt, Tn):
    tf = Wd('s08', 'family', 1.87) - .2; tr = Wd('s08', 'rebuilds', 4.37) - .25
    i, st, sd = sub(lt, [0, tf, tr]); k = st / sd
    if i == 0:   # ashes, Ole slumped on a stool
        p = (0, 0, .6)
        c = cam(k, orbit(HEAD(p, 2.0), 2.8, .5, .3, -.45, 0, 40, .1), orbit(HEAD(p, 2.0), 2.4, .3, .2, -.5, 1, 38, .15), pb=1.4)
        S = WS(c, lt, burnt=1.0, smoke_k=.35)
        LS.stool(S, (0, 0, .4))
        guy(S, 'ole', p, 0, P=sitp(padd(SLUMP, pz(armL=(.9, .1, 1.6), armR=(.9, .1, 1.6), head=(.35, 0, 0)))), brow=-.8, smile=-1)
        img = grey(done(S, wfloor(0, 1.0)), .45)
        return holo(img, S, (p[0], 2.7, p[2]), pan_big('OLE', 'QUIT?', None, RED, RED, '?', RED, 70), (360, 130), k=st / .25, col=RED)
    if i == 1:   # family + workers gather around him
        c = cam(k, ((0, 2.8, 6.6), (0, 2.0, .6), 42), ((.6, 2.6, 5.8), (0, 2.1, .6), 40), pb=1.0)
        S = WS(c, lt, burnt=1.0)
        LS.stool(S, (0, 0, .4))
        guy(S, 'ole', (0, 0, .6), 0, P=sitp(SLUMP), brow=-.5)
        guy(S, 'kristine', (1.4, 0, 1.0), -.7, P=gest(st, [(0, REST), (.2, pz(armR=(1.0, .1, .3)))]), smile=.5)
        guy(S, 'worker', (-1.5, 0, 1.1), .7, P=gest(st, [(0, REST), (.3, pz(armL=(1.0, .1, .3)))]), smile=.5)
        guy(S, 'godtfred', (.8, 0, 1.8), -.4, P=REST, smile=.6)
        img = grey(done(S, wfloor(0, 1.0)), .25)
        tw = Wd('s08', 'workers', 2.67) - tf
        it = [('FAMILY', PINK)] + ([('WORKERS', CYAN)] if st > tw - .1 else [])
        return chips(img, it, k=st / .2)
    # stands up determined, hammer, rebuilt workshop
    p = (0, 0, .7)
    c = cam(k, ((.3, 1.7, 3.4), (0, 2.6, .6), 42), ((.1, 1.6, 2.8), (0, 2.7, .6), 40), pb=1.6)
    S = WS(c, lt, toys=1)
    h = guy(S, 'ole', p, 0, P=gest(st, [(0, sitp(SLUMP)), (.05, REST), (.5, pz(armR=(2.5, .3, .6), armL=(.6, .3, .9), head=(-.1, 0, 0)))], 3.0, .35), brow=.6, smile=.6)
    hp, R_ = in_hand(h); LS.hammer(S, hp, R_ @ Rx(PI / 2))
    img = done(S, wfloor())
    ta = Wd('s08', 'again', 5.11) - tr
    img = holo(img, S, (p[0], 3.45, p[2]), pan_big('REBUILD', 'AGAIN' if st > ta - .15 else 'REBUILT', None, GRN, GRN, '#2', GRN, 64), (420, 140), k=st / .25, col=GRN)
    return img

# ================================================================== s09 plastic injection machine
@shot('s09')
def s09(u, lt, Tn):
    tm = Wd('s09', 'machine', 3.34) - .45; tp = Wd('s09', 'people', 4.08) - .15
    i, st, sd = sub(lt, [0, tm, tp]); k = st / sd
    if i == 0:   # reveal the machine, Ole beside it
        c = cam(k, ((5.5, 3.6, 7.5), (1.2, 1.8, -2.4), 44), ((3.4, 3.0, 6.2), (1.0, 1.8, -2.4), 42), pb=1.0)
        S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt)
        guy(S, 'ole', (-2.2, 0, -.6), .5, P=gest(st, [(0, REST), (.4, pz(armR=(1.5, .3, .1)))]), smile=1)
        img = done(S, LS.hall_floor(), dof=(7, .06))
        img = holo(img, S, (1.2, 3.6, -2.4), pan_big("DENMARK'S FIRST", 'PLASTIC INJECTION MACHINE', '1947', CYAN, WHT, 'NEW', GRN, 28), (560, 140), k=(st - .3) / .3)
        return chips(img, [('AFTER THE WAR', CYAN)], k=st / .3)
    if i == 1:   # insert: mould opens, bricks drop out
        c = cam(k, ((5.0, 2.2, 1.8), (3.4, .9, -2.0), 40), ((4.7, 2.0, 1.3), (3.4, .8, -2.0), 38), pb=1.0)
        S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt)
        uu = (lt * 1.4) % 1
        LS.brick(S, (3.2 + .4 * uu, 1.1 - 1.0 * uu * uu, -2.0), LS.BRICK_COLS[int(lt * 1.4) % 6], 2, 2, lt * 3, .16)
        img = done(S, LS.hall_floor(), dof=(2.6, .06))
        return chips(img, [('PLASTIC', YEL), ('MACHINE', CYAN)], k=st / .2)
    # people think he's crazy
    c = cam(k, ((-1.0, 2.8, 6.0), (-.6, 2.4, .2), 42), ((-.4, 2.6, 5.2), (-.6, 2.5, .2), 40), pb=1.45)
    S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt)
    guy(S, 'ole', (1.0, 0, -.2), -.2, P=REST, smile=.6)
    guy(S, 'worker', (-1.4, 0, .6), .4, P=gest(st, [(0, REST), (.1, pz(armR=(1.6, .1, .1), armL=(.8, .2, 1.8)))]), smile=.9, mouth=.5 * abs(math.sin(lt * 10)))
    guy(S, 'shop', (-2.6, 0, -.2), .5, P=gest(st, [(0, REST), (.2, THINK)]), brow=-.5)
    img = done(S, LS.hall_floor(), dof=(5, .06))
    tc = Wd('s09', 'crazy', 4.95) - tp
    if st > tc - .2: img = bubble(img, S, (-1.6, 3.3, .6), "HE'S CRAZY!", k=(st - tc + .2) / .2, sz=34, col=RED)
    return img

# ================================================================== s10 1949 plastic bricks, shops hate them
@shot('s10')
def s10(u, lt, Tn):
    ts = Wd('s10', 'shops', 3.19) - .15; tp = Wd('s10', 'plastic', 4.48) - .15
    i, st, sd = sub(lt, [0, ts, tp]); k = st / sd
    if i == 0:   # first bricks, Ole holds one up
        p = (-1.0, 0, .2)
        c = cam(k, orbit(HEAD(p, 2.4), 2.8, -.4, -.15, .1, 0, 38, .3), orbit(HEAD(p, 2.4), 2.3, -.15, 0, .1, 1, 36, .35), pb=2.1)
        S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt)
        h = guy(S, 'ole', p, .2, P=gest(st, [(0, REST), (.15, pz(armR=(2.1, .2, .8), head=(-.15, .1, 0)))]), smile=1, eyes='wide')
        LS.brick(S, (h['hand_r'][0], h['hand_r'][1] + .08, h['hand_r'][2]), '#d8282a', 4, 2, .3 + lt, .14)
        img = done(S, LS.hall_floor(), dof=(3, .06))
        img = holo(img, S, (p[0], 3.45, p[2]), pan_big('FIRST PLASTIC BRICKS', '1949', 'automatic binding bricks', YEL, WHT, 'NEW', GRN, 70), (480, 180), k=(st - .2) / .3, col=YEL)
        return chips(img, [('1949', YEL)], k=st / .3)
    if i == 1:   # shop: arms crossed
        c = cam(k, ((0, 2.9, 6.0), (0, 2.4, -1.8), 42), ((.4, 2.8, 5.0), (0, 2.5, -1.8), 40), pb=1.0)
        S = LS.scene3(c, SX.WARM_INT, lt=lt); LS.toyshop(S, lt)
        guy(S, 'shop', (0, 0, -2.4), 0, P=gest(st, [(0, REST), (.2, pz(armL=(1.3, -.3, 1.9), armR=(1.3, -.3, 1.9)))]), brow=-.8, smile=-1)
        guy(S, 'ole', (-1.4, 0, .8), PI - .3, P=pz(armR=(1.2, .1, .4)))
        img = done(S, LS.shop_floor())
        return chips(img, [('SHOPS', ORG), ('HATE THEM', RED)], k=st / .2)
    p = (0, 0, -2.4)   # "PLASTIC TOYS? NEVER!"
    c = cam(k, ((.6, 2.6, 1.0), (0, 2.75, -2.4), 40), ((.4, 2.6, .5), (0, 2.8, -2.4), 36), pb=1.0)
    S = LS.scene3(c, SX.WARM_INT, shake=.03 * cl(1 - st / .5), lt=lt); LS.toyshop(S, lt)
    guy(S, 'shop', p, 0, P=gest(st, [(0, REST), (.1, pz(armR=(1.5, -.1, .2), armL=(.4, .2, .6), head=(-.1, -.2, 0)))], 3.2, .35), talk=True, brow=-.9, smile=-1)
    img = done(S, LS.shop_floor())
    img = bubble(img, S, (0, 3.3, -2.4), 'PLASTIC TOYS? NEVER!', k=st / .2, sz=36, col=RED)
    return shakexy(img, 8 * math.exp(-st * 6), lt)

# ================================================================== s11 Godtfred: one system
@shot('s11')
def s11(u, lt, Tn):
    tb = Wd('s11', 'big', 2.23) - .2; te = Wd('s11', 'every', 4.36) - .25
    i, st, sd = sub(lt, [0, tb, te]); k = st / sd
    p = (.2, 0, .6)
    if i == 0:   # Godtfred grown up: profile
        c = cam(k, orbit(HEAD(p, 2.7), 2.6, .45, .25, .1, 0, 38, .35), orbit(HEAD(p, 2.7), 2.1, .25, .1, .05, 1, 36, .38), pb=2.4)
        S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt)
        guy(S, 'godtfred_adult', p, .2, P=gest(st, [(0, REST), (.2, wave(lt))]), smile=1)
        img = done(S, LS.hall_floor(), dof=(3, .06))
        def pan(P):
            P.header('PROFILE', CYAN, 'SON', CYAN)
            P.rr((20, 52, 92, 124), 10, fill=CYAN + (60,), ol=CYAN + (255,), wd=1.6); P.text(56, 88, 'G', 34, WHT, 'mm', 'black')
            P.text(108, 72, 'GODTFRED KIRK', 22, WHT, 'lm', 'xb'); P.text(108, 102, "Ole's son  •  the brick guy", 14, (190, 210, 240), 'lm', 'semi')
            P.wave(108, 124, P.w - 30, 6, CYAN, 2, 0.0, dots=True)
        return holo(img, S, (p[0], 3.2, p[2]), pan, (540, 150), k=st / .3)
    if i == 1:   # big idea: holding a brick
        c = cam(k, ((.9, 1.9, 3.4), (.2, 2.6, .6), 40), ((.6, 1.8, 2.8), (.2, 2.7, .6), 38), pb=1.6)
        S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt)
        h = guy(S, 'godtfred_adult', p, .1, P=gest(st, [(0, REST), (.1, pz(armR=(2.0, .2, .9), armL=(1.2, .3, 1.5), head=(-.1, 0, 0)))]), smile=1, eyes='wide')
        LS.brick(S, (h['hand_r'][0], h['hand_r'][1] + .08, h['hand_r'][2]), '#f2c418', 4, 2, lt, .15)
        img = done(S, LS.hall_floor(), dof=(2.4, .06))
        tsy = Wd('s11', 'system', 3.41) - tb
        return holo(img, S, (p[0], 3.45, p[2]), pan_big('BIG IDEA', 'ONE SYSTEM' if st > tsy - .2 else 'IDEA!', None, YEL, YEL, '1954', YEL, 60), (440, 130), k=st / .25, col=YEL)
    # every brick fits every other brick: bricks stack on the table
    c = cam(k, orbit((0, 1.2, .5), 4.4, -.5, .4, 1.5, 0, 38, .5), orbit((0, 1.2, .5), 4.0, .4, .7, 1.3, 1, 38, .6), pb=1.0)
    S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt, machine=False)
    SX.box(S, (0, .55, .5), (1.0, .55, .6), '#5a4a3a', .2)
    n = 1 + int(cl(st / sd * 1.2) * 7)
    for j in range(n):
        LS.brick(S, ((j % 2) * .15 - .07, 1.1 + j * .2 * 1.2, .5), LS.BRICK_COLS[j % 6], 4 if j % 2 else 2, 2, 0, .2)
    img = done(S, LS.hall_floor(), dof=(2.6, .06))
    return holo(img, S, (0, 2.9, .5), pan_big('THE LEGO SYSTEM', 'EVERY BRICK FITS', 'every other brick', GRN, WHT, 'FIT', GRN, 40), (500, 150), k=st / .25, col=GRN)

# ================================================================== s12 1958 tubes -> click
def pan_tubes(kc):
    def f(P):
        P.header('CROSS-SECTION', CYAN, 'STUD + TUBE', YEL)
        off = 34 * (1 - ease(kc))
        brick_icon(P, 140, 128, 240, 60, (216, 40, 42), 4)
        brick_icon(P, 140, 64 - off, 240, 60, (242, 196, 24), 4, tubes=True)
        P.text(400, 92, 'TUBES', 16, YEL, 'lm', 'xb'); P.text(400, 150, 'STUDS', 16, RED, 'lm', 'xb')
        if kc >= 1: P.text(70, 120, 'CLICK!', 22, GRN, 'mm', 'black')
    return f
@shot('s12')
def s12(u, lt, Tn):
    tt = Wd('s12', 'tubes', 2.16) - .3; tc = Wd('s12', 'click', 4.25) - .45
    i, st, sd = sub(lt, [0, tt, tc]); k = st / sd
    if i == 0:   # Godtfred designs at a desk
        p = (0, 0, .6)
        c = cam(k, ((1.6, 3.4, 4.2), (0, 2.4, .4), 42), ((1.0, 3.2, 3.6), (0, 2.5, .4), 40), pb=1.5)
        S = WS(c, lt, toys=0, era='1942')
        h = guy(S, 'godtfred_adult', p, .2, P=gest(st, [(0, REST), (.1, THINK)]), look=(.3, -.2))
        LS.brick(S, (h['hand_l'][0], h['hand_l'][1] + .06, h['hand_l'][2]), '#d8282a', 4, 2, .5, .14)
        img = done(S, wfloor())
        return chips(img, [('1958', YEL), ('NEW BRICK', CYAN)], k=st / .3)
    if i == 1:   # cross-section insert, brick seen from below
        c = cam(k, ((1.4, .9, 2.8), (0, 1.55, 0), 40), ((1.0, .9, 2.4), (0, 1.55, 0), 38), pb=1.0)
        S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt, machine=False)
        R = Rz(PI) @ Ry(lt * .5)
        LS.brick(S, (0, 1.4, 0), '#f2c418', 4, 2, lt * .5, .3)
        for j in range(3): S.rs.cap(V(-.3 + j * .3, 1.4, 0), V(-.3 + j * .3, 1.52, 0), .1, M('#c8a010', .4))
        img = done(S, LS.hall_floor(), dof=(1.7, .06))
        return holo(img, S, (0, 1.9, 0), pan_tubes(0), (500, 200), k=st / .25)
    # CLICK: two bricks snap together
    c = cam(k, ((1.7, 2.3, 3.4), (0, 1.4, 0), 38), ((1.3, 2.2, 3.0), (0, 1.4, 0), 36), pb=1.0)
    S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt, machine=False)
    SX.box(S, (0, .55, 0), (.9, .55, .6), '#5a4a3a', .2)
    tcl = Wd('s12', 'click', 4.25) - tc
    kc = cl(st / max(tcl, .1))
    LS.brick(S, (0, 1.1, 0), '#d8282a', 4, 2, 0, .25)
    LS.brick(S, (0, 1.1 + .3 + .5 * (1 - ease(kc)), 0), '#1e5ac8', 4, 2, 0, .25)
    img = done(S, LS.hall_floor(), dof=(1.9, .06))
    img = holo(img, S, (0, 2.1, 0), pan_tubes(kc), (500, 200), k=1, beam=False)
    if st > tcl:
        img = tag(img, 360, 1000, 'CLICK!', GRN, 54, k=(st - tcl) / .15)
        img = flash(img, .35 * cl(1 - (st - tcl) / .12))
        ts = Wd('s12', 'stay', 5.3) - tc
        if st > ts - .1: img = chips(img, [('CLICK', GRN), ('AND THEY STAY', YEL)], k=(st - ts + .1) / .2)
    return img

# ================================================================== s13 1960: fire #3 in the warehouse
@shot('s13')
def s13(u, lt, Tn):
    tf = Wd('s13', 'fire', 1.26) - .1; tb = Wd('s13', 'burns', 2.94) - .15
    i, st, sd = sub(lt, [0, tf, tb]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.0, 3.0, 8.0), (0, 3.0, -4), 46), ((-1.0, 3.2, 7.0), (0, 3.2, -4), 44), pb=1.0)
        S = LS.scene3(c, NIGHT, lt=lt); LS.warehouse(S, lt)
        img = done(S, LS.hall_floor(), dof=(8, .06))
        return holo(img, S, None, pan_big('WAREHOUSE', '1960', 'full of wooden toys', CYAN, WHT, 'YEAR', YEL, 96), (460, 200), k=st / .3, top=250)
    fk = .5 + .8 * cl((lt - tf) / 1.2)
    if i == 1:
        c = cam(k, ((1.6, 2.2, 3.0), (1.5, 2.4, -4.4), 46), ((1.0, 2.0, 2.0), (1.5, 2.6, -4.4), 42), pb=1.0)
        S = LS.scene3(c, LS.FIRE_NIGHT, lt=lt, fire=fk); LS.warehouse(S, lt, fk)
        img = done(S, LS.hall_floor(fk), dof=(5, .08))
        return fire_post(holo(img, S, None, pan_fire(3, 'the warehouse'), (520, 180), k=st / .2, col=RED, top=240), st, 3)
    c = cam(k, ((0, 2.3, 7.4), (0, 2.6, -2), 46), ((.4, 2.1, 6.2), (0, 2.8, -2), 44), pb=1.0)
    S = LS.scene3(c, LS.FIRE_NIGHT, lt=lt, fire=fk, shake=.03); LS.warehouse(S, lt, fk)
    guy(S, 'ole', (-1.0, 0, -.6), PI, P=gest(st, [(0, REST), (.05, SHOCK)]))
    guy(S, 'godtfred_adult', (1.0, 0, -.4), PI + .2, P=gest(st, [(0, REST), (.15, SHOCK)]))
    img = done(S, LS.hall_floor(fk), dof=(6, .08))
    img = chips(img, [('FIRE #3', RED), ('WOODEN TOYS', ORG)], k=st / .2)
    return shakexy(img, 6, lt)

# ================================================================== s14 no more wood, only bricks
@shot('s14')
def s14(u, lt, Tn):
    tn = Wd('s14', 'no', 2.03) - .1; to = Wd('s14', 'only', 3.18) - .1
    i, st, sd = sub(lt, [0, tn, to]); k = st / sd
    if i == 0:   # father and son decide
        c = cam(k, ((0, 2.9, 5.6), (0, 2.5, .6), 40), ((.5, 2.7, 4.8), (0, 2.6, .6), 38), pb=1.3)
        S = WS(c, lt, toys=1, era='1942')
        guy(S, 'ole', (-.75, 0, .6), .6, P=gest(st, [(0, REST), (.2, THINK)]))
        guy(S, 'godtfred_adult', (.9, 0, .6), -.6, P=gest(st, [(0, REST), (.1, pz(armR=(1.3, .2, 1.2)))]), talk=False, smile=.4)
        img = done(S, wfloor())
        return holo(img, S, (0, 3.3, .6), pan_big('1960', 'HUGE DECISION', None, YEL, WHT, '!', YEL, 50), (480, 120), k=st / .25, col=YEL)
    if i == 1:   # wooden toys crossed out
        c = cam(k, ((1.4, 2.9, .6), (2.6, 2.6, -3.9), 42), ((1.8, 2.8, .1), (2.6, 2.6, -3.9), 40), pb=1.0)
        S = WS(c, lt, toys=1)
        img = grey(done(S, wfloor()), .5)
        img = holo(img, S, None, pan_big('WOOD', 'NO MORE WOOD', None, RED, RED, 'STOP', RED, 50), (480, 130), k=st / .2, col=RED, top=260)
        pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        kk = cl(st / .25)
        d.line((120, 560, 120 + 480 * kk, 560 + 380 * kk), fill=RED + (255,), width=22)
        d.line((600, 560, 600 - 480 * kk, 560 + 380 * kk), fill=RED + (255,), width=22)
        return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
    # only bricks: bricks rain down, colourful
    c = cam(k, ((0, 3.2, 6.0), (0, 2.2, 0), 44), ((0, 2.8, 5.0), (0, 2.4, 0), 42), pb=1.0)
    S = LS.scene3(c, LS.HALL, lt=lt); LS.plant_hall(S, lt)
    rng = random.Random(5)
    for j in range(22):
        x = rng.uniform(-2.4, 2.4); z = rng.uniform(-1, 1.6); y0 = rng.uniform(4, 9)
        y = max(0, y0 - 9 * st * (.8 + .4 * rng.random()))
        LS.brick(S, (x, y, z), LS.BRICK_COLS[j % 6], rng.choice((2, 4)), 2, rng.uniform(0, 3), .22)
    guy(S, 'godtfred_adult', (0, 0, .6), 0, P=padd(CHEER, dict(bob=.1 * abs(math.sin(lt * 7)))), smile=1)
    img = done(S, LS.hall_floor(), dof=(5, .06))
    return holo(img, S, (0, 3.3, .6), pan_big('FROM NOW ON', 'ONLY BRICKS', None, GRN, GRN, 'LEGO', YEL, 56), (460, 130), k=st / .25, col=GRN)

# ================================================================== s15 six bricks: 915,103,765 ways
@shot('s15')
def s15(u, lt, Tn):
    tc = Wd('s15', 'combined', 2.6) - .3
    i, st, sd = sub(lt, [0, tc]); k = st / sd
    six = [(-.5, 0, 0), (0, 0, 0), (.5, 0, 0)]
    if i == 0:   # six 2x4 bricks land on a table one by one
        c = cam(k, ((1.6, 2.6, 2.4), (0, 1.2, 0), 40), ((1.0, 2.4, 2.0), (0, 1.2, 0), 38), pb=1.0)
        S = LS.scene3(c, NIGHT, lt=lt); SX.office2(S, lt)
        SX.box(S, (0, .55, 0), (1.2, .55, .7), '#3a2a22', .2)
        for j in range(6):
            tj = .25 + j * .2
            if st > tj:
                y = 1.1 + max(0, .6 - (st - tj) * 4)
                LS.brick(S, ((j % 3 - 1) * .55, y, (j // 3 - .5) * .5), LS.BRICK_COLS[j], 4, 2, 0, .12)
        img = done(S, SX.office_floor2(lt), dof=(2.4, .06))
        return holo(img, S, (0, 1.6, 0), pan_big('TODAY', '6 BRICKS', 'classic 2x4', YEL, YEL, '2x4', YEL, 72), (440, 160), k=st / .25, col=YEL)
    # the counter ticks up, orbit around a growing combination
    c = cam(k, orbit((0, 1.4, 0), 3.0, -.6, .6, .9, 0, 40, .1), orbit((0, 1.4, 0), 2.6, .6, 1.0, .9, 1, 40, .15), pb=1.0)
    S = LS.scene3(c, NIGHT, lt=lt); SX.office2(S, lt)
    SX.box(S, (0, .55, 0), (1.2, .55, .7), '#3a2a22', .2)
    rng = random.Random(int(lt * 5))
    for j in range(6):
        LS.brick(S, (rng.uniform(-.2, .2), 1.1 + j * .144, rng.uniform(-.1, .1)), LS.BRICK_COLS[j], 4, 2, rng.choice((0, PI / 2)), .12)
    img = done(S, SX.office_floor2(lt), dof=(2.6, .06))
    n = int(915103765 * ease(cl(st / (sd - .3))))
    img = holo(img, S, (0, 2.2, 0), pan_big('6 BRICKS CAN MAKE', '{:,}'.format(n), 'different combinations', GRN, GRN, 'WAYS', GRN, 54), (560, 170), k=st / .25, col=GRN)
    return chips(img, [('6 BRICKS', YEL), ('915 MILLION+', GRN)], k=st / .3)

# ================================================================== s16 biggest toy company
@shot('s16')
def s16(u, lt, Tn):
    tb = Wd('s16', 'biggest', 1.08) - .2
    i, st, sd = sub(lt, [0, tb]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 2.4, 6.4), (0, 2.6, 0), 44), ((.8, 3.0, 5.6), (0, 3.0, -1), 46), pb=1.0)
        S = LS.scene3(c, NIGHT, lt=lt); LS.brick_city(S, lt, build=.5 + .5 * cl(lt / 1.5))
        for j, nm in enumerate(('ole', 'godtfred_adult')):
            guy(S, nm, ((j - .5) * 2.4, 0, 1.0), (.5 - j) * .5, P=padd(CHEER, dict(bob=.12 * abs(math.sin(lt * 6 + j)))), smile=1)
        img = done(S, LS.city_floor(), dof=(6, .06))
        return chips(img, [('LEGO', YEL), ('WORLDWIDE', CYAN)], k=st / .2)
    c = cam(k, ((0, 3.0, 9.0), (0, 4.0, -3), 48), ((0, 5.2, 11.5), (0, 5.0, -3), 52), pb=1.0)
    S = LS.scene3(c, NIGHT, lt=lt); LS.brick_city(S, lt)
    for j, nm in enumerate(('ole', 'godtfred_adult', 'kristine', 'worker')):
        guy(S, nm, ((j - 1.5) * 1.5, 0, 1.6), 0, P=padd(CHEER, dict(bob=.12 * abs(math.sin(lt * 6 + j)))), smile=1)
    img = done(S, LS.city_floor(), dof=(10, .05))
    def pan(P):
        P.header('TOY COMPANIES', YEL, 'WORLD', YEL)
        P.big(P.w / 2, 98, '#1 TOY COMPANY', 50, YEL)
        P.text(P.w / 2, 146, 'the biggest in the world', 16, (220, 220, 240), 'mm', 'semi')
    return holo(img, S, (0, 5.2, -3.2), pan, (540, 170), k=st / .25, col=YEL)

# ================================================================== s17 recap + CTA
@shot('s17')
def s17(u, lt, Tn):
    to = Wd('s17', 'one', 1.02) - .1; tb = Wd('s17', 'build', 4.26) - .2; tw = Wd('s17', 'what', 6.33) - .1
    i, st, sd = sub(lt, [0, to, tb, tw]); k = st / sd
    if i == 0:   # three fires recap
        c = cam(k, ((0, 3.0, 9.0), (0, 3.4, -4.5), 46), ((.5, 2.8, 8.0), (0, 3.6, -4.5), 44), pb=1.0)
        S = LS.scene3(c, LS.FIRE_NIGHT, lt=lt); LS.village(S, lt, True, 1.0)
        img = done(S, LS.village_ground(True, 1.0), dof=(9, .08))
        return chips(img, [('FIRE #1', RED), ('FIRE #2', RED), ('FIRE #3', RED)][:1 + int(st / .15)], k=1)
    if i == 1:   # one tiny brick: Ole close-up, brick in hand, talks to us
        p = (0, 0, .8)
        c = cam(k, orbit(HEAD(p, 2.5), 2.4, .3, .05, .05, 0, 36, .2), orbit(HEAD(p, 2.5), 2.0, .05, -.05, .05, 1, 34, .25), pb=1.6)
        S = LS.scene3(c, SX.WARM_INT, lt=lt); LS.workshop(S, lt, toys=1)
        h = guy(S, 'ole', p, 0, P=gest(st, [(0, REST), (.1, pz(armR=(1.9, .2, .9), armL=(.6, .2, 1.0)))]), smile=.7)
        LS.brick(S, (h['hand_r'][0], h['hand_r'][1] + .08, h['hand_r'][2]), '#d8282a', 4, 2, lt * .6, .14)
        img = done(S, wfloor(), dof=(2.2, .06))
        tf = Wd('s17', 'falls', 3.34) - to
        if st > tf - .2: img = holo(img, S, (p[0], 3.15, p[2]), pan_big('WHEN EVERYTHING', 'FALLS APART', None, RED, RED, 'TIP', YEL, 50), (440, 130), k=(st - tf + .2) / .25, col=RED)
        else: img = holo(img, S, (p[0], 3.15, p[2]), pan_big('3 FIRES', '1 TINY BRICK', None, YEL, YEL, 'LEGO', YEL, 50), (440, 130), k=st / .25, col=YEL)
        return img
    if i == 2:   # build it back, brick by brick: the family builds a tower
        c = cam(k, orbit((0, 1.6, .4), 7.6, -.5, -.1, 2.0, 0, 44, .6), orbit((0, 1.6, .4), 7.0, -.1, .2, 2.4, 1, 44, .9), pb=1.0)
        S = LS.scene3(c, SX.WARM_INT, lt=lt); LS.workshop(S, lt, toys=1)
        n = 2 + int(st / sd * 10)
        for j in range(n): LS.brick(S, (0, j * .36, .4), LS.BRICK_COLS[j % 6], 4, 2, (j % 2) * .2, .3)
        guy(S, 'ole', (-1.3, 0, .6), .8, P=padd(pz(armR=(1.5 + .4 * math.sin(lt * 5), .1, .4)), dict()), smile=.8)
        guy(S, 'godtfred', (1.2, 0, .9), -.8, P=pz(armL=(1.6 + .4 * math.sin(lt * 5 + 1), .1, .4)), smile=1)
        guy(S, 'karl', (.5, 0, 1.8), -.3, P=wave(lt), smile=1)
        img = done(S, wfloor())
        return chips(img, [('BRICK BY BRICK', GRN)], k=st / .2)
    # CTA (ep1 ending pattern)
    p = (0, 0, .8)
    c = cam(k, ((-.6, 2.8, 6.4), (0, 2.6, .8), 40), ((-.3, 2.9, 5.6), (0, 2.7, .8), 38), pb=1.45)
    S = LS.scene3(c, NIGHT, lt=lt); LS.brick_city(S, lt)
    guy(S, 'ole', p, .0, P=gest(st, [(0, REST), (.1, wave(lt))]), smile=1, talk=st < 2.0)
    guy(S, 'godtfred_adult', (1.6, 0, .4), -.3, P=REST, smile=.8)
    img = done(S, LS.city_floor(), dof=(5.6, .06))
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 82, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 110, P.w - 30, 152), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 131, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    return holo(img, S, (0, 3.25, .8), pan, (520, 170), k=st / .3, col=YEL)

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
