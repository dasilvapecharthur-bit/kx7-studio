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

@shot('s01')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((-3 + 1.5 * lt / d, 2.6, 8.0), (0, 1.8, 0), 44), ((1.2, 2.2, 5.4 - .5 * lt / d), (.2, 1.9, 0), 38), ((3.0, 1.9, 4.6), (3.4, 1.0, -2.2), 40), ((0, 3.0, 9.0), (0, 4.0, -4), 50)]
    S = Sg(cams[c]); sstreet(S, t); stall(S, 3.4, -2.6, '#e63a3a'); stall(S, -3.6, -2.6, '#2a6ad8')
    crowd(S, t, CRW[:4], 0.0, WAVE, 'happy')
    ch(S, 'otto', (0, 0, 0), .1, SPEECH(t), 'smile', **talk(t)); ch(S, 'pepper', (-1.6, 0, 1.0), .4, WAVE(t), 'happy')
    img = snowfx(done(S, SNW()), t, 90, 2, 4)
    return Ttext(img, ('SNOW AT NOON', 'EXACTLY NOON', 'NOT ONE MINUTE EARLY', 'NOBODY ASKS WHY')[c], lt, fs=80, col=(255, 235, 60))

@shot('s02')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((-2.4, 2.0, 4.8), (-2.0, 1.4, -1.0), 38), ((2.4, 2.0, 5.0), (2.2, 1.2, -1.0), 38), ((0, 2.4, 6.4), (0, 1.4, -1.0), 40), ((0, 3.2, 9.0), (0, 2.0, -2.0), 50)]
    S = Sg(cams[c]); sstreet(S, t)
    umbrella(S, -2.0, -.4); umbrella(S, -2.8, -.4, '#2a6ad8'); shovel(S, 2.0, -.5); shovel(S, 2.6, -.6); cup(S, .2, -1.0)
    ch(S, 'pepper', (-2.2, 0, .6), .3, SPEECH(t), 'happy', **talk(t)); ch(S, 'bob', (2.3, 0, .6), -.3, WAVE(t), 'happy'); crowd(S, t, CRW[2:5], 0.0, WAVE, 'happy')
    img = snowfx(done(S, SNW()), t, 90, 3, 4)
    return Ttext(img, ('UMBRELLAS', 'SHOVELS', 'HOT CHOCOLATE', 'EVERYBODY LOVES SNOW')[c], lt, fs=84, col=(255, 235, 60))

@shot('s03')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 1.2, 5.5), (0, 7.0, -2), 60), ((1.0, 2.0, 2.4), (.5, 1.8, 0), 30), ((-1, 2.2, 6.0), (0, 1.8, 0), 40)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), .1, dict(C.idle(t), head=(-.5, 0, 0)) if c == 0 else SPEECH(t), 'shock' if c == 0 else 'worry', **talk(t))
    img = snowfx(done(S, SNW()), t, 160, 5, 7 if c == 1 else 5)
    if c == 1: img = BT(img, '12:00', lt + .1, y=.55, fs=120, col=(255, 70, 70), rot=0)
    return Ttext(img, ('I LOOK UP AT NOON', 'ALL THE SAME', 'LIKE A MACHINE')[c], lt, fs=80, col=(255, 235, 60))

@shot('s04')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((2.0 + .4 * t, 1.8, 4.0), (0, 1.2, -4), 46), ((0, 1.4, 4.0), (0, 6.0, -30), 60), ((-3.0, 2.4, -6), (2.0, 14.0, -100), 56)]
    S = Sg(cams[c]); sstreet(S, t); room(S)
    ch(S, 'otto', (0 + t * .1, 0, 1.0 - t * .6), PI * .98, C.walk(t * 1.4), 'worry')
    img = snowfx(done(S, SNW()), t, 90, 3, 4)
    img = dome(roomsky(img, 1.0 if c > 0 else 0.0), .6 + .4 * (c > 0), shine=c > 0)
    return Ttext(img, ('EDGE OF TOWN', 'THE ROAD STOPS', 'A WALL OF GLASS')[c], lt, fs=84, col=(255, 235, 60))

@shot('s05')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((0, 2.4, 3.0), (0, 16, -100), 60), ((-6, 2.4, 3.0), (30, 26, -120), 54), ((4, 2.0, 3.0), (-20, 44, -120), 56), ((0, 5.0, 6.0), (0, 30, -110), 66)]
    S = Sg(cams[c]); room(S); sstreet(S, t)
    ch(S, 'otto', (0, 0, -.5), PI, dict(C.idle(t), head=(-.3, 0, 0)), 'shock')
    img = dome(roomsky(snowfx(done(S, SNW()), t, 60, 3, 4), 1.0, math.sin(t)), 1.0)
    return Ttext(img, ('A BLURRY ROOM', 'A SHELF', 'A LAMP. A WINDOW.', 'EVERYTHING IS HUGE')[c], lt, fs=80, col=(255, 235, 60))

@shot('s06')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 1.8, 3.2), (0, 1.6, -1), 36), ((2.6, 1.8, 1.0), (0, 1.8, -1.0), 30), ((0, 3.0, 12.0), (0, 6.0, -2), 60)]
    S = Sg(shk(cams[c], .06 if c < 2 else .35, t)); sstreet(S, t); room(S)
    ch(S, 'otto', (0, 0, -.5), PI, dict(C.idle(t), armR=(-1.6, .3, .3)) if c < 2 else C.shock_pose(t), 'worry' if c < 2 else 'shock')
    wild = c == 2
    img = snowfx(roomsky(done(S, SNW())), t * (6 if wild else 1), 400 if wild else 90, 7, 5)
    img = dome(img, 1.0)
    if wild: img = roll(img, .12 * math.sin(t * 9), 1.25)
    return Ttext(img, ('I KNOCK', 'KNOCK KNOCK', 'THE SKY SHAKES')[c], lt, fs=90, col=(255, 70, 70), shake=(c == 2))

@shot('s07')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((0, 3.0, 9.0), (0, 2.0, -2), 50), ((-3, 2.0, 5.0), (0, 2.0, -1), 44), ((2, 2.4, 6.0), (0, 3.0, -2), 48), ((0, 4.0, 10.0), (0, 3.0, -2), 54)]
    S = Sg(shk(cams[c], .3, t)); sstreet(S, t)
    for i, (x, z) in enumerate(CRW):
        ch(S, ['c1', 'c2', 'c3', 'c5', 'c9', 'c10'][i], (x, 1.2 * abs(math.sin(t * 5 + i)), z), PI * .5 * math.sin(t * 3 + i), C.shock_pose(t + i), 'shock')
    ch(S, 'bob', (1.5 - t * .8, 2.0 + 1.5 * math.sin(t * 4), 1.0), 0, C.shock_pose(t), 'shock')
    img = snowfx(done(S, SNW()), t * 5, 300, 9, 5)
    img = roll(img, .22 * math.sin(t * 5), 1.35)
    return Ttext(img, ('HOUSES TILT', 'TREES SLIDE', 'BOB FLIES!', 'EVERYBODY SCREAMS')[c], lt, fs=88, col=(255, 70, 70), shake=1)

@shot('s08')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); bl = 1.0 if (t % 2.4) > 2.2 else 0.0
    cams = [((0, 3, 12.0), (0, 12, -6), 58), ((0, 5, 14.0), (0, 13, -8), 50), ((0, 2.4, 8.0), (0, 14, -8), 60)]
    S = Sg(cams[c], .9); room(S); sstreet(S, t)
    eye(S, (0, 14 + 2 * ease(t / T_), -6.0), 2.6 + .6 * ease(t / T_), blink=bl, look=(.4 * math.sin(t * 2), -.8))
    ch(S, 'otto', (0, 0, 1.0), 0, dict(C.idle(t), head=(-.5, 0, 0)), 'shock')
    img = dome(snowfx(roomsky(done(S, SNW())), t, 70, 2, 4), 1.0)
    return Ttext(img, ('A GIANT FACE', 'ONE ENORMOUS EYE', 'LOOKING AT US')[c], lt, fs=84, col=(255, 70, 70), shake=1)

@shot('s09')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2); bl = 1.0 if (t % 2.2) > 2.0 else 0.0
    S = Sg([((0, 4, 12.0), (0, 13, -6), 56), ((0, 2.6, 6.0), (0, 2.0, 0), 38)][c], .9); room(S); sstreet(S, t)
    eye(S, (0, 15, -6.0), 3.0, blink=bl, look=(0, -.8))
    ch(S, 'otto', (0, 0, 1.0), 0, dict(WAVE(t)), 'happy'); crowd(S, t, CRW[:4], 0, WAVE, 'happy')
    img = dome(snowfx(roomsky(done(S, SNW())), t, 70, 2, 4), 1.0)
    if c == 0: img = comment_bubble(img, '"Mommy, look!"', min(1, lt / .3), 60, 380)
    else: img = BT(img, 'THE LITTLE PEOPLE ARE WAVING!', lt + .2, y=.1, fs=52, col=(255, 70, 70), rot=-3)
    return img

@shot('s10')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2); k = ease(t / T_)
    cams = [((0, 3.0, 12.0), (0, 6.0, -2), 58), ((0, 4.0, 10.0), (0, 4.0, -2), 56)]
    S = Sg(shk(cams[c], .1, t), .9); sstreet(S, t); hand_giant(S, t, 1.0)
    crowd(S, t, CRW[:4], 0, None, 'shock'); ch(S, 'otto', (0, 0, 1.0), 0, C.shock_pose(t), 'shock')
    img = dome(snowfx(done(S, SNW()), t * 3, 160, 3, 5), 1.0)
    img = spin_in(img, k) if c == 1 or t > T_ * .5 else img
    return Ttext(img, ('A GIANT HAND', 'THE GROUND TURNS OVER')[c], lt, fs=88, col=(255, 70, 70), shake=1)

@shot('s11')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 1.6, 7.0), (0, 1.2, 0), 42), ((0, 1.2, 3.4), (0, 1.0, 0), 28), ((-2, 1.6, 4.0), (0, 1.0, 0), 34)]
    S = Sg(cams[c], .9)
    S.rs.box(V(0, 1.0, 0), V(6, 1.0, 3), _m('#8a5a2b', .5)); S.rs.box(V(0, 1.1, 3.05), V(3.4, .8, .03), _m('#fff8ee', .6))
    for i in range(18): S.rs.box(V(-2.2 + i * .26, .75, 3.1), V(.04 + .03 * (i % 3), .3, .02), _m('#202028', .5))
    S.rs.box(V(-2.0, 1.5, 3.1), V(.9, .18, .02), _m('#d8202a', .3)); S.rs.box(V(1.0, 1.5, 3.1), V(1.3, .12, .02), _m('#202028', .5))
    img = done(S, WOOD())
    if c == 0: txt, col = 'THE BOTTOM', (255, 235, 60)
    elif c == 1: txt, col = 'MADE IN A FACTORY', (255, 70, 70)
    else: txt, col = 'PRICE: $4.99', (255, 70, 70)
    img = BT(img, txt, lt + .2, y=.1, fs=84, col=col, rot=-3)
    if c >= 1: img = stamp(img, '$4.99', min(1, lt / .4), y=.45, fs=150, col=(230, 40, 40), rot=-8)
    return img

@shot('s12')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.4, 8.0), (0, 1.8, 0), 46), ((-2.6, 1.8, 3.4), (-2.0, 1.4, 0), 34), ((0, 7.0, 10.0), (0, 1.0, -2), 54)]
    S = Sg(cams[c]); sstreet(S, t)
    for i, (x, z) in enumerate(CRW[:5]): ch(S, ['c1', 'c2', 'c3', 'c5', 'c9'][i], (x, 0, z), 0, C.idle(0), 'neutral')
    ch(S, 'otto', (0, 0, 0), 0, C.idle(0), 'neutral'); ch(S, 'pepper', (-2.0, 0, .6), .2, C.idle(0), 'neutral')
    img = done(S, SNW())
    img = Ttext(img, ('EVERYONE IS A TOY', 'JUST A TOY', 'A FOUR DOLLAR TOY')[c], lt, fs=84, col=(255, 70, 70))
    return stamp(img, '$4', min(1, lt / .4), y=.5, fs=170, col=(230, 40, 40), rot=-8) if c == 2 else img

@shot('s13')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    xs = [-18, -12, -6, 0, 6, 12, 18]; cols = ['#d8202a', '#2a6ad8', '#2fa84a', '#e6a93a', '#9a4ad8', '#ff8fb0', '#30c0c0']
    cams = [((-6 + 6 * t / T_, 5.0, 17.0), (-6 + 6 * t / T_, 3.0, 0), 46), ((4, 6.0, 20.0), (0, 3.0, 0), 50)]
    S = Sg(cams[c], 1.0)
    S.rs.box(V(0, -.2, 0), V(40, .2, 5), _m('#7a4a2a', .5)); S.rs.box(V(0, 8, -5.5), V(40, 10, .3), _m('#e9d9bf', .6))
    for x, cl in zip(xs, cols): gball(S, x, 0, 1.6, cl)
    img = dome(done(S, WOOD()), .4, shine=False)
    return Ttext(img, ('A SHELF', 'A HUNDRED OTHER WORLDS')[c], lt, fs=84, col=(255, 235, 60))

@shot('s14')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.2, 6.0), (0, 1.8, 0), 40), ((.5, 2.0, 3.2), (-1.4, 1.9, 0), 34), ((-.5, 2.0, 3.2), (1.4, 1.9, 0), 34)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (-1.4, 0, 0), PI * .5, dict(SPEECH(t), armR=(-1.6, .3, .3)) if t < T_ * .6 else WAVE(t), 'worry' if t < T_ * .6 else 'happy')
    ch(S, 'c3', (1.4, 0, 0), -PI * .5, dict(SPEECH(t), armL=(-1.6, .3, .3)) if t < T_ * .6 else WAVE(t), 'worry' if t < T_ * .6 else 'happy')
    img = snowfx(done(S, SNW()), t, 70, 4, 4)
    img = dome(img, .7)
    return Ttext(img, ('ANOTHER GLOBE', 'HE KNOCKS TOO', 'WE WAVE')[c], lt, fs=88, col=(255, 235, 60))

@shot('s15')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 3.0, 12.0), (0, 8, -2), 58), ((-2, 2.4, 6.0), (0, 1.8, 0), 42), ((0, 2.4, 9.0), (0, 2.4, -2), 48)]
    S = Sg(cams[c]); sstreet(S, t); stall(S, 3.4, -2.6, '#e63a3a')
    ch(S, 'otto', (0, 0, 0), .1, WAVE(t), 'happy'); crowd(S, t, CRW[:4], 0.0, WAVE, 'happy')
    img = snowfx(done(S, SNW()), t, 40 + int(160 * min(1, t / T_)), 6, 4)
    if c == 2: img = BT(img, '12:00', lt + .1, y=.5, fs=130, col=(255, 70, 70), rot=0)
    return Ttext(img, ('SNOW AGAIN', 'PERFECTLY', 'EXACTLY NOON')[c], lt, fs=88, col=(255, 235, 60))

@shot('s16')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [cface(0, 0, d=lerp(4.0, 2.6, min(1, t / 3)), fov=34, up=-.2), ((0, 2.0, 5.0), (0, 1.8, 0), 34), ((0, 3.0, 12.0), (0, 14, -6), 56)]
    S = Sg(cams[c]); sstreet(S, t)
    if c == 2: eye(S, (0, 15, -6.0), 3.0, blink=0, look=(0, -.8))
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t), 'worry', **talk(t))
    img = dome(snowfx(done(S, SNW()), t, 80, 2, 4), .8)
    return Ttext(img, ('ARE YOU WATCHING US?', 'OR ARE WE WATCHING YOU?', 'WHO IS WATCHING?')[c], lt, fs=64, col=(255, 235, 60))

@shot('s17')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sg([((-2, 2.4, 8.0 - lt), (0, 1.8, 0), 44), cface(0, 0, d=lerp(3.4, 2.4, min(1, t / 6)), fov=36, up=-.15)][c]); sstreet(S, t); stall(S, 3.4, -2.6, '#e63a3a')
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t), 'smile', **talk(t)); crowd(S, t, CRW[:4], 0, WAVE, 'happy')
    img = snowfx(done(S, SNW()), t, 90, 2, 4)
    if c == 0: img = Ttext(img, 'WHO HOLDS YOUR GLOBE?', lt, fs=70, col=(255, 235, 60))
    else:
        img = BT(img, 'WHO HOLDS YOUR GLOBE?', lt + .1, y=.1, fs=70, col=(255, 70, 70), rot=-2)
        img = comment_bubble(img, 'Tell me in the comments', min(1, lt / .4), 60, 330)
    return img
