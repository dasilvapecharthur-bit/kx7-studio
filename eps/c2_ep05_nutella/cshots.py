"""Origin Story ep5 — How was Nutella created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e05')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import coke_sets as CK
import mcd_sets as MD
import nut_sets as NT
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e05/voice.wav'
TIM = json.load(open('/home/claude/c2e05/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e05/title_words.json'))
TITLE_W = ['HOW', 'WAS', 'NUTELLA', 'CREATED?']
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



# ================================================================== McDonald's story: helpers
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
def BS(c, lt, shake=0.0, **kw):
    S = NT.scene5(c, SX.WARM_INT, shake=shake, lt=lt); NT.bakery(S, lt, **kw); return S
def bdone(S, dof=None): return done(S, NT.bakery_g(), dof)
def OR(c, lt, shake=0.0, **kw):
    S = NT.scene5(c, NT.DUSK, shake=shake, lt=lt); NT.orchard(S, lt, **kw); return S
def odone(S, dof=None): return done(S, NT.orchard_g(), dof)
def PZ(c, lt, shake=0.0, **kw):
    S = NT.scene5(c, NT.DUSK, shake=shake, lt=lt); NT.piazza(S, lt, **kw); return S
def pdone(S, dof=None): return done(S, CK.street_g(CUR[0]), dof)
def FS(c, lt, shake=0.0, **kw):
    S = NT.scene5(c, NT.HALL, shake=shake, lt=lt); NT.factory(S, lt, **kw); return S
def fdone(S, dof=None): return done(S, NT.factory_g(), dof)
def HS(c, lt, shake=0.0, **kw):
    S = NT.scene5(c, SX.WARM_INT, shake=shake, lt=lt); NT.home(S, lt, **kw); return S
def hdone(S, dof=None): return done(S, NT.home_g(), dof)
def hold_jar(S, h, side='r', s=1.4):
    p, R = in_hand(h, side, (0, -.12, .08)); NT.jar(S, (p[0], p[1] - .22, p[2]), s)
def hold_loaf(S, h, side='r', s=1.0):
    p, R = in_hand(h, side, (0, -.1, .05)); NT.loaf(S, (p[0], p[1] - .12, p[2]), s, .3)
def hold_slice(S, h, side='r', s=1.6):
    p, R = in_hand(h, side, (0, -.1, .06)); NT.slice_(S, (p[0], p[1] - .06, p[2]), s, .2)
def chalkp(t):
    s = math.sin(t * 5)
    return pz(armR=(1.1 + .2 * s, .3 * s, .3), handR='grab', armL=(.5, .4, .8), handL='flat', torso=(.75, .05), head=(.45, .1 * s, 0), legL=(-.9, -1.3), legR=(-.5, -1.0), bob=-.55, lean=(.1, 0.))
def flip(t):
    s = max(0, math.sin(t * 6))
    return pz(armR=(1.2 + .5 * s, -.1, .5 + .4 * s), handR='flat', wristR=(-.6 * s, 0.), armL=(.6, .3, 1.0), handL='open', head=(.25, 0, 0), torso=(.12, 0), twist=.1 * s)

# ================================================================== s00 title: word-by-word slams
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.4, 2.9, 5.2), (0, 2.7, 0), 40), ((-.3, 2.75, 4.2), (0, 2.7, 0), 36), pb=1.5)
    S = NT.scene5(c, SX.WARM_INT, lt=lt)
    NT.bakery(S, lt, loaf_n=3, jars=4)
    guy(S, 'pietro', (-.8, 0, .4), .2, P=A(lt, [(0, REST), (TITLE_T[3], CHEER)]), expr='excited' if lt > TITLE_T[3] else 'happy')
    guy(S, 'giovanni', (.8, 0, .4), -.2, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3), head=(-.1, 0, 0))), (TITLE_T[3], SHOCK)]), expr='shock' if lt > TITLE_T[3] else 'think', mouth=.6 if lt > TITLE_T[3] else 0)
    img = done(S, NT.bakery_g())
    img = (img.astype(np.float32) * .42).astype(np.uint8)   # dark backdrop
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 96, 455), ('WAS', WHT, 96, 560), ('NUTELLA', (255, 46, 60), 100, 685), ('CREATED?', WHT, 92, 815)]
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
    if lt > TITLE_T[3] + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 5', YEL)], y=.73, k=(lt - TITLE_T[3] - .25) / .3)
    return img


def stir(t):
    s = math.sin(t * 6); c_ = math.cos(t * 6)
    return pz(armR=(1.0 + .15 * s, .1 + .15 * c_, .9), armL=(.6, .3, 1.2), handR='grab', handL='open', head=(.25, .2 * s, 0), torso=(.12, 0), twist=.1 * s, lean=(.05, 0.))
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

PH.update(pietro=.4, giovanni=1.7, michele=2.6, kidA=1.3, kidB=.7, farmer=2.0, mom5=2.2, worker5=.9)
PIE = (-.9, 0, .5); GIO = (.9, 0, .5)

# ================================================================== s01 hook: invented because the world ran out of chocolate
@shot('s01')
def s01(u, lt, Tn):
    tm = Wd('s01', 'invented', 2.0) - .2; tc = Wd('s01', 'chocolate', 4.3) - .3
    i, st, sd = sub(lt, [0, tm, tc]); k = st / sd
    if i == 0:   # breakfast: kid happily eating toast with the spread, crane down
        c = cam(k, ((2.5, 6.5, 10.0), (0, 1.8, -1.2), 46), ((.8, 3.6, 6.8), (0, 2.0, -.8), 42), pb=1.0)
        S = HS(c, lt)
        h = guy(S, 'kidA', (-.7, 0, .0), .3, P=A(lt, [(0, REST), (.3, pz(armR=(1.9, .2, .9), handR='grab', armL=(.6, .4, 1.2), handL='open', lean=(-.04, 0.)))]), expr='excited')
        hold_slice(S, h, 'r', 1.8)
        guy(S, 'kidB', (.9, 0, .1), -.3, P=A(lt, [(0, REST), (.5, THUMBS)]), expr='laugh')
        img = hdone(S)
        return holo(img, S, (0, 3.5, 0), pan_big('MOST LOVED SPREAD', 'NUTELLA', 'on planet Earth', ORG, WHT, 'No.1', YEL, 62), (540, 190), k=(lt - .3) / .35, col=ORG)
    if i == 1:   # "invented": Pietro lightbulb
        p = (-.2, 0, .5); c = ccu(p, k, -.3)
        S = BS(c, lt, loaf_n=2)
        guy(S, 'pietro', p, .1, P=A(st, [(0, REST), (.1, pz(armR=(2.0, .1, .5), handR='point', armL=(.5, .4, 1.2), head=(-.1, .1, .05), twist=-.1))]), expr='excited', talk=True)
        img = bdone(S)
        def pan(P):
            P.header('INVENTED BY', YEL, 'BAKER', YEL)
            P.big(P.w / 2, 98, 'A BAKER', 58, WHT)
        return holo(img, S, (p[0], 3.5, p[2]), pan, (440, 150), k=st / .25, col=YEL)
    # empty cocoa shelf, tracking toward it
    c = cam(k, ((-1.0, 3.8, 6.4), (-4.0, 4.4, -3.0), 44), ((-3.0, 4.2, 4.2), (-4.6, 4.6, -3.2), 40), pb=1.0)
    S = BS(c, lt)
    guy(S, 'pietro', (-3.0, 0, .2), .5, P=A(st, [(0, REST), (.2, pv(SHRUG, head=(.1, .2, .15)))]), expr='sad', look=(-.5, .5))
    img = bdone(S)
    return holo(img, S, (-4.6, 6.0, -3.5), pan_big('COCOA SHELF', 'EMPTY', 'no chocolate anywhere', RED, RED, 'NONE', RED, 74), (480, 170), k=st / .25, col=RED)

# ================================================================== s02 Alba 1946, war over, baker Pietro Ferrero
@shot('s02')
def s02(u, lt, Tn):
    tp = Wd('s02', 'war', 2.8) - .2; tb = Wd('s02', 'baker', 4.4) - .3
    i, st, sd = sub(lt, [0, tp, tb]); k = st / sd
    if i == 0:   # post-war street, crane
        c = cam(k, ((-1.5, 6.5, 12), (0, 3.6, -4), 46), ((.6, 3.4, 9.5), (0, 3.0, -3), 44), pb=1.0)
        S = PZ(c, lt, cars=1)
        guy(S, 'mom5', (-2.0, 0, 1.0), PI / 2 - .2, P=walkp(lt * .9), expr='sad')
        img = pdone(S, dof=(10, .06))
        img = holo(img, S, None, pan_big('ALBA, ITALY', '1946', 'one year after the war', CYAN, WHT, 'YEAR', YEL, 96), (520, 220), k=st / .3, top=250)
        return chips(img, [('1946', YEL)], k=st / .3)
    if i == 1:   # war is over: people hugging in the street, relief
        c = cam(k, ((-.6, 3.0, 6.4), (0, 2.5, .4), 40), ((.4, 2.8, 5.4), (0, 2.6, .4), 37))
        S = PZ(c, lt)
        guy(S, 'farmer', (-1.0, 0, .5), .3, P=A(st, [(0, REST), (.1, CHEER)]), expr='happy')
        guy(S, 'mom5', (1.0, 0, .5), -.3, P=padd(A(st, [(0, REST), (.2, pv(WAVE))]), bounce(lt, 1.5, .4)), expr='laugh')
        img = pdone(S)
        return chips(img, [('THE WAR IS OVER', GRN)], k=st / .3)
    # profile of Pietro
    p = (.1, 0, .5); c = ccu(p, k, .4)
    S = BS(c, lt)
    guy(S, 'pietro', p, .15, P=A(st, [(0, REST), (.12, pv(THUMBS, handR='thumbs', armL=(.3, .35, 1.0), lean=(-.04, .03)))]), expr='smug', talk=True)
    img = bdone(S)
    def pan(P):
        P.header('PROFILE', YEL, 'BAKER', YEL)
        P.rr((20, 52, 92, 124), 10, fill=YEL + (60,), ol=YEL + (255,), wd=1.6)
        P.text(56, 88, 'PF', 30, WHT, 'mm', 'black')
        P.text(108, 72, 'PIETRO FERRERO', 24, WHT, 'lm', 'xb')
        P.text(108, 102, 'Baker  •  Alba, Italy', 14, (190, 210, 240), 'lm', 'semi')
        P.wave(108, 124, P.w - 30, 6, YEL, 2, 0.0, dots=True)
    return holo(img, S, (p[0], 3.4, p[2]), pan, (540, 150), k=st / .3, col=YEL)

# ================================================================== s03 cocoa rare and expensive
@shot('s03')
def s03(u, lt, Tn):
    tr = Wd('s03', 'rare', 2.0) - .2; tc = Wd('s03', 'chocolate', 4.0) - .3
    i, st, sd = sub(lt, [0, tr, tc]); k = st / sd
    if i == 0:   # tin of cocoa on a pedestal, Pietro stares
        c = cam(k, ((.8, 2.8, 4.8), (-.8, 2.0, .2), 42), ((.2, 2.6, 4.0), (-.9, 2.0, .2), 38), pb=1.0)
        S = BS(c, lt)
        NT.cocoa_tin(S, (-.9, 1.47, -1.6), 2.2)
        guy(S, 'pietro', (-.1, 0, .6), -.35, P=A(st, [(0, REST), (.2, pz(head=(.15, -.2, .1), armR=(.7, .3, 1.4), handR='open', shrug=(.2, .3)))]), expr='sceptic', look=(-.6, .2))
        img = bdone(S, dof=(4.5, .06))
        return holo(img, S, (-.9, 3.6, -1.2), pan_big('COCOA', 'SUPER RARE', 'after the war', ORG, ORG, 'RARE', RED, 52), (480, 170), k=st / .25, col=ORG)
    if i == 1:   # price tag explodes
        p = (-.5, 0, .5); c = ccu(p, k, .35, d0=2.2, d1=1.8)
        S = BS(c, lt, shake=2 * math.exp(-st * 4))
        guy(S, 'pietro', p, .1, P=A(st, [(0, REST), (.05, SHOCK)]), expr='shock', mouth=.7)
        img = bdone(S)
        def pan(P):
            P.header('PRICE OF COCOA', RED, 'UP!', RED)
            v = lerp(1, 9, eout(cl(st / .8)))
            P.big(P.w / 2 - 50, 98, '$' * 1 + '%.0f' % (v * 10), 64, RED)
            P.text(P.w / 2 + 70, 100, '▲▲▲', 36, RED, 'lm', 'black')
        return holo(img, S, (p[0], 3.5, p[2]), pan, (460, 160), k=st / .15, col=RED)
    # almost impossible to find: empty hands, grey look, shrug
    p = (0, 0, .6); c = cam(k, ((-.5, 2.8, 5.4), (0, 2.4, .5), 40), ((.5, 2.7, 4.6), (0, 2.45, .5), 36))
    S = BS(c, lt)
    guy(S, 'pietro', p, 0, P=A(st, [(0, REST), (.2, pv(SHRUG, armL=(1.2, .6, .5), armR=(1.2, -.6, .5), handL='open', handR='open', head=(.1, 0, .2)))]), expr='tired')
    img = bdone(S)
    def pan(P):
        P.header('CHOCOLATE', RED, 'NOT FOUND', RED)
        P.big(P.w / 2, 98, 'ERROR 404', 54, RED)
    return holo(img, S, (0, 3.5, .6), pan, (420, 150), k=st / .2, col=RED)

# ================================================================== s04 look around: hazelnuts everywhere
@shot('s04')
def s04(u, lt, Tn):
    tl = Wd('s04', 'look', 0.5) - .1; th = Wd('s04', 'hazelnuts', 2.4) - .3; tp = Wd('s04', 'piles', 3.9) - .3
    i, st, sd = sub(lt, [0, th, tp]); k = st / sd
    if i == 0:   # lightbulb: Pietro looks around, window
        p = (0, 0, .6); c = ccu(p, k, -.4, d0=2.6, d1=2.0)
        S = BS(c, lt, loaf_n=0)
        guy(S, 'pietro', p, .0, P=A(st, [(0, REST), (.15, pz(head=(-.05, .6, .05), armL=(.9, .4, 1.4), handL='open')), (.9, pz(head=(-.05, -.5, .05), armL=(.9, .4, 1.4), handL='open'))]), expr='think', look=(.5, 0))
        img = bdone(S)
        return chips(img, [('LOOK AROUND!', YEL)], k=st / .2)
    if i == 1:   # orchard wide, crane
        c = cam(k, ((2.0, 7.0, 11), (0, 2.5, -5), 46), ((.5, 3.6, 7.5), (0, 2.8, -3), 44), pb=1.0)
        S = OR(c, lt)
        guy(S, 'farmer', (-2.0, 0, 1.2), .6, P=A(st, [(0, REST), (.2, pv(WAVE))]), expr='happy')
        guy(S, 'pietro', (1.0, 0, 1.4), -.4, P=A(st, [(0, REST), (.2, pv(POINT, handR='point'))]), expr='excited')
        img = odone(S, dof=(8, .06))
        return chips(img, [('HAZELNUT COUNTRY', GRN), ('PIEDMONT', CYAN)], k=st / .3)
    # piles and piles: low close angle at sacks of nuts
    c = cam(k, ((1.6, 1.4, 4.2), (-.6, 1.2, -.5), 44), ((1.0, 1.9, 3.4), (-.6, 1.3, -.6), 40), pb=1.0)
    S = OR(c, lt)
    NT.nut_pile(S, (-.4, 0, -.4), 1.1, 90, 7)
    guy(S, 'pietro', (1.2, 0, .5), -.8, P=A(st, [(0, REST), (.2, pz(armL=(1.8, .4, .8), armR=(1.8, -.4, .8), handL='open', handR='open', lean=(.08, 0.)))]), expr='laugh')
    img = odone(S, dof=(3.5, .08))
    n = int(eout(cl(st / sd)) * 999)
    return holo(img, S, (-.4, 3.0, -.4), pan_big('HAZELNUTS', '{:,}'.format(n), 'and counting...', GRN, GRN, 'FREE', YEL, 70), (460, 180), k=st / .25, col=GRN)

# ================================================================== s05 roast, grind, sugar, cocoa
@shot('s05')
def s05(u, lt, Tn):
    tg = Wd('s05', 'grinds', 2.3) - .2; tm = Wd('s05', 'mixes', 3.8) - .2
    i, st, sd = sub(lt, [0, tg, tm]); k = st / sd
    if i == 0:   # roast nuts at the brick oven
        c = cam(k, ((3.0, 2.8, 5.8), (2.6, 2.0, -1.5), 44), ((2.2, 2.7, 5.0), (2.6, 2.1, -1.6), 40), pb=1.0)
        S = BS(c, lt)
        guy(S, 'pietro', (2.0, 0, -.6), .5, P=A(st, [(0, REST), (.1, pz(armR=(1.4, -.1, .8), handR='grab', armL=(1.2, .2, .9), handL='grab', head=(.2, .3, 0), torso=(.12, 0)))]), expr='determined')
        img = bdone(S)
        return chips(img, [('1. ROAST', ORG)], k=st / .3)
    if i == 1:   # grinder cranks
        c = cam(k, ((.6, 2.7, 4.0), (1.4, 2.0, -1.8), 42), ((1.2, 2.6, 3.2), (1.4, 2.1, -1.9), 38), pb=1.0)
        S = BS(c, lt)
        guy(S, 'pietro', (.5, 0, -.5), .7, P=padd(pz(armR=(1.3, .1 + .2 * math.sin(lt * 6), .7), handR='grab', armL=(.9, .3, 1.2), handL='open', head=(.25, .2, 0), torso=(.1, 0)), dict(bob=.015 * math.sin(lt * 12))), expr='excited', talk=False)
        img = bdone(S, dof=(3.2, .08))
        return chips(img, [('2. GRIND', ORG)], k=st / .3)
    # sugar + a little cocoa into a bowl, stirring
    p = (-.2, 0, .3); c = ccu(p, k, .35, d0=2.5, d1=2.0)
    S = BS(c, lt, paste=min(1, st))
    guy(S, 'pietro', p, .1, P=stir(lt), expr='happy')
    img = bdone(S)
    def pan(P):
        P.header('RECIPE', YEL, '3 / 3', YEL)
        P.row(54, 'HAZELNUTS', 'ground', WHT, ORG)
        P.row(92, 'SUGAR', 'sweet', WHT, YEL)
        P.row(130, 'COCOA', 'just a little', WHT, RED)
    return holo(img, S, (p[0], 3.4, p[2]), pan, (520, 180), k=st / .25, col=YEL)

# ================================================================== s06 sweet creamy paste: Giandujot
@shot('s06')
def s06(u, lt, Tn):
    tc = Wd('s06', 'creamy', 1.8) - .2; tg = Wd('s06', 'calls', 3.6) - .2
    i, st, sd = sub(lt, [0, tc, tg]); k = st / sd
    if i == 0:   # result: tasting a spoon
        p = (-.3, 0, .5); c = ccu(p, k, -.3)
        S = BS(c, lt)
        guy(S, 'pietro', p, .1, P=A(st, [(0, REST), (.1, pz(armR=(1.9, .2, .6), handR='grab', armL=(.5, .4, 1.3), head=(-.1, 0, 0))), (.8, pz(armR=(2.1, .1, .3), handR='grab', head=(-.2, 0, .1)))]), expr='love' if st > .9 else 'happy')
        img = bdone(S)
        return holo(img, S, (p[0], 3.5, p[2]), pan_big('THE RESULT', 'SWEET', 'creamy hazelnut paste', ORG, ORG, 'YUM', YEL, 70), (480, 170), k=st / .25, col=ORG)
    if i == 1:   # creamy close insert: paste pouring
        c = cam(k, ((.0, 2.6, 3.4), (-.6, 1.7, -1.8), 40), ((-.3, 2.3, 3.0), (-.6, 1.6, -1.8), 36), pb=1.0)
        S = BS(c, lt, paste=1.0)
        guy(S, 'pietro', (.8, 0, -.4), -.6, P=A(st, [(0, REST), (.1, pv(THUMBS, handR='thumbs'))]), expr='smug')
        img = bdone(S, dof=(3.2, .08))
        return chips(img, [('SWEET + CREAMY', PINK)], k=st / .3)
    # Giandujot name card
    p = (.1, 0, .6); c = cam(k, ((.4, 3.0, 5.4), (0, 2.6, .5), 40), ((-.1, 2.9, 4.6), (0, 2.6, .5), 36))
    S = BS(c, lt, loaf_n=3)
    guy(S, 'pietro', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(1.8, .2, .8), handR='point', armL=(.5, .4, 1.2), twist=-.1))]), expr='excited', talk=True)
    img = bdone(S)
    return holo(img, S, (p[0], 3.55, p[2]), pan_big('NEW PRODUCT', 'GIANDUJOT', 'hazelnut + cocoa', YEL, YEL, 'NAME', GRN, 56), (500, 170), k=st / .25, col=YEL)

# ================================================================== s07 loaf in foil, sliced onto bread, kids love it
@shot('s07')
def s07(u, lt, Tn):
    ts = Wd('s07', 'slice', 3.4) - .2; tk = Wd('s07', 'kids', 5.6) - .3
    i, st, sd = sub(lt, [0, ts, tk]); k = st / sd
    if i == 0:   # solid loaf wrapped in foil, push in
        c = cam(k, ((1.6, 2.6, 3.8), (-.3, 1.5, -1.9), 42), ((.6, 2.2, 3.0), (-.3, 1.5, -1.9), 36), pb=1.0)
        S = BS(c, lt, loaf_n=3)
        guy(S, 'pietro', (1.4, 0, -.2), -.8, P=A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), expr='happy')
        img = bdone(S, dof=(3.2, .08))
        return holo(img, S, (-.3, 3.3, -1.9), pan_big('SOLD AS', 'A LOAF', 'wrapped in shiny foil', CYAN, WHT, 'FOIL', CYAN, 70), (480, 170), k=st / .25)
    if i == 1:   # slicing and putting on bread
        c = cam(k, ((-.2, 2.7, 3.5), (-.5, 1.6, -1.9), 40), ((.3, 2.5, 3.0), (-.5, 1.6, -1.9), 36), pb=1.0)
        S = BS(c, lt, loaf_n=1)
        guy(S, 'pietro', (-.4, 0, -.3), .1, P=padd(pz(armR=(1.1 + .3 * math.sin(lt * 7), .1, .6), handR='grab', armL=(1.0, .2, .8), handL='flat', head=(.3, 0, 0), torso=(.14, 0)), dict(bob=.01 * math.sin(lt * 14))), expr='determined')
        NT.slice_(S, (-1.1, 1.5, -1.7), 1.4, .2, spread=st > .6)
        img = bdone(S, dof=(3.0, .08))
        return chips(img, [('SLICE', ORG), ('SPREAD ON BREAD', YEL)], k=st / .3)
    # kids go crazy
    c = cam(k, ((.0, 2.8, 6.2), (0, 2.2, .4), 42), ((.0, 2.7, 5.2), (0, 2.3, .4), 38))
    S = BS(c, lt)
    for j, (nm, x, yw) in enumerate((('kidA', -1.4, .3), ('kidB', -.2, 0), ('kidA', 1.0, -.3))):
        h = guy(S, nm if j != 2 else 'kidB', (x, 0, .5 + .2 * j), yw, P=padd(A(st, [(0, REST), (.2 + j * .1, CHEER)]), bounce(lt, 2.2, .5, ph=j * .7)), expr='laugh' if j != 1 else 'excited', ph=j * 1.3)
    guy(S, 'pietro', (2.4, 0, .1), -.6, P=A(st, [(0, REST), (.4, THUMBS)]), expr='happy')
    img = bdone(S)
    return holo(img, S, (0, 3.6, .5), pan_big('KIDS', 'GO CRAZY', 'for the sweet slices', PINK, PINK, 'LOVE', PINK, 62), (480, 170), k=st / .25, col=PINK)

# ================================================================== s08 brother Giovanni sells across Italy
@shot('s08')
def s08(u, lt, Tn):
    tg = Wd('s08', 'across', 2.5) - .3
    i, st, sd = sub(lt, [0, tg]); k = st / sd
    if i == 0:   # Giovanni intro with a case of loaves, in a van
        c = cam(k, ((-1.6, 3.0, 6.2), (0, 2.5, .4), 40), ((.4, 2.8, 5.2), (0, 2.6, .4), 37))
        S = BS(c, lt, loaf_n=3)
        hg = guy(S, 'giovanni', GIO, -.2, P=A(st, [(0, REST), (.1, pv(WAVE))]), expr='happy', talk=True)
        guy(S, 'pietro', PIE, .2, P=A(st, [(0, REST), (.3, THUMBS)]), expr='smug')
        img = bdone(S)
        def pan(P):
            P.header('MEET', YEL, 'BROTHER', YEL)
            P.text(P.w / 2, 82, 'GIOVANNI FERRERO', 28, WHT, 'mm', 'black')
            P.text(P.w / 2, 122, 'sells the loaves', 20, YEL, 'mm', 'xb')
        return holo(img, S, (0, 3.6, .5), pan, (480, 150), k=st / .25, col=YEL)
    # van drives across Italy: map pins popping
    x = lerp(-7, 6, k)
    c = cam(k, ((x - 4, 2.6, 9.0), (x, 1.4, 3.4), 40), ((x - 2, 2.8, 8.4), (x + 1, 1.4, 3.4), 40), pb=1.0)
    S = NT.scene5(c, NT.DUSK, lt=lt)
    def bg():
        for j in range(12): SX.lowtree(S, -14 + j * 3.4, -3 - (j % 3), 1.2 + .2 * (j % 2), j)
        for j in range(6): SX.building(S, (-12 + j * 5, 2.5, -8), (1.8, 2.5, 1.2), '#8a6a4a', seed=j, t=lt)
    SX.nc(S, bg)
    SX.car2005(S, (x, 0, 3.6), 0, '#c8a060', 1.0, 1.1)
    img = done(S, CK.street_g(lt))
    n = int(1 + k * 9)
    def pan(P):
        P.header('CITIES REACHED', GRN, 'ITALY', GRN)
        P.big(P.w / 2, 100, str(n), 80, GRN)
    return holo(img, S, None, pan, (400, 160), k=st / .2, top=250, col=GRN)

# ================================================================== s09 1949 Pietro passes away
@shot('s09')
def s09(u, lt, Tn):
    ty = Wd('s09', 'passes', 2.8) - .3
    i, st, sd = sub(lt, [0, ty]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 3.4, 8.2), (0, 2.8, -1.0), 44), ((.4, 3.1, 7.0), (0, 2.8, -1.0), 40), pb=1.0)
        S = BS(c, lt, loaf_n=3, jars=0)
        guy(S, 'pietro', (-.3, 0, .0), 0, P=A(st, [(0, REST), (.4, pz(armR=(.4, .3, 1.0), head=(.15, 0, .05), torso=(.1, 0)))]), expr='smug')
        img = bdone(S)
        return chips(img, [('1949', YEL), ('ALBA', CYAN)], k=st / .3)
    # empty bakery, grey, loaf left on the table, lights dim
    c = cam(k, ((.6, 3.2, 7.0), (0, 2.4, -1.5), 42), ((.2, 3.0, 6.0), (0, 2.5, -1.5), 40), pb=1.0)
    S = BS(c, lt, loaf_n=3, oven=max(0.2, 1 - st))
    guy(S, 'giovanni', (-.6, 0, .6), .4, P=A(st, [(0, REST), (.1, SLUMP)]), expr='sad')
    guy(S, 'michele', (.7, 0, .6), -.4, P=A(st, [(0, REST), (.2, pv(SLUMP, head=(.3, 0, -.1)))]), expr='sad')
    img = grey(bdone(S), cl(st / .6) * .55)
    def pan(P):
        P.header('THE BUSINESS', RED, 'IN DANGER', RED)
        P.big(P.w / 2, 98, 'WHO NOW?', 56, RED)
    return holo(img, S, (0, 3.6, .5), pan, (440, 150), k=st / .25, col=RED)

# ================================================================== s10 Michele steps in, big idea
@shot('s10')
def s10(u, lt, Tn):
    tm = Wd('s10', 'michele', 1.8) - .2; tb = Wd('s10', 'big', 3.4) - .3
    i, st, sd = sub(lt, [0, tm, tb]); k = st / sd
    if i == 0:   # steps in: walks into frame
        p, mv = walk_in(st, 0, 1.2, (-3.4, 0, 1.2), (.0, 0, .5))
        c = cam(k, ((1.4, 1.5, 5.2), (-.6, 2.4, 0), 44), ((.7, 1.7, 4.4), (0, 2.5, .3), 40), pb=1.0)
        S = BS(c, lt, loaf_n=2)
        guy(S, 'michele', p, PI / 2 if mv else 0, P=walkp(lt) if mv else A(st, [(0, REST), (1.25, pz(armL=(.6, .3, 1.3), armR=(.6, -.3, 1.3), handL='fist', handR='fist', lean=(-.04, 0.)))]), expr='determined')
        img = bdone(S)
        return chips(img, [('ENTER...', ORG)], k=st / .3)
    if i == 1:   # profile
        p = (.1, 0, .5); c = ccu(p, k, .4)
        S = BS(c, lt)
        guy(S, 'michele', p, .1, P=A(st, [(0, REST), (.12, pv(THUMBS, handR='thumbs'))]), expr='smug', talk=True)
        img = bdone(S)
        def pan(P):
            P.header('SON', YEL, 'NEW BOSS', YEL)
            P.rr((20, 52, 92, 124), 10, fill=YEL + (60,), ol=YEL + (255,), wd=1.6)
            P.text(56, 88, 'MF', 30, WHT, 'mm', 'black')
            P.text(108, 72, 'MICHELE FERRERO', 24, WHT, 'lm', 'xb')
            P.text(108, 102, 'Pietro\'s son  •  takes over', 14, (190, 210, 240), 'lm', 'semi')
        return holo(img, S, (p[0], 3.4, p[2]), pan, (540, 150), k=st / .3, col=YEL)
    # big idea: lightbulb panel + jump
    p = (0, 0, .6); c = cam(k, ((-.6, 2.9, 5.4), (0, 2.6, .5), 40), ((.4, 2.8, 4.4), (0, 2.7, .5), 36))
    S = BS(c, lt)
    guy(S, 'michele', p, 0, P=padd(A(st, [(0, REST), (.15, pv(FISTPUMP, head=(-.15, 0, 0)))]), jump(st, .1, .7, .5)), expr='excited')
    img = bdone(S)
    def pan(P):
        P.header('IDEA', YEL, '!!!', YEL)
        P.rr((P.w / 2 - 36, 48, P.w / 2 + 36, 114), 34, fill=(255, 220, 90, 255))
        P.rect((P.w / 2 - 14, 112, P.w / 2 + 14, 128), (200, 200, 210, 255))
        P.text(P.w / 2, 140, 'BIG IDEA', 22, YEL, 'mm', 'black')
    return holo(img, S, (0, 3.6, .6), pan, (360, 170), k=st / .2, col=YEL)

# ================================================================== s11 why slice? make it creamy, jar, 1951 spread
@shot('s11')
def s11(u, lt, Tn):
    tj = Wd('s11', 'jar', 2.6) - .3; ty = Wd('s11', 'nineteen', 3.4) - .2
    i, st, sd = sub(lt, [0, tj, ty]); k = st / sd
    if i == 0:   # why slice it? Michele holds a slice, shrugs, then throws it away
        p = (-.2, 0, .5); c = ccu(p, k, -.35)
        S = BS(c, lt, loaf_n=1)
        h = guy(S, 'michele', p, .1, P=A(st, [(0, REST), (.1, pz(armR=(1.9, .2, .6), handR='grab', armL=(1.3, .5, .6), handL='open', head=(.1, .2, .12), shrug=(.2, .5)))]), expr='sceptic')
        hold_slice(S, h, 'r', 1.8)
        img = bdone(S)
        return holo(img, S, (p[0], 3.5, p[2]), pan_big('WHY SLICE IT?', 'MAKE IT', 'CREAMY!', CYAN, WHT, 'IDEA', YEL, 60), (480, 170), k=st / .25)
    if i == 1:   # jar appears, jar held up
        p = (0, 0, .5); c = cam(k, ((.3, 2.9, 4.6), (0, 2.4, .4), 40), ((-.1, 2.8, 3.8), (0, 2.5, .4), 36), pb=1.0)
        S = BS(c, lt, jars=3)
        h = guy(S, 'michele', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(2.0, .25, .6), handR='grab', armL=(.6, .4, 1.3), handL='open', twist=.1, lean=(-.03, 0.)))]), expr='laugh')
        hold_jar(S, h, 'r', 2.0)
        img = bdone(S, dof=(3.4, .08))
        return holo(img, S, (0, 3.6, .5), pan_big('PUT IT IN', 'A JAR!', 'spreadable cream', ORG, ORG, 'NEW', YEL, 70), (480, 170), k=st / .2, col=ORG)
    # 1951 conveyor timeline: loaf -> spread
    c = cam(k, ((0, 3.0, 6.0), (0, 2.2, -1), 42), ((.2, 2.8, 5.0), (0, 2.3, -1), 38))
    S = BS(c, lt, loaf_n=2, jars=3)
    guy(S, 'michele', (-.8, 0, .5), .3, P=A(st, [(0, REST), (.2, pv(THUMBS))]), expr='happy')
    guy(S, 'giovanni', (.9, 0, .5), -.3, P=A(st, [(0, REST), (.3, CHEER)]), expr='excited')
    img = bdone(S)
    def pan(P):
        P.header('1951', YEL, 'NEW', GRN)
        P.row(54, 'LOAF', 'before', WHT, RED)
        P.row(92, 'SPREAD', 'now', WHT, GRN)
        P.text(P.w / 2, 140, '→  Supercrema', 22, YEL, 'mm', 'black')
    return holo(img, S, (0, 3.6, .5), pan, (460, 180), k=st / .25, col=YEL)

# ================================================================== s12 it's a hit, called Supercrema
@shot('s12')
def s12(u, lt, Tn):
    ts = Wd('s12', 'supercrema', 3.2) - .3
    i, st, sd = sub(lt, [0, ts]); k = st / sd
    if i == 0:   # shop shelf full of jars, shoppers rush
        c = cam(k, ((-4.0, 3.2, 6.0), (0, 2.2, -1.2), 44), ((3.0, 3.2, 6.0), (0, 2.2, -1.2), 44), pb=1.0)
        S = BS(c, lt, jars=6)
        for j, (nm, x) in enumerate((('mom5', -2.0), ('farmer', -.4), ('kidA', 1.2), ('kidB', 2.6))):
            guy(S, nm, (x, 0, .8), .2 * (j - 1.5), P=padd(A(st, [(0, REST), (.2 + .1 * j, CHEER)]), bounce(lt, 2.0, .35, ph=j)), expr='excited', ph=j)
        img = bdone(S)
        return holo(img, S, (0, 3.9, .5), pan_big("IT'S A HIT!", 'SOLD OUT', 'people line up', GRN, GRN, 'HIT', YEL, 66), (480, 170), k=st / .25, col=GRN)
    # label reveal: SUPERCREMA on jar
    p = (0, 0, .5); c = cam(k, ((.5, 2.8, 4.4), (0, 2.5, .4), 40), ((-.1, 2.7, 3.6), (0, 2.6, .4), 36), pb=1.0)
    S = BS(c, lt)
    h = guy(S, 'michele', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(2.0, .25, .6), handR='grab', armL=(.5, .4, 1.3), twist=.1))]), expr='smug')
    hold_jar(S, h, 'r', 2.0)
    img = bdone(S, dof=(3.4, .08))
    return holo(img, S, (0, 3.6, .5), pan_big('FIRST NAME', 'SUPERCREMA', 'before Nutella', CYAN, WHT, 'OLD', ORG, 52), (500, 170), k=st / .2)

# ================================================================== s13 1964 recipe improved, famous name: Nutella
@shot('s13')
def s13(u, lt, Tn):
    tn = Wd('s13', 'nutella', 5.0) - .3
    i, st, sd = sub(lt, [0, tn - .6, tn]); k = st / sd
    if i == 0:   # lab: Michele tests the improved recipe
        c = cam(k, ((-1.2, 3.0, 6.4), (0, 2.4, -.2), 42), ((.6, 2.9, 5.4), (0, 2.5, -.2), 38))
        S = BS(c, lt, jars=4)
        hm = guy(S, 'michele', (0, 0, .4), 0, P=A(st, [(0, REST), (.2, pz(armR=(1.9, .1, .6), handR='grab', armL=(.5, .4, 1.3), head=(-.1, 0, 0)))]), expr='determined')
        hold_jar(S, hm, 'r', 1.8)
        guy(S, 'giovanni', (1.8, 0, .6), -.5, P=A(st, [(0, REST), (.3, THUMBS)]), expr='happy')
        img = bdone(S)
        return chips(img, [('1964', YEL), ('BETTER RECIPE', GRN)], k=st / .3)
    if i == 1:   # silence beat: jar spins in, flash
        p = (0, 0, .5); c = cam(k, ((.3, 2.7, 4.0), (0, 2.4, .4), 40), ((.0, 2.6, 3.4), (0, 2.5, .4), 36), pb=1.0)
        S = BS(c, lt, jars=3)
        h = guy(S, 'michele', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(2.1, .25, .6), handR='grab', armL=(.9, .4, 1.4), handL='open'))]), expr='excited')
        hold_jar(S, h, 'r', 2.1)
        img = bdone(S, dof=(3.2, .08))
        return flash(img, .5 * max(0, 1 - st * 3))
    # NUTELLA name slam
    c = cam(k, ((.0, 3.0, 5.6), (0, 2.6, .4), 40), ((.0, 2.9, 4.6), (0, 2.65, .4), 36))
    S = BS(c, lt, jars=4)
    h = guy(S, 'michele', (0, 0, .5), 0, P=padd(A(st, [(0, REST), (.1, CHEER)]), bounce(lt, 1.8, .4)), expr='laugh')
    img = bdone(S)
    img = holo(img, S, (0, 3.6, .5), pan_big('FAMOUS NAME', 'NUTELLA', 'born 1964', RED, WHT, 'NEW', YEL, 84), (520, 190), k=st / .15, col=RED)
    return flash(img, .6 * max(0, 1 - st * 4))

# ================================================================== s14 nut + sweet Italian-sounding ending
@shot('s14')
def s14(u, lt, Tn):
    tn = Wd('s14', 'nut', 0.1) - .1; ts = Wd('s14', 'sweet', 3.3) - .3; te = Wd('s14', 'easy', 5.4) - .3
    i, st, sd = sub(lt, [0, ts, te]); k = st / sd
    if i == 0:   # NUT = hazelnut icon + letters
        p = (0, 0, .5); c = cam(k, ((.5, 2.8, 4.8), (0, 2.5, .4), 40), ((-.1, 2.7, 4.0), (0, 2.6, .4), 36))
        S = BS(c, lt)
        guy(S, 'michele', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(1.8, .2, .8), handR='point', armL=(.5, .4, 1.3)))]), expr='smug', talk=True)
        NT.hazelnut(S, (.0, 2.2, 1.4), 6.0)
        img = bdone(S)
        def pan(P):
            P.header('NAME', YEL, '=', YEL)
            P.text(P.w / 2 - 60, 100, 'NUT', 70, YEL, 'mm', 'black')
            P.text(P.w / 2 + 50, 100, '= hazelnut', 26, WHT, 'lm', 'xb')
        return holo(img, S, (p[0], 3.6, p[2]), pan, (520, 170), k=st / .25, col=YEL)
    if i == 1:   # + ELLA, Italian sweet ending
        c = ccu((0, 0, .5), k, .3)
        S = BS(c, lt)
        guy(S, 'giovanni', (0, 0, .5), -.1, P=A(st, [(0, REST), (.1, pz(armR=(1.9, .3, .6), handR='open', armL=(1.9, -.3, .6), handL='open', head=(-.05, 0, .05), lean=(-.03, 0.)))]), expr='love', talk=True)
        img = bdone(S)
        def pan(P):
            P.header('+ ENDING', PINK, 'ITALIAN', PINK)
            P.big(P.w / 2, 100, 'NUT + ELLA', 54, WHT)
        return holo(img, S, (0, 3.5, .5), pan, (440, 160), k=st / .25, col=PINK)
    # easy in any language: flags/hello bubbles
    c = cam(k, ((-.8, 3.0, 6.6), (0, 2.5, .4), 42), ((.6, 2.9, 5.6), (0, 2.6, .4), 38))
    S = BS(c, lt)
    for j, (nm, x) in enumerate((('kidA', -1.8), ('mom5', -.6), ('farmer', .6), ('kidB', 1.8))):
        guy(S, nm, (x, 0, .6), .15 * (j - 1.5), P=padd(A(st, [(0, REST), (.2 + .1 * j, THUMBS)]), bounce(lt, 1.8, .3, ph=j)), expr='happy', talk=(j == int(st * 3) % 4), ph=j)
    img = bdone(S)
    def pan(P):
        P.header('ANY LANGUAGE', GRN, 'EASY', GRN)
        P.big(P.w / 2, 98, 'NU-TEL-LA', 54, GRN)
    return holo(img, S, (0, 3.6, .6), pan, (460, 150), k=st / .2, col=GRN)

# ================================================================== s15 first jar leaves Alba, April 20
@shot('s15')
def s15(u, lt, Tn):
    ta = Wd('s15', 'april', 3.0) - .3
    i, st, sd = sub(lt, [0, ta]); k = st / sd
    if i == 0:   # factory, conveyor with jars, worker waves
        c = cam(k, ((-4.0, 3.4, 6.6), (-.5, 1.8, -2.0), 44), ((3.0, 3.4, 6.6), (.5, 1.8, -2.0), 44), pb=1.0)
        S = FS(c, lt)
        guy(S, 'worker5', (-2.0, 0, -.6), PI, P=padd(pz(armR=(1.2, .1, .8 + .2 * math.sin(lt * 6)), handR='grab', armL=(1.0, .3, .9), handL='open', head=(.3, 0, 0)), {}), expr='happy')
        guy(S, 'worker5', (2.0, 0, -.6), PI, P=flip(lt + .4), expr='excited')
        img = fdone(S)
        return holo(img, S, (0, 3.9, 0), pan_big('FACTORY IN ALBA', 'FIRST JAR', 'leaves the line', CYAN, WHT, 'GO', GRN, 60), (500, 170), k=st / .25)
    # calendar: April 20 1964
    p = (0, 0, .6); c = cam(k, ((.4, 3.0, 5.4), (0, 2.5, .4), 40), ((-.1, 2.9, 4.6), (0, 2.6, .4), 36))
    S = FS(c, lt)
    h = guy(S, 'michele', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(2.0, .2, .6), handR='grab', armL=(.5, .4, 1.3)))]), expr='laugh')
    hold_jar(S, h, 'r', 2.0)
    img = fdone(S, dof=(3.4, .08))
    def pan(P):
        P.header('FIRST JAR', YEL, 'ALBA', YEL)
        P.big(P.w / 2, 82, 'APRIL 20', 56, WHT)
        P.text(P.w / 2, 134, '1964', 40, YEL, 'mm', 'black')
    img = holo(img, S, (0, 3.6, .6), pan, (440, 180), k=st / .2, col=YEL)
    return chips(img, [('20 / 04 / 1964', YEL)], k=st / .3)

# ================================================================== s16 today: sold around the world, toast, pancakes, crepes, spoon
@shot('s16')
def s16(u, lt, Tn):
    tt = Wd('s16', 'toast', 3.0) - .3; tp = Wd('s16', 'pancakes', 4.2) - .3; ts = Wd('s16', 'spoon', 6.5) - .3
    i, st, sd = sub(lt, [0, tt, tp, ts]); k = st / sd
    if i == 0:   # world map filling
        c = cam(k, ((0, 3.2, 6.6), (0, 2.6, 0), 42), ((.3, 3.0, 5.8), (0, 2.7, 0), 38))
        S = HS(c, lt)
        guy(S, 'kidA', (-.8, 0, .6), .3, P=padd(REST, bounce(lt, 1.8, .4)), expr='happy')
        guy(S, 'mom5', (.8, 0, .6), -.3, P=A(st, [(0, REST), (.2, THUMBS)]), expr='happy')
        img = hdone(S)
        def pan(P):
            P.header('SOLD', GRN, 'WORLDWIDE', GRN)
            world_map(P, 24, 56, 16, eout(cl(st / 1.4)))
        return holo(img, S, (0, 3.6, .6), pan, (520, 200), k=st / .2, col=GRN)
    if i == 1:   # toast
        c = cam(k, ((.0, 2.9, 4.0), (-.3, 1.5, -1.7), 40), ((-.2, 2.6, 3.2), (-.3, 1.4, -1.7), 36), pb=1.0)
        S = HS(c, lt)
        h = guy(S, 'kidB', (.6, 0, -.4), -.5, P=A(st, [(0, REST), (.1, pz(armR=(1.9, .2, .8), handR='grab', head=(-.1, 0, 0)))]), expr='love')
        hold_slice(S, h, 'r', 1.8)
        img = hdone(S, dof=(3.0, .08))
        return chips(img, [('TOAST', ORG)], k=st / .3)
    if i == 2:   # pancakes / crepes: flip
        c = cam(k, ((.4, 2.8, 4.2), (-.2, 2.0, -.2), 40), ((-.2, 2.7, 3.6), (-.2, 2.0, -.2), 36), pb=1.0)
        S = HS(c, lt)
        guy(S, 'mom5', (-.2, 0, .0), .1, P=flip(lt), expr='excited')
        img = hdone(S)
        return chips(img, [('PANCAKES', ORG), ('CREPES', PINK)], k=st / .3)
    # straight from the spoon: kid with giant jar + spoon
    p = (0, 0, .6); c = ccu(p, k, -.3, d0=2.4, d1=1.9)
    S = HS(c, lt)
    h = guy(S, 'kidA', p, .1, P=A(st, [(0, REST), (.1, pz(armR=(1.95, .2, .4), handR='grab', armL=(1.2, .4, .8), head=(-.15, 0, 0))), (.7, pz(armR=(2.2, .1, .3), handR='grab', armL=(1.2, .4, .8), head=(-.25, 0, .1)))]), expr='love')
    hold_jar(S, h, 'l', 1.8)
    img = hdone(S)
    return chips(img, [('STRAIGHT FROM THE SPOON', YEL)], k=st / .3)

# ================================================================== s17 ending: when life gives you hazelnuts, spread them + CTA
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'so', 2.0) - .2; t2 = Wd('s17', 'what', 5.8) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:   # moral: chocolate shortage -> Nutella
        c = cam(k, ((-.4, 3.0, 5.8), (0, 2.6, .4), 40), ((.4, 2.9, 4.8), (0, 2.6, .4), 36))
        S = BS(c, lt, jars=4)
        guy(S, 'pietro', PIE, .3, P=A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), expr='happy')
        guy(S, 'michele', GIO, -.3, P=A(st, [(0, REST), (.2, THUMBS)]), expr='smug')
        img = bdone(S)
        return holo(img, S, (0, 3.6, .5), pan_big('SHORTAGE', 'NUTELLA', 'a problem became an icon', CYAN, WHT, 'WOW', YEL, 70), (500, 170), k=st / .2)
    if i == 1:   # hazelnuts -> spread them
        c = cam(k, ((-1.2, 3.0, 6.8), (0, 2.5, .4), 42), ((-.6, 2.8, 5.8), (0, 2.6, .4), 40))
        S = BS(c, lt, jars=4)
        h = guy(S, 'michele', (0, 0, .5), 0, P=padd(A(st, [(0, REST), (.2, pz(armR=(1.8, .2, .8), handR='open', armL=(1.4, -.3, .8), handL='flat'))]), bounce(lt, 1.6, .3)), expr='laugh')
        NT.nut_pile(S, (.0, 1.47, -1.5), .5, 20, 9)
        img = bdone(S)
        def pan(P):
            P.header('LESSON', GRN, 'TIP', GRN)
            P.big(P.w / 2, 98, 'SPREAD THEM', 54, GRN)
        return holo(img, S, (0, 3.6, .5), pan, (460, 150), k=st / .25, col=GRN)
    # CTA
    c = cam(k, ((-1.2, 3.0, 6.8), (0, 2.5, .4), 42), ((-.6, 2.8, 5.8), (0, 2.6, .4), 40))
    S = BS(c, lt, jars=3)
    guy(S, 'pietro', (-1.0, 0, .6), .3, P=padd(wave(lt), bounce(lt, 1.5, .3)), expr='laugh', talk=st < 2.0)
    guy(S, 'michele', (1.0, 0, .6), -.3, P=A(st, [(0, REST), (.2, THUMBS)]), expr='happy')
    img = bdone(S)
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 70, 'FOLLOW FOR MORE  +  COMMENT!', 18, YEL, 'mm', 'xb')
        P.text(P.w / 2, 98, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 120, P.w - 30, 158), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 139, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    return holo(img, S, (0, 3.45, .6), pan, (520, 180), k=st / .3, col=YEL)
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
