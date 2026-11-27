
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
def sash_low(S, pos, yaw=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.box(P + R @ V(0, 1.27 * 1.25, .4), V(.6, .075, .04), _m('#d93a32', .4, .1), R @ Rz(.75))
def mayor_c(S, t, pos, yaw, pose, expr='smug', cast=True):
    actor(S, 'mayor', pos, yaw, pose, expr, cast=cast)
    sash_low(S, pos, yaw)
