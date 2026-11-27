from props import *
from shots_b import street
import shots_a

def room(S, lt, wb_lines=None, wb_t=1.0):
    # floor drawn via ground fn; walls
    S.box(np.array([0, 4, -7], f32), np.array([9, 4, .3], f32), None, '#ffe3b0', r=.1)
    S.box(np.array([-9, 4, 0], f32), np.array([.3, 4, 8], f32), None, '#ffd6a0', r=.1)
    S.box(np.array([9, 4, 0], f32), np.array([.3, 4, 8], f32), None, '#ffd6a0', r=.1)
    S.box(np.array([-5.8, .55, -4], f32), np.array([2.2, .55, 1.4], f32), None, '#4a8fd0', r=.2)   # bed
    S.box(np.array([-5.8, 1.15, -4.6], f32), np.array([2.2, .15, .5], f32), None, '#ffffff', r=.15)
    S.box(np.array([6, 1.3, -5.5], f32), np.array([2.2, .15, 1.1], f32), None, '#8a5a2b', r=.08)  # desk
    for dx in (-1.9, 1.9): S.box(np.array([6 + dx, .65, -5.5], f32), np.array([.15, .65, .9], f32), None, '#8a5a2b', r=.05)
    if wb_lines is not None:
        img = textimg_t(wb_lines, wb_t)
        S.box(np.array([0, 4.6, -6.6], f32), np.array([4.6, 2.5, .15], f32), None, '#ffffff', r=.1, tex=img_tex, tp={'img': img})

def textimg_t(lines, k):
    im = Image.new('RGBA', (640, 360), '#fbfbfb'); d = ImageDraw.Draw(im)
    d.rectangle([4, 4, 635, 355], outline='#9aa4b5', width=12)
    d.text((320, 50), 'MY PERFECT PLAN', font=font(44), fill='#3a7bff', anchor='mm')
    txt = lines[:max(0, int(len(lines) * k + .999))]
    d.text((320, 190), txt, font=font(76 if len(lines) < 10 else 60), fill='#d02020', anchor='mm')
    if k > .95: d.line([110, 262, 530, 262], fill='#d02020', width=10)
    return np.asarray(im.convert('RGBA'), np.float32) / 255.

def roomfloor():
    return plaza_fn('#c88f5a', '#bd8450', '#c88f5a', ext=1000, size=2.0)

def sky_night(S, n=70):
    stars(S, n); moon(S, (-120, 150, -200))

def frozen_crowd(S, lt, x0=-20, x1=20, z0=-12, z1=16, step=2.5, seed=3, birds=False, yaw=math.pi, hp=None):
    pts = grid_pts(x0, x1, z0, z1, step, seed, .35)
    draw_crowd(S, C, pts, lt, 'freeze', seed, expr='deter', birds=birds, yawf=lambda i, x, z: yaw + random.Random(i).uniform(-.2, .2))

def town_all(S):
    town(S)

@shot('s42')
def s42(u, lt, T):
    S = sc(K(u, ((6, 14, 30), (0, 3, -4), 55), ((3, 6, 16), (0, 3, -4), 55)), 'morning')
    town(S, far=False); clouds(S, lt)
    facade(S, -6, -6, 5, 7, '#a6e3b5', rows=2, cols=2)
    Q(S, 'otto', (2, 0, 2), 'walk', lt, 'smile', yaw=.2, sp=.0, lod=0) if False else Q(S, 'otto', (2, 0, 2), 'wave', lt, 'smile', yaw=-.2)
    img = out(S)
    return pill(img, 'DAY 3', lt)

@shot('s43')
def s43(u, lt, T):
    S = sc(K(u, ((0, 3.8, 9), (0, 3.0, -5), 56), ((0, 3.6, 6.8), (0, 3.4, -5), 56)), 'room')
    room(S, lt, wb_lines='')
    Q(S, 'otto', (0, 0, -1), 'think', lt, 'smug', yaw=0)
    S.box(np.array([1.6, 5.4, -1], f32), np.array([.3, .4, .3], f32), None, '#fff3a0', r=.2, emissive=1.0)
    S.box(np.array([1.6, 4.9, -1], f32), np.array([.18, .15, .18], f32), None, '#aaaaaa', r=.05)
    sparkle(S, (1.6, 5.4, -1), lt, 6, .9)
    return out(S, roomfloor(), bloom=.15)

@shot('s44')
def s44(u, lt, T):
    S = sc(K(u, ((0, 4.4, 7.5), (0, 4.4, -6), 50), ((0, 4.5, 4.6), (0, 4.5, -6), 50)), 'room')
    room(S, lt, wb_lines='DO NOTHING', wb_t=min(1, lt / (T * .6)))
    Q(S, 'otto', (-3.8, 0, -3.2), 'point', lt, 'smug', yaw=.5, lod=0)
    return out(S, roomfloor(), bloom=.1)

@shot('s45')
def s45(u, lt, T):
    S = sc(K(u, ((2, 3.4, 8), (0, 3.2, -4), 52), ((.6, 3.3, 5.4), (0, 3.4, -4), 52)), 'room')
    room(S, lt, wb_lines='DO NOTHING', wb_t=1.0)
    Q(S, 'otto', (0, 0, -2), 'think' if u < .6 else 'thumb', lt, 'smug', yaw=0)
    return out(S, roomfloor(), bloom=.1)

@shot('s46')
def s46(u, lt, T):
    a = lerp(-.5, .6, u)
    S = sc(((math.sin(a) * 9, 2.6, math.cos(a) * 9), (0, 2.6, 0), 52), 'noon')
    town(S, far=False)
    Q(S, 'otto', (0, 0, 0), 'freeze', lt, 'deter', yaw=0)
    Q(S, 'judge', (-3.6, 0, -1.5), 'idle', lt, 'neutral', yaw=.8, lod=1)
    return out(S)

@shot('s47')
def s47(u, lt, T):
    i = min(int(u * 3), 2); v = (u * 3) % 1
    if i == 0:
        S = sc(K(v, ((0, 2.0, 8.5), (0, 2.0, 0), 50), ((0, 2.0, 7.2), (0, 2.0, 0), 50)), 'noon')
        town(S, far=False)
        Q(S, 'otto', (0, 0, 0), 'freeze', lt, 'deter', yaw=0)
    elif i == 1:
        S = sc(K(v, ((0, 3.0, 4.6), (0, 2.95, 0), 36), ((0, 3.0, 3.8), (0, 2.95, 0), 36)), 'noon')
        town(S, far=False)
        Q(S, 'otto', (0, 0, 0), 'freeze', lt, dict(open=1.0, brow=-.6, smile=0, mouth=0, mw=.15), yaw=0)
    else:
        S = sc(K(v, ((0, 3.05, 3.4), (0, 3.05, 0), 30), ((0, 3.05, 2.6), (0, 3.05, 0), 30)), 'noon')
        town(S, far=False)
        Q(S, 'otto', (0, 0, 0), 'freeze', lt, dict(open=1.3, big=1.0, brow=-.3, pupil=.5, look=(0, 0)), yaw=0)
    return out(S)

@shot('s48')
def s48(u, lt, T):
    S = sc(K(u, ((0, 2.8, 5), (0, 2.8, 0), 44), ((0, 17, 36), (0, 0, 0), 56)), 'noon')
    town(S); clouds(S, lt)
    Q(S, 'otto', (0, 0, 0), 'freeze', lt, 'deter', yaw=0)
    pts = [p for p in grid_pts(-20, 20, -12, 18, 2.6, 8, .4) if abs(p[0]) > 1.3 or abs(p[1]) > 1.3]
    draw_crowd(S, C, pts, lt, 'freeze', 8, expr='deter', yawf=lambda i, x, z: math.pi + random.Random(i).uniform(-.3, .3) if z < 0 else random.Random(i).uniform(-.3, .3))
    return out(S)

@shot('s49')
def s49(u, lt, T):
    if u < .6:
        v = u / .6
        a = lerp(-.9, .9, v)
        S = sc(((math.sin(a) * 34, 24, math.cos(a) * 34), (0, 0, 0), 56), 'noon')
        town(S); clouds(S, lt)
        frozen_crowd(S, lt, -22, 22, -16, 20, 2.3, 3, yaw=0)
    else:
        v = (u - .6) / .4
        S = sc(K(v, ((-12, 1.5, 22), (0, 2.2, 0), 58), ((6, 1.7, 20), (0, 2.2, 0), 58)), 'noon')
        town(S, far=False)
        frozen_crowd(S, lt, -16, 16, -6, 14, 2.7, 4, yaw=math.pi * 0 + .0)
    return out(S)

@shot('s50')
def s50(u, lt, T):
    k = u
    hh = lerp(9, 12, k)
    S = sc(K(u, ((-30, 5, 4), (-24, 12, -30), 56), ((-22, 6, 2), (-24, 14, -30), 56)), envmix('morning', 'noon', k))
    town(S, far=False); clocktower(S, hh=int(hh), mm=int((hh % 1) * 60))
    frozen_crowd(S, lt, -34, -12, -26, -4, 2.8, 5, yaw=.3)
    return out(S)

@shot('s51')
def s51(u, lt, T):
    S = sc(K(u, ((0, 3.4, 8.5), (0, 3.2, 0), 52), ((0, 3.6, 6.4), (0, 3.3, 0), 52)), 'noon')
    town(S, far=False)
    ks = ['girl', 'otto', 'blond']
    for i, (k, x) in enumerate(zip(ks, (-2.4, 0, 2.4))):
        Q(S, k, (x, 0, 0), 'freeze', lt, 'deter', yaw=0)
        fall = eout((lt - i * .35) / .5)
        y = lerp(8, (1.95 + .42 + .5) * C[k].scale + .62, fall)
        S.box(np.array([x, y, 0], f32), np.array([.16, .13, .2], f32), None, '#8c8c96', r=.1)
        S.box(np.array([x, y + .15, .15], f32), np.array([.09, .09, .09], f32), None, '#8c8c96', r=.08)
        S.box(np.array([x, y + .15, .3], f32), np.array([.04, .03, .07], f32), None, '#ff9a2e', r=.02)
    return out(S)

@shot('s52')
def s52(u, lt, T):
    e = envmix('noon', 'sunset', u * 2) if u < .5 else envmix('sunset', 'night', (u - .5) * 2)
    e['sun'] = (math.cos(u * 3.2 - .2) * .8, max(.25, 1 - u * .8), .2)
    S = sc(K(u, ((0, 16, 34), (0, 1, 0), 56), ((6, 12, 28), (0, 1, 0), 56)), e)
    town(S, far=False)
    frozen_crowd(S, lt, -18, 18, -10, 14, 2.6, 6, yaw=0)
    if u > .6: stars(S, int(60 * (u - .6) / .4))
    return out(S)

@shot('s53')
def s53(u, lt, T):
    S = sc(K(u, ((0, 3.0, 14), (0, 2.6, 0), 56), ((0, 2.8, 8.6), (0, 2.8, 0), 56)), 'night')
    town(S, far=False, windows_lit=4); sky_night(S)
    frozen_crowd(S, lt, -14, 14, -4, 6, 2.8, 8, yaw=0, birds=True)
    Q(S, 'otto', (0, 0, 6), 'freeze', lt, dict(open=1.0, brow=-.6, smile=0, look=(0, 0)), yaw=0)
    return out(S, bloom=.15)

@shot('s54')
def s54(u, lt, T):
    if u < .5:
        v = u / .5
        S = sc(K(v, ((0, 3.6, 10), (0, 3.8, -1), 52), ((0, 3.8, 7.6), (0, 3.9, -1), 52)), 'night')
        town(S, far=False, windows_lit=4); sky_night(S)
        board(S, 'rule', ['IN A TIE:', 'FIRST TO MOVE', '= THE WORST'], (0, 6.4, -3), (3.6, 1.7), px=(640, 300), fs=60, emissive=.3)
        Q(S, 'judge', (0, 0, -1), 'idle', lt, 'neutral', yaw=0, ak=dict(armR=(-1.5, .3)))
    else:
        v = (u - .5) / .5
        S = sc(K(v, ((0, 2.2, 9), (0, 2.6, 0), 40), ((0, 2.6, 6), (0, 2.8, 0), 40)), 'night')
        town(S, far=False, windows_lit=4); sky_night(S)
        for i, x in enumerate([-2.4, 0, 2.4]):
            Q(S, CROWD_KEYS[(i * 2) % 6] if i != 1 else 'otto', (x, 0, 0), 'freeze', lt, dict(open=1.2, big=.8, brow=.5, pupil=.7, look=(math.sin(lt * 5 + i) * 1, 0)), yaw=0)
            for j in range(2):
                y = 4.2 - ((lt * 1.5 + j * .5 + i * .3) % 1.2) * .9
                S.box(np.array([x + (j * 2 - 1) * .85, y, 1], f32), np.array([.06, .1, .05], f32), None, '#6fd0ff', r=.05, emissive=.6)
    return out(S, bloom=.15)

@shot('s55')
def s55(u, lt, T):
    i = 0 if u < .3 else (1 if u < .7 else 2)
    if i == 0:
        S = sc(K(u / .3, ((-26, 7, -20), (-24, 15, -30), 55), ((-26, 12, -18), (-24, 15, -30), 55)), 'night')
        town(S, far=False, windows_lit=4); sky_night(S); clocktower(S, hh=int(lt * 14) % 12, mm=int(lt * 400) % 60)
        img = out(S, bloom=.15)
        return bigtext(img, '12 HOURS LATER', lt, y=.62, fs=70, col=(255, 235, 120))
    elif i == 1:
        S = sc(K((u - .3) / .4, ((0, 2.4, 6), (0, 2.1, 0), 44), ((0, 2.2, 4.2), (0, 2.2, 0), 44)), 'night')
        town(S, far=False, windows_lit=4); sky_night(S)
        Q(S, 'otto', (0, 0, 0), 'freeze', lt, dict(open=.9, brow=-.1, smile=-.4, look=(0, -1)), yaw=0, hop=.05 * abs(math.sin(lt * 9)))
        S.box(np.array([-.15, 1.55, .32], f32), np.array([.1 + .06 * abs(math.sin(lt * 9)), .1 + .06 * abs(math.sin(lt * 9)), .08], f32), None, '#ff4a6b', r=.1, emissive=.8)
    else:
        S = sc(K((u - .7) / .3, ((0, 3.0, 4.0), (0, 3.0, 0), 34), ((0, 3.0, 3.2), (0, 3.0, 0), 34)), 'night')
        town(S, far=False, windows_lit=4); sky_night(S)
        Q(S, 'otto', (0, 0, 0), 'freeze', lt, dict(open=.35, brow=-.6, smile=-1, mouth=0), yaw=0)
    return out(S, bloom=.15)

@shot('s56')
def s56(u, lt, T):
    S = sc(((0, 3.0, 5.2 - eout(lt / .1) * .8), (0, 3.0, 0), 42), 'night', shake=.18, lt=lt)
    town(S, far=False, windows_lit=4); sky_night(S)
    Q(S, 'otto', (0, 0, 0), 'shock', lt, dict(open=1.3, big=1.0, brow=.9, mouth=.5, pupil=.7), yaw=0, hop=.4 * max(0, 1 - lt * 3), lean=-.1)
    img = out(S, bloom=.15)
    return bigtext(img, 'HIC!', lt, y=.3, fs=240, col=(255, 90, 90), shake=10, rot=-8)

@shot('s57')
def s57(u, lt, T):
    S = sc(K(u, ((0, 2.6, 4.4), (0, 2.5, 0), 34), ((0, 2.6, 3.8), (0, 2.5, 0), 34)), 'night')
    town(S, far=False, windows_lit=4); sky_night(S)
    Q(S, 'otto', (0, 0, 0), 'freeze', lt, dict(open=1.1, brow=.8, mouth=.3, mw=.1, blush=1, pupil=.8, big=.4), yaw=0)
    img = out(S, bloom=.12)
    return bigtext(img, 'hic', lt, y=.25, fs=90, col=(255, 255, 255), rot=6)

@shot('s58')
def s58(u, lt, T):
    S = sc(K(u, ((0, 3.2, 8), (0, 2.8, 0), 50), ((0, 3.2, 5.6), (0, 2.8, 0), 50)), 'night')
    town(S, far=False, windows_lit=4); sky_night(S)
    Q(S, 'otto', (0, 0, 0), 'freeze', lt, 'oops', yaw=0)
    pts = [(x, z) for x, z in grid_pts(-12, 12, -9, -2, 2.4, 3, .3)]
    def head_for(i, x, z):
        k = ease((lt - .08 * abs(x) * .1 - (z + 9) * .05) / .35)
        return dict(head=(math.atan2(-x, 8 - z) * 0 + (0 if False else 0.0), 0, 0))
    draw_crowd(S, C, pts, lt, 'freeze', 3, expr='shock', yawf=lambda i, x, z: math.pi - (-math.atan2(x, z) * 0) if False else (math.pi * 0 + ease((lt - abs(x) * .03) / .5) * 0 + (math.atan2(0 - x, 0 - z) * ease((lt - abs(x) * .03 - 0.2) / .6)) + math.pi * (1 - ease((lt - abs(x) * .03 - 0.2) / .6)) if False else lerp(math.pi, math.atan2(-x, 3 - z) + 0.0, ease((lt - abs(x) * .03) / .6))))
    return out(S, bloom=.1)

@shot('s59')
def s59(u, lt, T):
    S = sc(K(u, ((1.8, 3.4, 5), (0, 3.2, 0), 42), ((.8, 3.4, 3.6), (0, 3.3, 0), 42)), 'night', shake=.05, lt=lt)
    town(S, far=False, windows_lit=4); sky_night(S)
    Q(S, 'judge', (0, 0, 0), 'point', lt, dict(open=1.2, big=.6, brow=-1.0, mouth=1.0, mw=.34), yaw=.4, ak=dict(armR=(-1.55, 0)))
    img = out(S, bloom=.1)
    return bigtext(img, 'OTTO MOVED FIRST!', max(0, lt - .2), y=.8, fs=52, col=(255, 255, 255), rot=-3)

@shot('s60')
def s60(u, lt, T):
    S = sc(K(u, ((0, 2.0, 9), (0, 3.0, 0), 54), ((0, 3.2, 6.4), (0, 3.2, 0), 52)), 'sunset', lt=lt, shake=.12 if lt < .5 else 0)
    fall = eout((lt - .5) / .4)
    Q(S, 'otto', (0, 0, 0), 'shock', lt, 'oops', yaw=0, crown=fall >= 1, cape=fall >= 1)
    if 0 < fall < 1:
        y = lerp(9, 3.6, fall)
        S.box(np.array([0, y, 0], f32), np.array([.32, .1, .3], f32), None, '#ffd23f', r=.05, emissive=.4)
    Q(S, 'judge', (-3.6, 0, .5), 'idle', lt, 'angry', yaw=.7, prop='gavel', ak=dict(armR=(-1.9 + 1.3 * abs(math.sin(lt * 7)), .1)))
    if lt > .5: confetti(S, (0, 0, 0), lt - .5, 60, 4, 8, 12)
    img = out(S, bloom=.15)
    return bigtext(img, 'OTTO IS THE WORST!', lt, y=.14, fs=50, col=(255, 90, 90), rot=-3)

@shot('s61')
def s61(u, lt, T):
    S = sc(K(u, ((0, 3.5, 9), (0, 4.4, 0), 54), ((0, 14, 26), (0, 2, -2), 56)), 'sunset', lt=lt)
    town(S, far=False); clouds(S, lt)
    podium(S, (0, 0, 0), 2.6, 1.4)
    Q(S, 'otto', (0, 1.4, 0), 'freeze', lt, 'oops', yaw=0, crown=True, cape=True)
    pts = [p for p in grid_pts(-18, 18, 6, 20, 2.6, 9, .3)]
    draw_crowd(S, C, pts, lt, 'freeze', 9, expr='deter', yawf=lambda i, x, z: math.pi)
    sparkle(S, (0, 4.5, 0), lt, 8, 2.2)
    return out(S, bloom=.15)

@shot('s62')
def s62(u, lt, T):
    S = sc(K(u, ((0, 3.0, 7.0), (0, 2.9, 0), 40), ((0, 3.0, 5.6), (0, 2.9, 0), 40)), 'sunset', lt=lt)
    Q(S, 'otto', (0, 0, 0), 'freeze', lt, dict(open=1.1, big=.5, brow=.9, mouth=.1, smile=1.0, blush=1, pupil=1.0), yaw=0, crown=True, cape=True)
    sparkle(S, (0, 3.4, .5), lt, 10, 1.6); clouds(S, lt)
    return out(S, bloom=.25)

@shot('s63')
def s63(u, lt, T):
    i = 0 if u < .35 else (1 if u < .7 else 2)
    if i == 0:
        S = sc(K(u / .35, ((-20, 22, 30), (0, 0, 0), 56), ((-8, 14, 26), (0, 1, 0), 56)), 'sunset', lt=lt)
        town(S); frozen_crowd(S, lt, -18, 18, -8, 18, 2.5, 3, yaw=0, birds=True)
        podium(S, (0, 0, -9), 2.6, 1.4)
        Q(S, 'otto', (0, 1.4, -9), 'freeze', lt, 'oops', yaw=0, crown=True, cape=True)
    elif i == 1:
        S = sc(K((u - .35) / .35, ((0, 1.9, 8), (0, 2.6, 0), 40), ((0, 2.2, 5.4), (0, 2.6, 0), 40)), 'sunset', lt=lt)
        town(S, far=False)
        for k_, x in enumerate([-2.4, 0, 2.4]):
            Q(S, CROWD_KEYS[(k_ * 2) % 6], (x, 0, 0), 'freeze', lt, dict(open=1.1, big=.5, brow=.7, pupil=.7, look=(0, 0)), yaw=0)
            y = 4.2 - ((lt * 1.2 + k_ * .4) % 1.2) * .9
            S.box(np.array([x + .85, y, 1], f32), np.array([.06, .1, .05], f32), None, '#6fd0ff', r=.05, emissive=.6)
    else:
        S = sc(K((u - .7) / .3, ((0, 3.6, 6.5), (0, 3.4, 0), 40), ((0, 3.6, 4.5), (0, 3.5, 0), 40)), 'sunset', lt=lt)
        podium(S, (0, 0, 0), 2.6, 1.4)
        Q(S, 'otto', (0, 1.4, 0), 'freeze', lt, dict(open=1.0, brow=-.3, mouth=.2, smile=0, look=(0, 0)), yaw=0, crown=True, cape=True)
        scroll(S, (2.3, 4.2, 0), '...', .9)
        clouds(S, lt)
    return out(S, bloom=.12)

@shot('s64')
def s64(u, lt, T):
    S = sc(K(u, ((0, 3.2, 6.6), (0, 3.2, 0), 42), ((0, 3.2, 5.0), (0, 3.3, 0), 42)), 'sunset', lt=lt)
    podium(S, (0, 0, 0), 2.6, 1.4)
    k = math.sin(min(1, u * 1.3) * math.pi * .5)
    Q(S, 'otto', (0, 1.4, 0), 'freeze', lt, dict(open=.4, brow=.4, mouth=.0, smile=0), yaw=0, crown=True, cape=True, lean=-.18 * k, head=(0, -.4 * k, 0))
    clouds(S, lt)
    return out(S, bloom=.12)

@shot('s65')
def s65(u, lt, T):
    S = sc(K(u, ((0, 2.4, 12), (0, 4.4, 0), 52), ((0, 3.4, 8.5), (0, 4.6, 0), 52)), 'sunset', lt=lt)
    town(S, far=False); clouds(S, lt)
    podium(S, (0, 0, 0), 2.6, 1.4)
    Q(S, 'otto', (0, 1.4, 0), 'cheer', lt, 'laugh', yaw=0, crown=True, cape=True)
    pts = grid_pts(-14, 14, 6, 14, 2.7, 9, .3)
    draw_crowd(S, C, pts, lt, 'freeze', 9, expr='deter', yawf=lambda i, x, z: math.pi)
    sparkle(S, (0, 4.8, 0), lt, 10, 2.4)
    img = out(S, bloom=.15)
    return pill(img, 'LAW OF THE DAY', lt)

@shot('s66')
def s66(u, lt, T):
    i = 0 if u < .4 else (1 if u < .75 else 2)
    kinds = ['flop', 'cry', 'stretch', 'cheer', 'dance']
    def an(i_):
        k = kinds[i_ % 5]; return (k, dict(lie=-1.5) if k == 'flop' else {})
    ex_ = lambda i_, x, z, t: dict(p=(x, .3, z)) if i_ % 5 == 0 else {}
    if i == 0:
        v = u / .4
        S = sc(K(v, ((0, 22, 28), (0, 0, 2), 58), ((12, 14, 18), (0, 0, 2), 58)), 'sunset', lt=lt)
        town(S)
        pts = grid_pts(-18, 18, -8, 16, 2.4, 3, .35)
        draw_crowd(S, C, pts, lt, an, 3, expr='laugh', yawf=lambda i_, x, z: random.Random(i_).uniform(-3, 3), extra=ex_)
        confetti(S, (0, 0, 4), lt, 90, 16, 12, 2)
    elif i == 1:
        v = (u - .4) / .35
        S = sc(K(v, ((-9, 2.6, 11), (0, 1.6, 0), 56), ((9, 2.8, 10), (0, 1.6, 0), 56)), 'sunset', lt=lt)
        town(S, far=False)
        pts = grid_pts(-10, 10, -4, 6, 2.3, 7, .35)
        draw_crowd(S, C, pts, lt, an, 7, expr='cry', yawf=lambda i_, x, z: random.Random(i_).uniform(-.8, .8), extra=ex_)
        confetti(S, (0, 0, 0), lt, 60, 10, 10, 3)
    else:
        v = (u - .75) / .25
        S = sc(K(v, ((0, 3, 7.5), (0, 2.4, 0), 46), ((0, 3, 5.8), (0, 2.6, 0), 46)), 'sunset', lt=lt)
        town(S, far=False)
        Q(S, 'ginger', (-2.4, 0, 0), 'stretch', lt, 'laugh', yaw=.2)
        Q(S, 'girl', (0, 0, 0), 'cry', lt, 'cry', yaw=0)
        Q(S, 'blond', (2.4, 0, 0), 'cheer', lt, 'laugh', yaw=-.2)
        confetti(S, (0, 0, 0), lt, 60, 5, 8, 7)
    return out(S, bloom=.15)

@shot('s67')
def s67(u, lt, T):
    S = sc(K(u, ((0, 2.4, 9), (0, 3.8, 0), 50), ((0, 3.4, 6.2), (0, 4.0, 0), 50)), 'sunset', lt=lt)
    town(S, far=False); clouds(S, lt)
    podium(S, (0, 0, 0), 2.6, 1.4)
    Q(S, 'otto', (0, 1.4, 0), 'idle', lt, 'laugh', yaw=0, crown=True, cape=True, ak=dict(hop=.05 * abs(math.sin(lt * 3))))
    for i, x in enumerate([-7, -4.5, 4.5, 7]):
        Q(S, CROWD_KEYS[(i + 1) % 6], (x, 0, 1), 'cheer', lt, 'laugh', ph=i, yaw=0, lod=1)
    confetti(S, (0, 0, 0), lt, 70, 8, 10, 14); sparkle(S, (0, 4.8, 0), lt, 10, 2.4)
    img = out(S, bloom=.18)
    T_ = T
    if lt > T_ - 2.2:
        k = eout((lt - (T_ - 2.2)) / .4)
        ov = img.astype(np.float32) * (1 - .45 * k)
        img = np.clip(ov, 0, 255).astype(np.uint8)
        img = bigtext(img, 'THE WORST', lt - (T_ - 2.2), y=.36, fs=96, col=(255, 235, 60), rot=-4)
        img = bigtext(img, 'HICCUP', lt - (T_ - 2.0), y=.5, fs=110, col=(255, 90, 90), rot=-4)
        img = bigtext(img, 'IN HISTORY', lt - (T_ - 1.8), y=.64, fs=84, col=(255, 235, 60), rot=-4)
    return img
