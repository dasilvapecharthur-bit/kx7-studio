"""Origin Story ep1 — How was YouTube created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e1')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e1/voice.wav'
TIM = json.load(open('/home/claude/c2e1/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = [0.06, 0.28, 0.63, 1.15]
TITLE_W = ['HOW', 'WAS', 'YOUTUBE', 'CREATED?']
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
    S = scene(c)
    SX.office2(S, lt)
    guy(S, 'jawed', (0, 0, .4), 0.0, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3), head=(-.1, 0, 0))), (TITLE_T[3], SHOCK)]), eyes='wide' if lt > TITLE_T[3] else 'normal', mouth=.6 if lt > TITLE_T[3] else 0)
    img = done(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)   # dark backdrop
    # each word slams in on its onset, previous words stay
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 96, 455), ('WAS', WHT, 96, 560), ('YOUTUBE', (255, 46, 60), 114, 685), ('CREATED?', WHT, 92, 815)]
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
    if lt > TITLE_T[3] + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 1', YEL)], y=.73, k=(lt - TITLE_T[3] - .25) / .3)
    return img

# ================================================================== s01 hook: dating app -> flopped
@shot('s01')
def s01(u, lt, Tn):
    td = Wd('s01', 'dating', 2.7) - .25; tf = Wd('s01', 'flopped', 4.3) - .1
    i, st, sd = sub(lt, [0, td, tf])
    k = st / sd
    if i == 0:   # establishing: push in from the window glass towards Steve at the desk
        c = cam(k, ((1.6, 3.6, 7.5), (-.6, 2.4, -.6), 46), ((.6, 3.0, 5.4), (-.9, 2.4, -.6), 42), pb=1.0)
        S = scene(c); SX.office2(S, lt)
        guy(S, 'steve', SEAT, PI * .92, P=sitp(typing(lt)))
        guy(S, 'chad', (.3, 0, .2), -.5, P=gest(lt, [(0, REST), (.6, pz(armR=(1.0, .3, 1.4), head=(0, -.3, 0)))]), talk=True)
        img = done(S)
        img = holo(img, S, (.3, 3.2, .2), pan_big('THE BIGGEST VIDEO SITE', 'YouTube', 'on Earth', CYAN, WHT, 'No.1', YEL, 58), (560, 210), k=(lt - .3) / .35)
        return img
    if i == 1:   # close-up Chad: "started as a dating app"
        p = (-.6, 0, .7)
        c = cam(k, orbit(HEAD(p, 2.62), 2.1, -.35, -.15, .1, 0, 38, .25)[:3], orbit(HEAD(p, 2.62), 1.7, -.2, -.05, .05, 1, 36, .3)[:3])
        S = scene(c); SX.office2(S, lt)
        guy(S, 'chad', p, -.2, P=gest(st, [(0, REST), (.15, pz(armR=(1.3, .25, 1.6), armL=(.4, .2, .8), head=(-.05, .1, .06)))]), talk=True, smile=.6)
        img = done(S)
        def pan(P):
            P.header('DATING APP', PINK, 'BETA', PINK)
            P.rr((20, 54, 150, 184), 10, fill=(255, 96, 170, 40), ol=PINK + (255,), wd=1.6)
            playbtn(P, 85, 119, 60)
            P.text(168, 74, 'chad_2005', 18, WHT, 'lm', 'xb')
            P.text(168, 100, 'Single  •  San Mateo', 14, (190, 210, 240), 'lm', 'semi')
            heart(P, 190, 150, 18, PINK + (255,)); P.text(220, 150, 'MATCH?', 18, PINK, 'lm', 'xb')
            P.wave(320, 150, P.w - 30, 12, PINK, 5, 1.0)
        img = holo(img, S, (p[0], 3.05, p[2]), pan, (560, 210), k=st / .3)
        return img
    # flopped: low-angle reaction on Steve, stamp + shake
    p = (.2, 0, .9)
    c = cam(k, ((.9, 2.0, 3.6), (.2, 2.75, .9), 40), ((.7, 1.9, 3.0), (.2, 2.8, .9), 37))
    S = scene(c, shake=.05 * cl(1 - st / .6)); SX.office2(S, lt)
    guy(S, 'steve', p, .15, P=gest(st, [(0, REST), (.05, FACEPALM)], 3.4, .35), brow=-.6, smile=-1)
    guy(S, 'jawed', (1.6, 0, .2), -.5, P=gest(st, [(0, REST), (.2, SHRUG)]), brow=-.5, smile=-1)
    img = done(S)
    img = holo(img, S, (p[0], 3.1, p[2]), pan_big('LAUNCH RESULT', 'FLOPPED', None, RED, RED, 'ERROR', RED, 64), (520, 170), k=st / .2, col=RED)
    kk = st / .16
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s_ = 2 - back(kk) if kk < 1 else 1
    d.rounded_rectangle((360 - 190 * s_, 1060 - 56 * s_, 360 + 190 * s_, 1060 + 56 * s_), int(14 * s_), outline=RED + (255,), width=int(8 * s_))
    d.text((360, 1060), 'FLOPPED', font=fnt(int(78 * s_), 'black'), fill=RED + (255,), anchor='mm')
    lay = lay.rotate(-8, center=(360, 1060))
    img = np.array(Image.alpha_composite(pil, lay).convert('RGB'))
    return shakexy(img, 12 * math.exp(-st * 8), lt)

# ================================================================== s02 2005, three ex-PayPal guys
ROLE = dict(chad=('CHAD HURLEY', 'DESIGNER', PINK), steve=('STEVE CHEN', 'CODER', GRN), jawed=('JAWED KARIM', 'SYSTEMS NERD', YEL))
@shot('s02')
def s02(u, lt, Tn):
    tt = Wd('s02', 'three', 1.3) - .1; tc, ts, tj = Wd('s02', 'chad', 3.1) - .15, Wd('s02', 'steve', 4.5) - .15, Wd('s02', 'jawed', 6.0) - .15
    i, st, sd = sub(lt, [0, tt, tc, ts, tj])
    k = st / sd
    if i == 0:   # 2005: crane down from the city to the empty office
        c = cam(k, ((0, 5.0, 6.0), (0, 4.6, -10), 44), ((0, 3.2, 6.6), (0, 2.6, -4), 42), pb=1.0)
        S = scene(c); SX.office2(S, lt)
        img = done(S)
        img = holo(img, S, None, pan_big('SILICON VALLEY', '2005', 'San Mateo, California', CYAN, WHT, 'YEAR', CYAN, 96), (520, 230), k=st / .3, top=260)
        return img
    if i == 1:   # the three walk in
        c = cam(k, ((-.5, 2.9, 7.2), (0, 2.3, 0), 42), ((.4, 2.8, 6.2), (0, 2.4, .2), 40), pb=1.2)
        S = scene(c); SX.office2(S, lt)
        for j, nm in enumerate(('chad', 'steve', 'jawed')):
            dst = FOUND[nm]; src = (dst[0] - 4.5, 0, dst[2] + .6)
            p, mv = walk_in(lt, tt - .2 + j * .18, tt + 1.0 + j * .18, src, dst)
            P = walkp(lt + j * .3) if mv else gest(lt, [(0, REST), (tt + 1.1 + j * .18, pz(armR=(.5, .2, 1.4)))])
            guy(S, nm, p, (PI / 2 - .2) if mv else {'chad': .25, 'steve': 0, 'jawed': -.25}[nm], P=P, smile=.7)
        img = done(S)
        def pan(P):
            P.header('EX-PAYPAL', CYAN, 'x3', YEL)
            for j, nm in enumerate(('chad', 'steve', 'jawed')):
                n, r, col = ROLE[nm]
                if st > .3 + j * .25: P.row(54 + j * 38, n, r, col, col)
        return holo(img, S, (0, 3.2, 1.2), pan, (540, 186), k=st / .3)
    nm = ('chad', 'steve', 'jawed')[i - 2]
    p = FOUND[nm]
    n, r, col = ROLE[nm]
    side = {'chad': -.5, 'steve': .45, 'jawed': .5}[nm]
    c = cam(k, orbit(HEAD(p, 2.6), 2.5, side, side * .55, .15, 0, 38, .28), orbit(HEAD(p, 2.6), 2.0, side * .55, side * .3, .1, 1, 36, .32), pb=1.75)
    S = scene(c); SX.office2(S, lt)
    if nm == 'steve':
        chair(S, (p[0], 0, p[2] - .05), 0.0)
    for m in ('chad', 'steve', 'jawed'):
        if m == nm:
            if m == 'chad': P = gest(st, [(0, REST), (.1, wave(lt))])
            elif m == 'steve': P = gest(st, [(0, REST), (.1, pz(armR=(2.3, .25, .3), armL=(.4, .2, .8)))])
            else: P = gest(st, [(0, REST), (.1, pz(armL=(1.2, .5, 1.6), armR=(1.0, .4, 1.5), head=(-.08, 0, .1)))])
            guy(S, m, p, yaw_to(p, c[0]) * .6, P=P, smile=1)
        else:
            guy(S, m, P=REST, yaw=yaw_to(FOUND[m], p) * .6, look=(1 if FOUND[m][0] < p[0] else -1, 0))
    img = done(S)
    def pan(P):
        P.header('PROFILE', col, r, col)
        P.rr((20, 52, 92, 124), 10, fill=col + (60,), ol=col + (255,), wd=1.6)
        P.text(56, 88, n[0], 34, WHT, 'mm', 'black')
        P.text(108, 72, n, 22, WHT, 'lm', 'xb')
        P.text(108, 102, {'chad': 'Designer  •  made the logo', 'steve': 'Coder  •  built the site', 'jawed': 'Systems  •  servers & video'}[nm], 14, (190, 210, 240), 'lm', 'semi')
        P.wave(108, 124, P.w - 30, 6, col, 2, 0.0, dots=True)
    img = holo(img, S, (p[0], 3.05, p[2]), pan, (540, 150), k=st / .3)
    return chips(img, [('EX-PAYPAL', CYAN), ('2005', YEL)])

# ================================================================== s03 office above a pizzeria; diet = pizza
def pizzeria_ext(S, lt):
    S.rs.pbox(V(0, 4.5, -4.5), V(5.5, 4.5, .5), M('#3a2630'))
    S.rs.pbox(V(0, 9.1, -4.4), V(5.7, .15, .6), M('#22141a'))
    S.rs.pbox(V(-1.2, 1.5, -3.98), V(2.4, 1.1, .03), M('#ffcf7a', .2, 1.1))
    S.rs.pbox(V(2.8, 1.3, -3.98), V(.7, 1.3, .03), M('#2a1820'))
    for i in range(10):
        S.rs.pbox(V(-3.4 + i * .76, 3.05, -3.6), V(.38, .06, .55), M('#c8282a' if i % 2 == 0 else '#f0e8dc', .2), Rx(-.35))
    S.box(V(0, 3.9, -3.9), V(2.0, .45, .06), None, '#ffffff', tex=world.img_tex,
          tp={'img': np.asarray(world.textimg(['PIZZA'], size=(512, 128), bg='#2a0a12', fg='#ff4a6a', border='#ff4a6a', fs=96).convert('RGBA'), np.float32) / 255}, emissive=1.0 + .25 * (math.sin(lt * 11) > .7))
    for x in (-2.6, 0, 2.6):
        S.rs.pbox(V(x, 6.2, -3.98), V(1.0, 1.2, .03), M('#5ad8ff', .2, .7))
        S.rs.pbox(V(x, 6.2, -3.94), V(1.08, .05, .05), M('#140c12'))
        S.rs.pbox(V(x, 6.2, -3.94), V(.05, 1.2, .05), M('#140c12'))
    lamp_post(S, 4.6, -1.0, 1.0, 4.2)
def street_g():
    a = r3.hexc('#1a1d30'); b = r3.hexc('#16192a')
    def f(x, z): return np.where(((np.floor(x / 1.6) + np.floor(z / 1.6)) % 2 == 0)[:, None], a[None], b[None]).astype(np.float32)
    return f
@shot('s03')
def s03(u, lt, Tn):
    ta = Wd('s03', 'above', .9) - .1; tdiet = Wd('s03', 'diet', 2.1) - .25; tal = Wd('s03', 'also', 3.0) - .15
    i, st, sd = sub(lt, [0, ta, tdiet, tal])
    k = st / sd
    if i <= 1:
        if i == 0: c = cam(k, ((1.5, 6.0, 9.0), (0, 6.4, -4), 44), ((.8, 6.3, 7.6), (0, 6.3, -4), 40), pb=1.0)
        else: c = cam(k, ((-1.5, 1.6, 9.5), (0, 3.6, -4), 48), ((-.4, 1.5, 8.2), (0, 3.2, -4), 50), pb=1.0)
        S = SX.scene2(c, SX.NIGHT_STREET, lt=lt)
        SX.pizzeria_ext2(S, lt)
        img = done(S, SX.street_ground(lt), dof=(10.0, .1))
        if i == 0:
            img = holo(img, S, (0, 7.5, -3.9), pan_big('HQ', 'THEIR OFFICE', '1st floor', CYAN, WHT, None, None, 40), (440, 140), k=st / .3, dy=-20)
        else:
            img = holo(img, S, (0, 7.5, -3.9), pan_big('HQ', 'THEIR OFFICE', '1st floor', CYAN, WHT, None, None, 40), (440, 140), k=1, dy=-20, beam=False)
            img = tag(img, 360, 1040, 'ABOVE A PIZZERIA', ORG, 30, k=st / .25)
        return img
    p1 = (-.85, 0, .45); p2 = (1.0, 0, .45)
    if i == 2:
        c = cam(k, ((-.1, 2.9, 4.8), (.05, 2.45, .5), 40), ((.15, 2.85, 4.3), (.1, 2.5, .5), 38), pb=1.55)
    else:
        c = cam(k, ((1.8, 3.1, 3.6), (.3, 2.2, .4), 42), ((1.4, 3.3, 3.2), (.2, 2.2, .3), 40))
    S = SX.scene2(c, SX.WARM_INT, lt=lt); SX.pizzeria_int(S, lt)
    chew = abs(math.sin(lt * 9))
    bite = .25 * max(0, math.sin(lt * 3.0))
    h1 = guy(S, 'steve', p1, .35, P=gest(lt, [(0, REST), (tdiet, pz(armR=(1.45 + bite, .15, 1.75 + bite), head=(.05, .25, 0)))]), mouth=.15 + .3 * chew)
    h2 = guy(S, 'jawed', p2, -.45, P=gest(lt, [(0, REST), (tdiet + .2, pz(armL=(1.45 + bite, .15, 1.75 + bite)))]), mouth=.1 + .35 * abs(math.sin(lt * 8 + 1)))
    slice_(S, tuple(h1['hand_r'] + h1['R_r'] @ V(0, -.05, .05)), h1['R_r'] @ Rx(-PI / 2))
    slice_(S, tuple(h2['hand_l'] + h2['R_l'] @ V(0, -.05, .05)), h2['R_l'] @ Rx(-PI / 2))
    pizza_box(S, (.25, 0, 1.6), 5, .3)
    img = done(S, SX.pizzeria_floor())
    def pan(P):
        P.header('DAILY DIET', ORG, '100%', ORG)
        for j, (a, b) in enumerate((('Breakfast', 'PIZZA'), ('Lunch', 'PIZZA'), ('Dinner', 'PIZZA'))):
            if st + (1 if i == 3 else 0) > j * .25: P.row(54 + j * 38, a, b, ORG, ORG)
    return holo(img, S, (.25, 2.9, .75), pan, (500, 176), k=(lt - tdiet) / .3, col=ORG)

# ================================================================== s04 Tune In, Hook Up
def site_tex(t):
    def d(P):
        P.rect((0, 0, P.w, 56), (40, 20, 40, 255))
        heart(P, 40, 28, 14, PINK + (255,)); P.text(64, 28, 'Tune In, Hook Up', 22, WHT, 'lm', 'xb')
        for j in range(3):
            x = 24 + j * 204
            P.rr((x, 80, x + 188, 230), 10, fill=(30, 30, 60, 255), ol=PINK + (255,), wd=1.5)
            playbtn(P, x + 94, 140, 50)
            P.text(x + 12, 210, ('Kate, 24', 'Mia, 27', 'Ann, 25')[j], 15, WHT, 'lm', 'semi')
        P.rr((180, 270, 460, 330), 14, fill=PINK + (255,)); P.text(320, 300, 'UPLOAD YOUR VIDEO', 18, WHT, 'mm', 'xb')
    return paint_tex('site', d)
@shot('s04')
def s04(u, lt, Tn):
    ttu = Wd('s04', 'tune', 1.2) - .2; tu = Wd('s04', 'upload', 2.8) - .15
    i, st, sd = sub(lt, [0, ttu, tu])
    k = st / sd
    if i == 0:   # over-the-shoulder: Chad pitches the idea
        p = (-.9, 0, .8)
        c = cam(k, ((.9, 2.9, 2.9), (-1.0, 2.6, .6), 42), ((.6, 2.8, 2.4), (-1.0, 2.65, .6), 40))
        S = scene(c); SX.office2(S, lt)
        guy(S, 'chad', p, .55, P=gest(st, [(0, REST), (.1, pz(armR=(2.4, .3, .5), armL=(.5, .2, .8), head=(-.15, 0, .05)))], 3.0, .35), talk=True, smile=.8, brow=.4)
        guy(S, 'steve', SEAT, PI * .92, P=sitp(typing(lt)))
        img = done(S)
        return holo(img, S, (p[0], 3.15, p[2]), pan_big('THE BIG IDEA', 'VIDEO DATING', 'upload  →  match  →  love', YEL, WHT, '2005', YEL, 44), (540, 170), k=st / .3, col=YEL)
    if i == 1:   # monitor insert: the website
        c = cam(k, ((-2.15, 2.25, -.5), (-2.5, 1.6, -1.92), 44), ((-2.35, 2.15, -.8), (-2.5, 1.6, -1.92), 42), pb=2.0)
        S = scene(c); SX.office2(S, lt)
        monitor(S, site_tex(lt))
        img = done(S)
        img = chips(img, [('DATING SITE', PINK), ('VIDEO', CYAN)], k=st / .3)
        return img
    p = (0, 0, .9)
    c = cam(k, orbit(HEAD(p, 2.4), 3.6, .35, -.15, .3, 0, 40, .5), orbit(HEAD(p, 2.4), 3.2, -.15, -.35, .25, 1, 40, .55))
    S = scene(c); SX.office2(S, lt)
    guy(S, 'steve', p, 0, P=gest(st, [(0, REST), (.15, CHEER)], 2.6, .3), smile=1, eyes='wide')
    guy(S, 'jawed', (1.4, 0, .5), -.35, P=gest(st, [(0, REST), (.5, pz(armR=(2.0, .4, .5)))]), smile=1)
    img = done(S)
    tl = Wd('s04', 'love', 4.2) - tu
    def pan(P):
        P.header('HOW IT WORKS', PINK)
        P.rr((20, 56, 220, 130), 10, fill=(255, 255, 255, 10), ol=CYAN + (255,), wd=1.6); playbtn(P, 70, 93, 52); P.text(110, 93, 'UPLOAD', 18, WHT, 'lm', 'xb')
        if st > tl - .3:
            P.text(P.w / 2, 93, '→', 34, WHT, 'mm', 'xb')
            P.rr((P.w - 220, 56, P.w - 20, 130), 10, fill=(255, 96, 170, 40), ol=PINK + (255,), wd=1.6); heart(P, P.w - 170, 90, 20, PINK + (255,)); P.text(P.w - 130, 93, 'LOVE', 18, WHT, 'lm', 'xb')
    return holo(img, S, (p[0], 3.15, p[2]), pan, (540, 150), k=st / .3, col=PINK)

# ================================================================== s05 Valentine's launch
def cal_tex():
    def d(P):
        P.rect((0, 0, P.w, 80), (200, 40, 70, 255)); P.text(P.w / 2, 40, 'FEBRUARY 2005', 30, WHT, 'mm', 'xb')
        for j in range(28):
            x = 30 + (j % 7) * 84; y = 100 + (j // 7) * 70
            if j == 13:
                P.rr((x - 6, y - 4, x + 70, y + 60), 10, fill=PINK + (255,)); heart(P, x + 32, y + 28, 22, (255, 255, 255, 255))
            else: P.text(x + 32, y + 28, str(j + 1), 26, (230, 230, 240), 'mm', 'semi')
    return paint_tex('cal', d, (640, 400), (20, 20, 40))
@shot('s05')
def s05(u, lt, Tn):
    tr, ta, te = Wd('s05', 'romantic', 1.9) - .1, Wd('s05', 'ambitious', 2.9), Wd('s05', 'empty', 3.3) - .1
    i, st, sd = sub(lt, [0, tr, te])
    k = st / sd
    if i == 0:   # calendar on the monitor, Feb 14 + heart confetti
        c = cam(k, ((-1.9, 2.3, -.4), (-2.5, 1.6, -1.92), 46), ((-2.3, 2.15, -.85), (-2.5, 1.6, -1.92), 40))
        S = scene(c); SX.office2(S, lt)
        monitor(S, cal_tex())
        rng = random.Random(4)
        for j in range(26):
            x = -2.2 + rng.uniform(-1.2, 1.2); y = 2.6 - ((lt * .9 + rng.uniform(0, 1.6)) % 1.6); z = -1.4 + rng.uniform(-.2, 1.1)
            S.rs.pbox(V(x, y, z), V(.035, .035, .008), M('#ff5a9a', .3, .7), Rz(lt * 3 + j) @ Ry(j))
        img = done(S)
        return holo(img, S, None, pan_big('LAUNCH DAY', 'FEB 14', "Valentine's Day 2005", PINK, WHT, 'LIVE', GRN, 72), (480, 190), k=st / .3, col=PINK, top=230)
    if i == 1:   # trio celebrate
        c = cam(k, ((0, 2.4, 6.4), (0, 2.5, .9), 42), ((0, 2.7, 5.4), (0, 2.6, .9), 40))
        S = scene(c); SX.office2(S, lt)
        guy(S, 'chad', P=gest(st, [(0, REST), (.05, wave(lt))]), smile=1)
        guy(S, 'steve', P=padd(gest(st, [(0, REST), (.1, CHEER)]), dict(bob=.18 * abs(math.sin(lt * 7)))), smile=1)
        guy(S, 'jawed', P=gest(st, [(0, REST), (.2, pz(armL=(2.3, .5, .3)))]), smile=.8)
        img = done(S)
        it = [(n, col) for n, col, t_ in (('ROMANTIC', PINK, tr), ('AMBITIOUS', YEL, ta)) if lt > t_]
        return chips(img, it, k=st / .3)
    # empty: high angle, everybody small, the counter says 0
    c = cam(k, ((0, 6.0, 6.5), (0, 1.2, .2), 46), ((0, 6.6, 7.2), (0, 1.1, .2), 48), pb=1.0)
    S = scene(c); SX.office2(S, lt)
    for nm in FOUND: guy(S, nm, P=gest(st, [(0, REST), (.1, SLUMP)]), smile=-1)
    img = done(S)
    img = holo(img, S, (0, 3.2, 1.2), pan_big('VISITORS', '0', 'online now', RED, RED, 'LIVE', RED, 84), (420, 180), k=st / .25, col=RED)
    return chips(img, [('ROMANTIC', PINK), ('AMBITIOUS', YEL), ('EMPTY', RED)])

# ================================================================== s06 zero users + Craigslist $20
def cl_tex():
    def d(P):
        P.rect((0, 0, P.w, P.h), (246, 244, 250, 255))
        P.rect((0, 0, P.w, 60), (110, 40, 150, 255)); P.text(24, 30, 'craigslist  >  los angeles  >  gigs', 20, WHT, 'lm', 'xb')
        P.text(24, 100, 'Women 18-35: upload a dating video', 24, (40, 20, 90), 'lm', 'xb')
        P.text(24, 140, 'Get $20 for every video you post on', 18, (60, 60, 80), 'lm', 'semi')
        P.text(24, 168, 'our new site. Easy money!', 18, (60, 60, 80), 'lm', 'semi')
        P.rr((24, 210, 210, 290), 12, fill=(64, 200, 110, 255)); P.text(117, 250, '$20', 44, WHT, 'mm', 'black')
        P.text(240, 250, 'compensation: $20 / video', 18, (60, 60, 80), 'lm', 'semi')
        P.text(24, 340, 'posted: 2005-03-04  •  reply to: tunein@...', 15, (120, 120, 140), 'lm', 'semi')
    return paint_tex('cl', d, (640, 400), (246, 244, 250))
@shot('s06')
def s06(u, lt, Tn):
    to = Wd('s06', 'offered', 1.0) - .25; tt = Wd('s06', 'twenty', 3.4) - .2
    i, st, sd = sub(lt, [0, to, tt])
    k = st / sd
    if i == 0:   # zero users: monitor + big 0
        c = cam(k, ((-1.3, 2.27, 1.18), (-2.5, 1.67, -1.92), 44), ((-1.7, 2.07, .68), (-2.5, 1.67, -1.92), 40))
        S = scene(c); SX.office2(S, lt)
        guy(S, 'steve', SEAT, PI * .95, P=sitp(pz(armL=(.9, .1, 1.2), armR=(.9, .1, 1.2), head=(.25, 0, 0), torso=(.15, 0))))
        img = done(S)
        return holo(img, S, (-2.5, 2.3, -1.92), pan_big('REGISTERED USERS', '0', 'since Feb 14', RED, RED, 'LIVE', RED, 96), (440, 200), k=st / .25, col=RED, top=230)
    if i == 1:   # over-the-shoulder: Steve posts the Craigslist ad
        c = cam(k, ((-1.05, 2.57, .58), (-2.55, 1.62, -1.92), 42), ((-1.25, 2.47, .28), (-2.55, 1.62, -1.92), 40), pb=1.2)
        S = scene(c); SX.office2(S, lt)
        guy(S, 'steve', SEAT, PI * .95, P=sitp(typing(lt)))
        monitor(S, cl_tex())
        img = done(S)
        return chips(img, [('0 USERS', RED), ('CRAIGSLIST', (170, 110, 255))], k=st / .3)
    # Chad holds up a $20 bill
    p = (-.4, 0, .9)
    c = cam(k, orbit(HEAD(p, 2.4), 2.6, .3, .1, .2, 0, 38, .5), orbit(HEAD(p, 2.4), 2.2, .1, -.05, .15, 1, 36, .55))
    S = scene(c); SX.office2(S, lt)
    P = gest(st, [(0, REST), (.05, pz(armR=(1.25, -.05, .7), armL=(.4, .2, 1.2), head=(-.05, .15, 0)))], 3.0, .35)
    h = guy(S, 'chad', p, .1, P=P, talk=True, smile=.8, brow=.5)
    bill(S, tuple(h['hand_r'] + V(0, .12, .06)), Ry(.1) @ Rz(.25 * math.sin(lt * 3)), 1.3)
    img = done(S)
    def pan(P):
        P.header('CRAIGSLIST OFFER', GRN, 'LA AREA', GRN)
        P.text(40, 100, '$20', 64, GRN, 'lm', 'black')
        P.text(190, 86, 'to upload', 18, WHT, 'lm', 'xb'); P.text(190, 114, 'a dating video', 18, WHT, 'lm', 'xb')
        P.wave(40, 152, P.w - 40, 6, GRN, 7, 0.0)
    img = holo(img, S, (p[0], 3.15, p[2]), pan, (520, 170), k=st / .3, col=GRN)
    return chips(img, [('0 USERS', RED), ('$20 OFFER', GRN)])

# ================================================================== s07 nobody took it
@shot('s07')
def s07(u, lt, Tn):
    tn = Wd('s07', 'not', 1.3) - .1; to = Wd('s07', 'ouch', 2.25) - .1
    i, st, sd = sub(lt, [0, tn, to])
    k = st / sd
    if i == 0:   # the $20 bill alone on the desk
        c = cam(k, ((-2.7, 1.8, -1.0), (-2.95, 1.1, -1.75), 40), ((-2.8, 1.65, -1.25), (-2.95, 1.1, -1.75), 36), pb=2.0)
        S = scene(c); SX.office2(S, lt)
        bill(S, (-2.95, 1.072, -1.75), Rx(-PI / 2) @ Rz(.3 + .02 * math.sin(lt * 2)), 1.2)
        img = done(S)
        return holo(img, S, (-2.95, 1.15, -1.75), pan_big('TAKERS', '0', '$20 still unclaimed', RED, RED, None, None, 90), (420, 190), k=st / .25, col=RED, top=240)
    if i == 1:   # wide: tumbleweed, slumped trio
        c = cam(k, ((-2.5, 1.2, 6.2), (0, 1.8, .6), 46), ((-1.5, 1.1, 5.8), (0, 1.9, .6), 44), pb=1.0)
        S = scene(c); SX.office2(S, lt)
        for nm in FOUND: guy(S, nm, P=SLUMP, smile=-1, brow=-.6)
        x = lerp(-4, 3, st / sd)
        S.rs.cvx(V(x, .35, 2.4), CL.cvx.hull([(math.cos(a) * .32, math.sin(a) * .32, z) for a in np.linspace(0, 6, 7) for z in (-.25, .25)] + [(0, 0, .33), (0, 0, -.33)]), M('#9a7a4a', .1), Rz(-lt * 5) @ Ry(.4))
        img = done(S)
        return chips(img, [('NOT ONE PERSON', RED)], k=st / .3)
    p = FOUND['steve']
    c = cam(k, ((.6, 2.4, 2.6), (p[0], 2.7, p[2]), 38), ((.4, 2.4, 2.2), (p[0], 2.72, p[2]), 34))
    S = scene(c, shake=.04 * cl(1 - st / .5)); SX.office2(S, lt)
    guy(S, 'steve', p, .15, P=gest(st, [(0, SLUMP), (.02, FACEPALM)], 3.5, .3), smile=-1, brow=-.7)
    img = done(S)
    return bubble(img, S, (p[0] + .1, 3.05, p[2]), 'OUCH.', k=st / .2, sz=44, col=RED, who='STEVE')

# ================================================================== s08 drop love: upload ANY video
@shot('s08')
def s08(u, lt, Tn):
    td = Wd('s08', 'dropped', .9) - .3; tr = Wd('s08', 'new', 2.65) - .15; ta = Wd('s08', 'upload', 3.4) - .15
    i, st, sd = sub(lt, [0, tr, ta])
    k = st / sd
    if i == 0:   # Chad swipes the heart away
        p = (-.5, 0, .9)
        c = cam(k, orbit(HEAD(p, 2.5), 2.6, -.4, -.2, .1, 0, 38, .45), orbit(HEAD(p, 2.5), 2.3, -.2, -.05, .1, 1, 38, .5))
        S = scene(c); SX.office2(S, lt)
        P = gest(lt, [(0, pz(armR=(1.3, .3, .5))), (td + .3, pz(armR=(1.4, -.6, .2), torso=(0, .08)))], 3.2, .35)
        guy(S, 'chad', p, -.15, P=P, talk=True)
        img = done(S)
        def pan(P):
            kk = cl((lt - td - .3) / .4)
            P.header('FEATURES', CYAN)
            P.row(54, 'Video upload', 'KEEP', GRN, GRN)
            P.row(92, 'Dating / matching', 'DELETED' if kk > .5 else 'ON', RED if kk > .5 else PINK, PINK)
            if kk > .5: P.rect((40, 92 + 15, 40 + (P.w - 120) * min(1, kk * 1.5 - .5), 92 + 17), RED + (255,))
            heart(P, P.w - 70 + 60 * kk, 160, 18, PINK + (int(255 * (1 - kk)),))
        return holo(img, S, (p[0], 3.15, p[2]), pan, (520, 190), k=lt / .3)
    if i == 1:   # NEW RULE: low angle, Steve slams the desk
        p = (0, 0, .9)
        c = cam(k, ((.3, 1.5, 3.2), (0, 2.6, .9), 44), ((.2, 1.4, 2.8), (0, 2.7, .9), 42))
        S = scene(c, shake=.05 * cl(1 - st / .3)); SX.office2(S, lt)
        guy(S, 'steve', p, 0, P=gest(st, [(0, REST), (.02, pz(armR=(1.6, .1, .1), armL=(.3, .2, .5), head=(-.12, 0, 0)))], 3.4, .3), talk=True, brow=.6)
        img = done(S)
        return tag(img, 360, 300, 'NEW RULE', CYAN, 40, k=st / .2)
    c = cam(k, orbit((0, 1.8, .9), 5.2, -.5, .3, .9, 0, 42, .6), orbit((0, 1.8, .9), 4.8, .3, .55, .8, 1, 42, .6), pb=1.1)
    S = scene(c); SX.office2(S, lt)
    guy(S, 'chad', P=gest(st, [(0, REST), (.1, CHEER)]), smile=1)
    guy(S, 'steve', P=padd(gest(st, [(0, REST), (.05, POINT)]), dict(bob=.0)), smile=1, talk=True)
    guy(S, 'jawed', P=padd(gest(st, [(0, REST), (.2, CHEER)]), dict(bob=.15 * abs(math.sin(lt * 7)))), smile=1)
    img = done(S)
    def pan(P):
        P.header('UPLOAD', CYAN, 'ANY VIDEO', GRN)
        items = [('Cats', 'OK'), ('Music', 'OK'), ('Vlogs', 'OK'), ('Anything', 'OK')]
        for j, (a, b) in enumerate(items):
            if st > j * .3: P.row(54 + j * 36, a, b, GRN, CYAN)
    img = holo(img, S, (0, 3.15, 1.2), pan, (520, 210), k=st / .3)
    return chips(img, [('ANY VIDEO', GRN), ('FREE', CYAN)], k=st / .3)

# ================================================================== zoo (daytime)
DAY = dict(sky=('#5fb0ff', '#dff1ff'), sun=(-.5, .75, .45), sun_col='#fff2dc', amb_col='#9ab4d8', fog=.004, fogc='#cfe6ff')
def tree(S, x, z, s=1.0, seed=0):
    rng = random.Random(seed + int(x * 10) + int(z * 7))
    S.rs.cvx(V(x, 1.0 * s, z), PM._tbox(.16 * s, .16 * s, 1.0 * s, .8), M('#6a4428'))
    for j in range(3):
        S.rs.cvx(V(x + rng.uniform(-.4, .4) * s, (2.4 + j * .6) * s, z + rng.uniform(-.3, .3) * s), PM.blob(rng, (1.0 - j * .2) * s, 14, (1, .8, 1)), M(('#3f8a44', '#4a9a4c', '#58aa52')[j], .05))
def elephant(S, p, yaw=0.0, lt=0.0, s=1.0):
    Yw = Ry(yaw); O = V(*p)
    def Wp(q): return O + Yw @ (V(*q) * s)
    g = '#8c92a6'; g2 = '#7a8094'
    S.rs.cvx(Wp((0, 2.2, 0)), CL.cvx.hull(np.array([(sx * w, y, z) for sx in (-1, 1) for y, z, w in ((.9, 1.4, .8), (.9, -1.5, .8), (-.8, 1.4, .95), (-.8, -1.5, .9), (0, 1.65, 1.1), (0, -1.7, 1.05), (1.0, 0, .9), (-.95, 0, 1.0))]) * s), M(g, .05), Yw)
    for sx in (-1, 1):
        for sz in (-1, 1):
            ph = math.sin(lt * 2 + sx + sz * 2) * .05
            S.rs.cvx(Wp((sx * .6, .75, sz * 1.0 + ph)), PM._tbox(.3 * s, .3 * s, .75 * s, .95), M(g2, .05), Yw)
    hb = Wp((0, 2.7, 1.85)); Rh = Yw @ Rx(.1 * math.sin(lt * 1.2))
    S.rs.cvx(hb, CL.cvx.hull(np.array([(sx * .7, .6, -.5) for sx in (-1, 1)] + [(sx * .75, -.4, -.5) for sx in (-1, 1)] + [(sx * .55, .5, .5) for sx in (-1, 1)] + [(sx * .45, -.55, .45) for sx in (-1, 1)] + [(0, .75, 0), (0, -.65, .2)]) * s), M(g, .05), Rh)
    for sx in (-1, 1):
        S.rs.cvx(hb + Rh @ V(sx * .9, .05, -.25) * s, CL.cvx.hull(np.array([(0, .6, 0), (sx * .55, .4, -.1), (sx * .6, -.3, -.1), (sx * .1, -.7, 0), (0, 0, .06), (sx * .3, 0, -.08)]) * s), M('#9aa0b4', .05), Rh @ Ry(sx * (.3 + .25 * math.sin(lt * 4 + sx))))
        S.rs.pbox(hb + Rh @ V(sx * .33, .2, .52) * s, V(.06, .07, .02) * s, M('#141418', .3), Rh)
        S.rs.cvx(hb + Rh @ V(sx * .35, -.4, .5) * s, CL.cvx.hull(np.array([(0, 0, 0), (.06, 0, 0), (0, .06, 0), (.02, -.15, .4)]) * s), M('#f4efe0', .2), Rh @ Rx(.3))
    q = hb + Rh @ V(0, -.25, .5) * s; R = Rh @ Rx(.25)
    for i in range(9):
        R = R @ Rx(.12 + .1 * math.sin(lt * 2.2 - i * .5)) @ Rz(.06 * math.sin(lt * 1.7 - i * .4))
        L = .26 * s
        S.rs.cvx(q + R @ V(0, -L / 2, 0), PM._tbox((.2 - i * .012) * s, (.2 - i * .012) * s, L / 2 + .01, .92), M(g, .05), R)
        q = q + R @ V(0, -L, 0)
    return q
def zoo_set(S, lt):
    for i in range(14): S.rs.pbox(V(-7 + i * 1.1, .6, 2.6), V(.05, .6, .05), M('#6a4a2a'))
    S.rs.pbox(V(0, 1.05, 2.6), V(7.5, .05, .05), M('#6a4a2a')); S.rs.pbox(V(0, .5, 2.6), V(7.5, .05, .05), M('#6a4a2a'))
    for x, z, s in ((-5, -6, 1.3), (5.5, -5, 1.5), (-2, -10, 1.8), (3, -12, 2.0), (-8, -3, 1.1), (8, -2, 1.2), (0, -15, 2.2)): tree(S, x, z, s)
    S.rs.pbox(V(0, 2, -22), V(30, 3, 1), M('#7dbb6a', .05))
    S.box(V(-4.2, 2.2, 3.0), V(1.3, .4, .06), None, '#ffffff', tex=world.img_tex,
          tp={'img': np.asarray(world.textimg(['SAN DIEGO ZOO'], size=(512, 128), bg='#2f6a3a', fg='#fff6d0', border='#1f4a2a', fs=48).convert('RGBA'), np.float32) / 255})
    S.rs.pbox(V(-4.2, 1.0, 3.0), V(.06, 1.0, .06), M('#5a3a20'))
def zoo_gate(S, lt):
    for sx in (-1, 1):
        S.rs.pbox(V(sx * 2.4, 2.2, 0), V(.35, 2.2, .35), M('#a0784a', .1))
        S.rs.cvx(V(sx * 2.4, 4.6, 0), CL.cvx.hull([(a, b, c) for a in (-.45, .45) for b in (0, .2) for c in (-.45, .45)] + [(0, .6, 0)]), M('#5a8a3a', .1))
    S.box(V(0, 4.1, 0), V(2.2, .55, .12), None, '#ffffff', tex=world.img_tex,
          tp={'img': np.asarray(world.textimg(['SAN DIEGO ZOO'], size=(640, 160), bg='#2f6a3a', fg='#fff6d0', border='#ffd27a', fs=64).convert('RGBA'), np.float32) / 255})
    for x, z, s in ((-5, -4, 1.3), (4.5, -5, 1.6), (-1, -9, 1.9), (6, -1, 1.1), (-6.5, 1, 1.0)): tree(S, x, z, s)
def zoo_g():
    a = r3.hexc('#8fcf6a'); b = r3.hexc('#86c562'); p_ = r3.hexc('#d8c08a')
    def f(x, z):
        k = ((np.floor(x / 2.5) + np.floor(z / 2.5)) % 2 == 0)
        col = np.where(k[:, None], a[None], b[None])
        path = (np.abs(z - 4.2) < 1.1) | ((np.abs(x) < 1.2) & (z > 4))
        return np.where(path[:, None], p_[None], col).astype(np.float32)
    return f
def zscene(c, shake=0.0):
    return SX.scene2(c, SX.DAY2, shake=shake, lt=CUR[0])
FILMP = FILM
@shot('s09')
def s09(u, lt, Tn):
    tj = Wd('s09', 'jawed', 1.3) - .15; tp = Wd('s09', 'points', 2.65) - .2; ts = Wd('s09', 'and', 4.85) - .1
    i, st, sd = sub(lt, [0, tj, tp, ts])
    k = st / sd
    if i == 0:   # zoo entrance establishing
        c = cam(k, ((1.2, 1.8, 11.0), (0, 3.2, 0), 44), ((.4, 2.2, 9.0), (0, 3.4, 0), 42), pb=1.3)
        S = zscene(c); SX.zoo2(S, lt)
        p, mv = walk_in(lt, 0, tj + .3, (-1.0, 0, 6.5), (-.2, 0, 3.0))
        guy(S, 'jawed', p, PI, P=walkp(lt), ph=2)
        img = done(S, SX.zoo_ground2(CUR[0]), dof=(9.0, .06))
        return chips(img, [('APRIL 23, 2005', CYAN), ('SAN DIEGO ZOO', GRN)], k=st / .3)
    if i == 1:   # tracking side shot: Jawed walking with the camcorder
        x = lerp(-3.5, -1.2, st / sd)
        jp = (x, 0, 4.2)
        c = cam(k, ((x - .6, 2.4, 7.4), (x + .3, 2.2, 4.0), 42), ((x - .2, 2.4, 7.0), (x + .5, 2.2, 4.0), 40))
        S = zscene(c); SX.zoo2(S, lt); elephant(S, (1.3, 0, -2.5), -.5, lt)
        guy(S, 'jawed', jp, PI / 2, P=padd(walkp(lt), pz(armR=(.4, .1, 1.0))), smile=.6)
        Rj = Ry(PI / 2)
        camcorder(S, tuple(V(*jp) + Rj @ V(.55, 1.5, .3)), Rj)
        img = done(S, SX.zoo_ground2(CUR[0]), dof=(5.0, .06))
        return chips(img, [('APRIL 23, 2005', CYAN), ('SAN DIEGO ZOO', GRN)])
    jp = (-.6, 0, 4.2)
    yaw = PI * .9
    if i == 2:   # over the shoulder: he points the camera at the elephants
        c = cam(k, ((-2.8, 3.6, 7.8), (.9, 2.2, -2.0), 42), ((-2.4, 3.5, 7.3), (1.0, 2.3, -2.0), 40), pb=1.0)
        S = zscene(c); SX.zoo2(S, lt)
        elephant(S, (1.3, 0, -2.5), -.5, lt); elephant(S, (4.6, 0, -5.5), -.9, lt + 1.3, .85)
        guy(S, 'jawed', jp, yaw, P=gest(st, [(0, pz(armR=(.4, .1, 1.0))), (.05, FILMP)]), ph=2)
        Rj = Ry(yaw); camcorder(S, tuple(V(*jp) + Rj @ V(.0, 2.6, .55)), Rj)
        img = done(S, SX.zoo_ground2(CUR[0]), dof=(7.0, .06))
        return tag(img, 560, 330, 'REC', RED, 26, k=st / .2)
    # POV through the viewfinder
    c = cam(k, ((-.6, 2.7, 5.4), (1.3, 2.5, -2.5), 36), ((-.55, 2.7, 5.0), (1.3, 2.6, -2.5), 32), pb=1.0)
    S = zscene(c); SX.zoo2(S, lt); elephant(S, (1.3, 0, -2.5), -.5, lt)
    img = done(S, SX.zoo_ground2(CUR[0]), dof=(6.0, .03))
    pil = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pil)
    for (x, y, sx, sy) in ((60, 260, 1, 1), (660, 260, -1, 1), (60, 1180, 1, -1), (660, 1180, -1, -1)):
        d.line([(x, y), (x + 60 * sx, y)], fill=(255, 255, 255, 255), width=5); d.line([(x, y), (x, y + 60 * sy)], fill=(255, 255, 255, 255), width=5)
    if (lt * 2) % 1 < .6: d.ellipse((80, 290, 106, 316), fill=(255, 40, 40, 255))
    d.text((118, 303), 'REC  00:00:0%d' % min(9, int(st * 3)), font=fnt(26, 'xb'), fill=(255, 255, 255, 255), anchor='lm')
    img = np.array(pil.convert('RGB'))
    return img

@shot('s10')
def s10(u, lt, Tn):
    tr = Wd('s10', 'really', .6) - .2; tn = Wd('s10', 'nineteen', 2.8) - .15; th = Wd('s10', 'history', 5.0) - .15
    i, st, sd = sub(lt, [0, tr, tn, th])
    k = st / sd
    jp = (-.6, 0, 4.2)
    if i == 0:   # Jawed to camera
        c = cam(k, ((-.9, 2.75, 6.6), (-.5, 2.7, 4.2), 36), ((-.8, 2.75, 6.2), (-.5, 2.72, 4.2), 34))
        S = zscene(c); SX.zoo2(S, lt); elephant(S, (1.3, 0, -2.5), -.5, lt + 5)
        guy(S, 'jawed', jp, .1, P=gest(st, [(0, FILMP), (.05, pz(armR=(.9, .4, 1.3), armL=(1.3, .2, 1.5)))]), talk=True, smile=.4)
        img = done(S, SX.zoo_ground2(CUR[0]), dof=(2.4, .1))
        return bubble(img, S, (-.6, 3.25, 4.2), 'They have...', k=st / .25, sz=30, who='JAWED')
    if i == 1:   # the trunk: really really really long
        c = cam(k, ((-.4, 2.3, 4.2), (1.2, 2.3, -.8), 42), ((-.1, 1.8, 3.8), (1.25, 1.6, -.8), 42), pb=1.2)
        S = zscene(c); SX.zoo2(S, lt)
        elephant(S, (1.3, 0, -2.5), -.3, lt * 1.6 + 5)
        img = done(S, SX.zoo_ground2(CUR[0]), dof=(4.0, .06))
        nr = sum(1 for j in range(3) if st >= Wd('s10', 'really', .6, j) - tr - .05)
        txt = '"...' + ', '.join(['really'] * max(1, nr)) + ('\nlong trunks"' if st > Wd('s10', 'long', 1.8) - tr - .1 else '')
        return bubble(img, S, (1.0, 3.0, -.6), txt, k=st / .2, sz=28, who='JAWED', dy=-80)
    if i == 2:   # 19 seconds
        c = cam(k, orbit((-.6, 2.0, 4.2), 3.8, .5, .2, .6, 0, 40, .5), orbit((-.6, 2.0, 4.2), 3.4, .2, .05, .5, 1, 40, .5), pb=1.3)
        S = zscene(c); SX.zoo2(S, lt); elephant(S, (1.3, 0, -2.5), -.5, lt + 5)
        guy(S, 'jawed', jp, .3, P=gest(st, [(0, REST), (.1, pz(armR=(1.6, .3, .2), head=(0, .2, 0)))]), talk=True, smile=.8)
        img = done(S, SX.zoo_ground2(CUR[0]), dof=(3.8, .06))
        sec = min(19, int(st / (sd * .8) * 19))
        def pan(P):
            P.header('VIDEO LENGTH', CYAN, 'THAT\'S IT', YEL)
            P.big(P.w / 2, 100, '0:%02d' % sec, 64)
            P.rr((30, 150, P.w - 30, 160), 5, fill=(255, 255, 255, 40)); P.rr((30, 150, 30 + (P.w - 60) * sec / 19, 160), 5, fill=RED + (255,))
        return holo(img, S, (-.6, 3.15, 4.2), pan, (480, 180), k=st / .3)
    # HISTORY: low angle hero shot
    c = cam(k, ((-1.6, 1.5, 7.4), (-.3, 2.0, 2.0), 46), ((-1.2, 1.4, 6.8), (-.2, 2.05, 2.0), 44), pb=1.5)
    S = zscene(c); SX.zoo2(S, lt); elephant(S, (1.3, 0, -2.5), -.5, lt + 5)
    guy(S, 'jawed', jp, .25, P=gest(st, [(0, REST), (.1, pz(armL=(2.5, .3, .3), armR=(.3, .2, .6), head=(-.15, 0, 0)))]), smile=1)
    img = done(S, SX.zoo_ground2(CUR[0]), dof=(3.0, .05))
    img = holo(img, S, (-.6, 3.2, 4.2), pan_big('ARCHIVE', 'VIDEO #1', 'the first upload ever', YEL, WHT, 'HISTORY', YEL, 58), (480, 170), k=st / .3, col=YEL)
    return chips(img, [('19 SECONDS', CYAN), ('HISTORY', YEL)], k=st / .3)

# ================================================================== s11 first video ever (player)
def player_tex(t, pr):
    def d(P):
        P.rect((0, 0, P.w, P.h), (18, 18, 22, 255))
        P.rect((0, 0, P.w, 290), (70, 130, 60, 255)); P.rect((0, 200, P.w, 290), (110, 150, 80, 255))
        P.rect((240, 110, 380, 210), (140, 146, 166, 255)); P.rect((360, 80, 440, 160), (140, 146, 166, 255)); P.rect((420, 140, 440, 240), (140, 146, 166, 255))
        P.rect((0, 290, P.w, 296), (90, 90, 110, 255)); P.rect((0, 290, P.w * pr, 296), (255, 40, 50, 255))
        P.text(20, 330, 'Me at the zoo', 30, WHT, 'lm', 'xb'); P.text(20, 370, 'jawed  •  0:19', 18, (190, 200, 230), 'lm', 'semi')
    return paint_tex('pl', d, (640, 400), static=False, t=t)
@shot('s11')
def s11(u, lt, Tn):
    te = Wd('s11', 'no', 2.15) - .15; tt = Wd('s11', 'thumbnail', 3.18) - .25; ts = Wd('s11', 'smash', 4.0) - .25
    i, st, sd = sub(lt, [0, te, tt, ts])
    k = st / sd
    if i == 0:   # monitor plays "Me at the zoo"
        c = cam(k, ((-1.6, 2.45, .2), (-2.5, 1.65, -1.92), 46), ((-2.1, 2.3, -.6), (-2.5, 1.6, -1.92), 42))
        S = scene(c); SX.office2(S, lt)
        monitor(S, player_tex(lt, cl(lt / 5.5)))
        img = done(S)
        return chips(img, [('VIDEO #1', YEL), ('ME AT THE ZOO', CYAN)], k=st / .3)
    nm = ('chad', 'steve', 'jawed')[i - 1]
    p = FOUND[nm]
    side = (-.35, .3, .4)[i - 1]
    c = cam(k, orbit(HEAD(p, 2.62), 2.0, side, side * .5, .05, 0, 36, .28), orbit(HEAD(p, 2.62), 1.7, side * .5, side * .3, .05, 1, 34, .3), pb=1.9)
    S = scene(c); SX.office2(S, lt)
    if nm == 'chad': P = gest(st, [(0, REST), (.05, pz(armR=(1.2, .5, 1.6), armL=(1.2, .5, 1.6), head=(0, 0, .12)))]); kw = dict(brow=.6, smile=-.5)
    elif nm == 'steve': P = gest(st, [(0, REST), (.05, SHRUG)]); kw = dict(brow=.5, smile=.3)
    else: P = gest(st, [(0, REST), (.05, pz(armR=(2.2, .4, .4), head=(-.1, -.1, 0)))]); kw = dict(smile=1)
    guy(S, nm, p, yaw_to(p, c[0]) * .5, P=P, talk=(nm == 'jawed'), **kw)
    img = done(S)
    it = [('NO EDITING', RED), ('NO THUMBNAIL', RED), ('NO LIKE BUTTON', RED)][:i]
    if nm == 'jawed':
        def pan(P):
            P.header('SMASH THAT LIKE', RED, '2005', RED)
            P.rr((30, 56, 150, 126), 12, fill=(255, 255, 255, 14), ol=(255, 255, 255, 120), wd=1.5)
            P.poly([(60, 110), (60, 80), (75, 80), (90, 60), (100, 64), (96, 80), (120, 80), (116, 110)], fill=(255, 255, 255, 255))
            P.line([(36, 62), (144, 120)], RED + (255,), 6); P.line([(144, 62), (36, 120)], RED + (255,), 6)
            P.text(176, 90, 'did not exist yet', 20, WHT, 'lm', 'xb')
        img = holo(img, S, (p[0], 3.1, p[2]), pan, (480, 150), k=st / .3, col=RED)
    return chips(img, it, k=1)

# ================================================================== s12 everything gets uploaded
def cat3d(S, p, lt, yaw=0.0, s=1.0):
    Yw = Ry(yaw); O = V(*p); g = '#f0a040'
    def Wp(q): return O + Yw @ (V(*q) * s)
    S.rs.pbox(Wp((0, .32, 0)), V(.18, .14, .32) * s, M(g), Yw)
    S.rs.cvx(Wp((0, .5, .36)), CL.cvx.hull(np.array([(sx * .16, y, z) for sx in (-1, 1) for y in (-.12, .12) for z in (-.12, .1)] + [(0, -.04, .16)]) * s), M(g), Yw)
    for sx in (-1, 1):
        S.rs.cvx(Wp((sx * .1, .66, .36)), CL.cvx.hull(np.array([(-.05, 0, -.03), (.05, 0, -.03), (0, 0, .03), (0, .1, 0)]) * s), M(g), Yw)
        S.rs.pbox(Wp((sx * .07, .52, .47)), V(.025, .03, .01) * s, M('#101010'), Yw)
        for sz in (-1, 1): S.rs.pbox(Wp((sx * .11, .1, sz * .22 + .05 * math.sin(lt * 14 + sx + sz))), V(.04, .1, .04) * s, M(g), Yw)
    S.rs.pbox(Wp((0, .5, -.4)), V(.03, .2, .03) * s, M(g), Yw @ Rx(.5 + .3 * math.sin(lt * 5)))
def upl_panel(lbl, col, art, n):
    def f(P):
        P.header(lbl, col, n, col)
        art(P)
    return f
def a_cat(P):
    w = P.w
    P.ell((w / 2 - 50, 50, w / 2 + 50, 140), fill=(240, 160, 64, 255))
    P.poly([(w / 2 - 50, 80), (w / 2 - 38, 36), (w / 2 - 12, 62)], fill=(240, 160, 64, 255)); P.poly([(w / 2 + 50, 80), (w / 2 + 38, 36), (w / 2 + 12, 62)], fill=(240, 160, 64, 255))
    for sx in (-1, 1): P.ell((w / 2 + sx * 22 - 7, 82, w / 2 + sx * 22 + 7, 100), fill=(20, 20, 20, 255))
def a_fail(P):
    w = P.w
    P.rect((w / 2 - 70, 130, w / 2 + 70, 142), (160, 160, 180, 255))
    P.ell((w / 2 - 20, 50, w / 2 + 20, 90), fill=(240, 200, 160, 255)); P.line([(w / 2, 90), (w / 2 + 40, 128)], (80, 160, 255, 255), 14)
    P.text(w / 2 + 64, 66, '!!', 36, RED, 'mm', 'black')
def a_dog(P):
    w = P.w
    P.rect((w / 2 - 60, 100, w / 2 + 60, 142), (255, 140, 180, 255)); P.rect((w / 2 - 60, 92, w / 2 + 60, 102), (255, 240, 240, 255))
    for j in range(3):
        P.rect((w / 2 - 30 + j * 30 - 3, 64, w / 2 - 30 + j * 30 + 3, 94), (120, 200, 255, 255)); P.ell((w / 2 - 30 + j * 30 - 6, 50, w / 2 - 30 + j * 30 + 6, 64), fill=(255, 200, 60, 255))
@shot('s12')
def s12(u, lt, Tn):
    tc, tf, td = Wd('s12', 'cats', 3.4) - .15, Wd('s12', 'fails', 3.7) - .1, Wd('s12', 'their', 4.2) - .1
    i, st, sd = sub(lt, [0, tc, tf, td])
    k = st / sd
    if i == 0:   # uploads pour in: wide orbit, counter climbing
        c = cam(k, ((-1.3, 3.1, 9.4), (-.4, 3.1, 0), 42), ((.2, 3.05, 8.9), (-.4, 3.1, 0), 42), pb=1.0)
        S = scene(c); SX.office2(S, lt, fg_desk=True)
        guy(S, 'chad', P=gest(st, [(0, REST), (.3, pz(armR=(2.0, .3, .5)))]), smile=1)
        guy(S, 'steve', P=gest(st, [(0, REST), (1.0, CHEER)]), smile=1, eyes='wide')
        guy(S, 'jawed', P=gest(st, [(0, REST), (.6, pz(armL=(1.5, .3, .5)))]), smile=1)
        img = done(S)
        n = int(30 * ease(st / sd) ** 2) + 1
        def pan(P):
            P.header('NEW UPLOADS', CYAN, 'LIVE', GRN)
            for j in range(min(4, n)):
                P.row(54 + j * 36, ('cat_jump.mov', 'my_band_live.avi', 'skate_fail.mpg', 'lol.wmv')[j], 'UPLOADED', GRN, CYAN)
        return holo(img, S, MASCOT_FG, pan, (540, 190), k=st / .3, top=222)
    if i == 1:   # cats
        cx_ = lerp(-3.15, -2.1, ease(cl(st / .8)))
        c = cam(k, ((cx_ + .9, 1.8, -.05), (cx_, 1.3, -1.55), 42), ((cx_ + .7, 1.65, -.35), (cx_, 1.3, -1.55), 38), pb=1.9)
        S = scene(c); SX.office2(S, lt)
        cat3d(S, (cx_, 1.065, -1.55), lt, PI / 2 - .3, .6)
        img = done(S)
        return holo(img, S, (cx_, 1.9, -1.55), upl_panel('CATS', YEL, a_cat, '1,204'), (360, 170), k=st / .2, col=YEL)
    if i == 2:   # fails: Steve slips
        p = (0, 0, .9)
        c = cam(k, ((.8, 1.6, 3.6), (0, 2.0, .9), 44), ((.6, 1.5, 3.2), (0, 1.8, .9), 42))
        S = scene(c); SX.office2(S, lt)
        P = gest(st, [(0, REST), (.02, pz(legL=(-.9, 0), legR=(.4, .3), armL=(2.4, .9, .3), armR=(2.0, .9, .2), torso=(-.35, .2), bob=-.15, head=(-.2, 0, .2)))], 3.4, .4)
        guy(S, 'steve', p, .3, P=P, eyes='wide', mouth=.7)
        img = done(S)
        return holo(img, S, (0, 3.0, .9), upl_panel('FAILS', RED, a_fail, '3,950'), (360, 170), k=st / .2, col=RED)
    p = (-.5, 0, .9)
    c = cam(k, orbit(HEAD(p, 2.5), 2.4, .3, .5, .1, 0, 38, .4), orbit(HEAD(p, 2.5), 2.1, .5, .6, .1, 1, 36, .45))
    S = scene(c); SX.office2(S, lt)
    guy(S, 'chad', p, .3, P=gest(st, [(0, REST), (.1, pz(armL=(1.2, .3, 1.8), armR=(1.2, .3, 1.8), torso=(.12, 0), head=(-.1, 0, .1)))]), smile=1, mouth=.4 + .3 * abs(math.sin(lt * 12)))
    img = done(S)
    return holo(img, S, (p[0], 3.1, p[2]), upl_panel("DOG'S BIRTHDAY", PINK, a_dog, '12 views'), (400, 170), k=st / .2, col=PINK)

# ================================================================== s13 a million views a day
@shot('s13')
def s13(u, lt, Tn):
    tg = Wd('s13', 'youtube', 1.0) - .15
    i, st, sd = sub(lt, [0, tg])
    k = st / sd
    if i == 0:   # a few months later: city time-lapse through the window
        c = cam(k, ((.4, 3.3, 6.8), (0, 4.4, -12), 50), ((-.2, 3.2, 5.8), (0, 4.3, -12), 46), pb=1.0)
        S = scene(c); SX.office2(S, lt)
        for j, nm in enumerate(('chad', 'steve', 'jawed')):
            guy(S, nm, (-1.2 + j * 1.2, 0, -1.6 + .3 * (j == 1)), PI + .15 * (j - 1), P=pz(head=(-.15, .2 * (j - 1), 0)))
        img = done(S)
        mo = ('MARCH', 'MAY', 'JULY', 'SEPTEMBER')[min(3, int(st / sd * 4))]
        return holo(img, S, None, pan_big('A FEW MONTHS LATER', mo, '2005', CYAN, WHT, 'TIME-LAPSE', CYAN, 52), (520, 170), k=st / .25, top=300)
    tm = Wd('s13', 'million', 2.5) - tg - .1
    big = st > tm
    c = cam(k, ((.1, 3.1, 9.6), (-.4, 3.1, 0), 42), ((-.8, 3.05, 8.9), (-.4, 3.1, 0), 41), pb=1.0)
    S = scene(c, shake=.04 if big else 0); SX.office2(S, lt, fg_desk=True)
    for j, nm in enumerate(('chad', 'steve', 'jawed')):
        P = padd(CHEER, dict(bob=.28 * abs(math.sin(lt * 7 + j)))) if big else gest(st, [(0, REST), (.1, pz(head=(-.25, 0, 0)))])
        guy(S, nm, P=P, smile=1 if big else .3, eyes='wide', look=(0, 1))
    img = done(S)
    kk = cl(st / (tm + .2)); v = int(1000000 * (kk ** 3)) if not big else 1000000 + int((st - tm) * 23457)
    img = holo(img, S, MASCOT_FG, pan_big('VIEWS PER DAY', '{:,}'.format(v), 'Sept 2005', GRN if big else CYAN, GRN if big else WHT, 'LIVE', GRN, 58), (540, 170), k=st / .3, col=GRN if big else CYAN, top=222)
    if big: img = chips(img, [('1M+ / DAY', GRN), ('GROWING', CYAN)], k=(st - tm) / .3)
    return img

# ================================================================== s14 Google knocks: $1.65B
def door(S, lt, open_=0.0, knock=0.0):
    # partition wall holding the door (right side of the office)
    S.rs.pbox(V(7.48, 5.25, 1.25), V(1.51, 5.25, .1), M('#1a2042'))
    S.rs.pbox(V(5.0, 7.75, 1.25), V(.97, 2.85, .1), M('#1a2042'))
    S.rs.pbox(V(5.0, 2.3, 1.2), V(.75, 2.3, .1), M('#ffe0b0', .1, 1.3))
    S.rs.pbox(V(5.0, 4.75, 1.25), V(.95, .15, .14), M('#1a1f3a')); S.rs.pbox(V(4.15, 2.3, 1.25), V(.12, 2.4, .14), M('#1a1f3a')); S.rs.pbox(V(5.85, 2.3, 1.25), V(.12, 2.4, .14), M('#1a1f3a'))
    R = Ry(open_ * 1.4) @ Rz(.01 * knock)
    S.rs.pbox(V(4.3, 2.2, 1.32) + R @ V(.7, 0, 0), V(.7, 2.2, .06), M('#5a3a2a', .2), R)
    S.rs.pbox(V(4.3, 2.2, 1.25) + R @ V(1.25, 0, .1), V(.06, .06, .06), M('#e0c060', .6), R)
@shot('s14')
def s14(u, lt, Tn):
    tk = Wd('s14', 'knocked', .7) - .3; tp = Wd('s14', 'price', 1.95) - .15; tb = Wd('s14', 'billion', 3.85) - .12
    tk = Wd('s14', 'knocked', .7) - .05; tg = tk - .08
    tw = tk + .6
    i, st, sd = sub(lt, [0, tg, tw, tp, tb])
    k = st / sd
    op = cl((lt - tk - .4) / .4)
    if i == 0:   # Google HQ at night
        c = cam(k, ((-1.5, 2.2, 12.5), (0, 5.4, -6), 46), ((-.8, 2.0, 11.3), (0, 5.6, -6), 46), pb=1.0)
        S = SX.scene2(c, SX.NIGHT_CAMPUS, lt=lt); SX.google_hq(S, lt)
        img = done(S, SX.campus_ground(), dof=(14.0, .06))
        return chips(img, [('GOOGLE', CYAN), ('OCT 2006', YEL)], k=st / .2)
    i -= 1
    if i == 0:   # the door: knock knock
        c = cam(k, ((1.2, 2.8, 8.6), (4.6, 2.5, 1.2), 42), ((1.7, 2.7, 7.8), (4.8, 2.5, 1.2), 40), pb=1.0)
        S = scene(c); SX.office2(S, lt)
        door(S, lt, 0, math.sin(lt * 40) if tk < lt < tk + .8 else 0)
        guy(S, 'jawed', (2.2, 0, .3), .9, P=gest(st, [(0, REST), (.25, pz(head=(0, .5, 0)))]), look=(1, 0))
        img = done(S)
        if lt > tk: img = bubble(img, S, (5.0, 3.3, 1.3), 'KNOCK KNOCK', k=(lt - tk) / .2, sz=34, col=YEL)
        return img
    cx = lerp(5.6, 3.4, ease((lt - tw) / 1.0))
    walking = lt < tw + 1.0
    if i == 1:   # door opens, Google walks in (wide)
        c = cam(k, ((.2, 2.9, 9.6), (3.2, 2.3, 1.4), 44), ((.8, 2.8, 8.8), (3.4, 2.4, 1.4), 42), pb=1.0)
        S = scene(c); SX.office2(S, lt)
        door(S, lt, max(op, cl(st * 3)))
        guy(S, 'ceo', (cx, 0, 1.7), -PI / 2 + .3 if walking else -.6, P=walkp(lt) if walking else REST, smile=.6)
        for nm, pp, yw in (('chad', (.2, 0, .7), .9), ('steve', (1.2, 0, .1), .9), ('jawed', (2.0, 0, -.6), .7)):
            guy(S, nm, pp, yw, P=gest(st, [(0, REST), (.3, pz(head=(0, .3, 0)))]), eyes='wide')
        img = done(S)
        return chips(img, [('GOOGLE', CYAN), ('OCT 2006', YEL)], k=st / .3)
    if i == 2:   # the CEO names a price
        p = (3.4, 0, 1.7)
        c = cam(k, orbit(HEAD(p, 2.7), 2.6, -.9, -.7, .0, 0, 38, .45), orbit(HEAD(p, 2.7), 2.2, -.7, -.55, .0, 1, 36, .5))
        S = scene(c); SX.office2(S, lt); door(S, lt, 1.0)
        guy(S, 'ceo', p, -.7, P=gest(st, [(0, REST), (.1, pz(armR=(1.3, .1, 1.2), armL=(.3, .2, .5)))]), talk=True, smile=.6)
        img = done(S)
        def pan(P):
            P.header('GOOGLE OFFER', CYAN, 'ACQUISITION', YEL)
            P.big(P.w / 2, 98, '$ %s' % ('1.65' if st > Wd('s14', 'six', 3.1) - tp else ('1.6' if st > Wd('s14', 'point', 2.6) - tp else '1')), 64, GRN)
            P.text(P.w / 2, 148, '...', 22, (190, 210, 240), 'mm', 'xb')
        return holo(img, S, (p[0], 3.25, p[2]), pan, (480, 170), k=st / .3)
    # BILLION: shocked faces, low angle zoom
    c = cam(k, ((1.1, 1.7, 4.2), (1.2, 2.7, .1), 46), ((1.15, 1.8, 3.4), (1.2, 2.75, .1), 40), pb=1.3)
    S = scene(c, shake=.06 * cl(1 - st / .8)); SX.office2(S, lt)
    for nm, pp, yw in (('chad', (.2, 0, .7), .5), ('steve', (1.2, 0, .1), .4), ('jawed', (2.1, 0, .4), -.3)):
        guy(S, nm, pp, yw, P=gest(st, [(0, REST), (.02, SHOCK)], 3.4, .3), eyes='wide', mouth=.8)
    img = done(S)
    img = holo(img, S, (1.2, 3.3, .1), pan_big('GOOGLE OFFER', '$1,650,000,000', 'in Google stock', GRN, GRN, 'BILLION', GRN, 46), (580, 170), k=1)
    img = chips(img, [('1.65 BILLION', GRN), ('IN STOCK', YEL)], k=st / .3)
    return shakexy(flash(img, .5 * cl(1 - st / .15)), 10 * math.exp(-st * 6), lt)

# ================================================================== s15 never made a profit
@shot('s15')
def s15(u, lt, Tn):
    tn = Wd('s15', 'never', 1.0) - .1; tp = Wd('s15', 'single', 1.75) - .1
    i, st, sd = sub(lt, [0, tp])
    k = st / sd
    if i == 0:
        p = (3.2, 0, 1.7)
        c = cam(k, ((1.9, 2.8, 6.6), (2.75, 2.45, 1.3), 42), ((2.2, 2.7, 5.9), (2.85, 2.5, 1.3), 40), pb=1.15)
        S = scene(c); SX.office2(S, lt); door(S, lt, 1.0)
        guy(S, 'ceo', p, -.7, P=gest(st, [(0, REST), (.1, SHRUG)]), smile=.8, talk=True)
        guy(S, 'steve', (1.4, 0, .5), .8, P=gest(st, [(0, REST), (.3, pz(armL=(.6, .3, 1.8), armR=(.6, .3, 1.8)))]), eyes='wide')
        img = done(S)
        return holo(img, S, (p[0], 3.25, p[2]), pan_big('YOUTUBE INC.', '$0', 'profit so far', RED, RED, 'P&L', RED, 84), (440, 190), k=st / .3, col=RED)
    p = (1.6, 0, .6)
    c = cam(k, orbit(HEAD(p, 2.6), 2.0, .55, .35, .05, 0, 36, .3), orbit(HEAD(p, 2.6), 1.7, .35, .25, .05, 1, 34, .32))
    S = scene(c); SX.office2(S, lt)
    guy(S, 'jawed', p, .3, P=gest(st, [(0, REST), (.1, THINK)]), look=(.4, .3), blink=.5 if (lt % 1.2) < .5 else 0)
    img = done(S)
    def pan(P):
        P.header('BALANCE SHEET', CYAN, '2006', CYAN)
        P.row(54, 'Revenue', '$0', RED, RED); P.row(92, 'Profit', '$0', RED, RED); P.row(130, 'Sale price', '$1.65B', GRN, GRN)
    img = holo(img, S, (p[0], 3.05, p[2]), pan, (480, 184), k=st / .3)
    return chips(img, [('NO PROFIT', RED), ('$1.65B', GRN)])

# ================================================================== s16 recap
@shot('s16')
def s16(u, lt, Tn):
    tp = Wd('s16', 'above', 1.3) - .15; tt = Wd('s16', 'to', 2.5) - .15
    i, st, sd = sub(lt, [0, tp, tt])
    k = st / sd
    if i == 0:   # failed dating app: Chad shrug close
        p = (-.5, 0, .9)
        c = cam(k, orbit(HEAD(p, 2.6), 2.2, -.3, -.1, .1, 0, 36, .35), orbit(HEAD(p, 2.6), 1.9, -.1, 0, .1, 1, 34, .38))
        S = scene(c); SX.office2(S, lt)
        guy(S, 'chad', p, -.1, P=gest(st, [(0, REST), (.05, SHRUG)]), smile=.6)
        img = done(S)
        return holo(img, S, (p[0], 3.1, p[2]), pan_big('FROM', 'FAILED DATING APP', None, PINK, WHT, '2005', PINK, 34), (520, 130), k=st / .25, col=PINK)
    if i == 1:   # pizzeria flash
        c = cam(k, ((-1.0, 2.0, 9.0), (0, 4.0, -4), 48), ((-.4, 2.6, 8.0), (0, 4.6, -4), 46), pb=1.0)
        S = SX.scene2(c, SX.NIGHT_STREET, lt=lt)
        SX.pizzeria_ext2(S, lt)
        img = done(S, SX.street_ground(lt), dof=(10.0, .1))
        return tag(img, 360, 300, 'ABOVE A PIZZERIA', ORG, 30, k=st / .2)
    # to the internet's TV: pull out, trio cheering
    c = cam(k, ((0, 2.6, 5.2), (0, 2.6, .9), 42), ((0, 3.8, 10.5), (0, 3.0, -1), 52), pb=1.0)
    S = scene(c); SX.celebration(S, lt)
    for j, nm in enumerate(FOUND): guy(S, nm, P=padd(CHEER, dict(bob=.15 * abs(math.sin(lt * 6 + j)))), smile=1)
    img = done(S)
    def pan(P):
        P.header("TO THE INTERNET'S TV", CYAN, 'NOW', GRN)
        playbtn(P, 70, 100, 70); P.text(130, 88, 'YouTube', 34, WHT, 'lm', 'black'); P.text(130, 122, 'billions of views / day', 15, (190, 210, 240), 'lm', 'semi')
    return holo(img, S, (0, 3.2, 1.2), pan, (520, 160), k=st / .3)

# ================================================================== s17 end: film an elephant + comment CTA
@shot('s17')
def s17(u, lt, Tn):
    tf = Wd('s17', 'maybe', 2.15) - .15; tw = Wd('s17', 'what', 4.07) - .1
    i, st, sd = sub(lt, [0, tf, tw])
    k = st / sd
    if i == 0:   # "if your first idea flops": Steve talks to us
        p = (0, 0, .9)
        c = cam(k, orbit(HEAD(p, 2.6), 2.3, .25, .05, .1, 0, 36, .35), orbit(HEAD(p, 2.6), 1.9, .05, -.05, .1, 1, 34, .38), pb=2.0)
        S = scene(c); SX.office2(S, lt)
        guy(S, 'steve', p, 0, P=gest(st, [(0, REST), (.1, pz(armR=(1.1, .3, 1.4), armL=(.6, .2, 1.0)))]), talk=True, smile=.5)
        img = done(S)
        return holo(img, S, (p[0], 3.1, p[2]), pan_big('IF YOUR FIRST IDEA', 'FLOPS', None, RED, RED, 'TIP', YEL, 56), (440, 140), k=st / .25, col=RED)
    jp = (-.8, 0, 3.6)
    if i == 1:   # film an elephant
        c = cam(k, ((-4.2, 2.6, 8.6), (.2, 2.4, 1.0), 46), ((-3.0, 2.8, 9.0), (0, 2.5, 1.3), 44), pb=1.0)
        S = zscene(c); SX.zoo2(S, lt); elephant(S, (1.4, 0, -1.6), -.4, lt + 9)
        yj = 2.74
        guy(S, 'jawed', jp, yj, P=FILMP, smile=1)
        camcorder(S, tuple(V(*jp) + Ry(yj) @ V(0, 2.6, .55)), Ry(yj))
        img = done(S, SX.zoo_ground2(CUR[0]), dof=(7.0, .06))
        return chips(img, [('JUST FILM AN ELEPHANT', GRN)], k=st / .3)
    c = cam(k, ((-1.4, 2.8, 8.4), (-.6, 2.6, 3.6), 40), ((-1.0, 2.9, 7.4), (-.6, 2.7, 3.6), 38), pb=1.3)
    S = zscene(c); SX.zoo2(S, lt); elephant(S, (1.4, 0, -1.6), -.4, lt + 9)
    guy(S, 'jawed', jp, .1, P=gest(st, [(0, REST), (.1, wave(lt))]), smile=1, talk=st < 2.0)
    img = done(S, SX.zoo_ground2(CUR[0]), dof=(4.8, .06))
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 82, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 110, P.w - 30, 152), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 131, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    return holo(img, S, (-.8, 3.25, 3.6), pan, (520, 170), k=st / .3, col=YEL)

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
