"""Origin Story ep4 — How was McDonald's created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e04')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import coke_sets as CK
import mcd_sets as MD
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e04/voice.wav'
TIM = json.load(open('/home/claude/c2e04/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = json.load(open('/home/claude/c2e04/title_words.json'))
TITLE_W = ['HOW', 'WAS', "McDONALD'S", 'CREATED?']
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
def ST(c, lt, shake=0.0, env=None, **kw):
    S = MD.scene4(c, env or MD.DUSK, shake=shake, lt=lt); MD.stand(S, lt, **kw); return S
def sdone(S, dof=None): return done(S, MD.stand_g(CUR[0]), dof)
def KS(c, lt, shake=0.0, **kw):
    S = MD.scene4(c, SX.WARM_INT, shake=shake, lt=lt); MD.kitchen(S, lt, **kw); return S
def kdone(S, dof=None): return done(S, MD.kitchen_g(), dof)
def CS(c, lt, chalk=1.0, shake=0.0):
    S = MD.scene4(c, MD.DUSK, shake=shake, lt=lt); MD.court(S, lt, chalk); return S
def cdone(S, chalk=1.0, dof=None): return done(S, MD.court_g(chalk), dof)
def OS(c, lt, shake=0.0, **kw):
    S = MD.scene4(c, SX.WARM_INT, shake=shake, lt=lt); CK.office1890(S, lt, coupons=0); return S
def odone(S, dof=None): return done(S, CK.wood_floor(), dof)
def hold_burger(S, h, side='r', s=1.1):
    p, R = in_hand(h, side, (0, -.12, .08)); MD.burger(S, (p[0], p[1] - .1, p[2]), s)
def hold_bag(S, h, side='r', s=1.0):
    p, R = in_hand(h, side, (0, -.1, .05)); MD.bag(S, (p[0], p[1] - .28, p[2] + .05), s)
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
    S = MD.scene4(c, MD.DUSK, lt=lt)
    MD.stand(S, lt, crowd=6)
    guy(S, 'dick', (-.8, 0, .4), .2, P=A(lt, [(0, REST), (TITLE_T[3], CHEER)]), expr='excited' if lt > TITLE_T[3] else 'happy')
    guy(S, 'mac', (.8, 0, .4), -.2, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3), head=(-.1, 0, 0))), (TITLE_T[3], SHOCK)]), expr='shock' if lt > TITLE_T[3] else 'think', mouth=.6 if lt > TITLE_T[3] else 0)
    img = done(S, MD.stand_g(lt))
    img = (img.astype(np.float32) * .42).astype(np.uint8)   # dark backdrop
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 96, 455), ('WAS', WHT, 96, 560), ("McDONALD'S", (255, 46, 60), 100, 685), ('CREATED?', WHT, 92, 815)]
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
    if lt > TITLE_T[3] + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 4', YEL)], y=.73, k=(lt - TITLE_T[3] - .25) / .3)
    return img


DICK = (-.9, 0, .5); MAC = (.9, 0, .5)
def bros(S, Pd=None, Pm=None, ed='happy', em='happy', td=False, tm=False, pd=DICK, pm=MAC, yd=.3, ym=-.3, **kw):
    hd = guy(S, 'dick', pd, yd, P=Pd, expr=ed, talk=td, **kw)
    hm = guy(S, 'mac', pm, ym, P=Pm, expr=em, talk=tm, **kw)
    return hd, hm

# ================================================================== s01 hook: planned with chalk on a tennis court
@shot('s01')
def s01(u, lt, Tn):
    tc = Wd('s01', 'chalk', 2.6) - .3; tt = Wd('s01', 'tennis', 3.6) - .3
    i, st, sd = sub(lt, [0, tc, tt]); k = st / sd
    if i == 0:   # dusk tennis court, crane down onto the brothers holding a burger
        c = cam(k, ((1.5, 6.5, 10.5), (0, 1.8, -1.5), 46), ((.6, 3.6, 7.2), (0, 2.2, -.5), 42), pb=1.0)
        S = CS(c, lt, 1.0)
        hd, hm = bros(S, A(lt, [(0, REST), (.3, pz(armR=(1.9, .2, .9), handR='grab', armL=(.4, .4, 1.3), handL='open', twist=.15, lean=(-.04, 0.)))]), A(lt, [(0, REST), (.5, pv(THUMBS, twist=-.1))]), 'excited', 'happy')
        hold_burger(S, hd, 'r', 1.4)
        img = cdone(S)
        return holo(img, S, (0, 3.4, .5), pan_big('BIGGEST BURGER CHAIN', "McDONALD'S", 'on planet Earth', RED, WHT, 'No.1', YEL, 58), (560, 190), k=(lt - .3) / .35, col=RED)
    if i == 1:   # close: Dick crouching, drawing a chalk line
        p = (-.6, 0, -.4)
        c = cam(k, ((1.8, 1.9, 2.4), (-.6, 1.0, -.9), 44), ((1.4, 1.7, 1.9), (-.7, 1.0, -.9), 40), pb=1.0)
        S = CS(c, lt, .6 + .3 * k)
        guy(S, 'dick', p, -1.2, P=chalkp(lt), expr='determined', look=(-.3, .6))
        img = cdone(S, .6 + .3 * k, dof=(2.6, .08))
        def pan(P):
            P.header('PLANNED WITH', CYAN, 'CHALK', CYAN)
            P.big(P.w / 2, 98, 'CHALK', 64, WHT)
        return holo(img, S, (p[0], 2.6, p[2]), pan, (420, 150), k=st / .25)
    # high angle: the whole chalk kitchen on the court
    c = cam(k, ((0, 11.5, 5.0), (0, 0, -1.2), 44), ((.8, 10.5, 4.0), (0, 0, -1.0), 42), pb=1.0)
    S = CS(c, lt, 1.0)
    bros(S, A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), A(st, [(0, REST), (.2, CHEER)]), 'happy', 'laugh', pd=(-1.5, 0, 1.2), pm=(1.5, 0, 1.2), yd=PI + .3, ym=PI - .3)
    img = cdone(S)
    return chips(img, [('TENNIS COURT', GRN), ('CHALK KITCHEN', CYAN)], k=st / .3)

# ================================================================== s02 California 1940, brothers, BBQ drive-in
@shot('s02')
def s02(u, lt, Tn):
    tb = Wd('s02', 'two', 1.6) - .2; tq = Wd('s02', 'barbecue', 4.0) - .3
    i, st, sd = sub(lt, [0, tb, tq]); k = st / sd
    if i == 0:   # establishing: the stand at dusk
        c = cam(k, ((-2.0, 6.5, 13), (0, 3.8, -4), 46), ((.5, 3.6, 10.5), (0, 3.0, -3), 44), pb=1.0)
        S = ST(c, lt, name="McDONALD'S", sub='BAR-B-Q', bbq=True, crowd=0)
        SX.car2005(S, (4.2, 0, 3.6), 0, '#8ac8c0', 1.0, 1.0)
        img = sdone(S, dof=(11, .06))
        img = holo(img, S, None, pan_big('SAN BERNARDINO, CALIFORNIA', '1940', 'U.S.A.', CYAN, WHT, 'YEAR', YEL, 96), (520, 220), k=st / .3, top=250)
        return chips(img, [('1940', YEL)], k=st / .3)
    if i == 1:   # two brothers intro
        c = cam(k, ((-.6, 3.0, 6.2), (0, 2.5, .4), 40), ((.4, 2.8, 5.2), (0, 2.6, .4), 37))
        S = ST(c, lt, sub='BAR-B-Q', bbq=True)
        bros(S, A(st, [(0, REST), (.1, pv(WAVE, head=(-.1, 0, .1)))]), A(st, [(0, REST), (.4, pv(THUMBS, handR='thumbs', lean=(-.04, .03)))]), 'happy', 'laugh', td=True)
        img = sdone(S)
        def pan(P):
            P.header('THE FOUNDERS', YEL, 'BROTHERS', YEL)
            P.text(P.w / 2, 82, 'DICK  &  MAC', 40, WHT, 'mm', 'black')
            P.text(P.w / 2, 122, 'McDONALD', 26, YEL, 'mm', 'xb')
        return holo(img, S, (0, 3.6, .5), pan, (480, 150), k=st / .3, col=YEL)
    # drive-in: carhop runs to a car, smoke from the BBQ
    p, mv = walk_in(st, 0, 1.5, (-2.5, 0, -1.0), (2.4, 0, 1.6))
    c = cam(k, ((-4.5, 2.8, 6.5), (0, 2.0, 0), 44), ((-3.6, 2.6, 5.8), (1.0, 2.0, .3), 42), pb=1.0)
    S = ST(c, lt, sub='BAR-B-Q', bbq=True)
    SX.car2005(S, (4.2, 0, 3.2), 0, '#d88a7a', 1.0, 1.0)
    h = guy(S, 'carhop', p, yaw_to(p, (4.2, 0, 3.2)) if mv else .6, P=padd(walkp(lt * 1.3), dict(armL=(1.4, .3, 1.6), handL='flat')) if mv else WAVE, expr='happy')
    pl, _ = in_hand(h, 'l', (0, -.05, .1)); MD.plate(S, (pl[0], pl[1] + .02, pl[2]), 1.0)
    img = sdone(S)
    return chips(img, [('BARBECUE DRIVE-IN', ORG)], k=st / .3)

# ================================================================== s03 slow, huge menu, waitresses, breaking plates
@shot('s03')
def s03(u, lt, Tn):
    th = Wd('s03', 'huge', 1.5) - .2; tw = Wd('s03', 'waitresses', 2.6) - .2; tp = Wd('s03', 'plates', 4.6) - .3
    i, st, sd = sub(lt, [0, th, tw, tp]); k = st / sd
    if i == 0:   # slow: Mac taps his wrist, Dick sighs
        c = ccu(MAC, k, -.4)
        S = ST(c, lt, sub='BAR-B-Q', bbq=True)
        bros(S, A(st, [(0, REST), (.1, SLUMP)]), A(st, [(0, REST), (.1, pz(armL=(1.3, .3, 1.6), handL='flat', armR=(1.2, -.2, 1.0), handR='point', head=(.2, -.2, 0), shrug=(.3, .3)))]), 'tired', 'sceptic', tm=False)
        img = sdone(S)
        def pan(P):
            P.header('SERVICE', RED, 'TOO SLOW', RED)
            P.big(P.w / 2, 100, '20 MIN', 60, RED)
        return holo(img, S, (MAC[0], 3.5, MAC[2]), pan, (380, 150), k=st / .2, col=RED)
    if i == 1:   # huge menu
        c = cam(k, ((.6, 3.0, 5.6), (0, 2.6, 0), 40), ((.2, 3.1, 4.6), (0, 2.7, 0), 38))
        S = ST(c, lt, sub='BAR-B-Q', bbq=True)
        bros(S, A(st, [(0, REST), (.1, pv(SHRUG, head=(.1, 0, .15)))]), A(st, [(0, REST), (.15, FACEPALM)]), 'nervous', 'sad')
        img = sdone(S)
        n = min(10, int(st / .08) + 3)
        items = ['BBQ BEEF', 'PORK RIBS', 'HAM', 'CHILI', 'TAMALES', 'PIE', 'SODA', 'PIG SANDWICH', 'HOT DOG', 'MORE...']
        def pan(P):
            P.header('MENU', ORG, '%d+ ITEMS' % 25, ORG)
            for j in range(n):
                P.text(30 + (j % 2) * 240, 64 + (j // 2) * 30, items[j], 18, WHT, 'lm', 'xb')
        return holo(img, S, (0, 3.6, .5), pan, (520, 220), k=st / .2, col=ORG)
    if i == 2:   # waitresses running car to car
        p, mv = walk_in(st, 0, sd, (-3.0, 0, 1.6), (3.0, 0, 2.0))
        c = cam(k, ((-1.5, 2.8, 8.6), (-1.0, 2.0, 1.5), 44), ((1.8, 2.8, 8.6), (2.0, 2.0, 1.5), 44), pb=1.0)
        S = ST(c, lt, sub='BAR-B-Q', bbq=True)
        for j, x in enumerate((-4.5, 0.5, 5.5)): SX.car2005(S, (x, 0, 3.6), 0, ('#8ac8c0', '#d88a7a', '#e8d08a')[j], 1.0, 1.0)
        h = guy(S, 'carhop', p, PI / 2, P=padd(walkp(lt * 1.6), dict(armL=(1.4, .3, 1.6), handL='flat', lean=(.12, 0.))), expr='nervous')
        pl, _ = in_hand(h, 'l', (0, -.05, .1)); MD.plate(S, (pl[0], pl[1] + .02, pl[2]), 1.0)
        img = sdone(S)
        return chips(img, [('CARHOPS', PINK), ('CAR TO CAR', CYAN)], k=st / .3)
    # plates break: falling shards, everyone shocked
    c = cam(k, ((.0, 2.2, 4.2), (0, 1.6, .5), 44), ((.0, 2.0, 3.6), (0, 1.5, .5), 40), pb=1.0, )
    S = ST(c, lt, sub='BAR-B-Q', bbq=True, shake=4 * math.exp(-st * 4))
    bros(S, A(st, [(0, REST), (.05, SHOCK)]), A(st, [(0, REST), (.08, pv(SCARED, shrug=1.0))]), 'shock', 'scared')
    rng = random.Random(5)
    for j in range(9):
        a = rng.uniform(0, 2 * PI); r = .2 + st * rng.uniform(.6, 1.4)
        y = max(.02, .9 - 4.9 * st * st + rng.uniform(0, .5))
        MD.shard(S, (math.cos(a) * r, y, 1.2 + math.sin(a) * r * .5), Ry(a) @ Rx(st * 6 + j), 1.2)
    img = sdone(S)
    def pan(P):
        P.header('BROKEN PLATES', RED, '!!!', RED)
        P.big(P.w / 2, 100, 'CRASH!', 66, RED)
    return holo(img, S, (0, 3.5, .5), pan, (400, 150), k=st / .15, col=RED)

# ================================================================== s04 1948: close it all, 9 items, 15c, no plates
@shot('s04')
def s04(u, lt, Tn):
    tn = Wd('s04', 'nine', 3.6) - .25; tf = Wd('s04', 'fifteen-cent', 5.0) - .2; tp = Wd('s04', 'no', 6.5) - .2
    i, st, sd = sub(lt, [0, tn, tf, tp]); k = st / sd
    if i == 0:   # CLOSED sign, brothers nod
        c = cam(k, ((2.5, 3.6, 8.5), (0, 3.0, -2), 44), ((1.2, 3.2, 7.0), (0, 2.8, -1.5), 42), pb=1.0)
        S = ST(c, lt, closed=1, lit=.4, sub=None)
        bros(S, A(st, [(0, REST), (.3, HANDS_HIPS)]), A(st, [(0, REST), (.5, ARMS_CROSSED)]), 'determined', 'determined', pd=(-1.3, 0, .2), pm=(1.3, 0, .2))
        img = sdone(S)
        return chips(img, [('1948', YEL), ('CLOSED!', RED)], k=st / .3)
    if i == 1:   # 9 items: Dick counts on fingers
        p = DICK
        c = ccu(p, k, .35)
        S = ST(c, lt, closed=1, lit=.4, sub=None)
        guy(S, 'dick', p, .2, P=A(st, [(0, REST), (.1, pz(armR=(1.6, .3, 1.4), handR='open', armL=(1.4, .3, 1.3), handL='point', head=(-.05, .1, .05), twist=-.1))]), expr='excited', talk=True)
        img = sdone(S)
        n = min(9, int(st / .1) + 1)
        def pan(P):
            P.header('NEW MENU', GRN, 'ONLY', GRN)
            P.big(P.w / 2 - 60, 100, str(n), 84, YEL)
            P.text(P.w / 2 + 10, 100, 'ITEMS', 40, WHT, 'lm', 'black')
        return holo(img, S, (p[0], 3.5, p[2]), pan, (440, 160), k=st / .2, col=GRN)
    if i == 2:   # 15 cent burger
        c = cam(k, ((.4, 3.0, 5.0), (0, 2.55, .4), 40), ((-.1, 2.9, 4.3), (0, 2.6, .4), 36), pb=1.0)
        S = ST(c, lt, closed=1, lit=.4, sub=None)
        hm = guy(S, 'mac', (.2, 0, .4), 0, P=A(st, [(0, REST), (.1, pz(armR=(1.9, .25, .6), handR='grab', armL=(.7, .4, 1.4), handL='open', twist=.1, lean=(-.03, 0.)))]), expr='laugh')
        hold_burger(S, hm, 'r', 1.6)
        img = sdone(S, dof=(2.8, .08))
        return holo(img, S, (.2, 3.6, .4), pan_big('HAMBURGER', '15¢', 'cheap + fast', YEL, YEL, 'PRICE', GRN, 96), (420, 190), k=st / .2, col=YEL)
    # no plates: paper bag, plate X
    c = ccu(DICK, k, -.3, d0=2.6, d1=2.2)
    S = ST(c, lt, closed=1, lit=.4, sub=None)
    hd = guy(S, 'dick', DICK, .2, P=A(st, [(0, REST), (.1, pz(armR=(1.7, .2, .8), handR='grab', armL=(.4, .4, 1.2), handL='flat', twist=.15))]), expr='smug')
    MD.bag(S, (DICK[0] + .55, 1.7, DICK[2] + .4), 1.7, -.3)
    img = sdone(S)
    def pan(P):
        P.header('NO MORE', RED, 'PAPER BAGS', CYAN)
        P.ell((P.w / 2 - 44, 56, P.w / 2 + 44, 144), ol=(240, 240, 240, 255), wd=6)
        xmark(P, P.w / 2, 100, 46, RED, st / .4)
    return holo(img, S, (DICK[0], 3.5, DICK[2]), pan, (380, 170), k=st / .2, col=RED)

# ================================================================== s05 chalk kitchen on the court, staff practise fake burgers
@shot('s05')
def s05(u, lt, Tn):
    ts = Wd('s05', 'staff', 3.0) - .2
    i, st, sd = sub(lt, [0, ts]); k = st / sd
    if i == 0:   # brothers drawing (chalk reveal), orbit
        ch = cl(st / sd * 1.1)
        c = cam(k, orbit((0, 0, -1.5), 7.5, -.6, -.2, 5.5, k, 44, 1.0))
        S = CS(c, lt, ch)
        guy(S, 'dick', (-2.0 + 4.5 * ch, 0, -2.9), PI / 2, P=chalkp(lt), expr='determined', look=(.3, .5))
        guy(S, 'mac', (2.5, 0, .9), -.6, P=A(st, [(0, REST), (.2, pv(POINT, handR='point'))]), expr='happy', talk=True)
        img = cdone(S, ch)
        return holo(img, S, (0, 3.8, -1.5), pan_rows('DREAM KITCHEN', [('GRILL', 'burgers', WHT, ORG), ('FRIES', 'potatoes', WHT, YEL), ('SHAKES', 'milkshakes', WHT, PINK)], CYAN, 'CHALK', CYAN), (480, 180), k=st / .3)
    # staff pretend to make burgers in the chalk boxes
    c = cam(k, ((-4.5, 3.2, 3.6), (-1.0, 1.8, -2.0), 44), ((-3.4, 3.0, 2.8), (-.5, 1.8, -2.2), 42), pb=1.0)
    S = CS(c, lt, 1.0)
    guy(S, 'cook1', (-2.0, 0, -2.4), 0, P=flip(lt), expr='laugh')
    guy(S, 'cook2', (.1, 0, -2.4), 0, P=flip(lt + .5), expr='excited')
    guy(S, 'carhop', (2.2, 0, -2.4), 0, P=pz(armR=(1.3, .1 + .2 * math.sin(lt * 9), .8), handR='grab', armL=(.5, .3, 1.0), head=(.2, 0, 0)), expr='happy')
    guy(S, 'mac', (2.6, 0, .4), -.9, P=A(st, [(0, REST), (.2, pv(CHEER, squash=-.04))]), expr='laugh')
    img = cdone(S, 1.0)
    def pan(P):
        P.header('PRACTICE', YEL, 'FAKE BURGERS', YEL)
        P.big(P.w / 2, 98, 'AIR BURGERS', 46, WHT)
    return holo(img, S, (0, 3.6, -2.4), pan, (460, 150), k=st / .25, col=YEL)

# ================================================================== s06 Speedee Service System, 30 seconds
@shot('s06')
def s06(u, lt, Tn):
    tt = Wd('s06', 'your', 2.3) - .2
    i, st, sd = sub(lt, [0, tt]); k = st / sd
    if i == 0:   # assembly line in the kitchen
        c = cam(k, ((-4.2, 3.4, 4.6), (-.5, 2.0, -1.6), 46), ((3.0, 3.4, 4.6), (.5, 2.0, -1.6), 46), pb=1.0)
        S = KS(c, lt)
        guy(S, 'cook1', (-2.0, 0, -.9), PI, P=flip(lt), expr='determined')
        guy(S, 'cook2', (.7, 0, -.9), PI, P=pz(armR=(1.3, .1, .8 + .2 * math.sin(lt * 8)), handR='grab', armL=(1.2, .2, .9), handL='grab', head=(.3, 0, 0)), expr='happy')
        guy(S, 'dick', (2.6, 0, .6), -.5, P=A(st, [(0, REST), (.2, pv(THUMBS, handR='thumbs'))]), expr='smug', talk=True)
        img = kdone(S)
        return holo(img, S, (0, 4.0, 0), pan_big('THE NEW METHOD', 'SPEEDEE', 'SERVICE SYSTEM', CYAN, YEL, 'FAST', GRN, 70), (540, 190), k=st / .3)
    # 30 s timer: burger in bag slides to customer
    c = cam(k, ((.6, 2.6, 3.8), (0, 2.0, -1.2), 40), ((.2, 2.5, 3.0), (0, 2.0, -1.2), 36), pb=1.0)
    S = KS(c, lt)
    hk = guy(S, 'kid50', (.6, 0, .5), PI - .2, P=A(st, [(0, REST), (.8, pv(CHEER, squash=-.05))]), expr='excited')
    MD.bag(S, (lerp(-1.5, .3, eout(cl(st / .8))), 1.46, -1.6), 1.0)
    img = kdone(S, dof=(3.5, .08))
    sec = min(30, int(st / sd * 34))
    def pan(P):
        P.header('ORDER READY IN', GRN, 'TIMER', GRN)
        P.big(P.w / 2, 100, '0:%02d' % sec, 72, GRN if sec >= 30 else WHT)
    return holo(img, S, (0, 3.5, -.6), pan, (400, 160), k=st / .2, col=GRN)

# ================================================================== s07 lines around the block, rich small happy
@shot('s07')
def s07(u, lt, Tn):
    tb = Wd('s07', 'brothers', 2.6) - .3
    i, st, sd = sub(lt, [0, tb]); k = st / sd
    if i == 0:   # long queue
        c = cam(k, ((-6.5, 4.2, 9.0), (0, 2.0, -1.5), 46), ((-3.5, 3.4, 8.0), (0, 2.0, -1.5), 44), pb=1.0)
        S = ST(c, lt, crowd=24)
        guy(S, 'dad50', (-1.0, 0, 1.6), PI + .4, P=idle(lt, 1), expr='happy')
        guy(S, 'kid50', (-.2, 0, 1.8), PI + .2, P=padd(REST, bounce(lt, 2.0, .5)), expr='excited')
        guy(S, 'mom50', (.8, 0, 1.7), PI - .2, P=REST, expr='happy')
        img = sdone(S)
        return chips(img, [('LINES AROUND THE BLOCK', YEL)], k=st / .3)
    c = cam(k, ((-.4, 3.0, 6.0), (0, 2.6, .4), 40), ((.4, 2.9, 5.0), (0, 2.6, .4), 36))
    S = ST(c, lt, crowd=16)
    bros(S, A(st, [(0, REST), (.1, pv(THUMBS, handR='thumbs'))]), padd(A(st, [(0, REST), (.2, pv(CHEER, squash=-.05))]), bounce(lt, 1.6, .4)), 'happy', 'laugh')
    img = sdone(S)
    def pan(P):
        P.header('THE BROTHERS', GRN, 'STATUS', GRN)
        rows = [('RICH', '$$$', WHT, GRN), ('SMALL', '1 shop', WHT, CYAN), ('HAPPY', ':)', WHT, YEL)]
        for j, r in enumerate(rows):
            if st > .25 + j * .35: P.row(54 + j * 38, *r)
    return holo(img, S, (0, 3.6, .5), pan, (440, 180), k=st / .25, col=GRN)

# ================================================================== s08 enter Ray Kroc, 52, milkshake machine salesman
RAYP = (0, 0, .4)
@shot('s08')
def s08(u, lt, Tn):
    tm = Wd('s08', 'milkshake', 1.6) - .3
    i, st, sd = sub(lt, [0, tm]); k = st / sd
    if i == 0:   # Ray walks in with a mixer, low angle
        p, mv = walk_in(st, 0, 1.2, (-3.5, 0, 1.0), RAYP)
        c = cam(k, ((1.6, 1.4, 5.0), (-.5, 2.4, 0), 44), ((.8, 1.6, 4.2), (0, 2.5, .3), 40), pb=1.0)
        S = OS(c, lt)
        h = guy(S, 'ray', p, PI / 2 if mv else 0, P=padd(walkp(lt), dict(armR=(1.3, .1, 1.0), handR='grab')) if mv else A(st, [(0, pz(armR=(1.3, .1, 1.0), handR='grab')), (1.25, pz(armR=(1.3, .1, 1.0), handR='grab', armL=(2.2, .3, .6), handL='open', twist=.1))]), expr='smug')
        pm, _ = in_hand(h, 'r', (0, -.1, .1)); MD.multimixer(S, (pm[0], pm[1] - .5, pm[2] + .1), lt, .6, 0)
        img = odone(S)
        return chips(img, [('ENTER...', ORG)], k=st / .3)
    c = ccu(RAYP, k, .35)
    S = OS(c, lt)
    h = guy(S, 'ray', RAYP, -.1, P=A(st, [(0, REST), (.1, pz(armR=(1.8, .2, .7), handR='grab', armL=(.9, .4, 1.5), handL='point', twist=-.1, head=(-.05, .1, .05)))]), expr='excited', talk=True)
    pm, _ = in_hand(h, 'r', (0, -.1, .1)); MD.multimixer(S, (pm[0], pm[1] - .5, pm[2] + .1), lt, .6, 0)
    img = odone(S)
    def pan(P):
        P.header('PROFILE', YEL, 'SALESMAN', YEL)
        P.rr((20, 52, 92, 124), 10, fill=YEL + (60,), ol=YEL + (255,), wd=1.6)
        P.text(56, 88, 'RK', 30, WHT, 'mm', 'black')
        P.text(108, 72, 'RAY KROC', 28, WHT, 'lm', 'xb')
        P.text(108, 102, 'age 52  •  sells milkshake mixers', 14, (190, 210, 240), 'lm', 'semi')
    return holo(img, S, (RAYP[0], 3.55, RAYP[2]), pan, (540, 150), k=st / .3, col=YEL)

# ================================================================== s09 eight mixers! drives there
@shot('s09')
def s09(u, lt, Tn):
    te = Wd('s09', 'eight', 3.2, 1) - .15; td = Wd('s09', 'drives', 4.2) - .2
    i, st, sd = sub(lt, [0, te, td]); k = st / sd
    if i == 0:   # reads an order slip at the desk
        p = (.3, 0, -.6)
        c = cam(k, ((-1.6, 2.9, 3.4), (.3, 2.2, -1.2), 42), ((-1.2, 2.8, 2.8), (.3, 2.3, -1.2), 38))
        S = OS(c, lt)
        h = guy(S, 'ray', p, 0, P=A(st, [(0, REST), (.1, pz(armR=(1.6, .1, 1.0), handR='grab', armL=(1.5, -.1, 1.0), handL='grab', head=(.25, 0, 0), torso=(.1, 0)))]), expr='sceptic', look=(0, .5))
        img = odone(S)
        def pan(P):
            P.header('NEW ORDER', CYAN, 'SAN BERNARDINO', CYAN)
            P.text(30, 80, '1 tiny restaurant', 20, (200, 220, 255), 'lm', 'semi')
            P.text(30, 118, 'MIXERS:  8', 36, WHT, 'lm', 'black')
        return holo(img, S, (p[0], 3.5, p[2]), pan, (480, 160), k=st / .25)
    if i == 1:   # EIGHT! shock close-up with 8 mixer icons
        c = ccu(RAYP, k, -.3, d0=2.0, d1=1.6)
        S = OS(c, lt, shake=3 * math.exp(-st * 5))
        guy(S, 'ray', RAYP, 0, P=A(st, [(0, REST), (.05, pv(SHOCK, squash=-.05))]), expr='shock', mouth=.8)
        img = odone(S)
        def pan(P):
            P.header('MIXERS ORDERED', YEL, '!!!', RED)
            P.big(P.w / 2, 100, '8', 90, YEL)
            for j in range(8): P.rr((30 + j * 58, 150, 70 + j * 58, 168), 4, fill=(70, 160, 220, 255) if st > j * .05 else (60, 80, 110, 160))
        return holo(img, S, (RAYP[0], 3.4, RAYP[2]), pan, (500, 190), k=st / .15, col=YEL)
    # drives across the country
    x = lerp(-6, 4, k)
    c = cam(k, ((x - 5, 2.4, 9.0), (x, 1.2, 3.6), 40), ((x - 3, 2.6, 8.4), (x + 1, 1.2, 3.6), 40), pb=1.0)
    S = MD.scene4(c, MD.DUSK, lt=lt)
    def bg():
        for j in range(12): SX.lowtree(S, -14 + j * 3.2, -3 - (j % 3), 1.3 + .2 * (j % 2), j)
        for j in range(6): SX.building(S, (-12 + j * 5, 2.5, -8), (1.8, 2.5, 1.2), '#7a5a4a', seed=j, t=lt)
    SX.nc(S, bg)
    SX.car2005(S, (x, 0, 3.6), 0, '#7aa8d8', 1.0, 1.0)
    img = done(S, MD.stand_g(lt))
    return chips(img, [('ROAD TRIP', CYAN), ('TO CALIFORNIA', YEL)], k=st / .3)

# ================================================================== s10 sees the lines: this should be everywhere
@shot('s10')
def s10(u, lt, Tn):
    te = Wd('s10', 'this', 1.6) - .2
    i, st, sd = sub(lt, [0, te]); k = st / sd
    p = (-1.6, 0, 1.6)
    if i == 0:   # over Ray's shoulder at the queue
        c = cam(k, ((-5.4, 3.6, 4.8), (.5, 2.2, -2.0), 44), ((-4.8, 3.4, 4.2), (.5, 2.3, -2.2), 40), pb=1.0)
        S = ST(c, lt, crowd=20)
        guy(S, 'ray', p, PI - .4, P=A(st, [(0, REST), (.3, pz(head=(-.1, 0, 0), armL=(.4, .3, .8), shrug=(.3, .3)))]), expr='shock', look=(0, .2))
        img = sdone(S)
        return chips(img, [('SO MANY PEOPLE', YEL)], k=st / .3)
    c = ccu(p, k, .4, d0=2.6, d1=2.0)
    S = ST(c, lt, crowd=20)
    guy(S, 'ray', p, .3, P=A(st, [(0, REST), (.1, pv(CHEER, squash=-.05, twist=.1))]), expr='excited', talk=True)
    img = sdone(S)
    def pan(P):
        P.header('RAY\'S IDEA', GRN, 'BIG', GRN)
        P.big(P.w / 2, 100, 'EVERYWHERE!', 52, GRN)
    return holo(img, S, (p[0], 3.5, p[2]), pan, (460, 150), k=st / .2, col=GRN)

# ================================================================== s11 1955 Illinois, opens his own, another, another
@shot('s11')
def s11(u, lt, Tn):
    ta = Wd('s11', 'then', 3.4) - .2
    i, st, sd = sub(lt, [0, ta]); k = st / sd
    if i == 0:   # new stand with arches, Ray cheers
        c = cam(k, ((-1.5, 5.0, 12), (0, 3.6, -3), 46), ((.8, 3.4, 8.5), (0, 3.0, -2), 44), pb=1.0)
        S = ST(c, lt, arches=1, crowd=8, sub='15c')
        guy(S, 'ray', (0, 0, .8), 0, P=padd(A(st, [(0, REST), (.4, pv(CHEER, squash=-.04))]), bounce(lt, 1.6, .5)), expr='laugh')
        img = sdone(S, dof=(9, .06))
        img = holo(img, S, None, pan_big('DES PLAINES, ILLINOIS', '1955', "RAY'S FIRST McDONALD'S", CYAN, WHT, 'OPEN', GRN, 92), (520, 220), k=st / .3, top=250)
        return chips(img, [('1955', YEL)], k=st / .3)
    # another, another: counter + stands sliding by
    off = (st * 6) % 20
    c = cam(k, ((-3.0, 4.0, 11), (0, 3.0, -3), 46), ((2.0, 4.0, 11), (1.0, 3.0, -3), 46), pb=1.0)
    S = MD.scene4(c, MD.DUSK, lt=lt)
    for j in range(3): MD.stand(S, lt, arches=1, x0=-14 + j * 14 - off * .3, sub=None)
    guy(S, 'ray', (0, 0, 1.6), 0, P=padd(wave(lt), bounce(lt, 2.0, .3)), expr='excited')
    img = sdone(S)
    n = int(1 + eout(cl(st / sd)) * 199)
    return holo(img, S, None, pan_big('RESTAURANTS', str(n), 'and growing...', GRN, GRN, 'RAY', YEL, 96), (420, 200), k=st / .2, top=250, col=GRN)

# ================================================================== s12 brothers say no, they fight
@shot('s12')
def s12(u, lt, Tn):
    tf = Wd('s12', 'they', 2.6) - .2
    i, st, sd = sub(lt, [0, tf]); k = st / sd
    if i == 0:
        c = cam(k, ((2.5, 3.0, 5.6), (0, 2.4, -.2), 42), ((1.8, 3.0, 4.8), (0, 2.5, -.2), 40))
        S = OS(c, lt)
        guy(S, 'ray', (1.4, 0, .4), -.9, P=A(st, [(0, REST), (.1, pz(armR=(1.6, .5, .4), handR='open', armL=(1.4, .3, .6), handL='open', lean=(.08, 0.), twist=-.15))]), expr='excited', talk=True)
        bros(S, A(st, [(0, REST), (.3, pv(ARMS_CROSSED, head=(0, .3 * math.sin(st * 9), 0)))]), A(st, [(0, REST), (.4, pz(armR=(1.6, -.4, .3), handR='flat', head=(0, .3 * math.sin(st * 9 + 1), 0)))]), 'sceptic', 'angry', pd=(-1.6, 0, .2), pm=(-.3, 0, .6), yd=.8, ym=.7)
        img = odone(S)
        def pan(P):
            P.header("RAY'S BIG PLANS", RED, 'BROTHERS', RED)
            P.big(P.w / 2, 98, 'NO.  NO.  NO.', 48, RED)
        return holo(img, S, (0, 3.6, .3), pan, (480, 150), k=st / .2, col=RED)
    # argument: close two-shot, shakes
    c = cam(k, orbit((.2, 2.4, .3), 3.6, .2, -.2, .3, k, 40), shake=0) if False else cam(k, ((-.6, 2.8, 3.8), (.3, 2.4, .3), 40), ((.8, 2.8, 3.6), (.3, 2.4, .3), 38))
    S = OS(c, lt, shake=2)
    guy(S, 'ray', (1.1, 0, .4), -1.1, P=pv(A(st, [(0, REST), (.05, pz(armR=(1.5, .2, .3), handR='fist', armL=(.6, .3, 1.0), handL='fist', lean=(.1, 0.), torso=(.1, 0)))]), squash=.03 * math.sin(lt * 14)), expr='angry', talk=True)
    guy(S, 'mac', (-.6, 0, .4), 1.1, P=pv(A(st, [(0, REST), (.1, pz(armL=(1.5, .2, .3), handL='point', armR=(.5, .3, 1.0), handR='fist', lean=(.1, 0.)))]), squash=.03 * math.sin(lt * 13)), expr='angry', talk=True)
    img = odone(S)
    img = bubble(img, S, (-.6, 3.3, .4), 'NO!', k=st / .15)
    return chips(img, [('FIGHT', RED)], k=st / .2)

# ================================================================== s13 1961: buys them out for $2.7 million
@shot('s13')
def s13(u, lt, Tn):
    tm = Wd('s13', 'ray', 1.3) - .2
    i, st, sd = sub(lt, [0, tm]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 4.5, 6.5), (0, 1.6, -1.4), 44), ((.4, 3.8, 5.4), (0, 1.8, -1.4), 42))
        S = OS(c, lt)
        guy(S, 'ray', (1.2, 0, -.4), -.5, P=REST, expr='smug')
        bros(S, REST, REST, 'nervous', 'sceptic', pd=(-1.5, 0, -.3), pm=(-.3, 0, .2), yd=.6, ym=.4)
        img = odone(S)
        return chips(img, [('1961', YEL), ('THE DEAL', CYAN)], k=st / .3)
    c = cam(k, ((.2, 2.6, 4.2), (.2, 2.2, -.2), 40), ((.2, 2.5, 3.4), (.2, 2.3, -.2), 36), pb=1.0)
    S = OS(c, lt)
    guy(S, 'ray', (1.0, 0, -.2), -1.2, P=A(st, [(0, REST), (.2, pz(armR=(1.3, .5, .2), handR='grab', head=(0, 0, 0)))]), expr='smug')
    guy(S, 'dick', (-.6, 0, -.2), 1.2, P=A(st, [(0, REST), (.2, pz(armR=(1.3, .5, .2), handR='grab'))]), expr='nervous')
    img = odone(S, dof=(3.5, .08))
    v = lerp(0, 2.7, eout(cl(st / 1.0)))
    return holo(img, S, (.2, 3.6, -.2), pan_big('BUYOUT PRICE', '$%.1f M' % v, 'two point seven million dollars', GRN, GRN, 'SOLD', YEL, 84), (500, 190), k=st / .2, col=GRN)

# ================================================================== s14 they keep the shop but lose the name: THE BIG M
@shot('s14')
def s14(u, lt, Tn):
    tl = Wd('s14', 'lose', 2.0) - .2; tr = Wd('s14', 'rename', 3.6) - .2
    i, st, sd = sub(lt, [0, tl, tr]); k = st / sd
    if i == 0:
        c = cam(k, ((1.0, 3.2, 7.0), (0, 3.0, -1.5), 42), ((.4, 3.0, 6.0), (0, 3.0, -1.5), 40))
        S = ST(c, lt, crowd=4)
        bros(S, A(st, [(0, REST), (.2, pv(WAVE))]), REST, 'happy', 'happy')
        img = sdone(S)
        return chips(img, [('THEIR FIRST SHOP', CYAN)], k=st / .3)
    if i == 1:   # sad close-up, name crossed out
        c = cam(k, ((-.2, 2.8, 4.4), (0, 2.6, .4), 38), ((.2, 2.7, 3.6), (0, 2.6, .4), 34))
        S = ST(c, lt, crowd=0, lit=.6, name='', sub=None)
        bros(S, A(st, [(0, REST), (.1, SLUMP)]), A(st, [(0, REST), (.15, FACEPALM)]), 'sad', 'sad', pd=(-.7, 0, .5), pm=(.7, 0, .5))
        img = sdone(S)
        def pan(P):
            P.header('THEIR OWN NAME', RED, 'LOST', RED)
            P.big(P.w / 2, 98, "McDONALD'S", 46, WHT)
            if st > .2: P.line([(40, 98), (40 + (P.w - 80) * cl((st - .2) / .3), 98)], RED + (255,), 8)
        return holo(img, S, (0, 3.6, .5), pan, (480, 150), k=st / .2, col=RED)
    c = cam(k, ((.6, 4.6, 8.5), (0, 4.6, -3.5), 42), ((.2, 4.2, 7.4), (0, 4.4, -3.5), 40), pb=1.0)
    S = ST(c, lt, crowd=2, name='THE BIG M', sub=None)
    bros(S, A(st, [(0, REST), (.2, SHRUG)]), A(st, [(0, REST), (.3, pv(POINT, handR='point'))]), 'nervous', 'sceptic')
    img = sdone(S)
    return chips(img, [('NEW NAME: THE BIG M', YEL)], k=st / .3)

# ================================================================== s15 Ray opens a McDonald's down the street; Big M closes
@shot('s15')
def s15(u, lt, Tn):
    to = Wd('s15', 'he', 1.0) - .2; tc = Wd('s15', 'the', 3.2, 1) - .2
    i, st, sd = sub(lt, [0, to, tc]); k = st / sd
    if i == 0:   # Ray smug close-up
        c = ccu(RAYP, k, .3)
        S = OS(c, lt)
        guy(S, 'ray', RAYP, -.1, P=A(st, [(0, REST), (.1, pv(ARMS_CROSSED, head=(-.1, .2, .08)))]), expr='smug', browLR=(.3, -.1))
        img = odone(S)
        return chips(img, [('AND RAY?', ORG)], k=st / .2)
    if i == 1:   # wide street: Big M left, new McDonald's with arches right
        c = cam(k, ((0, 6.0, 15), (0, 3.4, -4), 48), ((0, 5.4, 13), (0, 3.4, -4), 46), pb=1.0)
        S = MD.scene4(c, MD.DUSK, lt=lt)
        MD.stand(S, lt, name='THE BIG M', sub=None, x0=-6.5, crowd=1)
        MD.stand(S, lt, arches=1, sub='15c', x0=6.5, crowd=12)
        guy(S, 'ray', (2.4, 0, 1.2), -.4, P=padd(A(st, [(0, REST), (.2, pv(POINT, handR='point'))]), bounce(lt, 1.5, .3)), expr='smug')
        img = sdone(S)
        return chips(img, [('RIGHT DOWN THE STREET', RED)], k=st / .3)
    # Big M goes dark: CLOSED, brothers sad
    c = cam(k, ((.0, 3.4, 7.0), (0, 2.8, -1.0), 42), ((.0, 3.2, 6.2), (0, 2.8, -1.0), 40))
    S = ST(c, lt, name='THE BIG M', sub=None, lit=max(0.15, 1 - st * 2), closed=1)
    bros(S, SLUMP, pv(SLUMP, head=(.3, 0, -.1)), 'sad', 'sad')
    img = sdone(S)
    img = grey(img, cl(st / .8) * .5)
    return chips(img, [('THE BIG M', WHT), ('CLOSED', RED)], k=st / .3)

# ================================================================== s16 today: 40,000+ in 100+ countries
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
@shot('s16')
def s16(u, lt, Tn):
    th = Wd('s16', 'in', 2.4, 1) - .2
    i, st, sd = sub(lt, [0, th]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.0, 5.5, 14), (0, 4.0, -3), 46), ((1.0, 4.2, 11), (0, 3.6, -3), 44), pb=1.0)
        S = ST(c, lt, env=SX.NIGHT_STREET, arches=1, crowd=16, sub=None, sky_city=True)
        img = sdone(S, dof=(10, .06))
        n = int(eout(cl(st / 1.3)) * 40000)
        return holo(img, S, None, pan_big("McDONALD'S TODAY", '{:,}+'.format(n), 'restaurants', YEL, YEL, 'NOW', GRN, 84), (500, 210), k=st / .2, top=250, col=YEL)
    c = cam(k, ((.4, 3.0, 6.2), (0, 2.8, 0), 40), ((-.2, 2.9, 5.2), (0, 2.8, 0), 38))
    S = ST(c, lt, env=SX.NIGHT_STREET, arches=1, crowd=10, sub=None, sky_city=True)
    guy(S, 'kid50', (-.8, 0, .8), .3, P=padd(A(st, [(0, REST), (.2, CHEER)]), bounce(lt, 2, .4)), expr='laugh')
    guy(S, 'mom50', (.8, 0, .6), -.3, P=A(st, [(0, REST), (.3, THUMBS)]), expr='happy')
    img = sdone(S)
    def pan(P):
        P.header('COUNTRIES', CYAN, '100+', YEL)
        world_map(P, 24, 56, 16, eout(cl(st / 1.2)))
    return holo(img, S, (0, 3.4, .6), pan, (520, 200), k=st / .2)

# ================================================================== s17 ending: who really created it? + CTA
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'one', 1.8) - .2; t2 = Wd('s17', 'who', 3.8) - .2; t3 = Wd('s17', 'what', 5.6) - .2
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-.4, 3.0, 5.8), (0, 2.6, .4), 40), ((.4, 2.9, 4.8), (0, 2.6, .4), 36))
        S = ST(c, lt, crowd=4)
        bros(S, A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), A(st, [(0, REST), (.2, THUMBS)]), 'happy', 'smug')
        img = sdone(S)
        return holo(img, S, (0, 3.6, .5), pan_big('2 BROTHERS', 'THE IDEA', 'Speedee system, 1948', CYAN, WHT, 'IDEA', YEL, 60), (460, 160), k=st / .2)
    if i == 1:
        c = ccu(RAYP, k, -.3)
        S = ST(c, lt, arches=1, crowd=8, env=SX.NIGHT_STREET, sub=None, sky_city=True)
        guy(S, 'ray', RAYP, 0, P=A(st, [(0, REST), (.1, pv(CHEER, squash=-.04))]), expr='excited')
        img = sdone(S)
        return holo(img, S, (RAYP[0], 3.5, RAYP[2]), pan_big('1 SALESMAN', 'MADE IT GIANT', 'Ray Kroc', GRN, GRN, 'GIANT', YEL, 50), (480, 160), k=st / .2, col=GRN)
    if i == 2:   # all three, question
        c = cam(k, ((-1.0, 3.2, 7.0), (0, 2.6, .4), 42), ((-.4, 3.0, 6.0), (0, 2.6, .4), 40))
        S = ST(c, lt, crowd=6)
        bros(S, A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), A(st, [(0, REST), (.1, pv(POINT, handR='point'))]), 'sceptic', 'angry', pd=(-1.8, 0, .4), pm=(-.6, 0, .6), yd=.5, ym=.5)
        guy(S, 'ray', (1.6, 0, .5), -.4, P=A(st, [(0, REST), (.2, SHRUG)]), expr='smug')
        img = sdone(S)
        def pan(P):
            P.header('YOU DECIDE', YEL, '?', YEL)
            P.big(P.w / 2, 98, 'WHO CREATED IT?', 40, WHT)
        return holo(img, S, (0, 3.7, .5), pan, (500, 150), k=st / .2, col=YEL)
    c = cam(k, ((-1.2, 3.0, 6.8), (0, 2.5, .4), 42), ((-.6, 2.8, 5.8), (0, 2.6, .4), 40))
    S = ST(c, lt, crowd=6)
    hd, hm = bros(S, padd(wave(lt), bounce(lt, 1.5, .3)), A(st, [(0, REST), (.2, THUMBS)]), 'laugh', 'happy', pd=(-1.0, 0, .6), pm=(1.0, 0, .6))
    img = sdone(S)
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
