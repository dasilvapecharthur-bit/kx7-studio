"""Episode 5 — GTA 6 broke my town. Shots s01..s28 with internal cuts (avg ~2.2 s per angle)."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/ep11')
from shadow import *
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
TIM = json.load(open('/home/claude/ep11/timing.json'))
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


# =============================================================== EP9 "THE SHADOWS"
from PIL import ImageFont
def glitch(img, k=1.0, seed=0):
    if k <= 0: return img
    rnd = np.random.RandomState(seed); im = img.copy(); H_ = im.shape[0]
    sh = int(10 * k)
    im[..., 0] = np.roll(img[..., 0], sh, 1); im[..., 2] = np.roll(img[..., 2], -sh, 1)
    for i in range(int(6 * k)):
        y0 = rnd.randint(0, H_ - 40); h = rnd.randint(8, 40)
        im[y0:y0 + h] = np.roll(im[y0:y0 + h], rnd.randint(-40, 40), 1)
    return im
def W_(sh, w, n=0, d=None): return wt(sh, w, n, default=d)
EYE_H = {'otto': 2.5, 'mia': 2.02, 'bob': 2.56, 'pepper': 2.16, 'mayor': 2.5, 'timmy': 1.72, 'c5': 2.5, 'c9': 2.38, 'c10': 2.62, 'c1': 2.5, 'c13': 2.55, 'c3': 2.5, 'c15': 2.5}
SHX = dict(open=0, mouth=0, smile=0)

def done(S, g=None): return sat(out(S, g, dof=(9.0, .1)), 1.15)
EATP = lambda t: dict(armR=(-1.25, .2, 1.9 + .35 * math.sin(t * 14)), armL=(-1.0, .2, 1.6), head=(0, -.05, .1 * math.sin(t * 14)))
def bite_cake(S, pos, yaw, t, s=.45):
    R = Ry(yaw); P = np.asarray(pos, f32)
    cake(S, P + R @ V(.0, 2.2 + .1 * math.sin(t * 14), 1.25), s * 1.9)
def tongue(S, pos, yaw, sc_=.86, t=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.ell(P + R @ V(0, 2.1 * sc_, .8 * sc_ + .1 * math.sin(t * 12)), V(.13, .08, .42), _m('#ff6fa0', .3), R)
def gday(cam, sun=(-.5, .55, .7), env='morning', k=1.35, fill=.4):
    S = sc(cam, env, sun=sun); strong_sun(S, k, fill); return S
def gnight(cam, sun=(.3, .7, .6)):
    return sc(cam, 'night', sun=sun)
def on_plane_z(S, P, wz):
    L = S.L.sun; P = np.asarray(P, f32); return P - L * ((P[2] - wz) / L[2])
def on_ground(S, P):
    L = S.L.sun; P = np.asarray(P, f32); return P - L * (P[1] / L[1])
def wallz(S, x, z, w, h, col='#f6e2b8'):
    S.rs.box(V(x, h, z), V(w, h, .12), _m(col, .2))
def actor(S, nm, pos, yaw=0.0, pose=None, expr='neutral', cast=True, ex=None, t=0.0, **kw):
    """visible character; cast=False -> no shadow"""
    f = lambda: ch(S, nm, pos, yaw, C.idle(t) if pose is None else pose, expr, ex=ex, **kw)
    if cast: f()
    else: no_cast(S, f)
def caster(S, nm, pos, yaw=0.0, pose=None, extra=None, t=0.0, **kw):
    """invisible body whose SHADOW is drawn (the living shadow)"""
    def f():
        ch(S, nm, pos, yaw, C.idle(t) if pose is None else pose, 'neutral', **kw)
        if extra: extra()
    caster_only(S, f)
def shfig(S, nm, pos, yaw=0.0, pose=None, t=0.0, eyes=None, k=1.0, **kw):
    """standing living shadow figure (pitch-black body, glowing eyes added in 2D via eyes list)"""
    ch(S, shadow_cast(nm), pos, yaw, C.idle(t) if pose is None else pose, 'sleep', ex=SHX, **kw)
    if eyes is not None: eyes.append((pos, yaw, EYE_H.get(nm, 2.4) * kw.get('sc', 1.0), nm, k))
def draw_eyes(img, S, eyes):
    for pos, yaw, h, nm, k in eyes:
        if nm == 'otto': img = rings2d(img, S, pos, yaw, h, k)
        else: img = eyes2d(img, S, pos, yaw, h, 1.0, k)
    return img
def rings2d(img, S, pos, yaw, h, k=1.0):
    """Otto's shadow: glowing round glasses rings"""
    R = Ry(yaw); P = np.asarray(pos, f32); im = img.copy()
    for sx in (-1, 1):
        try: x, y, d = proj(S, P + R @ V(sx * .21, h - .03, .6))
        except Exception: continue
        r = max(3, int(120 / max(d, .5)))
        cv2.ellipse(im, (int(x), int(y)), (r, r), 0, 0, 360, (250, 250, 255), max(2, r // 4), cv2.LINE_AA)
    glow = cv2.GaussianBlur(cv2.subtract(im, img), (0, 0), 6)
    res = cv2.add(im, (glow * .9).astype(np.uint8))
    return cv2.addWeighted(img, 1 - k, res, k, 0) if k < 1 else res
def blot2d(img, pts, col, r):
    im = img.copy()
    for x, y in pts: cv2.ellipse(im, (int(x), int(y)), (int(r * 1.5), int(r * .6)), 0, 0, 360, col, -1, cv2.LINE_AA)
    return im
def wall_mark(img, S, P, wz, col=(255, 110, 170), r=10, rx=1.6, ry=.55, ang=0):
    """2D mark (tongue...) where a 3D point's shadow lands on a wall plane z=wz"""
    try: x, y, d = proj(S, on_plane_z(S, P, wz))
    except Exception: return img
    im = img.copy(); rr = max(3, int(r * 8 / max(d, 1)))
    cv2.ellipse(im, (int(x), int(y)), (int(rr * rx), int(rr * ry)), ang, 0, 360, col, -1, cv2.LINE_AA)
    return im
def wall_eye(img, S, pos, yaw, h, wz, sz=20):
    R_ = Ry(yaw); P = np.asarray(pos, f32) + R_ @ V(0, h, .38)
    try: x, y, d = proj(S, on_plane_z(S, P, wz))
    except Exception: return img
    im = img.copy(); r = max(3, int(sz * 9 / max(d, 1)))
    cv2.ellipse(im, (int(x), int(y)), (r, int(r * 1.3)), 0, 0, 360, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.circle(im, (int(x), int(y)), max(1, r // 2), (20, 10, 20), -1, cv2.LINE_AA)
    return im
def cyan(img, k=.3): return grade(img, (60, 220, 255), k)
def redg(img, k=.3): return grade(img, (255, 50, 40), k)
def nightg(img, k=.2): return grade(img, (90, 80, 220), k)
def flashw(img, k):
    return (img.astype(np.float32) * (1 - k) + 255 * k).astype(np.uint8) if k > 0 else img
def fb(sz): return ImageFont.truetype(FB, sz)
def stamp(img, txt, lt, y=.2, fs=110, col=(230, 40, 40), rot=-8):
    return BT(img, txt, lt, y=y, fs=fs, col=col, rot=rot, shake=1)
def countdown(img, n, t=0.0, pulse_t=None, y=.11):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    s_ = 1.0
    if pulse_t is not None and 0 <= t - pulse_t < .3: s_ = 1 + .35 * (1 - (t - pulse_t) / .3)
    R = int(100 * s_); cx, cy = W // 2, int(H * y) + 20
    d.ellipse((cx - R - 10, cy - R - 10, cx + R + 10, cy + R + 10), fill=(20, 16, 30, 255))
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 70, 70, 255))
    d.pieslice((cx - R + 12, cy - R + 12, cx + R - 12, cy + R - 12), -90, -90 + 36 * max(0, n), fill=(255, 150, 150, 255))
    d.ellipse((cx - R + 30, cy - R + 30, cx + R - 30, cy + R - 30), fill=(255, 70, 70, 255))
    d.text((cx, cy + 4), str(max(0, n)), font=fb(int(R * 1.05)), fill=(255, 255, 255, 255), anchor='mm', stroke_width=4, stroke_fill=(120, 0, 0, 255))
    return np.array(pim.convert('RGB'))
def comment_bubble(img, txt, k, x, y):
    if k <= 0: return img
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim)
    f = fb(30); w = int(d.textlength(txt, font=f)) + 70; h = 64
    x = int(x + (1 - min(1, k * 1.6)) * 500); y = int(y)
    d.rounded_rectangle((x, y, x + w, y + h), 30, fill=(255, 255, 255, 240), outline=(30, 20, 38, 255), width=4)
    d.ellipse((x + 12, y + 14, x + 48, y + 50), fill=(255, 190, 60, 255))
    d.text((x + 58, y + h // 2), txt, font=f, fill=(30, 20, 38, 255), anchor='lm')
    return np.array(pim.convert('RGB'))
def screen_big(lines, size=(960, 540), bg='#06121a', fg='#bff4ff', fs=92):
    key = 'sb_' + '|'.join(lines)
    def mk():
        im = Image.new('RGB', size, bg); d = ImageDraw.Draw(im)
        y = size[1] // 2 - (len(lines) * (fs + 20)) // 2
        for ln in lines:
            d.text((size[0] // 2, y), ln, font=fnt(fs), fill=fg, anchor='ma'); y += fs + 20
        rnd = random.Random(3)
        for i in range(30):
            x = rnd.randint(0, size[0]); d.line((x, 0, x + rnd.randint(-8, 8), size[1]), fill=(40, 70, 80), width=1)
        return im
    return getimg(key, mk)

# ---- render-to-texture "movie of us" frames (cached per worker)
_MOV = {}
def movie_frame(kind):
    if kind in _MOV: return _MOV[kind]
    if kind == 'otto':
        S = sc(((0, 2.6, 6.5), (0, 2.3, 0), 40), 'morning'); day(S, 0)
        ch(S, 'otto', (0, 0, 0), 0, C.idle(0), 'neutral')
    elif kind == 'mia':
        S = sc(((0, 2.1, 5.6), (0, 1.85, 0), 40), 'morning'); day(S, 0)
        ch(S, 'mia', (0, 0, 0), 0, C.idle(0), 'smile')
    else:
        S = sc(((0, 2.4, 9), (0, 1.6, 0), 50), 'morning'); day(S, 0)
        ch(S, 'otto', (-.8, 0, 0), .2, C.walk(.3), 'happy'); ch(S, 'mia', (.8, 0, 0), -.2, C.walk(.5), 'happy')
    im = out(S)
    im = cv2.resize(im[440:845], (540, 304))
    _MOV[kind] = (np.dstack([im.astype(np.float32) / 255, np.ones(im.shape[:2], np.float32)]))
    return _MOV[kind]
def screen3d(S, img_f, c, w, h, k=1.0):
    S.box(V(*c), V(w, h, .05), None, '#ffffff', tex=world.img_tex, tp={'img': img_f}, emissive=k)
def tex_u(img):
    a = np.asarray(img)
    if a.dtype == np.uint8: a = a.astype(np.float32) / 255
    if a.shape[2] == 3: a = np.dstack([a, np.ones(a.shape[:2], np.float32)])
    return a

# poses
EAT = lambda t: dict(armR=(-1.05, .35, 2.1 + .25 * math.sin(t * 14)), armL=(-.6, .2, 1.2), head=(0, -.1, 0))
BLEH = lambda t: dict(armL=(-.2, 2.3, 1.7 + .3 * math.sin(t * 16)), armR=(-.2, 2.3, 1.7 + .3 * math.sin(t * 16 + 1)), head=(.12 * math.sin(t * 8), .1, 0))
WAVE = lambda t, s=1: dict(armR=(-.2, 2.4, .5 + .4 * math.sin(t * 10)), armL=(0, .15, .1))
PUSH = lambda t: dict(armL=(-1.45, .2, .25), armR=(-1.45, .2, .25), lean=.15, bob=.02 * math.sin(t * 30))
OPENPT = lambda t: dict(armR=(-1.3, .6, 0), armL=(0, .15, .2))
SPEECH = lambda t: dict(armR=(-.9, .5, .6 + .3 * math.sin(t * 5)), armL=(-.5, .3, .8 + .3 * math.sin(t * 4 + 1)))
YAWN = lambda t: dict(armL=(-.1, 2.8, .2), armR=(-.1, 2.8, .2), head=(0, -.3, 0), lean=-.1)

def bakery_set(S, t, x0=0.0, wall=True):
    plate9(S, 'bakery', (x0 * .25, 8.2, -22), 16.0, 9.0)
    if wall: wallz(S, 3.2, -2.4, 3.4, 2.6, '#fbe9c8')
def square_set(S, t, x0=0.0):
    plate9(S, 'square', (x0 * .25, 8.2, -22), 16.0, 9.0)
def night_set(S, t, x0=0.0, k=1.0):
    plate9(S, 'night', (x0 * .25, 8.2, -24), 16.0, 9.0, k=k)
def ground_n(): return plaza_fn('#5a5a86', '#545480', '#5a5a86', ext=1000, size=2.0)
def ground_c(): return plaza_fn('#4a1622', '#43121e', '#4a1622', ext=1000, size=2.0)
def ground_p(): return plaza_fn('#4a3028', '#42291f', '#4a3028', ext=1000, size=2.0)
def sash_low(S, pos, yaw=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.box(P + R @ V(0, 1.27 * 1.25, .4), V(.6, .075, .04), _m('#d93a32', .4, .1), R @ Rz(.75))
def mayor_c(S, t, pos, yaw, pose, expr='smug', cast=True):
    actor(S, 'mayor', pos, yaw, pose, expr, cast=cast)
    sash_low(S, pos, yaw)
def window_wall(S, x, z, col='#3a3f7a', w=5, h=5, win=(0, 2.4, 1.1, .9)):
    wx, wy, ww, wh = win
    S.rs.box(V(x, h - (h - (wy + wh)) / 2 + 0, z), V(w, (h - (wy + wh)) / 2, .15), _m(col, .3))     # above
    S.rs.box(V(x, (wy - wh) / 2, z), V(w, (wy - wh) / 2, .15), _m(col, .3))                         # below
    S.rs.box(V(x - (w + ww) / 2 - 0, wy, z), V((w - ww) / 2, wh, .15), _m(col, .3))
    S.rs.box(V(x + (w + ww) / 2, wy, z), V((w - ww) / 2, wh, .15), _m(col, .3))
    for dx, dy, ex, ey in ((0, wh, ww + .1, .08), (0, -wh, ww + .1, .08), (-ww, 0, .08, wh), (ww, 0, .08, wh), (0, 0, .04, wh)):
        S.rs.box(V(x + wx + dx, wy + dy, z + .18), V(ex, ey, .06), _m('#f4ecd8', .3))
CUP = lambda t: dict(armL=(-1.2, .55, 2.3), armR=(-1.2, .55, 2.3), head=(.15, 0, 0), lean=-.08, bob=.03 * math.sin(t * 20))

# =============================================================== EP11 "THE REFLECTION THAT'S ONE SECOND LATE" (horror)
C.CAST['otto_r'] = dict(C.CAST['otto'], skin='#cfdcec')
EYE_H['otto_r'] = 2.5
def ground_room(col='#4a3a5a'): return plaza_fn(col, col, col, ext=1000, size=2.0)
def mirrored(pose):
    p = dict(pose)
    if 'armL' in pose or 'armR' in pose:
        p['armL'], p['armR'] = pose.get('armR', (0, .15, .1)), pose.get('armL', (0, .15, .1))
    return p
MZ = -1.6   # mirror plane z
def mirror_room(S, t, wall='#2a2f5a', mx=0.0, mw=1.2, mh=1.35, my=1.9, room=True, fog=0.0):
    w = 6.0
    S.rs.box(V(0, (my - mh) / 2, MZ - .1), V(w, (my - mh) / 2, .1), _m(wall, .3))
    S.rs.box(V(0, (my + mh + 6.0) / 2, MZ - .1), V(w, (6.0 - my - mh) / 2, .1), _m(wall, .3))
    S.rs.box(V(mx - mw - (w - mw) / 2 - .01, my, MZ - .1), V((w - mw) / 2 - .5 + .5, mh, .1), _m(wall, .3))
    S.rs.box(V(mx + mw + (w - mw) / 2 + .01, my, MZ - .1), V((w - mw) / 2, mh, .1), _m(wall, .3))
    for dx, dy, ex, ey in ((0, mh, mw + .12, .1), (0, -mh, mw + .12, .1), (-mw, 0, .1, mh), (mw, 0, .1, mh)):
        S.rs.box(V(mx + dx, my + dy, MZ + .02), V(ex, ey, .07), _m('#c9a24a', .7))
    if room:   # the room inside the mirror (reflected)
        S.rs.box(V(0, 3, MZ - 5.2), V(6, 3, .1), _m(wall, .3))
        S.rs.box(V(0, -.02, MZ - 2.6), V(6, .02, 2.6), _m('#4a3a5a', .2))
def refl(S, nm, pos, yaw, pose, expr, ex=None, **kw):
    """character + its reflection behind the mirror plane"""
    P = np.asarray(pos, f32)
    ch(S, nm, P, yaw, pose, expr, ex=ex, **kw)
def reflection(S, nm, pos, yaw, pose, expr, **kw):
    P = np.asarray(pos, f32); R = V(P[0], P[1], 2 * MZ - P[2])
    ch(S, nm, R, PI - yaw, mirrored(pose), expr, **kw)
def mirror_fog(img, S, k, word=None, mx=0.0, mw=1.2, mh=1.35, my=1.9):
    if k <= 0: return img
    try:
        x0, y0, _ = proj(S, V(mx - mw, my + mh, MZ)); x1, y1, _ = proj(S, V(mx + mw, my - mh, MZ))
    except Exception: return img
    x0, x1 = sorted((int(x0), int(x1))); y0, y1 = sorted((int(y0), int(y1)))
    im = img.copy(); H, W = im.shape[:2]
    x0, x1, y0, y1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    if x1 - x0 < 4 or y1 - y0 < 4: return img
    reg = im[y0:y1, x0:x1].astype(np.float32)
    reg = cv2.GaussianBlur(reg, (0, 0), 9) * (1 - .6 * k) + np.array([215, 225, 235], np.float32) * .6 * k
    im[y0:y1, x0:x1] = reg.astype(np.uint8)
    if word:
        pim = Image.fromarray(im); d = ImageDraw.Draw(pim)
        fs = max(18, int((x1 - x0) / max(4, len(word)) * 1.3))
        d.text(((x0 + x1) // 2, (y0 + y1) // 2), word, font=fnt(fs), fill=(120, 20, 30), anchor='mm')
        im = np.array(pim)
    return im
def creepy(img, k=.3): return grade(img, (70, 110, 200), k)
def clock_hud(img, mins, t, y=.075):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    box = (W // 2 - 150, int(H * y) - 50, W // 2 + 150, int(H * y) + 50)
    d.rounded_rectangle(box, 18, fill=(10, 10, 14, 235), outline=(255, 40, 40), width=4)
    blink = int(t * 2) % 2
    d.text((W // 2, int(H * y)), "3%s%02d" % (':' if blink else ' ', mins), font=fb(64), fill=(255, 50, 50), anchor='mm')
    return np.array(pim.convert('RGB'))
def footprints(img, S, k, n=6):
    im = img.copy()
    for i in range(int(n * k)):
        z = MZ + .3 + i * .45; x = -.15 + (.3 if i % 2 else 0)
        try: px, py, d = proj(S, V(x, .01, z))
        except Exception: continue
        r = max(4, int(110 / max(d, 1)))
        cv2.ellipse(im, (int(px), int(py)), (r, int(r * .45)), 0, 0, 360, (40, 50, 70), -1, cv2.LINE_AA)
    return im
def otto_r_eyes(img, S, pos, yaw, k=1.0):
    return eyes2d(img, S, pos, yaw, 2.5, 1.0, k, sz=.8, col=(255, 255, 255))

# ---------------------------------------------------------------- s01 HOOK / COVER: reflection smiles, Otto doesn't
@shot('s01')
def _(u, t, T_):
    S = sc(((-1.2 + .3 * ease(t / 5), 2.4, 4.4 - .6 * ease(t / 5)), (.4, 1.9, MZ), 46), 'night', sun=(.3, .6, .7))
    mirror_room(S, t)
    ch(S, 'otto', (1.3, 0, -.5), PI + .35, C.idle(t), 'worry')
    reflection(S, 'otto_r', (1.3, 0, -.5), PI + .35, C.idle(t - .6), 'smug' if t > .3 else 'worry')
    img = creepy(out(S, ground_room()), .25)
    if .3 < t < .6:
        k = 1 - (t - .3) / .3
        img = zoompunch(img, 1 - k, .35); img = flashw(img, .6 * k); img = glitch(img, 1, seed=int(t * 60))
    if t < W_('s01', 'everyone', d=2.6):
        img = BT(img, "MY REFLECTION", t + .5, y=.08, fs=78, col=(255, 255, 255), rot=-2)
        return BT(img, "ISN'T ME", t + .5, y=.155, fs=96, col=(255, 70, 70), rot=-2)
    return BT(img, '...EXCEPT MINE', t - W_('s01', 'everyone', d=2.6), y=.1, fs=80, col=(255, 70, 70), rot=-3)

# ---------------------------------------------------------------- s02 Pepper / s03 Bob: perfect copies
def perfect_shot(sh, nm, pose_fn, wall, extra=None):
    @shot(sh)
    def _(u, t, T_):
        kp = W_(sh, 'perfect', d=2.6) - .1
        S = sc(((-1.2 + .3 * t / 3, 2.3, 4.4), (.4, 1.8, MZ), 46), 'morning', sun=(.3, .6, .7))
        mirror_room(S, t, wall=wall)
        p = pose_fn(t)
        ch(S, nm, (1.3, 0, -.5), PI + .35, p, 'smile')
        reflection(S, nm, (1.3, 0, -.5), PI + .35, p, 'smile')
        if extra: extra(S, t)
        img = out(S, ground_room('#d8c0a0'))
        return stamp(img, 'PERFECT', t - kp, y=.15, fs=110, col=(60, 200, 90)) if t > kp else img
    return _
perfect_shot('s02', 'pepper', lambda t: WAVE(t), '#f2b8c8')
def bob_extra(S, t):
    chef_hat(S, (1.3, 0, -.5), PI + .35, 3.25)
    R = V(1.3, 0, 2 * MZ + .5); chef_hat(S, R, -.35, 3.25)
perfect_shot('s03', 'bob', lambda t: dict(armR=(-.3, 2.5, 1.6 + .2 * math.sin(t * 6)), armL=(0, .15, .1)), '#c8e0f0', extra=bob_extra)

# ---------------------------------------------------------------- s04 one second late; it smiled
@shot('s04')
def _(u, t, T_):
    k1 = W_('s04', 'and', d=1.9) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    if c == 0:
        S = sc(((-1.1, 2.4, 4.4 - .2 * lt), (.4, 1.9, MZ), 46), 'night', sun=(.3, .6, .7))
        mirror_room(S, t)
        pz = lambda tt: dict(armR=(-.3, 2.4, .4 + .5 * math.sin(tt * 3)), armL=(0, .15, .1))
        ch(S, 'otto', (1.3, 0, -.5), PI + .35, pz(t), 'worry')
        reflection(S, 'otto_r', (1.3, 0, -.5), PI + .35, pz(t - 1.0), 'neutral')
        img = creepy(out(S, ground_room()), .2)
        return BT(img, '1 SECOND LATE', lt, y=.12, fs=86, col=(255, 255, 255), rot=-3)
    S = sc(((.2, 2.5, 1.4 - .3 * lt), (0, 2.4, MZ - 2), 36), 'night', sun=(.3, .6, .7))
    mirror_room(S, t)
    reflection(S, 'otto_r', (.0, 0, .3), PI, C.idle(t), 'smug' if lt > .8 else 'neutral')
    img = creepy(out(S, ground_room()), .3)
    if lt > .8: img = otto_r_eyes(img, S, V(0, 0, 2 * MZ - .3), 0.0, min(1, (lt - .8) / .4))
    return img

# ---------------------------------------------------------------- s05 3 AM, all mirrors fog: SWITCH
@shot('s05')
def _(u, t, T_):
    k1 = W_('s05', 'every', d=1.2) - .1; k2 = W_('s05', 'and', d=2.9) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    if c == 0:
        S = sc(((.2, 1.5, 1.6 - .3 * lt), (0, 1.2, -.3), 36), 'night')
        S.rs.box(V(0, .55, -.5), V(1.2, .55, .6), _m('#3a2a2a', .4))
        clock_digital(S, (0, 1.32, -.3), '3:00')
        S.rs.box(V(0, 3, -1.4), V(4, 3, .1), _m('#1a1d3a', .3))
        return creepy(out(S, ground_room()), .2)
    wall = ['#f2b8c8', '#c8e0f0', '#2a2f5a'][int(lt / .7) % 3] if c == 1 else '#2a2f5a'
    S = sc(((.6, 2.2, 3.2 - .4 * lt), (0, 1.9, MZ), 40), 'night', sun=(.3, .6, .7))
    mirror_room(S, t, wall=wall)
    img = creepy(out(S, ground_room()), .3)
    img = mirror_fog(img, S, min(1, lt / .6), 'SWITCH' if c == 2 else None)
    return BT(img, 'SWITCH', lt - .5, y=.15, fs=110, col=(255, 60, 60), rot=-4, shake=1) if c == 2 and lt > .5 else img

# ---------------------------------------------------------------- s06 Mia at the window
@shot('s06')
def _(u, t, T_):
    k1 = W_('s06', 'otto', d=1.5) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    S = sc(((-1.0 + .3 * c, 2.3, -3.8 + .3 * lt), (0, 2.1, 0), 42), 'night', sun=(.3, .6, .7))
    window_wall(S, 0, -.6, '#3a3f7a', win=(0, 2.3, 1.1, .95))
    S.rs.box(V(0, 3, 3.0), V(4, 3, .1), _m('#2a2f5a', .3))
    ch(S, 'mia', (0, .2, .6), PI, dict(armR=(-1.4, .4, .9 + .5 * math.sin(t * 16)), armL=(0, .15, .1)) if c == 0 else C.shock_pose(t), 'worry' if c == 0 else 'shock')
    img = creepy(out(S, ground_room('#2a2a40')), .25)
    if c == 0: return BT(img, 'KNOCK KNOCK', lt, y=.12, fs=80, col=(255, 255, 255), rot=-4)
    return speech(img, 'IT KNOCKED ON MY DOOR', lt, cx=.5, cy=.18, fs=50)

# ---------------------------------------------------------------- s07 not in my mirror; wet footprints
@shot('s07')
def _(u, t, T_):
    k1 = W_('s07', 'just', d=1.7) - .1; k2 = W_('s07', 'and', d=2.9) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    if c < 2:
        S = sc(((-1.1, 2.4, 4.4 - .3 * lt), (.4, 1.9, MZ), 46), 'night', sun=(.3, .6, .7))
        mirror_room(S, t)
        ch(S, 'otto', (1.3, 0, -.5), PI + .35, C.shock_pose(t), 'shock')
        img = creepy(out(S, ground_room()), .3)
        return BT(img, 'EMPTY', lt, y=.12, fs=100, col=(255, 255, 255), rot=-4) if c == 1 else img
    S = sc(((.0, 3.4, 2.8 - .3 * lt), (0, .2, MZ + .5), 46), 'night', sun=(.3, .6, .7))
    mirror_room(S, t)
    img = creepy(out(S, ground_room()), .3)
    return footprints(img, S, min(1, lt / 1.2))

# ---------------------------------------------------------------- s08 3:13 ... at 3:15 it stays out forever
@shot('s08')
def _(u, t, T_):
    k1 = W_('s08', 'mia', d=1.4) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    if c == 0:
        S = sc(((.2, 1.5, 1.4 - .2 * lt), (0, 1.25, -.3), 32), 'night')
        S.rs.box(V(0, .55, -.5), V(1.2, .55, .6), _m('#3a2a2a', .4))
        clock_digital(S, (0, 1.32, -.3), '3:13')
        S.rs.box(V(0, 3, -1.4), V(4, 3, .1), _m('#1a1d3a', .3))
        return clock_hud(creepy(out(S, ground_room()), .2), 13, t)
    S = sc(cface(0, 0, d=lerp(2.6, 2.3, lt / 2), fov=36, up=-.4, base=-.45), 'night', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, -1.6), V(4, 3, .1), _m('#2a2f5a', .3))
    ch(S, 'mia', (0, 0, 0), 0, C.idle(t), 'worry')
    img = creepy(out(S, ground_room()), .3)
    img = BT(img, 'FOREVER', lt - 1.0, y=.24, fs=100, col=(255, 60, 60), rot=-4) if lt > 1.0 else img
    return clock_hud(img, 13, t)

# ---------------------------------------------------------------- s09 street, last lamp, it waves at mom's window
@shot('s09')
def _(u, t, T_):
    k1 = W_('s09', 'wearing', d=1.9) - .1; k2 = W_('s09', 'waving', d=3.2) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    eyes = []
    S = sc([((0, 3.2, 10 - .8 * lt), (0, 1.8, 0), 44), ((1.6, 2.4, 3.6), (0, 2.2, 0), 38), ((-2.2, 2.2, 3.4 - .2 * lt), (0, 2.0, 0), 42)][c], 'night', sun=(.25, .55, .8))
    night_set(S, t)
    lamp_post(S, 1.2, -.4, 1.0)
    ch(S, 'otto_r', (0, 0, 0), [PI - .3, PI - .9, -.6][c], WAVE(t) if c == 2 else C.idle(t), 'smug')
    if c == 0:
        ch(S, 'otto', (-.9, 0, 3.6), PI, C.walk(lt * .6, .6, .3), 'shock'); ch(S, 'mia', (.9, 0, 4.0), PI, C.walk(lt * .6 + .3, .6, .3), 'worry')
    img = nightg(out(S, ground_n()), .15)
    img = lamp_glow2d(img, S, 1.2, -.4, 1.0)
    if c == 2: img = otto_r_eyes(img, S, (0, 0, 0), -.6)
    img = BT(img, 'MY BEANIE', lt, y=.14, fs=86, col=(120, 230, 120), rot=-4) if c == 1 else img
    return clock_hud(img, 14, t)

# ---------------------------------------------------------------- s10 hand mirror: look at yourself
@shot('s10')
def _(u, t, T_):
    k1 = W_('s10', 'i', d=1.6) - .1; k2 = W_('s10', 'it', d=3.2) - .1; k3 = W_('s10', 'and', d=3.8) - .1
    c = cut(t, k1, k2, k3); lt = t - [0, k1, k2, k3][c]
    if c < 2:
        S = sc(((0, 2.4, 6.2), (-.1, 1.6, 0), 44), 'night', sun=(.25, .55, .8))
        night_set(S, t)
        ch(S, 'mia', (-.9, 0, .6), PI / 2 + .3, dict(armR=(-1.5, .3, 0), armL=(0, .15, .1)), 'focus')
        S.rs.cap(V(-.35, 1.32, .95), V(-.33, 1.32, 1.0), .28, _m('#dfe8f5', .95, .3))
        ch(S, 'otto', (1.0, 0, .8), -.6, CUP(t) if c == 1 else C.idle(t), 'shout' if c == 1 else 'focus')
        img = nightg(out(S, ground_n()), .15)
        return BT(img, 'LOOK AT YOURSELF!', lt, y=.14, fs=70, col=(255, 255, 255), rot=-3, shake=1) if c == 1 else img
    s_ = 1.0 if c == 2 else max(.05, 1 - lt / .8)
    S = sc(((.4, 2.2, 3.6), (0, 2.0, 0), 40), 'night', sun=(.25, .55, .8), shake=.06 if c == 3 else 0, lt=lt)
    night_set(S, t)
    lamp_post(S, 1.2, -.4, 1.0)
    ch(S, 'otto_r', (lerp(0, -1.0, 1 - s_), 0, 0), .3, C.shock_pose(t) if c == 3 else C.idle(t), 'shock' if c == 3 else 'neutral', sc=s_)
    img = nightg(out(S, ground_n()), .15)
    img = lamp_glow2d(img, S, 1.2, -.4, 1.0)
    if c == 3:
        img = flashw(img, .5 * max(0, 1 - lt / .4))
        img = BT(img, 'AAAAH!', lt, y=.14, fs=120, col=(255, 60, 60), rot=-5, shake=1)
    return clock_hud(img, 14, t)

# ---------------------------------------------------------------- s11 covered mirrors, safe
@shot('s11')
def _(u, t, T_):
    S = sc(((1.3 - .2 * t, 2.4, 3.4), (-.2, 1.9, MZ), 44), 'morning', sun=(.3, .6, .7))
    mirror_room(S, t, room=False)
    S.rs.box(V(0, 1.9, MZ + .15), V(1.25, 1.55, .05), _m('#f4f0e6', .2))
    ch(S, 'otto', (.8, 0, .3), -.3, dict(C.idle(t), armL=(-.1, .4, .3), armR=(-.1, .4, .3)), 'happy')
    img = out(S, ground_room('#c89a6a'))
    return stamp(img, 'SAFE', t - W_('s11', 'safe', d=2.0), y=.16, fs=120, col=(60, 200, 90)) if t > W_('s11', 'safe', d=2.0) else img

# ---------------------------------------------------------------- s12 "why did you come home twice?"
@shot('s12')
def _(u, t, T_):
    k1 = W_('s12', 'otto', d=1.6) - .1; k2 = W_('s12', 'twice', d=3.0) - .2
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    S = sc([((.4, 2.6, 6.2), (0, 1.8, -.5), 44), cface(0, 0, d=2.8, fov=36, up=-.15, side=.4), ((-.4, 2.6, 7.2 - .5 * lt), (.6, 1.9, -1.5), 44)][c], 'morning', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, -3.2), V(5, 3, .1), _m('#f2d8a8', .3))
    S.rs.box(V(1.8, 1.6, -3.05), V(.7, 1.6, .05), _m('#6a3a24', .3))
    if c != 1: ch(S, 'mom', (-.8 if c == 0 else -1.6, 0, -.6), .5, dict(SPEECH(t), **talk(t)), 'neutral')
    ch(S, 'otto', (0, 0, 0) if c == 1 else ((.7, 0, .8) if c == 0 else (-.3, 0, 1.0)), 0 if c == 1 else -.6, C.idle(t) if c < 2 else C.shock_pose(t), 'smile' if c < 2 else 'shock')
    if c == 2: ch(S, 'otto_r', (1.8, 0, -2.6), -.2, WAVE(t), 'smug')
    img = out(S, ground_room('#c89a6a'))
    if c == 2:
        img = otto_r_eyes(img, S, (1.8, 0, -2.6), -.2, min(1, lt / .5))
        img = BT(img, 'TWICE?!', lt, y=.12, fs=120, col=(255, 60, 60), rot=-5, shake=1)
    return img

# ---------------------------------------------------------------- s13 CTA, it looks at you
@shot('s13')
def _(u, t, T_):
    S = sc(cface(0, 0, d=lerp(3.0, 2.3, t / 4), fov=36, up=-.15), 'night', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, -1.6), V(4, 3, .1), _m('#1a1d3a', .3))
    ch(S, 'otto_r', (0, 0, 0), 0, C.idle(t), 'smug')
    img = creepy(out(S, ground_room()), .35)
    img = otto_r_eyes(img, S, (0, 0, 0), 0)
    img = BT(img, 'LIKE BEFORE YOURS', t, y=.08, fs=64, col=(255, 255, 255), rot=-2)
    img = BT(img, 'BLINKS FIRST', t - .2, y=.145, fs=76, col=(255, 70, 70), rot=-2)
    kc = W_('s13', 'comment', d=2.0)
    return BT(img, 'CHECK YOUR MIRROR?', t - kc, y=.24, fs=60, col=(255, 220, 50), rot=-2) if t > kc else img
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
