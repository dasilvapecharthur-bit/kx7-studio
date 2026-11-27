from props import *
import shots_a

def street(S, lt, row_color=None, windows=True, z=-10, colors=None):
    cols = colors or ['#f7a8c4', '#ffd36b', '#8fd0ff', '#a6e3b5', '#ffb07a']
    for i, x in enumerate(range(-24, 25, 12)):
        facade(S, x, z, 5.6, 8 + (i % 3) * 2, cols[i % 5], rows=2 + (i % 2) * 0, cols=3)

@shot('s18')
def s18(u, lt, T):
    S = sc(K(u, ((0, 2.7, 9), (0, 2.5, 0), 48), ((0, 2.8, 6.8), (0, 2.6, 0), 48)), 'day')
    town(S, far=False)
    Q(S, 'otto', (0, 0, 0), 'wave', lt, 'happy', yaw=0)
    crowd_front(S, lt, -16, 16, -10, -3, 4, 7, 'idle', lod=1)
    return out(S)

@shot('s19')
def s19(u, lt, T):
    S = sc(K(u, ((3.6, 3.0, 9.5), (-1.5, 3.0, -8), 56), ((2.6, 2.9, 7.5), (-1.5, 3.2, -8), 56)), 'sunset', lt=lt)
    podium(S, (-2, 0, -9), 2.2, 1.4)
    Q(S, 'girl', (-2, 1.4, -9), 'cheer', lt, 'happy', yaw=0, crown=True, cape=True, lod=1)
    confetti(S, (-2, 0, -9), lt, 40, 5, 8, 5)
    Q(S, 'otto', (0, 0, 1.5), 'idle', lt, 'cry', yaw=2.7, ak=dict(head=(.0, .35, 0)))
    clouds(S, lt)
    return out(S)

@shot('s20')
def s20(u, lt, T):
    S = sc(K(u, ((0, 3.0, 4.6), (0, 2.9, 0), 38), ((0, 3.0, 3.8), (0, 2.9, 0), 38)), 'day')
    town(S, far=False)
    Q(S, 'otto', (0, 0, 0), 'idle', lt, 'cry', yaw=0, ak=dict(head=(math.sin(lt * 7) * .35, .15, 0)))
    return out(S)

@shot('s21')
def s21(u, lt, T):
    if u < .5:
        v = u / .5
        S = sc(K(v, ((-5, 2.5, 9), (0, 1.8, 0), 56), ((5, 2.5, 9), (0, 1.8, 0), 56)), 'day')
        town(S, far=False)
        k = (lt % 1.2) / 1.2
        Q(S, 'otto', (0, 0, 0), 'tripfall', lt, 'smug' if k < .4 else 'oops', yaw=.3)
        crowd_front(S, lt, -12, 12, -6, -2, 3.2, 3, 'cheer', expr='laugh', lod=1)
    else:
        v = (u - .5) / .5
        S = sc(K(v, ((0, 2.2, 7), (0, 2.2, 0), 52), ((0, 2.4, 5), (0, 2.6, 0), 52)), 'day')
        town(S, far=False)
        k = ease(min(1, lt / 2.0))
        Q(S, 'otto', (0, 0, 0), 'tripfall', lt, 'worry', yaw=.2)
        banana(S, (1.6, .25, 1), .3)
        for i in range(5):
            Q(S, CROWD_KEYS[i], (-7 + i * 3.4, 0, -4), 'cheer', lt, 'happy', ph=i, lod=1)
    return out(S)

@shot('s22')
def s22(u, lt, T):
    S = sc(K(u, ((0, 2.4, 12), (0, 4.0, 0), 54), ((0, 3.6, 8.5), (0, 4.2, 0), 54)), 'sunset', lt=lt)
    po = Q(S, 'otto', (0, 0, 0), 'cheer', lt, 'shock', yaw=0, ak=dict(armL=(-2.8, .3), armR=(-2.8, .3)))
    trophy(S, (0, 6.0, .3), 1.0)
    confetti(S, (0, 0, 0), lt, 80, 6, 9, 9); sparkle(S, (0, 4, 1), lt, 10, 2.4)
    for i in range(8):
        a = (i / 8) * math.pi + .1
        Q(S, CROWD_KEYS[i % 6], (math.cos(a) * 6 - 0, 0, -math.sin(a) * 4 - 2), 'cheer', lt, 'happy', ph=i, lod=1)
    return out(S, bloom=.15)

@shot('s23')
def s23(u, lt, T):
    S = sc(K(u, ((0, 22, 38), (0, 3, 0), 55), ((0, 9, 26), (0, 4, -6), 55)), 'morning')
    town(S); clouds(S, lt)
    crowd_back(S, lt) if False else None
    shots_a.crowd_back(S, lt, -20, 20, -2, 22, 3.0, 9, 'walk', yaw=math.pi)
    img = out(S)
    return pill(img, 'DAY 1', lt)

@shot('s24')
def s24(u, lt, T):
    S = sc(K(u, ((-9, 1.8, 9), (0, 1.8, 0), 56), ((-4, 1.6, 7), (1, 1.8, 0), 56)), 'morning')
    street(S, lt)
    for i in range(6):
        Q(S, CROWD_KEYS[i], (-4.5 + i * 1.9, 0, 0 - (i % 2) * .8), 'idle', lt, 'deter', ph=i, yaw=math.pi / 2 * 0 + .5, lean=.35, ak=dict(armL=(-.6, .2), armR=(.5, .2), legL=.5, legR=-.4))
    Q(S, 'judge', (3.5, 0, -2), 'idle', lt, 'neutral', yaw=.4, prop='bell', ak=dict(armR=(-2.0 + .5 * math.sin(lt * 10), .1)))
    return out(S, lane_fn())

@shot('s25')
def s25(u, lt, T):
    if u < .45:
        v = u / .45
        S = sc(K(v, ((-26, 26, 12), (0, 0, 0), 55), ((-6, 14, 16), (6, 0, 0), 55)), 'morning')
        street(S, lt, z=-14)
        for r_ in range(10):
            for c_ in range(5):
                pass
        pts = [(-26 + c_ * 2.2 - lt * .5, -6 + r_ * 2.2) for c_ in range(22) for r_ in range(8)]
        draw_crowd(S, C, pts, lt, 'runslow', 12, yawf=lambda i, x, z: -math.pi / 2 + .0)
        return out(S, lane_fn())
    else:
        v = (u - .45) / .55
        S = sc(K(v, ((-12, 1.5, 9), (-1, 1.7, 0), 54), ((-3, 1.6, 7), (3, 1.9, 0), 54)), 'morning')
        street(S, lt)
        for i in range(8):
            x = 6 - lt * 1.3 - i * 2.3 + (i % 2) * .8
            Q(S, CROWD_KEYS[i % 6], (x + 4, 0, -2 + (i % 3) * 2), 'runslow', lt, 'deter' if i % 2 else 'angry', ph=i, yaw=math.pi / 2, sp=.8)
        return out(S, lane_fn())

@shot('s26')
def s26(u, lt, T):
    S = sc(K(u, ((2.5, .55, 4.2), (0, .5, 0), 54), ((2.0, 2.0, 5.0), (0, 2.8, 0), 54)), 'morning')
    town(S, far=False)
    Q(S, 'otto', (0, 0, 0), 'walk', lt, 'worry' if u > .6 else 'squint', yaw=.3, sp=.35, ak=dict(lean=-.1))
    return out(S, lane_fn())

@shot('s27')
def s27(u, lt, T):
    S = sc(K(u, ((6, 2.5, 10), (0, 2, 0), 56), ((2, 2.2, 7), (0, 2.2, 0), 56)), 'morning')
    street(S, lt)
    Q(S, 'otto', (0, 0, 0), 'runslow', lt, 'worry', yaw=2.6, sp=.8)
    Q(S, 'pepper', (-4.5, 0, -3), 'sleepstand', lt, 'sleep', yaw=.3, prop='cane')
    zzz(S, (-4.5, 3.2, -3), lt)
    return out(S, lane_fn())

@shot('s28')
def s28(u, lt, T):
    if u < .4:
        v = u / .4
        S = sc(K(v, ((1.5, 2.6, 6.5), (0, 2.6, 0), 40), ((.8, 2.6, 5.0), (0, 2.6, 0), 40)), 'morning')
        town(S, far=False)
        Q(S, 'pepper', (0, 0, 0), 'sleepstand', lt, 'sleep', yaw=.2, prop='cane')
        zzz(S, (.5, 3.3, 1), lt)
    else:
        v = (u - .4) / .6
        S = sc(K(v, ((0, 12, 15), (0, 0, 0), 56), ((4, 7, 11), (0, 1, 0), 56)), 'morning')
        street(S, lt, z=-14)
        Q(S, 'pepper', (0, 0, 0), 'sleepstand', lt, 'sleep', yaw=0, prop='cane')
        zzz(S, (.5, 3.3, 1), lt)
        for i in range(26):
            ang = i * .6 + lt * 3
            x = -14 + ((lt * 7 + i * 3.1) % 28); z = -4 + (i % 7) * 1.4
            if abs(x) < 1.6 and abs(z) < 1.6: z += 2.5
            Q(S, CROWD_KEYS[i % 6], (x, 0, z), 'run', lt, 'deter', ph=i, yaw=math.pi / 2, lod=1)
    return out(S, lane_fn())

@shot('s29')
def s29(u, lt, T):
    S = sc(K(u, ((0, 1.2, 8), (0, 2.8, 0), 52), ((0, 2.0, 5.2), (0, 3.0, 0), 50)), 'sunset', lt=lt)
    fall = eout(lt / .5)
    Q(S, 'pepper', (0, 0, 0), 'sleepstand', lt, 'sleep', yaw=0, prop='cane', crown=fall >= 1, cape=True, ak=dict(head=(0, .25, 0)))
    if fall < 1:
        y = lerp(9, 3.0, fall)
        S.box(np.array([0, y, 0], f32), np.array([.32, .1, .3], f32), None, '#ffd23f', r=.05, emissive=.4)
    confetti(S, (0, 0, 0), lt, 60, 5, 8, 4); zzz(S, (.6, 3.3, 1), lt)
    return out(S, bloom=.12)

@shot('s30')
def s30(u, lt, T):
    S = sc(K(u, ((0, 4.6, 14), (0, 4.4, 0), 52), ((0, 4.6, 12), (0, 4.4, 0), 52)), 'sunset', lt=lt)
    podium(S, (0, 0, 0), 4, 1.6)
    Q(S, 'pepper', (-2.2, 1.6, 0), 'sleepstand', lt, 'sleep', yaw=.3, crown=True, cape=True, prop='cane', lod=1)
    scroll(S, (1.6, 4.6, 1), 'ENTER THROUGH|THE WINDOWS', 1.25)
    sparkle(S, (1.6, 4.6, 1), lt, 8, 2.4)
    img = out(S, bloom=.1)
    return pill(img, 'LAW OF THE DAY', lt)

@shot('s31')
def s31(u, lt, T):
    if u < .45:
        v = u / .45
        S = sc(K(v, ((0, 3.4, 12), (0, 3, -10), 52), ((1.5, 3.2, 9), (1.5, 3, -10), 52)), 'morning')
        facade(S, 0, -10, 6, 9, '#ffd36b', rows=2, cols=3)
        board(S, 'nodoor', ['NO DOORS'], (0, 4.6, -8.2), (1.8, .5), bg='#ffffff', fg='#d02020', border='#d02020', fs=70, px=(512, 140)) if False else None
        Q(S, 'ginger', (-1.9, 0, -3), 'walk', lt, 'worry', yaw=.2, sp=.0)
        Q(S, 'blond', (1.8, 1.6 + .3 * math.sin(lt * 4), -8.0), 'idle', lt, 'deter', yaw=0, ak=dict(legL=-1.1, armL=(-2.6, .2), armR=(-2.6, .2), lean=.25))
    else:
        v = (u - .45) / .55
        S = sc(K(v, ((-12, 4, 6), (-6, 3, -10), 54), ((10, 4, 6), (4, 3, -10), 54)), 'morning')
        street(S, lt, z=-10)
        for i, x in enumerate([-17, -12, -7, -1.5, 5, 10.5, 16, 21]):
            yy = 1.5 + .25 * math.sin(lt * 4 + i)
            Q(S, CROWD_KEYS[i % 6], (x, yy, -8.0), 'idle', lt, 'deter', ph=i, yaw=0, lod=1, ak=dict(legL=-1.1, armL=(-2.6, .2), armR=(-2.6, .2), lean=.25))
    return out(S, plaza_fn())

@shot('s32')
def s32(u, lt, T):
    S = sc(K(u, ((0, 20, 38), (0, 3, 0), 55), ((0, 9, 24), (0, 4, -6), 55)), 'morning')
    town(S); clouds(S, lt)
    podium(S, (0, 0, -4), 8, 1.4, '#7a5af0')
    shots_a.crowd_back(S, lt, -20, 20, 2, 20, 3.0, 9, 'walk', yaw=math.pi)
    img = out(S)
    return pill(img, 'DAY 2', lt)

def quiz_stage(S, lt, q=None, ans_otto=False, board_lines=None):
    S.box(np.array([0, .5, -4], f32), np.array([9, .5, 4], f32), None, '#7a5af0', r=.2)
    for dx in (-8.8, 8.8): S.box(np.array([dx, 5, -6], f32), np.array([.6, 5, .6], f32), None, '#ff4a6b', r=.3)
    S.box(np.array([0, 10.5, -6], f32), np.array([9.4, .8, .6], f32), None, '#ff4a6b', r=.3)
    if board_lines: board(S, 'qb_' + '_'.join(board_lines), board_lines, (0, 6.2, -7.6), (5.6, 2.4), px=(640, 280), fs=64, emissive=.35)

@shot('s33')
def s33(u, lt, T):
    S = sc(K(u, ((0, 3.4, 18), (0, 4.6, -4), 56), ((0, 3.8, 13), (0, 4.6, -4), 56)), 'stage')
    quiz_stage(S, lt, board_lines=['QUIZ', 'TIME!'])
    Q(S, 'judge', (0, 1.0, -3.4), 'idle', lt, 'happy', yaw=0, ak=dict(armL=(-2.4, .3), armR=(-2.4, .3)))
    for i in range(5): Q(S, CROWD_KEYS[i], (-6 + i * 3, 1.0, 0), 'hands_up', lt, 'worry', ph=i, yaw=0, lod=1)
    return out(S, checker_fn('#2a1a5a', '#3a2a7a', 2.0), bloom=.15)

QS = [(['WHAT IS', '2 + 2 ?'], 'BANANA'), (['COLOR OF', 'THE SKY ?'], 'BANANA'), (['CAPITAL OF', 'FRANCE ?'], 'BANANA')]
@shot('s34')
def s34(u, lt, T):
    i = min(int(u * 3), 2); v = (u * 3) % 1.0
    S = sc(K(v, ((0, 3.5, 11), (0, 4.4, -3), 54), ((0, 3.7, 8.6), (0, 4.4, -3), 54)), 'stage')
    quiz_stage(S, lt, board_lines=QS[i][0])
    Q(S, 'otto', (0, 1.0, -2), 'idle', lt, 'smug', yaw=0, ak=dict(armR=(-1.4, .1)))
    Q(S, 'judge', (4.8, 1.0, -3.5), 'idle', lt, 'neutral', yaw=-.5, lod=1)
    img = out(S, checker_fn('#2a1a5a', '#3a2a7a', 2.0), bloom=.1)
    lt2 = v * (T / 3)
    return bigtext(img, 'BANANA!', max(0, lt2 - .25), y=.62, fs=100, rot=-6, shake=3 if lt2 < .5 else 0)

@shot('s35')
def s35(u, lt, T):
    S = sc(K(u, ((0, 4.4, 12), (0, 5.0, -4), 54), ((0, 4.6, 9), (0, 5.0, -4), 54)), 'stage')
    quiz_stage(S, lt, board_lines=['NAME A', 'YELLOW FRUIT'])
    Q(S, 'judge', (-4.8, 1.0, -3.4), 'idle', lt, 'happy', yaw=.6, ak=dict(armR=(-1.3, .5)))
    Q(S, 'otto', (1.2, 1.0, -1.5), 'think', lt, 'smug', yaw=-.2)
    banana(S, (4.2, 6.2 + .3 * math.sin(lt * 3), -6), lt, 1.4)
    return out(S, checker_fn('#2a1a5a', '#3a2a7a', 2.0), bloom=.1)

@shot('s36')
def s36(u, lt, T):
    S = sc(K(u, ((0, 3.2, 7.6), (0, 3.4, -2), 50), ((0, 3.3, 6.0), (0, 3.5, -2), 50)), 'stage')
    quiz_stage(S, lt, board_lines=['NAME A', 'YELLOW FRUIT'])
    Q(S, 'otto', (0, 1.0, -2), 'cheer', lt, 'shock', yaw=0)
    Q(S, 'judge', (-3.4, 1.0, -2.2), 'point', lt, 'happy', yaw=.7)
    confetti(S, (0, 1, -2), lt, 40, 5, 8, 8)
    img = out(S, checker_fn('#2a1a5a', '#3a2a7a', 2.0), bloom=.12)
    if lt < .6: return bigtext(img, 'BANANA', lt, y=.28, fs=120, rot=-5)
    return bigtext(img, 'CORRECT!', lt - .6, y=.28, fs=110, col=(90, 255, 120), rot=4, shake=4 if lt < .9 else 0)

@shot('s37')
def s37(u, lt, T):
    if u < .3:
        v = u / .3
        S = sc(K(v, ((0, 3.4, 9), (0, 4.4, -3), 54), ((0, 3.6, 7.5), (0, 4.4, -3), 54)), 'stage')
        quiz_stage(S, lt, board_lines=['NAME A', 'MAMMAL'])
        Q(S, 'otto', (0, 1.0, -2), 'idle', lt, 'smug', yaw=0, ak=dict(armR=(-1.4, .1)))
        img = out(S, checker_fn('#2a1a5a', '#3a2a7a', 2.0), bloom=.1)
        lt2 = v * T * .3
        if lt2 < .5: return bigtext(img, 'BANANA', lt2, y=.6, fs=120, rot=-5)
        return bigtext(img, 'CORRECT!', lt2 - .5, y=.6, fs=110, col=(90, 255, 120), rot=4)
    else:
        v = (u - .3) / .7
        qs = [['NAME A', 'COLOR'], ['WHERE DO', 'YOU LIVE ?'], ['TWO PLUS', 'TWO ?']]
        qi = min(int(v * 3), 2); w = (v * 3) % 1.0
        S = sc(K(w, ((0, 2.4, 6.5), (0, 3.6, -2), 48), ((0, 2.6, 5.2), (0, 3.7, -2), 48)), 'stage')
        quiz_stage(S, lt, board_lines=qs[qi])
        S.box(np.array([0, 1.4, -2], f32), np.array([1.2, .4, 1.0], f32), None, '#c8a060', r=.1)
        k = ease(min(1, w * 3))
        Q(S, 'timmy', (0, 1.8, -2), 'idle', lt, 'smug', yaw=0, ak=dict(legR=-1.4 * k, armR=(-1.6 * k, .1)), lod=0)
        # left shoe held up
        S.box(np.array([-.28, 1.8 + .95 - .45 * (1 - k), -1.6], f32), np.array([.2, .12, .28], f32), None, '#d94a3a', r=.07) if False else None
        img = out(S, checker_fn('#2a1a5a', '#3a2a7a', 2.0), bloom=.1)
        lt2 = w * (T * .7 / 3)
        return bigtext(img, 'MY LEFT SHOE', max(0, lt2 - .2), y=.62, fs=82, rot=-4)

@shot('s38')
def s38(u, lt, T):
    S = sc(K(u, ((0, 1.4, 8), (0, 1.9, 0), 52), ((0, 1.6, 6.2), (0, 1.9, 0), 50)), 'sunset', lt=lt)
    fall = eout(lt / .5)
    Q(S, 'timmy', (0, 0, 0), 'cheer', lt, 'happy', yaw=0, cape=True)
    y = lerp(8, 1.95, fall)
    S.box(np.array([0, y, 0], f32), np.array([.42, .14, .4], f32), Rz(.1 * (1 - fall)), '#ffd23f', r=.08, emissive=.4, rim=.3)
    for dx in (-.4, 0, .4): S.box(np.array([dx * .8, y + .22, 0], f32), np.array([.09, .13, .09], f32), None, '#ffd23f', r=.05, emissive=.4)
    confetti(S, (0, 0, 0), lt, 60, 4, 7, 6); sparkle(S, (0, 2.2, 0), lt, 8, 1.4)
    Q(S, 'judge', (-3.8, 0, -.5), 'idle', lt, 'happy', yaw=.7, prop='gavel', ak=dict(armR=(-1.9 + 1.2 * abs(math.sin(lt * 6)), .1)))
    return out(S, bloom=.15)

@shot('s39')
def s39(u, lt, T):
    if u < .5:
        v = u / .5
        S = sc(K(v, ((0, 1.6, 7), (0, 3.2, 0), 54), ((0, 2.3, 5), (0, 3.2, 0), 50)), 'sunset', lt=lt)
        podium(S, (0, 0, 0), 2.6, 1.2)
        Q(S, 'timmy', (0, 1.2, 0), 'point', lt, 'smug', yaw=0, cape=True, crown=True)
        scroll(S, (-2.6, 3.8, 1), 'HATS ON|YOUR FEET', 1.0)
        img = out(S, bloom=.1)
        return pill(img, 'LAW OF THE DAY', lt)
    else:
        v = (u - .5) / .5
        S = sc(K(v, ((-8, 3, 12), (0, 1.0, 0), 56), ((8, 3, 12), (0, 1.0, 0), 56)), 'sunset', lt=lt)
        town(S, far=False)
        pts = grid_pts(-12, 12, -4, 6, 2.6, 41, .5)
        draw_crowd(S, C, pts, lt, 'idle', 41, expr='worry', yawf=lambda i, x, z: random.Random(i).uniform(-.5, .5),
                   extra=lambda i, x, z, t: dict(feethat=['#d94a3a', '#3a7bff', '#ffd23f'][i % 3]))
        return out(S)

@shot('s40')
def s40(u, lt, T):
    if u < .6:
        v = u / .6
        S = sc(K(v, ((-12, 3.2, 5), (-8, 3, -10), 54), ((12, 3.2, 5), (8, 3, -10), 54)), 'sunset', lt=lt)
        street(S, lt, z=-10)
        for i, x in enumerate([-20, -15, -10, -5, -.5, 4, 9, 14, 19]):
            yy = 1.5 + .25 * math.sin(lt * 4 + i)
            Q(S, CROWD_KEYS[i % 6], (x, yy, -8.0), 'idle', lt, 'deter', ph=i, yaw=0, lod=1, feethat=['#d94a3a', '#3a7bff', '#ffd23f'][i % 3],
              ak=dict(legL=-1.1, armL=(-2.6, .2), armR=(-2.6, .2), lean=.25))
    else:
        v = (u - .6) / .4
        S = sc(K(v, ((0, 24, 26), (0, 0, -6), 56), ((8, 14, 20), (0, 2, -8), 56)), 'sunset', lt=lt)
        street(S, lt, z=-10)
        for i, x in enumerate(range(-22, 23, 3)):
            Q(S, CROWD_KEYS[i % 6], (x, 1.5 + .25 * math.sin(lt * 4 + i), -8.0), 'idle', lt, 'deter', ph=i, yaw=0, lod=1, feethat=['#d94a3a', '#3a7bff', '#ffd23f'][i % 3],
              ak=dict(legL=-1.1, armL=(-2.6, .2), armR=(-2.6, .2), lean=.25))
        pts = grid_pts(-20, 20, -6, 6, 3.0, 5, .5)
        draw_crowd(S, C, pts, lt, 'walk', 5, yawf=lambda i, x, z: 0.0, extra=lambda i, x, z, t: dict(feethat='#d94a3a'), maxn=40, lod=2) if False else None
    return out(S, plaza_fn())

@shot('s41')
def s41(u, lt, T):
    S = sc(K(u, ((3.4, 1.8, 5.4), (0, 1.6, 0), 52), ((2.6, 2.0, 4.2), (0, 1.8, 0), 52)), 'sunset', lt=lt)
    facade(S, -4, -10, 7, 9, '#ffd36b', rows=2, cols=3)
    S.box(np.array([0, .45, 0], f32), np.array([1.6, .45, .8], f32), None, '#7a5a3a', r=.1)
    Q(S, 'otto', (0, .9, 0), 'sit', lt, 'cry', yaw=.2, ak=dict(head=(0, .35, 0)), lod=0)
    for i, x in enumerate([-8, -5, -2]):
        Q(S, CROWD_KEYS[i], (x, 1.5 + .25 * math.sin(lt * 4 + i), -8.0), 'idle', lt, 'deter', ph=i, yaw=0, lod=1, feethat='#d94a3a', ak=dict(legL=-1.1, armL=(-2.6, .2), armR=(-2.6, .2), lean=.25))
    return out(S, plaza_fn())
