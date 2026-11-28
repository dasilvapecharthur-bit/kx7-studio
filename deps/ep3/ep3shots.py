import json, math, random
from ep3lib import *
from ep3lib import _m
from rend import out

TIM = json.load(open('/home/claude/ep3/timing.json'))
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
CLK = (-16, 0, -34)                # clock tower position

def wt(shot_name, word, nth=0):
    """time (relative to the shot start) of a word inside a shot"""
    st = SHT[shot_name]; order = sorted(SHT.items(), key=lambda x: x[1]); i = [n for n, _ in order].index(shot_name)
    en = order[i + 1][1] if i + 1 < len(order) else DUR
    c = 0
    for w in WORDS:
        if w['t0'] is not None and st - 1e-6 <= w['t0'] < en and w['w'].lower().strip("'") == word.lower():
            if c == nth: return w['t0'] - st
            c += 1
    raise KeyError((shot_name, word))

def cface(x=0, z=0, d=3.4, fov=34, dy=.08, side=0., up=0.):
    return ((x + side, FACE + dy + .35, z + d * 1.8), (x, FACE + dy + .45 + up * .5, z), fov)
def tw(S, t, fountain_on=True, night=False):
    town(S)
    if night: stars(S); moon(S)
    else: world.clouds(S, t)
    if fountain_on: fountain(S, (0, 0, FZ), t)
def done(S, g=None): return out(S, g)

# ---------------------------------------------------------------- the rule
@shot('s01')
def _(u, t, T):
    S = sc(K(u, ((0, 36, 42), (0, 2, -4), 55), ((0, 14, 26), (0, 3, -6), 55)), 'day')
    tw(S, t); banner(S, -24)
    pts = chaos_grid(-20, 20, -4, 22, 3.0, 1)
    crowd(S, pts, t, 'idle', 'neutral', lambda i, x, z: random.Random(i).uniform(-.6, .6), 1, ref=(0, 20, 30))
    thoughts3d(S, pts, t, 2, pop=min(1, max(0, (t - 2.2) / 1.2)))
    return done(S)

@shot('s02')
def _(u, t, T):
    S = sc(cface(d=3.3 - .3 * u, fov=36, up=.35), 'day', shake=.06, lt=t); tw(S, t)
    ch(S, 'c16', (0, 0, 0), 0, C.idle(t), 'shock')
    for j in range(3):
        r = ((t * 1.6 + j / 3) % 1) * 2.2 + .6
        for k in range(18):
            a = k / 18 * 6.283
            S.rs.ell(V(math.cos(a) * r, FACE + 1.3 + math.sin(a) * r * .5, -.2), V(.05, .05, .05), _m('#ffd23f', 0, 1.0))
    img = done(S)
    return bigtext(img, 'OUT LOUD!', t - .05, y=.17, fs=120, col=(255, 90, 90), shake=5, rot=-5)

@shot('s03')
def _(u, t, T):
    S = sc(K(u, ((0, 4, 4), (0, 7.5, -24), 50), ((0, 5.5, -2), (0, 8, -24), 48)), 'day'); tw(S, t, False); banner(S, -24)
    crowd(S, chaos_grid(-8, 8, -16, -4, 3.2, 3), t, 'idle', 'neutral', lambda i, x, z: PI + random.Random(i).uniform(-.4, .4), 3)
    world.confetti(S, (0, 4, -18), t, 50, 8, 8)
    return done(S)

@shot('s04')
def _(u, t, T):
    S = sc(K(u, ((-5, 3, 9), (0, 2, 0), 50), ((5, 3, 9), (0, 2, 0), 50)), 'day'); tw(S, t)
    pts = [(-3.6, -1), (-1.2, .5), (1.2, -.5), (3.6, .8), (-2.4, -4), (0, -3.5), (2.4, -4.2)]
    cover = lambda tt, ph: dict(armL=(.3, 2.3, 1.9 + .1 * math.sin(tt * 9 + ph)), armR=(.3, 2.3, 1.9), head=(.2 * math.sin(tt * 5 + ph), 0, 0), bob=.02 * math.sin(tt * 7))
    for i, (x, z) in enumerate(pts):
        ch(S, C.CROWD[(i * 5) % len(C.CROWD)], (x, 0, z), random.Random(i).uniform(-.4, .4), cover(t, i), 'angry' if i % 2 else 'worry')
    thoughts3d(S, pts, t, 1, h=3.9, seed=4)
    img = done(S)
    return bigtext(img, 'EVERYBODY HATES IT', t - .1, y=.15, fs=74, col=(255, 235, 60), rot=-3)

# ---------------------------------------------------------------- breakfast
def breakfast_set(S, t):
    town(S); world.clouds(S, t)
    cafe_table(S, 0, 0)
    chair(S, -1.6, 0, PI / 2); chair(S, 1.6, 0, -PI / 2)
    pancakes(S, (-.5, 1.5, 0), .9); pancakes(S, (.5, 1.5, 0), .9)
SIT = lambda tt, ph=0: dict(legL=1.45, legR=1.45, kneeL=1.45, kneeR=1.45, armL=(1.2, .2, .6), armR=(1.2 + .15 * math.sin(tt * 4 + ph), .2, .6), bob=-.36 + .01 * math.sin(tt * 2 + ph))

@shot('s05')
def _(u, t, T):
    if u < .3:
        S = sc(K(u / .3, ((0, 6, 12), (0, 1.6, 0), 46), ((0, 4, 9), (0, 1.6, 0), 46)), 'morning'); breakfast_set(S, t)
        ch(S, 'dad', (-1.6, 0, 0), PI / 2, SIT(t), 'happy'); ch(S, 'mom', (1.6, 0, 0), -PI / 2, SIT(t, 1), 'smile')
        img = done(S)
        return bigtext(img, 'BREAKFAST', t - .3, y=.15, fs=96, col=(255, 235, 60), rot=-3)
    v = (u - .3) / .7
    S = sc(K(v, ((-.2, 2.5, 4.6), (-1.6, 2.2, 0), 40), ((-.4, 2.4, 4.0), (-1.6, 2.2, 0), 38)), 'morning'); breakfast_set(S, t)
    ch(S, 'dad', (-1.6, 0, 0), .75, dict(SIT(t), armR=(1.5, .3, .9)), 'happy', ex={'mouth': .6 * max(0, math.sin(t * 11))})
    ch(S, 'mom', (1.6, 0, 0), -PI / 2, SIT(t, 1), 'smile')
    return done(S)

@shot('s06')
def _(u, t, T):
    S = sc(K(u, ((-.4, 2.55, 4.4), (-1.6, 2.6, 0), 38), ((-.6, 2.5, 3.9), (-1.6, 2.6, 0), 36)), 'morning'); breakfast_set(S, t)
    ch(S, 'dad', (-1.6, 0, 0), .75, dict(SIT(t), armR=(1.5, .3, .9)), 'smile', ex={'smile': 1.3})
    img = done(S)
    return bubble(img, t - wt('s06', 'brain') + .1, t - wt('s06', 'wet') + .05, 'wetshoe', cx=.5, cy=.2, size=.62, src=(.47, .5))

@shot('s07')
def _(u, t, T):
    S = sc(K(u, ((.4, 2.5, 4.4), (1.6, 2.2, 0), 38), ((.6, 2.45, 3.9), (1.6, 2.2, 0), 36)), 'morning'); breakfast_set(S, t)
    ch(S, 'mom', (1.6, 0, 0), -.75, SIT(t, 1), 'smile', ex={'smile': 1.3, 'cheek': 1})
    return done(S)

@shot('s08')
def _(u, t, T):
    S = sc(K(u, ((.4, 2.55, 4.4), (1.6, 2.6, 0), 38), ((.6, 2.5, 3.9), (1.6, 2.6, 0), 36)), 'morning'); breakfast_set(S, t)
    ch(S, 'mom', (1.6, 0, 0), -.75, SIT(t, 1), 'smile', ex={'smile': 1.3, 'cheek': 1})
    img = done(S)
    return bubble(img, t - wt('s08', 'brain') + .1, t - wt('s08', 'gas') + .05, 'gas', cx=.5, cy=.2, size=.62, src=(.53, .5))

# ---------------------------------------------------------------- Otto's rule
@shot('s09')
def _(u, t, T):
    S = sc(K(u, ((0, 2.8, 8), (0, 2.5, 0), 40), ((0, 2.7, 5.5), (0, 2.5, 0), 40)), 'day'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, wave(t), 'happy')
    img = done(S)
    if t > wt('s09', 'rule') - .1:
        img = bigtext(img, 'ONE RULE', t - wt('s09', 'rule') + .1, y=.15, fs=110, col=(255, 235, 60), rot=-4)
    return img

@shot('s10')
def _(u, t, T):
    S = sc(cface(d=3.2 - .5 * u, fov=34), 'day'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), armL=(.2, .4, 1.7), armR=(.2, .4, 1.7)), 'focus', ex={'open': .08, 'brow': -1})
    img = done(S)
    return bigtext(img, 'THINK ABOUT', t - .05, y=.13, fs=80) if t < wt('s10', 'nothing') else bigtext(bigtext(img, 'THINK ABOUT', 1, y=.13, fs=80), 'NOTHING', t - wt('s10', 'nothing'), y=.22, fs=120, col=(255, 90, 90), rot=-4)

@shot('s11')
def _(u, t, T):
    S = sc(cface(d=2.8, fov=34), 'day'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), armL=(.2, .4, 1.7), armR=(.2, .4, 1.7)), 'focus', ex={'open': .08, 'brow': -1})
    img = done(S)
    return bubble(img, t + .05, t - .15, 'tumbleweed', cx=.5, cy=.19, size=.6, src=(.5, .42))

# ---------------------------------------------------------------- market
def mkt(S, t):
    tw(S, t, False); market(S)
    bread_counter(S, 0, 5, h=1.3)

@shot('s12')
def _(u, t, T):
    if u < .35:
        S = sc(K(u / .35, ((-8, 4, 22), (0, 2, 4), 50), ((-4, 3.4, 16), (0, 2.5, 5), 48)), 'day'); mkt(S, t)
        ch(S, 'shop', (0, 0, 3.8), 0, C.idle(t), 'happy')
        crowd(S, chaos_grid(-12, 12, 9, 16, 3.4, 12), t, 'walk', 'neutral', lambda i, x, z: (PI / 2 if i % 2 else -PI / 2), 12)
        return done(S)
    S = sc(K((u - .35) / .65, ((0, 2.9, 10.6), (0, 2.6, 3.8), 42), ((0, 2.85, 9.6), (0, 2.6, 3.8), 40)), 'day', shake=.03, lt=t); mkt(S, t)
    ch(S, 'shop', (0, 0, 3.8), 0, dict(C.cheer(t), armL=(-.2, 2.6, .3)), 'shout')
    img = done(S)
    k = t - wt('s12', 'two')
    return bigtext(img, 'FRESH BREAD!', t - wt('s12', 'fresh'), y=.14, fs=100, rot=-4) if k < 0 else bigtext(img, 'ONLY $2!', k, y=.14, fs=130, col=(90, 255, 120), rot=-4)

@shot('s13')
def _(u, t, T):
    S = sc(K(u, ((-.6, 2.9, 9.2), (0, 2.95, 3.8), 36), ((-.4, 2.85, 8.6), (0, 2.95, 3.8), 34)), 'day'); mkt(S, t)
    ch(S, 'shop', (0, 0, 3.8), 0, C.idle(t), 'smile', ex={'smile': 1.3})
    img = done(S)
    return bubble(img, t - wt('s13', 'brain') + .1, t - wt('s13', 'last') + .05, 'bread', cx=.5, cy=.18, size=.62, src=(.5, .45))

# ---------------------------------------------------------------- Mrs Pepper
@shot('s14')
def _(u, t, T):
    S = sc(K(u, ((3.0, 2.8, 9.5), (0, 2.0, 0), 44), ((2.4, 2.7, 8.2), (0, 2.0, 0), 42)), 'day'); tw(S, t)
    ch(S, 'otto', (-1.1, 0, 0), PI / 2, C.idle(t), 'happy')
    ch(S, 'pepper', (1.1, 0, 0), -PI / 2, dict(C.idle(t), armL=(.6, .3, 1.0)), 'smile', ex={'mouth': .5 * max(0, math.sin(t * 10))})
    return done(S)

@shot('s15')
def _(u, t, T):
    S = sc(K(u, ((.3, 2.3, 4.6), (.9, 2.4, 0), 38), ((.4, 2.3, 4.0), (.9, 2.4, 0), 36)), 'day'); tw(S, t)
    ch(S, 'pepper', (1.0, 0, 0), -PI / 2 + .45, C.idle(t), 'smile', ex={'smile': 1.3, 'cheek': 1})
    ch(S, 'otto', (-1.0, 0, 0), PI / 2, C.idle(t), 'happy')
    img = done(S)
    return bubble(img, t - wt('s15', 'brain') + .1, t - wt('s15', 'cucumber') + .05, 'cucumber', cx=.5, cy=.18, size=.6, src=(.52, .5))

# ---------------------------------------------------------------- Timmy & kids
@shot('s16')
def _(u, t, T):
    x = -5 + t * 2.4
    S = sc(((x + 3, 1.7, 6.5), (x + .6, 1.3, 0), 46), 'day'); tw(S, t, False); market(S)
    ch(S, 'timmy', (x, 0, 0), PI / 2, C.walk(t * 1.2), 'happy')
    return done(S)

@shot('s17')
def _(u, t, T):
    S = sc(cface(x=0, d=2.6, fov=40, dy=-.75, up=.5), 'day', shake=.05 if t > wt('s17', 'screamed') else 0, lt=t); tw(S, t, False); market(S)
    ch(S, 'timmy', (0, 0, 0), 0, C.idle(t), 'shock' if t > wt('s17', 'screamed') else 'smile')
    img = done(S)
    img = bubble(img, t - wt('s17', 'brain') + .1, t - wt('s17', 'hides') + .05, 'cookies', cx=.5, cy=.19, size=.64, src=(.5, .5), wig=1)
    k = t - wt('s17', 'cookies')
    return bigtext(img, 'COOKIES!', k, y=.38, fs=130, col=(255, 200, 90), shake=6, rot=-6) if k > 0 else img

@shot('s18')
def _(u, t, T):
    x = -10 + t * 6.5
    S = sc(K(u, ((x - 8, 6, 12), (x, 1, 0), 50), ((x - 4, 5, 12), (x + 2, 1, 0), 50)), 'day', shake=.03, lt=t); tw(S, t, False); market(S)
    ch(S, 'timmy', (x + 3, 0, 0), PI / 2, C.run(t), 'shock')
    pts = [(x + 1 - (k % 6) * 1.3 - (k // 6) * .7, -2.4 + (k // 6) * 1.6 + random.Random(k).uniform(-.3, .3)) for k in range(30)]
    crowd(S, pts, t, 'run', 'happy', lambda i, x_, z: PI / 2, 18, names=['kid', 'c11', 'c14', 'sis', 'kid'])
    img = done(S)
    return bigtext(img, '50 KIDS', t - .2, y=.15, fs=120, col=(255, 235, 60), rot=-4)

# ---------------------------------------------------------------- the judge
@shot('s19')
def _(u, t, T):
    z = 6 - t * 1.6
    S = sc(((0, 3.0, z + 9), (0, 2.2, z), 46), 'day'); tw(S, t)
    ch(S, 'judge', (0, 0, z), 0, C.walk(t * .8, amp=.35), 'focus')
    pts = [(sx * (2.6 + (k % 3) * 1.6), z - 6 + (k // 3) * 2.4) for k in range(12) for sx in (-1, 1)]
    crowd(S, pts, t, 'idle', 'worry', lambda i, x, z_: (PI / 2 if x < 0 else -PI / 2), 19)
    return done(S)

@shot('s20')
def _(u, t, T):
    S = sc(K(u, ((0, 5.5, 14), (0, 2, 0), 46), ((0, 4.8, 12), (0, 2.2, 0), 44)), 'day'); tw(S, t)
    ch(S, 'judge', (0, 0, 0), 0, C.frozen(), 'focus')
    pts = [(sx * (2.6 + (k % 3) * 1.6), -6 + (k // 3) * 2.4) for k in range(15) for sx in (-1, 1)]
    crowd(S, pts, t, 'stare', 'frozen', lambda i, x, z_: (PI / 2 if x < 0 else -PI / 2) * .7, 20)
    img = done(S)
    return bigtext(img, '...', t - .3, y=.16, fs=160, col=(255, 255, 255))

@shot('s21')
def _(u, t, T):
    S = sc(cface(d=3.6 - .4 * u, fov=36, dy=.15), 'day'); tw(S, t)
    ch(S, 'judge', (0, 0, 0), 0, dict(C.frozen(), armL=(.1, .2, 1.4), armR=(.1, .2, 1.4)), 'focus', ex={'brow': -1.2})
    img = done(S)
    k = t - wt('s21', 'serious')
    return bigtext(img, 'SERIOUS.', k, y=.15, fs=130, col=(255, 255, 255), rot=-3) if k > 0 else img

@shot('s22')
def _(u, t, T):
    S = sc(cface(d=lerp(3.4, 2.4, eout(u)), fov=34, dy=.25), 'day'); tw(S, t)
    ch(S, 'judge', (0, 0, 0), 0, C.frozen(), 'focus', ex={'brow': -1.2})
    return vignette_dark(done(S), .5 * u)

@shot('s23')
def _(u, t, T):
    S = sc(cface(d=3.3, fov=36, dy=.0, up=.45), 'day'); tw(S, t)
    ch(S, 'judge', (0, 0, 0), 0, C.frozen(), 'focus', ex={'brow': -1.2})
    img = done(S)
    return bubble(img, t + .12, t - wt('s23', 'banana') + .1, 'banana', cx=.5, cy=.18, size=.62, src=(.5, .45), wig=1)

@shot('s24')
def _(u, t, T):
    hh = 10 + 6 * u
    S = sc(K(u, ((6, 3.4, 10), (-4, 7, -14), 52), ((4.5, 3.2, 9), (-5, 7.5, -14), 52)), world.envmix('day', 'sunset', u * .5)); tw(S, t, False)
    world.clocktower(S, CLK, hh=int(hh) % 12, mm=int((hh % 1) * 60))
    ch(S, 'judge', (1.5, 0, 1.5), -.4, C.frozen(), 'focus')
    for j in range(5):
        k = (t * .8 + j / 5) % 1
        S.rs.ell(V(1.5 + math.sin(j * 2 + t) * 1.2, 4.0 + k * 3, 1.5 + math.cos(j) * .8), V(.25, .25, .25) * (1 - k), _m('#ffd93a', .3, .3))
    img = done(S)
    img = bubble(img, 1, t + 1, 'banana', cx=.67, cy=.38, size=.32, src=(.62, .52), wig=1)
    k = t - wt('s24', 'six')
    return bigtext(img, '6 HOURS', k, y=.14, fs=130, col=(255, 235, 60), rot=-4) if k > 0 else img

# ---------------------------------------------------------------- chaos
@shot('s25')
def _(u, t, T):
    S = sc(K(u, ((-24, 26, 30), (0, 0, 0), 56), ((-8, 16, 24), (0, 0, 0), 56)), 'noon'); tw(S, t)
    pts = chaos_grid(-18, 18, -6, 18, 2.8, 25)
    crowd(S, pts, t, lambda i: ['run', 'dance', 'jump', 'walk', 'cheer'][i % 5], 'shock', lambda i, x, z: random.Random(i).uniform(-3, 3), 25, ref=(-16, 20, 27))
    thoughts3d(S, pts, t, 2, seed=25)
    img = done(S)
    k = t - wt('s25', 'chaos')
    return bigtext(img, 'CHAOS', k, y=.15, fs=150, col=(255, 90, 90), shake=5, rot=-4) if k > 0 else img

@shot('s26')
def _(u, t, T):
    S = sc(K(u, ((0, 2.9, 9.0), (0, 2.4, 0), 44), ((0, 2.8, 8.0), (0, 2.4, 0), 42)), 'noon', shake=.04, lt=t); tw(S, t)
    shout = lambda tt, ph: dict(armL=(.3, .5, 1.6 + .3 * math.sin(tt * 12 + ph)), armR=(1.2 + .3 * math.sin(tt * 10 + ph), .2, .2), lean=.15, bob=.03 * abs(math.sin(tt * 10)))
    ch(S, 'c1', (-1.0, 0, 0), PI / 2, shout(t, 0), 'shout'); ch(S, 'c13', (1.0, 0, 0), -PI / 2, shout(t, 1.5), 'angry', ex={'mouth': .8})
    img = done(S)
    return bubble(img, t + .1, t - .05, 'storm', cx=.5, cy=.17, size=.55, src=(.5, .4), wig=1)

@shot('s27')
def _(u, t, T):
    S = sc(K(u, ((0, 2.9, 9.5), (0, 2.0, 0), 44), ((0, 2.8, 8.5), (0, 2.0, 0), 44)), 'noon'); tw(S, t)
    ch(S, 'c3', (-1.0 - t * .35, 0, 0), -PI / 2, C.walk(t), 'angry')
    ch(S, 'c5', (1.0, 0, 0), -PI / 2 + .5, dict(C.idle(t), armL=(1.2, .2, .2)), 'cry')
    img = done(S)
    return bubble(img, t + .1, t - wt('s27', 'breaking') + .05, 'heart', cx=.62, cy=.2, size=.5, src=(.62, .43))

@shot('s28')
def _(u, t, T):
    kb = wt('s28', 'brain')
    if t < kb - .2:
        S = sc(K(t / (kb - .2), ((4, 2.4, 6), (0, 1.6, 0), 46), ((3, 2.2, 5), (0, 1.6, 0), 44)), 'noon'); tw(S, t)
        ch(S, 'c5', (.9, 0, 0), -PI / 2, kneel(t), 'happy')
        ringbox(S, (.15, 1.62, 0), 1.0)
        ch(S, 'c9', (-1.2, 0, 0), PI / 2, C.idle(t), 'shock')
        for j in range(5):
            k = (t * .7 + j * .2) % 1
            S.rs.ell(V(-1.2 + j * .6, 2.5 + k * 2, .5), V(.15, .13, .1), _m('#ff4a7a', .3, .5))
        return done(S)
    S = sc(K(u, ((.6, 2.45, 4.6), (-1.2, 2.55, 0), 38), ((.5, 2.4, 4.0), (-1.2, 2.55, 0), 36)), 'noon'); tw(S, t)
    ch(S, 'c9', (-1.2, 0, 0), .6, C.idle(t), 'neutral', ex={'open': 1.05})
    img = done(S)
    return bubble(img, t - kb + .1, t - wt('s28', 'who') + .05, 'question', cx=.45, cy=.18, size=.58, src=(.42, .44), wig=1)

# ---------------------------------------------------------------- perfect Otto
@shot('s29')
def _(u, t, T):
    S = sc(cface(d=3.0, fov=36), 'noon'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), lerp(-1.2, 0, eout(t / .5)), C.idle(t), 'smug')
    return done(S)

@shot('s30')
def _(u, t, T):
    S = sc(K(u, ((0, 2.5, 6), (0, 2.3, 0), 42), ((0, 2.5, 5), (0, 2.4, 0), 42)), 'noon'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), armL=(.3, .5, 2.0), armR=(.3, .5, 2.0)), 'proud')
    world.sparkle(S, (0, 2.8, -.8), t, 8, 1.9)
    img = done(S)
    return bigtext(img, 'PERFECT', t - wt('s30', 'perfect'), y=.15, fs=130, col=(255, 235, 60), rot=-4)

@shot('s31')
def _(u, t, T):
    S = sc(cface(d=2.9 - .2 * u, fov=34), 'noon'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, C.idle(t), 'smile', ex={'open': .1})
    img = done(S)
    return bubble(img, t + .05, t - wt('s31', 'nothing') + .05, 'tumbleweed', cx=.5, cy=.19, size=.6, src=(.5, .42))

@shot('s32')
def _(u, t, T):
    S = sc(cface(d=2.7, fov=34), 'noon'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, C.idle(t), 'smile', ex={'open': .1})
    img = done(S)
    return bubble(img, 1, t - wt('s32', 'white') + .05, 'wall', cx=.5, cy=.19, size=.6, src=(.5, .42))

@shot('s33')
def _(u, t, T):
    z = 4 - t * 1.8
    S = sc(((2.5, 3.4, z - 8), (0, 2.2, z + 2), 50), 'noon'); tw(S, t)
    ch(S, 'otto', (0, 0, z), PI, C.walk(t), 'smug')
    pts = [((k % 5) * 1.6 - 3.2 + random.Random(k).uniform(-.3, .3), z + 2.6 + (k // 5) * 1.9) for k in range(20)]
    crowd(S, pts, t, 'walk', 'happy', lambda i, x, z_: PI, 33)
    return done(S)

@shot('s34')
def _(u, t, T):
    S = sc(K(u, ((1.8, 4.6, -7.5), (0, 2.2, 4), 48), ((1.4, 4.3, -6.5), (0, 2.2, 4), 46)), 'noon'); tw(S, t)
    ch(S, 'otto', (0, 0, -1.5), 0, dict(C.idle(t), armL=(-.2, 2.6, .3), armR=(-.2, 2.6, .3)), 'smug')
    pts = chaos_grid(-8, 8, 1, 8, 2.4, 34) + [(x, -4) for x in (-5, -3, 3, 5)]
    crowd(S, pts, t, 'cheer', 'happy', lambda i, x, z: math.atan2(-x, -1.5 - z), 34)
    img = done(S)
    img = bigtext(img, 'THE ONLY', t - .1, y=.12, fs=88, col=(255, 255, 255), rot=-3)
    return bigtext(img, 'HONEST MAN!', t - .4, y=.21, fs=110, col=(90, 255, 120), rot=-3) if t > .4 else img

@shot('s35')
def _(u, t, T):
    S = sc(K(u, ((2.5, 2.4, 6), (0, 2.6, 0), 44), ((2, 2.5, 5), (0, 2.7, 0), 42)), 'noon'); tw(S, t)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), armL=(.1, .3, 1.5), armR=(.1, .3, 1.5)), 'smug')
    ch(S, 'pepper', (2.0, 0, 1.6), -2.4, C.cheer(t), 'laugh', cane=False, sc=1.0 / .86 * .95)
    halo(S, (0, 3.55, 0), t)
    img = done(S)
    return bigtext(img, 'PURE MIND', t - wt('s35', 'pure'), y=.14, fs=120, col=(255, 235, 60), rot=-3)

@shot('s36')
def _(u, t, T):
    k = eout(t / 1.0)
    S = sc(K(u, ((8, 5, FZ + 16), (0, 4, FZ), 50), ((4, 6, FZ + 12), (0, 5, FZ), 46)), 'sunset'); tw(S, t)
    ch(S, 'otto', (0, 3.55 * k, FZ + 1.8 * (1 - k)), .2, C.cheer(t) if k > .95 else dict(C.frozen(), armL=(.2, 1.4, .2), armR=(.2, 1.4, .2)), 'proud')
    if k > .95: sash(S, (0, 3.55, FZ), .2)
    pts = [(math.cos(a) * r, FZ + math.sin(a) * r) for r in (6.5, 9) for a in [j * .52 + r for j in range(12)]]
    crowd(S, pts, t, 'cheer', 'happy', lambda i, x, z: math.atan2(-x, FZ - z), 36, ref=(8, 5, FZ + 16))
    world.confetti(S, (0, 3, FZ), t, 70, 7, 9)
    img = done(S)
    kk = t - wt('s36', 'mayor')
    return bigtext(img, 'MAYOR OTTO!', kk, y=.14, fs=120, col=(255, 235, 60), rot=-4) if kk > 0 else img

@shot('s37')
def _(u, t, T):
    S = sc(K(u, ((0, 3.55 + FACE + .5, FZ + 6.5), (0, 3.55 + FACE + .5, FZ), 38), ((0, 3.55 + FACE + .45, FZ + 5.6), (0, 3.55 + FACE + .45, FZ), 36)), 'sunset'); tw(S, t)
    ch(S, 'otto', (0, 3.55, FZ), 0, C.idle(t), 'smile', ex={'smile': 1.2})
    sash(S, (0, 3.55, FZ), 0)
    img = done(S)
    return bubble(img, t - wt('s37', 'thinking') + .1, t - wt('s37', 'absolutely') + .05, 'tumbleweed', cx=.5, cy=.19, size=.6, src=(.5, .42))

# ---------------------------------------------------------------- midnight
@shot('s38')
def _(u, t, T):
    sw = .06 * math.sin(t * 18) * max(0, 1 - (t - wt('s38', 'rang')) / 1.5) if t > wt('s38', 'rang') else 0
    S = sc(K(u, ((CLK[0] + 4, 9, CLK[2] + 34), (CLK[0], 16, CLK[2]), 46), ((CLK[0] + 2, 11, CLK[2] + 27), (CLK[0], 16, CLK[2]), 42)), 'night', roll=sw); tw(S, t, False, True)
    world.clocktower(S, CLK, hh=12, mm=0)
    img = done(S)
    k = t - wt('s38', 'midnight')
    return bigtext(img, 'MIDNIGHT', k, y=.15, fs=120, col=(255, 235, 60), rot=-3) if k > 0 else img

@shot('s39')
def _(u, t, T):
    S = sc(K(u, ((0, 5, 6), (0, 7, -24), 50), ((0, 6, 0), (0, 6, -24), 48)), 'night'); tw(S, t, False, True)
    banner(S, -24, fall=eout((t - .3) / .8))
    pts = chaos_grid(-8, 8, -16, -4, 3.2, 39)
    crowd(S, pts, t, 'idle', 'happy', lambda i, x, z: PI + random.Random(i).uniform(-.4, .4), 39)
    thoughts3d(S, pts, t, 1, h=3.6, seed=39, pop=max(0, 1 - t / 1.2))
    img = done(S)
    return bigtext(img, 'OVER!', t - wt('s39', 'over'), y=.15, fs=150, col=(90, 255, 120), rot=-4)

@shot('s40')
def _(u, t, T):
    S = sc(K(u, ((0, 2.8, 7), (0, 2.4, 0), 44), ((0, 2.6, 5.6), (0, 2.4, 0), 42)), 'night'); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.stretch(t), armL=(-.1, 2.9, 0), armR=(-.1, 2.9, 0)), 'happy', ex={'open': .1})
    return done(S)

@shot('s41')
def _(u, t, T):
    S = sc(cface(d=3.0 - .6 * eout(u), fov=34), 'night'); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 0), .15, C.idle(t), 'smug' if u > .4 else 'neutral')
    return vignette_dark(done(S), .4)

@shot('s42')
def _(u, t, T):
    S = sc(cface(d=2.7, fov=36, up=.4), 'night', shake=.03, lt=t); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 0), .15, dict(C.idle(t), bob=.03 * abs(math.sin(t * 9))), 'laugh' if t > wt('s42', 'believe') else 'smug')
    img = vignette_dark(done(S), .4)
    return bubble(img, t + .1, t - wt('s42', 'believe') + .05, 'smirk', cx=.5, cy=.18, size=.58, src=(.5, .4), wig=1)

@shot('s43')
def _(u, t, T):
    S = sc(cface(d=lerp(3.2, 2.4, eout(u)), fov=34), 'night'); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 0), 0, C.frozen(), 'shock' if t > wt('s43', 'voice') else 'smug')
    img = vignette_dark(done(S), .6)
    return img

@shot('s44')
def _(u, t, T):
    S = sc(K(u, ((2.4, 3.6, -6.8), (-.2, 1.8, 1.2), 44), ((2.0, 3.4, -6.0), (-.2, 1.7, 1.2), 42)), 'night'); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 0), PI, C.frozen(), 'shock')
    ch(S, 'timmy', (-1.5, 0, 2.0), PI - .3, C.idle(t), 'neutral')
    return vignette_dark(done(S), .4)

@shot('s45')
def _(u, t, T):
    k1 = wt('s45', 'clock')
    if t < k1 + .2:
        S = sc(cface(x=0, d=2.6, fov=40, dy=-.75, up=.4), 'night'); tw(S, t, False, True)
        ch(S, 'timmy', (0, 0, 0), 0, dict(point(t), armR=(1.6, .5, 0)), 'worry')
        return vignette_dark(done(S), .4)
    S = sc(K(min(1, (t - k1) / 1.5), ((CLK[0] + 1, 14, CLK[2] + 26), (CLK[0], 15, CLK[2]), 36), ((CLK[0] + .5, 15, CLK[2] + 21), (CLK[0], 15, CLK[2]), 34)), 'night'); tw(S, t, False, True)
    jump = t > wt('s45', 'early')
    world.clocktower(S, CLK, hh=11 if jump else 12, mm=59 if jump else 0)
    img = done(S)
    return bigtext(img, '11:59', t - wt('s45', 'early'), y=.15, fs=170, col=(255, 90, 90), shake=5, rot=-4) if jump else img

@shot('s46')
def _(u, t, T):
    S = sc(K(u, ((1.5, 5.5, 13), (0, 2, -6), 50), ((1, 5, 11), (0, 2.2, -6), 48)), 'night'); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 3), PI, C.frozen(), 'shock')
    pts = chaos_grid(-12, 12, -14, -1, 2.4, 46)
    tk = eout((t - .4) / .5)
    crowd(S, pts, t, 'stare', 'angry', lambda i, x, z: lerp(PI, math.atan2(-x, 3 - z), tk), 46, ref=(0, 4, 9))
    return vignette_dark(done(S), .45)

@shot('s47')
def _(u, t, T):
    S = sc(cface(d=lerp(2.8, 2.0, eout(u)), fov=34), 'night', shake=.02, lt=t); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 0), 0, C.frozen(), 'worry', ex={'open': 1.25})
    sweat(S, (.55, FACE + .3, .5), t)
    return vignette_dark(done(S), .5)

@shot('s48')
def _(u, t, T):
    S = sc(cface(d=2.5, fov=36, up=.4), 'night'); tw(S, t, False, True)
    ch(S, 'otto', (0, 0, 0), 0, C.frozen(), 'oops')
    sweat(S, (.55, FACE + .3, .5), t)
    img = vignette_dark(done(S), .5)
    return bubble(img, t + .15, t + .02, 'banana', cx=.5, cy=.2, size=.62, src=(.5, .45), wig=1)

# ---------------------------------------------------------------- timeline + transitions
TRANS = {'s02': 'flash', 's03': 'whip', 's04': 'zoom', 's05': 'whip', 's06': 'zoom', 's07': 'whipL', 's08': 'zoom', 's09': 'whip',
         's10': 'zoom', 's11': 'zoom', 's12': 'whipL', 's13': 'zoom', 's14': 'whip', 's15': 'zoom', 's16': 'whipL', 's17': 'zoom',
         's18': 'whip', 's19': 'whipL', 's20': 'zoom', 's21': 'zoom', 's23': 'flash', 's24': 'whip', 's25': 'whipL', 's26': 'zoom',
         's27': 'whip', 's28': 'whipL', 's29': 'zoom', 's30': 'flash', 's31': 'zoom', 's32': 'zoom', 's33': 'whip', 's34': 'whipL',
         's35': 'zoom', 's36': 'whip', 's37': 'zoom', 's38': 'flash', 's39': 'whipL', 's40': 'whip', 's41': 'zoom', 's42': 'zoom',
         's44': 'whipL', 's45': 'zoom', 's46': 'flash', 's47': 'zoom', 's48': 'flash'}
TR_LEN = {'whip': .2, 'whipL': .2, 'zoom': .22, 'flash': .25}

ORDER = sorted(SHT.items(), key=lambda x: x[1])
def at(t):
    i = 0
    for j, (n, s) in enumerate(ORDER):
        if s <= t + 1e-6: i = j
    st = ORDER[i][1]; en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    return ORDER[i][0], (t - st), en - st

def frame(t):
    n, lt, T = at(t)
    img = SH[n](min(lt / T, 1.0), lt, T)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
        elif tr == 'flash': img = flash(img, k)
    return img
