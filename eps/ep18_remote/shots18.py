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


# ---- EP18 "THE REMOTE"
from PIL import Image as _I, ImageDraw as _D, ImageFont as _F
_FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
def ptext(img, txt, cx, cy, size=60, col=(255, 255, 255), stroke=5):
    im = _I.fromarray(img); d = _D.Draw(im); f = _F.truetype(_FONT, size)
    d.text((cx, cy), txt, font=f, fill=col, anchor='mm', stroke_width=stroke, stroke_fill=(20, 20, 30))
    return np.array(im)
def frozen(img, k=1.0):
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY); g3 = np.stack([g] * 3, -1)
    o = cv2.addWeighted(img, 1 - .55 * k, g3, .55 * k, 0)
    tint = np.zeros_like(o); tint[:] = (150, 190, 255)
    o = cv2.addWeighted(o, 1 - .22 * k, tint, .22 * k, 0)
    H, W = o.shape[:2]
    cv2.rectangle(o, (W - 110, 60), (W - 90, 110), (255, 255, 255), -1); cv2.rectangle(o, (W - 75, 60), (W - 55, 110), (255, 255, 255), -1)
    return o
def recdot(img, t):
    if int(t * 2) % 2 == 0: cv2.circle(img, (60, 70), 16, (255, 40, 40), -1, cv2.LINE_AA)
    return ptext(img, 'REC', 140, 70, 34, (255, 255, 255), 3)
def menu(img, sel, k=1.0):
    H, W = img.shape[:2]; ov = img.copy()
    names = ['PLAY', 'PAUSE', 'REWIND', 'SKIP']
    for i, n in enumerate(names):
        y0 = int(H * .22 + i * 118); on = (i == sel)
        cv2.rectangle(ov, (90, y0), (W - 90, y0 + 98), (255, 235, 60) if on else (30, 30, 50), -1, cv2.LINE_AA)
    img = cv2.addWeighted(img, 1 - .85 * k, ov, .85 * k, 0)
    for i, n in enumerate(names):
        y0 = int(H * .22 + i * 118); on = (i == sel)
        img = ptext(img, n, W // 2, y0 + 49, 52, (20, 20, 30) if on else (255, 255, 255), 0 if on else 3)
    return img
def spinner(img, t, cx=None, cy=None, r=60):
    H, W = img.shape[:2]; cx = cx or W // 2; cy = cy or int(H * .45)
    cv2.circle(img, (cx, cy), r, (255, 255, 255), 8, cv2.LINE_AA)
    a = int(t * 360 * 1.5) % 360
    cv2.ellipse(img, (cx, cy), (r, r), 0, a, a + 90, (255, 70, 70), 12, cv2.LINE_AA)
    return img
def arrows(img, d, k):
    H, W = img.shape[:2]; y = int(H * .88); x0 = W // 2
    for j in range(2):
        x = x0 + d * (j * 70 - 35)
        pts = np.array([[x - d * 30, y - 38], [x - d * 30, y + 38], [x + d * 30, y]], np.int32)
        cv2.fillPoly(img, [pts], (255, 255, 255), cv2.LINE_AA)
    cv2.rectangle(img, (60, int(H * .94)), (W - 60, int(H * .94) + 10), (255, 255, 255), 2)
    cv2.circle(img, (int(60 + (W - 120) * k), int(H * .94) + 5), 14, (255, 70, 70), -1, cv2.LINE_AA)
    return img
def screen_edge(img, k):
    H, W = img.shape[:2]; m = 26
    cv2.rectangle(img, (m, m), (W - m, H - m), (255, 255, 255), 3 if k < 1 else 5)
    for (x, y, dx, dy) in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        cv2.line(img, (x, y), (x + dx * 60, y), (255, 70, 70), 6); cv2.line(img, (x, y), (x, y + dy * 60), (255, 70, 70), 6)
    return img
def remote(S, y, ox=0.0):
    S.rs.box(V(ox, y, 1.0), V(1.7, .35, 4.2), _m('#8a8a98', .4)); S.rs.ell(V(ox, y - .4, -.6), V(.9, .3, .9), _m('#e61a1a', .3, .6))
    S.rs.ell(V(ox - .8, y - .35, 1.6), V(.4, .2, .4), _m('#2a6ad8', .3)); S.rs.ell(V(ox + .8, y - .35, 1.6), V(.4, .2, .4), _m('#2fa84a', .3)); S.rs.ell(V(ox, y - .35, 2.8), V(.4, .2, .4), _m('#ffd23f', .3))
def thumb(S, y, gap=2.0, ox=0.0):
    S.rs.cap(V(ox, y - 1.4 - gap - 9, -.6), V(ox, y - 1.4 - gap, -.6), 1.0, _m('#f2c9a0', .4)); S.rs.ell(V(ox, y - 1.3 - gap, -.6), V(1.05, .5, 1.05), _m('#f2c9a0', .4))
def pie(S, x, y, z): S.rs.cap(V(x, y, z), V(x, y + .18, z), .45, _m('#d9a05b', .4)); S.rs.ell(V(x, y + .2, z), V(.4, .08, .4), _m('#8a3a2a', .4))
def birds(S, t, y=6.0):
    for i in range(5): S.rs.ell(V(-6 + i * 3.0, y + (i % 2) * 1.4, -4 - i), V(.35, .12, .22), _m('#2a2a30', .4)); S.rs.ell(V(-6 + i * 3.0 - .3, y + (i % 2) * 1.4 + .1, -4 - i), V(.3, .05, .2), _m('#2a2a30', .4))
FZ = lambda: C.idle(0)

@shot('s01')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((-3 + 1.5 * lt / d, 2.6, 8.0), (0, 2.4, 0), 44), ((1.2, 2.2, 5.4), (.2, 3.4, 0), 40), ((3.0, 1.9, 4.6), (3.4, 1.0, -2.2), 40), ((0, 3.0, 9.0), (0, 4.0, -4), 50)]
    S = Sg(cams[c]); sstreet(S, t); birds(S, t, 5.0 + .0)
    crowd(S, 0, CRW[:5], 0.0, None, 'neutral'); ch(S, 'otto', (0, 0, 0), .1, FZ(), 'neutral'); ch(S, 'pepper', (-1.6, 0, 1.0), .4, FZ(), 'neutral')
    img = done(S, GR())
    img = frozen(img, min(1, t / 1.5))
    return Ttext(img, ('EVERYTHING FREEZES', 'EXACTLY ONE MINUTE', 'BIRDS STOP IN THE AIR', 'NOBODY NOTICES')[c], lt, fs=78, col=(255, 235, 60))

@shot('s02')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.4, 8.0), (0, 1.8, 0), 46), ((-2.4 + 3.0 * lt / d, 1.8, 4.4), (0, 1.5, -1), 40), ((0, 6.0, 9.0), (0, 1.0, -1), 56)]
    S = Sg(cams[c]); sstreet(S, t)
    crowd(S, 0, CRW, 0.0, None, 'neutral')
    ch(S, 'otto', (-2.0 + t * .6, 0, 2.0), PI * .1, C.walk(t * 1.3), 'happy')
    img = frozen(done(S, GR()), 1.0)
    return Ttext(img, ('EXCEPT ME', 'ONLY I CAN MOVE', 'FROZEN TOWN')[c], lt, fs=88, col=(255, 235, 60))

@shot('s03')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4)
    cams = [((-1.0, 1.8, 4.0), (-1.6, 1.5, 0), 36), ((1.4, 1.9, 3.6), (1.6, 1.8, 0), 34), cface(-1.6, 0, d=2.6, fov=32, up=-1.5), ((0, 2.6, 7.0), (0, 1.8, 0), 44)]
    cm = cams[c]
    S = Sg(cm); sstreet(S, t)
    ch(S, 'pepper', (-1.6, 0, 0), .2, dict(FZ(), armR=(-1.0, .2, .3)), 'happy'); pie(S, -1.0, 1.2, .5)
    ch(S, 'bob', (1.6, 0, 0), -.2, dict(C.shock_pose(0)), 'shock')
    crowd(S, 0, CRW[2:5], 0, None, 'neutral'); ch(S, 'otto', (0, 0, 1.4), 0, dict(WAVE(t)), 'smile')
    img = frozen(done(S, GR()), 1.0)
    if c == 2:
        H, W = img.shape[:2]; cv2.ellipse(img, (int(W * .47) - 45, int(H * .745)), (46, 18), 12, 0, 360, (25, 25, 30), -1, cv2.LINE_AA); cv2.ellipse(img, (int(W * .47) + 45, int(H * .745)), (46, 18), -12, 0, 360, (25, 25, 30), -1, cv2.LINE_AA)
    return Ttext(img, ('STUCK HOLDING A PIE', 'STUCK IN A SNEEZE', 'I DRAW MUSTACHES', 'THEY NEVER FIND OUT')[c], lt, fs=72, col=(255, 235, 60))

@shot('s04')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.0, 5.0), (0, 2.0, 0), 38), ((2, 1.6, 4.0), (0, 14, -30), 58), ((0, 1.4, 3.0), (0, 20, -40), 62)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), .1, dict(FZ(), head=(-.6, 0, 0)), 'worry')
    if c > 0: S.rs.ell(V(0, 24, -40), V(.8, .8, .8), _m('#ff2a2a', .2, 1.0 if int(t * 2) % 2 == 0 else .1))
    img = frozen(done(S, GR()), 1.0)
    if c > 0: img = recdot(img, t)
    return Ttext(img, ('SOMETHING NEW', 'A TINY RED LIGHT', 'LIKE A RECORDING LIGHT')[c], lt, fs=80, col=(255, 70, 70))

@shot('s05')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    ty = 14.0
    cams = [((6, 2.0, 8.0), (0, 8.0, 0), 50), ((4.0, 9 + 5 * lt / d, 7.0), (0, 12 + 5 * lt / d, 0), 44), ((0, 15.5, 5.0), (0, 26.0, -30), 58)]
    S = Sg(cams[c]); sstreet(S, t)
    S.rs.box(V(0, ty / 2, 0), V(1.8, ty / 2, 1.8), _m('#c98a4a', .5)); S.rs.ell(V(0, ty - 3, 1.85), V(1.2, 1.2, .1), _m('#fff8ee', .3)); S.rs.box(V(0, ty - 3, 1.95), V(.06, .5, .02), _m('#2a2a30', .4))
    S.rs.box(V(0, ty + .1, 0), V(2.2, .2, 2.2), _m('#7a4a2a', .5))
    ch(S, 'otto', (0, ty + .2, .3), 0, dict(FZ(), armR=(-2.2, .3, .3)) if c == 2 else C.walk(t * 1.6), 'worry')
    img = frozen(done(S, GR()), 1.0)
    if c == 2: img = screen_edge(img, lt / d)
    return Ttext(img, ('THE CLOCK TOWER', 'HIGHER AND HIGHER', 'THE EDGE OF A SCREEN')[c], lt, fs=80, col=(255, 235, 60))

@shot('s06')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 1.8, 3.0), (0, 1.8, 0), 34), cface(0, 0, d=3.0, fov=34, up=-.1), ((0, 2.6, 8.0), (0, 2.0, 0), 48)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), .2, dict(FZ(), armR=(-1.8, .2, .4)), 'shock'); crowd(S, 0, CRW[:3], 0, None, 'neutral')
    img = frozen(done(S, GR()), 1.0)
    img = menu(img, [0, 1, 2, 3][min(3, int(t / T_ * 4.5))] if c > 0 else -1, min(1, t / .4))
    return Ttext(img, ('I TOUCH IT', 'A GIANT MENU', 'PLAY PAUSE REWIND SKIP')[c], lt, fs=70, col=(255, 235, 60))

@shot('s07')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 4); tr = T_ - t
    cams = [((0, 2.6, 8.0), (0, 1.8, 0), 46), ((-1.2, 1.8, 4.4), (1.6, 1.8, 0), 40), ((0.0, 2.4, 7.0), (2.0, 4.0, -3), 46), ((1.0, 2.6, 8.0), (0, 1.8, 0), 46)]
    S = Sg(cams[c]); sstreet(S, t)
    for i, (x, z) in enumerate(CRW[:5]): ch(S, ['c1', 'c2', 'c3', 'c5', 'c9'][i], (x + .12 * (t - T_ / 2) * 2, 0, z), -PI * .5, C.walk(-t * 2 + i), 'shock')
    ch(S, 'bob', (1.6, 0, 0), -.2, dict(C.shock_pose(max(0, tr))), 'shock')
    pie(S, 3.5 - 2.5 * ease(t / T_), 1.5 + 3.0 * math.sin(PI * t / T_), -2.0); S.rs.box(V(4.4, 1.2, -2.0), V(1.2, 1.2, 1.2), _m('#4a4a55', .5))
    img = done(S, GR())
    ch_ = img.copy(); img = np.dstack([np.roll(ch_[..., 0], 6, 1), ch_[..., 1], np.roll(ch_[..., 2], -6, 1)])
    img = arrows(img, -1, 1 - t / T_)
    return Ttext(img, ('REWIND', 'EVERYONE WALKS BACKWARD', 'BOB UN-SNEEZES', 'THE PIE FLIES BACK')[c], lt, fs=76, col=(255, 235, 60))

@shot('s08')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 3.0, 11.0), (0, 4.0, -2), 54), ((0, 2.4, 8.0), (0, 2.0, 0), 46), ((-3, 4.0, 9.0), (0, 2.0, -2), 54)]
    S = Sg(cams[c]); sstreet(S, t * 40)
    S.rs.ell(V(-30 * math.cos(t * 2.2), 30 * abs(math.sin(t * 2.2)) + 6, -50), V(5, 5, 5), _m('#ffe14a', .1, 1.0))
    crowd(S, t * 6, CRW[:5], 0, WAVE, 'happy'); ch(S, 'otto', (0, 0, 0), .1, SPEECH(t), 'shock')
    img = done(S, SNW() if c % 2 == 0 else GR())
    if c % 2 == 0: img = snowfx(img, t * 3, 160, 4, 5)
    else:
        for i in range(24): cv2.circle(img, (int((i * 97 + 31) % 720), int(900 + (i * 53) % 340)), 12, [(255, 90, 150), (255, 220, 60), (255, 255, 255)][i % 3], -1, cv2.LINE_AA)
    img = arrows(img, 1, t / T_)
    return Ttext(img, ('SKIP', 'SNOW. FLOWERS. SNOW.', 'YEARS IN SECONDS')[c], lt, fs=84, col=(255, 235, 60))

@shot('s09')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [((0, 2.2, 6.0), (0, 1.8, 0), 40), ((0, 4, 12.0), (0, 14, -6), 58)]
    S = Sg(cams[c], .9); sstreet(S, t)
    crowd(S, 0, CRW[:4], 0, None, 'neutral'); ch(S, 'otto', (0, 0, 0), .1, dict(FZ(), head=(-.4, 0, 0)), 'shock')
    if c == 1: eye(S, (0, 15, -6.0), 3.0, blink=0, look=(0, -.8))
    img = frozen(done(S, GR()), 1.0)
    if c == 0: return Ttext(img, 'I HIT PAUSE', lt, fs=100, col=(255, 235, 60))
    img = comment_bubble(img, '"Dad! Why did the show stop?"', min(1, lt / .3), 40, 380)
    return BT(img, 'A GIANT VOICE', lt + .2, y=.1, fs=84, col=(255, 70, 70), rot=-3, shake=1)

@shot('s10')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); k = ease(t / (T_ * .5))
    cams = [((0, 3.0, 12.0), (0, 14, -2), 58), ((2, 4.0, 9.0), (0, 13, 0), 46), ((0, 2.6, 8.0), (0, 13, 0), 52)]
    S = Sg(shk(cams[c], .06, t), .9); sstreet(S, t)
    ry = 22 - 8 * k; remote(S, ry); thumb(S, ry, 3.0 + .5 * math.sin(t * 3))
    crowd(S, 0, CRW[:3], 0, None, 'neutral'); ch(S, 'otto', (0, 0, 2.0), 0, C.shock_pose(t), 'shock')
    img = frozen(done(S, GR()), .6)
    return Ttext(img, ('A GIANT REMOTE', 'A RED BUTTON', 'DELETE')[c], lt, fs=(110 if c == 2 else 84), col=(255, 70, 70), shake=1)

@shot('s11')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3); k = ease(t / T_)
    cams = [((0, 2.0, 5.0), (0, 2.0, 0), 38), ((2, 4.0, 9.0), (0, 13, 0), 46), ((0, 1.8, 3.4), (0, 8, 0), 44)]
    S = Sg(shk(cams[c], .15, t), .9); sstreet(S, t)
    remote(S, 14); thumb(S, 14, 5.0 * (1 - k))
    ch(S, 'otto', (0, 0, 1.0), 0, dict(SPEECH(t), armL=(-1.9, .5, .2), armR=(-1.9, .5, .2)), 'shout', **talk(t))
    img = frozen(done(S, GR()), .6)
    return Ttext(img, ('WAIT!', 'WE ARE ALIVE!', 'NOBODY HEARS ME')[c], lt, fs=110 if c < 2 else 84, col=(255, 70, 70), shake=1)

@shot('s12')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 2.2, 7.0), (0, 3.0, 0), 46), ((0, 2.0, 4.0), (0, 2.2, 0), 40), ((0, 3.0, 9.0), (0, 2.0, 0), 50)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, max(0, 3.0 * math.sin(PI * min(1, t / 1.2))), 0), 0, C.cheer(t) if t > 1.2 else dict(FZ(), armR=(-2.4, .2, .3)), 'shout')
    crowd(S, t if t > 1.4 else 0, CRW, 0, WAVE if t > 1.4 else None, 'shock')
    img = done(S, GR())
    img = frozen(img, max(0, 1 - t / 1.4)) if t < 1.4 else img
    if t < 1.6: img = menu(img, 0, 1.0)
    fl = max(0, 1 - abs(t - 1.3) * 4); img = cv2.addWeighted(img, 1 - fl * .8, np.full_like(img, 255), fl * .8, 0)
    return Ttext(img, ('SMASH PLAY!', 'THE TOWN WAKES UP', 'EVERYONE IS CONFUSED')[c], lt, fs=88, col=(255, 235, 60))

@shot('s13')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [cface(-1.6, 0, d=2.8, fov=34, up=-1.5), ((0, 3.0, 12.0), (0, 14, -6), 58)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'pepper', (-1.6, 0, 0), .2, SPEECH(t), 'worry', **talk(t))
    if c == 1: eye(S, (0, 15, -6.0), 3.0, blink=0, look=(0, -.8))
    img = done(S, GR())
    if c == 1: img = spinner(img, t, 360, 640, 110); img = ptext(img, 'BUFFERING...', 360, 800, 66, (255, 255, 255), 5)
    return Ttext(img, ('WHY IS THE SKY', 'BUFFERING?')[c], lt, fs=92, col=(255, 235, 60))

@shot('s14')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [((0, 3.0, 12.0), (0, 12, -6), 58), ((4, 5.0, 12.0), (0, 10, 0), 52), ((0, 4.0, 12.0), (0, 10, -2), 56)]
    S = Sg(cams[c], .9); sstreet(S, t); hand_giant(S, t, .3)
    S.rs.ell(V(0, 18, -6), V(2.4, 1.6, 1.0), _m('#fff8f0', .3))
    ox = 14 * ease(max(0, (t - T_ * .45) / (T_ * .55)))
    img = done(S, GR())
    H, W = img.shape[:2]; cx, cy = W // 2, int(H * .35)
    for i, r_ in enumerate((60, 100, 140)): cv2.ellipse(img, (cx, cy), (r_, r_), 0, 225, 315, (255, 255, 255), 14, cv2.LINE_AA)
    cv2.circle(img, (cx, cy + 20), 14, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.line(img, (cx - 150, cy - 150), (cx + 150, cy + 60), (255, 70, 70), 12, cv2.LINE_AA)
    return Ttext(img, ('"UGH. BAD WIFI."', 'THE HAND LEAVES', 'BAD WIFI')[c], lt, fs=88, col=(255, 70, 70), shake=(c == 0))

@shot('s15')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    cams = [((0, 3.0, 10.0), (0, 2.0, 0), 50), ((0, 2.2, 4.4), (0, 2.0, 0), 38)]
    S = Sg(cams[c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), .1, C.cheer(t), 'happy'); crowd(S, t, CRW[:5], 0, C.cheer, 'happy')
    img = done(S, GR())
    return Ttext(img, ('WE ARE SAVED', 'BY BAD INTERNET')[c], lt, fs=100, col=(255, 235, 60))

@shot('s16')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 3)
    cams = [cface(0, 0, d=lerp(4.0, 2.6, min(1, t / 3)), fov=34, up=-.2), ((0, 2.0, 5.0), (0, 1.8, 0), 34), ((0, 3.0, 12.0), (0, 14, -6), 56)]
    S = Sg(cams[c]); sstreet(S, t)
    if c == 2: eye(S, (0, 15, -6.0), 3.0, blink=0, look=(0, -.8))
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t), 'worry', **talk(t))
    img = done(S, GR())
    if c == 2:
        H, W = img.shape[:2]; cv2.rectangle(img, (W // 2 - 45, 300), (W // 2 - 15, 380), (255, 255, 255), -1); cv2.rectangle(img, (W // 2 + 15, 300), (W // 2 + 45, 380), (255, 255, 255), -1)
    return Ttext(img, ('ARE YOU WATCHING US?', 'OR DID YOU PRESS PAUSE?', 'WHO HOLDS THE REMOTE?')[c], lt, fs=64, col=(255, 235, 60))

@shot('s17')
def _(u, t, T_):
    c, lt, d = sub(t, T_, 2)
    S = Sg([((-2, 2.4, 8.0 - lt), (0, 1.8, 0), 44), cface(0, 0, d=lerp(3.4, 2.4, min(1, t / 6)), fov=36, up=-.15)][c]); sstreet(S, t)
    ch(S, 'otto', (0, 0, 0), 0, SPEECH(t) if t < T_ - 1.8 else FZ(), 'smile', **talk(t)); crowd(S, t if t < T_ - 1.8 else 0, CRW[:4], 0, WAVE, 'happy')
    img = done(S, GR())
    if c == 0: img = Ttext(img, 'DID THIS VIDEO FREEZE?', lt, fs=70, col=(255, 235, 60))
    else:
        img = BT(img, 'WHO PRESSED PAUSE?', lt + .1, y=.1, fs=80, col=(255, 70, 70), rot=-2)
        img = comment_bubble(img, 'Tell me in the comments', min(1, lt / .4), 60, 330)
    if t > T_ - 1.8: img = spinner(img, t, 640, 100, 38)
    return img
