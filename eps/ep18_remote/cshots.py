"""Episode 5 — GTA 6 broke my town. Shots s01..s28 with internal cuts (avg ~2.2 s per angle)."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/ep18')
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
TIM = json.load(open('/home/claude/ep18/timing.json'))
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
# =============================================================== EP15 "THE PRESENT" (old bright engine, HQ)
C.CAST['sis'] = C.CAST.get('sis', C.CAST['otto'])
SNOW = lambda: plaza_fn('#f4f8ff', '#e6eefa', '#f4f8ff', ext=1000, size=2.0)
def floor_r(col='#c88f5a'): return plaza_fn(col, col, col, ext=1000, size=2.0)
def snowfx(img, t, n=70, seed=1, sz=3):
    H, W = img.shape[:2]; r = np.random.RandomState(seed); im = img.copy()
    xs = r.rand(n) * W; ys = r.rand(n) * H; sp = 90 + r.rand(n) * 140; sw = r.rand(n) * 6
    for i in range(n):
        x = int((xs[i] + 30 * math.sin(t * 1.5 + sw[i])) % W); y = int((ys[i] + sp[i] * t) % H)
        cv2.circle(im, (x, y), int(sz * (.6 + r.rand())), (255, 255, 255), -1, cv2.LINE_AA)
    return im
def cyan(img, k=.2): return grade(img, (90, 210, 255), k)
def dark(img, k=.3): return grade(img, (20, 30, 90), k)
def shk(cam, amp, t):
    if amp <= 0: return cam
    a, b, f = cam
    d = V(amp * math.sin(t * 47), amp * .7 * math.sin(t * 61 + 1), amp * math.sin(t * 53 + 2))
    return (tuple(np.asarray(a, f32) + d), tuple(np.asarray(b, f32) + d * .4), f)
def tree(S, x, z, s=1.0, lit=1.0, t=0.0, snow=False):
    S.rs.cap(V(x, 0, z), V(x, .7 * s, z), .22 * s, _m('#6a3a1c', .4))
    for k, (y, r, h) in enumerate(((.5, 1.25, .55), (1.1, 1.0, .5), (1.65, .75, .45), (2.1, .5, .4))):
        S.rs.ell(V(x, y * s + .45 * s, z), V(r * s, h * s, r * s), _m('#2f9a4a' if not snow else '#e8f4ff', .35))
    S.rs.ell(V(x, 2.65 * s, z), V(.2 * s, .2 * s, .2 * s), _m('#ffd23f', .3, .8 * lit))
    cols = ('#ff3b3b', '#fff27a', '#47b4ff', '#ff6fd0', '#7dff8a')
    for i in range(16):
        a = i * 2.4 + .4; yy = .7 + (i % 8) * .24; rr = (1.15 - yy * .36) * s * .92
        on = lit * (.55 + .45 * math.sin(t * 5 + i * 1.7)) if lit < 1.01 else lit
        S.rs.ell(V(x + rr * math.cos(a), yy * s + .5 * s, z + rr * math.sin(a) + .05), V(.09 * s, .09 * s, .09 * s), _m(cols[i % 5], .3, max(0, on)))
def gift(S, x, z, col='#d8202a', s=1.0, lid=0.0, rib=1.0, y=0.0, bow=1.0, rc='#ffcf3f'):
    w = .55 * s; h = .5 * s
    S.rs.box(V(x, y + h / 2 + .02, z), V(w, h / 2, w), _m(col, .3))
    S.rs.box(V(x, y + h / 2 + .02, z), V(w * 1.03, h / 2 * 1.03, w * .16 * rib), _m(rc, .4))
    S.rs.box(V(x, y + h / 2 + .02, z), V(w * .16 * rib, h / 2 * 1.03, w * 1.03), _m(rc, .4))
    R = Rz(-.9 * lid)
    S.rs.box(V(x - lid * w * .9, y + h + .06 * s + lid * w * 1.1, z), V(w * 1.08, .06 * s, w * 1.08), _m(col, .3), R)
    if bow > 0:
        by = y + h + .2 * s + lid * w * 1.2; bx = x - lid * w
        S.rs.ell(V(bx - .13 * s, by, z), V(.15 * s, .1 * s, .1 * s), _m(rc, .3), Rz(.4)); S.rs.ell(V(bx + .13 * s, by, z), V(.15 * s, .1 * s, .1 * s), _m(rc, .3), Rz(-.4))
def tagcard(S, x, y, z, col='#fffbe8'): S.rs.box(V(x, y, z), V(.2, .13, .015), _m(col, .3))
def globe(S, p, s=1.0, t=0.0, glow=1.0, up=1.0):
    P = np.asarray(p, f32)
    S.rs.cap(P, P + V(0, .12 * s, 0), .62 * s, _m('#6b3d1c', .3)); S.rs.cap(P + V(0, .12 * s, 0), P + V(0, .2 * s, 0), .66 * s, _m('#e8c040', .3))
    S.rs.ell(P + V(0, .34 * s, 0), V(.52 * s, .12 * s, .52 * s), _m('#f4f8ff', .3))
    S.rs.box(P + V(-.12 * s, .62 * s, .02), V(.17 * s, .16 * s, .17 * s), _m('#d9742a', .3, .25 * glow))
    S.rs.ell(P + V(-.12 * s, .86 * s, .02), V(.24 * s, .14 * s, .24 * s), _m('#b8321e', .3))
    S.rs.ell(P + V(.22 * s, .66 * s, .08), V(.12 * s, .26 * s, .12 * s), _m('#2f9a4a', .3))
    S.rs.ell(P + V(.02 * s, .5 * s, .26), V(.05 * s, .1 * s, .05 * s), _m('#2a4a8a', .3)); S.rs.ell(P + V(.02 * s, .63 * s, .26), V(.05 * s, .05 * s, .05 * s), _m('#f2c9a0', .3)); S.rs.ell(P + V(.02 * s, .69 * s, .26), V(.06 * s, .035 * s, .06 * s), _m('#2f9a4a', .3))
    for i in range(14):
        a = i * 1.9 + t * .8
        S.rs.ell(P + V(.42 * s * math.cos(a) * ((i % 3 + 1) / 3), (.4 + ((i * .17 + t * .25) % .85)) * s, .42 * s * math.sin(a) * ((i % 3 + 1) / 3)), V(.03 * s, .03 * s, .03 * s), _m('#ffffff', .2, .8))
def dome2d(img, S, p, r, k=1.0, big=False):
    try: x, y, d = proj(S, V(*p))
    except Exception: return img
    R = int(r * 1.0 / max(d, .3) * 720 / 1.2) if not big else int(r)
    ov = img.copy(); cx, cy = int(x), int(y)
    cv2.circle(ov, (cx, cy), R, (170, 220, 255), -1, cv2.LINE_AA)
    img = cv2.addWeighted(ov, .13 * k, img, 1 - .13 * k, 0)
    cv2.circle(img, (cx, cy), R, (225, 245, 255), max(2, R // 45), cv2.LINE_AA)
    cv2.ellipse(img, (cx - R // 3, cy - R // 3), (R // 4, R // 7), -40, 0, 360, (255, 255, 255), -1, cv2.LINE_AA)
    return img
def lroom(S, t, lit=1.0, wall='#ffd9a8', night=False, gifts=True, xmas=True):
    room_box(S, wall); couch(S, -4.2, -6.0)
    if xmas:
        tree(S, 5.2, -5.2, 1.5, lit, t)
        if gifts:
            gift(S, 4.0, -3.7, '#2a6ad8', .8, y=0); gift(S, 6.4, -3.6, '#2fa84a', .7); gift(S, 3.3, -4.6, '#ff8fb0', .6)
    S.rs.box(V(-7.8, 4.0, -3.2), V(.15, 1.3, 1.6), _m('#bfe6ff', .1, .15 if night else .5))
BXP = (1.4, 0, -2.2)
def bigbox(S, lid=0.0, rib=1.0, y=0.0): gift(S, BXP[0], BXP[2], '#d8202a', 1.7, lid=lid, rib=rib, y=y)
def hand_giant(S, t, amp=1.0):
    ox = .5 * math.sin(t * 20) * amp; oy = .3 * math.sin(t * 17) * amp
    S.rs.box(V(ox, 6.4 + oy, 1.0), V(2.6, 1.0, 1.4), _m('#f2c9a0', .4))
    for i in range(4):
        S.rs.cap(V(ox - 2.1 + i * 1.4, 6.4 + oy, 2.2), V(ox - 2.1 + i * 1.4, 3.6 + oy, 3.4), .65, _m('#f2c9a0', .4))
    S.rs.cap(V(ox + 2.4, 6.2 + oy, 2.0), V(ox + 3.4, 4.2 + oy, 3.0), .7, _m('#f2c9a0', .4))
def W2(sh, w, d): return W_(sh, w, d=d)
def sstreet(S, t): town(S); world.clouds(S, t)

# ---- EP15 "THE WALL" shots
WALLZ = -15.0
def wall(S, h=30.0, z=WALLZ, x=0.0, w=34.0, col='#f4f1ea', yaw=0.0):
    if h <= .05: return
    R = Ry(yaw)
    S.rs.box(V(x, h / 2, z), V(w, h / 2, .8), _m(col, .3, .5), R)
    for yy in np.arange(4.0, h, 4.0):
        S.rs.box(V(x, yy, z) + R @ V(0, 0, .82), V(w, .07, .02), _m('#b9b4a8', .4), R)
    for xx in np.arange(-w + 4, w, 6.0):
        S.rs.box(V(x, 0, z) + R @ V(xx, h / 2, .82), V(.07, h / 2, .02), _m('#b9b4a8', .4), R)
def walls3(S, k):
    h = 26 * k
    wall(S, h, WALLZ); wall(S, h, z=0, x=-18, w=34, yaw=PI / 2); wall(S, h, z=0, x=18, w=34, yaw=PI / 2); wall(S, h, z=14)
def bars(S, y0=20, y1=60, n=26, col='#15151c'):
    for i in range(n):
        x = -40 + i * 3.2
        S.rs.cap(V(x, y0, -30), V(x, y1, -30), .35, _m(col, .5))
    S.rs.cap(V(-45, y1 - 4, -30), V(45, y1 - 4, -30), .4, _m(col, .5))
def eye(S, p, s=1.0, blink=0.0, look=(0, 0)):
    P = np.asarray(p, f32)
    S.rs.ell(P, V(3.2 * s, 2.3 * s * max(.08, 1 - blink), 1.6 * s), _m('#fff8f0', .3))
    S.rs.ell(P + V(look[0] * s, look[1] * s, 1.2 * s), V(1.3 * s, 1.3 * s * max(.08, 1 - blink), .5 * s), _m('#3a8a4a', .3))
    S.rs.ell(P + V(look[0] * s, look[1] * s, 1.6 * s), V(.6 * s, .6 * s * max(.08, 1 - blink), .3 * s), _m('#101010', .2))
def sub(t, T_, n):
    c = min(n - 1, int(t / T_ * n)); d = T_ / n; return c, t - c * d, d
def crowd(S, t, pts, face=0.0, pose=None, ex='worry'):
    nms = ['c1', 'c2', 'c3', 'c5', 'c9', 'c10', 'c13', 'c15']
    for i, (x, z) in enumerate(pts):
        ch(S, nms[i % len(nms)], (x, 0, z), face + .15 * math.sin(i), (pose or C.idle)(t + i * .3), ex)
def Sd(cam, k=1.3): 
    S = sc(cam, 'morning', sun=(-.5, .55, .7)); strong_sun(S, k, .45); return S
def sky_white(img, k): return cv2.addWeighted(img, 1 - k, np.full_like(img, 245), k, 0)
GR = lambda: plaza_fn('#e9d7a8', '#e2cf9e', '#e9d7a8', ext=1000, size=2.0)
CRW = [(-2.6, -2.0), (2.8, -1.4), (-4.4, -4.0), (4.6, -3.6), (-1.0, -5.6), (1.6, -6.4)]

# ---- EP17 "THE SNOW GLOBE"
SNW = lambda: plaza_fn('#f4f8ff', '#e6eefa', '#f4f8ff', ext=1000, size=2.0)
WOOD = lambda: plaza_fn('#8a5a2b', '#7d5226', '#8a5a2b', ext=1000, size=2.0)
def Sg(cam, k=1.2):
    S = sc(cam, 'morning', sun=(-.5, .55, .7)); strong_sun(S, k, .5); return S
def dome(img, k=1.0, shine=True):
    H, W = img.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
    m = np.clip((d - .62) / .5, 0, 1)[..., None] * .55 * k
    tint = np.array([170, 215, 255], np.float32)
    out_ = img.astype(np.float32) * (1 - m) + tint * m
    out_ = out_.astype(np.uint8)
    if shine:
        ov = np.zeros_like(out_)
        cv2.ellipse(ov, (int(W * .5), int(H * .5)), (int(W * .46), int(H * .40)), 0, 195, 250, (255, 255, 255), 16, cv2.LINE_AA)
        cv2.ellipse(ov, (int(W * .5), int(H * .5)), (int(W * .46), int(H * .40)), 0, 258, 270, (255, 255, 255), 16, cv2.LINE_AA)
        out_ = cv2.addWeighted(out_, 1, ov, .55 * k, 0)
    return out_
def umbrella(S, x, z, col='#e63a3a'):
    S.rs.cap(V(x, 0, z), V(x, 2.2, z), .06, _m('#4a3a2a', .4)); S.rs.ell(V(x, 2.3, z), V(.9, .35, .9), _m(col, .3))
def shovel(S, x, z):
    S.rs.cap(V(x, 0, z), V(x + .3, 2.0, z), .06, _m('#6a4a2a', .4)); S.rs.box(V(x - .05, .15, z), V(.28, .3, .04), _m('#9aa0aa', .3))
def cup(S, x, z):
    S.rs.cap(V(x, .55, z), V(x, 1.0, z), .22, _m('#7a4a2a', .3)); S.rs.ell(V(x, 1.0, z), V(.22, .04, .22), _m('#4a2a1a', .3))
def stall(S, x, z, col):
    S.rs.box(V(x, .6, z), V(1.2, .6, .6), _m('#a9743a', .4)); S.rs.box(V(x, 2.2, z), V(1.4, .12, .8), _m(col, .3))
def room(S, z=-110):
    S.rs.box(V(0, -9, z), V(160, 1, 80), _m('#c9a37a', .6))
    S.rs.box(V(0, 40, z - 78), V(160, 60, .5), _m('#e9d9bf', .6))
    S.rs.box(V(-40, 52, z - 76), V(22, 20, .6), _m('#bfe6ff', .1, .7))
    S.rs.box(V(30, 16, z - 20), V(34, 1.4, 12), _m('#7a4a2a', .5)); S.rs.box(V(30, 34, z - 20), V(34, 1.4, 12), _m('#7a4a2a', .5))
    for i in range(4): S.rs.box(V(18 + i * 8, 25, z - 20), V(2.5, 7, 2.5), _m(['#d8202a', '#2a6ad8', '#2fa84a', '#e6a93a'][i], .4))
    S.rs.cap(V(-20, -8, z - 24), V(-20, 40, z - 24), 1.4, _m('#2a2a30', .4)); S.rs.ell(V(-20, 46, z - 24), V(10, 7, 10), _m('#fff2b0', .2, .9))
def gball(S, x, z, s=1.0, hue='#d8202a'):
    S.rs.box(V(x, .5 * s, z), V(1.7 * s, .5 * s, 1.7 * s), _m('#6a3d1a', .4))
    S.rs.box(V(x, 1.3 * s, z), V(.6 * s, .3 * s, .6 * s), _m(hue, .3)); S.rs.cap(V(x, 1.6 * s, z), V(x, 2.2 * s, z), .45 * s, _m('#f4f1ea', .4))
    S.rs.cap(V(x - .5 * s, 1.1 * s, z + .5 * s), V(x - .5 * s, 2.0 * s, z + .5 * s), .5 * s, _m('#d9b08a', .4)); S.rs.ell(V(x - .5 * s, 2.1 * s, z + .5 * s), V(.65 * s, .3 * s, .65 * s), _m('#e63a3a', .3))
    for j in range(8):
        an = j * PI / 8; pts = [V(x + 1.65 * s * math.cos(an) * math.cos(a_), 1.0 * s + 1.65 * s * math.sin(a_) + .6 * s, z + 1.65 * s * math.sin(an) * math.cos(a_)) for a_ in np.linspace(0, PI, 9)]
        for p0, p1 in zip(pts[:-1], pts[1:]): S.rs.cap(p0, p1, .045 * s, _m('#9fd0f0', .2, .3))
_RB = {}
def roomsky(img, k=1.0, sh=0.0):
    H, W = img.shape[:2]
    if 'r' not in _RB:
        r = np.zeros((H, W, 3), np.uint8); r[:] = (236, 222, 196)
        r[:, :, :] = np.clip(r + np.linspace(-14, 10, H)[:, None, None], 0, 255).astype(np.uint8)
        cv2.rectangle(r, (int(W * .05), int(H * .06)), (int(W * .40), int(H * .26)), (190, 228, 255), -1); cv2.rectangle(r, (int(W * .05), int(H * .06)), (int(W * .40), int(H * .26)), (140, 100, 60), 10)
        cv2.line(r, (int(W * .225), int(H * .06)), (int(W * .225), int(H * .26)), (140, 100, 60), 8)
        for yy in (.46, .64):
            cv2.rectangle(r, (int(W * .38), int(H * yy)), (int(W * 1.0), int(H * yy) + 26), (110, 70, 40), -1)
            x = int(W * .42)
            for i in range(9):
                w = 28 + (i * 13) % 22; h = 80 + (i * 29) % 70; c = [(200, 40, 40), (40, 90, 200), (50, 160, 70), (230, 170, 50), (150, 70, 200)][i % 5]
                cv2.rectangle(r, (x, int(H * yy) - h), (x + w, int(H * yy)), c, -1); x += w + 6
        cv2.rectangle(r, (int(W * .12), int(H * .36)), (int(W * .12) + 22, int(H * .62)), (50, 50, 60), -1)
        cv2.ellipse(r, (int(W * .12) + 11, int(H * .34)), (95, 70), 0, 0, 360, (255, 244, 190), -1)
        _RB['r'] = cv2.GaussianBlur(r, (0, 0), 9)
    r = _RB['r']
    if sh: M = np.float32([[1, 0, sh * 30], [0, 1, sh * 20]]); r = cv2.warpAffine(r, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    f = img.astype(np.int16)
    m = ((f[..., 2] > f[..., 0] + 28) & (f[..., 2] > 150)) | ((f[..., 0] > 235) & (f[..., 1] > 235) & (f[..., 2] > 235) & False)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)[..., None] * k
    return (img * (1 - m) + r * m).astype(np.uint8)
def roll(img, a, sc_=1.15):
    h_, w_ = img.shape[:2]; M = cv2.getRotationMatrix2D((w_ / 2, h_ / 2), math.degrees(a), sc_)
    return cv2.warpAffine(img, M, (w_, h_), borderMode=cv2.BORDER_REFLECT)
def spin_in(img, k):
    return roll(img, PI * k, 1.0 + .6 * math.sin(PI * k)) if k > 0 else img
def Ttext(img, s, lt, **k): return BT(img, s, lt + .2, y=.1, rot=-3, **k)


# ---- EP18 "THE REMOTE"
from PIL import Image as _I, ImageDraw as _D, ImageFont as _F
_FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
def ptext(img, txt, cx, cy, size=60, col=(255, 255, 255), stroke=5):
    im = _I.fromarray(img); d = _D.Draw(im); f = _F.truetype(_FONT, size)
    d.text((cx, cy), txt, font=f, fill=col, anchor='mm', stroke_width=stroke, stroke_fill=(20, 20, 30))
    return np.array(im)
def frozen(img, k=1.0):
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY); g3 = np.stack([g] * 3, -1)
    o = cv2.addWeighted(img, 1 - .55 * k, g3, .55 * k, 0)
    tint = np.zeros_like(o); tint[:] = (150, 190, 255)
    o = cv2.addWeighted(o, 1 - .22 * k, tint, .22 * k, 0)
    H, W = o.shape[:2]
    cv2.rectangle(o, (W - 110, 60), (W - 90, 110), (255, 255, 255), -1); cv2.rectangle(o, (W - 75, 60), (W - 55, 110), (255, 255, 255), -1)
    return o
def recdot(img, t):
    if int(t * 2) % 2 == 0: cv2.circle(img, (60, 70), 16, (255, 40, 40), -1, cv2.LINE_AA)
    return ptext(img, 'REC', 140, 70, 34, (255, 255, 255), 3)
def menu(img, sel, k=1.0):
    H, W = img.shape[:2]; ov = img.copy()
    names = ['PLAY', 'PAUSE', 'REWIND', 'SKIP']
    for i, n in enumerate(names):
        y0 = int(H * .22 + i * 118); on = (i == sel)
        cv2.rectangle(ov, (90, y0), (W - 90, y0 + 98), (255, 235, 60) if on else (30, 30, 50), -1, cv2.LINE_AA)
    img = cv2.addWeighted(img, 1 - .85 * k, ov, .85 * k, 0)
    for i, n in enumerate(names):
        y0 = int(H * .22 + i * 118); on = (i == sel)
        img = ptext(img, n, W // 2, y0 + 49, 52, (20, 20, 30) if on else (255, 255, 255), 0 if on else 3)
    return img
def spinner(img, t, cx=None, cy=None, r=60):
    H, W = img.shape[:2]; cx = cx or W // 2; cy = cy or int(H * .45)
    cv2.circle(img, (cx, cy), r, (255, 255, 255), 8, cv2.LINE_AA)
    a = int(t * 360 * 1.5) % 360
    cv2.ellipse(img, (cx, cy), (r, r), 0, a, a + 90, (255, 70, 70), 12, cv2.LINE_AA)
    return img
def arrows(img, d, k):
    H, W = img.shape[:2]; y = int(H * .88); x0 = W // 2
    for j in range(2):
        x = x0 + d * (j * 70 - 35)
        pts = np.array([[x - d * 30, y - 38], [x - d * 30, y + 38], [x + d * 30, y]], np.int32)
        cv2.fillPoly(img, [pts], (255, 255, 255), cv2.LINE_AA)
    cv2.rectangle(img, (60, int(H * .94)), (W - 60, int(H * .94) + 10), (255, 255, 255), 2)
    cv2.circle(img, (int(60 + (W - 120) * k), int(H * .94) + 5), 14, (255, 70, 70), -1, cv2.LINE_AA)
    return img
def screen_edge(img, k):
    H, W = img.shape[:2]; m = 26
    cv2.rectangle(img, (m, m), (W - m, H - m), (255, 255, 255), 3 if k < 1 else 5)
    for (x, y, dx, dy) in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        cv2.line(img, (x, y), (x + dx * 60, y), (255, 70, 70), 6); cv2.line(img, (x, y), (x, y + dy * 60), (255, 70, 70), 6)
    return img
def remote(S, y, ox=0.0):
    S.rs.box(V(ox, y, 1.0), V(1.7, .35, 4.2), _m('#8a8a98', .4)); S.rs.ell(V(ox, y - .4, -.6), V(.9, .3, .9), _m('#e61a1a', .3, .6))
    S.rs.ell(V(ox - .8, y - .35, 1.6), V(.4, .2, .4), _m('#2a6ad8', .3)); S.rs.ell(V(ox + .8, y - .35, 1.6), V(.4, .2, .4), _m('#2fa84a', .3)); S.rs.ell(V(ox, y - .35, 2.8), V(.4, .2, .4), _m('#ffd23f', .3))
def thumb(S, y, gap=2.0, ox=0.0):
    S.rs.cap(V(ox, y - 1.4 - gap - 9, -.6), V(ox, y - 1.4 - gap, -.6), 1.0, _m('#f2c9a0', .4)); S.rs.ell(V(ox, y - 1.3 - gap, -.6), V(1.05, .5, 1.05), _m('#f2c9a0', .4))
def pie(S, x, y, z): S.rs.cap(V(x, y, z), V(x, y + .18, z), .45, _m('#d9a05b', .4)); S.rs.ell(V(x, y + .2, z), V(.4, .08, .4), _m('#8a3a2a', .4))
def birds(S, t, y=6.0):
    for i in range(5): S.rs.ell(V(-6 + i * 3.0, y + (i % 2) * 1.4, -4 - i), V(.35, .12, .22), _m('#2a2a30', .4)); S.rs.ell(V(-6 + i * 3.0 - .3, y + (i % 2) * 1.4 + .1, -4 - i), V(.3, .05, .2), _m('#2a2a30', .4))
FZ = lambda: C.idle(0)

@shot('s01')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((-3 + 1.5 * lt / d, 2.6, 8.0), (0, 2.4, 0), 44), ((1.2, 2.2, 5.4), (.2, 3.4, 0), 40), ((3.0, 1.9, 4.6), (3.4, 1.0, -2.2), 40), ((0, 3.0, 9.0), (0, 4.0, -4), 50)]
    S = Sg(cams[c]); sstreet(S, t); birds(S, t, 5.0 + .0)
    crowd(S, 0, CRW[:5], 0.0, None, 'neutral'); ch(S, 'otto', (0, 0, 0), .1, FZ(), 'neutral'); ch(S, 'pepper', (-1.6, 0, 1.0), .4, FZ(), 'neutral')
    img = done(S, GR())
    img = frozen(img, min(1, t / 1.5))
    return Ttext(img, ('EVERYTHING FREEZES', 'EXACTLY ONE MINUTE', 'BIRDS STOP IN THE AIR', 'NOBODY NOTICES')[c], lt, fs=78, col=(255, 235, 60))

@shot('s02')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.4, 8.0), (0, 1.8, 0), 46), ((-2.4 + 3.0 * lt / d, 1.8, 4.4), (0, 1.5, -1), 40), ((0, 6.0, 9.0), (0, 1.0, -1), 56)]
    S = Sg(cams[c]); sstreet(S, t)
    crowd(S, 0, CRW, 0.0, None, 'neutral')
    ch(S, 'otto', (-2.0 + t * .6, 0, 2.0), PI * .1, C.walk(t * 1.3), 'happy')
    img = frozen(done(S, GR()), 1.0)
    return Ttext(img, ('EXCEPT ME', 'ONLY I CAN MOVE', 'FROZEN TOWN')[c], lt, fs=88, col=(255, 235, 60))

@shot('s03')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((-1.0, 1.8, 4.0), (-1.6, 1.5, 0), 36), ((1.4, 1.9, 3.6), (1.6, 1.8, 0), 34), cface(-1.6, 0, d=2.6, fov=32, up=-1.5), ((0, 2.6, 7.0), (0, 1.8, 0), 44)]
    cm = cams[c]
    S = Sg(cm); sstreet(S, t)
    ch(S, 'pepper', (-1.6, 0, 0), .2, dict(FZ(), armR=(-1.0, .2, .3)), 'happy'); pie(S, -1.0, 1.2, .5)
    ch(S, 'bob', (1.6, 0, 0), -.2, dict(C.shock_pose(0)), 'shock')
    crowd(S, 0, CRW[2:5], 0, None, 'neutral'); ch(S, 'otto', (0, 0, 1.4), 0, dict(WAVE(t)), 'smile')
    img = frozen(done(S, GR()), 1.0)
    if c == 2:
        H, W = img.shape[:2]; cv2.ellipse(img, (int(W * .47) - 45, int(H * .745)), (46, 18), 12, 0, 360, (25, 25, 30), -1, cv2.LINE_AA); cv2.ellipse(img, (int(W * .47) + 45, int(H * .745)), (46, 18), -12, 0, 360, (25, 25, 30), -1, cv2.LINE_AA)
    return Ttext(img, ('STUCK HOLDING A PIE', 'STUCK IN A SNEEZE', 'I DRAW MUSTACHES', 'THEY NEVER FIND OUT')[c], lt, fs=72, col=(255, 235, 60))

@shot('s04')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.0, 5.0), (0, 2.0, 0), 38), ((2, 1.6, 4.0), (0, 14, -30), 58), ((0, 1.4, 3.0), (0, 20, -40), 62)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), .1, dict(FZ(), head=(-.6, 0, 0)), 'worry')
    if c > 0: S.rs.ell(V(0, 24, -40), V(.8, .8, .8), _m('#ff2a2a', .2, 1.0 if int(t * 2) % 2 == 0 else .1))
    img = frozen(done(S, GR()), 1.0)
    if c > 0: img = recdot(img, t)
    return Ttext(img, ('SOMETHING NEW', 'A TINY RED LIGHT', 'LIKE A RECORDING LIGHT')[c], lt, fs=80, col=(255, 70, 70))

@shot('s05')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    ty = 14.0
    cams = [((6, 2.0, 8.0), (0, 8.0, 0), 50), ((4.0, 9 + 5 * lt / d, 7.0), (0, 12 + 5 * lt / d, 0), 44), ((0, 15.5, 5.0), (0, 26.0, -30), 58)]
    S = Sg(cams[c]); sstreet(S, t)
    S.rs.box(V(0, ty / 2, 0), V(1.8, ty / 2, 1.8), _m('#c98a4a', .5)); S.rs.ell(V(0, ty - 3, 1.85), V(1.2, 1.2, .1), _m('#fff8ee', .3)); S.rs.box(V(0, ty - 3, 1.95), V(.06, .5, .02), _m('#2a2a30', .4))
    S.rs.box(V(0, ty + .1, 0), V(2.2, .2, 2.2), _m('#7a4a2a', .5))
    ch(S, 'otto', (0, ty + .2, .3), 0, dict(FZ(), armR=(-2.2, .3, .3)) if c == 2 else C.walk(t * 1.6), 'worry')
    img = frozen(done(S, GR()), 1.0)
    if c == 2: img = screen_edge(img, lt / d)
    return Ttext(img, ('THE CLOCK TOWER', 'HIGHER AND HIGHER', 'THE EDGE OF A SCREEN')[c], lt, fs=80, col=(255, 235, 60))

@shot('s06')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 1.8, 3.0), (0, 1.8, 0), 34), cface(0, 0, d=3.0, fov=34, up=-.1), ((0, 2.6, 8.0), (0, 2.0, 0), 48)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), .2, dict(FZ(), armR=(-1.8, .2, .4)), 'shock'); crowd(S, 0, CRW[:3], 0, None, 'neutral')
    img = frozen(done(S, GR()), 1.0)
    img = menu(img, [0, 1, 2, 3][min(3, int(t / T_ * 4.5))] if c > 0 else -1, min(1, t / .4))
    return Ttext(img, ('I TOUCH IT', 'A GIANT MENU', 'PLAY PAUSE REWIND SKIP')[c], lt, fs=70, col=(255, 235, 60))

@shot('s07')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4); tr = T_ - t
    cams = [((0, 2.6, 8.0), (0, 1.8, 0), 46), ((-1.2, 1.8, 4.4), (1.6, 1.8, 0), 40), ((0.0, 2.4, 7.0), (2.0, 4.0, -3), 46), ((1.0, 2.6, 8.0), (0, 1.8, 0), 46)]
    S = Sg(cams[c]); sstreet(S, t)
    for i, (x, z) in enumerate(CRW[:5]): ch(S, ['c1', 'c2', 'c3', 'c5', 'c9'][i], (x + .12 * (t - T_ / 2) * 2, 0, z), -PI * .5, C.walk(-t * 2 + i), 'shock')
    ch(S, 'bob', (1.6, 0, 0), -.2, dict(C.shock_pose(max(0, tr))), 'shock')
    pie(S, 3.5 - 2.5 * ease(t / T_), 1.5 + 3.0 * math.sin(PI * t / T_), -2.0); S.rs.box(V(4.4, 1.2, -2.0), V(1.2, 1.2, 1.2), _m('#4a4a55', .5))
    img = done(S, GR())
    ch_ = img.copy(); img = np.dstack([np.roll(ch_[..., 0], 6, 1), ch_[..., 1], np.roll(ch_[..., 2], -6, 1)])
    img = arrows(img, -1, 1 - t / T_)
    return Ttext(img, ('REWIND', 'EVERYONE WALKS BACKWARD', 'BOB UN-SNEEZES', 'THE PIE FLIES BACK')[c], lt, fs=76, col=(255, 235, 60))

@shot('s08')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 3.0, 11.0), (0, 4.0, -2), 54), ((0, 2.4, 8.0), (0, 2.0, 0), 46), ((-3, 4.0, 9.0), (0, 2.0, -2), 54)]
    S = Sg(cams[c]); sstreet(S, t * 40)
    S.rs.ell(V(-30 * math.cos(t * 2.2), 30 * abs(math.sin(t * 2.2)) + 6, -50), V(5, 5, 5), _m('#ffe14a', .1, 1.0))
    crowd(S, t * 6, CRW[:5], 0, WAVE, 'happy'); ch(S, 'otto', (0, 0, 0), .1, SPEECH(t), 'shock')
    img = done(S, SNW() if c % 2 == 0 else GR())
    if c % 2 == 0: img = snowfx(img, t * 3, 160, 4, 5)
    else:
        for i in range(24): cv2.circle(img, (int((i * 97 + 31) % 720), int(900 + (i * 53) % 340)), 12, [(255, 90, 150), (255, 220, 60), (255, 255, 255)][i % 3], -1, cv2.LINE_AA)
    img = arrows(img, 1, t / T_)
    return Ttext(img, ('SKIP', 'SNOW. FLOWERS. SNOW.', 'YEARS IN SECONDS')[c], lt, fs=84, col=(255, 235, 60))

@shot('s09')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [((0, 2.2, 6.0), (0, 1.8, 0), 40), ((0, 4, 12.0), (0, 14, -6), 58)]
    S = Sg(cams[c], .9); sstreet(S, t)
    crowd(S, 0, CRW[:4], 0, None, 'neutral'); ch(S, 'otto', (0, 0, 0), .1, dict(FZ(), head=(-.4, 0, 0)), 'shock')
    if c == 1: eye(S, (0, 15, -6.0), 3.0, blink=0, look=(0, -.8))
    img = frozen(done(S, GR()), 1.0)
    if c == 0: return Ttext(img, 'I HIT PAUSE', lt, fs=100, col=(255, 235, 60))
    img = comment_bubble(img, '"Dad! Why did the show stop?"', min(1, lt / .3), 40, 380)
    return BT(img, 'A GIANT VOICE', lt + .2, y=.1, fs=84, col=(255, 70, 70), rot=-3, shake=1)

@shot('s10')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); k = ease(t / (T_ * .5))
    cams = [((0, 3.0, 12.0), (0, 14, -2), 58), ((2, 4.0, 9.0), (0, 13, 0), 46), ((0, 2.6, 8.0), (0, 13, 0), 52)]
    S = Sg(shk(cams[c], .06, t), .9); sstreet(S, t)
    ry = 22 - 8 * k; remote(S, ry); thumb(S, ry, 3.0 + .5 * math.sin(t * 3))
    crowd(S, 0, CRW[:3], 0, None, 'neutral'); ch(S, 'otto', (0, 0, 2.0), 0, C.shock_pose(t), 'shock')
    img = frozen(done(S, GR()), .6)
    return Ttext(img, ('A GIANT REMOTE', 'A RED BUTTON', 'DELETE')[c], lt, fs=(110 if c == 2 else 84), col=(255, 70, 70), shake=1)

@shot('s11')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); k = ease(t / T_)
    cams = [((0, 2.0, 5.0), (0, 2.0, 0), 38), ((2, 4.0, 9.0), (0, 13, 0), 46), ((0, 1.8, 3.4), (0, 8, 0), 44)]
    S = Sg(shk(cams[c], .15, t), .9); sstreet(S, t)
    remote(S, 14); thumb(S, 14, 5.0 * (1 - k))
    ch(S, 'otto', (0, 0, 1.0), 0, dict(SPEECH(t), armL=(-1.9, .5, .2), armR=(-1.9, .5, .2)), 'shout', **talk(t))
    img = frozen(done(S, GR()), .6)
    return Ttext(img, ('WAIT!', 'WE ARE ALIVE!', 'NOBODY HEARS ME')[c], lt, fs=110 if c < 2 else 84, col=(255, 70, 70), shake=1)

@shot('s12')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.2, 7.0), (0, 3.0, 0), 46), ((0, 2.0, 4.0), (0, 2.2, 0), 40), ((0, 3.0, 9.0), (0, 2.0, 0), 50)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, max(0, 3.0 * math.sin(PI * min(1, t / 1.2))), 0), 0, C.cheer(t) if t > 1.2 else dict(FZ(), armR=(-2.4, .2, .3)), 'shout')
    crowd(S, t if t > 1.4 else 0, CRW, 0, WAVE if t > 1.4 else None, 'shock')
    img = done(S, GR())
    img = frozen(img, max(0, 1 - t / 1.4)) if t < 1.4 else img
    if t < 1.6: img = menu(img, 0, 1.0)
    fl = max(0, 1 - abs(t - 1.3) * 4); img = cv2.addWeighted(img, 1 - fl * .8, np.full_like(img, 255), fl * .8, 0)
    return Ttext(img, ('SMASH PLAY!', 'THE TOWN WAKES UP', 'EVERYONE IS CONFUSED')[c], lt, fs=88, col=(255, 235, 60))

@shot('s13')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [cface(-1.6, 0, d=2.8, fov=34, up=-1.5), ((0, 3.0, 12.0), (0, 14, -6), 58)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'pepper', (-1.6, 0, 0), .2, SPEECH(t), 'worry', **talk(t))
    if c == 1: eye(S, (0, 15, -6.0), 3.0, blink=0, look=(0, -.8))
    img = done(S, GR())
    if c == 1: img = spinner(img, t, 360, 640, 110); img = ptext(img, 'BUFFERING...', 360, 800, 66, (255, 255, 255), 5)
    return Ttext(img, ('WHY IS THE SKY', 'BUFFERING?')[c], lt, fs=92, col=(255, 235, 60))

@shot('s14')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 3.0, 12.0), (0, 12, -6), 58), ((4, 5.0, 12.0), (0, 10, 0), 52), ((0, 4.0, 12.0), (0, 10, -2), 56)]
    S = Sg(cams[c], .9); sstreet(S, t); hand_giant(S, t, .3)
    S.rs.ell(V(0, 18, -6), V(2.4, 1.6, 1.0), _m('#fff8f0', .3))
    ox = 14 * ease(max(0, (t - T_ * .45) / (T_ * .55)))
    img = done(S, GR())
    H, W = img.shape[:2]; cx, cy = W // 2, int(H * .35)
    for i, r_ in enumerate((60, 100, 140)): cv2.ellipse(img, (cx, cy), (r_, r_), 0, 225, 315, (255, 255, 255), 14, cv2.LINE_AA)
    cv2.circle(img, (cx, cy + 20), 14, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.line(img, (cx - 150, cy - 150), (cx + 150, cy + 60), (255, 70, 70), 12, cv2.LINE_AA)
    return Ttext(img, ('"UGH. BAD WIFI."', 'THE HAND LEAVES', 'BAD WIFI')[c], lt, fs=88, col=(255, 70, 70), shake=(c == 0))

@shot('s15')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [((0, 3.0, 10.0), (0, 2.0, 0), 50), ((0, 2.2, 4.4), (0, 2.0, 0), 38)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), .1, C.cheer(t), 'happy'); crowd(S, t, CRW[:5], 0, C.cheer, 'happy')
    img = done(S, GR())
    return Ttext(img, ('WE ARE SAVED', 'BY BAD INTERNET')[c], lt, fs=100, col=(255, 235, 60))

@shot('s16')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [cface(0, 0, d=lerp(4.0, 2.6, min(1, t / 3)), fov=34, up=-.2), ((0, 2.0, 5.0), (0, 1.8, 0), 34), ((0, 3.0, 12.0), (0, 14, -6), 56)]
    S = Sg(cams[c]); sstreet(S, t)
    if c == 2: eye(S, (0, 15, -6.0), 3.0, blink=0, look=(0, -.8))
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t), 'worry', **talk(t))
    img = done(S, GR())
    if c == 2:
        H, W = img.shape[:2]; cv2.rectangle(img, (W // 2 - 45, 300), (W // 2 - 15, 380), (255, 255, 255), -1); cv2.rectangle(img, (W // 2 + 15, 300), (W // 2 + 45, 380), (255, 255, 255), -1)
    return Ttext(img, ('ARE YOU WATCHING US?', 'OR DID YOU PRESS PAUSE?', 'WHO HOLDS THE REMOTE?')[c], lt, fs=64, col=(255, 235, 60))

@shot('s17')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sg([((-2, 2.4, 8.0 - lt), (0, 1.8, 0), 44), cface(0, 0, d=lerp(3.4, 2.4, min(1, t / 6)), fov=36, up=-.15)][c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t) if t < T_ - 1.8 else FZ(), 'smile', **talk(t)); crowd(S, t if t < T_ - 1.8 else 0, CRW[:4], 0, WAVE, 'happy')
    img = done(S, GR())
    if c == 0: img = Ttext(img, 'DID THIS VIDEO FREEZE?', lt, fs=70, col=(255, 235, 60))
    else:
        img = BT(img, 'WHO PRESSED PAUSE?', lt + .1, y=.1, fs=80, col=(255, 70, 70), rot=-2)
        img = comment_bubble(img, 'Tell me in the comments', min(1, lt / .4), 60, 330)
    if t > T_ - 1.8: img = spinner(img, t, 640, 100, 38)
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
