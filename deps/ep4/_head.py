import json, math, random
from ep4lib import *
from ep4lib import _m
from rend import out

TIM = json.load(open('/home/claude/ep4/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']
SH = {}
def shot(n):
    def d(f): SH[n] = f; return f
    return d
def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def eout(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
PI = math.pi
FZ = -13.0
ORDER = sorted(SHT.items(), key=lambda x: x[1])

def wt(shot_name, word, nth=0):
    st = SHT[shot_name]; i = [n for n, _ in ORDER].index(shot_name)
    en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    c = 0
    for w in WORDS:
        if w['t0'] is not None and st - 1e-6 <= w['t0'] < en and w['w'].lower().strip("'") == word.lower():
            if c == nth: return w['t0'] - st
            c += 1
    raise KeyError((shot_name, word))

def cface(x=0, z=0, d=3.4, fov=34, dy=.08, side=0., up=-.6):
    """close-up; up<0 keeps the face in the upper half (captions sit low)"""
    return ((x + side, FACE + dy + .35, z + d * 1.8), (x, FACE + dy + .45 + up * .5, z), fov)
def tw(S, t, fountain_on=False, env_night=False):
    town(S); world.clouds(S, t)
    if fountain_on: fountain(S, (0, 0, FZ), t)
def done(S, g=None): return out(S, g)
def BT(img, txt, k, y=.18, fs=110, col=(255, 235, 60), rot=-4, shake=0):
    return bigtext(img, txt, k, y=y, fs=fs, col=col, rot=rot, shake=shake) if k > 0 else img
SITC = dict(legL=1.45, legR=1.45, kneeL=1.45, kneeR=1.45, armL=(1.25, .25, .5), armR=(1.25, .25, .5), bob=-.36)
def cheer_sit(t): return dict(SITC, armL=(-.2, 2.6, .3 + .2 * math.sin(t * 9)), armR=(-.2, 2.6, .3 + .2 * math.sin(t * 9 + 1)))
def up_sit(): return dict(SITC, head=(0, -.45, 0))

# absolute time helpers for the HUD (wanted level during the joyride)
def T(n, w=None, nth=0): return SHT[n] + (wt(n, w, nth) if w else 0)
RIDE_POPS = lambda: [T('s25', 'drove'), T('s26', 'market'), T('s27', 'fountain'), T('s28', 'garden'), T('s29')]

