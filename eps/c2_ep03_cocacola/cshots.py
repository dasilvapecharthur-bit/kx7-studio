"""Origin Story ep3 — How was Coca-Cola created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e03')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import coke_sets as CK
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e03/voice.wav'
TIM = json.load(open('/home/claude/c2e03/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = [0.07, 0.29, 0.53, 1.2]
TITLE_W = ['HOW', 'WAS', 'COCA-COLA', 'CREATED?']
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
    S = CK.scene3(c, SX.WARM_INT, lt=lt)
    CK.pharmacy(S, lt, 1.0)
    guy(S, 'pemberton', (0, 0, .4), 0.0, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3), head=(-.1, 0, 0))), (TITLE_T[3], SHOCK)]), expr='shock' if lt > TITLE_T[3] else 'think', mouth=.6 if lt > TITLE_T[3] else 0)
    img = done(S, CK.pharm_floor())
    img = (img.astype(np.float32) * .42).astype(np.uint8)   # dark backdrop
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 96, 455), ('WAS', WHT, 96, 560), ('COCA-COLA', (255, 46, 60), 100, 685), ('CREATED?', WHT, 92, 815)]
    shake = 0.0; fl = 0.0; chroma = 0.0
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
    if chroma > .5:
        c_ = int(chroma)
        img = np.dstack([np.roll(img[..., 0], c_, 1), img[..., 1], np.roll(img[..., 2], -c_, 1)])
    img = shakexy(img, shake, lt)
    img = flash(img, fl)
    if lt < .05: img = (img.astype(np.float32) * (lt / .05)).astype(np.uint8)
    if lt > TITLE_T[3] + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 3', YEL)], y=.73, k=(lt - TITLE_T[3] - .25) / .3)
    return img

# ================================================================== Coca-Cola story: helpers
PH.update(pemberton=.4, frank=1.7, candler=2.6, bottler1=3.3, bottler2=.9, lady1890=2.0, kid1890=1.3, exec85=.7, fan85a=2.2, fan85b=3.0, protester=1.1)
def pv(base, **kw):
    d = dict(base); d.update(kw); return d
def A(t, keys, lag=.07, f=2.8, z=.4):
    """expressive gesture: anticipation + spring + follow-through"""
    return follow(lambda u: gesta(u, keys, f, z), t, lag)
def ccu(p, k, side=.3, y=2.6, d0=2.3, d1=1.9, pb=2.0, fov=36, ty=.3):
    return cam(k, orbit(HEAD(p, y), d0, side, side * .4, .1, 0, fov, ty), orbit(HEAD(p, y), d1, side * .4, side * .1, .05, 1, fov - 2, ty + .02), pb=pb)
def PS(c, lt, shake=0.0, **kw):
    S = CK.scene3(c, SX.WARM_INT, shake=shake, lt=lt); CK.pharmacy(S, lt, **kw); return S
def pdone(S, dof=None): return done(S, CK.pharm_floor(), dof)
def OS(c, lt, shake=0.0, **kw):
    S = CK.scene3(c, SX.WARM_INT, shake=shake, lt=lt); CK.office1890(S, lt, **kw); return S
def odone(S, dof=None): return done(S, CK.wood_floor(), dof)
def NS(c, lt, shake=0.0, variant='main', **kw):
    S = scene(c, shake=shake); SX.office2(S, lt, variant=variant, **kw); return S
def grey(img, k=.75):
    g = img.astype(np.float32).mean(2, keepdims=True)
    return np.clip(img * (1 - k) + g * k * np.array([1.0, 1.0, 1.05]), 0, 255).astype(np.uint8)
def in_hand(h, side='r', off=(0, -.08, .05)):
    return tuple(h['hand_' + side] + h['R_' + side] @ V(*off)), h['R_' + side]
def hold_glass(S, h, side='r', fill=1.0, fizz=0.0):
    p, R = in_hand(h, side, (0, -.16, .06)); CK.glass_cup(S, p, fill, 1.0, fizz, CUR[0])
def hold_can(S, h, side='r', col=CK.COKE, s=1.2):
    p, R = in_hand(h, side, (0, -.2, .06)); CK.can(S, p, col, 0, s)
def hold_bottle(S, h, side='r', s=1.2):
    p, R = in_hand(h, side, (0, -.25, .06)); CK.bottle(S, p, s)
def stir(t):
    s = math.sin(t * 6); c_ = math.cos(t * 6)
    return pz(armR=(1.0 + .15 * s, .1 + .15 * c_, .9), armL=(.6, .3, 1.2), handR='grab', handL='open', head=(.25, .2 * s, 0), torso=(.12, 0), twist=.1 * s, lean=(.05, 0.))
def cough(t):
    s = max(0, math.sin(t * 9))
    return pz(armR=(1.4, -.1, 2.2), handR='fist', armL=(.3, .3, .8), head=(.3 + .15 * s, 0, .08), torso=(.25 + .1 * s, .05), shrug=(.3, .5), squash=.04 * s)
def lock_icon(P, x, y, s, col):
    P.ell((x - s * .32, y - s * .75, x + s * .32, y - s * .05), ol=col + (255,), wd=s * .12)
    P.rr((x - s * .45, y - s * .4, x + s * .45, y + s * .35), s * .1, fill=col + (255,))
    P.ell((x - s * .07, y - s * .15, x + s * .07, y - s * .01), fill=(10, 16, 34, 255))
def xmark(P, x, y, s, col=RED, k=1.0):
    if k <= 0: return
    P.line([(x - s, y - s), (x - s + 2 * s * cl(k * 2), y - s + 2 * s * cl(k * 2))], col + (255,), s * .3)
    if k > .5: P.line([(x + s, y - s), (x + s - 2 * s * cl(k * 2 - 1), y - s + 2 * s * cl(k * 2 - 1))], col + (255,), s * .3)
def counter(v0, v1, st, dur, fmt='{:,.0f}'):
    return fmt.format(lerp(v0, v1, eout(st / dur)))
# rough US map cell grid (columns x rows), 1 = land
USMAP = ["..##########......",
         ".##############..#",
         "################.#",
         "#################.",
         ".################.",
         "..##############..",
         "...#####..#####...",
         "....##.......##..."]
def us_map(P, x0, y0, cw, k, col=GRN):
    n = 0
    cells = [(c, r) for r, row in enumerate(USMAP) for c, ch in enumerate(row) if ch == '#']
    for j, (c, r) in enumerate(cells):
        on = (j * 7919 % len(cells)) / len(cells) < k
        P.rr((x0 + c * cw, y0 + r * cw, x0 + c * cw + cw - 3, y0 + r * cw + cw - 3), 3, fill=(col + (230,)) if on else (60, 80, 110, 120))
        n += on
    return n

PEMB = (-1.0, 0, .1)
# ================================================================== s01 hook: medicine, 9 glasses a day
@shot('s01')
def s01(u, lt, Tn):
    tm = Wd('s01', 'medicine', 2.5) - .3; tn = Wd('s01', 'nine', 4.9) - .2
    i, st, sd = sub(lt, [0, tm, tn]); k = st / sd
    if i == 0:   # push in to Pemberton raising a glass at the soda fountain
        c = cam(k, ((2.2, 3.6, 7.8), (-.8, 2.3, -1.0), 44), ((.8, 3.0, 5.2), (-1.0, 2.4, -.8), 40), pb=1.0)
        S = PS(c, lt, fizz=1)
        h = guy(S, 'pemberton', PEMB, .35, P=A(lt, [(0, REST), (.35, pz(armR=(1.9, .2, .9), handR='grab', armL=(.4, .4, 1.3), handL='open', twist=.15, lean=(-.04, 0.), head=(-.12, -.1, .05)))]), expr='happy' if lt < 1.2 else 'excited')
        hold_glass(S, h, 'r', 1.0, 1.0)
        img = pdone(S)
        return holo(img, S, (PEMB[0], 3.3, PEMB[2]), pan_big('MOST FAMOUS DRINK ON EARTH', 'COCA-COLA', 'started in 1886', RED, WHT, 'No.1', YEL, 60), (560, 200), k=(lt - .3) / .35, col=RED)
    if i == 1:   # "as a medicine": Pemberton holds up a medicine bottle, smug
        p = (-.3, 0, .6)
        c = ccu(p, k, -.35)
        S = PS(c, lt)
        h = guy(S, 'pemberton', p, -.15, P=A(st, [(0, REST), (.1, pz(armR=(2.0, .25, .8), handR='grab', armL=(.5, .5, 1.6), handL='point', head=(-.08, .12, .08), twist=-.12, shrug=(0., .3)))]), expr='smug', talk=False)
        hold_bottle(S, h, 'r', 1.1)
        img = pdone(S)
        def pan(P):
            P.header('STARTED AS', GRN, 'Rx', GRN)
            P.rr((24, 56, 96, 128), 12, fill=(64, 220, 120, 50), ol=GRN + (255,), wd=2)
            P.rect((54, 66, 66, 118), GRN + (255,)); P.rect((34, 86, 86, 98), GRN + (255,))
            P.text(116, 80, 'MEDICINE', 44, WHT, 'lm', 'black')
            P.text(118, 116, 'a "brain tonic" sold by a pharmacist', 14, (190, 210, 240), 'lm', 'semi')
        return holo(img, S, (p[0], 3.4, p[2]), pan, (540, 150), k=st / .25, col=GRN)
    # 9 glasses a day: sad Pemberton, counter ticks to 9
    p = (-1.2, 0, .3)
    c = cam(k, ((1.4, 2.4, 4.6), (-1.0, 2.2, -.6), 40), ((.9, 2.2, 3.9), (-1.1, 2.3, -.6), 37))
    S = PS(c, lt)
    guy(S, 'pemberton', p, .3, P=A(st, [(0, REST), (.15, pv(SHRUG, head=(.2, 0, .18))), (1.0, pv(SLUMP, armR=(.9, .2, 1.4), handR='point'))]), expr='sad', look=(.4, .3))
    img = pdone(S)
    n = min(9, int(st / .12) + 1)
    def pan(P):
        P.header('FIRST YEAR', ORG, 'SALES', ORG)
        P.big(P.w / 2 - 70, 104, str(n), 84, YEL)
        P.text(P.w / 2 - 10, 92, 'DRINKS', 30, WHT, 'lm', 'black'); P.text(P.w / 2 - 10, 124, '/ DAY', 24, ORG, 'lm', 'xb')
        for j in range(9): CK_glass_icon(P, 40 + j * 50, 160, j < n)
    img = holo(img, S, (p[0], 3.3, p[2]), pan, (520, 190), k=st / .25, col=ORG)
    return chips(img, [('9 DRINKS / DAY', ORG)], k=st / .3)
def CK_glass_icon(P, x, y, on):
    col = (200, 40, 50, 255) if on else (60, 80, 110, 160)
    P.poly([(x - 12, y - 14), (x + 12, y - 14), (x + 9, y + 12), (x - 9, y + 12)], fill=col)

# ================================================================== s02 Atlanta 1886, pharmacist, brass kettle
@shot('s02')
def s02(u, lt, Tn):
    tp = Wd('s02', 'pharmacist', 2.34) - .2; tm = Wd('s02', 'mixes', 4.04) - .2
    i, st, sd = sub(lt, [0, tp, tm]); k = st / sd
    if i == 0:   # Atlanta street at dusk, crane down
        c = cam(k, ((-1.5, 6.0, 11), (0, 4.2, -4), 46), ((.6, 3.2, 9.0), (0, 2.8, -3), 44), pb=1.0)
        S = CK.scene3(c, CK.DUSK, lt=lt); CK.jacobs_ext(S, lt)
        p, mv = walk_in(lt, .3, 1.8, (-3.4, 0, .8), (-1.2, 0, .2))
        guy(S, 'pemberton', p, PI / 2 - .3 if mv else .25, P=walkp(lt) if mv else A(lt, [(0, REST), (1.9, pv(WAVE, head=(-.1, 0, .1)))]), expr='happy')
        img = done(S, CK.street_g(lt), dof=(9, .06))
        img = holo(img, S, None, pan_big('ATLANTA, GEORGIA', '1886', 'U.S.A.', CYAN, WHT, 'YEAR', YEL, 96), (500, 220), k=st / .3, top=250)
        return chips(img, [('1886', YEL)], k=st / .3)
    if i == 1:   # profile close-up
        p = (.2, 0, .6)
        c = ccu(p, k, .4)
        S = PS(c, lt)
        guy(S, 'pemberton', p, .15, P=A(st, [(0, REST), (.12, pv(THUMBS, handR='thumbs', armL=(.3, .35, 1.0), lean=(-.04, .03)))]), expr='smug', talk=True)
        img = pdone(S)
        def pan(P):
            P.header('PROFILE', YEL, 'PHARMACIST', YEL)
            P.rr((20, 52, 92, 124), 10, fill=YEL + (60,), ol=YEL + (255,), wd=1.6)
            P.text(56, 88, 'JP', 30, WHT, 'mm', 'black')
            P.text(108, 72, 'JOHN PEMBERTON', 24, WHT, 'lm', 'xb')
            P.text(108, 102, 'Pharmacist  •  Atlanta  •  age 55', 14, (190, 210, 240), 'lm', 'semi')
            P.wave(108, 124, P.w - 30, 6, YEL, 2, 0.0, dots=True)
        img = holo(img, S, (p[0], 3.35, p[2]), pan, (540, 150), k=st / .3, col=YEL)
        return chips(img, [('1886', YEL), ('ATLANTA', CYAN)])
    # brass kettle: low angle on the bubbling syrup, Pemberton stirring
    p = (1.75, 0, -1.55)
    c = cam(k, ((5.0, 2.6, 2.2), (2.2, 2.2, -2.0), 46), ((4.5, 2.9, 1.8), (2.2, 2.25, -2.0), 44), pb=1.0)
    S = PS(c, lt)
    guy(S, 'pemberton', p, 1.25, P=padd(stir(lt), dict(bob=.02 * math.sin(lt * 6))), expr='determined' if st < 1 else 'excited', look=(.5, .4))
    img = pdone(S, dof=(3.0, .08))
    return holo(img, S, (2.8, 3.4, -2.6), pan_big('BIG BRASS KETTLE', 'SYRUP', 'mixed by hand, stirred for hours', ORG, ORG, 'HOT', RED, 64), (480, 160), k=st / .3, col=ORG)

# ================================================================== s03 tonic: tired + headaches, sugar, kola, secret
@shot('s03')
def s03(u, lt, Tn):
    th = Wd('s03', 'headaches', 1.79) - .35; ts = Wd('s03', 'sugar', 2.59) - .15
    i, st, sd = sub(lt, [0, th, ts]); k = st / sd
    if i == 0:   # tired customer yawning, Pemberton thinking
        pl = (.9, 0, .5)
        c = cam(k, ((-.3, 2.9, 5.2), (.3, 2.3, .2), 40), ((.2, 2.8, 4.4), (.4, 2.4, .2), 38))
        S = PS(c, lt)
        guy(S, 'lady1890', pl, -.4, P=A(st, [(0, REST), (.1, pz(armR=(2.1, .1, 2.0), handR='open', armL=(.3, .3, .5), head=(-.25, 0, .15), torso=(-.08, .08), shrug=(.2, .6)))]), expr='tired', mouth=.8 * cl(st / .3))
        guy(S, 'pemberton', (-.8, 0, .2), .45, P=A(st, [(0, REST), (.2, THINK)]), expr='think', look=(.6, 0))
        img = pdone(S)
        return holo(img, S, (0, 3.35, .3), pan_big('A TONIC FOR', 'TIRED', 'people', CYAN, CYAN, 'GOAL', YEL, 70), (460, 160), k=st / .3)
    if i == 1:   # headaches: customer clutches head, Pemberton offers a glass
        pl = (.6, 0, .6)
        c = ccu(pl, k, -.45, y=2.45, d0=2.6, d1=2.1)
        S = PS(c, lt)
        guy(S, 'lady1890', pl, -.3, P=padd(FACEPALM, dict(torso=(.18, .05 * math.sin(lt * 7)))), expr='sad', browtilt=.8)
        h = guy(S, 'pemberton', (-.7, 0, .4), .7, P=A(st, [(0, REST), (.1, pz(armR=(1.5, .1, .4), handR='grab', lean=(.08, 0.), twist=.2, head=(0, .2, .05)))]), expr='happy')
        hold_glass(S, h, 'r', 1.0, 1.0)
        img = pdone(S)
        def pan(P):
            P.header('FOR', RED, 'HEADACHES', RED)
            P.big(P.w / 2, 100, 'OUCH.', 66, RED)
        return holo(img, S, (pl[0], 3.2, pl[2]), pan, (380, 150), k=st / .2, col=RED)
    # ingredients: Pemberton pours into the kettle
    p = (1.75, 0, -1.4)
    c = cam(k, ((5.2, 2.7, 2.4), (2.0, 2.2, -1.8), 46), ((4.7, 3.0, 2.0), (2.1, 2.25, -1.9), 44), pb=1.0)
    S = PS(c, lt)
    h = guy(S, 'pemberton', p, 1.0, P=A(st, [(0, REST), (.1, pz(armR=(1.9, -.1, .7), handR='grab', wristR=(.9, 0.), armL=(.7, .3, 1.4), handL='open', lean=(.06, 0.), twist=.15)), (1.6, FISTPUMP)]), expr='excited' if st < 1.6 else 'laugh')
    hold_bottle(S, h, 'r', 1.0)
    img = pdone(S)
    n = 1 + int(Wd('s03', 'kola', 3.28) < lt) + int(Wd('s03', 'secret', 4.36) - .1 < lt)
    def pan(P):
        P.header('RECIPE', YEL, '%d / 3' % n, YEL)
        rows = [('SUGAR', 'lots of it', WHT, YEL), ('KOLA NUT', 'caffeine', ORG, ORG), ('SECRET FLAVOR MIX', '???', RED, RED)]
        for j in range(n): P.row(54 + j * 38, *rows[j])
    return holo(img, S, (1.2, 3.4, -1.4), pan, (520, 180), k=st / .25, col=YEL)

# ================================================================== s04 jug to Jacobs', fizzy water, 5 cents
@shot('s04')
def s04(u, lt, Tn):
    tt = Wd('s04', 'they', 1.96) - .2; tf = Wd('s04', 'five', 3.51) - .2
    i, st, sd = sub(lt, [0, tt, tf]); k = st / sd
    if i == 0:   # walking with the jug to Jacobs' Pharmacy
        p, mv = walk_in(lt, 0, 1.7, (-4.0, 0, 1.0), (-.6, 0, .2))
        c = cam(k, ((-4.0, 2.6, 6.0), (-2.4, 2.2, .5), 42), ((.6, 2.8, 6.4), (-.4, 2.4, -.5), 44), pb=1.0)
        S = CK.scene3(c, CK.DUSK, lt=lt); CK.jacobs_ext(S, lt)
        P = walkp(lt * 1.1) if mv else A(lt, [(0, REST), (1.75, pz(armL=(.8, .3, 1.0), handL='grab', head=(-.1, -.3, 0)))])
        P = padd(P, dict(armR=(.6, .1, 1.1), handR='grab'))
        h = guy(S, 'pemberton', p, PI / 2 - .25 if mv else -.3, P=P, expr='excited')
        pj, R = in_hand(h, 'r', (0, -.1, .1)); CK.jug(S, (pj[0], pj[1] - .45, pj[2]), .9)
        img = done(S, CK.street_g(lt), dof=(6, .06))
        return chips(img, [("JACOBS' PHARMACY", GRN)], k=st / .3)
    if i == 1:   # fizzy water: tap pours, bubbles
        p = (-1.3, 0, -3.0)
        c = cam(k, ((-3.8, 2.8, 1.5), (-1.7, 2.6, -1.8), 46), ((-3.4, 2.7, 1.1), (-1.7, 2.65, -1.8), 42), pb=1.0)
        S = PS(c, lt, fizz=1.0)
        h = guy(S, 'frank', p, -.5, P=A(st, [(0, REST), (.1, pz(armR=(1.5, -.1, .3), handR='grab', armL=(1.3, .2, 1.0), handL='grab', head=(.3, .3, 0), torso=(.15, 0)))]), expr='happy')
        for j in range(4): CK.glass_cup(S, (-2.35 + j * .22, 1.48, -1.55), cl(st / 1.2 - j * .2), .9, 1.0, lt + j)
        img = pdone(S, dof=(2.2, .1))
        def pan(P):
            P.header('THE MIX', CYAN, 'FIZZ!', CYAN)
            P.row(54, 'SYRUP', '1 part', ORG, ORG); P.row(92, '+ FIZZY WATER', 'soda fountain', CYAN, CYAN)
            for j in range(9):
                r = 4 + (j * 3) % 6; x = 40 + j * 52; y = 150 - ((lt * 60 + j * 23) % 30)
                P.ell((x - r, y - r, x + r, y + r), ol=CYAN + (220,), wd=2)
        return holo(img, S, (-2.0, 2.6, -1.6), pan, (480, 170), k=st / .25)
    # 5 cents a glass: lady pays, laughs
    pl = (.7, 0, .5)
    c = cam(k, ((-.6, 2.7, 4.4), (.2, 2.4, -.2), 40), ((-.1, 2.6, 3.7), (.3, 2.4, -.2), 36))
    S = PS(c, lt, fizz=1.0)
    hl = guy(S, 'lady1890', pl, -.5, P=A(st, [(0, REST), (.15, pz(armR=(1.6, .1, .6), handR='grab', armL=(.4, .35, 1.2), twist=-.15)), (1.0, padd(pz(armR=(1.8, .1, .9), handR='grab', head=(-.15, 0, 0)), bounce(st, 2.2, .5)))]), expr='happy' if st < 1.0 else 'laugh')
    hold_glass(S, hl, 'r', 1.0, 1.0)
    guy(S, 'frank', (-.9, 0, .1), .6, P=A(st, [(0, REST), (.25, THUMBS)]), expr='smug')
    img = pdone(S)
    def pan(P):
        P.header('PRICE', GRN, 'PER GLASS', GRN)
        P.big(P.w / 2, 98, '5¢', 96, GRN)
        P.text(P.w / 2, 152, 'five cents a glass', 15, (190, 210, 240), 'mm', 'semi')
    img = holo(img, S, (0, 3.4, .3), pan, (380, 175), k=st / .2, col=GRN)
    return chips(img, [('5¢ / GLASS', GRN)], k=st / .3)

# ================================================================== s05 Frank names it, writes the script
@shot('s05')
def s05(u, lt, Tn):
    tc = Wd('s05', 'coca-cola', 1.66) - .25; tw = Wd('s05', 'writes', 2.61) - .1
    i, st, sd = sub(lt, [0, tc, tw]); k = st / sd
    if i == 0:   # Frank profile
        p = (-.2, 0, .6)
        c = ccu(p, k, -.4)
        S = PS(c, lt)
        guy(S, 'frank', p, -.1, P=A(st, [(0, REST), (.1, pv(WAVE, head=(-.05, 0, .12)))]), expr='happy', talk=False)
        guy(S, 'pemberton', (1.5, 0, -.2), -.5, P=A(st, [(0, REST), (.3, pz(armL=(1.0, .3, 1.5), handL='point', twist=-.15))]), expr='smug', look=(-.7, 0))
        img = pdone(S)
        def pan(P):
            P.header('PARTNER', CYAN, 'BOOKKEEPER', CYAN)
            P.rr((20, 52, 92, 124), 10, fill=CYAN + (60,), ol=CYAN + (255,), wd=1.6)
            P.text(56, 88, 'FR', 30, WHT, 'mm', 'black')
            P.text(108, 72, 'FRANK ROBINSON', 24, WHT, 'lm', 'xb')
            P.text(108, 102, 'Partner  •  bookkeeper  •  great handwriting', 13, (190, 210, 240), 'lm', 'semi')
        return holo(img, S, (p[0], 3.35, p[2]), pan, (540, 145), k=st / .3)
    if i == 1:   # "names it Coca-Cola": eureka
        p = (.0, 0, .7)
        c = cam(k, ((.6, 2.2, 3.6), (0, 2.75, .7), 40), ((.4, 2.0, 3.0), (0, 2.8, .7), 37))
        S = PS(c, lt)
        guy(S, 'frank', p, .1, P=padd(A(st, [(0, REST), (.05, pv(HOLD_UP, handL='open', handR='point'))]), jump(st, .25, .6, .35)), expr='excited', mouth=.5)
        img = pdone(S)
        def pan(P):
            P.header('THE NAME', RED, 'NEW', RED)
            P.big(P.w / 2, 92, 'COCA-COLA', 62, RED)
            P.text(P.w / 2, 140, 'COCA leaf  +  KOLA nut', 16, (230, 210, 210), 'mm', 'xb')
        return holo(img, S, (p[0], 3.4, p[2]), pan, (500, 165), k=st / .2, col=RED)
    # writes the name: top-down insert on the paper, cursive appears left to right
    dp = (0, 0, -.4)
    c = cam(k, ((.05, 3.5, .9), (0, 1.2, -.32), 38), ((0, 3.2, .7), (0, 1.2, -.32), 36), pb=1.0)
    S = OS(c, lt, coupons=0)
    CK.writing_desk(S, dp, lt, cl(st / (sd * .8)))
    pen = V(-.42 + .84 * cl(st / (sd * .8)), 1.24 + .02 * abs(math.sin(lt * 20)), -.33)
    S.rs.cap(pen, pen + V(.12, .3, .1), .012, M('#1a1a1a', .6))
    img = odone(S, dof=(1.1, .1))
    return chips(img, [('FANCIEST HANDWRITING', PINK)], k=st / .3)

# ================================================================== s06 nine drinks a day; ads > earnings
@shot('s06')
def s06(u, lt, Tn):
    t9 = Wd('s06', 'nine', 1.92, nth=1) - .15; ta = Wd('s06', 'spent', 2.64) - .15
    i, st, sd = sub(lt, [0, t9, ta]); k = st / sd
    if i == 0:   # empty shop, Pemberton waits drumming fingers
        p = (-1.2, 0, .1)
        c = cam(k, ((2.6, 4.8, 7.2), (-.6, 1.6, -1.0), 46), ((2.0, 4.2, 6.2), (-.8, 1.8, -1.0), 44), pb=1.0)
        S = PS(c, lt)
        guy(S, 'pemberton', p, .2, P=padd(ARMS_CROSSED, dict(head=(.1, .3 * math.sin(lt * 1.5), .05), lean=(0., .03 * math.sin(lt * 2)))), expr='tired', look=(math.sin(lt * 1.5), 0))
        img = pdone(S)
        n = min(9, int(st / .2) + 1)
        def pan(P):
            P.header('FIRST YEAR', ORG, '1886', ORG)
            P.big(P.w / 2 - 70, 100, str(n), 84, YEL)
            P.text(P.w / 2 - 10, 88, 'DRINKS', 30, WHT, 'lm', 'black'); P.text(P.w / 2 - 10, 120, '/ DAY', 24, ORG, 'lm', 'xb')
        img = holo(img, S, (p[0], 3.3, p[2]), pan, (460, 160), k=st / .3, col=ORG)
        return chips(img, [('9 DRINKS / DAY', ORG)])
    if i == 1:   # "Nine!" shock close-up
        p = (0, 0, .7)
        c = ccu(p, k, .15, d0=2.0, d1=1.6, pb=2.0)
        S = PS(c, lt, shake=.05 * cl(1 - st / .5))
        guy(S, 'pemberton', p, 0, P=A(st, [(0, REST), (.02, pv(SHOCK, handL='open', handR='open'))], f=3.4), expr='shock', mouth=.7)
        img = pdone(S)
        img = holo(img, S, (p[0], 3.4, p[2]), pan_big('PER DAY', '9', 'nine. total.', RED, RED, '!!', RED, 110), (340, 190), k=st / .15, col=RED)
        return shakexy(img, 12 * math.exp(-st * 7), lt)
    # ads vs earnings
    p = (-.6, 0, .4)
    c = cam(k, ((1.6, 2.8, 4.6), (-.4, 2.4, -.2), 40), ((1.1, 2.6, 4.0), (-.5, 2.5, -.2), 38))
    S = PS(c, lt)
    CK_tag = None
    guy(S, 'pemberton', p, .3, P=A(st, [(0, REST), (.1, pz(armR=(2.3, .3, .5), handR='open', armL=(.5, .4, 1.2), handL='open', twist=.2)), (1.2, FACEPALM)]), expr='nervous' if st < 1.2 else 'sad')
    img = pdone(S)
    def pan(P):
        P.header('MONEY', RED, 'LOSS', RED)
        a = cl(st / .8)
        P.text(30, 70, 'SPENT ON ADS', 16, WHT, 'lm', 'xb'); P.rr((200, 60, 200 + 260 * a, 80), 6, fill=RED + (255,))
        P.text(30, 112, 'EARNED', 16, WHT, 'lm', 'xb'); P.rr((200, 102, 200 + 120 * a, 122), 6, fill=GRN + (255,))
        P.text(P.w / 2, 152, 'more on ads than he earned', 15, (230, 200, 200), 'mm', 'semi')
    return holo(img, S, (p[0], 3.3, p[2]), pan, (500, 170), k=st / .25, col=RED)

# ================================================================== s07 sick & broke, sells rights, dies 1888
@shot('s07')
def s07(u, lt, Tn):
    ts = Wd('s07', 'sells', 1.45) - .2; td = Wd('s07', 'dies', 4.41) - .35
    i, st, sd = sub(lt, [0, ts, td]); k = st / sd
    if i == 0:   # sick and broke: coughing, empty pockets
        p = (-.4, 0, .5)
        c = ccu(p, k, .45, y=2.5, d0=2.6, d1=2.1)
        S = PS(c, lt, kettle_on=0, dark=.5)
        guy(S, 'pemberton', p, .1, P=cough(lt), expr='sad', lid=.5, blush=.0)
        img = grey(pdone(S), .45)
        return holo(img, S, (p[0], 3.3, p[2]), pan_rows('STATUS', [('HEALTH', 'SICK', RED, RED), ('MONEY', 'BROKE', RED, RED)], RED, '1888', RED), (440, 140), k=st / .25, col=RED)
    if i == 1:   # sells his rights: hands a paper to Candler, $1,750
        pp, pc = (-1.0, 0, .3), (1.0, 0, .3)
        c = cam(k, ((0, 2.6, 5.0), (0, 2.3, .2), 40), ((.4, 2.5, 4.2), (0, 2.4, .2), 36))
        S = PS(c, lt, kettle_on=0, dark=.3)
        h = guy(S, 'pemberton', pp, 1.0, P=A(st, [(0, REST), (.2, pz(armR=(1.5, -.1, .2), handR='grab', lean=(.05, 0.), torso=(.15, 0), head=(.15, 0, 0)))]), expr='tired')
        guy(S, 'candler', pc, -1.0, P=A(st, [(0, REST), (.4, pz(armL=(1.45, -.1, .3), handL='grab', twist=-.1)), (1.2, HANDS_HIPS)]), expr='smug')
        pr, R = in_hand(h, 'r', (0, -.06, .12))
        S.rs.pbox(V(*pr), V(.2, .14, .005), M('#f0e6c8', .2), R)
        img = grey(pdone(S), .3)
        def pan(P):
            P.header('SOLD HIS RIGHTS', YEL, 'ABOUT', YEL)
            P.big(P.w / 2, 98, counter(0, 1750, st, .9, '${:,.0f}'), 84, YEL)
            P.text(P.w / 2, 150, 'about seventeen hundred dollars', 15, (230, 220, 190), 'mm', 'semi')
        return holo(img, S, (0, 3.4, .3), pan, (480, 170), k=st / .2, col=YEL)
    # dies that same year: empty cold pharmacy, his hat... slow push, grey
    c = cam(k, ((0, 2.8, 5.5), (-.4, 1.8, -1.6), 42), ((0, 2.5, 4.3), (-.4, 1.8, -1.6), 40), pb=1.0)
    S = PS(c, lt, kettle_on=0, dark=.8)
    CK.kettle(S, (2.8, 1.05, -2.6), lt, 1.0, 0.0)
    S.rs.pbox(V(-1.2, 1.5, -1.6), V(.18, .02, .18), M('#1a1a1a', .3))   # his bowler on the counter
    S.rs.ell(V(-1.2, 1.62, -1.6), V(.13, .12, .13), M('#1a1a1a', .3))
    img = grey(pdone(S), .85)
    img = (img.astype(np.float32) * .8).astype(np.uint8)
    img = holo(img, S, None, pan_big('JOHN PEMBERTON', '1888', 'dies that same year', (190, 200, 220), WHT, 'R.I.P.', (190, 200, 220), 90), (460, 200), k=st / .4, col=(190, 200, 220), top=260)
    return chips(img, [('1888', (190, 200, 220))], k=st / .3)

# ================================================================== s08 Asa Candler, coupons
CANDP = (0, 0, -.2)
@shot('s08')
def s08(u, lt, Tn):
    tb = Wd('s08', 'businessman', 1.58) - .3; tc = Wd('s08', 'coupons', 3.25) - .2
    i, st, sd = sub(lt, [0, tb, tc]); k = st / sd
    if i == 0:   # Candler strides in
        p, mv = walk_in(lt, 0, .9, (-2.2, 0, 1.0), (-.3, 0, .2))
        c = cam(k, ((2.0, 3.0, 6.4), (-.8, 2.3, .2), 50), ((1.4, 2.8, 5.4), (-.4, 2.4, .2), 46), pb=1.0)
        S = OS(c, lt)
        guy(S, 'candler', p, PI / 2 - .3 if mv else .1, P=walkp(lt * 1.2, 1.0, .7) if mv else A(lt, [(0, REST), (1.05, pv(HANDS_HIPS, lean=(-.06, 0.)))]), expr='smug')
        img = odone(S)
        img = holo(img, S, None, pan_big('ENTER', 'ASA CANDLER', 'Atlanta, 1891', CYAN, WHT, 'NEW BOSS', YEL, 56), (520, 190), k=st / .3, top=250)
        return chips(img, [('1891', YEL)], k=st / .3)
    if i == 1:   # businessman: close-up, sly
        p = (-.2, 0, .5)
        c = ccu(p, k, .35, y=2.7)
        S = OS(c, lt)
        guy(S, 'candler', p, .1, P=A(st, [(0, REST), (.1, pv(THINK, handR='fist')), (1.0, pz(armR=(1.6, .1, 1.6), handR='point', wristR=(-.3, 0.), head=(-.05, -.1, .1)))]), expr='think' if st < 1.0 else 'smug', browLR=(.3, -.1), talk=True)
        img = odone(S)
        img = holo(img, S, (p[0], 3.45, p[2]), pan_big('BUSINESSMAN', 'HIS TRICK?', None, YEL, YEL, '?', YEL, 58), (440, 130), k=st / .25, col=YEL)
        return chips(img, [('1891', YEL)])
    # coupons: Candler throws coupons into the air
    p = CANDP
    c = cam(k, ((-1.8, 3.2, 5.4), (0, 3.0, -.8), 46), ((-1.2, 3.4, 4.9), (0, 3.1, -.8), 44), pb=1.0)
    S = OS(c, lt)
    guy(S, 'candler', (0, 0, -.55), .0, P=padd(A(st, [(0, REST), (.15, pv(CHEER, handL='open', handR='open'))]), bounce(st, 2.0, .4)), expr='laugh')
    rng = random.Random(5)
    for j in range(14):
        a = rng.uniform(0, 2 * PI); v = rng.uniform(.8, 1.6); tt = max(0, st - .2)
        x = math.cos(a) * v * tt * .8; y = 3.2 + 2.6 * tt - 2.2 * tt * tt; z = -.3 + math.sin(a) * .5 * tt
        if y > 0: S.rs.pbox(V(x, y, z), V(.2, .012, .1), M('#f4e8c8', .2), Ry(a + lt * 3) @ Rx(lt * 4 + j))
    img = odone(S)
    def pan(P):
        P.header('COUPON', GRN, 'FREE', GRN)
        P.rr((24, 54, P.w - 24, 140), 10, fill=(64, 220, 120, 26), ol=GRN + (255,), wd=2)
        for x in range(30, int(P.w) - 24, 16): P.rect((x, 52, x + 8, 56), GRN + (255,))
        P.big(P.w / 2, 88, 'FREE GLASS', 46, WHT)
        P.text(P.w / 2, 124, 'Good for one glass  •  any fountain', 14, (190, 230, 200), 'mm', 'semi')
    img = holo(img, S, None, pan, (480, 160), top=250, k=st / .25, col=GRN)
    return chips(img, [('COUPON: FREE GLASS', GRN)], k=st / .3)

# ================================================================== s09 people try it, love it, every state
@shot('s09')
def s09(u, lt, Tn):
    tl = Wd('s09', 'love', 1.37) - .25; ts = Wd('s09', 'soon', 2.13) - .1
    i, st, sd = sub(lt, [0, tl, ts]); k = st / sd
    if i == 0:   # busy soda shop, people try it
        c = cam(k, ((-2.4, 3.4, 6.6), (0, 2.2, -.6), 44), ((-1.4, 3.0, 5.6), (0, 2.3, -.6), 42), pb=1.0)
        S = PS(c, lt, customers=4, fizz=1.0)
        hl = guy(S, 'lady1890', (-1.2, 0, .3), .3, P=A(st, [(0, REST), (.1, pz(armR=(2.0, .1, 1.9), handR='grab', head=(-.25, 0, 0)))]), expr='think', look=(0, .3))
        hold_glass(S, hl, 'r', 1.0 - .5 * cl(st), 1.0)
        hk = guy(S, 'kid1890', (.6, 0, .6), -.3, P=A(st, [(0, REST), (.25, pz(armR=(2.0, .1, 1.9), handR='grab', armL=(.4, .4, 1.0), head=(-.3, 0, 0)))]), expr='excited')
        hold_glass(S, hk, 'r', 1.0, 1.0)
        guy(S, 'frank', (2.0, 0, -.4), -.5, P=talkp(lt), expr='happy')
        img = pdone(S)
        return holo(img, S, (-.3, 3.4, .4), pan_big('PEOPLE', 'TRY IT', 'free coupon glasses', CYAN, WHT, 'FIRST SIP', YEL, 64), (460, 160), k=st / .25)
    if i == 1:   # love it: kid jumps, lady in love
        c = cam(k, ((.2, 2.0, 4.0), (-.2, 2.3, .4), 40), ((.0, 1.9, 3.4), (-.2, 2.4, .4), 36))
        S = PS(c, lt, customers=4)
        hl = guy(S, 'lady1890', (-.8, 0, .3), .3, P=A(st, [(0, REST), (.05, pz(armL=(1.6, -.4, 2.3), handL='open', armR=(1.4, .1, 1.2), handR='grab', head=(-.1, 0, .2), torso=(0, .1)))]), expr='love', blush=.8)
        hold_glass(S, hl, 'r', .4)
        hk = guy(S, 'kid1890', (.6, 0, .5), -.3, P=padd(pv(FISTPUMP, handR='fist'), jump(st, .15, .6, .5)), expr='laugh')
        img = pdone(S)
        def pan(P):
            P.header('REVIEWS', PINK, 'LOVE', PINK)
            for j in range(5): heart(P, 60 + j * 70, 100, 24 if st > j * .12 else 0.01, PINK + (255,))
            P.text(P.w / 2, 150, '"Delicious and refreshing!"', 16, WHT, 'mm', 'xb')
        return holo(img, S, (-.1, 3.4, .4), pan, (420, 170), k=st / .2, col=PINK)
    # every single state: map lights up, Candler fistpump
    p = (-.3, 0, .4)
    c = cam(k, ((-1.2, 2.4, 4.2), (-.2, 2.6, .2), 40), ((-.8, 2.2, 3.6), (-.2, 2.7, .2), 36))
    S = OS(c, lt)
    guy(S, 'candler', p, .2, P=padd(A(st, [(0, REST), (.4, FISTPUMP)]), bounce(st, 1.6, .3 * cl(st - .4))), expr='excited' if st < 1.2 else 'laugh')
    img = odone(S)
    def pan(P):
        P.header('SOLD IN', GRN, 'EVERY STATE', GRN)
        us_map(P, 36, 52, 24, cl(st / 1.4))
        P.text(P.w - 30, 230, 'U.S.A.', 16, GRN, 'rm', 'xb')
    img = holo(img, S, (p[0], 3.4, p[2]), pan, (520, 250), k=st / .25, col=GRN)
    return chips(img, [('EVERY STATE', GRN)], k=st / .3)

# ================================================================== s10 1899 bottlers, $1 rights
@shot('s10')
def s10(u, lt, Tn):
    tc = Wd('s10', 'candler', 2.88) - .2; to = Wd('s10', 'one', 4.21) - .25
    i, st, sd = sub(lt, [0, tc, to]); k = st / sd
    b1, b2, cp = (-1.4, 0, .5), (-.2, 0, .8), (1.4, 0, .2)
    if i == 0:   # two men ask: bottle in hand, excited pitch
        c = cam(k, ((-.6, 2.9, 5.6), (-.3, 2.4, .2), 42), ((.3, 2.8, 4.8), (0, 2.4, .2), 40))
        S = OS(c, lt)
        h1 = guy(S, 'bottler1', b1, .7, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='grab'))]), expr='excited', talk=True)
        hold_bottle(S, h1, 'r', 1.2)
        guy(S, 'bottler2', b2, .9, P=talkp(lt, 1.0), expr='nervous')
        guy(S, 'candler', cp, -1.1, P=ARMS_CROSSED, expr='sceptic', browLR=(.4, -.2))
        img = odone(S)
        img = holo(img, S, (-.8, 3.45, .6), pan_big('TWO MEN ASK', 'BOTTLES?', 'rights to bottle it', CYAN, WHT, '1899', YEL, 64), (460, 160), k=st / .25)
        return chips(img, [('1899', YEL)], k=st / .3)
    if i == 1:   # Candler shrugs: sure
        p = cp
        c = ccu(p, k, -.4, y=2.7)
        S = OS(c, lt)
        guy(S, 'candler', p, -.3, P=A(st, [(0, ARMS_CROSSED), (.15, SHRUG)]), expr='smug', mshape='smirk', talk=True)
        img = odone(S)
        return chips(img, [('1899', YEL), ('CANDLER SELLS', CYAN)], k=st / .3)
    # $1 bottling rights
    c = cam(k, ((.8, 2.4, 4.4), (-.4, 2.6, .4), 40), ((.5, 2.3, 3.8), (-.5, 2.7, .4), 37))
    S = OS(c, lt)
    guy(S, 'bottler1', b1, .5, P=padd(A(st, [(0, REST), (.2, CHEER)]), jump(st, .35, .6, .4)), expr='laugh')
    guy(S, 'bottler2', b2, .4, P=A(st, [(0, REST), (.1, SHOCK), (.9, THUMBS)]), expr='shock' if st < .9 else 'happy')
    img = odone(S)
    def pan(P):
        P.header('BOTTLING RIGHTS', GRN, 'DEAL', GRN)
        P.big(P.w / 2, 98, '$1', 96, GRN)
        P.text(P.w / 2, 152, 'one. single. dollar.', 15, (190, 230, 200), 'mm', 'semi')
    img = holo(img, S, (-.8, 3.5, .6), pan, (420, 175), k=st / .2, col=GRN)
    return chips(img, [('$1 BOTTLING RIGHTS', GRN)], k=st / .3)

# ================================================================== s11 worst deal? bottles everywhere
@shot('s11')
def s11(u, lt, Tn):
    tn = Wd('s11', 'not', 1.11) - .1; tb = Wd('s11', 'bottles', 1.93) - .15; tsh = Wd('s11', 'shops', 3.76) - .15
    ttr = Wd('s11', 'trains', 4.15) - .1; tbe = Wd('s11', 'beaches', 4.6) - .1
    i, st, sd = sub(lt, [0, tn, tb, tsh, ttr, tbe]); k = st / sd
    if i == 0:   # "worst deal ever?" Candler facepalm, panel with X
        p = (0, 0, .5)
        c = ccu(p, k, .3, y=2.6)
        S = OS(c, lt)
        guy(S, 'candler', p, 0, P=A(st, [(0, REST), (.05, FACEPALM)]), expr='nervous')
        img = odone(S)
        return holo(img, S, (p[0], 3.4, p[2]), pan_big('$1 FOR BOTTLES?', 'WORST DEAL?', None, RED, RED, 'EVER?', RED, 52), (440, 130), k=st / .2, col=RED)
    if i == 1:   # "Not really": wink, finger wag
        p = (0, 0, .5)
        c = ccu(p, k, -.3, y=2.6, d0=2.1, d1=1.8)
        S = OS(c, lt)
        guy(S, 'candler', p, 0, P=padd(pz(armR=(1.7, .1, 2.2), handR='point', wristR=(0., .4 * math.sin(lt * 14))), dict(head=(0, .1 * math.sin(lt * 7), .08))), expr='smug', browLR=(.35, -.1), talk=True)
        img = odone(S)
        return holo(img, S, (p[0], 3.4, p[2]), pan_big('ACTUALLY...', 'NOT REALLY', None, GRN, GRN, 'TWIST', YEL, 52), (420, 130), k=st / .2, col=GRN)
    if i == 2:   # bottling line
        c = cam(k, ((-4.6, 3.0, 5.6), (-1.0, 1.9, -1.4), 60), ((-2.6, 3.1, 6.0), (-.4, 2.0, -1.4), 58), pb=1.0)
        S = CK.scene3(c, CK.HALL, lt=lt); CK.bottling(S, lt)
        guy(S, 'bottler1', (-1.9, 0, .7), .7, P=padd(A(st, [(0, REST), (.2, THUMBS)]), bounce(st, 1.8, .3)), expr='laugh')
        img = done(S, CK.hall_floor(), dof=(3.5, .08))
        return chips(img, [('BOTTLES', CYAN), ('1899', YEL)], k=st / .3)
    if i == 3:   # shops: kid buys a bottle
        c = cam(k, ((-.6, 2.4, 3.8), (0, 2.0, -.2), 40), ((.3, 2.3, 3.4), (0, 2.1, -.2), 38))
        S = PS(c, lt, customers=3)
        h = guy(S, 'kid1890', (0, 0, .4), 0, P=padd(A(st, [(0, REST), (.05, pz(armR=(2.6, .3, .4), handR='grab'))]), bounce(st, 2.4, .6)), expr='laugh')
        hold_bottle(S, h, 'r', 1.3)
        img = pdone(S)
        return chips(img, [('SHOPS', GRN), ('TRAINS', (90, 100, 130)), ('BEACHES', (90, 100, 130))])
    if i == 4:   # trains
        c = cam(k, ((-1.4, 2.6, 5.0), (0, 2.3, -2.5), 44), ((.8, 2.6, 4.6), (0, 2.3, -2.5), 42), pb=1.0)
        S = CK.scene3(c, CK.DUSK, lt=lt); CK.train_plate(S, lt, x0=-2.0 + lt * 1.5)
        h = guy(S, 'frank', (-.4, 0, -.6), .3, P=A(st, [(0, REST), (.05, pz(armR=(2.0, .1, 1.9), handR='grab', head=(-.2, 0, 0)))]), expr='happy')
        hold_bottle(S, h, 'r', 1.2)
        img = done(S, CK.street_g(lt), dof=(5, .06))
        return chips(img, [('SHOPS', GRN), ('TRAINS', GRN), ('BEACHES', (90, 100, 130))])
    c = cam(k, ((1.6, 2.6, 6.0), (0, 2.0, -1.0), 44), ((.6, 2.4, 5.2), (0, 2.1, -1.0), 42), pb=1.0)   # beaches
    S = SX.scene2(c, SX.DAY2, lt=lt); CK.beach(S, lt)
    h = guy(S, 'lady1890', (-.6, 0, 0), .3, P=padd(A(st, [(0, REST), (.05, pz(armR=(2.6, .3, .5), handR='grab', armL=(.6, .5, 1.0)))]), bounce(st, 1.6, .4)), expr='laugh')
    hold_bottle(S, h, 'r', 1.2)
    img = done(S, CK.sand_g(), dof=(5, .05))
    return chips(img, [('SHOPS', GRN), ('TRAINS', GRN), ('BEACHES', GRN)])

# ================================================================== s12 secret recipe, vault
@shot('s12')
def s12(u, lt, Tn):
    tl = Wd('s12', 'locked', 2.0) - .2; ta = Wd('s12', 'almost', 3.27) - .1
    i, st, sd = sub(lt, [0, tl, ta]); k = st / sd
    if i == 0:   # glowing recipe insert, push in
        c = cam(k, ((.6, 2.4, -.2), (0, 2.1, -2.6), 40), ((.2, 2.2, -1.2), (0, 2.1, -2.6), 36), pb=1.0)
        S = CK.scene3(c, CK.VAULT, lt=lt); CK.vault(S, lt, 1.0, 1.0)
        img = done(S, CK.vault_floor(), dof=(2.2, .08))
        def pan(P):
            P.header('TOP SECRET', YEL, 'CLASSIFIED', YEL)
            lock_icon(P, 70, 104, 64, YEL)
            P.text(126, 90, 'SECRET RECIPE', 34, WHT, 'lm', 'black')
            P.text(128, 124, 'the flavor mix nobody can copy', 14, (230, 220, 190), 'lm', 'semi')
        return holo(img, S, None, pan, (520, 160), k=st / .25, col=YEL, top=250)
    if i == 1:   # vault door slams shut
        oo = 1 - ease(st / (sd * .7))
        c = cam(k, ((0, 3.0, 5.5), (0, 2.8, -3.0), 46), ((0, 2.9, 4.8), (0, 2.8, -3.0), 44), pb=1.0)
        S = CK.scene3(c, CK.VAULT, lt=lt, shake=.06 if oo < .05 and st < sd * .9 else 0); CK.vault(S, lt, oo, 1.0)
        guy(S, 'exec85', (-2.6, 0, .4), .5, P=A(st, [(0, REST), (.2, pz(armR=(1.5, .2, .3), handR='flat', lean=(.08, 0.)))]), expr='determined')
        img = done(S, CK.vault_floor())
        img = holo(img, S, None, pan_big('LOCKED IN A', 'VAULT', None, CYAN, WHT, 'LOCKED', RED, 80), (420, 150), k=st / .25, top=250)
        return chips(img, [('SECRET RECIPE', YEL), ('LOCKED', RED)], k=st / .3)
    p = (0, 0, .4)   # "almost nobody knows it": shh
    c = ccu(p, k, .35, y=2.65)
    S = CK.scene3(c, CK.VAULT, lt=lt); CK.vault(S, lt, 0.0, .6)
    guy(S, 'exec85', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(1.7, -.2, 2.4), handR='point', wristR=(-.3, 0.), head=(.05, -.1, .1), twist=.1, lean=(.05, 0.)))]), expr='smug', mshape='O', mouth=.15, look=(.3, 0))
    img = done(S, CK.vault_floor())
    def pan(P):
        P.header('WHO KNOWS IT?', YEL, 'SHHH', YEL)
        P.big(P.w / 2 - 20, 98, 'ALMOST NOBODY', 36, WHT)
        lock_icon(P, P.w - 50, 98, 36, YEL)
    return holo(img, S, (p[0], 3.4, p[2]), pan, (460, 140), k=st / .25, col=YEL)

# ================================================================== s13 1985: New Coke
@shot('s13')
def s13(u, lt, Tn):
    tc = Wd('s13', 'coke', 1.41) - .2; tn = Wd('s13', 'new', 3.08) - .2
    i, st, sd = sub(lt, [0, tc, tn]); k = st / sd
    if i == 0:   # 1985 night city crane down to the office
        c = cam(k, ((0, 5.0, 6.0), (0, 4.6, -10), 44), ((0, 3.2, 6.6), (0, 2.6, -4), 42), pb=1.0)
        S = NS(c, lt)
        img = done(S)
        img = holo(img, S, None, pan_big('NEW YORK  •  COCA-COLA HQ', '1985', '100 years later', CYAN, WHT, 'YEAR', YEL, 96), (520, 230), k=st / .3, top=260)
        return chips(img, [('1985', YEL)], k=st / .3)
    p = (0, 0, .6)
    if i == 1:   # exec at a podium: "changes the recipe"
        c = cam(k, ((1.2, 2.4, 4.4), (0, 2.6, .4), 40), ((.6, 2.3, 3.8), (0, 2.7, .4), 37))
        S = NS(c, lt)
        guy(S, 'exec85', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(1.4, .3, 1.0), handR='open', armL=(1.2, .4, 1.2), handL='open', twist=.15, lean=(.05, 0.)))]), expr='excited', talk=True)
        CK.podium(S, (0, 0, 1.4), 'NEW')
        img = done(S)
        img = holo(img, S, (p[0], 3.5, p[2]), pan_rows('ANNOUNCEMENT', [('RECIPE', 'CHANGED', ORG, ORG), ('TASTE', 'SWEETER', PINK, PINK)], ORG, 'LIVE', RED), (460, 140), k=st / .25, col=ORG)
        return chips(img, [('1985', YEL)])
    # NEW COKE: holds up the can, jumps
    c = cam(k, ((-.8, 2.0, 3.6), (0, 2.8, .6), 40), ((-.4, 1.9, 3.0), (0, 2.9, .6), 36))
    S = NS(c, lt, variant='celebration') if False else NS(c, lt)
    h = guy(S, 'exec85', p, 0, P=padd(A(st, [(0, REST), (.05, pz(armR=(2.8, .3, .2), handR='grab', armL=(1.0, .5, 1.3), handL='open', twist=.15))]), jump(st, .3, .6, .35)), expr='laugh')
    hold_can(S, h, 'r', '#2a4ab8', 1.5)
    img = done(S)
    def pan(P):
        P.header('NEW PRODUCT', CYAN, 'SWEETER!', PINK)
        P.big(P.w / 2, 100, 'NEW COKE', 70, WHT)
    img = holo(img, S, (p[0], 3.9, p[2]), pan, (440, 150), k=st / .2)
    return chips(img, [('1985', YEL), ('NEW COKE', CYAN)], k=st / .3)

# ================================================================== s14 people go crazy
@shot('s14')
def s14(u, lt, Tn):
    ta = Wd('s14', 'angry', 1.64) - .2; tp = Wd('s14', 'protests', 3.44) - .2; tf = Wd('s14', 'fans', 4.37) - .2
    i, st, sd = sub(lt, [0, ta, tp, tf]); k = st / sd
    if i == 0:   # fans taste it: disgust
        a, b = (-.8, 0, .6), (.8, 0, .6)
        c = cam(k, ((.0, 2.5, 4.4), (0, 2.5, .4), 40), ((.0, 2.3, 3.6), (0, 2.6, .4), 36))
        S = CK.scene3(c, SX.NIGHT_STREET, lt=lt); CK.street85(S, lt, crowd=0)
        ha = guy(S, 'fan85a', a, .4, P=A(st, [(0, pz(armR=(2.0, .1, 1.9), handR='grab', head=(-.25, 0, 0))), (.4, pv(SHOCK, armR=(1.2, .3, .6), handR='grab'))]), expr='shock' if st > .4 else 'think', mshape='wavy' if st > .4 else None)
        hold_can(S, ha, 'r', '#2a4ab8', 1.3)
        guy(S, 'fan85b', b, -.4, P=A(st, [(0, REST), (.3, pz(armL=(1.6, -.3, 2.4), handL='open', head=(.1, 0, -.1), torso=(.1, 0), lean=(-.06, 0.)))]), expr='angry')
        img = done(S, CK.street_g(lt), dof=(4, .06))
        def pan(P):
            P.header('PEOPLE GO CRAZY', RED, 'NOPE', RED)
            P.big(P.w / 2, 98, 'NEW COKE', 62, WHT)
            xmark(P, P.w / 2, 98, 46, RED, cl((st - .2) / .4))
        img = holo(img, S, (0, 3.5, .6), pan, (420, 150), k=st / .2, col=RED)
        return shakexy(img, 6 * math.exp(-st * 5), lt)
    if i == 1:   # angry calls + letters: exec drowning
        p = (0, 0, .4)
        c = cam(k, ((1.0, 2.6, 4.2), (0, 2.2, -.4), 40), ((.6, 2.4, 3.6), (0, 2.3, -.4), 38))
        S = NS(c, lt)
        guy(S, 'exec85', p, 0, P=padd(SCARED, dict(head=(.1, .2 * math.sin(lt * 9), 0))), expr='scared')
        for j in range(5): CK.phone(S, (-1.6 + j * .8, 1.065 if j % 2 else .0, -1.6 if j % 2 else 1.4), .3 * j, 1.0, lt + j)
        CK.letters_pile(S, (1.4, 0, 1.0), 10 + int(st * 14), 3, 1.4)
        CK.letters_pile(S, (-1.5, 0, 1.2), 8 + int(st * 10), 5, 1.2)
        img = done(S)
        def pan(P):
            P.header('ANGRY CALLS', RED, 'RINGING', RED)
            P.big(P.w / 2, 96, counter(0, 1500, st, 1.6) + ' / DAY', 54, RED)
            P.text(P.w / 2, 146, '+ piles of angry letters', 15, (230, 200, 200), 'mm', 'semi')
        img = holo(img, S, (p[0], 3.4, p[2]), pan, (460, 165), k=st / .2, col=RED)
        return shakexy(img, 3, lt)
    if i == 2:   # protests
        p = (1.0, 0, -.6)
        c = cam(k, ((-.6, 3.0, 7.6), (.2, 2.8, -2.2), 50), ((.4, 2.8, 6.6), (.3, 2.8, -2.2), 48), pb=1.0)
        S = CK.scene3(c, SX.NIGHT_STREET, lt=lt); CK.street85(S, lt, crowd=1)
        h = guy(S, 'protester', p, 0, P=padd(pz(armR=(2.6, .2, .4), handR='grab', armL=(1.3, .4, 1.8), handL='fist', head=(-.1, 0, 0)), dict(armR=(2.6 + .25 * math.sin(lt * 9), .2, .4), bob=.05 * abs(math.sin(lt * 6)))), expr='angry', mouth=.7 * abs(math.sin(lt * 6)))
        pr, R = in_hand(h, 'r'); CK.sign_board(S, (pr[0], pr[1] - .4, pr[2]), 'BRING BACK OLD COKE', 0, lt, w=1.0, h=.45, pole=.9)
        img = done(S, CK.street_g(lt), dof=(4.5, .05))
        return chips(img, [('PROTESTS', RED), ('1985', YEL)], k=st / .3)
    # fans hoard old cans
    p = (0, 0, .7)
    c = ccu(p, k, -.35, y=2.4, d0=2.8, d1=2.3)
    S = CK.scene3(c, SX.NIGHT_STREET, lt=lt); CK.street85(S, lt, crowd=0)
    guy(S, 'fan85b', p, 0, P=pz(armL=(1.0, -.3, 1.9), armR=(1.0, -.3, 1.9), handL='grab', handR='grab', head=(.05, .25 * math.sin(lt * 4), 0), shrug=.4, lean=(-.05, 0.)), expr='nervous', look=(math.sin(lt * 4), 0))
    for j in range(6):
        CK.can(S, (-.25 + (j % 3) * .25, 1.15 + (j // 3) * .4, p[2] + .42), CK.COKE, .3 * j, 1.2)
    img = done(S, CK.street_g(lt), dof=(3, .06))
    return holo(img, S, (p[0], 3.4, p[2]), pan_big('FANS HOARD', 'OLD COKE', 'every can they can find', ORG, WHT, 'MINE', ORG, 56), (440, 150), k=st / .25, col=ORG)

# ================================================================== s15 79 days later, comeback, cheers
@shot('s15')
def s15(u, lt, Tn):
    to = Wd('s15', 'old', 1.57) - .2; th = Wd('s15', 'huge', 2.85) - .2
    i, st, sd = sub(lt, [0, to, th]); k = st / sd
    p = (0, 0, .6)
    if i == 0:   # 79 days counter, exec tired
        c = cam(k, ((-1.0, 2.8, 4.8), (0, 2.4, 0), 40), ((-.5, 2.6, 4.0), (0, 2.5, 0), 38))
        S = NS(c, lt, variant='late')
        guy(S, 'exec85', p, .1, P=padd(SLUMP, dict(head=(.3, 0, .1 * math.sin(lt * 2)))), expr='tired', lid=.6)
        img = done(S)
        img = holo(img, S, (p[0], 3.3, p[2]), pan_big('NEW COKE LASTED', counter(1, 79, st, 1.0), 'days later...', ORG, WHT, 'DAYS', ORG, 96, unit='DAYS', ucol=ORG), (420, 170), k=st / .25, col=ORG)
        return chips(img, [('79 DAYS', ORG)], k=st / .3)
    if i == 1:   # old Coke comes back: holds up red can
        c = cam(k, ((.6, 1.9, 3.6), (0, 2.9, .6), 40), ((.3, 1.8, 3.0), (0, 3.0, .6), 36))
        S = NS(c, lt)
        h = guy(S, 'exec85', p, 0, P=A(st, [(0, REST), (.05, pz(armR=(2.8, .3, .2), handR='grab', armL=(.6, .5, 1.2), handL='thumbs'))]), expr='happy', talk=True)
        hold_can(S, h, 'r', CK.COKE, 1.5)
        img = done(S)
        def pan(P):
            P.header('IT\'S BACK', GRN, 'CLASSIC', GRN)
            P.big(P.w / 2, 98, 'OLD COKE', 64, WHT)
            xmark(P, P.w - 60, 98, 18, RED, 0)
        return holo(img, S, (p[0], 3.9, p[2]), pan, (420, 150), k=st / .2, col=GRN)
    # huge cheers: celebration, confetti
    c = cam(k, ((0, 3.2, 6.0), (0, 2.4, .2), 44), ((.4, 3.0, 5.0), (0, 2.5, .2), 42), pb=1.0)
    S = scene(c); SX.celebration(S, lt)
    guy(S, 'fan85a', (-1.5, 0, .4), .3, P=padd(CHEER, jump(st, .1, .6, .6)), expr='laugh')
    guy(S, 'exec85', (0, 0, .8), 0, P=padd(FISTPUMP, bounce(st, 2.0, .6)), expr='excited')
    guy(S, 'fan85b', (1.5, 0, .4), -.3, P=padd(CHEER, jump(st, .35, .6, .6)), expr='laugh')
    img = done(S)
    return chips(img, [('HUGE CHEERS', GRN), ('1985', YEL)], k=st / .3)

# ================================================================== s16 today: ~2 billion drinks a day
@shot('s16')
def s16(u, lt, Tn):
    ts = Wd('s16', 'serves', 2.11) - .2; tb = Wd('s16', 'billion', 3.24) - .3
    i, st, sd = sub(lt, [0, ts, tb]); k = st / sd
    if i == 0:   # modern night city wide through the window
        c = cam(k, ((0, 4.6, 5.0), (0, 5.0, -12), 50), ((.8, 3.8, 5.6), (0, 4.0, -12), 48), pb=1.0)
        S = NS(c, lt)
        img = done(S)
        return holo(img, S, None, pan_big('TODAY', 'COCA-COLA', 'company  •  200+ countries', RED, WHT, 'NOW', YEL, 60), (500, 190), k=st / .3, col=RED, top=260)
    if i == 1:   # cans everywhere on the desks
        c = cam(k, ((-1.0, 3.0, 1.0), (-2.2, 1.2, -1.75), 40), ((-1.8, 2.8, .7), (-2.0, 1.2, -1.75), 38), pb=1.0)
        S = NS(c, lt)
        n = int(cl(st / 1.0) * 18) + 2
        for j in range(n): CK.can(S, (-3.2 + (j % 9) * .26, 1.065, -1.75 + (j // 9) * .28), CK.COKE, .4 * j, 1.0)
        img = done(S, dof=(3, .08))
        return chips(img, [('SERVED EVERY DAY', CYAN)], k=st / .3)
    # 1.9 billion / day counter: fan amazed
    p = (0, 0, .6)
    c = ccu(p, k, .3, y=2.6, d0=2.5, d1=2.0)
    S = NS(c, lt)
    guy(S, 'fan85a', p, 0, P=A(st, [(0, REST), (.1, SHOCK)]), expr='shock', mouth=.6)
    img = done(S)
    def pan(P):
        P.header('DRINKS SERVED', YEL, 'PER DAY', YEL)
        P.big(P.w / 2, 96, counter(.1, 1.9, st, 1.2, '{:.1f}') + ' BILLION', 52, YEL)
        P.text(P.w / 2, 146, '/ day  •  nearly two billion', 15, (230, 220, 190), 'mm', 'semi')
    img = holo(img, S, (p[0], 3.4, p[2]), pan, (480, 165), k=st / .2, col=YEL)
    return chips(img, [('1.9 BILLION / DAY', YEL)], k=st / .3)

# ================================================================== s17 lesson + ending
@shot('s17')
def s17(u, lt, Tn):
    ts = Wd('s17', 'so', 2.55) - .1; tk = Wd('s17', 'keep', 4.84) - .15; tw = Wd('s17', 'what', 5.82) - .1
    i, st, sd = sub(lt, [0, ts, tk, tw]); k = st / sd
    if i == 0:   # 9 -> billions: Pemberton in his pharmacy, amazed
        p = (-.4, 0, .4)
        c = cam(k, ((1.4, 2.8, 5.0), (-.4, 2.4, -.4), 42), ((.9, 2.6, 4.2), (-.4, 2.5, -.4), 38))
        S = PS(c, lt, fizz=1)
        guy(S, 'pemberton', p, .2, P=A(st, [(0, REST), (.1, SHOCK), (1.1, CHEER)]), expr='shock' if st < 1.1 else 'laugh')
        img = pdone(S)
        def pan(P):
            P.header('FROM', ORG, 'TO', GRN)
            P.big(120, 100, '9', 80, ORG)
            P.line([(170, 100), (240, 100)], WHT + (255,), 6); P.poly([(240, 86), (262, 100), (240, 114)], fill=WHT + (255,))
            P.big(370, 100, 'BILLIONS', 46, GRN)
            P.text(P.w / 2, 150, 'glasses a day', 15, (190, 210, 240), 'mm', 'semi')
        return holo(img, S, (p[0], 3.4, p[2]), pan, (500, 170), k=st / .25, col=GRN)
    if i == 1:   # "if your first sales are tiny": Frank talks to us
        p = (0, 0, .7)
        c = ccu(p, k, .25)
        S = PS(c, lt)
        guy(S, 'frank', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(1.3, .2, 1.6), handR=(0.9, 0.9, 2, 0.1), wristR=(-.2, 0.), armL=(.4, .3, 1.0), handL='open', head=(-.05, .1, .1), twist=.12))]), expr='sceptic', talk=True)
        img = pdone(S)
        return holo(img, S, (p[0], 3.4, p[2]), pan_big('IF YOUR FIRST SALES ARE', 'TINY', None, ORG, ORG, 'TIP', YEL, 60), (420, 130), k=st / .25, col=ORG)
    if i == 2:   # keep pouring: Pemberton pours, thumbs up
        p = (-1.0, 0, -.5)
        c = cam(k, ((-3.4, 2.8, 3.0), (-1.0, 2.2, -.8), 46), ((-3.0, 2.7, 2.5), (-1.0, 2.25, -.8), 44), pb=1.0)
        S = PS(c, lt, fizz=1)
        h = guy(S, 'pemberton', p, -1.0, P=A(st, [(0, pz(armR=(1.5, -.1, .3), handR='grab', wristR=(.8, 0.), armL=(.9, .4, 1.4), handL='thumbs')), (.6, pz(armR=(1.5, -.1, .3), handR='grab', wristR=(.8, 0.), armL=(1.5, .4, 1.0), handL='thumbs', lean=(-.03, 0.)))]), expr='happy')
        CK.jug(S, tuple(V(*in_hand(h, 'r', (0, -.2, .1))[0]) - V(0, .3, 0)), .7, R=Rz(-.6))
        for j in range(3): CK.glass_cup(S, (-2.4 + j * .3, 1.48, -1.6), cl(st / 1.0 - j * .25), 1.0, 1.0, lt + j)
        img = pdone(S, dof=(2.4, .08))
        return holo(img, S, (p[0] + .3, 3.4, p[2]), pan_big('LESSON', 'KEEP POURING', None, GRN, GRN, 'TIP', YEL, 52), (440, 130), k=st / .25, col=GRN)
    p = (0, 0, .8)   # ending panel
    c = cam(k, ((-1.2, 3.0, 6.8), (0, 2.5, .4), 42), ((-.6, 2.8, 5.8), (0, 2.6, .4), 40))
    S = PS(c, lt, fizz=1)
    guy(S, 'pemberton', (-1.0, 0, .6), .3, P=padd(wave(lt), bounce(lt, 1.5, .3)), expr='laugh', talk=st < 2.0)
    guy(S, 'frank', (1.0, 0, .6), -.3, P=A(st, [(0, REST), (.2, THUMBS)]), expr='happy')
    img = pdone(S)
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 82, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 110, P.w - 30, 152), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 131, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    return holo(img, S, (0, 3.45, .6), pan, (520, 170), k=st / .3, col=YEL)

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
