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

