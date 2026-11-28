"""Episode 5 — GTA 6 broke my town. Shots s01..s28 with internal cuts (avg ~2.2 s per angle)."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/ep8')
from crystal import *
from gtalib import _m
from rend import out

import motionlib as ML
CUR_T = [0.0]
def talk(t, sp=14, a=.55):
    try: return ML.talk_mouth(CUR_T[0], amp=min(1.0, a * 1.5))
    except Exception: return {'mouth': a * .5}
_ch0 = ch
def ch(S, nm, pos, yaw, pose, expr='neutral', *a, **kw):
    ex = kw.pop('ex', None)
    seed = sum(ord(c) for c in nm)
    try: ex = ML.auto_blink(CUR_T[0], expr, ex, seed=seed)
    except Exception: pass
    return _ch0(S, nm, pos, yaw, pose, expr, *a, ex=ex, **kw)
_idle0 = C.idle
def _alive_idle(t, ph=0, *a, **k):
    base = _idle0(t, ph, *a, **k)
    try: return ML.alive(t, seed=int(ph * 7) + 1, base=base)
    except Exception: return base
C.idle = _alive_idle
TIM = json.load(open('/home/claude/ep8/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']
SH = {}
def shot(n):
    def d(f): SH[n] = f; return f
    return d
def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def eout(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
PI = math.pi
ORDER = sorted(SHT.items(), key=lambda x: x[1])
def nxt(n):
    i = [m for m, _ in ORDER].index(n)
    return ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
def wt(shot_name, word, nth=0, default=None):
    st = SHT[shot_name]; en = nxt(shot_name); c = 0
    for w in WORDS:
        if w['t0'] is not None and st - 1e-6 <= w['t0'] < en and word.lower() in (w['w'].lower().strip("'.,!?\""),) + tuple(w['w'].lower().split('-')):
            if c == nth: return w['t0'] - st
            c += 1
    if default is not None: return default
    raise KeyError((shot_name, word))
def T(n, w=None, nth=0): return SHT[n] + (wt(n, w, nth) if w else 0)
def cface(x=0, z=0, d=3.4, fov=34, dy=.08, side=0., up=-.6, base=0.):
    return ((x + side, base + FACE + dy + .35, z + d * 1.8), (x, base + FACE + dy + .45 + up * .5, z), fov)
def BT(img, txt, k, y=.18, fs=110, col=(255, 235, 60), rot=-4, shake=0):
    return bigtext(img, txt, k, y=y, fs=fs, col=col, rot=rot, shake=shake) if k > 0 else img
def done(S, g=None): return sat(out(S, g), 1.15)
def day(S, t, env_t=None):
    town(S); world.clouds(S, t)
    try:
        ML.birds(S, CUR_T[0], (0., 22., -48.), 5, 16., seed=1, col='#55566a'); ML.town_smoke(S, CUR_T[0], S.cam.pos, maxd=55., n=4)
    except Exception: pass
def floor_room(): return plaza_fn('#c88f5a', '#bd8450', '#c88f5a', ext=1000, size=2.0)
def pill_(img, txt, t, y=.075): return pill(img, txt, t, y=y)

# ------------------------------------------------------------------ living room set
# couch at z=-2 facing +z (TV behind the camera at z=+6). Seated characters at couch spots.
CZ = -2.0
def seat(x): return (x, .05, CZ + .45)
def room(S, t, wall='#ffd9a8'):
    room_box(S, wall); couch(S, 0, CZ)
    S.rs.box(V(0, .5, CZ + 2.4), V(1.4, .08, .7), _m('#8a5a2b', .4))            # coffee table
    pizza_stack(S, (-.6, .58, CZ + 2.4), 4)
    for k, c in enumerate(('#d8202a', '#2a6ad8', '#d8202a')): soda(S, (.5 + k * .3, .58, CZ + 2.2 + .15 * k), c)
    S.rs.box(V(1.0, .7, CZ + 2.6), V(.25, .12, .18), _m('#ffd23f', .6), Ry(.4))
def gamer(S, nm, x, t, ph=0., expr='focus', head=0., ctrl=True, hs=False, ex=None):
    p = seat(x); scl = C.CAST[nm].get('scale', 1.0)
    if scl < .9: p = (p[0], p[1] + (1 - scl) * 2.0, p[2] + .1)
    ch(S, nm, p, 0, game_sit(t, ph, head), expr, ex=ex, cane=(nm == 'pepper') and False)
    if ctrl: hand_ctrl(S, p, 0, scl)
    if hs: headset(S, p, 0, 2.62 * (C.CAST[nm].get('scale', 1.0)) + p[1] + .2)
    return p
def roomcam(x, d=5.2, h=2.4, ty=1.9, fov=44, side=0.):
    return ((x + side, h, CZ + d), (x, ty, CZ), fov)
def eyebags(img): return img


DEAD = {'smile': 0.0, 'open': .55, 'mouth': 0.0}
def mouth_at(S, pos, h=2.05):
    x, y, z = proj(S, (pos[0], pos[1] + h, pos[2] + .45))
    return (x / 720, y / 1280)
def blue(img, k=.16): return grade(img, (110, 170, 255), k)
def warm(img, k=.1): return grade(img, (255, 200, 140), k)


# =============================================================== EP8 "EVERYONE GETS A COLOR... EXCEPT ME"
ADULT = ['c1', 'c3', 'c5', 'c9', 'c10', 'c13', 'c15', 'c16', 'c2', 'c4', 'c6', 'c7', 'c8', 'c12', 'c14']
HCOL = ['gold', 'blue', 'green', 'grey', 'gold', 'grey', 'blue', 'grey', 'green', 'gold', 'grey', 'blue', 'grey', 'gold', 'green']
def person(S, nm, pos, yaw, pose, expr='neutral', col=None, t=0.0, hk=1.0, ex=None, sc_=1.0, lod=0, glow=None, **kw):
    ch(S, nm, pos, yaw, pose, expr, ex=ex, lod=lod, **kw)
    if col: halo(S, pos, col, t, sc_, hk, ph=pos[0])
    if glow is not None and col: glow.append((pos, col, sc_, hk))
def glows(img, S, gl, t):
    for pos, col, sc_, hk in gl: img = halo_glow2d(img, S, pos, col, sc_, hk, t)
    return img
def mayor(S, t, pos, yaw=0.0, pose=None, expr='smug', hk=1.0, gl=None, ex=None):
    ch(S, 'shop', pos, yaw, C.idle(t) if pose is None else pose, expr, ex=ex)
    sash_low(S, pos, yaw)
    halo(S, pos, 'gold', t, 1.0, hk)
    if gl is not None: gl.append((pos, 'gold', 1.0, hk))
def otto(S, t, pos, yaw=0.0, pose=None, expr='neutral', black=0.0, gl=None, ex=None):
    ch(S, 'otto', pos, yaw, C.idle(t) if pose is None else pose, expr, ex=ex)
    if black > 0:
        halo(S, pos, 'black', t, 1.0, black)
        if gl is not None: gl.append((pos, 'black', 1.0, black))
KID = .8
def hall_cam(u, a, b): return K(u, a, b)
def gold(img, k=.12): return grade(img, (255, 205, 120), k)
def coldb(img, k=.22): return grade(img, (90, 140, 255), k)
def redp(img, k=.22): return grade(img, (255, 60, 110), k)
def rain(img, t, k=.9):
    rnd = np.random.RandomState(2); im = img.copy(); H_, W_ = im.shape[:2]
    for i in range(130):
        x = (rnd.rand() * W_ + t * 90) % W_; y = (rnd.rand() * H_ + t * 1300 * (.8 + rnd.rand() * .4)) % H_
        cv2.line(im, (int(x), int(y)), (int(x - 5), int(y + 30)), (200, 215, 240), 2, cv2.LINE_AA)
    return cv2.addWeighted(img, 1 - .5 * k, im, .5 * k, 0)
def glitch(img, k=1.0, seed=0):
    if k <= 0: return img
    rnd = np.random.RandomState(seed); im = img.copy(); H_ = im.shape[0]
    sh = int(10 * k)
    im[..., 0] = np.roll(img[..., 0], sh, 1); im[..., 2] = np.roll(img[..., 2], -sh, 1)
    for i in range(int(6 * k)):
        y0 = rnd.randint(0, H_ - 40); h = rnd.randint(8, 40)
        im[y0:y0 + h] = np.roll(im[y0:y0 + h], rnd.randint(-40, 40), 1)
    return im
def u8(a):
    a = np.asarray(a)
    if a.dtype != np.uint8: a = (np.clip(a[..., :3], 0, 1) * 255).astype(np.uint8)
    return a[..., :3]
def sash_low(S, pos, yaw=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.box(P + R @ V(0, 1.27 * 1.25, .4), V(.6, .075, .04), _m('#d93a32', .4, .1), R @ Rz(.75))
def screen_frame(img_s, t, scan=True):
    """full-frame view of an in-world screen with slight push + scanline jitter"""
    img_s = u8(img_s)
    im = cv2.resize(img_s, (720, int(720 * img_s.shape[0] / img_s.shape[1])))
    bg = np.zeros((1280, 720, 3), np.uint8); bg[:] = (10, 8, 16)
    z = 1 + .04 * t
    im = cv2.resize(im, (int(im.shape[1] * z), int(im.shape[0] * z)))
    x0 = (im.shape[1] - 720) // 2; im = im[:, x0:x0 + 720]
    y = max(0, (1280 - im.shape[0]) // 2 - 120); h = min(im.shape[0], 1280 - y)
    bg[y:y + h] = im[:h]
    return bg

# ---------------------------------------------------------------- s01 HOOK: field of halos -> Otto, no color
@shot('s01')
def _(u, t, T_):
    k1 = wt('s01', 'decides', default=T_ * .4); k2 = wt('s01', 'except', default=T_ * .8)
    c = cut(t, k1 - .1, k2 - .4)
    gl = []
    if c == 0:
        h = lerp(13, 7.5, ease(t / max(.5, k1)))
        S = sc(((0, h, 3.2), (0, 0, -.4), 50), 'morning'); day(S, t)
        for i in range(14):
            a = i / 14 * 6.28; r = 2.2 + (i % 3) * .9
            p = (math.cos(a) * r, 0, math.sin(a) * r)
            person(S, ADULT[i], p, -a + PI / 2, C.idle(t, i), 'neutral', HCOL[i], t, glow=gl, lod=1)
        otto(S, t, (0, 0, 0), 0, C.idle(t), 'worry')
        img = glows(done(S), S, gl, t)
        if t < .7:   # HOOK FLASH: white burst + zoom punch + glitch in the first frames
            k = t / .7
            img = zoompunch(img, k, .45)
            img = (img.astype(np.float32) * (1 - (1 - k) ** 2 * .7) + 255 * (1 - k) ** 2 * .7).astype(np.uint8)
            if t < .2: img = glitch(img, 1 - t / .2, seed=int(t * 60))
        return BT(img, '12', t, y=.12, fs=150, col=(255, 235, 60), rot=-4)
    if c == 1:
        lt = t - k1 + .1
        a = lerp(-.5, .2, lt / max(.5, k2 - k1))
        S = sc(((5.4 * math.sin(a), 1.6, 5.4 * math.cos(a) + .5), (0, 2.7, 0), 42), 'morning'); day(S, t)
        person(S, 'c16', (-.75, 0, 0), .3, C.idle(t), 'smug', 'gold', t, glow=gl)
        person(S, 'c3', (.8, 0, -.2), -.3, C.idle(t, 1), 'worry', 'grey', t, glow=gl)
        return gold(glows(done(S), S, gl, t))
    lt = t - k2 + .4
    S = sc(cface(0, 0, d=lerp(4.6, 3.6, eout(lt / 1.6)), fov=38, up=-.15, side=.2), 'morning'); day(S, t)
    for i, x in enumerate((-2.2, 2.3)):
        person(S, ADULT[i + 3], (x, 0, -2.5), 0, C.idle(t, i), 'neutral', HCOL[i + 3], t, glow=gl, lod=1)
    otto(S, t, (0, 0, 0), 0, dict(C.idle(t), head=(0, -.3, 0), look=(0, .8)), 'worry')
    img = glows(done(S), S, gl, t)
    if .6 < lt < .75:
        try:
            x, y, _ = proj(S, V(0, 3.4, 0)); cv2.circle(img, (int(x), int(y)), 10, (190, 90, 255), -1, cv2.LINE_AA)
        except Exception: pass
    return BT(img, '...EXCEPT ME', lt, y=.1, fs=96, col=(255, 255, 255), rot=-3)

# ---------------------------------------------------------------- s02 the color code (gold/blue/green/grey)
@shot('s02')
def _(u, t, T_):
    m = [wt('s02', 'blue', default=T_ * .22) - .1, wt('s02', 'green', default=T_ * .45) - .1, wt('s02', 'grey', default=T_ * .68) - .2]
    c = cut(t, *m)
    gl = []
    st = [0] + m; lt = t - st[c]
    who = [('goldman', 'gold', 'smug', '$$$', (255, 210, 60)), ('c15', 'blue', 'happy', 'SCIENTIST', (90, 170, 255)),
           ('c10', 'green', 'smile', 'FARMER', (90, 220, 110)), ('c8', 'grey', 'worry', 'FOREVER', (200, 200, 210))][c]
    x0 = lerp(-1.2, 1.2, u)
    S = sc(((x0 + .4, 2.7, 5.6), (x0 * .6, 2.5, -1), 44), 'morning'); day(S, t)
    split_street(S, t)
    pose = C.idle(t, c)
    if c == 3: pose = dict(pose, armR=(.8, .3, .6 + .3 * math.sin(t * 6)))
    person(S, who[0], (x0 * .6, 0, 0), 0, pose, who[2], who[1], t, glow=gl)
    if c == 0:
        for k in range(4): S.rs.box(V(x0 * .6 + 1.0, 1.2 + k * .3, .2), V(.35, .14, .2), _m('#ffcc33', .9))
        S.rs.box(V(x0 * .6 + 1.0, .55, .2), V(.45, .55, .3), _m('#7a4a24', .4))
    if c == 1: S.rs.cap(V(x0 * .6 + .55, 2.1, .5), V(x0 * .6 + .6, 2.5, .5), .12, _m('#3aa0ff', .9, .8))
    if c == 2:
        S.rs.box(V(x0 * .6 + 1.0, .3, .3), V(.4, .3, .3), _m('#a8683a', .3))
        for k in range(4): S.rs.ell(V(x0 * .6 + .8 + .15 * k, .65, .3), V(.12, .12, .12), _m('#e8302a', .5))
    if c == 3:
        S.rs.cap(V(x0 * .6 + .5, .05, .4), V(x0 * .6 + .35, 2.0, .25), .04, _m('#8a6a3a', .3))
        S.rs.ell(V(x0 * .6 + .52, .08, .45), V(.25, .08, .15), _m('#d8c060', .2))
    img = glows(done(S), S, gl, t)
    if c == 3: img = rain(grade(img, (140, 140, 150), .45), t)
    elif c == 0: img = gold(img, .14)
    return BT(img, who[3], lt, y=.1, fs=100 if c != 1 else 84, col=who[4], rot=-4, shake=1 if c == 3 else 0)

# ---------------------------------------------------------------- s03 the crystal ceremony
@shot('s03')
def _(u, t, T_):
    kc = wt('s03', 'ceremony', default=T_ * .45)
    c = cut(t, kc - .1)
    gl = []
    if c == 0:
        k = ease(t / max(.5, kc))
        S = sc(((lerp(-.8, .3, k), lerp(3.2, 2.4, k), lerp(4.5, 3.5, k)), (0, lerp(5.0, 7.5, k), -5), 56), 'morning'); hall(S, t)
        for i, x in enumerate((-4.5, -3.0, 3.0, 4.5)):
            person(S, ADULT[i], (x, .3, 2.6), PI + (.6 if x < 0 else -.6), C.idle(t, i), 'neutral', HCOL[i], t, glow=gl, lod=1)
        img = crystal_beams2d(glows(done(S), S, gl, t), S, (0, 8, -5), t, .8)
        return gold(img, .1)
    lt = t - kc + .1
    a = lerp(.6, -.3, lt / max(.5, T_ - kc))
    S = sc(((6.2 * math.sin(a), 3.0, -5 + 6.2 * math.cos(a)), (0, 3.4, -5), 58), 'morning'); hall(S, t)
    pop = min(1, max(0, (lt - .5) / .3))
    person(S, 'c11', (0, .55, -5), a, dict(C.idle(t), head=(0, -.3, 0)), 'happy' if pop > .5 else 'neutral', 'blue' if pop > 0 else None, t, hk=pop, glow=gl, sc_=.72)
    banner = getimg('ceremony', lambda: textimg(['COLOR CEREMONY', 'YEAR 112'], (900, 300), '#ffffff', '#7a1a2a', '#c8a030', 90))
    S.box(V(0, 4.4, -9.8), V(3.0, 1.0, .05), None, '#ffffff', tex=world.img_tex, tp={'img': banner})
    img = crystal_beams2d(glows(done(S), S, gl, t), S, (0, 8, -5), t, 1.0)
    if 0 < lt - .5 < .4: img = poof(img, (lt - .5) / .4, .5, .3, R=.25, seed=2)
    return gold(img, .08)

# ---------------------------------------------------------------- s04 Leo got grey (rain, night)
@shot('s04')
def _(u, t, T_):
    kc = wt('s04', 'cried', default=T_ * .25); kd = wt('s04', 'dad', default=T_ * .55)
    c = cut(t, kc - .2, kd - .1)
    gl = []
    if c == 0:
        S = sc(((0, 2.8, 2.8), (0, 2.7, -5), 40), 'morning'); hall(S, t)
        person(S, 'leo', (0, .55, -5), 0, dict(C.idle(t), head=(0, .2 * min(1, t / .8), 0)), 'worry', 'grey', t, sc_=KID, glow=gl)
        img = glows(done(S), S, gl, t)
        return BT(img, 'GREY', t, y=.14, fs=150, col=(190, 190, 200), rot=-6, shake=1)
    if c == 1:
        lt = t - kc + .2
        S = sc(K(lt / max(.5, kd - kc), ((1.6, 2.2, 3.4), (-1.1, 1.6, -2.6), 44), ((1.2, 2.0, 2.6), (-1.1, 1.6, -2.6), 44)), 'morning'); leo_room(S, t)
        person(S, 'leo', (-1.3, .62, -2.3), .35, dict(sitbench(t), head=(0, .4, 0)), 'cry', 'grey', t, sc_=KID, hk=.6 + .2 * math.sin(t * 9), glow=gl)
        otto(S, t, (-.1, 0, -1.6), -.6, dict(C.idle(t), armR=(.9, .2, .4)), 'worry')
        img = glows(done(S), S, gl, t)
        return coldb(img, .38)
    lt = t - kd + .1
    S = sc(((lerp(-1.0, 1.6, lt / max(.5, T_ - kd)), 2.0, 0), (lerp(-1.0, 1.6, lt / max(.5, T_ - kd)), 1.9, -3.9), 44), 'morning'); leo_room(S, t)
    for i, (x, lab, nm) in enumerate(((-1.0, 'DAD', 'c8'), (.6, 'GRANDPA', 'c12'), (2.2, '', None))):
        S.rs.box(V(x, 2.0, -3.88), V(.55, .65, .02), _m('#7a5a3a', .4))
        if nm:
            ph = getimg('ph_' + lab, lambda lab=lab: textimg([lab], (300, 100), '#e8d8a8', '#5a4a2a', '#3a2a1a', 60))
            S.box(V(x, 1.2, -3.86), V(.4, .13, .01), None, '#ffffff', tex=world.img_tex, tp={'img': ph})
    for i, (x, lab) in enumerate(((-1.0, 'DAD'), (.6, 'GRANDPA'))):
        S.box(V(x, 2.05, -3.86), V(.46, .55, .01), None, '#ffffff', tex=world.img_tex, tp={'img': portrait(lab)})
    img = done(S)
    return grade(img, (120, 125, 140), .4)

def portrait(lab):
    def mk():
        im = Image.new('RGB', (300, 360), '#b8b4aa'); d = ImageDraw.Draw(im)
        d.ellipse((80, 120, 220, 260), fill='#e0b48a'); d.rectangle((70, 250, 230, 360), fill='#7a7a84')
        d.ellipse((95, 70, 205, 110), outline='#8e8e93', width=10)
        d.ellipse((115, 170, 135, 190), fill='#2a1a14'); d.ellipse((165, 170, 185, 190), fill='#2a1a14')
        d.arc((120, 200, 180, 240), 200, 340, fill='#5a2a24', width=5)
        return im
    return getimg('portrait_' + lab, mk)
# ---------------------------------------------------------------- s05 gold kids from gold families
@shot('s05')
def _(u, t, T_):
    ke = wt('s05', 'every', default=T_ * .55)
    c = cut(t, ke - .1)
    gl = []
    if c == 0:
        a = lerp(-.3, .2, u); r = lerp(6.4, 4.6, u)
        S = sc(((r * math.sin(a), 3.0, -5 + r * math.cos(a)), (0, 2.7, -5), 42), 'morning'); hall(S, t)
        person(S, 'c16', (-.6, .55, -5.2), .2, dict(C.idle(t), armL=(.6, .3, .4)), 'smug', 'gold', t, glow=gl)
        person(S, 'kid', (.5, .55, -4.9), -.2, C.idle(t), 'smug', 'gold' if t > .4 else None, t, sc_=KID, hk=min(1, (t - .4) / .2), glow=gl)
        img = glows(done(S), S, gl, t)
        return gold(img, .1)
    lt = t - ke + .1
    S = sc(((lerp(1.0, -.5, u), 2.4, 5.8), (0, 2.2, 0), 44), 'morning'); day(S, t)
    for i, x in enumerate((-2.2, 0, 2.2)):
        person(S, ADULT[i + 5], (x - .35, 0, 0), .1, C.idle(t, i), 'smug', 'gold', t, glow=gl)
        on = lt > .25 + i * .3
        person(S, 'kid', (x + .45, 0, .2), -.1, C.idle(t, i + 3), 'smug', 'gold' if on else None, t, sc_=KID, glow=gl)
    otto(S, t, (-3.4, 0, 2.0), .6, dict(C.idle(t), head=(.3, 0, 0)), 'squint')
    img = glows(done(S), S, gl, t)
    img = bubble(img, lt - .2, lt - .1, 'question', cx=.14, cy=.24, size=.22, src=(.16, .4), wig=1)
    return BT(img, 'EVERY. SINGLE. TIME.', lt, y=.1, fs=80, col=(255, 90, 90), rot=-3)

# ---------------------------------------------------------------- s06 my turn
@shot('s06')
def _(u, t, T_):
    ks = wt('s06', 'stood', default=T_ * .3); kw = wt('s06', 'whole', default=T_ * .62)
    c = cut(t, ks - .1, kw - .1)
    gl = []
    if c == 0:
        k = ease(t / max(.5, ks))
        oz = lerp(3.2, .2, k)
        S = sc(((.9, 2.6, oz - 3.4), (0, 2.0, oz), 50), 'morning'); hall(S, t)
        otto(S, t, (0, 0, oz), PI, C.walk(t * 1.3), 'worry')
        for i, (x, z) in enumerate(((-2.2, 1.0), (2.2, 1.0), (-2.6, -1.4), (2.6, -1.4))):
            person(S, ADULT[i + 2], (x, 0, z), (PI * .5 if x < 0 else -PI * .5) + .5 * (1 if x < 0 else -1), C.idle(t, i), 'focus', HCOL[i + 2], t, glow=gl, lod=1)
        return gold(glows(done(S), S, gl, t), .1)
    if c == 1:
        lt = t - ks + .1
        S = sc(((0.01, lerp(6.9, 6.2, lt / max(.5, kw - ks)), -2.6), (0, .6, -5), 56), 'morning'); hall(S, t)
        otto(S, t, (0, .55, -5), 0, dict(C.idle(t), head=(0, -.5, 0), look=(0, 1)), 'worry')
        return crystal_beams2d(done(S), S, (0, 8, -5), t, .6)
    lt = t - kw + .1
    S = sc(((lerp(-1.0, 1.0, lt / max(.5, T_ - kw)), 2.4, -3.0), (0, 2.8, 4.0), 50), 'morning'); hall(S, t)
    mayor(S, t, (0, .3, 2.0), PI, dict(C.idle(t), armL=(.2, .7, 1.6), armR=(.2, .7, 1.6)), 'smug', gl=gl)
    for i, x in enumerate((-2.0, 2.0)):
        person(S, ADULT[i + 7], (x, .3, 3.2), PI, C.idle(t, i), 'focus', HCOL[i + 7], t, glow=gl, lod=1)
    person(S, 'leo', (1.0, .3, 4.8), PI, dict(C.idle(t), armR=(.6, .2, 1.6)), 'worry', 'grey', t, sc_=KID, glow=gl)
    return gold(glows(done(S), S, gl, t), .08)

# ---------------------------------------------------------------- s07 BLACK (retention #1, cover frame)
@shot('s07')
def _(u, t, T_):
    kb = wt('s07', 'black', default=T_ * .75); kn = wt('s07', 'nothing', default=T_ * .3)
    c = cut(t, kn + .4, kb - .15)
    gl = []
    blk = 0.0 if t < kb - .15 else min(1, (t - kb + .15) / .3)
    if c < 2:
        d = lerp(4.2, 3.6, t / max(.5, kb))
        S = sc(cface(0, -5, d=d, fov=38, up=-.1 if c == 0 else .35, side=.0, base=.55), 'morning'); hall(S, t, crystal_k=.7 + .3 * (int(t * 12) % 2) if c == 1 else 1.0)
        otto(S, t, (0, .55, -5), 0, dict(C.idle(t), head=(0, -.25, 0), look=(0, .9)), 'worry')
        img = crystal_beams2d(done(S), S, (0, 8, -5), t, .9)
        if c == 1: img = BT(img, '...', t - kn - .4, y=.2, fs=150, col=(255, 255, 255), rot=0)
        return gold(img, .08)
    lt = t - kb + .15
    a = lerp(-.9, .25, eout(lt / max(.5, T_ - kb)))
    S = sc(((4.4 * math.sin(a), 3.6, -5 + 4.4 * math.cos(a)), (0, 3.7, -5), 44), 'morning'); hall(S, t, crystal_k=.4)
    otto(S, t, (0, .55, -5), a * .3, dict(C.idle(t), head=(0, -.2, 0), look=(0, .7)), 'shock', black=blk, gl=gl)
    for i, x in enumerate((-2.6, 2.6)):
        person(S, ADULT[i + 9], (x, .3, -2.2), PI + (.4 if x < 0 else -.4), C.idle(t, i), 'shock', HCOL[i + 9], t, glow=gl, lod=1)
    img = glows(done(S), S, gl, t)
    img = grade(img, (120, 60, 200), .25)
    if lt < .25: img = glitch(img, 1 - lt / .25, seed=int(lt * 30))
    pim = BT(img, 'BLACK', lt - .1, y=.08, fs=150, col=(255, 255, 255), rot=0, shake=2)
    return pim

# ---------------------------------------------------------------- s08 ERROR screen
@shot('s08')
def _(u, t, T_):
    ke = wt('s08', 'error', default=T_ * .35)
    c = cut(t, T_ * .55)
    if c == 0:
        lines = ['SCANNING: OTTO', '', 'ERROR.'] + (['SUBJECT CANNOT', 'BE READ'] if t > ke else [])
        img_s = screen_txt(lines, bg='#140408', fg='#ff3a4a', fs=58)
        img = screen_frame(img_s, t)
        if int(t * 6) % 2 and t > ke: img = glitch(img, .6, seed=int(t * 20))
        return img
    lt = t - T_ * .55
    S = sc(((0, 2.0, 4.0), (0, 4.6, -10), 56), 'morning'); hall(S, t, crystal_k=.5)
    img_s = screen_txt(['ERROR.', 'SUBJECT CANNOT', 'BE READ'], bg='#140408', fg='#ff3a4a', fs=64)
    S.box(V(0, 6.2, -10.6), V(4.2, 2.4, .05), None, '#ffffff', tex=world.img_tex, tp={'img': img_s}, emissive=.95)
    otto(S, t, (.6, .3, -1.0), .2, dict(C.idle(t), head=(0, -.3, 0)), 'shock', black=1.0)
    img = redp(done(S), .3)
    return glitch(img, .3 if int(t * 5) % 3 == 0 else 0, seed=int(t * 10))

# ---------------------------------------------------------------- s09 the mayor: take him away
@shot('s09')
def _(u, t, T_):
    kt = wt('s09', 'take', default=T_ * .6)
    c = cut(t, kt - .1, kt + .9)
    gl = []
    if c == 0:
        pale = min(1, t / max(.5, kt * .8))
        S = sc(cface(0, 0, d=lerp(4.4, 3.8, u), fov=40, up=.15, side=.25, base=.3), 'morning'); hall(S, t)
        mayor(S, t, (0, .3, 0), 0, C.idle(t), 'worry' if pale > .5 else 'smug', gl=gl, ex={'pupil': .7} if pale > .5 else None)
        img = glows(done(S), S, gl, t)
        img = grade(img, (200, 235, 205), .5 * pale)
        return img
    if c == 1:
        lt = t - kt + .1
        S = sc(((0, 2.2, 3.2), (0, 2.6, 0), 44), 'morning'); hall(S, t)
        mayor(S, t, (0, .3, 0), 0, dict(C.idle(t), armR=(1.4, .1, .2)), 'angry', gl=gl)
        img = glows(done(S), S, gl, t)
        return zoompunch(img, min(1, lt / .12), .15)
    lt = t - kt - .9
    S = sc(((0, 2.4, lerp(2.0, 3.4, lt / 1.5)), (0, 1.8, -2.5), 46), 'morning'); hall(S, t)
    otto(S, t, (0, .3, -1.8 + .4 * lt), 0, dict(C.walk(lt * 1.5), lean=-.2), 'shout', black=1.0, gl=gl)
    for sx in (-1, 1):
        gp = dict(C.walk(lt * 1.5)); gp['armL' if sx > 0 else 'armR'] = (.9, .2, .3)
        person(S, 'c7', (sx * .9, .3, -1.9 + .4 * lt), -sx * .4, gp, 'angry', 'blue', t, glow=gl)
    person(S, 'leo', (1.8, .3, -5), -.3, dict(C.idle(t), armR=(1.2, .4, .3)), 'shock', 'grey', t, sc_=KID, glow=gl, lod=1)
    return glows(done(S), S, gl, t)

# ---------------------------------------------------------------- s10 the basement cell + idea + scanner
@shot('s10')
def _(u, t, T_):
    kb = wt('s10', 'forgot', default=T_ * .35); kc = wt('s10', 'crystal', default=T_ * .6)
    c = cut(t, kb - .1, kc - .1)
    if c == 0:
        # vertical crane down through the floors (cut-away)
        y = lerp(8.5, 2.6, ease(t / max(.5, kb)))
        S = sc(((.8, y, 7.0), (1.4, y - 1.6, -1.0), 46), 'morning')
        for k, (fy, col) in enumerate(((10, '#efd9b0'), (5.5, '#c8b8a0'), (0, '#3a4a60'))):
            S.rs.box(V(0, fy - .1, 0), V(4.0, .12, 2.5), _m('#5a5a62', .3))
            S.rs.box(V(0, fy + 2.0, -2.5), V(4.0, 2.0, .1), _m(col, .2))
            S.rs.box(V(-4.0, fy + 2.0, 0), V(.1, 2.0, 2.5), _m(col, .2))
        S.rs.box(V(1.6, .5, -1.6), V(1.0, .25, .4), _m('#7a8698', .4))       # bench
        otto(S, t, (1.6, .02, -1.0), 0, C.idle(t), 'worry', black=.7)
        sign = getimg('b3', lambda: textimg(['B-3'], (300, 160), '#ffffff', '#2a3a5a', '#7ad8ff', 110))
        S.box(V(-2.2, 2.4, -2.38), V(.7, .38, .02), None, '#ffffff', tex=world.img_tex, tp={'img': sign})
        return coldb(done(S), .3)
    if c == 1:
        lt = t - kb + .1
        S = sc(cface(0, 0, d=lerp(3.8, 3.3, u), fov=40, up=-.2, side=-.4), 'morning')
        S.rs.box(V(0, -.05, 0), V(6, .05, 6), _m('#3a4250', .5)); S.rs.box(V(0, 3, -2.5), V(6, 3, .1), _m('#4a5568', .3))
        otto(S, t, (0, 0, 0), .2, dict(C.idle(t), head=(.3, 0, 0)), 'smug', black=.9)
        img = coldb(done(S), .3)
        return bubble(img, lt + .2, lt + .3, 'bulb', cx=.75, cy=.22, size=.3, src=(.6, .3), wig=1)
    lt = t - kc + .1
    S = sc(K(lt / max(.5, T_ - kc), ((2.4, 2.5, 4.6), (.5, 1.9, -1.0), 44), ((2.0, 2.4, 3.9), (.5, 1.9, -1.0), 44)), 'morning')
    S.rs.box(V(0, -.05, 0), V(6, .05, 6), _m('#3a4250', .5)); S.rs.box(V(0, 3, -1.5), V(6, 3, .1), _m('#4a5568', .3))
    op = ease(max(0, lt - .9) / .4)
    S.rs.box(V(-.3 - 1.6 * op, 1.5, -1.4), V(.8, 1.5, .06), _m('#7a8698', .7))
    lab = getimg('scan', lambda: textimg(['SCAN YOUR', 'COLOR'], (300, 160), '#ffffff', '#1d2a3a', '#7ad8ff', 60))
    S.box(V(1.3, 2.6, -1.42), V(.35, .2, .01), None, '#ffffff', tex=world.img_tex, tp={'img': lab})
    st = 'ERROR' if lt > .4 else '---'
    S.rs.ell(V(1.3, 1.9, -1.4), V(.18, .18, .04), _m('#3aff7a' if op > 0 else ('#ff3a4a' if lt > .4 else '#7ad8ff'), .2, 1.0))
    otto(S, t, (.2, 0, -.2), PI * .1, dict(C.idle(t), armR=(1.0, .3, .2)), 'smug', black=1.0)
    img = coldb(done(S), .25)
    return BT(img, 'ACCESS: ' + ('OPEN' if op > 0 else st), lt, y=.12, fs=84, col=(120, 255, 160) if op > 0 else (255, 90, 90), rot=-3)

# ---------------------------------------------------------------- s11 walking through every door (retention #2)
@shot('s11')
def _(u, t, T_):
    c = cut(t, T_ * .62)
    if c == 0:
        z = -t * 3.4
        S = sc(((.3, 2.4 + .04 * math.sin(t * 10), z - 5.0), (0, 1.9, z + 2), 56), 'morning'); corridor(S, t)
        otto(S, t, (0, 0, z - 1.2), PI, C.walk(t * 1.4), 'smug', black=1.0)
        img = coldb(done(S), .2)
        lab = ['GOLD ONLY', 'BLUE ONLY', 'STAFF', 'NO ENTRY'][int(t / .45) % 4]
        return BT(img, lab, t % .45, y=.12, fs=90, col=(255, 220, 90), rot=-3)
    lt = t - T_ * .62
    z = -lt * 1.6
    S = sc(((1.6, 1.5, z - 4.4), (0, 2.1, z + 1), 52), 'morning'); corridor(S, t)
    otto(S, t, (0, 0, z - .3), PI, dict(C.walk(lt * 1.2), armL=(.1, .25, .3), armR=(.1, .25, .3)), 'smug', black=1.0)
    img = coldb(done(S), .2)
    return BT(img, 'ACCESS: ???', lt, y=.12, fs=90, col=(200, 120, 255), rot=-3)

# ---------------------------------------------------------------- s12 the machine
@shot('s12')
def _(u, t, T_):
    km = wt('s12', 'giant', default=T_ * .45)
    c = cut(t, km - .1)
    if c == 0:
        k = ease(t / max(.5, km))
        S = sc(((lerp(3.0, 4.6, k), lerp(1.6, 3.6, k), lerp(5.5, 8.5, k)), (0, 2.6, -3), 50), 'morning'); machine_room(S, t)
        otto(S, t, (1.5, 0, 1.6), .5, dict(C.idle(t), head=(-.6, -.4, 0)), 'shock', black=1.0)
        sign = getimg('sector0', lambda: textimg(['SECTOR 0', 'RESTRICTED'], (500, 220), '#ffffff', '#5a0a1a', '#ff3a4a', 80))
        S.box(V(5.5, 5.5, -11.75), V(2.0, .9, .03), None, '#ffffff', tex=world.img_tex, tp={'img': sign}, emissive=.7)
        return redp(done(S), .2)
    lt = t - km + .1
    S = sc(((2.6, lerp(3.0, 9.0, ease(lt / max(.5, T_ - km))), 2.0), (0, lerp(5.0, 13.0, ease(lt / max(.5, T_ - km))), -6), 55), 'morning'); machine_room(S, t)
    crystal(S, (0, 15.5, -6), 1.2, t, k=1.0)
    img = redp(done(S), .2)
    return BT(img, 'x1000 CABLES', lt, y=.12, fs=90, col=(255, 120, 200), rot=-3)

# ---------------------------------------------------------------- s13 the list
@shot('s13')
def _(u, t, T_):
    ka = wt('s13', 'already', default=T_ * .55)
    c = cut(t, T_ * .25, ka - .1)
    if c == 0:
        S = sc(((-3.4, 3.0, -5.4), (-6.4, 4.0, -11.7), 56), 'morning'); machine_room(S, t, screen_img=name_list())
        otto(S, t, (-4.8, 0, -9.4), PI * 1.08, dict(C.idle(t), head=(0, -.4, 0)), 'focus', black=1.0)
        return redp(done(S), .15)
    if c == 1:
        lt = t - T_ * .25
        img = screen_frame(np.asarray(name_list(2 if lt > 1.0 else -1)), lt)
        return img
    lt = t - ka + .1
    img_s = screen_txt(['NAME: AVA STONE', 'COLOR: GOLD', 'ASSIGNED: 2019', 'BIRTHDAY: 2027'], bg='#0a1420', fg='#e8eef8', hl={2: '#ff5a7a', 3: '#ff5a7a'}, fs=56)
    img = screen_frame(np.asarray(img_s), lt * 2)
    return BT(img, '8 YEARS EARLY?!', lt, y=.66, fs=90, col=(255, 90, 90), rot=-4, shake=1)

# ---------------------------------------------------------------- s14 Leo's line
@shot('s14')
def _(u, t, T_):
    kg = wt('s14', 'grey', default=T_ * .5)
    c = cut(t, T_ * .62)
    if c == 0:
        lines = ['SEARCH: LEO_'] if t < kg - .2 else ['SEARCH: LEO', '', 'LEO PARK', 'GREY', 'Reason:', 'family not gold']
        img_s = screen_txt(lines, bg='#0a1420', fg='#e8eef8', hl={3: '#b8b8c0', 5: '#ff3a5a'}, fs=58)
        return screen_frame(np.asarray(img_s), t * 2)
    lt = t - T_ * .62
    S = sc(cface(-4.0, -8.6, d=2.8, fov=36, up=-.15, side=.0), 'morning'); machine_room(S, t, screen_img=name_list(2))
    otto(S, t, (-4.0, 0, -8.6), PI * .0, dict(C.idle(t)), 'angry', black=1.0)
    img = redp(done(S), .35)
    return glitch(img, .2, seed=int(t * 12))

# ---------------------------------------------------------------- s15 the truth: gold families pick them
@shot('s15')
def _(u, t, T_):
    kg = wt('s15', 'gold', default=T_ * .55)
    c = cut(t, kg - .2)
    gl = []
    if c == 0:
        a = lerp(-.8, .8, u * 2)
        S = sc(((8.0 * math.sin(a), 6.0, -5 + 8.0 * math.cos(a)), (0, 7.4, -5), 50), 'morning'); hall(S, t)
        S.rs.cap(V(0, 7.6, -5.8), V(0, 4.0, -9.0), .12, _m('#1d1d24', .4))
        img = crystal_beams2d(done(S), S, (0, 8, -5), t, .4)
        return BT(img, 'FAKE', t, y=.14, fs=150, col=(255, 60, 60), rot=-4, shake=2)
    lt = t - kg + .2
    S = sc(((lerp(-1.0, 1.0, u), 5.4, 7.4), (0, 1.6, 0), 44), 'morning'); day(S, t)
    S.rs.ell(V(0, .9, 0), V(1.6, .08, 1.6), _m('#f4f0e8', .4)); S.rs.cap(V(0, 0, 0), V(0, .9, 0), .15, _m('#c8a030', .7))
    for i, a in enumerate((PI, PI - .75, PI + .75, PI - 1.45)):
        p = (math.sin(a) * 2.1, 0, math.cos(a) * 2.1)
        if i == 0: mayor(S, t, p, a + PI, C.cheer(t, i) if lt > .6 else C.idle(t), 'laugh', gl=gl)
        else: person(S, ADULT[i + 1], p, a + PI, C.cheer(t, i) if lt > .6 else C.idle(t, i), 'laugh', 'gold', t, glow=gl)
    holo = getimg('holo', lambda: textimg(['KID #48', 'GOLD'], (300, 200), '#ffcc33', '#2a1a04', '#ffcc33', 80))
    S.box(V(0, 1.7, 0), V(.6, .4, .02), Ry(.4), '#ffffff', tex=world.img_tex, tp={'img': holo}, emissive=.9)
    return gold(glows(done(S), S, gl, t), .14)

def alarm(S):
    S.rs.cap(V(2.0, 0, -3.6), V(2.0, 1.2, -3.6), .14, _m('#5a5a62', .6))
    S.rs.ell(V(2.0, 1.32, -3.6), V(.26, .15, .26), _m('#ff1a2a', .3, 1.0))
    lab = getimg('alarmlab', lambda: textimg(['ALARM'], (260, 110), '#ffffff', '#c8232c', '#1d1d24', 80))
    S.box(V(2.0, 1.75, -3.4), V(.3, .13, .01), None, '#ffffff', tex=world.img_tex, tp={'img': lab})
# ---------------------------------------------------------------- s16 the mayor appears
@shot('s16')
def _(u, t, T_):
    ky = wt('s16', 'you', default=T_ * .2); kr = wt('s16', 'reached', default=T_ * .72)
    c = cut(t, ky - .1, kr - .1)
    gl = []
    if c == 0:
        S = sc(((-2.6, 2.4, 3.6), (1.0, 2.2, -3.0), 44), 'morning'); machine_room(S, t)
        otto(S, t, (-1.6, 0, .6), lerp(PI, .6, min(1, t / .5)), C.idle(t), 'shock', black=1.0)
        mayor(S, t, (2.2, 0, -3.0 + .5 * t), -.5, C.walk(t), 'angry', gl=gl)
        return redp(glows(done(S), S, gl, t), .25)
    if c == 1:
        lt = t - ky + .1
        S = sc(((1.2, 1.1, 1.4), (2.2, 2.9, -2.4), 44), 'morning'); machine_room(S, t)
        mayor(S, t, (2.2, 0, -2.4), -.35, dict(C.idle(t), armR=(1.3, .1, .2)), 'angry', gl=gl)
        return redp(glows(done(S), S, gl, t), .3)
    lt = t - kr + .1
    S = sc(((2.9, 2.5, -.2), (2.0, 2.0, -4.2), 46), 'morning'); machine_room(S, t); alarm(S)
    mayor(S, t, (2.0, 0, -4.6), 0.0, dict(C.idle(t), armR=(1.2, .1, .3)), 'angry', gl=gl)
    img = redp(glows(done(S), S, gl, t), .3)
    return BT(img, '3', lt, y=.1, fs=150, col=(255, 255, 255), rot=0, shake=1)

# ---------------------------------------------------------------- s17 pull the cable (climax)
@shot('s17')
def _(u, t, T_):
    kp = wt('s17', 'pulled', default=T_ * .6)
    c = cut(t, T_ * .3, kp - .1)
    if c == 0:
        x = lerp(-1.0, 3.6, ease(t / max(.5, T_ * .3)))
        S = sc(((x + 2.8, 2.0, 1.6), (x, 1.7, -.8), 50), 'morning'); machine_room(S, t)
        otto(S, t, (x, 0, -.8), 1.25, C.walk(t * 2.2), 'shout', black=1.0)
        img = redp(done(S), .3)
        return BT(img, '2', t, y=.1, fs=150, col=(255, 255, 255), rot=0, shake=1)
    if c == 1:
        lt = t - T_ * .3
        top = np.zeros((640, 720, 3), np.uint8); bot = np.zeros((640, 720, 3), np.uint8)
        S = sc(((2.6, 2.4, -1.0), (2.0, 2.1, -4.4), 44), 'morning'); machine_room(S, t); alarm(S)
        mayor(S, t, (2.0, 0, -4.6), 0.0, dict(C.idle(t), armR=(1.25, .1, .3)), 'angry')
        a = done(S); top = a[320:960]
        S = sc(((5.0, 1.8, -3.9), (3.9, 1.5, -1.4), 50), 'morning'); machine_room(S, t)
        otto(S, t, (3.9, 0, -1.4), 2.5, dict(C.idle(t), armR=(1.0, .2, .2), armL=(1.0, .2, .2), lean=.3), 'shout', black=1.0)
        b = done(S); bot = b[320:960]
        img = np.vstack([top, bot]); img[636:644] = 255
        return redp(BT(img, '1', lt, y=.09, fs=150, col=(255, 255, 255), rot=0, shake=2), .2)
    lt = t - kp + .1
    S = sc(((lerp(5.2, 4.9, ease(lt / 1.5)), 1.9, lerp(-4.2, -3.8, ease(lt / 1.5))), (3.8, 1.5, -1.4), 52), 'morning')
    pull = ease(lt / .5)
    machine_room(S, t, power=1.0 if lt < .3 else max(0, 1 - (lt - .3) * 3), pull=pull)
    otto(S, t, (3.9 - .3 * pull, 0, -1.4 + .3 * pull), 2.5, dict(C.idle(t), armR=(.9, .2, .2), armL=(.9, .2, .2), lean=-.35 * pull), 'shout', black=1.0)
    img = redp(done(S), .3)
    if lt > .3: img = sparkles2d(img, lt, n=20, seed=3)
    return BT(img, 'PULL!', lt, y=.1, fs=130, col=(255, 235, 60), rot=-8, shake=3)

# ---------------------------------------------------------------- s18 blackout: every color went out
@shot('s18')
def _(u, t, T_):
    kg = wt('s18', 'gold', default=T_ * .45); kgo = wt('s18', 'gone', default=T_ * .85)
    c = cut(t, kg - .1, kgo - .1)
    gl = []
    if c == 0:
        S = sc(((0, lerp(9, 11, u), 7.5), (0, 0, -5), 50), 'morning'); split_street(S, t, 1.0)
        for i in range(12):
            x = -3 + (i % 4) * 2; z = -1 - (i // 4) * 3.5
            dist = math.hypot(x, z + 4.5)
            k = 1.0 if t < .3 + dist * .12 else 0.0
            person(S, ADULT[i], (x, 0, z), .2, C.idle(t, i), 'neutral' if k else 'shock', HCOL[i], t, hk=k, glow=gl, lod=1, sc_=1.5)
        img = glows(done(S), S, gl, t)
        return grade(img, (40, 50, 110), .45)
    if c == 1:
        lt = t - kg + .1
        i = min(2, int(lt / .45))
        nm, col = (('c9', 'gold'), ('c15', 'blue'), ('c8', 'grey'))[i]
        S = sc(cface(0, 0, d=3.6, fov=38, up=-.1, side=.3), 'morning'); day(S, t)
        on = (lt - i * .45) < .15
        person(S, nm, (0, 0, 0), 0, dict(C.idle(t), armR=(1.4, .1, 2.4)) if not on else C.idle(t), 'shock', col, t, hk=1.0 if on else 0, glow=gl)
        img = glows(done(S), S, gl, t)
        img = grade(img, (40, 50, 110), .45)
        if not on and (lt - i * .45) < .4: img = poof(img, ((lt - i * .45) - .15) / .25, .5, .18, R=.2, seed=i)
        return BT(img, ('GOLD.', 'BLUE.', 'GREY.')[i], lt - i * .45, y=.12, fs=120, col=(255, 255, 255), rot=-3)
    lt = t - kgo + .1
    S = sc(((0, 4.5, 4.0), (0, 6.5, -5), 48), 'morning'); hall(S, t, crystal_k=0.0, broken=True)
    img = grade(done(S), (30, 30, 60), .55)
    return BT(img, 'GONE.', lt, y=.14, fs=150, col=(255, 255, 255), rot=0)

# ---------------------------------------------------------------- s19 sunrise: Leo picks for himself
@shot('s19')
def _(u, t, T_):
    kl = wt('s19', 'leo', default=T_ * .5); kp = wt('s19', 'pilot', default=T_ * .85)
    c = cut(t, kl - .15, kp - .5)
    if c == 0:
        S = sc(((lerp(-1, 1, u), lerp(6, 3, u), 9), (0, 2, 0), 48), 'morning'); split_street(S, t, 0.0)
        person(S, 'c16', (-.8, 0, 1.0), .5, dict(C.idle(t), armR=(.9, .2, .3)), 'smile')
        person(S, 'c8', (.8, 0, 1.0), -.5, dict(C.idle(t), armR=(.9, .2, .3)), 'happy')
        return grade(done(S), (255, 170, 90), .22)
    if c == 1:
        lt = t - kl + .15
        a = lerp(-.4, .3, lt / max(.5, kp - kl))
        S = sc(((4.8 * math.sin(a), 2.2, 4.8 * math.cos(a)), (0, 1.9, 0), 42), 'morning'); day(S, t)
        ch(S, 'leo', (.5, 0, 0), -.2, dict(C.idle(t), armR=(1.2, .3, 1.5)), 'happy')
        for sx in (-1, 1): S.rs.ell(V(.5 + sx * .13, 2.55, .36), V(.1, .08, .05), _m('#6ad0ff', .9, .3))
        S.rs.cap(V(.25, 2.55, .3), V(.75, 2.55, .3), .03, _m('#5a3a24', .4))
        S.rs.box(V(.95, 2.35, .35), V(.22, .02, .1), _m('#ffffff', .2), Ry(.4))   # paper plane
        otto(S, t, (-.6, 0, .2), .3, C.idle(t), 'happy', black=.6)
        ch(S, 'sis', (-1.4, .25 * abs(math.sin(t * 7)), .5), .4, C.cheer(t), 'happy')
        return BT(grade(done(S), (255, 170, 90), .2), 'PILOT', t - kl, y=.1, fs=120, col=(255, 235, 60), rot=-5)
    lt = t - kp + .5
    y = 2.4 + lt * 2.2; x = .6 + lt * .8
    S = sc(((.4, 1.0, 4.6), (.3, lerp(2.6, 3.6, min(1, lt)), 0), 50), 'morning'); day(S, t)
    ch(S, 'leo', (.5, 0, 0), -.1, dict(C.cheer(t), head=(0, -.5, 0)), 'happy')
    for sx in (-1, 1): S.rs.ell(V(.5 + sx * .13, 2.55, .36), V(.1, .08, .05), _m('#6ad0ff', .9, .3))
    otto(S, t, (-.7, 0, .2), .2, dict(C.idle(t), head=(0, -.5, 0)), 'happy', black=.6)
    S.rs.box(V(x, y, .2), V(.3, .03, .15), _m('#ffffff', .2), Ry(.4) @ Rz(.2))
    img = grade(done(S), (255, 170, 90), .25)
    return BT(img, 'PILOT', lt, y=.14, fs=150, col=(255, 235, 60), rot=-6)

# ---------------------------------------------------------------- s20 what black means
@shot('s20')
def _(u, t, T_):
    kn = wt('s20', 'nobody', default=T_ * .6)
    c = cut(t, kn - .2)
    if c == 0:
        a = lerp(-.3, .4, u)
        S = sc(((5.2 * math.sin(a), 2.6, 5.2 * math.cos(a)), (0, 2.8, 0), 40), 'morning'); day(S, t)
        otto(S, t, (0, 0, 0), a * .5, dict(C.idle(t), head=(0, -.1, 0)), 'smile', black=1.0)
        S.rs.box(V(0, 6, -14), V(1.6, 6, 1.2), _m('#f3e3c0', .2)); crystal(S, (0, 13.2, -14), .8, t, k=0, broken=True)
        return grade(done(S), (255, 170, 90), .22)
    lt = t - kn + .2
    S = sc(((.3, 1.5, lerp(3.6, 3.0, min(1, lt / 2))), (0, 3.0, 0), 44), 'morning'); day(S, t)
    otto(S, t, (0, 0, 0), 0, C.idle(t), 'smug', black=1.0)
    img = grade(done(S), (255, 170, 90), .22)
    img = sparkles2d(img, t, n=10, seed=6)
    return BT(img, 'NOBODY DECIDES FOR ME', lt, y=.12, fs=72, col=(255, 255, 255), rot=-2)

# ---------------------------------------------------------------- s21 CTA: the crystal is reading the comments
@shot('s21')
def _(u, t, T_):
    kc = wt('s21', 'comment', default=T_ * .4); kr = wt('s21', 'reading', default=T_ * .8)
    c = cut(t, kc - .1, kr - .2)
    if c == 0:
        a = lerp(-.25, .25, t / max(.5, kc))
        S = sc(((8 * math.sin(a), 3.0, 8 * math.cos(a)), (-.6, 2.6, 0), 52), 'morning')
        crystal(S, (0, 3.2, 0), .9, t, k=.8)
        for i, col in enumerate(['gold', 'blue', 'green', 'grey', 'black']):
            b = t + i * 1.256
            halo(S, (math.cos(b) * 3.0, -1.0 + .2 * math.sin(b * 2), math.sin(b) * 3.0), col, t, 1.2)
        otto(S, t, (-1.1, 0, 3.4), .4, dict(C.idle(t), armR=(1.4, .3, .2)), 'smug', black=1.0)
        img = grade(done(S), (90, 40, 160), .35)
        return img
    if c == 1:
        lt = t - kc + .1
        lines = ['> gold obviously', '> grey :(', '> BLACK', '> blue 100%'][:1 + int(lt / .35)]
        img_s = screen_txt([''] + lines, bg='#140a24', fg='#e0c8ff', fs=56)
        img = screen_frame(np.asarray(img_s), lt)
        return BT(img, 'COMMENT YOUR COLOR', lt, y=.12, fs=80, col=(255, 235, 60), rot=-3)
    lt = t - kr + .2
    lines = ['READING', 'COMMENTS...'] if lt < .8 else ['READING', 'COMMENTS...', '', 'SUBJECT', 'FOUND.']
    img_s = screen_txt(lines, bg='#100410', fg='#c84aff', fs=60)
    img = screen_frame(np.asarray(img_s), lt * 2)
    if lt > .8: img = glitch(img, .5, seed=int(lt * 20))
    return img
# ------------------------------------------------------------------ transitions
TRANS = {}
_TR = ['whip', 'zoom', 'whipL', 'zoom']
_NO = {'s08', 's13', 's14', 's21'}
for _i, (_n, _s) in enumerate(ORDER):
    if _i and _n not in _NO: TRANS[_n] = _TR[_i % 4]
TR_LEN = {'whip': .18, 'whipL': .18, 'zoom': .2}

def at(t):
    i = 0
    for j, (n, s) in enumerate(ORDER):
        if s <= t + 1e-6: i = j
    st = ORDER[i][1]; en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    return ORDER[i][0], (t - st), en - st

def frame(t):
    if t > DUR - .4 and t > 5: t = 0.02   # loop: end on the opening frame
    CUR_T[0] = t
    n, lt, T_ = at(t)
    img = SH[n](min(lt / T_, 1.0), lt, T_)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
    return img
