"""Origin Story ep5 — How was Nutella created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e06')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import sets_v3 as V3
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e06/voice.wav'
TIM = json.load(open('/home/claude/c2e06/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e06/title_words.json'))
TITLE_W = ['HOW', 'WAS', 'RED', 'BULL', 'CREATED?']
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
def ccu(p, k, side=.3, y=2.6, d0=2.3, d1=1.9, pb=2.0, fov=36, ty=.3):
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

# ================================================================== Red Bull: sets, props, helpers
PH.update(chaleo=.4, dietrich=1.7, trucker=2.6, worker6=1.3, analyst1=.7, analyst2=2.0, fan1=.9, fan2=2.2)
CHA = (-.9, 0, .5); DIE = (.9, 0, .5)
def TS(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.TROPIC, shake=shake, lt=lt); V3.thai_street(S, lt, **kw); return S
def tdone(S, dof=None): return done(S, V3.thai_ground(CUR[0]), dof)
def LB(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); V3.tonic_lab(S, lt, **kw); return S
def ldone(S, dof=None): return done(S, V3.lab_floor(), dof)
def AL(c, lt, shake=0.0, **kw):
    S = V3.scene_v3(c, V3.ALPINE, shake=shake, lt=lt); V3.alpine(S, lt, **kw); return S
def adone(S, dof=None): return done(S, V3.alpine_ground(), dof)
def OF(c, lt, shake=0.0, view='alps', **kw):
    S = V3.scene_v3(c, V3.WARM_INT, shake=shake, lt=lt); V3.office80(S, lt, view=view, **kw); return S
def odone(S, dof=None): return done(S, V3.office80_floor(), dof)

def mid(k, p, side=0.0, dist=5.6, h=2.7, fov=40, ty=2.35):
    a = ((p[0] + side - .5, h + .25, p[2] + dist), (p[0], ty - .05, p[2]), fov + 2)
    b = ((p[0] + side + .4, h, p[2] + dist - 1.0), (p[0], ty, p[2]), fov)
    return cam(k, a, b, pb=1.0)
def two(k, dist=7.2, side=0.0, h=2.8, fov=42, z=.5):
    return cam(k, ((side - .8, h + .3, z + dist), (0, 2.3, z), fov + 2), ((side + .6, h, z + dist - 1.2), (0, 2.4, z), fov), pb=1.0)
def wide(k, key, set_):
    p, g, f = V3.CAMS3[set_][key]
    a = ((p[0] - .8, p[1] + .3, p[2] + .8), g, f + 2); b = ((p[0] + .8, p[1], p[2] - .6), g, f)
    return cam(k, a, b, pb=1.0)

def can(S, p, s=1.0, yaw=0.0):
    O = V(*p)
    S.rs.cvx(O, V3._cyl(.068 * s, .17 * s, 10), M('#2a4ab0', .5, .05))
    S.rs.cvx(O + V(0, .17 * s, 0), V3._cyl(.068 * s, .15 * s, 10, .06 * s), M('#c8ccd8', .8, .05))
    S.rs.cvx(O + V(0, .095 * s, 0), V3._cyl(.07 * s, .05 * s, 10), M('#d8283a', .4, .1))
def hold_bottle(S, h, side='r', s=1.5):
    p, R = in_hand(h, side, (0, -.1, .06)); V3.amber_bottle(S, (p[0], p[1] - .2, p[2]), s)
def hold_can(S, h, side='r', s=1.5):
    p, R = in_hand(h, side, (0, -.1, .06)); can(S, (p[0], p[1] - .22, p[2]), s)
def suitcase(S, p, yaw=0.0):
    R = Ry(yaw); P_ = V(*p)
    S.rs.pbox(P_, V(.38, .28, .12), M('#6a3a1e', .3), R)
    S.rs.pbox(P_ + V(0, .31, 0), V(.12, .03, .03), M('#2a1a10', .3), R)
DRINK = pz(armR=(2.3, -.1, 1.9), handR='grab', head=(-.45, 0, 0), torso=(-.12, 0), armL=(.3, .3, .5), lean=(-.05, 0.))
HOLDB = pz(armR=(1.5, .2, 1.1), handR='grab', armL=(.4, .3, .6), head=(-.05, 0, .08))
SHAKE = pz(armR=(1.05, -.05, .35), handR='flat', armL=(.2, .2, .4), twist=.15, lean=(.05, 0.))
STIR = lambda t: pz(armR=(1.0 + .15 * math.sin(t * 6), .1 + .15 * math.cos(t * 6), .9), armL=(.6, .3, 1.2), handR='grab', handL='open', head=(.25, .2 * math.sin(t * 6), 0), torso=(.12, 0), twist=.1 * math.sin(t * 6))
WORLD = ["....######.....########......",
         "..#########...###########....",
         "...#######....############...",
         "....####.......#########.#...",
         ".....###.......######....##..",
         "......##........####......#..",
         "......###........##.....###..",
         ".......#.................#..."]
def world_map(P, x0, y0, cw, k, col=YEL):
    cells = [(c, r) for r, row in enumerate(WORLD) for c, ch in enumerate(row) if ch == '#']
    for j, (c, r) in enumerate(cells):
        on = (j * 7919 % len(cells)) / len(cells) < k
        P.rr((x0 + c * cw, y0 + r * cw, x0 + c * cw + cw - 3, y0 + r * cw + cw - 3), 3, fill=(col + (230,)) if on else (60, 80, 110, 120))

# ================================================================== s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.4, 2.9, 7.6), (0, 2.6, 0), 40), ((-.3, 2.75, 6.4), (0, 2.6, 0), 36), pb=1.0)
    S = TS(c, lt)
    guy(S, 'chaleo', CHA, .25, P=A(lt, [(0, HOLDB), (TITLE_T[4], CHEER)]), expr='excited' if lt > TITLE_T[4] else 'happy')
    guy(S, 'dietrich', DIE, -.25, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3))), (TITLE_T[4], SHOCK)]), expr='shock' if lt > TITLE_T[4] else 'think', mouth=.6 if lt > TITLE_T[4] else 0)
    img = tdone(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 96, 440), ('WAS', WHT, 96, 545), ('RED', (255, 46, 60), 104, 660), ('BULL', (255, 46, 60), 104, 770), ('CREATED?', WHT, 90, 885)]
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
    if lt > TITLE_T[4] + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 6', YEL)], y=.73, k=(lt - TITLE_T[4] - .25) / .3)
    return img

# ================================================================== s01 hook
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'started', 2.2) - .2; t2 = Wd('s01', 'truck', 4.0) - .3
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = wide(k, 'wide', 'thai_street'); S = TS(c, lt)
        h = guy(S, 'trucker', (-.6, 0, .6), .3, P=A(lt, [(0, REST), (.3, HOLDB)]), expr='happy'); hold_bottle(S, h)
        guy(S, 'worker6', (1.0, 0, .3), -.3, P=A(lt, [(0, REST), (.5, THUMBS)]), expr='excited')
        img = tdone(S)
        return holo(img, S, (0, 3.6, .4), pan_big('MOST FAMOUS ENERGY DRINK', 'No.1', 'on planet Earth', RED, WHT, 'WORLD', YEL, 70), (520, 180), k=(lt - .2) / .35, col=RED)
    if i == 1:
        p = (-.6, 0, .6); c = ccu(p, k, .35)
        S = TS(c, lt)
        h = guy(S, 'trucker', p, .3, P=A(st, [(0, HOLDB), (.2, DRINK)]), expr='happy'); hold_bottle(S, h)
        img = tdone(S, dof=(5.0, .06))
        return chips(img, [('A CHEAP TONIC', ORG)], k=st / .3)
    c = cam(k, ((-1.8, 1.2, 6.5), (0, 3.0, 0), 48), ((-.6, 1.0, 5.6), (0, 3.1, 0), 46), pb=1.0)
    S = TS(c, lt)
    h = guy(S, 'trucker', (-.6, 0, .6), .3, P=A(st, [(0, DRINK), (.25, FISTPUMP)]), expr='excited'); hold_bottle(S, h, 'l')
    guy(S, 'worker6', (1.0, 0, .3), -.3, P=A(st, [(0, REST), (.15, CHEER)]), expr='laugh')
    img = tdone(S)
    return chips(img, [('FOR THAI TRUCK DRIVERS', YEL)], k=st / .3)

# ================================================================== s02 Thailand 1976, Chaleo mixes
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'medicine', 1.6) - .2; t2 = Wd('s02', 'mixes', 4.0) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = wide(k, 'shop', 'thai_street'); S = TS(c, lt)
        guy(S, 'worker6', (-1.6, 0, -.6), .5, P=padd(walkp(lt), REST), expr='happy')
        img = tdone(S)
        return holo(img, S, (-1.0, 3.6, -1.5), pan_big('LOCATION', 'THAILAND', 'Bangkok', ORG, WHT, '1976', YEL, 64), (520, 170), k=st / .3, col=ORG)
    if i == 1:
        p = (0, 0, .4); c = mid(k, p, .2)
        S = LB(c, lt)
        guy(S, 'chaleo', p, 0, P=A(st, [(0, REST), (.15, pv(TALK, handR='open'))]), expr='smug', talk=True)
        img = ldone(S)
        return holo(img, S, (0, 3.7, .4), pan_big('MEDICINE MAKER', 'CHALEO', 'Yoovidhya', CYAN, WHT, 'THAILAND', ORG, 64), (500, 170), k=st / .3)
    c = cam(k, ((2.6, 3.2, 5.0), (0, 2.0, -1.6), 46), ((1.6, 2.9, 4.0), (0, 2.1, -1.6), 42), pb=1.0)
    S = LB(c, lt)
    guy(S, 'chaleo', (0, 0, -1.6), 0, P=STIR(lt), expr='excited')
    img = ldone(S, dof=(5.2, .05))
    return chips(img, [('SWEET', YEL), ('SYRUPY', ORG)], k=st / .3)

# ================================================================== s03 sugar caffeine taurine, brown bottle
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'all', 2.4) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.4, 3.2, 5.2), (0, 2.0, -1.6), 46), ((-1.4, 2.9, 4.2), (0, 2.1, -1.6), 42), pb=1.0)
        S = LB(c, lt)
        guy(S, 'chaleo', (.2, 0, -1.6), -.1, P=STIR(lt), expr='think')
        img = ldone(S)
        ks = [Wd('s03', w, d) for w, d in (('sugar', 0.0), ('caffeine', .6), ('taurine', 1.3))]
        def pan(P):
            P.header('THE RECIPE', ORG, 'SECRET', ORG)
            for j, (a, col) in enumerate((('SUGAR', WHT), ('CAFFEINE', YEL), ('TAURINE', CYAN))):
                if st > ks[j] - .1: P.row(58 + j * 40, a, '+', col, ORG)
        return holo(img, S, (0, 3.6, -1.6), pan, (440, 190), k=st / .25, col=ORG)
    p = (0, 0, .4); c = ccu(p, k, -.3)
    S = LB(c, lt)
    h = guy(S, 'chaleo', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(2.0, .2, 1.0), handR='grab', head=(-.1, 0, 0)))]), expr='excited'); hold_bottle(S, h, 'r', 1.8)
    img = ldone(S, dof=(4.6, .06))
    return chips(img, [('LITTLE BROWN BOTTLE', ORG)], k=st / .3)

# ================================================================== s04 truckers love it
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'it', 1.5, 1) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.4, .4); S = TS(c, lt)
        h = guy(S, 'trucker', (-.9, 0, .5), .3, P=padd(A(st, [(0, REST), (.2, pv(CHEER, handR='grab'))]), bounce(lt, 1.6, .3)), expr='laugh'); hold_bottle(S, h)
        h2 = guy(S, 'worker6', (.9, 0, .5), -.3, P=A(st, [(.0, REST), (.4, HOLDB)]), expr='excited'); hold_bottle(S, h2)
        img = tdone(S)
        return holo(img, S, (0, 3.7, .4), pan_rows('FANS', [('TRUCK DRIVERS', 'YES', YEL, RED), ('WORKERS', 'YES', YEL, RED)], RED, 'LOVE', RED), (460, 150), k=st / .3, col=RED)
    p = (-.9, 0, .5); c = ccu(p, k, .3)
    S = TS(c, lt)
    h = guy(S, 'trucker', p, .3, P=padd(A(st, [(0, DRINK), (.3, FISTPUMP)]), bounce(lt, 2.2, .2)), expr='excited'); hold_bottle(S, h, 'l')
    img = tdone(S, dof=(4.6, .06))
    return holo(img, S, (-.9, 3.9, .5), pan_big('AWAKE', 'ALL NIGHT', None, YEL, WHT, '24H', YEL, 58), (460, 140), k=st / .3, col=YEL)

# ================================================================== s05 Krating Daeng = red gaur
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'in', 1.8) - .2; t2 = Wd('s05', 'a', 3.6, 1) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (0, 0, .4); c = mid(k, p, -.2)
        S = LB(c, lt)
        h = guy(S, 'chaleo', p, 0, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='grab'))]), expr='excited'); hold_bottle(S, h, 'r', 1.8)
        img = ldone(S)
        return holo(img, S, (0, 3.9, .4), pan_big('THE NAME', 'KRATING DAENG', None, RED, WHT, 'THAI', ORG, 50), (560, 140), k=st / .25, col=RED)
    if i == 1:
        c = wide(k, 'main', 'tonic_lab'); S = LB(c, lt)
        guy(S, 'chaleo', (-.5, 0, .4), .2, P=A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), expr='smug', talk=True)
        img = ldone(S)
        return holo(img, S, (0, 3.8, .4), pan_rows('TRANSLATION', [('KRATING', 'gaur', WHT, YEL), ('DAENG', 'red', WHT, RED)], CYAN, 'TH > EN', CYAN), (460, 150), k=st / .25)
    c = cam(k, ((-1.0, 1.0, 6.2), (0, 3.2, 0), 48), ((.2, .9, 5.2), (0, 3.3, 0), 46), pb=1.0)
    S = LB(c, lt, shake=.02 * math.exp(-st * 3))
    guy(S, 'chaleo', (0, 0, .4), 0, P=padd(A(st, [(0, REST), (.1, pz(armL=(1.8, .9, .4), armR=(1.8, .9, .4), handL='fist', handR='fist', head=(-.2, 0, 0)))]), bounce(lt, 1.8, .4)), expr='determined')
    img = ldone(S)
    return holo(img, S, (0, 4.0, .4), pan_big('= RED GAUR', 'WILD BULL', 'huge and strong', RED, WHT, '1 TON', YEL, 60), (500, 160), k=st / .25, col=RED)

# ================================================================== s06 1982, Austrian toothpaste salesman lands in Bangkok
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'austrian', 1.8) - .2; t2 = Wd('s06', 'dietrich', 4.5) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = wide(k, 'wide', 'thai_street'); S = TS(c, lt)
        guy(S, 'worker6', (1.6, 0, -1.4), -.4, P=REST, expr='happy')
        img = tdone(S)
        return chips(img, [('1982', YEL), ('BANGKOK', ORG)], k=st / .3)
    if i == 1:
        a, b = (-1.3, 0, .8), (-.1, 0, .6)
        p, mv = walk_in(st, 0, sd * .7, a, b)
        c = two(k, 8.4, -.6); S = TS(c, lt)
        h = guy(S, 'dietrich', p, 1.2 if mv else .2, P=padd(walkp(lt) if mv else REST, pz(armR=(.1, .2, .3))), expr='happy')
        sp, R = in_hand(h, 'r', (0, -.32, 0)); suitcase(S, sp, .2)
        img = tdone(S)
        return holo(img, S, (p[0], 3.8, p[2]), pan_big('JOB', 'TOOTHPASTE', 'salesman from Austria', CYAN, WHT, 'AT', RED, 56), (500, 160), k=st / .3)
    p = (0, 0, .6); c = ccu(p, k, .3)
    S = TS(c, lt)
    guy(S, 'dietrich', p, 0, P=A(st, [(0, REST), (.15, WAVE)]), expr='happy', talk=True)
    img = tdone(S, dof=(4.6, .06))
    return holo(img, S, (0, 3.9, .6), pan_big('MEET', 'DIETRICH', 'Mateschitz', CYAN, WHT, 'AUSTRIA', RED, 64), (500, 160), k=st / .25)

# ================================================================== s07 jet lag destroyed -> tonic -> boom
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'so', 2.4) - .2; t2 = Wd('s07', 'boom', 4.6) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    p = (0, 0, .4)
    if i == 0:
        c = mid(k, p, .3, 5.0)
        S = OF(c, lt, view='night', lamp=.6)
        guy(S, 'dietrich', p, 0, P=padd(SLUMP, pz(head=(.45 + .1 * math.sin(lt * 2), 0, .15))), expr='tired', idle_amp=.4)
        img = odone(S)
        img = (img.astype(np.float32) * np.array([.85, .9, 1.05])).clip(0, 255).astype(np.uint8)
        return holo(img, S, (0, 3.7, .4), pan_big('JET LAG', '0 %', 'energy left', RED, RED, 'ZZZ', CYAN, 70), (460, 160), k=st / .3, col=RED)
    if i == 1:
        c = ccu(p, k, -.3)
        S = OF(c, lt, view='night', lamp=.6)
        h = guy(S, 'dietrich', p, 0, P=A(st, [(0, HOLDB), (.4, DRINK)]), expr='tired'); hold_bottle(S, h)
        img = odone(S, dof=(4.6, .06))
        return chips(img, [('THE LOCAL TONIC', ORG)], k=st / .3)
    c = cam(k, ((0, 1.2, 4.6), (0, 3.0, 0), 50), ((0, 1.1, 5.6), (0, 3.0, 0), 46), pb=1.0)
    S = OF(c, lt, view='night', lamp=1.0, shake=.05 * math.exp(-st * 4))
    h = guy(S, 'dietrich', p, 0, P=padd(A(st, [(0, DRINK), (.05, CHEER)]), jump(st, .05, .7, .6)), expr='excited');
    img = odone(S)
    img = flash(img, .7 * math.exp(-st * 6), (255, 230, 160))
    img = shakexy(img, 14 * math.exp(-st * 6), lt)
    return holo(img, S, (0, 4.1, .4), pan_big('JET LAG', 'GONE!', None, GRN, GRN, '100 %', GRN, 74), (440, 140), k=st / .15, col=GRN)

# ================================================================== s08 crazy idea: the whole world
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'sell', 1.6) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    p = (0, 0, .5)
    if i == 0:
        c = ccu(p, k, .3)
        S = OF(c, lt)
        guy(S, 'dietrich', p, 0, P=A(st, [(0, REST), (.1, THINK)]), expr='think')
        img = odone(S, dof=(4.6, .06))
        return chips(img, [('CRAZY IDEA', YEL)], k=st / .3)
    c = cam(k, ((-1.6, 2.9, 6.4), (0, 2.6, -.5), 44), ((.8, 2.7, 5.6), (0, 2.7, -.5), 40), pb=1.0)
    S = OF(c, lt)
    guy(S, 'dietrich', p, .1, P=padd(A(st, [(0, THINK), (.1, pz(armL=(2.6, .9, .3), armR=(2.6, .9, .3), handL='open', handR='open', head=(-.25, 0, 0)))]), bounce(lt, 1.4, .3)), expr='excited', talk=True)
    img = odone(S)
    def pan(P):
        P.header('THE PLAN', YEL, 'WORLD', YEL)
        world_map(P, 30, 56, 15.5, eout(st / 1.2))
    return holo(img, S, (0, 3.9, .5), pan, (520, 200), k=st / .25, col=YEL)

# ================================================================== s09 teams up, $500k each, 1984 born
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'they', 1.4) - .2; t2 = Wd('s09', 'and', 4.6) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 6.8, 0); S = LB(c, lt)
        guy(S, 'chaleo', (-.55, 0, .5), .9, P=A(st, [(0, REST), (.2, SHAKE)]), expr='happy')
        guy(S, 'dietrich', (.55, 0, .5), -.9, P=A(st, [(0, REST), (.2, SHAKE)]), expr='happy')
        img = ldone(S)
        return holo(img, S, (0, 3.8, .5), pan_big('PARTNERS', 'TEAM UP', None, CYAN, WHT, 'TH + AT', YEL, 62), (460, 130), k=st / .3)
    if i == 1:
        c = cam(k, ((-1.4, 2.9, 7.4), (0, 2.4, .5), 42), ((1.0, 2.7, 6.6), (0, 2.5, .5), 40), pb=1.0)
        S = LB(c, lt)
        guy(S, 'chaleo', (-.9, 0, .5), .3, P=A(st, [(0, REST), (.2, THUMBS)]), expr='smug')
        guy(S, 'dietrich', (.9, 0, .5), -.3, P=A(st, [(0, REST), (.4, THUMBS)]), expr='smug')
        img = ldone(S)
        def pan(P):
            P.header('INVESTMENT', GRN, 'EACH', GRN)
            P.big(P.w / 2, 100, '$' + counter(0, 500000, st, 1.2), 60, GRN)
        return holo(img, S, (0, 3.8, .5), pan, (480, 150), k=st / .25, col=GRN)
    c = cam(k, ((0, 1.2, 7.0), (0, 3.0, 0), 50), ((0, 1.0, 5.8), (0, 3.2, 0), 48), pb=1.0)
    S = LB(c, lt, shake=.03 * math.exp(-st * 4))
    guy(S, 'chaleo', (-.9, 0, .5), .3, P=padd(A(st, [(0, REST), (.1, CHEER)]), jump(st, .1, .7, .4)), expr='laugh')
    guy(S, 'dietrich', (.9, 0, .5), -.3, P=padd(A(st, [(0, REST), (.15, CHEER)]), jump(st, .15, .7, .4)), expr='excited')
    img = ldone(S)
    img = flash(img, .5 * math.exp(-st * 7))
    return holo(img, S, (0, 4.0, .5), pan_big('BORN', 'RED BULL', None, RED, WHT, '1984', YEL, 76), (480, 140), k=st / .2, col=RED)

# ================================================================== s10 recipe for Europe
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'less', 2.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((2.4, 3.1, 5.0), (0, 2.0, -1.6), 46), ((1.5, 2.8, 4.0), (0, 2.1, -1.6), 42), pb=1.0); S = LB(c, lt)
        guy(S, 'dietrich', (.3, 0, -1.6), -.2, P=STIR(lt), expr='determined')
        img = ldone(S, dof=(5.2, .05))
        return chips(img, [('NEW RECIPE', CYAN), ('FOR EUROPE', YEL)], k=st / .3)
    p = (0, 0, .4); c = mid(k, p, .2, 6.4, h=3.2, ty=3.5)
    S = LB(c, lt)
    h = guy(S, 'dietrich', p, 0, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='grab'))]), expr='excited'); hold_can(S, h, 'r', 1.8)
    img = ldone(S)
    ks = [Wd('s10', w, d) for w, d in (('less', 0.0), ('bubbles', .8), ('skinny', 1.6))]
    def pan(P):
        P.header('EUROPE VERSION', CYAN, 'v2', CYAN)
        for j, (a, col) in enumerate((('LESS SWEET', WHT), ('BUBBLES', CYAN), ('SKINNY CAN', YEL))):
            if st > ks[j] - t1 - .1: P.row(58 + j * 40, a, 'OK', col, GRN)
    return holo(img, S, (0, 5.1, .4), pan, (460, 190), k=st / .25)

# ================================================================== s11 market research hates it
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'people', 2.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = wide(k, 'main', 'office80'); S = OF(c, lt)
        guy(S, 'analyst1', (-.9, 0, .4), .3, P=A(st, [(0, REST), (.3, HOLDB)]), expr='sceptic')
        guy(S, 'analyst2', (.9, 0, .4), -.3, P=A(st, [(0, REST), (.5, ARMS_CROSSED)]), expr='sceptic')
        img = odone(S)
        return holo(img, S, (0, 3.8, .4), pan_big('MARKET RESEARCH', 'RESULTS', 'are in...', CYAN, WHT, 'TEST', ORG, 62), (480, 160), k=st / .3)
    c = two(k, 6.6, -.3); S = OF(c, lt)
    guy(S, 'analyst1', (-.9, 0, .4), .3, P=A(st, [(0, REST), (.2, pz(armR=(1.1, .25, 1.35), handR='thumbs', wristR=(0., 2.8)))]), expr='angry')
    guy(S, 'analyst2', (.9, 0, .4), -.3, P=A(st, [(0, ARMS_CROSSED), (1.0, FACEPALM)]), expr='angry')
    img = odone(S)
    ks = [Wd('s11', w, d, n) for w, d, n in (('taste', 0.0, 0), ('name', .8, 0), ('logo', 1.6, 0))]
    def pan(P):
        P.header('PEOPLE HATE...', RED, 'FAIL', RED)
        for j, a in enumerate(('THE TASTE', 'THE NAME', 'THE LOGO')):
            if st > ks[j] - t1 - .1:
                P.row(58 + j * 40, a, '', WHT)
                xmark(P, P.w - 50, 72 + j * 40, 11, RED, (st - ks[j] + t1 + .1) / .3)
    return holo(img, S, (0, 3.8, .4), pan, (460, 190), k=st / .25, col=RED)

# ================================================================== s12 total flop
@shot('s12')
def s12(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = st / sd
    p = (.9, 0, .4); c = ccu(p, k, -.3)
    S = OF(c, lt)
    guy(S, 'analyst2', p, -.3, P=A(st, [(0, REST), (.2, pz(armR=(1.1, .25, 1.35), handR='thumbs', wristR=(0., 2.8), head=(.1, 0, .1)))]), expr='smug', talk=True)
    img = odone(S, dof=(4.6, .06))
    img = shakexy(img, 8 * math.exp(-max(0, st - .6) * 5) if st > .6 else 0, lt)
    return holo(img, S, (.9, 3.9, .4), pan_big('EXPERTS SAY', 'TOTAL FLOP', None, RED, RED, '0/10', RED, 62), (500, 130), k=(st - .3) / .2, col=RED)

# ================================================================== s13 launches anyway, Austria 1987
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'austria', 1.6) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        p = (0, 0, .6); c = cam(k, ((-.8, 1.1, 4.6), (0, 3.0, .6), 50), ((.4, 1.0, 4.0), (0, 3.1, .6), 48), pb=1.0)
        S = AL(c, lt)
        h = guy(S, 'dietrich', p, 0, P=A(st, [(0, HANDS_HIPS), (.3, pv(HOLD_UP, handR='grab'))]), expr='determined'); hold_can(S, h, 'r', 1.6)
        img = adone(S)
        return chips(img, [('LAUNCH IT ANYWAY', GRN)], k=st / .3)
    c = wide(k, 'wide', 'alpine'); S = AL(c, lt)
    guy(S, 'dietrich', (0, 0, .6), 0, P=padd(A(st, [(0, REST), (.2, CHEER)]), bounce(lt, 1.5, .3)), expr='excited')
    img = adone(S)
    return holo(img, S, (0, 4.0, .6), pan_big('LAUNCH', 'AUSTRIA', None, RED, WHT, '1987', YEL, 70), (460, 130), k=st / .25, col=RED)

# ================================================================== s14 free cans, parties, extreme sports, wings
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'extreme', 1.8) - .2; t2 = Wd('s14', 'red', 3.6) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.0, .3); S = AL(c, lt)
        h = guy(S, 'dietrich', (-.9, 0, .6), .4, P=A(st, [(0, REST), (.15, pz(armR=(1.4, .3, .3), handR='grab', armL=(.3, .3, .5), lean=(.08, 0.)))]), expr='happy'); hold_can(S, h)
        h2 = guy(S, 'fan1', (.9, 0, .6), -.4, P=A(st, [(0, REST), (.45, pz(armL=(1.4, -.3, .3), handL='grab'))]), expr='excited'); hold_can(S, h2, 'l')
        img = adone(S)
        return holo(img, S, (0, 3.8, .6), pan_big('MARKETING', 'FREE CANS', 'at parties', GRN, WHT, 'FREE', GRN, 62), (480, 150), k=st / .25, col=GRN)
    if i == 1:
        c = cam(k, ((-2.0, .9, 5.6), (0, 3.4, 0), 52), ((-1.0, .8, 4.6), (0, 3.6, 0), 50), pb=1.0)
        S = AL(c, lt)
        guy(S, 'fan1', (-.8, 0, .4), .2, P=padd(CHEER, jump(st % .9, 0, .9, 1.1)), expr='excited')
        guy(S, 'fan2', (.9, 0, .2), -.2, P=padd(FISTPUMP, jump((st + .45) % .9, 0, .9, .9)), expr='laugh')
        img = adone(S)
        return chips(img, [('EXTREME SPORTS', ORG), ('PARTIES', PINK)], k=st / .3)
    c = cam(k, ((0, 2.0, 7.4), (0, 3.4, .4), 46), ((0, 1.6, 6.2), (0, 3.8, .4), 44), pb=1.0)
    S = AL(c, lt)
    guy(S, 'dietrich', (-1.0, 0, .5), .3, P=padd(CHEER, jump(st, .1, .9, 1.3)), expr='excited')
    guy(S, 'fan1', (0, 0, .3), 0, P=padd(CHEER, jump(st, .2, .9, 1.5)), expr='laugh')
    guy(S, 'fan2', (1.0, 0, .5), -.3, P=padd(CHEER, jump(st, .3, .9, 1.2)), expr='excited')
    img = adone(S)
    img = flash(img, .35 * math.exp(-st * 6))
    return holo(img, S, (0, 4.2, .4), pan_big('SLOGAN', 'GIVES YOU WINGS', None, YEL, WHT, 'GO', YEL, 46), (580, 130), k=st / .2, col=YEL)

# ================================================================== s15 it works: Hungary, Germany, UK, America
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'red', 1.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        p = (0, 0, .5); c = ccu(p, k, .3)
        S = OF(c, lt)
        guy(S, 'dietrich', p, 0, P=A(st, [(0, REST), (.1, FISTPUMP)]), expr='excited')
        img = odone(S, dof=(4.6, .06))
        return chips(img, [('IT WORKS!', GRN)], k=st / .25)
    c = cam(k, ((-1.6, 2.9, 6.6), (0, 2.6, -.5), 44), ((.8, 2.7, 5.8), (0, 2.7, -.5), 40), pb=1.0)
    S = OF(c, lt)
    guy(S, 'dietrich', (0, 0, .5), .1, P=padd(A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), bounce(lt, 1.4, .2)), expr='smug', talk=True)
    img = odone(S)
    ks = [Wd('s15', w, d) for w, d in (('hungary', .4), ('germany', 1.2), ('uk', 2.0), ('america', 2.9))]
    def pan(P):
        P.header('RED BULL FLIES TO', CYAN, 'MAP', CYAN)
        world_map(P, 30, 56, 15.5, cl((st - ks[0] + t1) / 4.0) * .9 + .05, RED)
        x = 40
        for j, a in enumerate(('HUNGARY', 'GERMANY', 'UK', 'USA')):
            if st > ks[j] - t1 - .1:
                P.text(x, 200, a, 18, YEL, 'lm'); x += P.tlen(a, 18) + 22
    return holo(img, S, (0, 3.9, .5), pan, (520, 220), k=st / .25)

# ================================================================== s16 12 billion cans a year
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'cans', 2.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = wide(k, 'main', 'thai_street'); S = TS(c, lt)
        for j in range(5):
            h = guy(S, ['trucker', 'worker6', 'fan1', 'fan2', 'analyst1'][j], (-2.2 + j * 1.1, 0, .4 - .4 * (j % 2)), (-.3 + .15 * j), P=A(st, [(0, REST), (.1 + .1 * j, pv(HOLD_UP, handR='grab'))]), expr='happy')
            hold_can(S, h)
        img = tdone(S)
        def pan(P):
            P.header('CANS SOLD EVERY YEAR', YEL, 'TODAY', YEL)
            P.big(P.w / 2, 104, counter(0, 12, st, 1.4, '{:.0f}') + ' BILLION', 54, WHT)
        return holo(img, S, (0, 3.9, 0), pan, (520, 150), k=st / .25, col=YEL)
    c = cam(k, ((0, 1.0, 5.0), (0, 2.6, 0), 52), ((0, 1.6, 7.0), (0, 2.8, 0), 50), pb=1.0)
    S = TS(c, lt)
    for j in range(3):
        guy(S, ['dietrich', 'chaleo', 'fan1'][j], (-1.2 + j * 1.2, 0, .4), 0, P=padd(CHEER, bounce(lt, 1.8, .4, j)), expr='excited')
    for j in range(14):
        x = -2.4 + (j % 7) * .8; z = -2.6 - (j // 7) * .6
        can(S, (x, 0, z), 3.0)
    img = tdone(S)
    return chips(img, [('MORE THAN 12 BILLION', YEL)], k=st / .3)

# ================================================================== s17 ending + CTA
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'gave', 2.6) - .3; t2 = Wd('s17', 'what', 4.4) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.0, -.3); S = TS(c, lt)
        h = guy(S, 'trucker', (-.9, 0, .5), .3, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='grab'))]), expr='happy'); hold_bottle(S, h)
        guy(S, 'dietrich', (.9, 0, .5), -.3, P=padd(SLUMP, pz(head=(.4, 0, .1))), expr='tired')
        img = tdone(S)
        return holo(img, S, (0, 3.8, .5), pan_rows('THE RECIPE', [('TRUCKER TONIC', '+', WHT, YEL), ('1 TERRIBLE JET LAG', '=', WHT, YEL)], ORG, 'SUCCESS', ORG), (480, 150), k=st / .25, col=ORG)
    if i == 1:
        c = cam(k, ((0, 1.4, 6.6), (0, 3.0, .4), 48), ((0, 1.2, 5.6), (0, 3.2, .4), 46), pb=1.0)
        S = TS(c, lt)
        h = guy(S, 'chaleo', (-.9, 0, .5), .3, P=A(st, [(0, REST), (.1, CHEER)]), expr='laugh');
        h = guy(S, 'dietrich', (.9, 0, .5), -.3, P=A(st, [(0, REST), (.1, pv(HOLD_UP, handR='grab'))]), expr='excited'); hold_can(S, h, 'r', 1.8)
        img = tdone(S)
        return holo(img, S, (0, 4.0, .5), pan_big('THE RESULT', 'RED BULL', None, RED, WHT, 'WINGS', YEL, 74), (460, 130), k=st / .2, col=RED)
    c = cam(k, ((-1.2, 3.1, 9.2), (0, 2.6, .4), 42), ((-.6, 2.9, 8.2), (0, 2.7, .4), 40), pb=1.0)
    S = TS(c, lt)
    guy(S, 'chaleo', (-1.0, 0, .6), .3, P=padd(wave(lt), bounce(lt, 1.5, .3)), expr='laugh', talk=st < 2.0)
    guy(S, 'dietrich', (1.0, 0, .6), -.3, P=A(st, [(0, REST), (.2, THUMBS)]), expr='happy')
    img = tdone(S)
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

