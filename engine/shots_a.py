from rend import *
import random

def crowd_back(S, lt, x0=-22, x1=22, z0=-8, z1=24, step=2.3, seed=3, anim='idle', yaw=math.pi, **kw):
    pts = grid_pts(x0, x1, z0, z1, step, seed)
    draw_crowd(S, C, pts, lt, anim, seed, yawf=lambda i, x, z: yaw + random.Random(i).uniform(-.25, .25), **kw)

@shot('s01')
def s01(u, lt, T):
    S = sc(K(u, ((0, 36, 44), (0, 5, -14), 55), ((0, 11, 28), (0, 6.5, -14), 55)), 'day')
    town(S); clouds(S, lt); sign(S); clocktower(S)
    crowd_back(S, lt, step=2.4)
    return out(S)

@shot('s02')
def s02(u, lt, T):
    S = sc(K(u, ((0, 2.6, 8.2), (0, 1.8, 0), 56), ((0, 2.4, 6.4), (0, 1.8, 0), 56)), 'day')
    Q(S, 'kid', (-2.6, .32, 0), 'flop', lt, 'dead', yaw=0.0, lie=-1.5)
    Q(S, 'ginger', (0, 0, 0), 'tripfall', lt * .9 + .3, 'oops', yaw=0.2)
    Q(S, 'blond', (2.7, 0, 0), 'sleepstand', lt, 'sleep', yaw=-.2)
    for i, (x, z, k) in enumerate([(-6, -5, 'girl'), (6, -6, 'black'), (-1, -8, 'red')]):
        Q(S, k, (x, 0, z), 'idle', lt, 'laugh', ph=i, yaw=.2 * (i - 1), lod=1)
    return out(S)

@shot('s03')
def s03(u, lt, T):
    S = sc(K(u, ((0, 1.0, 8.5), (0, 3.2, 0), 52), ((0, 1.5, 5.6), (0, 3.3, 0), 50)), 'sunset', lt=lt)
    fall = eout(lt / .45)
    po = Q(S, 'red', (0, 0, 0), 'cheer', lt, 'smug', yaw=0, crown=fall >= 1, cape=True)
    if fall < 1:
        y = lerp(9, 3.2, fall)
        S.box(np.array([0, y, 0], f32), np.array([.32, .1, .3], f32), None, '#ffd23f', r=.05, emissive=.3)
        for dx in (-.24, 0, .24): S.box(np.array([dx, y + .16, 0], f32), np.array([.07, .1, .07], f32), None, '#ffd23f', r=.03, emissive=.3)
    sparkle(S, (0, 3.2, 0), lt, 8, 1.6); confetti(S, (0, 0, 0), lt, 50, 4, 8)
    clouds(S, lt)
    for i, (x, z) in enumerate([(-4, -4), (4, -4), (-7, -9), (7, -9)]):
        Q(S, CROWD_KEYS[i], (x, 0, z), 'cheer', lt, 'laugh', ph=i)
    return out(S, bloom=.15)

@shot('s04')
def s04(u, lt, T):
    S = sc(K(u, ((-18, 2.5, -10), (-24, 2.0, -28), 55), ((-22, 4.5, -17), (-24, 15.5, -30), 55)), 'morning')
    town(S, far=False); clocktower(S, hh=8, mm=0)
    ringing = math.sin(lt * 14)
    Q(S, 'judge', (-23, 0, -24), 'idle', lt, 'neutral', yaw=0.3, prop='bell', ak=dict(armR=(-1.9 + .5 * ringing, .1)))
    for i in range(8):
        Q(S, CROWD_KEYS[i % 6], (-12 + i * 1.6, 0, -16 + (i % 3)), 'idle', lt, 'neutral', ph=i, yaw=-.4, lod=1)
    clouds(S, lt)
    return out(S)

@shot('s05')
def s05(u, lt, T):
    S = sc(K(u, ((0, 42, 34), (0, 0, 2), 56), ((16, 26, 24), (0, 0, 3), 56)), 'day')
    town(S); clouds(S, lt, 40)
    pts = grid_pts(-22, 22, -12, 18, 2.0, 11, .5)
    draw_crowd(S, C, pts, lt, 'idle', 11, yawf=lambda i, x, z: random.Random(i).uniform(-3, 3))
    return out(S)

@shot('s06')
def s06(u, lt, T):
    S = sc(K(u, ((0, 3.2, 34), (0, 5, 0), 56), ((0, 4, 22), (0, 5.5, 0), 56)), 'morning')
    town(S, far=False)
    img = getimg('daily', lambda: textimg(['DAILY', 'CONTEST'], (640, 256), '#3a7bff', '#ffffff', '#ffd23f', 100))
    for dx in (-6, 6): S.box(np.array([dx, 4, 0], f32), np.array([.7, 4, .7], f32), None, '#ffd23f', r=.3)
    S.box(np.array([0, 9, 0], f32), np.array([7.2, 1.8, .6], f32), None, '#3a7bff', r=.3, tex=img_tex, tp={'img': img}, rim=.2)
    pts = []
    for r_ in range(5):
        for c_ in range(-4, 5):
            pts.append((c_ * 1.35 + (r_ % 2) * .6, 2 + r_ * 2.4 - lt * 2.5 + 4))
    pts = [p for p in pts if p[1] > -3]
    draw_crowd(S, C, pts, lt, 'walk', 5, yawf=lambda i, x, z: math.pi + .1 * math.sin(i))
    return out(S)

@shot('s07')
def s07(u, lt, T):
    x0 = -4 + lt * 11
    S = sc(((x0 - 8, 2.0, 9), (x0 + 2, 1.5, 0), 58), 'day', shake=.05, lt=lt)
    town(S, far=False)
    for i in range(6):
        Q(S, CROWD_KEYS[i], (x0 + [0, -1.6, 1.3, -3, 2.6, -.3][i], 0, [1.5, -1, 3, 2.5, -2, -3.5][i]), 'run', lt, 'deter', ph=i, yaw=math.pi / 2)
    return out(S, plaza_fn(size=2.0))

@shot('s08')
def s08(u, lt, T):
    S = sc(K(u, ((0, 3.2, 12), (0, 3.6, 0), 56), ((0, 3.4, 9), (0, 3.6, 0), 56)), 'day')
    img = getimg('qm', lambda: textimg(['?'], (512, 384), '#ffffff', '#3a7bff', '#3a7bff', 280))
    S.box(np.array([0, 6.2, -3], f32), np.array([5.2, 3.4, .4], f32), None, '#fffdf5', r=.3, tex=img_tex, tp={'img': img})
    for i, x in enumerate([-3.4, 0, 3.4]):
        Q(S, ['blond', 'black', 'girl'][i], (x, 0, 0), 'hands_up', lt, 'worry', ph=i, yaw=0)
    return out(S, plaza_fn('#dfe8ff', '#cfd9f5'))

@shot('s09')
def s09(u, lt, T):
    a = lerp(.4, 1.4, u)
    S = sc(((math.sin(a) * 13, 3.6, math.cos(a) * 13), (0, 2.4, 0), 58), 'stage', fog=0)
    Q(S, 'ginger', (-1.5, .0, 0), 'dance', lt, 'laugh', yaw=.4)
    Q(S, 'blond', (1.5, 0, 0), 'dance', lt, 'happy', ph=1.5, yaw=-.4)
    for i in range(16):
        ang = i / 16 * 2 * math.pi
        Q(S, CROWD_KEYS[i % 6], (math.cos(ang) * 6.2, 0, math.sin(ang) * 6.2), 'cheer', lt, 'happy', ph=i, yaw=-ang + math.pi / 2 + math.pi / 2 * 0 + 1.57 * 0 + 3.14159 / 2 * 0 + (math.pi / 2 - ang) * 0 + 0 - 3.14159 + 4.712 - 1.5708 + 0, lod=1)
    for i, col in enumerate(['#ff4aa8', '#4aa8ff', '#ffe34a', '#4aff9a']):
        x = math.cos(i * 1.57 + lt) * 5; z = math.sin(i * 1.57 + lt) * 5
        S.box(np.array([x, 6, z], f32), np.array([.25, 6, .25], f32), None, col, r=.1, emissive=.9)
    return out(S, checker_fn('#ff5fa8', '#5fd0ff', 1.6), bloom=.2)

@shot('s10')
def s10(u, lt, T):
    x = lerp(-14, 14, u)
    S = sc(((x, 3.4, 24), (x * .9, 2.2, 0), 58), 'day', shake=.03, lt=lt)
    town(S, far=False)
    pts = grid_pts(-22, 22, -6, 10, 3.4, 21, .8)
    kinds = ['dance', 'run', 'think', 'cheer', 'wave', 'cheer', 'shrug']
    draw_crowd(S, C, pts, lt, lambda i: (kinds[i % 7], {}), 21, yawf=lambda i, x, z: random.Random(i).uniform(-.5, .5), expr='happy')
    return out(S)

@shot('s11')
def s11(u, lt, T):
    S = sc(K(u, ((5, 1.2, 11), (0, 1.3, 0), 56), ((2.5, 1.0, 8), (0, 1.2, 0), 56)), 'day')
    img = getimg('fin', lambda: textimg(['FINISH'], (640, 160), '#ffffff', '#111111', '#111111', 100))
    for dx in (-8, 8): S.box(np.array([dx, 3, -1], f32), np.array([.4, 3, .4], f32), None, '#ffffff', r=.2)
    S.box(np.array([0, 6.2, -1], f32), np.array([8.4, 1.0, .3], f32), None, '#ffffff', r=.2, tex=img_tex, tp={'img': img})
    for i in range(4):
        Q(S, CROWD_KEYS[i], (-5 + i * 3.1, 0, -4 - (i % 2) * 2), 'cheer', lt, 'laugh', ph=i, yaw=0)
    Q(S, 'girl', (0, .3, 2 - eout(lt / 1.2) * 0), 'flop', lt, 'dead', yaw=0, lie=-1.5)
    for i in range(3):
        Q(S, CROWD_KEYS[(i + 3) % 6], (-9 + i * 6 + lt * 3, 0, 1 - i * 1.6), 'runslow', lt, 'deter', ph=i, yaw=1.0, lod=1)
    return out(S)

@shot('s12')
def s12(u, lt, T):
    a = lerp(-.7, .7, u)
    S = sc(((math.sin(a) * 9, 3.0 + u, math.cos(a) * 9), (0, 5.2, 0), 50), 'sunset', lt=lt)
    S.box(np.array([0, 1.3, 0], f32), np.array([2.4, 1.3, 2.4], f32), None, '#ffd23f', r=.3, rim=.3)
    fall = eout((lt - .1) / .5)
    Q(S, 'girl', (0, 2.6, 0), 'cheer', lt, 'happy', yaw=0, crown=fall >= 1, cape=True)
    if fall < 1:
        y = lerp(14, 6.6, fall)
        S.box(np.array([0, y, 0], f32), np.array([.32, .1, .3], f32), None, '#ffd23f', r=.05, emissive=.4)
    img = getimg('h24', lambda: textimg(['24', 'HOURS'], (320, 320), '#101030', '#ffd23f', '#ffd23f', 110))
    S.box(np.array([-5, 4.5, 0], f32), np.array([1.8, 1.8, .3], f32), None, '#101030', r=.2, tex=img_tex, tp={'img': img}, emissive=.4)
    sparkle(S, (0, 6, 0), lt, 10, 2.2); confetti(S, (0, 0, 0), lt, 70, 7, 10, 3)
    for i in range(10):
        ang = i / 10 * 6.28; Q(S, CROWD_KEYS[i % 6], (math.cos(ang) * 8, 0, math.sin(ang) * 8 - 1), 'cheer', lt, 'happy', ph=i, yaw=-ang + 4.71, lod=1)
    return out(S, bloom=.2)

@shot('s13')
def s13(u, lt, T):
    S = sc(K(u, ((0, 4.8, 11), (0, 4.8, 0), 52), ((0, 5.2, 8.4), (0, 4.8, 0), 52)), 'sunset', lt=lt)
    S.box(np.array([0, 1.3, 0], f32), np.array([3.4, 1.3, 3], f32), None, '#ffd23f', r=.3)
    k = eout(lt / .6)
    Q(S, 'girl', (-1.8, 2.6, 0), 'idle', lt, 'smug', yaw=.35, crown=True, cape=True, ak=dict(armR=(-1.2, .2)))
    scroll(S, (1.5, 4.7, 1), 'LAW', 1.2 * k + .01)
    sparkle(S, (1.5, 5, 1), lt, 6, 2.2)
    return out(S, bloom=.15)

@shot('s14')
def s14(u, lt, T):
    S = sc(K(u, ((0, 1.1, 19), (0, 5.2, 0), 62), ((0, 1.5, 15.5), (0, 5.4, 0), 62)), 'sunset', lt=lt)
    S.box(np.array([0, 1.8, 0], f32), np.array([3, 1.8, 3], f32), None, '#ffd23f', r=.3)
    Q(S, 'girl', (0, 3.6, 0), 'point', lt, 'smug', yaw=0, crown=True, cape=True, ak=dict(lean=-.1))
    for i in range(14):
        x = -7 + (i % 7) * 2.3; z = 7.5 + (i // 7) * 2.2
        Q(S, CROWD_KEYS[i % 6], (x, 0, z), 'idle', lt, 'shock', ph=i, yaw=math.pi, lod=1)
    return out(S, bloom=.1)

@shot('s15')
def s15(u, lt, T):
    S = sc(K(u, ((0, 3.4, 5.4), (0, 2.9, 0), 38), ((0, 3.2, 4.4), (0, 2.9, 0), 38)), 'day')
    town(S, far=False)
    Q(S, 'otto', (0, 0, 0), 'thumb', lt, 'smug', yaw=0)
    return out(S)

@shot('s16')
def s16(u, lt, T):
    k = ease(u)
    S = sc(((0, 3.2, lerp(3.6, 6.8, k)), (0, 2.9, 0), lerp(40, 20, k)), 'day', shake=.04 * k, lt=lt)
    town(S, far=False)
    e = ex('shock'); 
    Q(S, 'otto', (0, 0, 0), 'shock', lt, e, yaw=0)
    for i in range(3):
        y = 4.2 - ((lt * 2 + i * .4) % 1.2) * 1.0
        S.box(np.array([-.75 - i * .1, y, 1.1], f32), np.array([.06, .1, .05], f32), None, '#6fd0ff', r=.05, emissive=.6)
    return out(S)

@shot('s17')
def s17(u, lt, T):
    if u < .5:
        v = u / .5
        S = sc(K(v, ((-10, 2.5, 15), (0, 1.5, 0), 58), ((0, 2.5, 12), (0, 1.5, 0), 58)), 'day')
        town(S, far=False)
        pts = grid_pts(-9, 9, -4, 7, 2.6, 31, .6)
        kinds = ['tripfall', 'flop', 'tripfall', 'sleepstand', 'dance']
        def an(i):
            k = kinds[i % 5]; return (k, dict(lie=-1.5) if k == 'flop' else {})
        draw_crowd(S, C, pts, lt, an, 31, expr='oops', yawf=lambda i, x, z: random.Random(i).uniform(-.5, .5),
                   extra=lambda i, x, z, t: dict(p=(x, .3, z)) if i % 5 == 1 else {})
    else:
        v = (u - .5) / .5
        S = sc(K(v, ((0, 16, 18), (0, 0, 2), 58), ((10, 12, 10), (0, 0, 2), 58)), 'day')
        town(S)
        pts = grid_pts(-14, 14, -6, 14, 2.4, 33, .5)
        def an(i):
            k = ['flop', 'tripfall', 'flop', 'sleepstand'][i % 4]; return (k, dict(lie=-1.5) if k == 'flop' else {})
        draw_crowd(S, C, pts, lt, an, 33, expr='dead', yawf=lambda i, x, z: random.Random(i).uniform(-3, 3),
                   extra=lambda i, x, z, t: dict(p=(x, .3, z)) if i % 4 in (0, 2) else {})
    return out(S)
