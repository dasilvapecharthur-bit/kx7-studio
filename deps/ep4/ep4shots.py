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
    if fountain_on == 'dry': fountain_dry(S, (0, 0, FZ), t)
    elif fountain_on: fountain(S, (0, 0, FZ), t)
def done(S, g=None): return out(S, g)
def BT(img, txt, k, y=.18, fs=110, col=(255, 235, 60), rot=-4, shake=0):
    return bigtext(img, txt, k, y=y, fs=fs, col=col, rot=rot, shake=shake) if k > 0 else img
SITC = dict(legL=1.45, legR=1.45, kneeL=1.45, kneeR=1.45, armL=(1.25, .25, .5), armR=(1.25, .25, .5), bob=-.36)
def cheer_sit(t): return dict(SITC, armL=(-.2, 2.6, .3 + .2 * math.sin(t * 9)), armR=(-.2, 2.6, .3 + .2 * math.sin(t * 9 + 1)))
def up_sit(): return dict(SITC, head=(0, -.45, 0))

# absolute time helpers for the HUD (wanted level during the joyride)
def T(n, w=None, nth=0): return SHT[n] + (wt(n, w, nth) if w else 0)


# ================================================================ v2 — Zero Star Otto & the golden umbrella
def judge_on_fountain(S, t, expr='proud', pose=None, umb=False):
    ch(S, 'judge', (0, 3.55, FZ), 0, pose or dict(C.idle(t), armR=(-.1, 2.6, .4), armL=(.1, .2, .3)), expr)
    if umb: umbrella(S, (0, 3.55 + 3.6, FZ), .55)

def climb_pops(): return [T('s39', 'one'), T('s41', 'two'), T('s41', 'three'), T('s42', 'four')]

# ---------------- the rule (reused hook, extras already wearing stars so the rule reads on mute)
@shot('s01')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.0, 8.6), (0, 2.45, 0), 42), ((0, 3.0, 7.8), (0, 2.5, 0), 42)), 'day'); tw(S, t, False); market(S)
    kb = wt('s01', 'bad'); ks = wt('s01', 'star')
    for j, (x, z, nm, n) in enumerate(((-4.2, -5, 'c5', 2), (3.8, -6, 'c9', 1), (-.8, -8, 'c13', 3))):
        ch(S, nm, (x, 0, z), .3 * (1 - 2 * (j % 2)), C.idle(t, j), 'worry')
        head_stars(S, (x, 0, z), n, t, h=3.5, s=.65)
    ch(S, 'otto', (-1.05, 0, .3), .45, C.idle(t) if t < ks else point(t), 'happy' if t < ks else 'shock')
    ch(S, 'c1', (1.15, 0, 0), -.35, dict(C.idle(t), armR=(1.3 - 1.0 * eout((t - kb + .4) / .4), .2, .3)) if t < kb + .3 else C.idle(t), 'smug')
    if t > kb - .2:
        k = min(1, (t - kb + .2) / .45)
        S.rs.cap(V(1.6 + .8 * k, 1.9 - 1.8 * k + 1.2 * k * (1 - k), .4 + .3 * k), V(1.6 + .8 * k, 2.15 - 1.8 * k + 1.2 * k * (1 - k), .4 + .3 * k), .1, _m('#e8453a', .7))
    head_stars(S, (1.15, 0, 0), 1, t, h=3.45, s=.7, pops=[ks])
    img = done(S)
    img = BT(img, 'IN MY TOWN...', t + .1, y=.19, fs=110, col=(255, 255, 255))
    if t > ks: img = BT(img, 'BE BAD = GET A STAR', t - ks, y=.28, fs=80)
    return hud(img, 1, [ks], t)

@shot('s02')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.2, 9.0), (0, 2.0, 0), 44), ((0, 3.1, 8.0), (0, 2.0, 0), 44)), 'day'); tw(S, t, False); market(S)
    ch(S, 'c1', (0, 0, -1), 0, C.idle(t), 'worry')
    head_stars(S, (0, 0, -1), 1, t, h=3.5, s=.7)
    kp = wt('s02', 'police')
    for j, (x, z) in enumerate(((-1.35, .7), (1.35, .5))):
        yaw = lerp(math.atan2(x, 9 - z) * 0 + (.6 if x < 0 else -.6), math.atan2(-x, -1 - z), eout((t - kp) / .3))
        ch(S, 'cop' if j == 0 else 'cop2', (x, 0, z), yaw, stare(t) if t > kp else C.idle(t), 'squint')
    return hud(done(S), 1, [], t)

@shot('s03')
def _(u, t, T_):
    S = sc(K(u, ((2, 1.6, 9), (0, 5.5, -6), 56), ((1, 1.7, 8), (0, 6.5, -6), 56)), 'day', shake=.05, lt=t); tw(S, t, False); market(S)
    ch(S, 'c1', (0, 0, 0), .1, panic(t), 'shock')
    n = min(5, 1 + int(t / .25))
    head_stars(S, (0, 0, 0), n, t)
    helicopter(S, (lerp(-22, -3, eout(t / 1.6)), 11.5, -6), t, 1.2)
    img = done(S)
    return hud(img, n, [None, .25, .5, .75, 1.0], t, flash=n == 5)

# ================================================================ Mr. Bob / Mrs. Pepper
@shot('s04')
def _(u, t, T_):
    S = sc(K(u, ((2.2, 2.8, 6.0), (.3, 2.0, -2), 44), ((1.8, 2.7, 5.2), (.5, 2.0, -2), 42)), 'day'); tw(S, t, False); market(S)
    ch(S, 'shop', (0, 0, -4.4), 0, C.idle(t), 'neutral')
    x = lerp(-.4, 1.6, t / T_)
    ch(S, 'bob', (x, 0, -1.4), PI / 2 - .7, C.walk(t * .7, amp=.3), 'smug')
    b = .12 + .14 * abs(math.sin(t * 2.2))
    S.rs.ell(V(x + .35, FACE - .15, -.85), V(b, b, b), _m('#ff8ac8', .6))
    img = done(S)
    return BT(img, 'LAST WEEK', t + .05, y=.18, fs=100, col=(255, 255, 255))

@shot('s05')
def _(u, t, T_):
    S = sc(((1.8, 2.8, 5.2), (1.4, 2.4, -1.4), 42), 'day'); tw(S, t, False); market(S)
    ch(S, 'shop', (0, 0, -4.4), 0, point(t), 'angry')
    ch(S, 'bob', (1.9, 0, -1.4), .5, C.idle(t), 'shock')
    head_stars(S, (1.9, 0, -1.4), 2, t, h=3.55, s=.7, pops=[0.0, .18])
    return hud(done(S), 2, [0.0, .18], t)

@shot('s06')
def _(u, t, T_):
    x = -6 + (SHT['s06'] + t) * 0 + t * 7
    S = sc(((x + 4.5, 2.4, 5.5), (x, 1.8, 0), 48), 'day', shake=.04, lt=t); tw(S, t, False)
    ch(S, 'bob', (x, 0, 0), PI / 2 - .4, C.run(t * 1.3), 'shock')
    head_stars(S, (x, 0, 0), 2, t, h=3.5, s=.7)
    police_car(S, x - 6, .5, PI / 2, t)
    return hud(done(S), 2, [], t)

@shot('s07')
def _(u, t, T_):
    S = sc(K(u, ((4.0, 3.4, 9.5), (.6, 1.8, 0), 46), ((3.2, 3.2, 8.4), (.6, 1.8, 0), 44)), 'day'); tw(S, t, False)
    kf = wt('s07', 'flower')
    world._car(S, -.4, -.6, '#ff8ac8', .25)
    flower(S, (-.2, 0, 1.6), 1.0, squash=eout((t - kf + .3) / .3))
    ch(S, 'pepper', (1.5, 0, .8), -.3, C.idle(t), 'smug', cane=True)
    pops = [wt('s07', 'three') + j * .15 for j in range(3)]
    head_stars(S, (1.5, 0, .8), 3, t, h=3.25, s=.6, pops=pops)
    return hud(done(S), 3, pops, t)

@shot('s08')
def _(u, t, T_):
    S = sc(cface(x=0, d=3.0, fov=38, dy=-.3), 'day'); tw(S, t, False)
    world._car(S, -2.6, -2.5, '#ff8ac8', .25)
    ch(S, 'pepper', (0, 0, 0), 0, dict(C.idle(t), armL=(.6, .3, 1.0)), 'smug', ex={'smile': 1.4, 'cheek': 1})
    head_stars(S, (0, 0, 0), 3, t, h=3.05, s=.55)
    img = done(S)
    return hud(BT(img, 'WORTH IT', t - wt('s08', 'worth'), y=.2, fs=110, col=(255, 140, 200)), 3, [], t)



# ---------------- the judge
@shot('s09')
def _(u, t, T_):
    S = sc(cface(d=lerp(3.6, 3.0, eout(u)), fov=36, dy=.15), 'day'); tw(S, t)
    ch(S, 'judge', (0, 0, 0), 0, C.idle(t), 'focus', ex={'brow': -1.0})
    return done(S)

@shot('s10')
def _(u, t, T_):
    S = sc(cface(d=3.0, fov=36, dy=.15), 'day'); tw(S, t)
    ch(S, 'judge', (0, 0, 0), 0, dict(C.idle(t), armR=(-.1, 2.5, .3)), 'smug')
    world.sparkle(S, (.9, FACE + 1.0, .3), t, 6, 1.0)
    img = done(S)
    return hud(BT(img, 'ZERO STARS', t - wt('s10', 'zero'), y=.21, fs=110, col=(255, 255, 255)), 0, [], t)

@shot('s12')
def _(u, t, T_):
    S = sc(K(u, ((9, 5, FZ + 17), (0, 4.5, FZ), 50), ((5, 4.6, FZ + 12), (0, 5.0, FZ), 46)), 'day'); tw(S, t, 'dry')
    judge_on_fountain(S, t)
    pts = [(math.cos(a) * r, FZ + math.sin(a) * r) for r in (6.0, 8.5) for a in [j * .55 + r for j in range(11)]]
    crowd(S, pts, t, 'idle', 'neutral', lambda i, x, z: math.atan2(-x, FZ - z), 12, ref=(9, 5, FZ + 17))
    img = done(S)
    return BT(img, 'EVERY SUNDAY', t - wt('s12', 'sunday'), y=.18, fs=100, col=(255, 255, 255))

@shot('s13')
def _(u, t, T_):
    S = sc(K(u, ((0, 4.6, FZ + 6.5), (0, 3.55 + FACE + .1, FZ), 40), ((0, 4.8, FZ + 5.8), (0, 3.55 + FACE + .2, FZ), 38)), 'day'); tw(S, t, 'dry')
    judge_on_fountain(S, t, 'proud', dict(C.idle(t), armR=(-.2, 2.7, .3 + .15 * math.sin(t * 5)), armL=(.1, .2, .3)))
    return done(S)

# ---------------- Otto
@shot('s14')
def _(u, t, T_):
    S = sc(K(u, ((0, 2.9, 7.6), (0, 2.1, 0), 40), ((0, 2.8, 5.8), (0, 2.2, 0), 40)), 'day'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, wave(t), 'happy')
    img = done(S)
    return BT(img, 'OTTO, 11', t + .1, y=.19, fs=120, col=(120, 230, 120))

@shot('s15')
def _(u, t, T_):
    S = sc(cface(d=2.9 - .2 * u, fov=36), 'day'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(0, -.3, 0)), 'oops')
    img = done(S)
    return hud(BT(img, '0 STARS', t, y=.2, fs=120, col=(255, 90, 90)), 0, [], t, flash=True)

@shot('s16')
def _(u, t, T_):
    kb = wt('s16', 'scared')
    S = sc(K(u, ((2.4, 2.4, 6.5), (0, 1.6, 0), 44), ((2.0, 2.3, 5.8), (0, 1.6, 0), 44)), 'day', shake=.05 if t > kb else 0, lt=t); tw(S, t)
    if t < kb:
        ch(S, 'otto', (-.6, 0, 0), .5, C.idle(t), 'neutral')
    else:
        jj = .6 * math.sin(min(1, (t - kb) / .35) * PI)
        ch(S, 'otto', (-.6, jj, 0), .5, panic(t), 'shock')
    dog(S, (2.0, 0, -.8), -1.0, t, 'idle', .75, ex='happy')
    img = done(S)
    return BT(img, 'SCARED OF EVERYTHING', t - kb, y=.19, fs=72, col=(255, 200, 90), shake=3)

@shot('s17')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.6, 9.5), (0, 1.8, 0), 46), ((0, 3.4, 8.4), (0, 1.9, 0), 44)), 'day'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, C.idle(t), 'cry')
    for j, (x, z, nm) in enumerate(((-2.4, -1.2, 'kid'), (2.4, -1.0, 'c11'), (-1.5, -2.8, 'c14'), (1.6, -2.9, 'kid'), (3.6, -2.2, 'sis'))):
        ch(S, nm, (x, 0, z), math.atan2(-x, -z), dict(point(t), bob=.04 * abs(math.sin(t * 9 + j))), 'laugh')
    img = done(S)
    return BT(img, 'ZERO STAR OTTO', t - wt('s17', 'zero'), y=.2, fs=92, col=(255, 90, 90), shake=3)

# ---------------- Timmy
TIM_POPS = lambda: [T('s19', 'four') + j * .12 for j in range(4)]
@shot('s18')
def _(u, t, T_):
    S = sc(K(u, ((0, 2.2, 7.5), (0, 1.3, 0), 44), ((0, 2.0, 5.5), (0, 1.3, 0), 44)), 'day'); tw(S, t)
    ch(S, 'timmy', (0, 0, 0), 0, C.idle(t), 'smile')
    return done(S)

@shot('s19')
def _(u, t, T_):
    S = sc(cface(x=0, d=2.7 + .3 * (1 - u), fov=42, dy=-.75, up=-.2), 'day'); tw(S, t)
    ch(S, 'timmy', (0, 0, 0), 0, C.idle(t), 'smile', ex={'smile': 1.2})
    pops = [p - SHT['s19'] for p in TIM_POPS()]
    head_stars(S, (0, 0, 0), 4, t, h=2.75, s=.48, pops=pops)
    img = done(S)
    return hud(BT(img, 'AGE: 6', t + .05, y=.21, fs=120, col=(255, 255, 255)), 4, pops, t)

@shot('s20')
def _(u, t, T_):
    S = sc(cface(x=0, d=2.2 - .2 * u, fov=42, dy=-.75, up=-.2, side=.4), 'day'); tw(S, t)
    ch(S, 'timmy', (0, 0, 0), .2, C.idle(t), 'smug')
    head_stars(S, (0, 0, 0), 4, t, h=2.75, s=.48)
    img = done(S)
    return bubble(img, t + .05, t + .05, 'question', cx=.5, cy=.22, size=.5, src=(.5, .42), wig=1)

# ---------------- night: the judge steals
def night(S, t): town(S, windows_lit=3); stars(S); moon(S)
def otto_window(t, T_, expr='neutral', d0=3.2, d1=2.8):
    S = sc(cface(d=lerp(d0, d1, ease(t / T_)), fov=36, up=-.4), 'night'); night(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), armL=(.9, .2, 1.3), armR=(.9, .2, 1.3)), expr)
    window_frame(S, (0, FACE - .1, .9), 1.25, 1.35)
    return vignette_dark(done(S), .35)

@shot('s21')
def _(u, t, T_): return BT(otto_window(t, T_, 'sleep' if t < .4 else 'oops'), 'ONE NIGHT...', t + .05, y=.19, fs=100, col=(190, 200, 255))

BAK = (6.0, -6.0)
def bakery(S):
    house(S, BAK[0], BAK[1] - 4, 6.0, 7.0, '#f2c28a', (0, 1), 7)
    img = getimg('bakery', lambda: textimg(['BAKERY'], (512, 140), '#fff2cf', '#8a3a10', '#8a5a2b', 96))
    S.box(V(BAK[0], 5.6, BAK[1] + 1.4), V(2.2, .55, .1), None, '#fff2cf', tex=world.img_tex, tp={'img': img})
    S.rs.box(V(BAK[0] + 1.6, 2.4, BAK[1] + 1.35), V(.9, .7, .05), _m('#ffd98a', .5, .7))   # lit window

@shot('s22')
def _(u, t, T_):
    kj = wt('s22', 'judge')
    if t < kj: return otto_window(t, kj, 'neutral', 3.0, 2.8)
    S = sc(K((t - kj) / (T_ - kj), ((BAK[0] - 7, 3.0, BAK[1] + 9), (BAK[0], 2.2, BAK[1]), 46), ((BAK[0] - 6, 3.0, BAK[1] + 8), (BAK[0] + .5, 2.2, BAK[1]), 44)), 'night'); night(S, t)
    bakery(S)
    ch(S, 'judge', (BAK[0] - 1.5 + (t - kj) * .8, 0, BAK[1] + 2.2), PI / 2, hunch(t), 'smug')
    return vignette_dark(done(S), .3)

@shot('s23')
def _(u, t, T_):
    S = sc(K(u, ((BAK[0] - 2.5, 2.4, BAK[1] + 6.5), (BAK[0] + 1.2, 2.2, BAK[1] + 1.4), 42), ((BAK[0] - 2.0, 2.4, BAK[1] + 5.8), (BAK[0] + 1.4, 2.4, BAK[1] + 1.4), 42)), 'night'); night(S, t)
    bakery(S)
    k = eout(t / T_)
    ch(S, 'judge', (BAK[0] + 1.6, 1.2 * k, BAK[1] + 2.0 - .5 * k), PI + .5, C.climb(t), 'smug')
    img = vignette_dark(done(S), .3)
    return BT(img, 'THROUGH THE WINDOW', t - wt('s23', 'window'), y=.19, fs=78, col=(255, 255, 255))

@shot('s24')
def _(u, t, T_):
    x = lerp(BAK[0] + 1.5, BAK[0] - 1.5, t / T_)
    S = sc(((x - .5, 2.6, BAK[1] + 7), (x, 2.0, BAK[1] + 2), 42), 'night'); night(S, t)
    bakery(S)
    ch(S, 'judge', (x, 0, BAK[1] + 2.2), -PI / 2 + .6, dict(C.walk(t * .8, amp=.3), armL=(1.2, .3, 1.0), armR=(1.2, .3, 1.0)), 'laugh')
    cookie_stack(S, V(x + .25, 1.25, BAK[1] + 2.8), 6, 1.0)
    img = vignette_dark(done(S), .3)
    return BT(img, '40 COOKIES', t - wt('s24', 'forty'), y=.19, fs=110, col=(255, 200, 120))

@shot('s25')
def _(u, t, T_):
    S = sc(K(u, ((0, 2.9, 5.6), (0, 2.6, 0), 40), ((0, 3.0, 5.6), (0, 3.6, 0), 40)), 'night'); night(S, t)
    ch(S, 'judge', (0, 0, 0), 0, dict(C.idle(t), armL=(1.2, .3, 1.0), armR=(1.2, .3, 1.0)), 'smug')
    cookie_stack(S, V(0, 1.2, .7), 6, 1.0)
    img = vignette_dark(done(S), .3)
    return hud(BT(img, '0 STARS?!', t - wt('s25', 'zero'), y=.2, fs=120, col=(255, 90, 90), shake=3), 0, [], t, flash=t > wt('s25', 'zero'))

@shot('s26')
def _(u, t, T_):
    x = lerp(-6, 4, t / T_)
    S = sc(((x + 2.5, 2.6, 7), (x + .4, 1.7, 0), 46), 'night'); night(S, t)
    bike(S, (x, 0, 0), PI / 2, t)
    ch(S, 'judge', (x - .1, .55, 0), PI / 2, dict(legL=1.2 + .4 * math.sin(t * 9), legR=1.2 - .4 * math.sin(t * 9), kneeL=1.2, kneeR=1.2, armL=(1.3, .3, .3), armR=(1.3, .3, .3), bob=-.3), 'laugh')
    img = vignette_dark(done(S), .3)
    img = BT(img, "MAYOR'S BIKE", t - wt('s26', 'stole'), y=.19, fs=100, col=(255, 255, 255))
    return hud(BT(img, 'ZERO STARS', t - wt('s26', 'zero'), y=.28, fs=90, col=(255, 90, 90)), 0, [], t)

@shot('s27')
def _(u, t, T_):
    S = sc(K(u, ((1.5, 2.6, 6.5), (0, 1.8, -1), 48), ((1.2, 2.5, 5.8), (.3, 1.8, -1), 48)), 'night'); night(S, t)
    house(S, 0, -8, 6.0, 6.0, '#f39bb9', (0, 1), 5)
    kc = wt('s27', 'cake')
    x = lerp(-1.2, 1.4, eout((t - kc) / 1.5)) if t > kc else -1.2
    ch(S, 'judge', (x, 0, -1), PI / 2 - .6 if t > kc else PI, dict(C.walk(t) if t > kc else C.idle(t), armL=(1.2, .3, 1.0), armR=(1.2, .3, 1.0)), 'smug')
    cake(S, V(x + .2, 1.25, -.4) if t > kc else V(-1.2, 1.0, -2.6), .7)
    if t <= kc: S.rs.box(V(-1.2, .5, -2.6), V(.7, .5, .7), _m('#c8844a', .3))
    img = vignette_dark(done(S), .3)
    return hud(BT(img, 'ZERO STARS', t - wt('s27', 'zero'), y=.21, fs=100, col=(255, 90, 90)), 0, [], t)

@shot('s28')
def _(u, t, T_): return BT(otto_window(t, T_, 'shock', 3.0, 2.2), '!!!', t + .05, y=.19, fs=150, col=(255, 90, 90), shake=4)

@shot('s29')
def _(u, t, T_):
    ku = wt('s29', 'golden')
    S = sc(cface(d=3.2 - .4 * u, fov=38, dy=.2, up=.3), 'night'); night(S, t)
    ch(S, 'judge', (0, 0, 0), 0, C.idle(t), 'smug')
    k = eout((t - ku + .3) / .5)
    if k > 0: umbrella(S, (0, FACE + 1.05 + .35 * k, .1), .55, k)
    else: S.rs.cap(V(0, FACE + .75, 0), V(0, FACE + 1.35, 0), .55, _m('#1d1d26', .4))   # top hat hides it
    if t < ku: S.rs.ell(V(0, FACE + .78, 0), V(.85, .06, .85), _m('#1d1d26', .4))
    img = vignette_dark(done(S), .25)
    return BT(img, 'GOLDEN UMBRELLA', t - ku, y=.19, fs=86, col=(255, 210, 60), shake=2)

@shot('s30')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.4, 6.2), (0, 3.4, 0), 42), ((.6, 3.3, 5.4), (0, 3.6, 0), 42)), 'night'); night(S, t)
    ch(S, 'judge', (0, 0, 0), 0, C.idle(t), 'smug')
    umbrella(S, (0, FACE + 1.4, .1), .55)
    sliding_stars(S, (0, FACE + 1.75, .1), t, 4, .45, 2.2)
    img = vignette_dark(done(S), .25)
    return hud(img, 0, [], t)

@shot('s31')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.6, 9.5), (0, 1.8, 0), 46), ((0, 3.4, 8.4), (0, 1.9, 0), 44)), 'day'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, point(t), 'worry')
    for j, (x, z, nm) in enumerate(((-2.4, -1.2, 'c1'), (2.4, -1.0, 'c4'), (-1.5, -2.8, 'c8'), (1.6, -2.9, 'c2'))):
        ch(S, nm, (x, 0, z), math.atan2(-x, -z), dict(C.idle(t), bob=.04 * abs(math.sin(t * 9 + j))), 'laugh')
    img = done(S)
    return BT(img, 'NOBODY BELIEVES HIM', t - wt('s31', 'nobody'), y=.19, fs=74, col=(255, 255, 255))

@shot('s32')
def _(u, t, T_):
    S = sc(cface(d=3.0 - .5 * eout(u), fov=36), 'sunset'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), armR=(1.2, .3, 1.5), armL=(.1, .2, .3)), 'focus', ex={'brow': -1.1})
    img = done(S)
    return BT(img, 'THE PLAN', t - wt('s32', 'plan') + .05, y=.2, fs=130, col=(255, 210, 60))

# ---------------- Sunday: the climb
def fountain_crowd(S, t, kind='idle', expr='neutral', ref=None):
    pts = [(math.cos(a) * r, FZ + math.sin(a) * r) for r in (6.0, 8.5) for a in [j * .55 + r for j in range(11)]]
    crowd(S, pts, t, kind, expr, lambda i, x, z: math.atan2(-x, FZ - z), 33, ref=ref)

@shot('s33')
def _(u, t, T_):
    S = sc(K(u, ((-14, 14, FZ + 22), (0, 2, FZ), 52), ((-9, 10, FZ + 18), (0, 3, FZ), 50)), 'day'); tw(S, t, 'dry')
    judge_on_fountain(S, t)
    fountain_crowd(S, t, ref=(-14, 14, FZ + 22))
    img = done(S)
    return BT(img, 'SUNDAY', t + .05, y=.18, fs=120, col=(255, 255, 255))

@shot('s34')
def _(u, t, T_):
    k = eout(t / 1.2)
    S = sc(K(u, ((3, 3.2, FZ + 9), (0, 4.0, FZ), 44), ((2.4, 3.6, FZ + 8), (0, 4.6, FZ), 44)), 'day'); tw(S, t, 'dry')
    ch(S, 'judge', (0, 3.55 * k, FZ + 1.7 * (1 - k)), 0, C.climb(t) if k < .95 else dict(C.idle(t), armR=(-.1, 2.6, .4)), 'proud')
    return done(S)

@shot('s35')
def _(u, t, T_):
    S = sc(K(u, ((0, 2.2, FZ + 6.5), (0, 3.55 + FACE, FZ), 44), ((0, 2.4, FZ + 5.8), (0, 3.55 + FACE + .2, FZ), 42)), 'day'); tw(S, t, 'dry')
    judge_on_fountain(S, t, 'proud', dict(C.idle(t), armR=(-.2, 2.7, .3 + .15 * math.sin(t * 5)), armL=(.1, .2, .3)))
    return done(S)

@shot('s36')
def _(u, t, T_):
    S = sc(K(u, ((-1.5, 2.2, FZ + 9.5), (.4, 4.0, FZ), 50), ((-1.2, 2.0, FZ + 8.8), (.4, 4.6, FZ), 50)), 'day'); tw(S, t, 'dry')
    judge_on_fountain(S, t)
    ch(S, 'otto', (1.6, 0, FZ + 4.2), PI - .5, dict(C.idle(t), head=(0, -.5, 0)), 'worry')
    return done(S)

@shot('s37')
def _(u, t, T_):
    S = sc(K(u, ((2.0, 2.7, FZ + 12.5), (-.5, 2.0, FZ + 4.4), 44), ((1.7, 2.7, FZ + 11.6), (-.5, 2.0, FZ + 4.4), 44)), 'day'); tw(S, t, 'dry')
    img = getimg('noclimb', lambda: textimg(['NO', 'CLIMBING'], (420, 300), '#ffffff', '#c8232c', '#c8232c', 90))
    S.rs.cap(V(-1.6, 0, FZ + 4.6), V(-1.6, 2.4, FZ + 4.6), .06, _m('#8a8a90', .5))
    S.box(V(-1.6, 2.6, FZ + 4.65), V(.85, .6, .05), None, '#ffffff', tex=world.img_tex, tp={'img': img})
    ch(S, 'otto', (.6, 0, FZ + 5.0), -.7, dict(C.idle(t), head=(0, 0, 0)), 'oops')
    img2 = done(S)
    return BT(img2, 'ILLEGAL', t - wt('s37', 'illegal'), y=.19, fs=130, col=(255, 90, 90), shake=3)

def otto_top(S, t_abs, t, x=1.2, z=FZ + .9, yaw=.35, expr=None):
    n = sum(1 for p in climb_pops() if t_abs >= p)
    ch(S, 'otto', (x, 3.55, z), yaw, dict(C.idle(t), head=(0, -.3, 0)) if n < 2 else panic(t), expr or ('happy' if n == 1 else 'shock'))
    head_stars(S, (x, 3.55, z), n, t, h=3.45, s=.6, pops=[p - t_abs + t for p in climb_pops()][:n])
    return n

def otto_climb(S, t_abs, t, h):
    n = sum(1 for p in climb_pops() if t_abs >= p)
    ch(S, 'otto', (1.85, h, FZ + .3), -PI / 2, dict(C.climb(t), head=(0, -.25, 0)), 'focus' if n == 0 else 'shock')
    head_stars(S, (1.85, h, FZ + .3), n, t, h=3.45, s=.6, pops=[p - t_abs + t for p in climb_pops()][:n])
    return n

@shot('s38')
def _(u, t, T_):
    S = sc(K(u, ((5.5, 2.4, FZ + 5.5), (1.6, 2.6, FZ + .2), 42), ((5.0, 2.8, FZ + 5.0), (1.6, 3.0, FZ + .2), 42)), 'day'); tw(S, t, 'dry')
    judge_on_fountain(S, t, 'neutral')
    otto_climb(S, SHT['s38'] + t, t, .5 * eout(u))
    return hud(done(S), 0, [], t)

@shot('s39')
def _(u, t, T_):
    ta = SHT['s39'] + t
    S = sc(K(u, ((2.8, 3.55 + 2.6, FZ + 7.0), (1.2, 3.55 + 2.8, FZ + .9), 42), ((2.6, 3.55 + 2.6, FZ + 6.3), (1.2, 3.55 + 3.0, FZ + .9), 42)), 'day'); tw(S, t, 'dry')
    n = otto_top(S, ta, t)
    world.sparkle(S, (1.2, 3.55 + 3.6, FZ + 1.0), t, 8, 1.2)
    img = done(S)
    img = BT(img, 'MY FIRST STAR', t - wt('s39', 'first'), y=.21, fs=100, col=(255, 220, 60))
    return hud(img, n, [p - ta + t for p in climb_pops()], t)

@shot('s40')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.2, FZ + 15), (0, 2.2, FZ + 6), 46), ((0, 3.0, FZ + 13.5), (0, 2.2, FZ + 6), 46)), 'day'); tw(S, t, 'dry')
    fountain_crowd(S, t, 'stare', 'shock', ref=(0, 3.2, FZ + 15))
    img = done(S)
    return BT(img, 'GASP!', t + .05, y=.19, fs=140, col=(255, 255, 255), shake=4)

@shot('s41')
def _(u, t, T_):
    ta = SHT['s41'] + t
    S = sc(K(u, ((3.5, 4.2, FZ + 9.0), (.6, 5.0, FZ), 46), ((3.0, 4.4, FZ + 8.0), (.6, 5.2, FZ), 46)), 'day', shake=.03, lt=t); tw(S, t, 'dry')
    judge_on_fountain(S, t, 'shock')
    n = otto_top(S, ta, t)
    police_car(S, 7, FZ + 6, -1.0, t)
    return hud(done(S), n, [p - ta + t for p in climb_pops()], t)

@shot('s42')
def _(u, t, T_):
    ta = SHT['s42'] + t
    S = sc(((2.5, 2.2, FZ + 9), (.6, 6.5, FZ), 58), 'day', shake=.05, lt=t); tw(S, t, 'dry')
    judge_on_fountain(S, t, 'shock')
    n = otto_top(S, ta, t)
    helicopter(S, (lerp(-12, -2, eout(t / 1.0)), 12.5, FZ - 3), t, 1.3)
    return hud(done(S), n, [p - ta + t for p in climb_pops()], t, flash=True)

@shot('s43')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.55 + 2.3, FZ + 6.8), (-.4, 3.55 + 1.9, FZ), 40), ((0, 3.55 + 2.3, FZ + 6.0), (-.4, 3.55 + 1.9, FZ), 40)), 'day', shake=.02, lt=t); tw(S, t, 'dry')
    ch(S, 'judge', (.3, 3.55, FZ), -.3, C.frozen(), 'shock')
    ch(S, 'otto', (-1.0, 3.55, FZ + .5), .8, dict(C.idle(t), armR=(-.2, 2.7, .2)), 'focus')
    head_stars(S, (-1.0, 3.55, FZ + .5), 4, t, h=3.45, s=.55)
    return hud(done(S), 4, [], t, flash=True)

@shot('s44')
def _(u, t, T_):
    ku = wt('s44', 'golden')
    S = sc(K(u, ((0, 3.55 + 2.2, FZ + 6), (0, 3.55 + 2.4, FZ), 42), ((0, 3.55 + 2.2, FZ + 5.2), (0, 3.55 + 2.6, FZ), 42)), 'day'); tw(S, t, 'dry')
    ch(S, 'judge', (-1.0, 3.55, FZ - .2), .4, C.frozen(), 'shock')
    ch(S, 'otto', (.8, 3.55, FZ + .2), -.3, dict(C.idle(t), armR=(-.3, 2.9, .1)), 'proud' if t > ku else 'focus')
    k = eout((t - ku + .2) / .4)
    umbrella(S, (.95, 3.55 + 3.9 + .3 * k, FZ + .2), .45 + .15 * k, k)
    world.sparkle(S, (.95, 3.55 + 4.3, FZ + .3), t, 8, 1.2)
    head_stars(S, (.8, 3.55, FZ + .2), 4, t, h=3.45, s=.5)
    img = done(S)
    return BT(img, 'GOT IT!', t - ku, y=.19, fs=130, col=(255, 210, 60), shake=3)

def star_rain(S, t, c=(0, 0, FZ), n=40, seed=7, spread=6, onto=None, k=1.0):
    r = random.Random(seed)
    for j in range(int(n * k)):
        x = c[0] + r.uniform(-spread, spread); z = c[2] + r.uniform(-spread, spread * .5)
        ph = r.random(); sp = r.uniform(.6, 1.0)
        y = 16 - ((t * sp * 6 + ph * 16) % 16)
        if onto is not None:
            x = lerp(x, onto[0], 1 - y / 16); z = lerp(z, onto[2], 1 - y / 16); y = onto[1] + y
        star3d(S, (x, y, z), .5, t * 3 + j, GOLD, 1.0)

@shot('s45')
def _(u, t, T_):
    S = sc(K(u, ((0, 4.0, FZ + 9), (0, 5.5, FZ), 46), ((0, 3.6, FZ + 8), (0, 6.5, FZ), 50)), world.envmix('day', 'sunset', .4 * u), shake=.04, lt=t); tw(S, t, 'dry')
    ch(S, 'judge', (0, 3.55, FZ), 0, panic(t), 'shock')
    star_rain(S, t, onto=(0, 3.55 + 3.3, FZ), n=26, k=min(1, t / 1.0))
    n = min(30, int(t * 9))
    for j in range(n):
        a = j * 2.4; rr = .3 + .12 * math.sqrt(j)
        star3d(S, (math.cos(a) * rr, 3.55 + 3.3 + .25 * math.sqrt(j), FZ + math.sin(a) * rr * .5), .45, t + j, GOLD, 1.0)
    img = done(S)
    return BT(img, '30 YEARS OF STARS', t - wt('s45', 'thirty'), y=.17, fs=80, col=(255, 210, 60), shake=2)

@shot('s46')
def _(u, t, T_):
    S = sc(K(u, ((0, 3.0, FZ + 11), (0, 6.5, FZ), 52), ((0, 2.6, FZ + 10), (0, 7.5, FZ), 54)), world.envmix('day', 'sunset', .5), shake=.05, lt=t); tw(S, t, 'dry')
    ch(S, 'judge', (0, 3.55, FZ), 0, panic(t), 'shock')
    star_rain(S, t, onto=(0, 3.55 + 3.3, FZ), n=40)
    n = 30 + int(t * 25)
    for j in range(min(n, 90)):
        a = j * 2.4; rr = .3 + .14 * math.sqrt(j)
        star3d(S, (math.cos(a) * rr, 3.55 + 3.3 + .22 * math.sqrt(j), FZ + math.sin(a) * rr * .5), .45, t + j, GOLD, 1.0)
    img = done(S)
    c = '10' if t < wt('s46', 'fifty') else ('50' if t < wt('s46', 'two') else '200')
    st = 0 if c == '10' else (wt('s46', 'fifty') if c == '50' else wt('s46', 'two'))
    return BT(img, c + ' STARS', t - st + .01, y=.17, fs=130, col=(255, 210, 60), shake=4)

@shot('s47')
def _(u, t, T_):
    S = sc(K(u, ((-16, 3, FZ + 26), (0, 14, FZ), 60), ((-12, 2.5, FZ + 22), (0, 16, FZ), 62)), world.envmix('sunset', 'day', .2)); tw(S, t, 'dry')
    star_rain(S, t, (0, 0, FZ), 120, 9, 22)
    fountain_crowd(S, t, 'stare', 'shock', ref=(-16, 3, FZ + 26))
    img = done(S)
    gold = np.array([255, 200, 60], np.float32)
    img = (img.astype(np.float32) * .78 + gold * .22).clip(0, 255).astype(np.uint8)
    return BT(img, 'THE SKY TURNED GOLD', t - wt('s47', 'gold') + .2, y=.17, fs=74, col=(255, 230, 120))

@shot('s48')
def _(u, t, T_):
    x = -2 + t * 7
    S = sc(((x + 3.5, 2.6, 7), (x + 1, 2.2, 0), 50), 'sunset', shake=.04, lt=t); tw(S, t, False)
    ch(S, 'judge', (x, 0, 0), PI / 2 - .4, C.run(t * 1.4), 'shock')
    for j in range(24):
        a = j * 2.4; rr = .25 + .12 * math.sqrt(j)
        star3d(S, (x + math.cos(a) * rr, 4.0 + .2 * math.sqrt(j), math.sin(a) * rr * .5), .4, t + j, GOLD, 1.0)
    police_car(S, x - 7, .4, PI / 2, t)
    img = done(S)
    return BT(img, 'RUN, JUDGE, RUN', t + .05, y=.18, fs=90, col=(255, 255, 255))

@shot('s49')
def _(u, t, T_):
    kb = wt('s49', 'bob')
    x = -3 + t * 5
    S = sc(((x + 3, 2.8, 8), (x + 1, 2.0, 0), 50), 'sunset'); tw(S, t, False)
    ch(S, 'judge', (x, 0, -.8), PI / 2 - .3, C.run(t * 1.3), 'shock')
    for j in range(16):
        a = j * 2.4; rr = .25 + .12 * math.sqrt(j)
        star3d(S, (x + math.cos(a) * rr, 4.0 + .2 * math.sqrt(j), -.8 + math.sin(a) * rr * .5), .38, t + j, GOLD, 1.0)
    if t > kb - .4:
        ch(S, 'bob', (x + .2, 0, 1.4), PI / 2 - .2, dict(C.run(t * 1.3), armR=(-.2, 2.6, .3 + .4 * math.sin(t * 10))), 'happy')
        head_stars(S, (x + .2, 0, 1.4), 2, t, h=3.5, s=.6)
    img = done(S)
    return BT(img, 'HI!', t - kb - .2, y=.2, fs=120, col=(255, 255, 255)) if t > kb + .2 else img

# ---------------- the medal (heart)
@shot('s50')
def _(u, t, T_):
    km = wt('s50', 'medal')
    S = sc(K(u, ((0, 2.9, 7.2), (0, 2.1, 0), 40), ((0, 2.8, 6.2), (0, 2.1, 0), 40)), 'sunset'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, C.idle(t), 'oops')
    ch(S, 'pepper', (1.5, 0, -.4), -.6, dict(C.idle(t), armR=(1.4, .2, .9)), 'happy', cane=True)
    if t > km - .1: medal(S, (0, 0, 0))
    img = done(S)
    return BT(img, 'A MEDAL', t - km, y=.19, fs=120, col=(255, 210, 60))

@shot('s51')
def _(u, t, T_):
    S = sc(cface(d=2.9 - .2 * u, fov=36), 'sunset'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, C.idle(t), 'neutral')
    medal(S, (0, 0, 0))
    img = done(S)
    return hud(BT(img, 'ZERO STARS. AGAIN.', t - wt('s51', 'zero'), y=.2, fs=82, col=(220, 220, 230)), 0, [], t)

@shot('s52')
def _(u, t, T_):
    S = sc(K(u, ((0, 6, 13), (0, 2.0, 0), 50), ((0, 3.0, 6.5), (0, 2.3, 0), 42)), 'sunset'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(0, -.15, 0)), 'happy', ex={'smile': 1.3, 'cheek': 1})
    medal(S, (0, 0, 0))
    pts = [(math.cos(a) * r, math.sin(a) * r * .8 - 2.5) for r in (4.5, 6.5) for a in [PI + .25 + j * .32 for j in range(10)]]
    crowd(S, pts, t, 'cheer', 'happy', lambda i, x, z: math.atan2(-x, -z), 52)
    world.confetti(S, (0, 4, -1), t, 60, 6, 7)
    return done(S)

# ---------------- the twist: Timmy
UMB_G = (1.6, 0, .6)
@shot('s53')
def _(u, t, T_):
    x = lerp(-3.5, -.9, eout(t / T_))
    S = sc(K(u, ((0, 2.6, 7.4), (0, 1.6, 0), 44), ((0, 2.5, 6.8), (-.2, 1.6, 0), 44)), 'sunset'); tw(S, t)
    ch(S, 'otto', (.9, 0, -.2), -.4, C.idle(t), 'neutral'); medal(S, (.9, 0, -.2), -.4)
    ch(S, 'timmy', (x, 0, .3), PI / 2 - .3, C.walk(t * 1.1, amp=.4), 'smug')
    head_stars(S, (x, 0, .3), 4, t, h=2.75, s=.45)
    umbrella(S, (UMB_G[0] + .6, .15, UMB_G[2] + .6), .5, 0.15, tilt=1.4)
    return done(S)

@shot('s54')
def _(u, t, T_):
    S = sc(K(u, ((-.5, 1.6, 4.4), (.2, 1.0, 0), 42), ((-.3, 1.5, 3.8), (.2, 1.1, 0), 42)), 'sunset'); tw(S, t)
    k = eout(t / T_)
    ch(S, 'timmy', (0, 0, 0), 0, dict(C.idle(t), armR=(lerp(.6, 1.3, k), .2, .3)), 'smug')
    head_stars(S, (0, 0, 0), 4, t, h=2.75, s=.45)
    umbrella(S, (.5, lerp(.2, 1.4, k), .5), .5, .15, tilt=lerp(1.4, 0, k))
    return done(S)

@shot('s55')
def _(u, t, T_):
    S = sc(K(u, ((0, 2.0, 5.0), (0, 2.0, 0), 44), ((0, 2.0, 4.4), (0, 2.2, 0), 44)), 'sunset'); tw(S, t)
    k = eout(t / .5)
    ch(S, 'timmy', (0, 0, 0), 0, dict(C.idle(t), armR=(-.1, 2.6, .2)), 'smug')
    umbrella(S, (.15, 2.75, 0), .55, .15 + .85 * k)
    head_stars(S, (0, 0, 0), 4, t, h=2.45, s=.42)
    return done(S)

@shot('s56')
def _(u, t, T_):
    S = sc(K(u, ((0, 2.4, 5.0), (0, 2.3, 0), 42), ((0, 2.4, 4.6), (0, 2.4, 0), 42)), 'sunset'); tw(S, t)
    ch(S, 'timmy', (0, 0, 0), 0, dict(C.idle(t), armR=(-.1, 2.6, .2)), 'laugh')
    umbrella(S, (.15, 2.75, 0), .55)
    ks = wt('s56', 'slid')
    for j in range(4):
        side = 1 if j % 2 else -1
        k = max(0, (t - ks - j * .15) / .7)
        if k <= 0: q = V((j - 1.5) * .4, 2.45 + .05 * math.sin(t * 4 + j), 0)
        else: q = V((j - 1.5) * .4 + side * 1.6 * k, 2.45 - 2.2 * k * k, .1)
        if q[1] > -.2: star3d(S, q, .42, t * 3 + j, GOLD, 1.0)
    lose = [ks + (3 - j) * .15 + .3 for j in range(4)] + [None]
    img = done(S)
    return hud(img, 4, [], t, lose=lose)

@shot('s57')
def _(u, t, T_):
    S = sc(cface(x=0, d=2.4, fov=42, dy=-.75, up=.4), 'sunset'); tw(S, t)
    ch(S, 'timmy', (0, 0, 0), .15, dict(C.idle(t), armR=(-.1, 2.6, .2)), 'smug', ex={'open': .35})
    umbrella(S, (.15, 2.75, 0), .55)
    return done(S)

@shot('s58')
def _(u, t, T_):
    S = sc(cface(d=2.9 - .3 * u, fov=36), 'sunset'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), .2, C.frozen(), 'oops')
    medal(S, (0, 0, 0))
    img = done(S)
    return bubble(img, t + .05, t + .05, 'question', cx=.5, cy=.22, size=.5, src=(.5, .42), wig=1)

@shot('s59')
def _(u, t, T_):
    S = sc(K(u, ((-22, 18, 30), (0, 2, 0), 56), ((-14, 12, 24), (0, 2, -2), 54)), 'day'); tw(S, t, True)
    crowd(S, chaos_grid(-14, 14, -6, 14, 3.2, 59), t, 'walk', 'neutral', lambda i, x, z: random.Random(i).uniform(-3, 3), 59, ref=(-22, 18, 30))
    img = done(S)
    return BT(img, 'MY TOWN', t + .05, y=.18, fs=120, col=(255, 255, 255))

@shot('s60')
def _(u, t, T_):
    kr = wt('s60', 'run')
    S = sc(K(min(1, t / (kr + .2)), ((0, 2.0, 9), (0, 1.8, 0), 44), ((0, 1.6, 3.6), (0, 1.7, 0), 44)), 'day'); tw(S, t)
    yaw = lerp(PI, 0, eout((t - 1.0) / .6)) if t > 1.0 else PI
    ch(S, 'timmy', (0, 0, 0), yaw, dict(C.idle(t), armR=(-.1, 2.6, .2)), 'smug')
    umbrella(S, (.15, 2.75, 0), .55)
    for j in range(3):
        k = (t * .6 + j / 3) % 1
        star3d(S, ((j - 1) * .7 + (1 if j % 2 else -1) * 1.2 * k, 3.6 - 3.4 * k * k, .1), .35, t * 3 + j, GOLD, 1.0)
    img = done(S)
    if t > kr: img = vignette_dark(img, min(.7, (t - kr) * 1.5))
    return BT(img, 'RUN.', t - kr, y=.2, fs=170, col=(255, 70, 70), shake=4)

# ---------------------------------------------------------------- timeline + transitions (no white flashes)
TRANS = {}
_TR = ['whip', 'zoom', 'whipL', 'zoom']
_NO = {'s05', 's06', 's10', 's13', 's19', 's20', 's25', 's30', 's35', 's39', 's41', 's42', 's46', 's49', 's55', 's56', 's57'}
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
    n, lt, T_ = at(t)
    img = SH[n](min(lt / T_, 1.0), lt, T_)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
    return img
