# ---- EP16 "THE ERASER"
PAPER = lambda: plaza_fn('#e8e5dd', '#dedbd3', '#e8e5dd', ext=1000, size=2.0)
def hk(img, which, k):
    if k <= 0: return img
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV); h = hsv[..., 0].astype(int); s = hsv[..., 1].astype(np.float32); v = hsv[..., 2].astype(np.float32)
    m = np.zeros(h.shape, bool)
    if 'r' in which: m |= ((h < 9) | (h > 160)) & (s > 45)
    if 'y' in which: m |= (h >= 14) & (h <= 36) & (s > 45)
    if 'b' in which: m |= (h >= 90) & (h <= 135) & (s > 35)
    hsv[..., 1] = np.where(m, s * (1 - k), s).astype(np.uint8); hsv[..., 2] = np.where(m, v + (255 - v) * k * .45, v).astype(np.uint8)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
def paperfx(img, k):
    if k <= 0: return img
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY); ed = cv2.Canny(cv2.GaussianBlur(g, (5, 5), 0), 55, 150); ed = cv2.dilate(ed, np.ones((2, 2), np.uint8)) > 0
    base = np.clip(236 + (g.astype(np.float32) - 128) * .12, 0, 255).astype(np.uint8)
    out = np.stack([base] * 3, -1); out[ed] = (28, 28, 36)
    res = cv2.addWeighted(img, 1 - k, out, k, 0)
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV); m = hsv[..., 1] > 150; res[m] = img[m]
    return res
def wipe(img, frac, mode='x'):
    H, W = img.shape[:2]; im = img.copy()
    if mode == 'x': e = int(W * frac); im[:, :e] = (img[:, :e] * 0 + 250); cv2.line(im, (e, 0), (e, H), (225, 190, 200), 3)
    else: e = int(H * frac); im[:e] = 250; cv2.line(im, (0, e), (W, e), (225, 190, 200), 3)
    return im
def pencil(S, p, ang=0.0, L=9.0, s=1.0):
    P = np.asarray(p, f32); d = V(math.sin(ang), math.cos(ang), 0)
    S.rs.cap(P + d * 2.0 * s, P + d * (2.0 + L) * s, .8 * s, _m('#ffd23f', .3))
    S.rs.cap(P + d * .2 * s, P + d * 2.0 * s, .8 * s, _m('#f2c9a0', .4))
    S.rs.cap(P - d * .2 * s, P + d * .5 * s, .28 * s, _m('#2a2a30', .3))
    S.rs.cap(P + d * (2.0 + L) * s, P + d * (2.8 + L) * s, .82 * s, _m('#ff3d8a', .3))
    S.rs.cap(P + d * (2.0 + L - .3) * s, P + d * (2.3 + L) * s, .86 * s, _m('#c8c8d0', .3))
def eraser(S, p, s=1.0):
    P = np.asarray(p, f32)
    S.rs.box(P, V(4.0 * s, 1.6 * s, 2.2 * s), _m('#ff3d8a', .3)); S.rs.box(P + V(0, 1.7 * s, 0), V(4.1 * s, .5 * s, 2.3 * s), _m('#3a6ad8', .3))
GRAYL = _m('#6a6a74', .5)
def bread(S, x, z, s=1.0):
    S.rs.box(V(x, .6 * s, z), V(1.3 * s, .6 * s, .6 * s), _m('#8a5a2b', .4))
    for i in range(4): S.rs.ell(V(x - .9 * s + i * .6 * s, 1.35 * s, z), V(.3 * s, .22 * s, .26 * s), _m('#e6a93a', .3))
def bus(S, x, z, s=1.0):
    S.rs.box(V(x, 1.2 * s, z), V(3.0 * s, 1.0 * s, 1.1 * s), _m('#ffcc1a', .3))
    for dx in (-1.8, 1.8):
        S.rs.ell(V(x + dx * s, .4 * s, z + 1.0 * s), V(.5 * s, .5 * s, .15 * s), _m('#2a2a30', .5)); S.rs.ell(V(x + dx * s, .4 * s, z - 1.0 * s), V(.5 * s, .5 * s, .15 * s), _m('#2a2a30', .5))
    for i in range(4): S.rs.box(V(x - 2.0 * s + i * 1.3 * s, 1.5 * s, z + 1.12 * s), V(.4 * s, .3 * s, .02), _m('#bfe6ff', .2))
def apples(S, x, z):
    S.rs.box(V(x, .4, z), V(.9, .4, .6), _m('#8a5a2b', .4))
    for i in range(6): S.rs.ell(V(x - .6 + (i % 3) * .6, .95, z - .2 + (i // 3) * .4), V(.2, .2, .2), _m('#d8202a', .3))
def doorbox(S, x, z, col='#d8202a'): S.rs.box(V(x, 1.1, z), V(.6, 1.1, .07), _m(col, .3)); S.rs.ell(V(x + .4, 1.05, z + .08), V(.07, .07, .07), _m('#ffd23f', .3))
def PBT(img, s, t, **k):
    im = img[::-1, ::-1].copy(); im = BT(im, s, t, **k); return im[::-1, ::-1].copy()

@shot('s01')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((-3 + 1.5 * lt / d, 2.4, 8.0), (0, 1.8, 0), 44), ((1.2, 2.2, 5.4 - .5 * lt / d), (.2, 1.9, 0), 38), ((3.0, 1.9, 4.6), (3.4, 1.0, -2.2), 40), ((0, 3.0, 9.0), (0, 4.0, -4), 50)]
    S = Sd(cams[c]); sstreet(S, t); doorbox(S, 3.2, -2.6); doorbox(S, -3.4, -2.6); bread(S, 3.4, -2.2); apples(S, -2.2, -.8)
    crowd(S, t, CRW[:4], 0.0, WAVE, 'happy')
    ch(S, 'otto', (0, 0, 0), .1, SPEECH(t), 'smile', **talk(t)); ch(S, 'pepper', (-1.6, 0, 1.0), .4, WAVE(t), 'happy')
    img = done(S, GR())
    return BT(img, ('EVERYTHING HAS A COLOR', 'RED DOORS', 'YELLOW BREAD', 'BLUE SKY')[c], lt + .2, y=.1, fs=70, col=(255, 235, 60), rot=-3)

@shot('s02')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); k = min(1, t / 2.0)
    cams = [((0, 2.4, 8.0), (0, 1.8, 0), 46), ((-.6, 2.0, 4.0), (-1.6, 1.8, 0), 36), ((-2.2, 1.6, 3.2), (-2.2, .8, -.8), 34)]
    S = Sd(cams[c]); sstreet(S, t); doorbox(S, 3.2, -2.6); doorbox(S, -3.4, -2.6); apples(S, -2.2, -.8)
    crowd(S, t, CRW[:4], 0.0, None, 'shock'); ch(S, 'pepper', (-1.6, 0, 0), .3, SPEECH(t), 'shock', **talk(t))
    img = hk(done(S, GR()), 'r', k)
    return BT(img, ('RED IS GONE', 'WHITE DOORS', 'WHITE APPLES')[c], lt + .2, y=.1, fs=90, col=(255, 70, 70), rot=-3)

@shot('s03')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    k = 0.0 if t < 2.2 else min(1, (t - 2.2) / 1.0)
    cams = [((1.0, 2.2, 5.0), (.4, 1.5, -1.5), 42), ((.6, 1.7, 3.4), (.9, 1.3, -3.0), 38), ((1.4, 2.4, 6.0), (.5, 1.5, -2), 46)]
    S = Sd(cams[c]); sstreet(S, t); doorbox(S, 1.0, -3.0, '#d8202a' if t < 2.2 else '#f4f1ea')
    ch(S, 'bob', (-1.4, 0, .4), .7, dict(C.idle(t), armR=(-1.2, .1, .2)), 'happy', **talk(t)); crowd(S, t, CRW[3:6], 0.0, None, 'neutral')
    img = hk(done(S, GR()), 'r', 1.0)
    if t < 2.2: img = done(S, GR())
    img = BT(img, ('PAINT IT RED', 'RED AGAIN', 'BY LUNCH: WHITE')[c], lt + .2, y=.1, fs=80, col=(255, 235, 60), rot=-3)
    return img

@shot('s04')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); k = min(1, t / 2.0)
    cams = [((0, 2.2, 6.0), (0, 1.0, 0), 44), ((2.0, 1.6, 3.2), (2.2, 1.2, -.6), 34), ((-6, 1.8, 6.0), (-4, 6.0, -18), 64)]
    S = Sd(cams[c]); sstreet(S, t); bread(S, 2.2, -.6); bus(S, -4.0, -3.0)
    S.rs.ell(V(-16, 34, -50), V(5, 5, 5), _m('#ffe14a', .1, 1.0))
    crowd(S, t, CRW[:3], 0.0, None, 'neutral'); ch(S, 'otto', (0, 0, 1.0), .1, C.idle(t), 'worry')
    img = hk(done(S, GR()), 'ry', k)
    return BT(img, ('YELLOW IS GONE', 'THE BREAD', 'THE SUN')[c], lt + .2, y=.1, fs=90, col=(255, 70, 70), rot=-3)

@shot('s05')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [((-2.0 + t * .5, 1.2, 4.0), (-1.0 + t * .8, .2, -4), 46), ((1.5, 2.2, 3.0 - lt * .5), (0, .3, -3), 40)]
    S = Sd(cams[c]); sstreet(S, t)
    for i in range(14):
        S.rs.box(V(-1.0 + .5 * math.sin(i * .9), .03, 2.0 - i * .9), V(.05, .02, .5), GRAYL, Ry(.3 * math.sin(i * .9)))
    ch(S, 'otto', (-.5 + t * .3, 0, 1.5 - t * .8), PI * .98, C.walk(t * 1.2), 'worry')
    img = paperfx(hk(done(S, GR()), 'ry', 1.0), .25)
    return BT(img, ('A GRAY LINE', 'A PENCIL MARK')[c], lt + .2, y=.1, fs=90, col=(255, 235, 60), rot=-3)

@shot('s06')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); k = ease(t / (T_ * .6))
    cams = [((0, 2.6, 8.0), (0, 2.0, 0), 46), ((-4, 2.4, 6.0), (0, 3.0, -4), 54), ((3, 8, 14), (0, 2, -2), 56)]
    S = Sd(cams[c]); sstreet(S, t); crowd(S, t, CRW[:4], 0.0, None, 'shock'); ch(S, 'otto', (0, 0, 0), .1, dict(C.idle(t), head=(-.3, 0, 0)), 'shock')
    img = hk(done(S, GR()), 'ryb', 1.0)
    img = paperfx(img, k)
    return BT(img, ('BLUE FADES', 'ONLY OUTLINES', 'BLACK ON WHITE')[c], lt + .2, y=.1, fs=90, col=(40, 40, 60), rot=-3)

@shot('s07')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((2.0, 2.2, 3.4), (0, 2.0, 0), 38), ((3.4, 1.9, .6), (0, 1.8, -.9), 34), ((0, 2.2, 3.0), (0, 1.9, 0), 32)]
    S = Sd(cams[c]); sstreet(S, t)
    if c == 1: S.rs.box(V(0, 1.6, -1.4), V(2.0, 1.6, .1), _m('#d9c8ff', .4)); S.rs.box(V(.5, 1.5 - .5 * (lt / d), -1.28), V(.07, .5 + .5 * (lt / d), .02), _m('#6a6a74', .5))
    ch(S, 'otto', (0, 0, -.7 if c == 1 else 0), PI if c == 1 else PI * .2, dict(C.idle(t), armR=(-1.5, .1, .3)) if c < 2 else C.shock_pose(t), 'worry' if c < 2 else 'shock')
    img = paperfx(hk(done(S, GR()), 'ryb', 1.0), 1.0)
    return BT(img, ('I TOUCH A HOUSE', 'SMUDGED', "WE'RE A DRAWING")[c], lt + .2, y=.1, fs=80, col=(40, 40, 60), rot=-3)

@shot('s08')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sd([((0, 2.2, 5.6), (0, 1.8, 0), 44), ((-1.0, 3.0, 8.0), (0, 1.2, -1), 52)][c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 1.0), 0, dict(SPEECH(t), armL=(-1.9, .5, .2), armR=(-1.9, .5, .2)), 'shout', **talk(t))
    crowd(S, t, CRW, 0, lambda tt: C.cheer(tt) if hasattr(C, 'cheer') else C.idle(tt), 'laugh')
    img = paperfx(hk(done(S, GR()), 'ryb', 1.0), 1.0)
    if t > T_ * .55:
        h_, w_ = img.shape[:2]; a = .05 * math.sin((t - T_ * .55) * 11) * min(1, (t - T_ * .55) / .4)
        M = cv2.getRotationMatrix2D((w_ / 2, h_ / 2), math.degrees(a), 1.1); img = cv2.warpAffine(img, M, (w_, h_), borderMode=cv2.BORDER_REFLECT)
    return BT(img, ('WE ARE A DRAWING!', 'THE LINES SHAKE')[c], lt + .2, y=.1, fs=76, col=(255, 70, 70), rot=-3, shake=(c == 1))

@shot('s09')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); ey = 30 - 26 * ease(t / 1.6)
    cams = [((0, 3.0, 14.0), (0, 8.0, -2), 58), ((0, 2.4, 8.0), (0, 2.0, -2), 48), ((-2, 3.0, 10.0), (0, 2.0, -2), 54)]
    S = Sd(cams[c]); sstreet(S, t); eraser(S, (-8 + 16 * ease((t - 1.6) / 4.2), ey, -3), 1.2)
    crowd(S, t, CRW[:4], 0.0, None, 'shock')
    img = paperfx(hk(done(S, GR()), 'ryb', 1.0), 1.0)
    if t > 1.6: img = wipe(img, ease((t - 1.6) / 4.2) * .9, 'x')
    return BT(img, ('A GIANT ERASER', 'BAKERY: GONE', 'SCHOOL. PARK. GONE.')[c], lt + .2, y=.1, fs=76, col=(255, 70, 110), rot=-3)

@shot('s10')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.0, -6.0), (0, 1.8, 6.0), 50), ((3, 2.4, 6), (0, 1.2, 0), 52), ((0, 1.4, 4.0), (0, 1.4, -4), 56)]
    S = Sd(shk(cams[c], .08, t)); sstreet(S, t)
    for i, (x, z) in enumerate(CRW): ch(S, ['c1', 'c2', 'c3', 'c5', 'c9', 'c10'][i], (x * .6, 0, 2.0 + z * .4 + 5 * t / T_), PI * .9 if c != 0 else 0.0, C.walk(t * 2 + i), 'shock')
    ch(S, 'otto', (0, 0, 1.0 + 5 * t / T_), PI * .9 if c != 0 else 0.0, C.walk(t * 2), 'shock')
    img = paperfx(hk(done(S, GR()), 'ryb', 1.0), 1.0)
    img = wipe(img, min(.95, .15 + t / T_ * .7), 'y')
    return BT(img, ('RUN!', 'THE STREET VANISHES', 'STEP BY STEP')[c], lt + .2, y=.1, fs=90, col=(255, 70, 110), rot=-3, shake=1)

@shot('s11')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 4.0, 18.0), (0, 9, -8), 62), ((9, 3.0, 8.0), (0, 10, -8), 54), ((-7, 2.0, 10.0), (1, 11, -8), 60)]
    S = Sd(cams[c], .8); S.rs.box(V(0, -.02, 0), V(60, .02, 60), _m('#e8e5dd', .6))
    pencil(S, (0 + 1.0 * math.sin(t * 3), 10 + .3 * math.sin(t * 6), -8), .5 + .15 * math.sin(t * 3), 9.0, 1.4)
    ch(S, 'otto', (0, 0, 2.0), 0, dict(C.idle(t), head=(-.5, 0, 0)), 'shock')
    img = paperfx(done(S, PAPER()), .85)
    return BT(img, ('A GIANT PENCIL', 'ABOVE THE PAPER', 'IT IS WRITING')[c], lt + .2, y=.1, fs=84, col=(40, 40, 60), rot=-3)

@shot('s12')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [((3.0, 9.0, 7.0), (0, 8.6, 0), 40), ((.9, 9.6, 2.6), (0, 9.5, 0), 28)]
    S = Sd(cams[c], .8); S.rs.box(V(0, -.02, 0), V(60, .02, 60), _m('#e8e5dd', .6))
    S.rs.cap(V(0, 0, -.5), V(0, 8.0, -.5), .12, _m('#2a4a3a', .4)); S.rs.ell(V(0, 8.0, -.2), V(.9, .12, .9), _m('#fff2b0', .2, .8))
    ch(S, 'otto', (0, 8.0, 0), 0, dict(C.idle(t), armR=(-1.2, .2, .3)), 'smile')
    img = paperfx(done(S, PAPER()), .8)
    img = img if c == 0 else img
    return PBT(img, 'CHAPTER TWO', lt + .1, y=.25, fs=110, col=(255, 70, 70), rot=0) if c == 1 else BT(img, 'READ IT UPSIDE DOWN', lt + .2, y=.1, fs=64, col=(40, 40, 60), rot=-3)

@shot('s13')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sd([((0, 2.2, 5.0), (0, 1.8, 0), 40), ((0, 5, 16.0), (0, 9, -8), 60)][c], .8); S.rs.box(V(0, -.02, 0), V(60, .02, 60), _m('#e8e5dd', .6))
    pencil(S, (0, 10, -8), .5, 9.0, 1.4)
    ch(S, 'otto', (0, 0, 1.0), 0, dict(SPEECH(t), armL=(-1.9, .5, .2), armR=(-1.9, .5, .2)), 'shout', **talk(t))
    img = paperfx(done(S, PAPER()), .8)
    return BT(img, ("DON'T ERASE US!", 'THE PENCIL STOPS')[c], lt + .2, y=.1, fs=84, col=(255, 70, 70), rot=-3, shake=(c == 0))

@shot('s14')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2); bl = 1.0 if (t % 2.2) > 2.0 else 0.0
    S = Sd([((0, 3, 12.0), (0, 12, -6), 58), ((0, 5, 14.0), (0, 13, -8), 52)][c], .8); S.rs.box(V(0, -.02, 0), V(60, .02, 60), _m('#e8e5dd', .6))
    eye(S, (0, 16, -8.0), 2.6, blink=bl, look=(0, -.8))
    ch(S, 'otto', (0, 0, 1.0), 0, dict(C.idle(t), head=(-.5, 0, 0)), 'shock')
    img = paperfx(done(S, PAPER()), .75)
    return BT(img, ('"MOM!"', 'THE LITTLE DRAWINGS ARE TALKING!')[c], lt + .1, y=.1, fs=(120 if c == 0 else 54), col=(255, 70, 70), rot=-3, shake=1)

@shot('s15')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 5, 18.0), (0, 8.0, -4), 60), ((-1, 3.0, 12.0), (0, 4.0, -4), 54), ((5, 3.0, 11.0), (0, 4.0, -4), 54)]
    S = Sd(cams[c], .8); S.rs.box(V(0, -.02, 0), V(60, .02, 60), _m('#e8e5dd', .6))
    k = ease(t / (T_ * .6))
    pencil(S, (3, 12 - 6 * k, -4), .5 + .0, 9.0, 1.2)
    S.rs.box(V(-2.4, 4 * k, -4), V(.2, 4 * k, .1), _m('#d8202a', .3)); S.rs.box(V(2.4, 4 * k, -4), V(.2, 4 * k, .1), _m('#d8202a', .3))
    S.rs.box(V(0, 8 * k, -4), V(2.6, .2, .1), _m('#d8202a', .3)); S.rs.box(V(0, 4 * k, -4.05), V(2.4 * min(1, k * 1.3), 4 * k, .04), _m('#e63a3a', .3))
    if k > .7: S.rs.box(V(0, 9.0, -3.9), V(1.5, .5, .06), _m('#ffffff', .3))
    ch(S, 'otto', (-4, 0, 1.0), .4, dict(C.idle(t)), 'shock')
    img = paperfx(done(S, PAPER()), .7)
    img = BT(img, ('THE ERASER LIFTS', 'A BIG RED DOOR', 'EXIT')[c], lt + .2, y=.1, fs=90, col=(255, 70, 70), rot=-3)
    return img

@shot('s16')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sd([((0, 2.0, 8.0), (0, 2.2, -4), 46), ((2.6, 1.8, 2.0), (0, 1.8, -3), 40)][c], .8); S.rs.box(V(0, -.02, 0), V(60, .02, 60), _m('#e8e5dd', .6))
    S.rs.box(V(0, 2, -4), V(1.6, 2.0, .1), _m('#e61a1a', .3))
    ch(S, 'otto', (0, 0, 1.5 - 5.0 * ease(t / 2.4)), PI, C.walk(t * 2), 'happy')
    k = max(0.0, min(1, (t - 1.8) / 2.0))
    img = paperfx(done(S, PAPER()), .7 * (1 - k))
    img = img if k < .01 else cv2.addWeighted(img, 1, np.full_like(img, 255), .3 * (1 - abs(k - .5) * 2), 0)
    return BT(img, ('I RUN THROUGH IT', 'COLOR FLOODS BACK')[c], lt + .2, y=.1, fs=80, col=(255, 235, 60), rot=-3)

@shot('s17')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sd([((-2, 2.4, 8.0 - lt), (0, 1.8, 0), 44), cface(0, 0, d=lerp(3.4, 2.4, min(1, t / 6)), fov=36, up=-.15)][c]); sstreet(S, t); doorbox(S, 3.2, -2.6); bread(S, 2.2, -.6); apples(S, -2.2, -.8)
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t), 'smile', **talk(t)); crowd(S, t, CRW[:4], 0, WAVE, 'happy')
    img = done(S, GR())
    if c == 0: img = BT(img, 'ALL COLORS BACK', lt + .2, y=.1, fs=90, col=(255, 235, 60), rot=-3)
    else:
        img = BT(img, 'WHO DREW YOU?', lt + .1, y=.1, fs=100, col=(255, 70, 70), rot=-2)
        img = comment_bubble(img, 'Tell me in the comments', min(1, lt / .4), 60, 330)
    return img
