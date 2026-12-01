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

@shot('s01')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((-3 + 1.5 * lt / d, 2.4, 8.0), (0, 1.8, 0), 44), ((1.2, 2.2, 5.4 - .5 * lt / d), (.2, 1.9, 0), 38), ((-.3, 2.0, 6.0), (-.4, 1.8, -.2), 40)]
    S = Sd(cams[c]); sstreet(S, t)
    crowd(S, t, CRW[:4], 0.0, WAVE, 'happy')
    ch(S, 'otto', (0, 0, 0), .1, SPEECH(t), 'smile', **talk(t))
    ch(S, 'pepper', (-1.6, 0, 1.0), .4, WAVE(t), 'happy'); ch(S, 'bob', (1.7, 0, .8), -.4, C.idle(t), 'happy')
    img = done(S, GR())
    return BT(img, ('PERFECT TOWN', 'SUNNY FOREVER', 'NOBODY LEAVES')[c], lt + .2, y=.1, fs=88, col=(255, 235, 60), rot=-3)

@shot('s02')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    k = ease(t / (T_ * .75))
    cams = [((0, 1.6, 14.0), (0, 9.0, WALLZ), 62), ((.3, 2.2, 3.4), (0, 3.2, -4.0), 44), ((6.0, 1.2, 9.0 - lt), (0, 10.0, WALLZ), 66)]
    S = Sd(cams[c]); sstreet(S, t); wall(S, 40 * k)
    ch(S, 'otto', (0, 0, 9.0), 0, dict(C.idle(t), head=(-.4, 0, 0)), 'shock')
    if c == 1: ch(S, 'otto', (0, 0, 0), PI * .0, dict(C.idle(t), head=(-.5, 0, 0)), 'shock')
    crowd(S, t, [(x * 1.3, z + 8) for x, z in CRW[:5]], 0.0, None, 'shock')
    img = snowfx(done(S, GR()), t, 0)
    if c == 1: img = BT(img, 'GIANT WALL', lt, y=.1, fs=110, col=(255, 70, 70), rot=-4, shake=1)
    return img

@shot('s03')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((-.6, 2.2, 4.6 - .4 * lt / d), (-1.6, 1.9, 0), 38), ((2.2, 2.0, 4.2), (2.4, 1.2, 0), 36), ((0, 2.6, 7.0), (0, 1.6, 0), 46)]
    S = Sd(cams[c]); sstreet(S, t); wall(S, 40)
    ch(S, 'pepper', (-1.6, 0, 0), .3, SPEECH(t), 'smile', **talk(t))
    S.rs.box(V(2.6, .6, -.4), V(1.0, .6, .5), _m('#c8423a', .3)); S.rs.box(V(2.6, 1.3, -.4), V(1.1, .08, .6), _m('#f6ead0', .3))
    for i in range(4): S.rs.box(V(2.1 + .35 * i, 1.52, -.4), V(.12, .35, .06), _m('#f4f1ea', .3))
    ch(S, 'bob', (2.6, 0, .9), -.3, SPEECH(t + 1), 'happy')
    crowd(S, t, CRW[3:6], 0.0, None, 'neutral')
    img = done(S, GR())
    return BT(img, ('JUST A WALL', 'WALL COOKIES', 'NO BIG DEAL')[c], lt + .2, y=.1, fs=84, col=(255, 235, 60), rot=-3)

@shot('s04')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [((2.2, 2.3, -2.0), (0, 2.0, WALLZ + 2), 40), ((1.4, 2.1, WALLZ + 4.2), (0, 2.0, WALLZ), 30)]
    S = Sd(cams[c]); sstreet(S, t); wall(S, 40)
    ch(S, 'otto', (0, 0, WALLZ + 2.4), 0.0 + PI, dict(C.idle(t), armR=(-1.5, .2, .3)), 'worry')
    img = done(S, GR())
    for i in range(3):
        k = (t * 1.1 + i * .33) % 1; cv2.circle(img, (360, 600), int(40 + 300 * k), (255, 255, 255), 3, cv2.LINE_AA)
    return BT(img, ('IT IS WARM', 'IT HUMS')[c], lt + .2, y=.1, fs=100, col=(255, 235, 60), rot=-3)

@shot('s05')
def _(u, t, T_):
    kk = [W2('s05', 'knock', 2.4) + i * .45 for i in range(3)]; kb = W2('s05', 'knocks', 4.0)
    c, lt, d = sub(t, T_, 3)
    cams = [((2.0, 2.0, WALLZ + 5.0), (0, 2.0, WALLZ + 2), 36), ((1.0, 2.2, WALLZ + 3.4), (0, 2.1, WALLZ), 28), ((-.8, 3.0, WALLZ + 6.0), (0, 2.6, WALLZ), 44)]
    S = Sd(cams[c]); sstreet(S, t); wall(S, 40)
    hit = any(0 < t - x < .2 for x in kk)
    ch(S, 'otto', (0, 0, WALLZ + 2.4), PI, dict(C.idle(t), armR=(-1.5 - .2 * hit, .2, .3)), 'worry' if c < 2 else 'shock')
    img = done(S, GR())
    for i, x in enumerate(kk):
        if 0 < t - x < .5: img = stamp(img, 'KNOCK', t - x, y=.12 + .07 * i, fs=84, col=(255, 235, 60), rot=-3 + 3 * i)
    if t > kb:
        for i in range(3):
            x = kb + .45 * i + .1
            if 0 < t - x < .5: img = stamp(img, 'KNOCK!', t - x, y=.35 + .07 * i, fs=84, col=(255, 70, 70), rot=3 - 3 * i)
    return img

@shot('s06')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    k = ease(t / (T_ * .8))
    cams = [((0, 12, 20), (0, 3, -2), 60), ((.0, 3.0, 10), (-18, 8.0, -2), 60), ((0, 3.0, 6), (14, 10, -4), 64)]
    S = Sd(cams[c]); sstreet(S, t); walls3(S, k)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(-.3, 0, 0)), 'shock'); crowd(S, t, CRW[:4], 0, None, 'shock')
    img = dark(done(S, GR()), .1 * k)
    return BT(img, ('3 MORE WALLS', 'LEFT. RIGHT. BEHIND.', 'A BOX')[c], lt + .2, y=.1, fs=80, col=(255, 70, 70), rot=-3)

@shot('s07')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    k = ease(t / T_)
    S = Sd([((16, 3.0, 12), (0, 14, -2), 58), ((-14, 2.0, 8), (0, 16, -2), 60)][c]); sstreet(S, t); walls3(S, 1.0)
    S.rs.box(V(0, 34 - 14 * k, -2), V(36, .6, 18), _m('#f8f6f0', .3, .6))
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(-.5, 0, 0)), 'shock'); crowd(S, t, CRW[:5], 0, None, 'shock')
    img = sky_white(done(S, GR()), .35 * k)
    return BT(img, ('A CEILING', 'LIKE A LID')[c], lt + .2, y=.1, fs=96, col=(255, 235, 60), rot=-3)

@shot('s08')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 1.8, 3.0), (0, 22, -4), 60), ((2.0, 2.0, 3.0), (-6, 30, -20), 62), ((-1.0, 1.6, 4.0), (0, 40, -26), 64)]
    S = Sd(cams[c], 1.0); sstreet(S, t); bars(S, 16, 70)
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(-.5, 0, 0)), 'shock')
    img = done(S, GR())
    return BT(img, ('THIN BLACK LINES', 'EVERYWHERE', 'BARS')[c], lt + .2, y=.1, fs=84, col=(255, 70, 70), rot=-3, shake=(c == 2))

@shot('s09')
def _(u, t, T_):
    S = Sd(cface(0, 0, d=lerp(3.2, 2.0, ease(t / T_)), fov=36, up=-.1)); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), 0, C.shock_pose(t), 'shock')
    img = done(S, GR()); k = min(1, t / .3)
    # cage bars overlay
    for x in range(-40, 760, 90): cv2.line(img, (x, 0), (x, 1280), (10, 10, 16), 10)
    img = zoompunch(img, 1 - k, .3) if k < 1 else img
    return BT(img, 'A CAGE', t, y=.1, fs=150, col=(255, 70, 70), rot=-4, shake=1)

@shot('s10')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sd([((0, 2.2, 5.6), (0, 1.8, 0), 44), ((-1.0, 3.0, 8.0), (0, 1.2, -1), 52)][c]); sstreet(S, t); walls3(S, 1.0)
    ch(S, 'otto', (0, 0, 1.0), 0, dict(SPEECH(t), armL=(-1.9, .5, .2), armR=(-1.9, .5, .2)) if c == 0 else C.idle(t), 'shout', **talk(t))
    crowd(S, t, CRW, 0, lambda tt: C.cheer(tt) if hasattr(C, 'cheer') else C.idle(tt), 'laugh')
    img = done(S, GR())
    if t > T_ * .6:
        h_, w_ = img.shape[:2]; a = .06 * math.sin((t - T_ * .6) * 9) * min(1, (t - T_ * .6) / .5)
        M = cv2.getRotationMatrix2D((w_ / 2, h_ / 2), math.degrees(a), 1.12); img = cv2.warpAffine(img, M, (w_, h_), borderMode=cv2.BORDER_REFLECT)
    return BT(img, ('THEY LAUGH', 'THE GROUND TILTS')[c], lt + .2, y=.1, fs=84, col=(255, 235, 60), rot=-3)

@shot('s11')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    bl = 1.0 if (t % 2.5) > 2.3 else 0.0
    cams = [((0, 3.0, 13.0), (0, 18, WALLZ), 62), ((0, 1.8, 4.0), (0, 3.4, 0), 54), ((0, 12, WALLZ + 14), (0, 21, WALLZ), 48)]
    S = Sd(cams[c]); sstreet(S, t); wall(S, 14, w=30)
    eye(S, (0, 21, WALLZ - 2.0), 2.4, blink=bl, look=(0, -.8))
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(-.5, 0, 0)), 'shock'); crowd(S, t, CRW[:4], 0, None, 'shock')
    img = done(S, GR())
    return BT(img, ('A GIANT EYE', 'IT STARES', 'IT BLINKS')[c], lt + .2, y=.1, fs=90, col=(255, 70, 70), rot=-3)

@shot('s12')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    up = ease((t - 1.0) / 1.6) * (t < 3.6) + (1 - ease((t - 3.6) / 1.4)) * (t >= 3.6) * 1.0 if t > 1.0 else 0
    hx = -5.5 + 8 * ease((t - 2.4) / 1.4) if t > 2.4 else -5.5
    hy = 6 + 4 * (1 - min(1, t / 1.0)) + 2 * up
    cams = [((-1.0, 3.5, 15.0), (-4, 5.0, -4), 50), ((hx + 5, 2.5, 10.0), (hx, 5.0, -4), 44), ((8.0, 3.5, 14.0), (2.0, 3.0, -4), 50)]
    S = Sd(cams[c]); sstreet(S, t)
    hyo = 3.2 * up
    S.rs.box(V(hx, 1.0 + hyo, -4), V(1.3, 1.0, 1.3), _m('#e9a44a', .3)); S.rs.ell(V(hx, 2.4 + hyo, -4), V(1.8, .9, 1.8), _m('#b8321e', .3))
    hand_giant(S, t * .2, .15) if False else None
    S.rs.box(V(hx, 8.5 + hyo, -4), V(2.4, 1.0, 1.2), _m('#f2c9a0', .4))
    for i in range(4): S.rs.cap(V(hx - 1.9 + i * 1.25, 8.5 + hyo, -4), V(hx - 1.9 + i * 1.25, 5.2 + hyo, -3.4), .55, _m('#f2c9a0', .4))
    ch(S, 'pepper', (hx - 2.6 if c < 2 else -6.0, 0, -1.5), .4, dict(C.idle(t), armR=(-.3, 2.0, .4)), 'shock')
    crowd(S, t, CRW[:4], 0, None, 'neutral')
    img = done(S, GR())
    return BT(img, ('A GIANT HAND', 'MOVES THE HOUSE', 'NOBODY NOTICES')[c], lt + .2, y=.1, fs=78, col=(255, 70, 70), rot=-3)

@shot('s13')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    by = 24 - 22 * ease(t / 2.4)
    cams = [((0, 3.0, 16.0), (0, 10.0, -2), 56), ((5.0, 2.4, 9.0), (0, 3.0, -2), 46), ((0, 2.2, 7.0), (0, 2.0, -2), 46)]
    S = Sd(cams[c]); sstreet(S, t)
    S.rs.cap(V(0, by, -2), V(0, by + .6, -2), 3.2, _m('#f2d8a8', .3)); S.rs.ell(V(0, by + .8, -2), V(2.8, .3, 2.8), _m('#fff4e0', .2))
    for i in range(14): S.rs.ell(V(2.0 * math.cos(i * 1.3) * (i % 3 + 1) / 3, by + 1.0, -2 + 2.0 * math.sin(i * 1.3) * (i % 3 + 1) / 3), V(.4, .2, .4), _m('#e8b04a', .3))
    crowd(S, t, CRW, 0, C.cheer if hasattr(C, 'cheer') else None, 'happy')
    ch(S, 'otto', (0, 0, 1.4), .0, C.idle(t), 'worry')
    img = done(S, GR())
    return BT(img, ('FOOD FROM THE SKY', 'EVERYONE CHEERS', 'DINNER TIME!')[c], lt + .2, y=.1, fs=80, col=(255, 235, 60), rot=-3)

@shot('s14')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 1.8, 3.0), (0, 1.6, WALLZ), 46), ((1.5, 2.2, WALLZ + 5), (0, 2.0, WALLZ + 2), 36), ((0, 2.0, WALLZ + 6), (0, 2.0, WALLZ + 2), 40)]
    S = Sd(cams[c]); sstreet(S, t); wall(S, 40)
    z0 = max(WALLZ + 2.4, -2 - 8 * ease(t / 1.4))
    ch(S, 'otto', (0, 0, z0), PI, C.walk(t * 2) if t < 1.6 else dict(SPEECH(t), armL=(-1.9, .5, .2), armR=(-1.9, .5, .2)), 'shout')
    img = done(S, GR())
    if t > T_ * .6: img = sat(img, .3)
    return BT(img, ('LET US OUT!', 'LET US OUT!', 'SILENCE')[c], lt + .2, y=.1, fs=100, col=(255, 70, 70) if c < 2 else (255, 255, 255), rot=-3, shake=(c < 2))

@shot('s15')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sd([((0, 3.0, 13.0), (0, 18, WALLZ), 62), ((0, 14, WALLZ + 12), (0, 21, WALLZ), 40)][c]); sstreet(S, t); wall(S, 14, w=30)
    eye(S, (0, 21, WALLZ - 2.0), 2.4, blink=0, look=(0, -.8))
    ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(-.4, 0, 0)), 'shock')
    img = done(S, GR())
    return BT(img, ('"MOM!"', 'THE LITTLE PEOPLE ARE TALKING!')[c], lt + .1, y=.1, fs=(120 if c == 0 else 60), col=(255, 70, 70), rot=-3, shake=1)

@shot('s16')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    fy = 8 - 5.6 * ease(t / 1.6)
    cams = [((0, 2.4, 6.0), (0, 3.0, 0), 44), cface(0, 0, d=2.6, fov=34, up=-.3)]
    S = Sd(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), 0, C.idle(t), 'worry')
    S.rs.cap(V(.9, fy + 2.5, .4), V(.9, fy, .4), .3, _m('#f2c9a0', .4)); S.rs.box(V(.9, fy - .1, .5), V(.3, .3, .02), _m('#ffeb3b', .3))
    img = done(S, GR())
    return BT(img, ('A GIANT FINGER', 'PET #7')[c], lt + .2, y=.1, fs=(80 if c == 0 else 130), col=(255, 235, 60), rot=-3, shake=(c == 1))

@shot('s17')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((-2, 2.4, 8.0 - lt), (0, 1.8, 0), 44), ((0, 2.0, 5.6), (0, 1.9, 0), 38), cface(0, 0, d=lerp(3.4, 2.4, min(1, t / 6)), fov=36, up=-.15)]
    S = Sd(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t), 'smile', **talk(t)); crowd(S, t, CRW[:4], 0, WAVE, 'happy')
    img = done(S, GR())
    if c == 0: img = BT(img, 'WALLS GONE', lt + .2, y=.1, fs=100, col=(255, 235, 60), rot=-3)
    if c == 1: img = BT(img, 'EVERYONE FORGOT', lt + .2, y=.1, fs=80, col=(255, 235, 60), rot=-3)
    if c == 2:
        img = BT(img, 'LOOK AT YOUR CEILING', lt + .1, y=.09, fs=56, col=(255, 255, 255), rot=-2)
        img = BT(img, 'DO YOU SEE BARS?', lt - .4, y=.16, fs=84, col=(255, 70, 70), rot=-2)
        img = comment_bubble(img, 'Tell me in the comments', min(1, max(0, lt - 1.4) / .4), 60, 330)
    return img
