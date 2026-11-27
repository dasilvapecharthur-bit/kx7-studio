
# =============================================================== EP9 "THE SHADOWS"
from PIL import ImageFont
def glitch(img, k=1.0, seed=0):
    if k <= 0: return img
    rnd = np.random.RandomState(seed); im = img.copy(); H_ = im.shape[0]
    sh = int(10 * k)
    im[..., 0] = np.roll(img[..., 0], sh, 1); im[..., 2] = np.roll(img[..., 2], -sh, 1)
    for i in range(int(6 * k)):
        y0 = rnd.randint(0, H_ - 40); h = rnd.randint(8, 40)
        im[y0:y0 + h] = np.roll(im[y0:y0 + h], rnd.randint(-40, 40), 1)
    return im
def W_(sh, w, n=0, d=None): return wt(sh, w, n, default=d)
EYE_H = {'otto': 2.5, 'mia': 2.02, 'bob': 2.56, 'pepper': 2.16, 'mayor': 2.5, 'timmy': 1.72, 'c5': 2.5, 'c9': 2.38, 'c10': 2.62, 'c1': 2.5, 'c13': 2.55, 'c3': 2.5, 'c15': 2.5}
SHX = dict(open=0, mouth=0, smile=0)

def done(S, g=None): return sat(out(S, g, dof=(9.0, .1)), 1.15)
EATP = lambda t: dict(armR=(-1.25, .2, 1.9 + .35 * math.sin(t * 14)), armL=(-1.0, .2, 1.6), head=(0, -.05, .1 * math.sin(t * 14)))
def bite_cake(S, pos, yaw, t, s=.45):
    R = Ry(yaw); P = np.asarray(pos, f32)
    cake(S, P + R @ V(.0, 2.2 + .1 * math.sin(t * 14), 1.25), s * 1.9)
def tongue(S, pos, yaw, sc_=.86, t=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.ell(P + R @ V(0, 2.1 * sc_, .8 * sc_ + .1 * math.sin(t * 12)), V(.13, .08, .42), _m('#ff6fa0', .3), R)
def gday(cam, sun=(-.5, .55, .7), env='morning', k=1.35, fill=.4):
    S = sc(cam, env, sun=sun); strong_sun(S, k, fill); return S
def gnight(cam, sun=(.3, .7, .6)):
    return sc(cam, 'night', sun=sun)
def on_plane_z(S, P, wz):
    L = S.L.sun; P = np.asarray(P, f32); return P - L * ((P[2] - wz) / L[2])
def on_ground(S, P):
    L = S.L.sun; P = np.asarray(P, f32); return P - L * (P[1] / L[1])
def wallz(S, x, z, w, h, col='#f6e2b8'):
    S.rs.box(V(x, h, z), V(w, h, .12), _m(col, .2))
def actor(S, nm, pos, yaw=0.0, pose=None, expr='neutral', cast=True, ex=None, t=0.0, **kw):
    """visible character; cast=False -> no shadow"""
    f = lambda: ch(S, nm, pos, yaw, C.idle(t) if pose is None else pose, expr, ex=ex, **kw)
    if cast: f()
    else: no_cast(S, f)
def caster(S, nm, pos, yaw=0.0, pose=None, extra=None, t=0.0, **kw):
    """invisible body whose SHADOW is drawn (the living shadow)"""
    def f():
        ch(S, nm, pos, yaw, C.idle(t) if pose is None else pose, 'neutral', **kw)
        if extra: extra()
    caster_only(S, f)
def shfig(S, nm, pos, yaw=0.0, pose=None, t=0.0, eyes=None, k=1.0, **kw):
    """standing living shadow figure (pitch-black body, glowing eyes added in 2D via eyes list)"""
    ch(S, shadow_cast(nm), pos, yaw, C.idle(t) if pose is None else pose, 'sleep', ex=SHX, **kw)
    if eyes is not None: eyes.append((pos, yaw, EYE_H.get(nm, 2.4) * kw.get('sc', 1.0), nm, k))
def draw_eyes(img, S, eyes):
    for pos, yaw, h, nm, k in eyes:
        if nm == 'otto': img = rings2d(img, S, pos, yaw, h, k)
        else: img = eyes2d(img, S, pos, yaw, h, 1.0, k)
    return img
def rings2d(img, S, pos, yaw, h, k=1.0):
    """Otto's shadow: glowing round glasses rings"""
    R = Ry(yaw); P = np.asarray(pos, f32); im = img.copy()
    for sx in (-1, 1):
        try: x, y, d = proj(S, P + R @ V(sx * .21, h - .03, .6))
        except Exception: continue
        r = max(3, int(120 / max(d, .5)))
        cv2.ellipse(im, (int(x), int(y)), (r, r), 0, 0, 360, (250, 250, 255), max(2, r // 4), cv2.LINE_AA)
    glow = cv2.GaussianBlur(cv2.subtract(im, img), (0, 0), 6)
    res = cv2.add(im, (glow * .9).astype(np.uint8))
    return cv2.addWeighted(img, 1 - k, res, k, 0) if k < 1 else res
def blot2d(img, pts, col, r):
    im = img.copy()
    for x, y in pts: cv2.ellipse(im, (int(x), int(y)), (int(r * 1.5), int(r * .6)), 0, 0, 360, col, -1, cv2.LINE_AA)
    return im
def wall_mark(img, S, P, wz, col=(255, 110, 170), r=10, rx=1.6, ry=.55, ang=0):
    """2D mark (tongue...) where a 3D point's shadow lands on a wall plane z=wz"""
    try: x, y, d = proj(S, on_plane_z(S, P, wz))
    except Exception: return img
    im = img.copy(); rr = max(3, int(r * 8 / max(d, 1)))
    cv2.ellipse(im, (int(x), int(y)), (int(rr * rx), int(rr * ry)), ang, 0, 360, col, -1, cv2.LINE_AA)
    return im
def wall_eye(img, S, pos, yaw, h, wz, sz=20):
    R_ = Ry(yaw); P = np.asarray(pos, f32) + R_ @ V(0, h, .38)
    try: x, y, d = proj(S, on_plane_z(S, P, wz))
    except Exception: return img
    im = img.copy(); r = max(3, int(sz * 9 / max(d, 1)))
    cv2.ellipse(im, (int(x), int(y)), (r, int(r * 1.3)), 0, 0, 360, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.circle(im, (int(x), int(y)), max(1, r // 2), (20, 10, 20), -1, cv2.LINE_AA)
    return im
def cyan(img, k=.3): return grade(img, (60, 220, 255), k)
def redg(img, k=.3): return grade(img, (255, 50, 40), k)
def nightg(img, k=.2): return grade(img, (90, 80, 220), k)
def flashw(img, k):
    return (img.astype(np.float32) * (1 - k) + 255 * k).astype(np.uint8) if k > 0 else img
def fb(sz): return ImageFont.truetype(FB, sz)
def stamp(img, txt, lt, y=.2, fs=110, col=(230, 40, 40), rot=-8):
    return BT(img, txt, lt, y=y, fs=fs, col=col, rot=rot, shake=1)
def countdown(img, n, t=0.0, pulse_t=None, y=.11):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    s_ = 1.0
    if pulse_t is not None and 0 <= t - pulse_t < .3: s_ = 1 + .35 * (1 - (t - pulse_t) / .3)
    R = int(100 * s_); cx, cy = W // 2, int(H * y) + 20
    d.ellipse((cx - R - 10, cy - R - 10, cx + R + 10, cy + R + 10), fill=(20, 16, 30, 255))
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 70, 70, 255))
    d.pieslice((cx - R + 12, cy - R + 12, cx + R - 12, cy + R - 12), -90, -90 + 36 * max(0, n), fill=(255, 150, 150, 255))
    d.ellipse((cx - R + 30, cy - R + 30, cx + R - 30, cy + R - 30), fill=(255, 70, 70, 255))
    d.text((cx, cy + 4), str(max(0, n)), font=fb(int(R * 1.05)), fill=(255, 255, 255, 255), anchor='mm', stroke_width=4, stroke_fill=(120, 0, 0, 255))
    return np.array(pim.convert('RGB'))
def comment_bubble(img, txt, k, x, y):
    if k <= 0: return img
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim)
    f = fb(30); w = int(d.textlength(txt, font=f)) + 70; h = 64
    x = int(x + (1 - min(1, k * 1.6)) * 500); y = int(y)
    d.rounded_rectangle((x, y, x + w, y + h), 30, fill=(255, 255, 255, 240), outline=(30, 20, 38, 255), width=4)
    d.ellipse((x + 12, y + 14, x + 48, y + 50), fill=(255, 190, 60, 255))
    d.text((x + 58, y + h // 2), txt, font=f, fill=(30, 20, 38, 255), anchor='lm')
    return np.array(pim.convert('RGB'))
def screen_big(lines, size=(960, 540), bg='#06121a', fg='#bff4ff', fs=92):
    key = 'sb_' + '|'.join(lines)
    def mk():
        im = Image.new('RGB', size, bg); d = ImageDraw.Draw(im)
        y = size[1] // 2 - (len(lines) * (fs + 20)) // 2
        for ln in lines:
            d.text((size[0] // 2, y), ln, font=fnt(fs), fill=fg, anchor='ma'); y += fs + 20
        rnd = random.Random(3)
        for i in range(30):
            x = rnd.randint(0, size[0]); d.line((x, 0, x + rnd.randint(-8, 8), size[1]), fill=(40, 70, 80), width=1)
        return im
    return getimg(key, mk)

# ---- render-to-texture "movie of us" frames (cached per worker)
_MOV = {}
def movie_frame(kind):
    if kind in _MOV: return _MOV[kind]
    if kind == 'otto':
        S = sc(((0, 2.6, 6.5), (0, 2.3, 0), 40), 'morning'); day(S, 0)
        ch(S, 'otto', (0, 0, 0), 0, C.idle(0), 'neutral')
    elif kind == 'mia':
        S = sc(((0, 2.1, 5.6), (0, 1.85, 0), 40), 'morning'); day(S, 0)
        ch(S, 'mia', (0, 0, 0), 0, C.idle(0), 'smile')
    else:
        S = sc(((0, 2.4, 9), (0, 1.6, 0), 50), 'morning'); day(S, 0)
        ch(S, 'otto', (-.8, 0, 0), .2, C.walk(.3), 'happy'); ch(S, 'mia', (.8, 0, 0), -.2, C.walk(.5), 'happy')
    im = out(S)
    im = cv2.resize(im[440:845], (540, 304))
    _MOV[kind] = (np.dstack([im.astype(np.float32) / 255, np.ones(im.shape[:2], np.float32)]))
    return _MOV[kind]
def screen3d(S, img_f, c, w, h, k=1.0):
    S.box(V(*c), V(w, h, .05), None, '#ffffff', tex=world.img_tex, tp={'img': img_f}, emissive=k)
def tex_u(img):
    a = np.asarray(img)
    if a.dtype == np.uint8: a = a.astype(np.float32) / 255
    if a.shape[2] == 3: a = np.dstack([a, np.ones(a.shape[:2], np.float32)])
    return a

# poses
EAT = lambda t: dict(armR=(-1.05, .35, 2.1 + .25 * math.sin(t * 14)), armL=(-.6, .2, 1.2), head=(0, -.1, 0))
BLEH = lambda t: dict(armL=(-.2, 2.3, 1.7 + .3 * math.sin(t * 16)), armR=(-.2, 2.3, 1.7 + .3 * math.sin(t * 16 + 1)), head=(.12 * math.sin(t * 8), .1, 0))
WAVE = lambda t, s=1: dict(armR=(-.2, 2.4, .5 + .4 * math.sin(t * 10)), armL=(0, .15, .1))
PUSH = lambda t: dict(armL=(-1.45, .2, .25), armR=(-1.45, .2, .25), lean=.15, bob=.02 * math.sin(t * 30))
OPENPT = lambda t: dict(armR=(-1.3, .6, 0), armL=(0, .15, .2))
SPEECH = lambda t: dict(armR=(-.9, .5, .6 + .3 * math.sin(t * 5)), armL=(-.5, .3, .8 + .3 * math.sin(t * 4 + 1)))
YAWN = lambda t: dict(armL=(-.1, 2.8, .2), armR=(-.1, 2.8, .2), head=(0, -.3, 0), lean=-.1)

def bakery_set(S, t, x0=0.0, wall=True):
    plate9(S, 'bakery', (x0 * .25, 8.2, -22), 16.0, 9.0)
    if wall: wallz(S, 3.2, -2.4, 3.4, 2.6, '#fbe9c8')
def square_set(S, t, x0=0.0):
    plate9(S, 'square', (x0 * .25, 8.2, -22), 16.0, 9.0)
def night_set(S, t, x0=0.0, k=1.0):
    plate9(S, 'night', (x0 * .25, 8.2, -24), 16.0, 9.0, k=k)
def ground_n(): return plaza_fn('#5a5a86', '#545480', '#5a5a86', ext=1000, size=2.0)
def ground_c(): return plaza_fn('#4a1622', '#43121e', '#4a1622', ext=1000, size=2.0)
def ground_p(): return plaza_fn('#4a3028', '#42291f', '#4a3028', ext=1000, size=2.0)

# ---------------------------------------------------------------- s01 HOOK / COVER
def cover_scene(t, push=0.0, flash=0.0):
    S = gday(((.2 + .8 * push, 3.1 - push * .3, 9.6 - push * 2.2), (-.3, 2.1, -1.5), 46), sun=(.62, .28, .73))
    bakery_set(S, t, wall=False)
    wallz(S, 0, -3.6, 8, 2.8, '#fbe9c8')
    actor(S, 'bob', (-.7, 0, -1.7), .3, C.idle(t), 'smile', cast=False)
    chef_hat(S, (-.7, 0, -1.7), .3, 3.25)
    caster(S, 'bob', (-.7, 0, -1.7), -PI / 2, EATP(t), extra=lambda: bite_cake(S, (-.7, 0, -1.7), -PI / 2, t))
    actor(S, 'otto', (1.0, 0, .9), -.15, dict(C.idle(t), head=(0, -.12, 0)), 'worry', cast=False)
    img = done(S)
    img = wall_eye(img, S, (-.7, 0, -1.7), -PI / 2, 2.55, -3.48)
    return img, S
@shot('s01')
def _(u, t, T_):
    k1 = W_('s01', 'everyone', d=3.15); k2 = W_('s01', 'except', d=4.16)
    c = cut(t, k1 - .1, k2 - .25)
    if c == 0:
        img, S = cover_scene(t, ease(t / k1))
        if .3 < t < .6:
            k = 1 - (t - .3) / .3
            img = zoompunch(img, 1 - k, .35); img = flashw(img, .75 * k)
            if t < .4: img = glitch(img, 1, seed=int(t * 60))
        if t < W_('s01', 'really', d=2.1) - .05:
            img = BT(img, 'EVERYONE HAS A SHADOW...', t + .5, y=.075, fs=56, col=(255, 255, 255), rot=-2)
            return BT(img, '...EXCEPT ME', t + .5, y=.13, fs=60, col=(255, 220, 50), rot=-2)
        return BT(img, 'REALLY', t - W_('s01', 'really', d=2.1) + .05, y=.1, fs=120, col=(255, 220, 50), rot=-4)
    if c == 1:
        lt = t - k1 + .1; a = lt / max(.4, k2 - k1)
        S = gday(((lerp(-2, 1, a), 9.5, 9), (0, 0, -1), 46), sun=(-.6, .45, .55))
        bakery_set(S, t, wall=False)
        for i, (nm, x, z) in enumerate((('c1', -3, -2), ('c3', 2.6, -3), ('c5', -1.8, 2.2), ('c9', 3.2, 1.5), ('c13', -4.2, .6))):
            ch(S, nm, (x + .6 * lt, 0, z), PI / 2, C.walk(lt + i * .3), 'neutral', lod=1)
        actor(S, 'otto', (0, 0, 0), .3, C.walk(lt), 'neutral', cast=False)
        return done(S)
    lt = t - k2 + .25
    S = gday(((0, 4.2, 4.2 - .5 * lt), (0, .9, 0), 48), sun=(-.6, .45, .55))
    bakery_set(S, t, wall=False)
    ch(S, 'c3', (-2.2, 0, -1.5), .4, C.idle(t), 'neutral', lod=1)
    actor(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), head=(0, -.45, 0)), 'worry', cast=False)
    img = done(S)
    return BT(img, '...EXCEPT ME', lt, y=.12, fs=96, col=(255, 255, 255), rot=-3)

# ---------------------------------------------------------------- s02 Bob's shadow eats the cakes
@shot('s02')
def _(u, t, T_):
    k1 = W_('s02', 'shadow', d=1.64) - .15; k2 = W_('s02', 'every', d=3.95) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    S = gday(K(min(1, lt / 2.4), ((-.4 + .3 * c, 3.2, 8.2 - .3 * c), (-.1, 2.3, -1.5), 46), ((0 + .3 * c, 3.0, 7.2 - .3 * c), (-.1, 2.3, -1.5), 46)),
             sun=(-.6, .28, .75))
    bakery_set(S, t, wall=False)
    wallz(S, .5, -3.0, 6, 2.7, '#fbe9c8')
    counter(S, -1.0, .35, 1.2)
    ncake = 3 if c == 0 else (2 if c == 1 and lt > .6 else (3 if c == 1 else max(0, 2 - int(lt / .3))))
    for i in range(ncake): cake(S, (-1.8 + i * .8, 1.16, .35), .45)
    actor(S, 'bob', (-1.0, 0, -.6), 0, C.idle(t) if c == 0 else dict(C.idle(t), armL=(-.4, .3, .4)), 'smile' if c else 'happy', cast=False)
    chef_hat(S, (-1.0, 0, -.6), 0, 3.25)
    if c == 0:
        caster(S, 'bob', (-1.0, 0, -.6), 0, C.idle(t))
        img = done(S)
        return BT(img, "BOB'S CAKES", lt, y=.1, fs=84, col=(255, 140, 190), rot=-3)
    fat = 'bob' if c == 1 else 'bobfat'
    if 'bobfat' not in C.CAST: C.CAST['bobfat'] = dict(C.CAST['bob'])
    g = 1.0 + (.12 * lt if c == 2 else 0)
    C.CAST['bobfat']['girth'] = 1.22 * g
    caster(S, fat, (-1.0, 0, -.6), -PI / 2, EATP(t), extra=lambda: bite_cake(S, (-1.0, 0, -.6), -PI / 2, t))
    img = done(S)
    img = wall_eye(img, S, (-1.0, 0, -.6), -PI / 2, 2.55, -2.88)
    if c == 1: return BT(img, 'CHOMP!', lt - .3, y=.12, fs=120, col=(255, 230, 60), rot=-6, shake=1)
    return BT(img, 'EVERY. DAY.', lt, y=.1, fs=100, col=(255, 255, 255), rot=-4)

# ---------------------------------------------------------------- s03 Mrs. Pepper's tongue
@shot('s03')
def _(u, t, T_):
    k1 = W_('s03', 'her', d=2.29) - .1; k2 = W_('s03', 'tongue', d=3.48) - .2
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    cams = [K(lt / 2.2, ((-1.5, 2.7, 5.8), (0, 2, -1), 42), ((-.6, 2.5, 5.2), (0, 2, -1), 42)),
            K(lt / 1.2, ((1.6, 2.7, 5.6), (1.0, 2.2, -1.5), 44), ((1.4, 2.6, 4.8), (1.0, 2.2, -1.5), 44)),
            ((.6, 2.7, 5.4 - .3 * lt), (.5, 2.1, -2), 46)]
    S = gday(cams[c], sun=(-.6, .28, .75))
    bakery_set(S, t, wall=False)
    wallz(S, .5, -2.8, 6, 2.7, '#c8f0dc')
    actor(S, 'pepper', (-.6, 0, -.4), .25 if c == 0 else .45, WAVE(t) if c == 0 else C.idle(t), 'smile', cast=False)
    if c == 0:
        ch(S, 'c1', (lerp(2.8, 1.6, min(1, lt / 2)), 0, .8), -1.4, C.walk(lt), 'smile')
        caster(S, 'pepper', (-.6, 0, -.4), .25, WAVE(t))
        img = done(S)
        return BT(img, '<3', lt, y=.12, fs=110, col=(255, 110, 170), rot=-6)
    ch(S, 'c1', (2.6, 0, 1.3), -.9 if c == 1 else -.6, C.idle(t), 'neutral' if c == 1 else 'shock')
    caster(S, 'pepper', (-.6, 0, -.4), PI / 2, BLEH(t), extra=lambda: tongue(S, (-.6, 0, -.4), PI / 2, t=t))
    img = done(S)
    img = wall_mark(img, S, V(-.6 + .86 * .8 + .3, 2.1 * .86, -.4), -2.66, r=20)
    img = wall_eye(img, S, (-.6, 0, -.4), PI / 2, 2.2, -2.68)
    return BT(img, 'BLEH!', lt - .1, y=.1, fs=130, col=(255, 110, 170), rot=-6, shake=1)

# ---------------------------------------------------------------- s04 the mayor's shadow walks away
def sash_low(S, pos, yaw=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.box(P + R @ V(0, 1.27 * 1.25, .4), V(.6, .075, .04), _m('#d93a32', .4, .1), R @ Rz(.75))
def mayor_c(S, t, pos, yaw, pose, expr='smug', cast=True):
    actor(S, 'mayor', pos, yaw, pose, expr, cast=cast)
    sash_low(S, pos, yaw)
@shot('s04')
def _(u, t, T_):
    k1 = W_('s04', 'walks', d=2.61) - .45; k2 = W_('s04', 'keeps', d=3.55) - .1; k3 = W_('s04', 'like', d=4.17)
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    MP = (.2, .55, -.6)
    wx = -1.4 - 1.3 * lt
    cams = [K(lt / 2, ((-.3, 4.2, 8.6), (-.6, 2.4, -1.5), 46), ((-.5, 3.4, 7.4), (-.6, 2.4, -1.5), 46)),
            ((wx + .9, 3.0, 6.0), (wx - .6, 2.1, -2.5), 46),
            cface(.2, -.6, d=3.0 - .2 * lt, fov=34, up=-.1, side=-.3, base=.55),
            ((-.6, 4.6, 10.0 + .8 * lt), (-.8, 2.0, -2), 50)]
    S = gday(cams[c], sun=(.5, .3, .8))
    square_set(S, t)
    wallz(S, -1.5, -3.4, 7.5, 3.0, '#fff2d8')
    S.rs.box(V(.2, .27, -.4), V(1.4, .27, 1.0), _m('#c8523a', .3))
    podium(S, .2, .5)
    talkp = dict(SPEECH(t), **talk(t))
    mayor_c(S, t, MP, 0, talkp, 'smug', cast=False)
    crowd = lambda ex='smile': [ch(S, ['c3', 'c5', 'c9'][i], (x, 0, z), PI + (.5 if x < 0 else -.5), C.idle(t, i), ex if i == 0 else 'smile', lod=1) for i, (x, z) in enumerate(((-2.2, 2.2), (2.4, 2.3), (-3.6, 2.9)))]
    if c == 0:
        caster(S, 'mayor', MP, 0, talkp)
        crowd()
        img = done(S)
        return BT(img, "MAYOR'S SPEECH", lt, y=.1, fs=76, col=(255, 255, 255), rot=-3)
    if c == 1:
        P = (wx + 1.0, .0, -1.0)
        caster(S, 'mayor', P, -PI / 2, C.walk(lt))
        img = done(S)
        img = wall_eye(img, S, P, -PI / 2, 2.5, -3.28)
        return BT(img, 'BYE', lt - .2, y=.12, fs=110, col=(255, 230, 60), rot=-6)
    if c == 2:
        img = done(S)
        try:
            x, y, _ = proj(S, V(.65, 3.5, -.2)); cv2.ellipse(img, (int(x), int(y)), (9, 14), 0, 0, 360, (140, 210, 255), -1, cv2.LINE_AA)
        except Exception: pass
        return img
    crowd('shock')
    img = done(S)
    return BT(img, 'NO SHADOW', lt, y=.1, fs=90, col=(255, 255, 255), rot=-4)

# ---------------------------------------------------------------- s05 Otto never had a shadow
@shot('s05')
def _(u, t, T_):
    k1 = W_('s05', 'not', d=1.62) - .1; k2 = W_('s05', 'nothing', d=3.49) - .1; k3 = W_('s05', 'my', d=4.1) - .1
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    if c == 0:
        S = gday(cface(0, 0, d=lerp(3.0, 2.6, lt / 1.6), fov=36, up=-.1, side=.4), sun=(-.5, .5, .7))
        bakery_set(S, t, wall=False)
        actor(S, 'otto', (0, 0, 0), .15, dict(C.idle(t), **talk(t)), 'neutral', cast=False)
        img = done(S)
        return BT(img, 'OTTO', lt, y=.12, fs=90, col=(120, 230, 120), rot=-4)
    if c == 1:
        sw = W_('s05', 'not', 1, d=2.49) - k1 - .1
        S = gday(((1.5 + .4 * lt, 8.5, 6.5), (0, 0, -.5), 48), sun=(-.55, .5, .65))
        bakery_set(S, t, wall=False)
        if lt > sw: lamp_post(S, 1.5, -1.0, 1.0)
        actor(S, 'otto', (0, 0, 0), 0, dict(armL=(-.1, 1.4, 0), armR=(-.1, 1.4, 0)), 'oops', cast=False)
        ch(S, 'timmy', (-1.6, 0, .3), .3, C.idle(t), 'smug')
        img = done(S)
        return BT(img, 'NO SHADOW', lt, y=.1, fs=90, col=(255, 255, 255), rot=-3)
    if c == 2:
        S = gday(((.6, 2.6, 5.6 - .4 * lt), (0, 2.2, -1.5), 42), sun=(-.4, .5, .78))
        bakery_set(S, t, wall=False)
        wallz(S, 0, -2.0, 5, 2.8, '#ffffff')
        actor(S, 'otto', (0, 0, -.6), 0, dict(armL=(-.2, 2.3, 1.9 + .2 * math.sin(t * 9)), armR=(-.2, 2.3, 1.9 + .2 * math.sin(t * 9 + 1))), 'squint', cast=False)
        return done(S)
    S = gday(K(lt / 2.2, ((-.8, 2.6, 6.2), (0, 2, -1.5), 42), ((-.2, 2.5, 5.5), (0, 2, -1.5), 42)), sun=(-.5, .5, .7))
    bakery_set(S, t, wall=False)
    wallz(S, 1, -2.9, 6, 2.8, '#fbe9c8')
    actor(S, 'otto', (-1.0, 0, -.6), .4, C.idle(t), 'angry' if lt > 1.2 else 'neutral', cast=False)
    mx = lerp(2.6, 1.0, eout(lt / .7))
    actor(S, 'mia', (mx, 0, -.4), -.4, dict(C.walk(lt) if lt < .7 else C.idle(t), **talk(t)), 'smug', cast=False)
    caster(S, 'mia', (mx, 0, -.4), -.4, YAWN(t) if lt > .7 else C.walk(lt))
    img = done(S)
    img = BT(img, 'MIA', lt - .6, y=.1, fs=90, col=(200, 140, 255), rot=4) if lt > .6 else img
    kb = W_('s05', 'boring', d=5.75) - k3
    return stamp(img, 'BORING', lt - kb, y=.25, fs=120) if lt > kb else img

# ---------------------------------------------------------------- s06 midnight, at the window
def window_wall(S, x, z, col='#3a3f7a', w=5, h=5, win=(0, 2.4, 1.1, .9)):
    wx, wy, ww, wh = win
    S.rs.box(V(x, h - (h - (wy + wh)) / 2 + 0, z), V(w, (h - (wy + wh)) / 2, .15), _m(col, .3))     # above
    S.rs.box(V(x, (wy - wh) / 2, z), V(w, (wy - wh) / 2, .15), _m(col, .3))                         # below
    S.rs.box(V(x - (w + ww) / 2 - 0, wy, z), V((w - ww) / 2, wh, .15), _m(col, .3))
    S.rs.box(V(x + (w + ww) / 2, wy, z), V((w - ww) / 2, wh, .15), _m(col, .3))
    for dx, dy, ex, ey in ((0, wh, ww + .1, .08), (0, -wh, ww + .1, .08), (-ww, 0, .08, wh), (ww, 0, .08, wh), (0, 0, .04, wh)):
        S.rs.box(V(x + wx + dx, wy + dy, z + .18), V(ex, ey, .06), _m('#f4ecd8', .3))
@shot('s06')
def _(u, t, T_):
    k1 = W_('s06', 'i', d=2.27) - .2
    c = cut(t, k1)
    if c == 0:
        S = gnight(((.2, 1.6, 2.2 - .4 * t), (0, 1.1, -.5), 40))
        S.rs.box(V(0, .55, -.5), V(1.2, .55, .6), _m('#5a3a2a', .4))
        clock_digital(S, (0, 1.32, -.3), '11:59' if t < W_('s06', 'midnight', d=1.41) else '12:00')
        S.rs.box(V(0, 3, -1.4), V(4, 3, .1), _m('#2a2f5a', .3))
        img = nightg(out(S, ground_n()), .15)
        return img
    lt = t - k1
    S = gnight(((0, 2.7, 5.2 - .8 * lt), (0, 2.4, -1), 40), sun=(.4, .6, .7))
    window_wall(S, 0, -.4, '#4a4f8a', win=(0, 2.4, 1.2, 1.0))
    S.rs.box(V(0, 3, -3.2), V(4, 3, .1), _m('#2a2f5a', .3))
    ch(S, 'otto', (0, .2, -1.2), 0, dict(C.idle(t), armL=(-1.1, .25, .9), armR=(-1.1, .25, .9)), 'shock')
    img = nightg(out(S, ground_n()), .15)
    return BT(img, '12:00', lt, y=.1, fs=110, col=(255, 80, 80), rot=-4)

# ---------------------------------------------------------------- s07 shadows peel off like stickers, walk
@shot('s07')
def _(u, t, T_):
    k1 = W_('s07', 'like', d=2.43) - .1; k2 = W_('s07', 'and', d=3.4) - .1; k3 = W_('s07', 'same', d=4.59) - .3
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    eyes = []
    if c == 0:
        S = gnight(((0, 3.6, 8.5 - .6 * lt), (0, 1.6, -1), 46), sun=(.25, .55, .8))
        night_set(S, t)
        for i, (nm, x) in enumerate((('c5', -2.3), ('bob', 0), ('c9', 2.3))):
            ch(S, nm, (x, 0, -.5), 0, dict(C.idle(t, i), head=(0, .25, 0)), 'sleep')
            k = min(1, max(0, (lt - .25 - i * .25) / .7))
            if k > 0:
                shfig(S, nm, (x - .3, 0, -1.6), PI, dict(C.idle(t), lean=-PI / 2 * (1 - eout(k)) * 1.0), eyes=None)
        img = nightg(out(S, ground_n()), .12)
        return BT(img, 'ZZZ', lt, y=.12, fs=90, col=(200, 200, 255), rot=-6)
    if c == 1:
        S = gnight(((1.4, 2.3, 4.2), (0, 1.3, -1), 44), sun=(.25, .55, .8))
        night_set(S, t)
        ch(S, 'bob', (-.9, 0, 0), .3, dict(C.idle(t), head=(0, .25, 0)), 'sleep')
        k = min(1, lt / .75)
        a = -PI / 2 * (1 - eout(k))
        shfig(S, 'bob', (.6, 0, -.4), -.5, dict(C.idle(t), lean=a), eyes=eyes if k > .9 else None)
        img = draw_eyes(nightg(out(S, ground_n()), .12), S, eyes)
        return BT(img, 'PEEL', lt, y=.1, fs=110, col=(255, 255, 255), rot=-5)
    if c == 2:
        S = gnight(((0, 2.4, 6.5 - .9 * lt), (0, 1.8, -2), 44), sun=(.25, .55, .8))
        night_set(S, t)
        for i, (nm, x, z) in enumerate((('c5', -1.6, -1), ('bob', .1, -.3), ('c9', 1.7, -1.2), ('pepper', -.8, -3.2), ('c10', 1.0, -3.6), ('mayor', 2.6, -4))):
            shfig(S, nm, (x, 0, z - .9 * lt), PI, C.walk(lt + i * .2), eyes=eyes)
        img = nightg(out(S, ground_n()), .12)
        return draw_eyes(img, S, eyes)
    S = gnight(((0, 13, 5 - .5 * lt), (0, 0, -6), 50), sun=(.25, .55, .8))
    night_set(S, t)
    for i in range(14):
        a = i / 14 * 2 * PI; r = 7 - 2.5 * lt
        x = math.cos(a) * r * .8; z = -6 + math.sin(a) * r * .5 + 2
        shfig(S, ['c5', 'c9', 'c10', 'bob', 'pepper', 'c1', 'c13'][i % 7], (x, 0, z), math.atan2(-x, -6 - z) + PI, C.walk(lt + i * .1), lod=1)
    img = nightg(out(S, ground_n()), .12)
    return img

# ---------------------------------------------------------------- s08 toward the old cinema
@shot('s08')
def _(u, t, T_):
    k1 = W_('s08', 'the', 1, d=1.17) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    eyes = []
    if c == 0:
        S = gnight(((0, 2.2 + .5 * lt, 7 - .5 * lt), (0, 3.4, -10), 44), sun=(.2, .55, .8))
        night_set(S, t)
        for i, (nm, x, z) in enumerate((('c5', -1.4, -2), ('bob', .5, -3.4), ('c9', -.4, -5.0), ('pepper', 1.3, -6.0), ('c10', -1.2, -7.2))):
            shfig(S, nm, (x, 0, z - .8 * lt), PI, C.walk(lt + i * .2))
        return nightg(out(S, ground_n()), .1)
    S = gnight(((0, 3.6, 2 - 1.2 * lt), (0, 5.4, -24), 30), sun=(.2, .55, .8))
    night_set(S, t)
    img = nightg(out(S, ground_n()), .1)
    if (int(t * 7) % 3) == 0: img = flashw(img, .06)
    return BT(img, 'CLOSED 40 YEARS', lt, y=.1, fs=70, col=(255, 230, 120), rot=-3)

# ---------------------------------------------------------------- s09 waking Mia, following
@shot('s09')
def _(u, t, T_):
    k1 = W_('s09', 'we', d=.96) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    eyes = []
    if c == 0:
        S = gnight(((1.2, 2.5, 4.8 - .5 * lt), (0, 2.2, -1), 42), sun=(.4, .6, .7))
        window_wall(S, 0, -.6, '#6a4f8a', win=(0, 2.3, 1.1, .95))
        S.rs.box(V(0, 3, -3.2), V(4, 3, .1), _m('#4a2f5a', .3))
        ch(S, 'mia', (0, .2, -1.6), 0, C.idle(t), 'shock' if lt > .25 else 'sleep')
        ch(S, 'otto', (1.6, 0, .4), -.5, dict(armR=(-1.3, .4, .8 + .5 * math.sin(t * 18)), armL=(0, .15, .1)), 'happy')
        img = nightg(out(S, ground_n()), .12)
        return BT(img, 'TAP TAP', lt, y=.12, fs=90, col=(255, 255, 255), rot=-5)
    S = gnight(((3.4, 2.3, 4.0), (lerp(-.6, .2, lt), 1.7, -1), 44), sun=(.25, .55, .8))
    night_set(S, t)
    x0 = -1.0 + .9 * lt
    ch(S, 'otto', (x0, 0, .2), PI / 2 - .7, C.walk(lt * .8, .8, .35), 'focus')
    ch(S, 'mia', (x0 - 1.1, 0, -.4), PI / 2 - .7, C.walk(lt * .8 + .3, .8, .35), 'worry')
    for i in range(2): shfig(S, ['bob', 'c9'][i], (x0 + 2.4 + i * 1.3, 0, -1.6 - i * .5), PI / 2 + .3, C.walk(lt + i * .3), eyes=None)
    return draw_eyes(nightg(out(S, ground_n()), .12), S, eyes)

# ---------------------------------------------------------------- cinema auditorium
AUD = [('c5', 0, 1), ('bob', 0, 3), ('c9', 0, 5), ('pepper', 1, 2), ('c10', 1, 4), ('mayor', 1, 6), ('c1', 2, 1), ('c13', 2, 3),
       ('c3', 2, 6), ('c15', 0, 7), ('c5', 1, 0), ('c9', 2, 5)]
def auditorium(S, t, scr=None, scr_k=1.0, stand=0.0, look=0.0, eyes=None, sync=None, wave=0.0):
    """screen at z=-6 facing +z; seats rows from z=0 backwards (+z); shadows stand behind seat rows"""
    plate9(S, 'cinema', (0, 9, 28), 16, 9, yaw=PI, k=.55)
    S.rs.box(V(0, 4, -6.3), V(6.5, 4, .2), _m('#2a0e18', .3))
    if scr is not None: screen3d(S, scr, (0, 3.6, -6.05), 4.8, 2.7, scr_k)
    for sx in (-1, 1):
        S.rs.box(V(sx * 7, 4, 4), V(.2, 4, 11), _m('#3a1222', .3))
        S.rs.box(V(sx * 5.4, 4, -6.0), V(.9, 4, .25), _m('#a8202e', .4))
    seats(S, rows=3, cols=8, z0=1.0)
    for nm, r, i in AUD:
        p = seat_pos(r, i, z0=1.0); p = (p[0], r * .3 - .1 + .3 * stand, p[2] + .55)
        pose = C.idle(t, i)
        if wave > 0: pose = WAVE(t + i * .05)
        if sync is not None: pose = dict(pose, head=(sync, 0, 0))
        shfig(S, nm, p, PI + look, pose, eyes=eyes, lod=1)
@shot('s10')
def _(u, t, T_):
    k1 = W_('s10', 'hundreds', d=1.4) - .1; k2 = W_('s10', 'watching', d=3.36) - .1; k3 = W_('s10', 'our', d=4.51) - .1
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    eyes = []
    if c == 0:
        S = sc(((6.2, 3.8, 6.0 - 1.0 * lt), (0, 3.2, -6), 46), 'stage')
        auditorium(S, t, tex_u(movie_frame('otto')), .9, eyes=None)
        img = cyan(out(S, ground_c()), .25)
        return img
    if c == 1:
        S = sc(((lerp(-2.5, 2.5, lt / 2), 2.6, -4.5), (0, 1.6, 3), 50), 'stage', sun=(0, .5, -.9))
        auditorium(S, t, None, eyes=eyes, look=0)
        ch(S, 'otto', (5.2, 0, 1.0), -2.0, C.idle(t), 'shock'); ch(S, 'mia', (5.9, 0, 2.0), -2.0, C.idle(t, 1), 'worry')
        img = cyan(out(S, ground_c()), .3)
        return draw_eyes(img, S, eyes)
    kind = 'otto' if c == 2 else ('mia' if lt < (W_('s10', 'houses', d=5.39) - k3 - .1) else 'both')
    S = sc(((0, 3.7, 2.6 - .6 * lt), (0, 3.4, -6), 52), 'stage')
    auditorium(S, t, tex_u(movie_frame(kind)), 1.0)
    img = cyan(out(S, ground_c()), .2)
    return BT(img, 'US?!', lt, y=.07, fs=100, col=(255, 255, 255), rot=-4) if c == 2 else img

# ---------------------------------------------------------------- s11 AT SUNRISE, WE SWAP
@shot('s11')
def _(u, t, T_):
    k1 = W_('s11', 'at', d=1.66) - .05; k2 = W_('s11', 'swap', d=2.2) + .3
    c = cut(t, k2)
    if c == 0:
        lines = ['...'] if t < k1 else (['AT', 'SUNRISE,'] if t < W_('s11', 'we', d=2.08) else ['AT', 'SUNRISE,', 'WE SWAP.'])
        S = sc(((0, 3.7, 2.6 - .4 * t), (0, 3.6, -6), 68), 'stage')
        auditorium(S, t, tex_u(screen_big(lines)), 1.0)
        img = cyan(out(S, ground_c()), .2)
        return glitch(img, .5, seed=int(t * 30)) if (int(t * 9) % 7) == 0 else img
    lt = t - k2
    S = sc(((.4, 2.6, 4.6 - .3 * lt), (.3, 2.2, 0), 40), 'stage', sun=(0, .5, -.9))
    ch(S, 'otto', (-.4, 0, 0), .15, C.shock_pose(t), 'shock'); ch(S, 'mia', (.9, 0, -.3), -.2, C.shock_pose(t), 'shock')
    S.rs.box(V(0, 4, -4), V(6, 4, .2), _m('#2a0e18', .3))
    return cyan(out(S, ground_c()), .35)

# ---------------------------------------------------------------- s12 practicing to become us
@shot('s12')
def _(u, t, T_):
    k1 = W_('s12', 'they', 1, d=1.7) - .1; k2 = W_('s12', 'to', d=2.92) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    eyes = []
    if c < 2:
        S = sc(((3.0 * math.sin(.4 - .3 * u), 4.2, -6.5), (0, 1.8, 3), 50), 'stage', sun=(0, .5, -.9))
        auditorium(S, t, tex_u(movie_frame('otto')) if False else None, eyes=eyes, stand=min(1, lt / .4) if c == 1 else 0, wave=1 if c == 1 else 0)
        img = cv2.convertScaleAbs(cyan(out(S, ground_c()), .2), alpha=1.35, beta=12)
        img = draw_eyes(img, S, eyes)
        return BT(img, 'PRACTICE', lt, y=.1, fs=100, col=(140, 240, 255), rot=-4) if c == 1 else img
    S = sc(((1.4, 2.9, -6.6 + .4 * lt), (0, 2.1, 0), 42), 'stage', sun=(0, .5, -.9))
    auditorium(S, t, None)
    flash = .2 < lt < .5
    nm = 'bob' if flash else shadow_cast('bob')
    ch(S, nm, (0, 0, -2.4), PI, C.idle(t), 'smug' if flash else 'sleep', ex=None if flash else SHX)
    img = cv2.convertScaleAbs(cyan(out(S, ground_c()), .2), alpha=1.3, beta=10)
    if not flash: img = eyes2d(img, S, (0, 0, -2.4), PI, 2.56, sz=1.0)
    return BT(img, 'BECOME US', lt - .5, y=.1, fs=90, col=(255, 90, 90), rot=-4)

# ---------------------------------------------------------------- s13 projector room door shaking
def corridor9(S, t, shake=0.0):
    plate9(S, 'projroom', (0, 8.5, -16), 15, 8.5, k=.35)
    S.rs.box(V(0, 2.2, -3.2), V(5, 2.2, .15), _m('#5a2a26', .3))
    for sx in (-1, 1): S.rs.box(V(sx * 2.6, 2.2, 0), V(.12, 2.2, 3.3), _m('#4a2220', .3))
    S.rs.box(V(0, 4.45, 0), V(2.7, .1, 3.3), _m('#2a1210', .3))
    no_cast(S, lambda: door9(S, 0, -3.0, shake, t))
@shot('s13')
def _(u, t, T_):
    k1 = W_('s13', 'the', 1, d=2.59) - .1; k2 = W_('s13', 'someone', d=3.71) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    eyes = []
    if c == 0:
        S = sc(((0, 1.8, -3.5), (0, lerp(2.5, 5.0, eout(lt / 2)), 6), 46), 'stage', sun=(0, .5, -.9))
        auditorium(S, t, None, eyes=eyes)
        S.rs.box(V(0, 5.6, 9.0), V(.7, .45, .1), _m('#ff3a2a', .2, .6 + .4 * math.sin(t * 20)))
        S.rs.box(V(0, 4, 9.3), V(7, 4, .2), _m('#3a1222', .3))
        img = draw_eyes(cyan(out(S, ground_c()), .25), S, eyes)
        return img
    S = sc(((1.6, 2.1, 5.4 - .6 * lt), (-.5, 1.8, -2), 48) if c == 1 else ((-.3, 1.1, 4.4 - .6 * lt), (0, 2.2, -3), 46), 'stage', sun=(.3, .6, .7))
    corridor9(S, t, 1.0 if c == 1 else (1.0 if lt < .35 else 0))
    if c == 1:
        for i, x in enumerate((-1.6, 1.5)): shfig(S, ['c9', 'c10'][i], (x, 0, -2.0), PI * .0 + (.6 if x < 0 else -.6) + PI, dict(PUSH(t), lean=.0), eyes=None)
        ch(S, 'otto', (-1.3, 0, 1.0), .7, C.shock_pose(t), 'shock'); ch(S, 'mia', (-.5, 0, 1.9), .6, C.idle(t), 'worry')
    img = redg(out(S, ground_p()), .3)
    if c == 2 and lt < .5: img = BT(img, 'SLAM!', lt, y=.12, fs=130, col=(255, 230, 60), rot=-6, shake=1)
    return img

# ---------------------------------------------------------------- s14 it was mine
@shot('s14')
def _(u, t, T_):
    k1 = W_('s14', 'shorter', d=.74) - .1; k2 = W_('s14', 'round', d=1.85) - .1; k3 = W_('s14', 'little', d=2.74) - .1; k4 = W_('s14', 'it', d=3.46) - .1
    c = cut(t, k1, k2, k3, k4)
    st = [0, k1, k2, k3, k4][c]; lt = t - st
    eyes = []
    S = None
    if c < 2:
        S = sc(((.3, 2.2, 5.2 - .6 * lt), (0, 1.8, -1), 44), 'stage', sun=(.3, .6, .7))
        plate9(S, 'projroom', (0, 8.5, -14), 15, 8.5, k=.6)
        shfig(S, 'otto', (0, 0, -.6), 0, PUSH(t), eyes=eyes)
        if c == 1:
            for x in (-2.2, 2.2): shfig(S, 'c10', (x, 0, -1.4), 0, C.idle(t), eyes=eyes)
        img = draw_eyes(redg(out(S, ground_p()), .25), S, eyes)
        return BT(img, 'SHORTER', lt, y=.1, fs=100, col=(255, 255, 255), rot=-4) if c == 1 else img
    if c in (2, 3):
        S = sc(cface(0, 0, d=lerp(1.6, 1.3, lt) if c == 2 else 2.4, fov=34, up=-.1 if c == 2 else .2, dy=0 if c == 2 else .1), 'stage', sun=(.3, .6, .7))
        plate9(S, 'projroom', (0, 8.5, -14), 15, 8.5, k=.6)
        shfig(S, 'otto', (0, 0, 0), 0, C.idle(t), eyes=eyes)
        img = draw_eyes(redg(out(S, ground_p()), .25), S, eyes)
        return BT(img, 'O O' if c == 2 else 'BEANIE', lt, y=.1, fs=110, col=(255, 255, 255), rot=-4)
    S = sc(cface(0, 0, d=lerp(2.0, 1.6, lt / 1), fov=34, up=-.1, side=.3), 'stage', sun=(.3, .6, .7))
    corridor9(S, t, 0)
    ch(S, 'otto', (0, 0, 0), 0, C.shock_pose(t), 'shock')
    img = redg(out(S, ground_p()), .25)
    return BT(img, 'MINE?!', lt, y=.12, fs=130, col=(255, 230, 60), rot=-5, shake=1)

# ---------------------------------------------------------------- projector room set
def proj_room(S, t, lever_k=0.0, clock=(5, 59, 50), lamp=0.0):
    plate9(S, 'projroom', (0, 8.5, -16), 15, 8.5, k=.5)
    S.rs.box(V(0, 3, -4.0), V(6, 3, .15), _m('#6a2a24', .3))
    for sx in (-1, 1): S.rs.box(V(sx * 5.5, 3, 0), V(.15, 3, 4), _m('#5a2420', .3))
    projector(S, (1.6, 0, -2.6), 1.0, on=.6 + lamp, t=t)
    wall_clock(S, (-1.8, 3.6, -3.84), clock[0], clock[1], clock[2], 1.0, red=1)
    tip = lever(S, (3.6, 0, -3.4), lever_k, 1.0)
    S.rs.cap(tip + V(-.5, 0, 0), tip + V(.5, 0, 0), .08, _m('#e8202a', .5, .2))
    lab = getimg('lamplab', lambda: textimg(['LAMP'], (300, 120), '#ffffff', '#c8232c', '#1d1d24', 90))
    S.box(V(3.6, 2.4, -3.1), V(.45, .18, .01), None, '#ffffff', tex=world.img_tex, tp={'img': lab})
    for i in range(3): S.rs.cap(V(-3.8 + i * .5, 0, -3.3), V(-3.8 + i * .5, .3, -3.3), .35, _m('#8a8a96', .8))
    return tip
def tally(img, S, k=1.0):
    try:
        x0, y0, _ = proj(S, V(-5.2, 3.0, -3.82)); x1, y1, _ = proj(S, V(-3.0, 1.2, -3.82))
    except Exception: return img
    im = img.copy(); rnd = random.Random(5)
    n = int(40 * k)
    for i in range(n):
        gx = i % 5; gy = i // 5
        x = x0 + (x1 - x0) * (gx + .2) / 5; y = y0 + (y1 - y0) * (gy + .2) / 8
        for j in range(4): cv2.line(im, (int(x + j * 6), int(y)), (int(x + j * 6 + 2), int(y + 26)), (235, 235, 235), 2, cv2.LINE_AA)
        cv2.line(im, (int(x - 4), int(y + 20)), (int(x + 26), int(y + 4)), (235, 235, 235), 2, cv2.LINE_AA)
    return im
@shot('s15')
def _(u, t, T_):
    k1 = W_('s15', "that's", d=1.59) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    eyes = []
    if c == 0:
        S = sc(((-2.6 + .6 * lt, 2.4, 3.6), (-2.8, 1.8, -3.5), 48), 'stage', sun=(.3, .6, .7))
        proj_room(S, t)
        shfig(S, 'otto', (-1.7, 0, -2.4), .2, dict(C.idle(t), bob=.04 * math.sin(t * 9), head=(0, .2, 0)), eyes=eyes)
        ch(S, 'otto', (-.2, 0, -.4), -.6, C.idle(t), 'worry')
        img = tally(redg(out(S, ground_p()), .25), S, 1.0)
        return draw_eyes(img, S, eyes)
    S = sc(((.0, 2.5, 2.2 - .25 * lt), (-.55, 2.2, -1.2), 40), 'stage', sun=(.3, .6, .7))
    proj_room(S, t)
    shfig(S, 'otto', (-1.3, 0, -1.2), PI / 2 - .5, dict(C.idle(t), armL=(-1.4, .5, .2)), eyes=eyes)
    ch(S, 'otto', (.4, 0, -.9), -PI / 2 - .2, dict(C.idle(t), armR=(-1.4, .5, .2)), 'smile')
    img = draw_eyes(grade(out(S, ground_p()), (255, 160, 90), .25), S, eyes)
    return sparkles2d(img, lt, n=6, seed=4) if lt > .6 else img

# ---------------------------------------------------------------- s16 5:59, ten seconds
@shot('s16')
def _(u, t, T_):
    k1 = W_('s16', 'ten', d=2.07) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    eyes = []
    if c == 0:
        S = sc(((-1.8, 3.6, 2.4 - .6 * lt), (-1.8, 3.6, -3.8), 36), 'stage', sun=(.3, .6, .7))
        proj_room(S, t, clock=(5, 59, 48 + lt))
        img = redg(out(S, ground_p()), .3)
        return BT(img, '5:59', lt, y=.1, fs=120, col=(255, 80, 80), rot=-4)
    S = sc(((0, 4.8, -4.5), (0, 1.2, 3), 52), 'stage', sun=(0, .5, -.9))
    auditorium(S, t, None, eyes=eyes, look=0, sync=.0)
    img = draw_eyes(redg(out(S, ground_c()), .3), S, eyes)
    return BT(img, '10 SECONDS', lt, y=.1, fs=100, col=(255, 80, 80), rot=-4, shake=1)

# ---------------------------------------------------------------- s17 THE LAMP
@shot('s17')
def _(u, t, T_):
    k1 = W_('s17', 'the', d=1.77) - .1; k2 = W_('s17', 'no', d=3.32) - .1; k3 = W_('s17', 'full', 1, d=4.62) - .1
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    eyes = []
    if c == 0:
        S = sc(((1.2 + .4 * lt, 2.4, 3.4), (3.0, 1.9, -3), 46), 'stage', sun=(.3, .6, .7))
        proj_room(S, t)
        shfig(S, 'otto', (1.9, 0, -2.0), PI / 2 - .5, OPENPT(t), eyes=eyes)
        img = draw_eyes(redg(out(S, ground_p()), .25), S, eyes)
        return BT(img, 'LEVER', lt - .3, y=.1, fs=100, col=(255, 230, 60), rot=-4)
    if c == 1:
        S = sc(((2.6, 1.4, 2.4 - .3 * lt), (1.6, 2.2, -2.6), 50), 'stage', sun=(.3, .6, .7))
        proj_room(S, t, lamp=.2)
        shfig(S, 'otto', (-.2, 0, -1.4), .5, OPENPT(t), eyes=eyes)
        img = draw_eyes(redg(out(S, ground_p()), .2), S, eyes)
        return speech(img, 'THE LAMP!', lt, cx=.5, cy=.2, fs=80)
    if c == 2:
        S = sc(((1.0, 2.0, 3.6 - .3 * lt), (0, 1.4, -1), 44), 'stage', sun=(.3, .6, .7))
        proj_room(S, t)
        hit = lt > .5
        shfig(S, 'c10', (-1.2 - (1.5 * (lt - .5) if hit else 0), 0, -1.3), .6, C.shock_pose(t) if hit else PUSH(t), eyes=eyes)
        ch(S, 'mia', (1.2, 0, -.2), -1.2, dict(armR=(-1.5, .3, 0), armL=(0, .15, .1)), 'angry')
        img = draw_eyes(redg(out(S, ground_p()), .2), S, eyes)
        if hit:
            try:
                x0, y0, _ = proj(S, V(.7, 2.1, -.2)); x1, y1, _ = proj(S, V(-1.2, 1.8, -1.3))
                pts = np.array([[x0, y0], [x1, y1 - 120], [x1, y1 + 120]], np.int32)
                ov = img.copy(); cv2.fillPoly(ov, [pts], (255, 250, 210)); img = cv2.addWeighted(img, .55, ov, .45, 0)
            except Exception: pass
            img = BT(img, 'SIZZLE', lt - .5, y=.1, fs=110, col=(255, 255, 255), rot=-5, shake=1)
        return img
    S = sc(cface(0, 0, d=lerp(2.4, 2.0, lt / 1.5), fov=34, up=-.1, side=-.3), 'stage', sun=(.3, .6, .7))
    proj_room(S, t)
    ch(S, 'otto', (0, 0, 0), .3, C.idle(t), 'focus')
    shfig(S, 'otto', (1.3, 0, -.8), -.2, dict(C.idle(t), head=(0, .2 * math.sin(t * 6), 0)), eyes=eyes)
    return draw_eyes(redg(out(S, ground_p()), .25), S, eyes)

# ---------------------------------------------------------------- s18 Ten. Five. Pull.
@shot('s18')
def _(u, t, T_):
    kf = W_('s18', 'five', d=.21); k1 = W_('s18', 'i', d=.77) - .1; k2 = W_('s18', 'we', d=2.48) - .1
    c = cut(t, kf, k1, k2)
    st = [0, kf, k1, k2][c]; lt = t - st
    eyes = []
    if c == 0:
        S = sc(((0, 1.2, 3.6), (0, 1.6, -3), 46), 'stage', sun=(.3, .6, .7)); corridor9(S, t, 1)
        img = flashw(redg(out(S, ground_p()), .3), .3 * (1 - lt / .2))
    elif c == 1:
        S = sc(((-1 + 2 * lt, 2.0, 3.0), (1.5, 1.5, -2), 44), 'stage', sun=(.3, .6, .7)); proj_room(S, t)
        ch(S, 'otto', (lerp(.0, 1.6, lt / .5), 0, -1.2), PI / 2 + .3, C.run(t), 'focus')
        for i in range(3): shfig(S, 'c9', (-2.5 - i * .9 + 2 * lt, 0, -.8 - i * .5), PI / 2, C.run(t + i * .2), eyes=eyes, lod=1)
        img = draw_eyes(redg(out(S, ground_p()), .3), S, eyes)
    elif c == 2:
        S = sc(((3.6, 2.4, 1.4 - .3 * lt), (3.6, 2.2, -3.2), 42), 'stage', sun=(.3, .6, .7)); tip = proj_room(S, t, lever_k=.05)
        ch(S, 'otto', (3.0, 0, -2.2), .15, dict(armR=(-2.4, .3, .2), armL=(0, .15, .1)), 'focus')
        if lt > W_('s18', 'mia', d=1.44) - k1 - .1:
            ch(S, 'mia', (4.25, 0, -2.2), -.15, dict(armL=(-2.4, .3, .2), armR=(0, .15, .1)), 'angry')
        img = redg(out(S, ground_p()), .3)
        img = BT(img, 'GRAB', lt, y=.68, fs=90, col=(255, 255, 255), rot=-4)
    else:
        k = eout(min(1, lt / .8))
        a = .3 + .5 * lt
        S = sc(((3.6 + 2.6 * math.sin(a), 2.2, -3.2 + 3.6 * math.cos(a)), (3.6, 2.0, -3.2), 44), 'stage', sun=(.3, .6, .7))
        proj_room(S, t, lever_k=k, lamp=k)
        arm = (-2.4 + 1.4 * k, .3, .2)
        ch(S, 'otto', (3.0, 0, -2.2), .15, dict(armR=arm, armL=(0, .15, .1), lean=-.15 * k), 'shout')
        ch(S, 'mia', (4.25, 0, -2.2), -.15, dict(armL=arm, armR=(0, .15, .1), lean=-.15 * k), 'shout')
        img = redg(out(S, ground_p()), .25)
        if k > .8: img = sparkles2d(img, lt, n=24, seed=8)
        img = BT(img, 'PULL!', lt - .1, y=.66, fs=140, col=(255, 230, 60), rot=-6, shake=1)
    n = 10 if t < kf else 5
    return countdown(img, n if c < 2 else max(0, int(5 - (t - k1) * 1.9)), t, pulse_t=0 if c == 0 else kf)

# ---------------------------------------------------------------- s19 the lamp explodes; snap snap snap
@shot('s19')
def _(u, t, T_):
    k1 = W_('s19', 'every', d=1.56) - .1; ks = [W_('s19', 'snap', i, d=4.18 + .3 * i) - .08 for i in range(3)]
    c = cut(t, k1, *ks)
    st = [0, k1] + ks; lt = t - st[c]
    eyes = []
    if c == 0:
        S = sc(((1.6, 1.3, 1.4 - .6 * lt), (1.6, 1.15, -2), 40), 'stage', sun=(.3, .6, .7)); proj_room(S, t, lever_k=1, lamp=2)
        img = out(S, ground_p())
        return flashw(zoompunch(img, min(1, lt / .3), .3), max(.25, 1 - lt * .9))
    if c == 1:
        S = sc(((0, 2.4, -4.0), (0, 2.0, 3), 52), 'stage', sun=(0, .5, -.9), shake=.08, lt=lt)
        plate9(S, 'cinema', (0, 9, 28), 16, 9, yaw=PI, k=.9)
        seats(S, rows=3, cols=8, z0=1.0)
        for j, (nm, r, i) in enumerate(AUD):
            p = seat_pos(r, i, z0=1.0); fly = max(0, lt - .5 - .15 * (j % 4)) ** 2 * 5
            shfig(S, nm, (p[0], r * .3 + fly * .8, p[2] + .55 + fly), PI, C.shock_pose(t), eyes=eyes, lod=1)
        img = draw_eyes(flashw(out(S, ground_c()), .18), S, eyes)
        return BT(img, 'AAAAH!', lt - .3, y=.12, fs=120, col=(40, 30, 60), rot=-5, shake=1)
    who = [('bob', (0, 0, 0)), ('pepper', (0, 0, 0)), ('mayor', (0, 0, 0))][c - 2]
    S = gday(((.8 * (1 if c % 2 else -1), 2.8, 5.4 - .8 * lt), (0, 1.6, -1), 46), sun=(-.6, .4, .7), k=1.2)
    bakery_set(S, t, wall=False)
    wallz(S, 0, -2.6, 6, 2.7, '#fbe9c8')
    nm = who[0]
    actor(S, nm, (0, 0, -.8), 0, C.idle(t), 'shock' if nm == 'mayor' else 'sleep', cast=True)
    if nm == 'bob': chef_hat(S, (0, 0, -.8), 0, 3.25)
    if nm == 'mayor': sash_low(S, (0, 0, -.8), 0)
    img = grade(done(S), (255, 200, 120), .2)
    return BT(img, 'SNAP!', lt, y=.12, fs=130, col=(255, 255, 255), rot=[-6, 6, -6][c - 2], shake=1)

# ---------------------------------------------------------------- s20 the swap
OX, MX = -1.6, 1.4
def swap_scene(t, cam, otto_pose, mia_pose, oexpr, mexpr, o_sh='mia', m_sh='otto', back=True):
    S = gday(cam, sun=(.7, .3, .65), k=1.4, fill=.3)
    bakery_set(S, t, wall=False)
    wallz(S, -1, -3.0, 8, 2.8, '#fbe9c8')
    actor(S, 'otto', (OX, 0, -1.25), .15, otto_pose, oexpr, cast=False)
    actor(S, 'mia', (MX, 0, -1.25), -.15, mia_pose, mexpr, cast=False)
    if back:
        if o_sh: caster(S, o_sh, (OX, 0, -1.25), -PI / 2, C.idle(t))
        if m_sh: caster(S, m_sh, (MX, 0, -1.25), -PI / 2, C.idle(t))
    return S
def swap_marks(img, S):
    try:
        x, y, d = proj(S, on_plane_z(S, V(MX - .55, 2.5, -1.25), -2.88))
        r = max(4, int(170 / max(d, 1)))
        cv2.circle(img, (int(x), int(y)), r, (255, 255, 255), max(2, r // 4), cv2.LINE_AA)
    except Exception: pass
    return img
@shot('s20')
def _(u, t, T_):
    k1 = W_('s20', 'but', d=1.88) - .1; k2 = W_('s20', 'it', 1, d=3.19) - .1; k3 = W_('s20', 'and', d=4.36) - .1
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    if c == 0:
        back = lt > W_('s20', 'finally', d=1.07) - .3
        S = swap_scene(t, ((-1.2, 2.6, 6.2 - .4 * lt), (-1.4, 1.9, -1), 44), C.jumpjoy(t) if back else C.idle(t), C.idle(t, 1), 'happy' if back else 'neutral', 'smile', back=back, m_sh=None)
        img = grade(done(S), (255, 210, 140), .12)
        return BT(img, 'FINALLY!', lt - 1.0, y=.1, fs=110, col=(255, 230, 60), rot=-4) if back else img
    if c == 1:
        S = swap_scene(t, ((-2.4 + .4 * lt, 2.5, 5.4), (-2.6, 2.0, -2.5), 48), C.frozen(), C.idle(t), 'shock', 'smile', m_sh=None)
        img = grade(done(S), (255, 210, 140), .12)
        return BT(img, '???', lt, y=.1, fs=120, col=(255, 255, 255), rot=-5)
    if c == 2:
        S = swap_scene(t, ((-4.0, 2.7, 6.8 - .3 * lt), (-2.3, 2.0, -2.5), 52), C.shock_pose(t), dict(C.idle(t), head=(0, .1, 0)), 'shock', 'neutral', m_sh=None)
        img = grade(done(S), (255, 210, 140), .12)
        return BT(img, "OTTO'S = MIA", lt, y=.1, fs=80, col=(200, 140, 255), rot=-4)
    S = swap_scene(t, ((1.0 - .4 * lt, 2.5, 5.2), (.4, 2.0, -2.5), 46), C.shock_pose(t) if lt < .8 else dict(C.idle(t), head=(-.4, 0, 0)),
                   dict(C.shock_pose(t), armL=(-.3, 2.4, 1.6)) if lt < .8 else dict(C.idle(t), head=(.4, 0, 0)), 'shock' if lt < .8 else 'oops', 'shock' if lt < .8 else 'oops')
    img = swap_marks(grade(done(S), (255, 210, 140), .12), S)
    return BT(img, "MIA'S = OTTO", lt, y=.1, fs=80, col=(120, 230, 120), rot=4)

# ---------------------------------------------------------------- s21 Timmy has two
@shot('s21')
def _(u, t, T_):
    k1 = W_('s21', 'timmy', 1, d=.67) - .1; k2 = W_('s21', 'nobody', d=1.81) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    S = gday([cface(.2, -.6, d=1.9 - .2 * lt, fov=34, up=-.4, base=-.75, side=.3), ((.2, 2.7, 6.6 - .3 * lt), (.3, 2.3, -2), 46), ((.3, 3.0, 5.6 - .4 * lt), (0, 2.6, -2.5), 46)][c],
             sun=(-.55, .3, .78), k=1.2)
    bakery_set(S, t, wall=False)
    wallz(S, .5, -2.4, 5, 3.4, '#fbe9c8')
    actor(S, 'timmy', (0, 0, -.6), .2, dict(C.idle(t), armR=(-.6, .5, 1.3)), 'smug', cast=c == 0)
    ice_cream(S, (.8, 1.25, -.4), .45)
    if c > 0:
        caster(S, 'timmy', (0, 0, -.6), 0, dict(C.idle(t), armR=(-1.1, .3, 1.6)))
        wv = WAVE(t) if c == 2 and lt > .8 else C.idle(t)
        caster(S, 'c13', (-.9, 0, -1.0), -.2, wv, sc=1.25)
    img = done(S)
    if c == 2:
        img = eyes2d(img, S, on_plane_z(S, V(.9, 0, -.9), -2.25), 0, 0, k=min(1, lt / .4)) if False else img
        try:
            P = on_plane_z(S, V(-.9, 2.55 * 1.25 * 1.25, -1.0 + .3), -2.28)
            x, y, d = proj(S, P)
            for sx in (-1, 1): cv2.ellipse(img, (int(x + sx * 16), int(y)), (8, 11), 0, 0, 360, (250, 250, 255), -1, cv2.LINE_AA)
        except Exception: pass
        return BT(img, '???', lt, y=.1, fs=120, col=(255, 255, 255), rot=-5)
    return BT(img, '2?!', lt, y=.1, fs=130, col=(255, 230, 60), rot=-5, shake=1) if c == 1 else img

# ---------------------------------------------------------------- s22 CTA: comments light streetlamps
LAMPS = [(-3.2, -1.0), (3.2, -2.5), (-3.2, -5.0), (3.2, -7.5), (-3.2, -10.0), (3.2, -12.5)]
CMTS = ['eat ALL the cake', 'sleep forever', 'dance at school', 'prank my sister', 'run away lol', 'steal fries']
@shot('s22')
def _(u, t, T_):
    k1 = W_('s22', 'shadows', d=1.91) - .1; k2 = W_('s22', 'so', d=3.37) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    eyes = []
    if c == 0:
        S = gnight(((0, 2.6, 6 - .6 * lt), (0, 2.6, -8), 46), sun=(.25, .55, .8))
        night_set(S, t)
        ons = [min(1, max(0, (lt - .2 - .25 * i) / .15)) for i in range(len(LAMPS))]
        for (x, z), o in zip(LAMPS, ons): lamp_post(S, x, z, o)
        img = nightg(out(S, ground_n()), .1)
        for (x, z), o in zip(LAMPS, ons): img = lamp_glow2d(img, S, x, z, o)
        for i in range(4): img = comment_bubble(img, CMTS[i], lt - .2 - .25 * i, 40 + (i % 2) * 220, 230 + i * 95)
        return BT(img, '1 COMMENT = 1 LAMP', lt, y=.08, fs=60, col=(255, 230, 60), rot=-3)
    if c == 1:
        S = gnight(((1.6, 2.6, 6.4 - .3 * lt), (-.3, 1.7, -1), 46), sun=(.25, .55, .8))
        night_set(S, t)
        on = 1 if lt > .5 else 0
        lamp_post(S, -1.2, -1.2, on)
        fr = lt > .5
        shfig(S, 'c9', (-.4 + (0 if fr else .6 * (lt - .5)), 0, -.4), -PI / 2, C.walk(.4 if fr else lt), eyes=eyes, roll=0)
        img = nightg(out(S, ground_n()), .1)
        img = lamp_glow2d(img, S, -1.2, -1.2, on)
        img = draw_eyes(img, S, eyes)
        if fr: img = BT(img, 'FROZEN', lt - .5, y=.12, fs=100, col=(140, 220, 255), rot=-4)
        return img
    S = gnight(cface(0, 0, d=lerp(3.4, 2.9, lt / 3), fov=38, up=-.15), sun=(.25, .55, .8))
    night_set(S, t)
    lamp_post(S, 1.3, -.6, 1)
    actor(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), **talk(t)) if lt < 1.2 else dict(OPENPT(t), **talk(t)), 'smile', cast=False)
    caster(S, 'mia', (0, 0, 0), 0, C.idle(t))
    img = lamp_glow2d(nightg(out(S, ground_n()), .1), S, 1.3, -.6, 1)
    ky = W_('s22', 'what', d=4.1) - k2
    if lt > ky:
        img = BT(img, 'WHAT WOULD', lt - ky, y=.08, fs=70, col=(255, 255, 255), rot=-3)
        img = BT(img, 'YOUR SHADOW DO?', lt - ky, y=.14, fs=70, col=(255, 230, 60), rot=-3)
    return img
